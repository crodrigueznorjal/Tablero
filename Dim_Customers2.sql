"""
validate_query_refactor.py
==========================
Compara la query refactorizada (JOINs) contra la original (subqueries correlacionadas)
sobre una ventana de fechas fija para verificar que retornan los mismos datos.

Uso:
    py validate_query_refactor.py              # últimos 60 días
    py validate_query_refactor.py 2025-01-01 2025-03-31  # rango manual
"""

import sys
import os
import time
from datetime import datetime, timedelta

import pandas as pd
from sqlalchemy import create_engine, text

CONN = "hana+hdbcli://B1ADMIN:B1AdminH2@192.168.1.201:30015"

# ── Ventana de fechas ─────────────────────────────────────────────────────────
if len(sys.argv) == 3:
    DATE_FROM = sys.argv[1]
    DATE_TO   = sys.argv[2]
else:
    DATE_TO   = datetime.now().strftime("%Y-%m-%d")
    DATE_FROM = (datetime.now() - timedelta(days=60)).strftime("%Y-%m-%d")

DATE_FILTER = f"AND T0.\"DocDate\" BETWEEN '{DATE_FROM}' AND '{DATE_TO}'"
print(f"\nVentana de validación: {DATE_FROM} → {DATE_TO}\n")


# ── Queries ───────────────────────────────────────────────────────────────────

