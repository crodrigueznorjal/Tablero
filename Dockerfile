# Dashboard Norjal — Referencia de Proyecto

## Stack

- **Backend**: FastAPI + Python 3.11, archivos `.parquet` (snappy) como caché de datos, `pandas` para procesamiento
- **Frontend**: Un solo archivo HTML (`frontend/dashboard-preview.html`) con React + Babel compilado en el browser (sin build step). JSX inline. CSS en `<style>` tag. Sin npm, sin webpack.
- **Bases de datos**: MySQL (`tableros`) + SAP HANA (`SBO_NORJAL`)
- **Parquets**: se generan con scripts en `backend/scripts/` y se guardan en `backend/data/`

## Estructura de archivos

```
dashboard/
  backend/
    api.py                          ← FastAPI app, todos los endpoints
    scripts/
      ConexionesInventarios.py      ← Descarga MySQL + HANA → parquets raw
      MergesInventarios.py          ← Combina parquets → InventarioVsVentas.parquet
    data/
      Inventario.parquet            ← Stock actual (toda la foto, ~3k filas)
      InventarioPorArticulo.parquet ← Stock agrupado por artículo×cliente
      VentasUnidadesPorArticulo.parquet ← Velocidad diaria promedio 30d
      InventarioVsVentas.parquet    ← INNER JOIN: artículos con inv Y ventas, con flags de rango
      PrecioVsInventario.parquet    ← LEFT JOIN: precios × inventario para KPI valor
      PrecioCajas.parquet           ← Precios por caja desde SAP HANA
      dim_products.parquet          ← ItemCode, ItemName, U_Marca, U_Categoria, etc.
      dim_customers.parquet         ← CardCode, CardFName (nombre corto cadena)
  frontend/
    dashboard-preview.html          ← TODA la UI en un solo archivo
  documentacion-dashboard.html     ← Docs HTML interactiva
  CLAUDE.md                        ← Este archivo
```

## Columnas importantes en parquets

### Inventario.parquet
`CodigoArticulo, CodigoCliente, Inventario, FechaGeneracion, Anio, Mes, Semana, NoTienda`

### InventarioVsVentas.parquet (= enriched en API)
`CodArticulo, CodCliente, CantVentaDia (=SumUnidades/30), Inventario (=SumInventario), Dias de Inventario, [0 a 6, 7 a 13, 14 a 27, 28 a 35, 36 a 43, 44 a 51, mas 52] (flags 0/1), ItemName, U_Marca, U_Submarca, U_Categoria, U_Subcategoria, CardFName`

## Estado en memoria (api.py)

```python
_state      # Sell IN
_state_so   # Sell OUT — _state_so["df"] tiene cols: Ano, Sem, codigoSap (o ItemCode), QTY (o VentaUnidades)
_state_inv  # Inventarios — _state_inv["data"] tiene: kpis, donuts, termometro, termometro_products, tactics, top_products, bottom_products
```

## Endpoints principales

| Endpoint | Propósito |
|---|---|
| `GET /api/inventario/aggregate` | JSON completo del módulo Inventarios |
| `GET /api/inventario/product-metrics` | Días inv + días de conversión por artículo |
| `GET /api/sell-out/aggregate` | Datos Sell OUT con filtros |
| `GET /api/sell-in/aggregate` | Datos Sell IN con filtros |
| `POST /api/refresh-now` | Fuerza recarga de todos los datos |

## Componentes Frontend — Módulo Inventarios

| Componente | Qué hace |
|---|---|
| `InventarioSection` | Contenedor principal. Maneja `selRange` (rango seleccionado compartido) |
| `InvKR` | 3 KPI cards: Total unidades, Días promedio, Valor $ |
| `InvTh` | Barra segmentada horizontal, 7 rangos. Props: `data, prods, t, onSelect`. Click → llama `onSelect(rangeKey)` |
| `InvTactics` | Panel diagnóstico. Props: `tactics, range, t`. Muestra tag chips + táctica dominante + tabla scrollable |
| `InvDo` | Donuts concéntricos SVG (Marca/Categoría/Cadena). `_pxy` y `_dslice` helpers para arcos |
| `InvTop` | Top 10 + Bottom 10 artículos por inventario |

