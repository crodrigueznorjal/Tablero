from sqlalchemy import create_engine, text

CONN = "hana+hdbcli://B1ADMIN:B1AdminH2@192.168.1.201:30015"
print(f"Conectando a {CONN}...")
try:
    e = create_engine(CONN)
    with e.connect() as c:
        result = c.execute(text("SELECT 1 FROM DUMMY"))
        print(f"Conexion OK — resultado: {result.fetchone()}")
    e.dispose()
except Exception as ex:
    import traceback
    print(f"FALLO: {ex}")
    traceback.print_exc()
