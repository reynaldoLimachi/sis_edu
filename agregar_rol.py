from run import app
from database import db
from sqlalchemy import text

with app.app_context():

    # Agregar campo rol a docentes
    try:
        db.session.execute(
            text('ALTER TABLE docentes ADD COLUMN rol VARCHAR(20) DEFAULT "docente";')
        )
        print("Campo rol agregado a DOCENTES")
    except Exception as e:
        print("No se pudo agregar rol a docentes (ya existe o error):", e)

    # Agregar campo rol a estudiantes
    try:
        db.session.execute(
            text('ALTER TABLE estudiantes ADD COLUMN rol VARCHAR(20) DEFAULT "estudiante";')
        )
        print("Campo rol agregado a ESTUDIANTES")
    except Exception as e:
        print("No se pudo agregar rol a estudiantes (ya existe o error):", e)

    db.session.commit()