## Layout actual InventarioSection

```
Row 1: [InvTh — 3fr] [InvTactics — 2fr]   ← height: 420px fijo en ambos
Row 2: [InvDo — 1fr] [InvTop — 2fr]
KPIs arriba de todo
```

## Lógica de diagnóstico (tactics)

Se computa en `_load_inventario()` en `api.py`, después del bloque `termometro_products`.

**SO trend**: compara `so_last4` (últimas 4 semanas) vs `so_prev4` (semanas 5–8). Si `last4 < prev4 × 0.7` → "bajando". Si `last4 < 1` → "cero". Else → "estable".

**Tag logic** (función `_tag`):
1. `vel < 0.05 AND last4 < 1 AND prev4 < 1` → **STOCK MUERTO** (gris `#6B7280`)
2. `vel < 0.05` → **VENTA DETENIDA** (rojo `#EF4444`)
3. `dias > 35 AND last4 < prev4 × 0.7` → **CAÍDA DE DEMANDA** (púrpura `#8B5CF6`)
4. `dias > 35` (SO estable) → **SOBRECOMPRA** (naranja `#F97316`)
5. fallback → **VENTA LENTA** (ámbar `#F59E0B`)

**Limitación conocida**: SOBRECOMPRA real requeriría comparar PO contra velocidad al momento de comprar (no tenemos POs de SAP). Lo que detectamos es el síntoma más probable.

## Gotchas técnicos importantes

- `InvTh` tiene `onSelect` prop — al hacer click en un segmento llama `onSelect(rangeKey)`. El estado `selRange` vive en `InventarioSection` y se pasa a `InvTactics`.
- Los donuts se calculan desde `Inventario.parquet` (full) NO desde `enriched` (que es INNER JOIN y excluye artículos sin ventas). Crítico: si se usa `enriched` para donuts, las unidades no coinciden con el KPI total.
- `height: 420px` fijo en las cards de `InvTh` e `InvTactics` — necesario para que el scroll interno funcione. Sin altura fija, el grid row crece con el contenido y el overflow:hidden no tiene efecto.
- `TAG_META` vive fuera del componente `InvTactics` (nivel de módulo) para no recrearse en cada render.
- `InventarioVsVentas.parquet` renombra: `SumUnidades → CantVentaDia`, `SumInventario → Inventario`. Siempre usar esos nombres en la API.
- SO dataframe columns: `"codigoSap"` (si existe) o `"ItemCode"` para artículo; `"QTY"` (si existe) o `"VentaUnidades"` para cantidad.

## Qué datos adicionales mejorarían Inventarios

| Dato | Fuente probable | Para qué serviría |
|---|---|---|
| Órdenes de compra (OPOR/POR1) | SAP HANA | SOBRECOMPRA real: qty ordenada vs velocidad al momento de la orden |
| Fecha de vencimiento por artículo | SAP HANA / OITM | Priorizar liquidación de artículos que expiran pronto |
| Historial de precios | SAP HANA | Distinguir CAÍDA DE DEMANDA por cambio de precio vs competencia |
| Inventario por tienda individual | OXXO/HEB reportes | Redistribución específica tienda a tienda, no solo por cadena |
| Lead time por proveedor | SAP HANA / tabla compras | Calcular safety stock óptimo real en lugar del genérico 28–35d |
| σ (desviación estándar) de demanda | Calculable desde SO histórico | Artículos con alta variabilidad necesitan más días de safety stock |
| Historial de devoluciones | SAP HANA (ORDN/RDN1) | Detectar artículos que regresan de tiendas antes de que impacten inventario |

## Convenciones de código

- Funciones React en una sola línea cuando sea posible (el HTML es un archivo monolítico)
- `FN(n)` = format number, `F$(n)` = format currency (funciones helper globales)
- `Tp` = componente Tooltip genérico — props: `x, y, c (content), t`
- `FullscreenWrapper` acepta `xStyle={}` para override de altura — usar con `height:Xpx, overflow:"hidden", display:"flex", flexDirection:"column", boxSizing:"border-box"` para cards con scroll interno
- No usar `apply(axis=1)` en pandas sobre datasets grandes — siempre vectorizar con `.isin()`, `.map()`, operaciones en columnas enteras
