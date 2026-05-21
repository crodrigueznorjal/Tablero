"""
ConexionesSO.py — Genera/refresca sell_outLightV2.parquet desde MySQL.

Flujo:
  1. Si sell_outLightV2.parquet tiene menos de CACHE_HOURS_MIN → skip
  2. Descarga datos raw de Sell OUT desde MySQL (t1_datosdashboard)
     El GROUP BY elimina filas duplicadas que inflarían los KPIs.
  3. Compara contra el parquet anterior para detectar correcciones retroactivas
     → guarda so_corrections.json con los cambios detectados
  4. Guarda → sell_outLightV2.parquet

La API (api.py / _load_sell_out) lee este archivo en startup y lo enriquece
con dims de HANA en memoria — sin necesidad de tocar la DB en el arranque.

Uso:
    python scripts/ConexionesSO.py
    (o llamarlo desde el scheduler)
"""

import json
import os
import sys
import pandas as pd
from pathlib import Path
from dotenv import load_dotenv
from datetime import datetime
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus
load_dotenv(Path(__file__).parent.parent / ".env")

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.dirname(SCRIPTS_DIR)
DATA_DIR    = os.path.join(BACKEND_DIR, "data")

CACHE_HOURS_MIN      = 5
CORRECTIONS_FILE     = os.path.join(DATA_DIR, "so_corrections.json")
RETROACTIVE_ADD_FILE = os.path.join(DATA_DIR, "so_retroactive_adds.json")
MAX_CORRECTIONS      = 500
MAX_RETROACTIVE_ADDS = 300
MIN_DIAS_RETRO       = 7    # días mínimos FechaArchivo - FechaVenta para considerarlo retroactivo

def _build_mysql_engine():
    host = os.environ.get("MYSQL_HOST")
    port = os.environ.get("MYSQL_PORT", "3306")
    user = os.environ.get("MYSQL_USER")
    password = os.environ.get("MYSQL_PASSWORD")
    database = os.environ.get("MYSQL_DATABASE", "tableros")
    if not all([host, user, password]):
        missing = [k for k, v in {"MYSQL_HOST": host, "MYSQL_USER": user, "MYSQL_PASSWORD": password}.items() if not v]
        raise RuntimeError(f"Variables de entorno MySQL requeridas no configuradas: {', '.join(missing)}")
    return create_engine(f"mysql+pymysql://{quote_plus(user)}:{quote_plus(password)}@{host}:{port}/{database}")

engine_mysql = _build_mysql_engine()

QUERY_RETROACTIVE = text("""
SELECT
    cliente,
    codigoSap,
    NombreCliente                         AS nombreCliente,
    DATE(FechaVenta)                      AS fechaVenta,
    DATE(FechaArchivo)                    AS fechaArchivo,
    NombreArchivo                         AS nombreArchivo,
    SUM(VentaUnidades)                    AS unidades,
    DATEDIFF(FechaArchivo, FechaVenta)    AS diasRetraso
FROM t1_datosdashboard
WHERE
    Notienda        <> '00000'
    AND NombreArticulo <> 'SinRegistro'
    AND DATEDIFF(FechaArchivo, FechaVenta) > :days
    AND FechaArchivo >= DATE_SUB(NOW(), INTERVAL 60 DAY)
GROUP BY
    cliente, codigoSap, NombreCliente,
    DATE(FechaVenta), DATE(FechaArchivo), NombreArchivo
ORDER BY
    fechaArchivo DESC, NombreCliente, codigoSap
LIMIT 1000
""")


# MAX(FechaArchivo) y MAX(NombreArchivo) dan el archivo más reciente que contiene cada venta.
# No se agregan al GROUP BY para no inflar KPIs con duplicados por carga.
query_sellout = """
SELECT
    cliente,
    codigoSap,
    FechaVenta,
    NombreCliente,
    tipoCliente,
    SUM(VentaUnidades)  AS VentaUnidades,
    MAX(FechaArchivo)   AS FechaArchivo,
    MAX(NombreArchivo)  AS NombreArchivo
FROM t1_datosdashboard
WHERE
    Notienda <> '00000'
    AND UPC NOT IN ('3883','4089','790203102020','790203102198')
    AND NombreArticulo <> 'SinRegistro'
GROUP BY
    cliente, codigoSap, FechaVenta, NombreCliente, tipoCliente
"""


