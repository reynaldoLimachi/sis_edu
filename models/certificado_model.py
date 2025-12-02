# models/certificado_model.py
from database import db
from datetime import date

class Certificado(db.Model):
    __tablename__ = 'certificados'

    id = db.Column(db.Integer, primary_key=True)
    estudiante_id = db.Column(db.Integer, db.ForeignKey('estudiantes.id'), nullable=False)
    carrera_id = db.Column(db.Integer, db.ForeignKey('carreras.id'), nullable=False)
    fecha_emision = db.Column(db.Date, nullable=False, default=date.today)
    descripcion = db.Column(db.String(255), nullable=True)

    # Relaciones
    estudiante = db.relationship('Estudiante', back_populates='certificados')
    carrera = db.relationship('Carrera', backref='certificados')

    def __init__(self, estudiante_id, carrera_id, descripcion):
        self.estudiante_id = estudiante_id
        self.carrera_id = carrera_id
        self.descripcion = descripcion
        self.fecha_emision = date.today()

    # CRUD
    def save(self):
        db.session.add(self)
        db.session.commit()

    def update(self, descripcion=None):
        if descripcion is not None:
            self.descripcion = descripcion
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
