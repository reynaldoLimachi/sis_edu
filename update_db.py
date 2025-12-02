from run import app
from database import db
from models.inscripcion_model import Inscripcion

with app.app_context():
    # Elimina la tabla existente
    Inscripcion.__table__.drop(db.engine, checkfirst=True)
    
    # Crea la tabla según tu modelo actual
    Inscripcion.__table__.create(db.engine, checkfirst=True)
    
    print("Tabla inscripciones reiniciada correctamente")
