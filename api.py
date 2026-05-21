Select 
T0."ItemCode",
T0."ItemName", 
T0."FrgnName",
T0."CreateDate" AS "FechaCreacion",
T0."UpdateDate" AS "FechaActualizacion",

(SELECT "Descr" 
 FROM "SBO_NORJAL"."UFD1" 
 WHERE "FieldID" = '9' 
   and "TableID" = 'OITM' 
   and "FldValue" = (
        SELECT N0."U_Clasificacion" 
        FROM "SBO_NORJAL"."OITM" N0 
        WHERE N0."ItemCode" = IFNULL(T0."U_Codigo_Nuevo_SAP",T0."ItemCode")
   )
) AS "U_Clasificacion", 

(SELECT "Descr" 
 FROM "SBO_NORJAL"."UFD1" 
 WHERE "FieldID" = '10' 
   and "TableID" = 'OITM' 
   and "FldValue" = (
        SELECT N0."U_Marca" 
        FROM "SBO_NORJAL"."OITM" N0 
        WHERE N0."ItemCode" = IFNULL(T0."U_Codigo_Nuevo_SAP",T0."ItemCode")
   )
) AS "U_Marca", 

(SELECT "Descr" 
 FROM "SBO_NORJAL"."UFD1" 
 WHERE "FieldID" = '11' 
   and "TableID" = 'OITM' 
   and "FldValue" = (
        SELECT N0."U_Submarca" 
        FROM "SBO_NORJAL"."OITM" N0 
        WHERE N0."ItemCode" = IFNULL(T0."U_Codigo_Nuevo_SAP",T0."ItemCode")
   )
) AS "U_Submarca", 

(SELECT "Descr" 
 FROM "SBO_NORJAL"."UFD1" 
 WHERE "FieldID" = '12' 
   and "TableID" = 'OITM' 
   and "FldValue" = (
        SELECT N0."U_Categoria" 
        FROM "SBO_NORJAL"."OITM" N0 
        WHERE N0."ItemCode" = IFNULL(T0."U_Codigo_Nuevo_SAP",T0."ItemCode")
   )
) AS "U_Categoria", 

(SELECT "Descr" 
 FROM "SBO_NORJAL"."UFD1" 
 WHERE "FieldID" = '13' 
   and "TableID" = 'OITM' 
   and "FldValue" = (
        SELECT N0."U_Subcategoria" 
        FROM "SBO_NORJAL"."OITM" N0 
        WHERE N0."ItemCode" = IFNULL(T0."U_Codigo_Nuevo_SAP",T0."ItemCode")
   )
) AS "U_Subcategoria", 

(SELECT N1."ItmsGrpNam" 
 FROM "SBO_NORJAL"."OITM" N0 
 INNER JOIN "SBO_NORJAL"."OITB" N1 
    ON N0."ItmsGrpCod" = N1."ItmsGrpCod" 
 WHERE N0."ItemCode" = IFNULL(T0."U_Codigo_Nuevo_SAP",T0."ItemCode")
) AS "Grupo", 

(SELECT "Descr" 
 FROM "SBO_NORJAL"."UFD1" 
 WHERE "FieldID" = '15' 
   and "TableID" = 'OITM' 
   and "FldValue" = (
        SELECT N0."U_Canal_Venta" 
        FROM "SBO_NORJAL"."OITM" N0 
        WHERE N0."ItemCode" = IFNULL(T0."U_Codigo_Nuevo_SAP",T0."ItemCode")
   )
) AS "U_Canal_Venta",

(SELECT "Descr" 
 FROM "SBO_NORJAL"."UFD1" 
 WHERE "FieldID" = '23' 
   and "TableID" = 'OITM' 
   and "FldValue" = (
        SELECT N0."U_Status" 
        FROM "SBO_NORJAL"."OITM" N0 
        WHERE N0."ItemCode" = IFNULL(T0."U_Codigo_Nuevo_SAP",T0."ItemCode")
   )
) AS "U_Status",

T0."U_Piezas_Caja" AS "Num Piezas"

from "SBO_NORJAL"."OITM" T0

Where T0."ItemCode" not like '00%' 
and T0."ItemCode" not like 'SRV%'
and T0."ItemCode" not like 'AF%'
and T0."ItemCode" not like 'GL%'
and T0."ItemCode" not like 'SE%'