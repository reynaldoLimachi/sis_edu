# models/carrera_model.py
from database import db

class Carrera(db.Model):
    __tablename__ = "carreras"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    duracion = db.Column(db.Integer, nullable=False)  # en años
    descripcion = db.Column(db.String(200))

    def __init__(self, nombre, duracion, descripcion):
        self.nombre = nombre
        self.duracion = duracion
        self.descripcion = descripcion
