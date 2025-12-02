# reset_inscripciones.py
from run import app
from database import db
from models.inscripcion_model import Inscripcion

with app.app_context():
    print("Eliminando tabla inscripciones si existe...")
    Inscripcion.__table__.drop(db.engine, checkfirst=True)
    print("Tabla eliminada correctamente.")
    
    print("Creando tabla inscripciones nueva...")
    Inscripcion.__table__.create(db.engine, checkfirst=True)
    print("Tabla inscripciones creada con éxito.")
