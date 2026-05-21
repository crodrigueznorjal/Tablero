-- Sell IN — query slim: solo columnas transaccionales.
-- ItemName, Marca, KAM, Categoria, etc. se enriquecen en Python
-- desde dim_products y dim_customers (parquets locales).
-- Esto elimina ~11 JOINs por empresa (55+ subqueries en total).

-- ── NORJAL ──────────────────────────────────────────────────────────────────
SELECT
    IFNULL(T2."U_Codigo_Nuevo_SAP", T2."ItemCode") AS "ItemCode",
    T0."CardCode",
    T0."DocNum",
    T0."DocDate",
    T1."Quantity"   AS "canidad",
    CASE WHEN T0."DocCur"='USD'
         THEN (T0."U_CETCUSD" * T1."PriceBefDi") * T1."Quantity"
         ELSE T1."PriceBefDi" * T1."Quantity" END   AS "FullPrice",
    ENT."CityS"     AS "Cuidad"
FROM       "SBO_NORJAL"."OINV"  T0
INNER JOIN "SBO_NORJAL"."INV1"  T1  ON T1."DocEntry" = T0."DocEntry"
INNER JOIN "SBO_NORJAL"."OITM"  T2  ON T2."ItemCode" = T1."ItemCode"
INNER JOIN "SBO_NORJAL"."OCRD"  T3  ON T0."CardCode" = T3."CardCode"
LEFT  JOIN "SBO_NORJAL"."INV12" ENT ON ENT."DocEntry"= T0."DocEntry"
WHERE (T0."CANCELED" = 'N' OR T0."U_refactura" = '1')
  AND T3."U_Naturaleza" = '2'
  AND T1."WhsCode" <> 'MNR'
  AND T0."Series" <> (SELECT N0."Series" FROM "SBO_NORJAL"."NNM1" N0 WHERE N0."SeriesName" = 'RF' AND N0."ObjectCode" = 13)
  AND T1."DiscPrcnt" < 99
  AND T0."U_Tableros" <> '2'

UNION ALL

-- ── GALLETERA ────────────────────────────────────────────────────────────────
SELECT
    IFNULL(T2."U_Codigo_Nuevo_SAP", T2."ItemCode"),
    T0."CardCode",
    T0."DocNum",
    T0."DocDate",
    T1."Quantity",
    T1."PriceBefDi" * T1."Quantity",
    ENT."CityS"
FROM       "SBO_GALLETERA"."OINV"  T0
INNER JOIN "SBO_GALLETERA"."INV1"  T1  ON T1."DocEntry" = T0."DocEntry"
INNER JOIN "SBO_GALLETERA"."OITM"  T2  ON T2."ItemCode" = T1."ItemCode"
INNER JOIN "SBO_GALLETERA"."OCRD"  T3  ON T0."CardCode" = T3."CardCode"
LEFT  JOIN "SBO_GALLETERA"."INV12" ENT ON ENT."DocEntry"= T0."DocEntry"
WHERE T0."CANCELED" = 'N'
  AND T3."U_Naturaleza" = '2'
  AND T1."WhsCode" <> 'MNR'
  AND T0."Series" <> (SELECT N0."Series" FROM "SBO_GALLETERA"."NNM1" N0 WHERE N0."SeriesName" = 'RF' AND N0."ObjectCode" = 13)
  AND T0."U_Tableros" <> '2'

UNION ALL

-- ── LESTER ───────────────────────────────────────────────────────────────────
SELECT
    IFNULL(T2."U_Codigo_Nuevo_SAP", T2."ItemCode"),
    T0."CardCode",
    T0."DocNum",
    T0."DocDate",
    T1."Quantity",
    T1."PriceBefDi" * T1."Quantity",
    ENT."CityS"
FROM       "SBO_LESTER"."OINV"  T0
INNER JOIN "SBO_LESTER"."INV1"  T1  ON T1."DocEntry" = T0."DocEntry"
INNER JOIN "SBO_LESTER"."OITM"  T2  ON T2."ItemCode" = T1."ItemCode"
INNER JOIN "SBO_LESTER"."OCRD"  T3  ON T0."CardCode" = T3."CardCode"
LEFT  JOIN "SBO_LESTER"."INV12" ENT ON ENT."DocEntry"= T0."DocEntry"
WHERE (T0."CANCELED" = 'N' OR T0."U_refactura" = '1')
  AND T3."U_Naturaleza" = '2'
  AND T1."WhsCode" <> 'MNR'
  AND T0."Series" <> (SELECT N0."Series" FROM "SBO_LESTER"."NNM1" N0 WHERE N0."SeriesName" = 'RF' AND N0."ObjectCode" = 13)
  AND T0."U_Tableros" <> '2'

UNION ALL

-- ── MEXICO ───────────────────────────────────────────────────────────────────
SELECT
    IFNULL(T2."U_Codigo_Nuevo_SAP", T2."ItemCode"),
    T0."CardCode",
    T0."DocNum",
    T0."DocDate",
    T1."Quantity",
    T1."PriceBefDi" * T1."Quantity",
    ENT."CityS"
FROM       "SBO_MEXICOPRODUCTSTNR"."OINV"  T0
INNER JOIN "SBO_MEXICOPRODUCTSTNR"."INV1"  T1  ON T1."DocEntry" = T0."DocEntry"
INNER JOIN "SBO_MEXICOPRODUCTSTNR"."OITM"  T2  ON T2."ItemCode" = T1."ItemCode"
INNER JOIN "SBO_MEXICOPRODUCTSTNR"."OCRD"  T3  ON T0."CardCode" = T3."CardCode"
LEFT  JOIN "SBO_MEXICOPRODUCTSTNR"."INV12" ENT ON ENT."DocEntry"= T0."DocEntry"
WHERE T0."CANCELED" = 'N'
  AND T1."WhsCode" <> 'MNR'
  AND T0."Series" <> (SELECT N0."Series" FROM "SBO_MEXICOPRODUCTSTNR"."NNM1" N0 WHERE N0."SeriesName" = 'RF' AND N0."ObjectCode" = 13)
  AND T0."U_Tableros" <> '2'

UNION ALL

-- ── SOLUCIONES ───────────────────────────────────────────────────────────────
SELECT
    IFNULL(T2."U_Codigo_Nuevo_SAP", T2."ItemCode"),
    T0."CardCode",
    T0."DocNum",
    T0."DocDate",
    T1."Quantity",
    T1."PriceBefDi" * T1."Quantity",
    ENT."CityS"
FROM       "SBO_SOLINTEGRALES"."OINV"  T0
INNER JOIN "SBO_SOLINTEGRALES"."INV1"  T1  ON T1."DocEntry" = T0."DocEntry"
INNER JOIN "SBO_SOLINTEGRALES"."OITM"  T2  ON T2."ItemCode" = T1."ItemCode"
INNER JOIN "SBO_SOLINTEGRALES"."OCRD"  T3  ON T0."CardCode" = T3."CardCode"
LEFT  JOIN "SBO_SOLINTEGRALES"."INV12" ENT ON ENT."DocEntry"= T0."DocEntry"
WHERE T0."CANCELED" = 'N'
  AND T1."WhsCode" <> 'MNR'
  AND T0."Series" <> (SELECT N0."Series" FROM "SBO_SOLINTEGRALES"."NNM1" N0 WHERE N0."SeriesName" = 'RF' AND N0."ObjectCode" = 13)
  AND T0."U_Tableros" <> '2'
