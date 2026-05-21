"""
Budget.py — Genera Budget.parquet desde MySQL (forecast&budget) + dims HANA.

Flujo:
  1. Si Budget.parquet tiene menos de CACHE_HOURS_MIN → skip (ya está fresco)
  2. MySQL → tabla `budget`
  3. HANA  → Dim_Products2.sql + Dim_Customers2.sql  (incluyen FechaCreacion)
  4. Validación temporal: cliente/producto era conocido en SAP en la Fecha del forecast,
     no hoy — evita marcar como "registrado" lo que se creó después del presupuesto
  5. Enriquece con dims (ItemName, Marca, Categoría, CardFName, KAM, Canal…)
  6. Convierte Cantidad (cajas) → Unidades  via "Num Piezas" de dim_products
  7. Extrae Ano, Mes, Sem de Fecha
  8. Guarda Budget.parquet en data/

Uso:
    python scripts/Budget.py
"""

import os
import sys
import numpy as np
import pandas as pd
from pathlib import Path
from dotenv import load_dotenv
from datetime import datetime, timedelta
from sqlalchemy import create_engine
from urllib.parse import quote_plus
load_dotenv(Path(__file__).parent.parent / ".env")

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.dirname(SCRIPTS_DIR)
DATA_DIR    = os.path.join(BACKEND_DIR, "data")
QUERY_DIR   = os.path.join(BACKEND_DIR, "Query")

CACHE_HOURS_MIN = 5


# ── Helpers ───────────────────────────────────────────────────────────────────

def _ts() -> str:
    return datetime.now().strftime("%H:%M:%S")

def _read_sql(name: str) -> str:
    with open(os.path.join(QUERY_DIR, name), "r", encoding="utf-8") as f:
        return f.read()


# ── Conexiones ────────────────────────────────────────────────────────────────

def _engine_mysql() -> object:
    host = os.environ.get("MYSQL_HOST")
    port = os.environ.get("MYSQL_PORT", "3306")
    user = os.environ.get("MYSQL_USER")
    password = os.environ.get("MYSQL_PASSWORD")
    budget_db = os.environ.get("MYSQL_BUDGET_DATABASE", "forecast&budget")
    if not all([host, user, password]):
        missing = [k for k, v in {"MYSQL_HOST": host, "MYSQL_USER": user, "MYSQL_PASSWORD": password}.items() if not v]
        raise RuntimeError(f"Variables de entorno MySQL requeridas no configuradas: {', '.join(missing)}")
    pw = quote_plus(password)
    return create_engine(f"mysql+pymysql://{quote_plus(user)}:{pw}@{host}:{port}/{budget_db}")

def _engine_hana() -> object:
    user = os.environ.get("HANA_USER")
    password = os.environ.get("HANA_PASSWORD")
    host = os.environ.get("HANA_HOST")
    port = os.environ.get("HANA_PORT")
    if not all([user, password, host, port]):
        missing = [k for k, v in {"HANA_USER": user, "HANA_PASSWORD": password,
                                   "HANA_HOST": host, "HANA_PORT": port}.items() if not v]
        raise RuntimeError(f"Variables de entorno HANA requeridas no configuradas: {', '.join(missing)}")
    pw = quote_plus(password)
    return create_engine(f"hana+hdbcli://{quote_plus(user)}:{pw}@{host}:{port}")


# ── Descarga ──────────────────────────────────────────────────────────────────

def _download_budget(engine) -> pd.DataFrame:
    df = pd.read_sql('SELECT * FROM `forecast&budget`.budget', engine)
    df["Fecha"] = pd.to_datetime(df["Fecha"])
    return df

def _download_dims(engine) -> tuple:
    """Descarga dims con FechaCreacion desde HANA usando las queries _2."""
    dp = pd.read_sql(_read_sql("Dim_Products2.sql"),  engine)
    dc = pd.read_sql(_read_sql("Dim_Customers2.sql"), engine)
    dp["FechaCreacion"] = pd.to_datetime(dp["FechaCreacion"])
    dc["FechaCreacion"] = pd.to_datetime(dc["FechaCreacion"])
    return dp, dc


# ── Transformaciones ──────────────────────────────────────────────────────────

def _add_temporal_status(budget: pd.DataFrame, dp: pd.DataFrame, dc: pd.DataFrame) -> pd.DataFrame:
    """
    Marca si cliente/producto era conocido en SAP en la Fecha del forecast.

    Usa la fecha máxima del budget como referencia del presupuesto.
    Un cliente/producto que se creó DESPUÉS de esa fecha era "pronosticado"
    aunque hoy ya exista en el sistema.
    """
    ref = budget["Fecha"].max()

    productos_en_ref = dp.loc[dp["FechaCreacion"] <= ref, "ItemCode"]
    clientes_en_ref  = dc.loc[dc["FechaCreacion"] <= ref, "CardCode"]

    budget["producto_status"] = np.where(
        budget["Codigo"].isin(productos_en_ref),
        "Producto registrado",
        "Producto pronosticado",
    )
    budget["cliente_status"] = np.where(
        budget["CodigoCliente"].isin(clientes_en_ref),
        "Cliente registrado",
        "Cliente pronosticado",
    )
    return budget


