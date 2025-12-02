# agregar_paralelo_inscripcion.py
from run import app  # importa tu app Flask principal
from database import db
from sqlalchemy import text

with app.app_context():  # 🔹 IMPORTANTE: crea contexto de app
    # Agregar la columna paralelo_id (nullable para no romper datos existentes)
    db.session.execute(text("""
        ALTER TABLE inscripciones
        ADD COLUMN paralelo_id INTEGER REFERENCES paralelos(id) ON DELETE CASCADE
    """))
    db.session.commit()
    print("Columna 'paralelo_id' agregada correctamente")