def _detect_changes(
    old_df: pd.DataFrame, new_df: pd.DataFrame
) -> tuple[list, list]:
    """
    Compara el parquet anterior contra el nuevo y devuelve dos listas:

    corrections     — registros donde las unidades cambiaron (el artículo ya existía).
    retroactive_adds — registros completamente nuevos para fechas históricas ya presentes
                       en el parquet anterior (artículo que el proveedor no había reportado
                       pero que ahora aparece en una carga posterior).
    """
    KEY = ["cliente", "codigoSap", "FechaVenta"]
    VAL = "VentaUnidades"

    old_df = old_df.copy()
    new_df = new_df.copy()

    for df in (old_df, new_df):
        df["FechaVenta"] = pd.to_datetime(df["FechaVenta"], errors="coerce")

    old_dates = set(old_df["FechaVenta"].dropna().dt.date)
    new_dates  = set(new_df["FechaVenta"].dropna().dt.date)
    common_dates = old_dates & new_dates
    if not common_dates:
        return [], []

    old_agg = (
        old_df[old_df["FechaVenta"].dt.date.isin(common_dates)]
        .groupby(KEY)[VAL].sum().reset_index()
    )

    # Para new_agg necesitamos preservar FechaArchivo y NombreArchivo si existen
    extra_cols = [c for c in ["FechaArchivo", "NombreArchivo", "NombreCliente"] if c in new_df.columns]
    new_subset = new_df[new_df["FechaVenta"].dt.date.isin(common_dates)].copy()
    new_agg_qty = new_subset.groupby(KEY)[VAL].sum().reset_index()
    # Tomar metadata del archivo más reciente por grupo
    if extra_cols:
        new_meta = new_subset.groupby(KEY)[extra_cols].last().reset_index()
        new_agg = new_agg_qty.merge(new_meta, on=KEY, how="left")
    else:
        new_agg = new_agg_qty

    merged = old_agg.merge(new_agg, on=KEY, suffixes=("_old", "_new"), how="outer")
    merged["_old"] = merged[f"{VAL}_old"].fillna(0)
    merged["_new"] = merged[f"{VAL}_new"].fillna(0)
    merged["delta"] = merged["_new"] - merged["_old"]

    now_str  = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    today    = datetime.now().date()

    corrections      = []
    retroactive_adds = []

    for _, r in merged[merged["delta"].abs() >= 1].head(MAX_CORRECTIONS + MAX_RETROACTIVE_ADDS).iterrows():
        fv_date = r["FechaVenta"].date() if hasattr(r["FechaVenta"], "date") else None
        fv_str  = str(fv_date) if fv_date else str(r["FechaVenta"])

        fa_str  = str(r["FechaArchivo"]) if "FechaArchivo" in r.index and pd.notna(r.get("FechaArchivo")) else str(today)
        na_str  = str(r["NombreArchivo"]) if "NombreArchivo" in r.index and pd.notna(r.get("NombreArchivo")) else ""
        nc_str  = str(r["NombreCliente"])  if "NombreCliente"  in r.index and pd.notna(r.get("NombreCliente"))  else str(r["cliente"])

        if r["_old"] == 0:
            # Artículo nuevo para una fecha ya registrada = añadido retroactivo
            try:
                fa_date    = datetime.strptime(fa_str[:10], "%Y-%m-%d").date()
                dias_retraso = (fa_date - fv_date).days if fv_date else None
            except Exception:
                dias_retraso = None

            if len(retroactive_adds) < MAX_RETROACTIVE_ADDS:
                retroactive_adds.append({
                    "codigoSap":    str(r["codigoSap"]),
                    "cliente":      str(r["cliente"]),
                    "nombreCliente": nc_str,
                    "fechaVenta":   fv_str,
                    "fechaArchivo": fa_str[:10],
                    "nombreArchivo": na_str,
                    "unidades":     round(float(r["_new"]), 0),
                    "diasRetraso":  dias_retraso,
                    "detectedAt":   now_str,
                })
        else:
            # Cantidad modificada para un artículo que ya existía = corrección
            if len(corrections) < MAX_CORRECTIONS:
                corrections.append({
                    "cliente":    str(r["cliente"]),
                    "codigoSap":  str(r["codigoSap"]),
                    "fecha":      fv_str,
                    "old":        round(float(r["_old"]), 0),
                    "new":        round(float(r["_new"]), 0),
                    "delta":      round(float(r["delta"]), 0),
                    "detectedAt": now_str,
                })

    return corrections, retroactive_adds


