# models/turno_model.py
from database import db

class Turno(db.Model):
    __tablename__ = "turnos"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(20), nullable=False)
    estado = db.Column(db.String(20), nullable=False)  # Activo / Inactivo

    def save(self):
        db.session.add(self)
        db.session.commit()