QUERY_ORIGINAL = f"""
SELECT 'NORJAL' AS "Base", T1."LineNum",
IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode") AS "ItemCode",
(SELECT N0."ItemName" FROM "SBO_NORJAL"."OITM" N0 WHERE N0."ItemCode" = IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode")) AS "ItemName",
T0."CardCode", T0."DocNum", T0."DocDate",
(SELECT M0."CardFName" FROM "SBO_NORJAL"."OCRD" M0 WHERE M0."CardCode" = T0."CardCode") AS "CardFName",
(SELECT "Descr" from "SBO_NORJAL"."UFD1" where "FieldID"='10' and "TableID"='OITM' and "FldValue"=(SELECT N0."U_Marca" FROM "SBO_NORJAL"."OITM" N0 WHERE N0."ItemCode"=IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode"))) AS "U_Marca",
CASE WHEN T0."DocCur"='USD' THEN (T0."U_CETCUSD"*T1."PriceBefDi")*T1."Quantity" ELSE T1."PriceBefDi"*T1."Quantity" END AS "FullPrice",
T1."LineTotal" AS "Subtotal", T1."Quantity" AS "canidad"
FROM "SBO_NORJAL"."OINV" T0
INNER JOIN "SBO_NORJAL"."INV1" T1 ON T1."DocEntry"=T0."DocEntry"
INNER JOIN "SBO_NORJAL"."OITM" T2 ON T2."ItemCode"=T1."ItemCode"
INNER JOIN "SBO_NORJAL"."OCRD" T3 ON T0."CardCode"=T3."CardCode"
WHERE (T0."CANCELED"='N' OR T0."U_refactura"='1')
AND T3."U_Naturaleza"='2' AND T1."WhsCode"<>'MNR'
AND T0."Series"<>(SELECT N0."Series" FROM "SBO_NORJAL"."NNM1" N0 WHERE N0."SeriesName"='RF' AND N0."ObjectCode"=13)
AND T1."DiscPrcnt"<99 AND T0."U_Tableros"<>'2'
{DATE_FILTER}

UNION

SELECT 'GALLETERA', T1."LineNum",
IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode"),
(SELECT N0."ItemName" FROM "SBO_NORJAL"."OITM" N0 WHERE N0."ItemCode"=IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode")),
T0."CardCode", T0."DocNum", T0."DocDate",
(SELECT M0."CardFName" FROM "SBO_NORJAL"."OCRD" M0 WHERE M0."CardCode"=T0."CardCode"),
(SELECT "Descr" from "SBO_NORJAL"."UFD1" where "FieldID"='10' and "TableID"='OITM' and "FldValue"=(SELECT N0."U_Marca" FROM "SBO_NORJAL"."OITM" N0 WHERE N0."ItemCode"=IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode"))),
T1."Quantity"*T1."PriceBefDi", T1."LineTotal", T1."Quantity"
FROM "SBO_GALLETERA"."OINV" T0
INNER JOIN "SBO_GALLETERA"."INV1" T1 ON T1."DocEntry"=T0."DocEntry"
INNER JOIN "SBO_GALLETERA"."OITM" T2 ON T2."ItemCode"=T1."ItemCode"
INNER JOIN "SBO_GALLETERA"."OCRD" T3 ON T0."CardCode"=T3."CardCode"
WHERE T0."CANCELED"='N' AND T3."U_Naturaleza"='2' AND T1."WhsCode"<>'MNR'
AND T0."Series"<>(SELECT N0."Series" FROM "SBO_GALLETERA"."NNM1" N0 WHERE N0."SeriesName"='RF' AND N0."ObjectCode"=13)
AND T0."U_Tableros"<>'2'
{DATE_FILTER}

UNION

SELECT 'LESTER', T1."LineNum",
IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode"),
(SELECT N0."ItemName" FROM "SBO_NORJAL"."OITM" N0 WHERE N0."ItemCode"=IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode")),
T0."CardCode", T0."DocNum", T0."DocDate",
(SELECT M0."CardFName" FROM "SBO_NORJAL"."OCRD" M0 WHERE M0."CardCode"=T0."CardCode"),
(SELECT "Descr" from "SBO_NORJAL"."UFD1" where "FieldID"='10' and "TableID"='OITM' and "FldValue"=(SELECT N0."U_Marca" FROM "SBO_NORJAL"."OITM" N0 WHERE N0."ItemCode"=IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode"))),
T1."Quantity"*T1."PriceBefDi", T1."LineTotal", T1."Quantity"
FROM "SBO_LESTER"."OINV" T0
INNER JOIN "SBO_LESTER"."INV1" T1 ON T1."DocEntry"=T0."DocEntry"
INNER JOIN "SBO_LESTER"."OITM" T2 ON T2."ItemCode"=T1."ItemCode"
INNER JOIN "SBO_LESTER"."OCRD" T3 ON T0."CardCode"=T3."CardCode"
WHERE (T0."CANCELED"='N' OR T0."U_refactura"='1')
AND T3."U_Naturaleza"='2' AND T1."WhsCode"<>'MNR'
AND T0."Series"<>(SELECT N0."Series" FROM "SBO_LESTER"."NNM1" N0 WHERE N0."SeriesName"='RF' AND N0."ObjectCode"=13)
AND T0."U_Tableros"<>'2'
{DATE_FILTER}

UNION

SELECT 'MEXICO', T1."LineNum",
IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode"),
(SELECT N0."ItemName" FROM "SBO_NORJAL"."OITM" N0 WHERE N0."ItemCode"=IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode")),
T0."CardCode", T0."DocNum", T0."DocDate",
(SELECT M0."CardFName" FROM "SBO_NORJAL"."OCRD" M0 WHERE M0."CardCode"=T0."CardCode"),
(SELECT "Descr" from "SBO_NORJAL"."UFD1" where "FieldID"='10' and "TableID"='OITM' and "FldValue"=(SELECT N0."U_Marca" FROM "SBO_NORJAL"."OITM" N0 WHERE N0."ItemCode"=IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode"))),
T1."Quantity"*T1."PriceBefDi", T1."LineTotal", T1."Quantity"
FROM "SBO_MEXICOPRODUCTSTNR"."OINV" T0
INNER JOIN "SBO_MEXICOPRODUCTSTNR"."INV1" T1 ON T1."DocEntry"=T0."DocEntry"
INNER JOIN "SBO_MEXICOPRODUCTSTNR"."OITM" T2 ON T2."ItemCode"=T1."ItemCode"
INNER JOIN "SBO_MEXICOPRODUCTSTNR"."OCRD" T3 ON T0."CardCode"=T3."CardCode"
WHERE T0."CANCELED"='N' AND T1."WhsCode"<>'MNR'
AND T0."Series"<>(SELECT N0."Series" FROM "SBO_MEXICOPRODUCTSTNR"."NNM1" N0 WHERE N0."SeriesName"='RF' AND N0."ObjectCode"=13)
AND T0."U_Tableros"<>'2'
{DATE_FILTER}

UNION

SELECT 'SOLUCIONES', T1."LineNum",
IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode"),
(SELECT N0."ItemName" FROM "SBO_NORJAL"."OITM" N0 WHERE N0."ItemCode"=IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode")),
T0."CardCode", T0."DocNum", T0."DocDate",
(SELECT M0."CardFName" FROM "SBO_NORJAL"."OCRD" M0 WHERE M0."CardCode"=T0."CardCode"),
(SELECT "Descr" from "SBO_NORJAL"."UFD1" where "FieldID"='10' and "TableID"='OITM' and "FldValue"=(SELECT N0."U_Marca" FROM "SBO_NORJAL"."OITM" N0 WHERE N0."ItemCode"=IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode"))),
T1."Quantity"*T1."PriceBefDi", T1."LineTotal", T1."Quantity"
FROM "SBO_SOLINTEGRALES"."OINV" T0
INNER JOIN "SBO_SOLINTEGRALES"."INV1" T1 ON T1."DocEntry"=T0."DocEntry"
INNER JOIN "SBO_SOLINTEGRALES"."OITM" T2 ON T2."ItemCode"=T1."ItemCode"
INNER JOIN "SBO_SOLINTEGRALES"."OCRD" T3 ON T0."CardCode"=T3."CardCode"
WHERE T0."CANCELED"='N' AND T1."WhsCode"<>'MNR'
AND T0."Series"<>(SELECT N0."Series" FROM "SBO_SOLINTEGRALES"."NNM1" N0 WHERE N0."SeriesName"='RF' AND N0."ObjectCode"=13)
AND T0."U_Tableros"<>'2'
{DATE_FILTER}
"""

