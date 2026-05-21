"""
conexiones_so.py — Enriquece sell_outLightV2.parquet con dimensiones de SAP HANA.

Flujo:
  1. Lee sell_outLightV2.parquet (ya existe en backend/, no se descarga)
  2. Descarga (y cachea) Dim_Customers y Dim_Products desde SAP HANA
  3. JOIN sell_out ← Dim_Customers (cliente = CardCode)
              sell_out ← Dim_Products  (codigoSap = ItemCode)
  4. Agrega columnas de tiempo: Ano, Mes, Dia, Sem
  5. Guarda → sell_out_enriched.parquet

Uso:
    python Query/conexiones_so.py
    (ejecutar desde la carpeta backend/)
"""

import os
import sys
import pandas as pd
from datetime import datetime, timedelta
from sqlalchemy import create_engine

# Carpeta backend/ (padre de scripts/)
BASE_DIR  = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR  = os.path.join(BASE_DIR, "data")
QUERY_DIR = os.path.join(BASE_DIR, "Query")

CACHE_HOURS_DIM = 24   # las dimensiones cambian poco; 1 día es suficiente

engine_hana = create_engine(
    "hana+hdbcli://B1ADMIN:B1AdminH2@192.168.1.201:30015"
)


# =========================================
# 📦 CACHE PARQUET (igual que conexiones3.py)
# =========================================
def cache_df(name: str, query: str, engine, hours: int) -> pd.DataFrame:
    file = os.path.join(DATA_DIR, f"{name}.parquet")
    if os.path.exists(file):
        mod_time = datetime.fromtimestamp(os.path.getmtime(file))
        if datetime.now() - mod_time < timedelta(hours=hours):
            print(f"⚡ {name} desde cache")
            return pd.read_parquet(file)
    print(f"🔄 {name} desde SAP HANA...")
    df = pd.read_sql(query, engine)
    df.to_parquet(file, index=False, compression="snappy")
    print(f"   → {len(df):,} filas guardadas en {name}.parquet")
    return df


def _read_sql(filename: str) -> str:
    path = os.path.join(QUERY_DIR, filename)
    with open(path, encoding="utf-8") as f:
        return f.read()


# =========================================
# 🔗 ENRIQUECER SELL OUT
# =========================================
def enriquecer_sell_out() -> pd.DataFrame:

    # 1. Cargar parquet base (ya existe, NO se descarga de DB)
    so_path = os.path.join(DATA_DIR, "sell_outLightV2.parquet")
    print(f"📂 Cargando {os.path.basename(so_path)}...")
    so = pd.read_parquet(so_path)
    print(f"   {len(so):,} filas — columnas: {list(so.columns)}")

    # 2. Dimensiones desde SAP HANA (cacheadas)
    dim_cust = cache_df("dim_customers", _read_sql("Dim_Customers.sql"), engine_hana, CACHE_HOURS_DIM)
    dim_prod = cache_df("dim_products",  _read_sql("Dim_Products.sql"),  engine_hana, CACHE_HOURS_DIM)

    # 3. Normalizar nombres con espacios de Dim_Customers
    dim_cust = dim_cust.rename(columns={
        "Canal de Venta": "Canal_Venta",
        "Tipo de Venta":  "TipoVenta",
    })
    dim_cust.columns = dim_cust.columns.str.strip()
    dim_prod.columns = dim_prod.columns.str.strip()

    # 4. JOIN sell_out ← Dim_Customers  (cliente = CardCode)
    cust_cols = [c for c in ["CardCode","CardName","CardFName","KAM",
                              "Canal_Venta","Negocio","TipoVenta","Giro"]
                 if c in dim_cust.columns]
    so = so.merge(
        dim_cust[cust_cols].drop_duplicates("CardCode"),
        left_on="cliente",
        right_on="CardCode",
        how="left"
    )

    # 5. JOIN sell_out ← Dim_Products  (codigoSap = ItemCode)
    prod_cols = [c for c in ["ItemCode","ItemName","U_Clasificacion",
                              "U_Marca","U_Submarca","U_Categoria","U_Subcategoria","U_Status"]
                 if c in dim_prod.columns]
    so = so.merge(
        dim_prod[prod_cols].drop_duplicates("ItemCode"),
        left_on="codigoSap",
        right_on="ItemCode",
        how="left"
    )

    # 6. Columnas de tiempo desde FechaVenta
    so["FechaVenta"] = pd.to_datetime(so["FechaVenta"], errors="coerce")
    cal = so["FechaVenta"].dt.isocalendar()
    so["Ano"] = so["FechaVenta"].dt.year
    so["Mes"] = so["FechaVenta"].dt.month
    so["Dia"] = so["FechaVenta"].dt.day
    so["Sem"] = cal.week.astype("Int64")

    # 7. Limpiar nulos
    cat_cols = so.select_dtypes(include=["object", "string"]).columns
    so[cat_cols] = so[cat_cols].fillna("Sin informacion")
    num_cols = so.select_dtypes(include=["number"]).columns
    so[num_cols] = so[num_cols].fillna(0)

    # 8. Tipos enteros en columnas de tiempo
    for col in ["Ano", "Mes", "Dia", "Sem"]:
        so[col] = pd.to_numeric(so[col], errors="coerce").fillna(0).astype(int)

    print(f"✅ Enriquecido — {len(so):,} filas × {len(so.columns)} columnas")
    return so


# =========================================
# 💾 EJECUTAR Y GUARDAR
# =========================================
if __name__ == "__main__":
    enriched = enriquecer_sell_out()
    out = os.path.join(DATA_DIR, "sell_out_enriched.parquet")
    enriched.to_parquet(out, index=False, compression="snappy")
    print(f"💾 Guardado → {out}")
    print(f"   Columnas finales: {list(enriched.columns)}")
    print(enriched.head(3))