def _enrich(budget: pd.DataFrame, dp: pd.DataFrame, dc: pd.DataFrame) -> pd.DataFrame:
    """Agrega columnas de producto y cliente al budget."""
    dp_want = [c for c in [
        "ItemCode", "ItemName", "U_Marca", "U_Submarca",
        "U_Categoria", "U_Subcategoria", "U_Status", "Num Piezas",
    ] if c in dp.columns]

    dc_want = [c for c in [
        "CardCode", "CardFName", "KAM", "Canal de Venta", "Negocio", "Giro",
    ] if c in dc.columns]

    budget = budget.merge(
        dp[dp_want].drop_duplicates("ItemCode"),
        left_on="Codigo", right_on="ItemCode", how="left",
    )
    budget = budget.merge(
        dc[dc_want].drop_duplicates("CardCode"),
        left_on="CodigoCliente", right_on="CardCode", how="left",
    )
    return budget


def _add_periods(budget: pd.DataFrame) -> pd.DataFrame:
    """Extrae Ano, Mes y Sem de la columna Fecha."""
    budget["Ano"] = budget["Fecha"].dt.year
    budget["Mes"] = budget["Fecha"].dt.month
    budget["Sem"] = budget["Fecha"].dt.isocalendar().week.astype(int)
    return budget


def _convert_units(budget: pd.DataFrame) -> pd.DataFrame:
    """
    Convierte Cantidad (cajas) → Unidades.
    Unidades = Cantidad × Num Piezas (de dim_products).
    Si Num Piezas está ausente o es 0, se asume 1 (1 caja = 1 unidad).
    """
    piezas = pd.to_numeric(budget.get("Num Piezas", pd.Series(1, index=budget.index)),
                           errors="coerce").fillna(1).clip(lower=1)
    budget["Unidades"] = (
        pd.to_numeric(budget["Cantidad"], errors="coerce").fillna(0) * piezas
    ).round(0).astype(int)
    return budget


def _normalize(budget: pd.DataFrame) -> pd.DataFrame:
    """Rellena nulos y estandariza tipos."""
    num_cols = [
        "Cantidad", "PrecioUnitario", "TotalAntesDescuento", "SubTotalFactura",
        "TotalDevoluciones", "DevolucionSobreVentas", "VentaNeta",
        "TotalCosto", "Porcentaje", "UtilidadBruta", "Unidades",
    ]
    for col in num_cols:
        if col in budget.columns:
            budget[col] = pd.to_numeric(budget[col], errors="coerce").fillna(0)

    for col in budget.select_dtypes(include="object").columns:
        budget[col] = budget[col].fillna("Sin informacion")

    return budget


def build_budget_parquet() -> pd.DataFrame:
    """
    Ejecuta el pipeline completo y devuelve el DataFrame listo.
    Puede ser llamado desde loaders.py si el parquet está desactualizado.
    """
    print(f"[{_ts()}] Conectando a MySQL (forecast&budget)...")
    eng_m = _engine_mysql()
    budget = _download_budget(eng_m)
    eng_m.dispose()
    print(f"[{_ts()}] Budget descargado — {len(budget):,} filas")

    print(f"[{_ts()}] Conectando a SAP HANA (dims con FechaCreacion)...")
    eng_h = _engine_hana()
    dp, dc = _download_dims(eng_h)
    eng_h.dispose()
    print(f"[{_ts()}] Dims OK — Products: {len(dp):,} | Customers: {len(dc):,}")

    print(f"[{_ts()}] Validación temporal (ref = {budget['Fecha'].max().date()})...")
    budget = _add_temporal_status(budget, dp, dc)
    r_p = (budget["producto_status"] == "Producto registrado").sum()
    r_c = (budget["cliente_status"]  == "Cliente registrado").sum()
    print(f"[{_ts()}] Productos registrados: {r_p:,}/{len(budget):,} | Clientes: {r_c:,}/{len(budget):,}")

    print(f"[{_ts()}] Enriqueciendo con dims...")
    budget = _enrich(budget, dp, dc)

    print(f"[{_ts()}] Períodos + conversión de unidades...")
    budget = _add_periods(budget)
    budget = _convert_units(budget)
    budget = _normalize(budget)

    # Guardar dims actualizadas (con FechaCreacion) para que el resto del sistema las use
    dp.to_parquet(os.path.join(DATA_DIR, "dim_products.parquet"),  index=False, compression="snappy")
    dc.to_parquet(os.path.join(DATA_DIR, "dim_customers.parquet"), index=False, compression="snappy")

    return budget


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    cache_path = os.path.join(DATA_DIR, "Budget.parquet")

    if os.path.exists(cache_path):
        age_h = (datetime.now() - datetime.fromtimestamp(os.path.getmtime(cache_path))).total_seconds() / 3600
        if age_h < CACHE_HOURS_MIN:
            print(f"[{_ts()}] Budget.parquet tiene {age_h:.1f}h — sigue fresco, skip.")
            sys.exit(0)

    df = build_budget_parquet()
    df.to_parquet(cache_path, index=False, compression="snappy")
    print(f"[{_ts()}] Budget.parquet guardado — {len(df):,} filas")
    print(f"[{_ts()}] Columnas finales: {list(df.columns)}")
