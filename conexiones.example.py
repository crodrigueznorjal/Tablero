import os
import pandas as pd

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.dirname(SCRIPTS_DIR)
DATA_DIR    = os.path.join(BACKEND_DIR, "data")

def _parquet(name: str) -> pd.DataFrame:
    return pd.read_parquet(os.path.join(DATA_DIR, name))


# =========================================
# Leer parquets
# =========================================
PrecioCajas               = _parquet("PrecioCajas.parquet")
InventarioPorArticuloBase = _parquet("InventarioPorArticulo.parquet")
VentasUnidadesPorArticulo = _parquet("VentasUnidadesPorArticulo.parquet")

# =========================================
# MERGE 1: Precio vs Inventario (LEFT)
# =========================================
# Filtros ya aplicados en SQL (ConexionesInventarios.py):
#   PrecioCajas          → Precio <> -1
#   InventarioPorArticulo → SumInventario NOT IN (-3, -2, 0)
PrecioVsInventario = PrecioCajas.merge(
    InventarioPorArticuloBase[["CodArticulo", "CodCliente", "SumInventario"]],
    left_on=["Cod. Articulo", "Cod.Cliente"],
    right_on=["CodArticulo", "CodCliente"],
    how="left",
)

PrecioVsInventario = PrecioVsInventario[PrecioVsInventario["SumInventario"].notna()]
PrecioVsInventario = PrecioVsInventario.drop(columns=["CodArticulo", "CodCliente"])
PrecioVsInventario = PrecioVsInventario.rename(columns={"SumInventario": "Inventario"})

out1 = os.path.join(DATA_DIR, "PrecioVsInventario.parquet")
PrecioVsInventario.to_parquet(out1, index=False)
print(f"PrecioVsInventario -> {len(PrecioVsInventario):,} filas | {out1}")
print(PrecioVsInventario.head())

# =========================================
# MERGE 2: InventarioPorArticulo (INNER)
# =========================================
InventarioPorArticulo = VentasUnidadesPorArticulo.merge(
    InventarioPorArticuloBase[["CodArticulo", "CodCliente", "SumInventario"]],
    on=["CodArticulo", "CodCliente"],
    how="inner",
)

InventarioPorArticulo["Dias de Inventario"] = (
    InventarioPorArticulo["SumInventario"].astype(float)
    / InventarioPorArticulo["SumUnidades"].astype(float)
)

# Excluir filas con dias negativos o cero (SumInventario inválido que pasó el HAVING)
InventarioPorArticulo = InventarioPorArticulo[
    InventarioPorArticulo["Dias de Inventario"] > 0
].copy()

InventarioPorArticulo = InventarioPorArticulo.rename(columns={
    "SumUnidades":   "CantVentaDia",
    "SumInventario": "Inventario",
})

d = InventarioPorArticulo["Dias de Inventario"]

InventarioPorArticulo["0 a 6"]   = ((d >= 0)  & (d <= 6)).astype(int)
InventarioPorArticulo["7 a 13"]  = ((d >= 7)  & (d <= 13)).astype(int)
InventarioPorArticulo["14 a 27"] = ((d >= 14) & (d <= 27)).astype(int)
InventarioPorArticulo["28 a 35"] = ((d >= 28) & (d <= 35)).astype(int)
InventarioPorArticulo["36 a 43"] = ((d >= 36) & (d <= 43)).astype(int)
InventarioPorArticulo["44 a 51"] = ((d >= 44) & (d <= 51)).astype(int)
InventarioPorArticulo["mas 52"]  = (d > 51).astype(int)

out2 = os.path.join(DATA_DIR, "InventarioVsVentas.parquet")
InventarioPorArticulo.to_parquet(out2, index=False)
print(f"InventarioVsVentas -> {len(InventarioPorArticulo):,} filas | {out2}")
print(InventarioPorArticulo.head())