QUERY_REFACTORED = f"""
SELECT 'NORJAL' AS "Base", T1."LineNum",
IFNULL(T2."U_Codigo_Nuevo_SAP", T2."ItemCode") AS "ItemCode",
DI."ItemName", T0."CardCode", T0."DocNum", T0."DocDate",
CL."CardFName", F10."Descr" AS "U_Marca",
CASE WHEN T0."DocCur"='USD' THEN (T0."U_CETCUSD"*T1."PriceBefDi")*T1."Quantity"
     ELSE T1."PriceBefDi"*T1."Quantity" END AS "FullPrice",
T1."LineTotal" AS "Subtotal", T1."Quantity" AS "canidad"
FROM "SBO_NORJAL"."OINV" T0
INNER JOIN "SBO_NORJAL"."INV1" T1 ON T1."DocEntry"=T0."DocEntry"
INNER JOIN "SBO_NORJAL"."OITM" T2 ON T2."ItemCode"=T1."ItemCode"
INNER JOIN "SBO_NORJAL"."OCRD" T3 ON T0."CardCode"=T3."CardCode"
LEFT  JOIN "SBO_NORJAL"."OITM" DI  ON DI."ItemCode"=IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode")
LEFT  JOIN "SBO_NORJAL"."OCRD" CL  ON CL."CardCode"=T0."CardCode"
LEFT  JOIN "SBO_NORJAL"."UFD1" F10 ON F10."TableID"='OITM' AND F10."FieldID"='10' AND F10."FldValue"=DI."U_Marca"
WHERE (T0."CANCELED"='N' OR T0."U_refactura"='1')
AND T3."U_Naturaleza"='2' AND T1."WhsCode"<>'MNR'
AND T0."Series"<>(SELECT N0."Series" FROM "SBO_NORJAL"."NNM1" N0 WHERE N0."SeriesName"='RF' AND N0."ObjectCode"=13)
AND T1."DiscPrcnt"<99 AND T0."U_Tableros"<>'2'
{DATE_FILTER}

UNION

SELECT 'GALLETERA', T1."LineNum",
IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode"),
DI."ItemName", T0."CardCode", T0."DocNum", T0."DocDate",
CL."CardFName", F10."Descr",
T1."Quantity"*T1."PriceBefDi", T1."LineTotal", T1."Quantity"
FROM "SBO_GALLETERA"."OINV" T0
INNER JOIN "SBO_GALLETERA"."INV1" T1 ON T1."DocEntry"=T0."DocEntry"
INNER JOIN "SBO_GALLETERA"."OITM" T2 ON T2."ItemCode"=T1."ItemCode"
INNER JOIN "SBO_GALLETERA"."OCRD" T3 ON T0."CardCode"=T3."CardCode"
LEFT  JOIN "SBO_NORJAL"."OITM" DI  ON DI."ItemCode"=IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode")
LEFT  JOIN "SBO_NORJAL"."OCRD" CL  ON CL."CardCode"=T0."CardCode"
LEFT  JOIN "SBO_NORJAL"."UFD1" F10 ON F10."TableID"='OITM' AND F10."FieldID"='10' AND F10."FldValue"=DI."U_Marca"
WHERE T0."CANCELED"='N' AND T3."U_Naturaleza"='2' AND T1."WhsCode"<>'MNR'
AND T0."Series"<>(SELECT N0."Series" FROM "SBO_GALLETERA"."NNM1" N0 WHERE N0."SeriesName"='RF' AND N0."ObjectCode"=13)
AND T0."U_Tableros"<>'2'
{DATE_FILTER}

UNION

SELECT 'LESTER', T1."LineNum",
IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode"),
DI."ItemName", T0."CardCode", T0."DocNum", T0."DocDate",
CL."CardFName", F10."Descr",
T1."Quantity"*T1."PriceBefDi", T1."LineTotal", T1."Quantity"
FROM "SBO_LESTER"."OINV" T0
INNER JOIN "SBO_LESTER"."INV1" T1 ON T1."DocEntry"=T0."DocEntry"
INNER JOIN "SBO_LESTER"."OITM" T2 ON T2."ItemCode"=T1."ItemCode"
INNER JOIN "SBO_LESTER"."OCRD" T3 ON T0."CardCode"=T3."CardCode"
LEFT  JOIN "SBO_NORJAL"."OITM" DI  ON DI."ItemCode"=IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode")
LEFT  JOIN "SBO_NORJAL"."OCRD" CL  ON CL."CardCode"=T0."CardCode"
LEFT  JOIN "SBO_NORJAL"."UFD1" F10 ON F10."TableID"='OITM' AND F10."FieldID"='10' AND F10."FldValue"=DI."U_Marca"
WHERE (T0."CANCELED"='N' OR T0."U_refactura"='1')
AND T3."U_Naturaleza"='2' AND T1."WhsCode"<>'MNR'
AND T0."Series"<>(SELECT N0."Series" FROM "SBO_LESTER"."NNM1" N0 WHERE N0."SeriesName"='RF' AND N0."ObjectCode"=13)
AND T0."U_Tableros"<>'2'
{DATE_FILTER}

UNION

SELECT 'MEXICO', T1."LineNum",
IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode"),
DI."ItemName", T0."CardCode", T0."DocNum", T0."DocDate",
CL."CardFName", F10."Descr",
T1."Quantity"*T1."PriceBefDi", T1."LineTotal", T1."Quantity"
FROM "SBO_MEXICOPRODUCTSTNR"."OINV" T0
INNER JOIN "SBO_MEXICOPRODUCTSTNR"."INV1" T1 ON T1."DocEntry"=T0."DocEntry"
INNER JOIN "SBO_MEXICOPRODUCTSTNR"."OITM" T2 ON T2."ItemCode"=T1."ItemCode"
INNER JOIN "SBO_MEXICOPRODUCTSTNR"."OCRD" T3 ON T0."CardCode"=T3."CardCode"
LEFT  JOIN "SBO_NORJAL"."OITM" DI  ON DI."ItemCode"=IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode")
LEFT  JOIN "SBO_NORJAL"."OCRD" CL  ON CL."CardCode"=T0."CardCode"
LEFT  JOIN "SBO_NORJAL"."UFD1" F10 ON F10."TableID"='OITM' AND F10."FieldID"='10' AND F10."FldValue"=DI."U_Marca"
WHERE T0."CANCELED"='N' AND T1."WhsCode"<>'MNR'
AND T0."Series"<>(SELECT N0."Series" FROM "SBO_MEXICOPRODUCTSTNR"."NNM1" N0 WHERE N0."SeriesName"='RF' AND N0."ObjectCode"=13)
AND T0."U_Tableros"<>'2'
{DATE_FILTER}

UNION

SELECT 'SOLUCIONES', T1."LineNum",
IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode"),
DI."ItemName", T0."CardCode", T0."DocNum", T0."DocDate",
CL."CardFName", F10."Descr",
T1."Quantity"*T1."PriceBefDi", T1."LineTotal", T1."Quantity"
FROM "SBO_SOLINTEGRALES"."OINV" T0
INNER JOIN "SBO_SOLINTEGRALES"."INV1" T1 ON T1."DocEntry"=T0."DocEntry"
INNER JOIN "SBO_SOLINTEGRALES"."OITM" T2 ON T2."ItemCode"=T1."ItemCode"
INNER JOIN "SBO_SOLINTEGRALES"."OCRD" T3 ON T0."CardCode"=T3."CardCode"
LEFT  JOIN "SBO_NORJAL"."OITM" DI  ON DI."ItemCode"=IFNULL(T2."U_Codigo_Nuevo_SAP",T2."ItemCode")
LEFT  JOIN "SBO_NORJAL"."OCRD" CL  ON CL."CardCode"=T0."CardCode"
LEFT  JOIN "SBO_NORJAL"."UFD1" F10 ON F10."TableID"='OITM' AND F10."FieldID"='10' AND F10."FldValue"=DI."U_Marca"
WHERE T0."CANCELED"='N' AND T1."WhsCode"<>'MNR'
AND T0."Series"<>(SELECT N0."Series" FROM "SBO_SOLINTEGRALES"."NNM1" N0 WHERE N0."SeriesName"='RF' AND N0."ObjectCode"=13)
AND T0."U_Tableros"<>'2'
{DATE_FILTER}
"""


