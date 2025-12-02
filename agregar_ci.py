from sqlalchemy import text
from run import app
from database import db

with app.app_context():
    # 1. Conexión
    with db.engine.connect() as conn:

        # 2. Intentar agregar la columna
        try:
            conn.execute(text("""
                ALTER TABLE docentes
                ADD COLUMN ci TEXT;
            """))
            print("✔ Columna 'ci' agregada")
        except Exception as e:
            print("⚠ La columna 'ci' ya existe o hubo un error:", e)

        # 3. Rellenar valores por defecto
        conn.execute(text("""
            UPDATE docentes SET ci = '0000000'
            WHERE ci IS NULL;
        """))

        conn.commit()

    print("✔ Script ejecutado correctamente")

