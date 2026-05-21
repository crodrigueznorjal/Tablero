import pandas as pd
import os
from datetime import datetime, timedelta
from sqlalchemy import create_engine

CACHE_HOURS_SELL = 6
BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR    = os.path.join(BACKEND_DIR, "data")

engine_mysql = create_engine(
    "mysql+pymysql://norjal101:Norjal.2026@192.168.1.199:3306/tableros"
)

# =========================================
# 📦 CACHE (parquet — 5-10x más liviano que pickle)
# =========================================
def cache_df(name: str, query: str, engine, hours: int) -> pd.DataFrame:
    file = os.path.join(DATA_DIR, f"{name}.parquet")
    if os.path.exists(file):
        mod_time = datetime.fromtimestamp(os.path.getmtime(file))
        if datetime.now() - mod_time < timedelta(hours=hours):
            print(f"⚡ {name} desde cache (parquet)")
            return pd.read_parquet(file)
    print(f"🔄 {name} desde DB")
    df = pd.read_sql(query, engine)
    df.to_parquet(file, index=False, compression="snappy")
    return df

# =========================================
# 🔄 SELL OUT — query con pre-agregación
# =========================================
query_sellout = """
SELECT
    cliente,
    codigoSap,
    FechaVenta,
    NombreCliente,
    tipoCliente,
    VentaUnidades
FROM t1_datosdashboard
WHERE
    Notienda <> '00000'
    AND UPC NOT IN ('3883','4089','790203102020','790203102198')
    AND NombreArticulo <> 'SinRegistro'
"""


def limpiar_sell_out(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["FechaVenta"] = pd.to_datetime(df["FechaVenta"], errors="coerce")

    # dimensiones de tiempo
    cal = df["FechaVenta"].dt.isocalendar()
    df["Anio"]    = df["FechaVenta"].dt.year
    df["Mes"]     = df["FechaVenta"].dt.month
    df["Dia"]     = df["FechaVenta"].dt.day
    df["Semana"]  = cal.week.astype("Int64")


    # nulos
    cat_cols = df.select_dtypes(include=["object", "string"]).columns
    df[cat_cols] = df[cat_cols].fillna("Sin informacion")
    num_cols = df.select_dtypes(include=["number"]).columns
    df[num_cols] = df[num_cols].fillna(0)
    return df


# =========================================
# 💾 EJECUTAR Y CACHEAR
# =========================================
if __name__ == "__main__":
    raw = cache_df("sell_out_raw", query_sellout, engine_mysql, CACHE_HOURS_SELL)
    clean = limpiar_sell_out(raw)
    out = os.path.join(DATA_DIR, "sell_out_clean.parquet")
    clean.to_parquet(out, index=False, compression="snappy")
    print(f"✅ Sell OUT listo — {len(clean):,} filas → {out}")
