import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus
import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv(Path(__file__).parent.parent / ".env")

try:
    _SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
except NameError:
    _SCRIPTS_DIR = os.getcwd()
BACKEND_DIR = os.path.dirname(_SCRIPTS_DIR)
DATA_DIR    = os.path.join(BACKEND_DIR, "data")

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

def _build_hana_engine():
    user = os.environ.get("HANA_USER")
    password = os.environ.get("HANA_PASSWORD")
    host = os.environ.get("HANA_HOST")
    port = os.environ.get("HANA_PORT")
    if not all([user, password, host, port]):
        missing = [k for k, v in {"HANA_USER": user, "HANA_PASSWORD": password,
                                   "HANA_HOST": host, "HANA_PORT": port}.items() if not v]
        raise RuntimeError(f"Variables de entorno HANA requeridas no configuradas: {', '.join(missing)}")
    return create_engine(f"hana+hdbcli://{quote_plus(user)}:{quote_plus(password)}@{host}:{port}")

engine_mysql = _build_mysql_engine()
engine_hana = _build_hana_engine()

# ── Inventario raw ───────────────────────────────────────────────────────────
query_inventario = """
SELECT CodigoArticulo, CodigoCliente, Inventario, FechaGeneracion, Anio, Mes, Semana, NoTienda
FROM inventario
WHERE FechaGeneracion = (
    SELECT MAX(FechaGeneracion)
    FROM inventario
)
AND CodigoArticulo IS NOT NULL
AND CodigoArticulo <> ''
AND Inventario NOT IN (-4, -3, -2, -1, 0)
AND Inventario IS NOT NULL
"""

inventario_df = pd.read_sql(query_inventario, engine_mysql)
print(f"Inventario: {len(inventario_df):,} filas")
inventario_df.to_parquet(os.path.join(DATA_DIR, "Inventario.parquet"), index=False, compression="snappy")
print("Inventario.parquet guardado")

# ── Ventas por artículo (últimos 30 días) ────────────────────────────────────
query_ventas = """
SELECT
    CodigoSap AS CodArticulo,
    Cliente   AS CodCliente,
    SUM(VentaUnidades) / 30 AS SumUnidades
FROM tableros.t1_datosdashboard
WHERE FechaVenta BETWEEN CURDATE() - INTERVAL 30 DAY AND CURDATE()
AND CodigoSap NOT LIKE '00%%'
GROUP BY Cliente, CodigoSap
"""

ventas_df = pd.read_sql(query_ventas, engine_mysql)
print(f"VentasUnidadesPorArticulo: {len(ventas_df):,} filas")
ventas_df.to_parquet(os.path.join(DATA_DIR, "VentasUnidadesPorArticulo.parquet"), index=False, compression="snappy")
print("VentasUnidadesPorArticulo.parquet guardado")

# ── Inventario agrupado por artículo (base para merges) ──────────────────────
query_inv_art = """
SELECT
    CodigoArticulo AS CodArticulo,
    CodigoCliente  AS CodCliente,
    SUM(Inventario) AS SumInventario
FROM tableros.inventario
WHERE FechaGeneracion = (
    SELECT MAX(FechaGeneracion)
    FROM tableros.inventario
)
AND CodigoArticulo IS NOT NULL
AND CodigoArticulo <> ''
AND CodigoArticulo NOT LIKE '00%%'
AND CodigoArticulo NOT LIKE 'SRV%%'
GROUP BY CodigoArticulo, CodigoCliente
HAVING SumInventario > 0
"""

inv_art_df = pd.read_sql(query_inv_art, engine_mysql)
print(f"InventarioPorArticulo (base): {len(inv_art_df):,} filas")
inv_art_df.to_parquet(os.path.join(DATA_DIR, "InventarioPorArticulo.parquet"), index=False, compression="snappy")
print("InventarioPorArticulo.parquet guardado")

engine_mysql.dispose()

# ── Precios por caja (SAP HANA) ──────────────────────────────────────────────
sql_path = os.path.join(BACKEND_DIR, "Query", "PrecioCajas.sql")
with open(sql_path, "r", encoding="utf-8") as f:
    query_precios = f.read()

precios_df = pd.read_sql(query_precios, engine_hana)
# F11: filter applied in Python instead of wrapping SQL in f-string to avoid injection
precios_df = precios_df[precios_df["Precio"] != -1]
engine_hana.dispose()
print(f"PrecioCajas: {len(precios_df):,} filas")
precios_df.to_parquet(os.path.join(DATA_DIR, "PrecioCajas.parquet"), index=False, compression="snappy")
print("PrecioCajas.parquet guardado")
