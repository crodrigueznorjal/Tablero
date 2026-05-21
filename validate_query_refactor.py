from sqlalchemy import create_engine, text
import pandas as pd, datetime

e = create_engine('mysql+pymysql://norjal101:Norjal.2026@192.168.1.199:3306/tableros')
hoy = datetime.date.today()
f30 = hoy - datetime.timedelta(days=30)

with e.connect() as c:
    r = c.execute(text('SELECT MAX(FechaGeneracion) FROM inventario'))
    print('MAX FechaGeneracion inventario:', r.fetchone()[0])

    r2 = c.execute(text(
        'SELECT CodigoArticulo, CodigoCliente, SUM(Inventario) as inv '
        'FROM inventario WHERE FechaGeneracion=(SELECT MAX(FechaGeneracion) FROM inventario) '
        'AND CodigoArticulo=:cod GROUP BY CodigoArticulo, CodigoCliente'
    ), {'cod': '11040204043'})
    rows = r2.fetchall()
    print('Inventario 11040204043:', rows if rows else '(sin datos)')

    r3 = c.execute(text(
        'SELECT CodigoSap, Cliente, SUM(VentaUnidades)/30.0 as vel, COUNT(DISTINCT FechaVenta) as n_dias '
        'FROM t1_datosdashboard '
        'WHERE CodigoSap=:cod AND FechaVenta BETWEEN :a AND :b '
        'GROUP BY CodigoSap, Cliente'
    ), {'cod': '11040204043', 'a': str(f30), 'b': str(hoy)})
    rows2 = r3.fetchall()
    print('Velocidad 11040204043 por cliente:')
    for row in rows2:
        print(' ', tuple(row))

    # Check parquet too
    df = pd.read_parquet('data/InventarioVsVentas.parquet')
    sub = df[df['CodArticulo'] == '11040204043']
    print('En parquet InventarioVsVentas:')
    if len(sub):
        print(sub[['CodArticulo','CodCliente','Inventario','CantVentaDia','Dias de Inventario']].to_string())
    else:
        print('  (no encontrado)')

e.dispose()
