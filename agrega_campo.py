# agrega_campo.py
from run import app  # tu objeto Flask
from models.estudiante_model import db
from sqlalchemy import text

sql = text("ALTER TABLE estudiantes ADD COLUMN foto VARCHAR(200);")

with app.app_context():
    try:
        db.session.execute(sql)
        db.session.commit()
        print("Columna 'foto' agregada correctamente a la tabla estudiantes.")
    except Exception as e:
        db.session.rollback()
        print("Ocurrió un error:", e)
