select
T0."CardCode", 
T0."CardName", 
T0."CardFName", 
(Select "SlpName" from "SBO_NORJAL"."OSLP" where "SlpCode" = T0."SlpCode" ) As "KAM",
(select "Descr" from "SBO_NORJAL"."UFD1" where "TableID" = 'OCRD' and "FieldID" = 15 and "FldValue" = T0."U_Canal") As "Canal de Venta",
(select "Descr" from "SBO_NORJAL"."UFD1" where "TableID" = 'OCRD' and "FieldID" = 16 and "FldValue" = T0."U_Negocio") As "Negocio",
(select "Descr" from "SBO_NORJAL"."UFD1" where "TableID" = 'OCRD' and "FieldID" = 17 and "FldValue" = T0."U_TipoVenta") As "Tipo de Venta",
(select "Descr" from "SBO_NORJAL"."UFD1" where "TableID" = 'OCRD' and "FieldID" = 18 and "FldValue" = T0."U_Giro") As "Giro"
from  "SBO_NORJAL"."OCRD" T0 where "CardType" = 'C' and  "U_Naturaleza" = 2 