def _load_existing_corrections() -> list:
    if not os.path.exists(CORRECTIONS_FILE):
        return []
    try:
        with open(CORRECTIONS_FILE, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []


def _load_existing_retroactive_adds() -> list:
    if not os.path.exists(RETROACTIVE_ADD_FILE):
        return []
    try:
        with open(RETROACTIVE_ADD_FILE, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []


def _save_corrections(corrections: list) -> None:
    with open(CORRECTIONS_FILE, "w", encoding="utf-8") as f:
        json.dump(corrections, f, ensure_ascii=False, indent=2)


def _save_retroactive_adds(adds: list) -> None:
    with open(RETROACTIVE_ADD_FILE, "w", encoding="utf-8") as f:
        json.dump(adds, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    def ts():
        return datetime.now().strftime("%H:%M:%S")

    out_path = os.path.join(DATA_DIR, "sell_outLightV2.parquet")

    if os.path.exists(out_path):
        mod   = datetime.fromtimestamp(os.path.getmtime(out_path))
        age_h = (datetime.now() - mod).total_seconds() / 3600
        if age_h < CACHE_HOURS_MIN:
            print(f"[{ts()}] sell_outLightV2.parquet tiene {age_h:.1f}h — sigue fresco, skip.")
            sys.exit(0)

    # Cargar parquet anterior para comparación
    old_df = None
    if os.path.exists(out_path):
        try:
            old_df = pd.read_parquet(out_path)
            print(f"[{ts()}] Parquet anterior cargado — {len(old_df):,} filas")
        except Exception as e:
            print(f"[{ts()}] No se pudo leer parquet anterior: {e}")

    print(f"[{ts()}] Descargando Sell OUT desde MySQL...")
    try:
        df = pd.read_sql(query_sellout, engine_mysql)
        print(f"[{ts()}] Descarga OK — {len(df):,} filas")

        # Detección directa de cargas retroactivas (no depende de comparar parquets)
        print(f"[{ts()}] Detectando cargas retroactivas por FechaArchivo...")
        retro_df = pd.read_sql(QUERY_RETROACTIVE, engine_mysql, params={"days": MIN_DIAS_RETRO})
    finally:
        engine_mysql.dispose()

    if not retro_df.empty:
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        new_retro_direct = [
            {
                "codigoSap":     str(r["codigoSap"]),
                "cliente":       str(r["cliente"]),
                "nombreCliente": str(r["nombreCliente"]),
                "fechaVenta":    str(r["fechaVenta"]),
                "fechaArchivo":  str(r["fechaArchivo"]),
                "nombreArchivo": str(r["nombreArchivo"]),
                "unidades":      round(float(r["unidades"]), 0),
                "diasRetraso":   int(r["diasRetraso"]) if pd.notna(r["diasRetraso"]) else None,
                "detectedAt":    now_str,
            }
            for _, r in retro_df.iterrows()
        ]
        existing_a  = _load_existing_retroactive_adds()
        existing_keys = {(a["cliente"], a["codigoSap"], a["fechaVenta"], a["fechaArchivo"]) for a in existing_a}
        new_only = [a for a in new_retro_direct
                    if (a["cliente"], a["codigoSap"], a["fechaVenta"], a["fechaArchivo"]) not in existing_keys]
        if new_only:
            _save_retroactive_adds((existing_a + new_only)[-MAX_RETROACTIVE_ADDS:])
            print(f"[{ts()}] {len(new_only)} cargas retroactivas nuevas → so_retroactive_adds.json")
        else:
            print(f"[{ts()}] Sin cargas retroactivas nuevas.")
    else:
        print(f"[{ts()}] Sin cargas retroactivas detectadas.")

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].fillna("Sin informacion")
    for col in df.select_dtypes(include="number").columns:
        df[col] = df[col].fillna(0)

    # Detectar correcciones y añadidos retroactivos
    if old_df is not None:
        print(f"[{ts()}] Detectando cambios retroactivos...")
        new_corrections, new_adds = _detect_changes(old_df, df)

        if new_corrections:
            existing_c = _load_existing_corrections()
            key_set_c  = {(c["cliente"], c["codigoSap"], c["fecha"]) for c in new_corrections}
            existing_c = [c for c in existing_c if (c["cliente"], c["codigoSap"], c["fecha"]) not in key_set_c]
            _save_corrections((existing_c + new_corrections)[-MAX_CORRECTIONS:])
            print(f"[{ts()}] {len(new_corrections)} correcciones → so_corrections.json")
        else:
            print(f"[{ts()}] Sin correcciones de cantidad.")

        if new_adds:
            existing_a = _load_existing_retroactive_adds()
            key_set_a  = {(a["cliente"], a["codigoSap"], a["fechaVenta"]) for a in new_adds}
            existing_a = [a for a in existing_a if (a["cliente"], a["codigoSap"], a["fechaVenta"]) not in key_set_a]
            _save_retroactive_adds((existing_a + new_adds)[-MAX_RETROACTIVE_ADDS:])
            print(f"[{ts()}] {len(new_adds)} artículos añadidos retroactivamente → so_retroactive_adds.json")
        else:
            print(f"[{ts()}] Sin artículos añadidos retroactivamente.")

    df.to_parquet(out_path, index=False, compression="snappy")
    print(f"[{ts()}] SO listo — {len(df):,} filas → sell_outLightV2.parquet")