# ── Helpers ───────────────────────────────────────────────────────────────────

def sep(title=""):
    print(f"\n{'─'*60}")
    if title:
        print(f"  {title}")
        print(f"{'─'*60}")

def check(label, old_val, new_val, tol=0.001):
    match = abs(old_val - new_val) / max(abs(old_val), 1) <= tol if isinstance(old_val, float) else old_val == new_val
    status = "OK  " if match else "DIFF"
    print(f"  [{status}] {label:35s}  OLD={old_val:>15}  NEW={new_val:>15}")
    return match


# ── Main ──────────────────────────────────────────────────────────────────────

def run_query(label, sql, engine):
    sep(f"Ejecutando {label}...")
    t0 = time.time()
    try:
        with engine.connect() as conn:
            df = pd.read_sql(sql, conn)
        elapsed = time.time() - t0
        print(f"  Filas: {len(df):,}  Tiempo: {elapsed:.1f}s", flush=True)
        return df, elapsed
    except Exception as exc:
        elapsed = time.time() - t0
        print(f"  ERROR ({elapsed:.1f}s): {exc}", flush=True)
        import traceback; traceback.print_exc()
        return None, elapsed


def main():
    print("  Probando conexión a HANA...", flush=True)
    try:
        engine = create_engine(CONN)
        with engine.connect() as conn:
            conn.execute(text("SELECT 1 FROM DUMMY"))
        print("  Conexión OK\n", flush=True)
    except Exception as exc:
        print(f"  FALLO DE CONEXIÓN: {exc}", flush=True)
        import traceback; traceback.print_exc()
        return

    passes = []

    old, t_old = run_query("ORIGINAL (subqueries correlacionadas)", QUERY_ORIGINAL, engine)
    new, t_new = run_query("REFACTORIZADA (JOINs)", QUERY_REFACTORED, engine)
    engine.dispose()

    if old is None or new is None:
        print("\n  No se puede comparar — una de las queries falló.", flush=True)
        return

    speedup = t_old / t_new if t_new > 0 else 0
    print(f"\n  Speedup: {speedup:.1f}x más rápida", flush=True)

    sep("COMPARACIÓN DE RESULTADOS")

    # 1. Row counts por Base
    print("\n  Filas por empresa:")
    for base in sorted(set(old["Base"].unique()) | set(new["Base"].unique())):
        o = int((old["Base"] == base).sum())
        n = int((new["Base"] == base).sum())
        passes.append(check(f"  rows {base}", o, n))

    # 2. Totales financieros
    print("\n  Totales financieros:")
    for col in ["FullPrice", "Subtotal", "canidad"]:
        if col in old.columns and col in new.columns:
            o_sum = float(pd.to_numeric(old[col], errors="coerce").sum())
            n_sum = float(pd.to_numeric(new[col], errors="coerce").sum())
            passes.append(check(f"  SUM({col})", round(o_sum, 2), round(n_sum, 2), tol=0.0001))

    # 3. Cardinalidades
    print("\n  Cardinalidades (unique):")
    for col in ["ItemCode", "CardCode", "DocNum"]:
        if col in old.columns and col in new.columns:
            passes.append(check(f"  DISTINCT {col}", old[col].nunique(), new[col].nunique()))

    # 4. Valores de dimensión — muestra de U_Marca por empresa
    print("\n  Muestra U_Marca (top 5 por NORJAL):")
    for df_name, df in [("OLD", old), ("NEW", new)]:
        top = df[df["Base"] == "NORJAL"]["U_Marca"].value_counts().head(5)
        print(f"    {df_name}: {dict(top)}")

    # 5. Diff de DocNums — ¿hay documentos que aparecen en uno pero no en otro?
    print("\n  Documentos exclusivos (muestra 5):")
    old_keys = set(zip(old["Base"], old["DocNum"].astype(str), old["LineNum"].astype(str)))
    new_keys = set(zip(new["Base"], new["DocNum"].astype(str), new["LineNum"].astype(str)))
    only_old = list(old_keys - new_keys)[:5]
    only_new = list(new_keys - old_keys)[:5]
    passes.append(check("  Solo en ORIGINAL", len(only_old), 0))
    passes.append(check("  Solo en REFACT  ", len(only_new), 0))
    if only_old:
        print(f"    Solo en original (muestra): {only_old}")
    if only_new:
        print(f"    Solo en refact   (muestra): {only_new}")

    sep("RESULTADO FINAL")
    total   = len(passes)
    ok      = sum(passes)
    failed  = total - ok
    result  = "PASS" if failed == 0 else "FAIL"
    print(f"\n  {result}  —  {ok}/{total} checks OK\n")
    if failed > 0:
        print("  Hay diferencias. Revisá los DIFF arriba antes de correr refresh_now.")
    else:
        print("  Queries producen los mismos datos. Podés correr refresh_now con seguridad.")
    print()


if __name__ == "__main__":
    try:
        main()
    except BaseException as exc:
        import traceback
        print(f"\nCRASH no capturado: {type(exc).__name__}: {exc}", flush=True)
        traceback.print_exc()
