from database import db
from models.materia_model import Materia

class Nota(db.Model):
    __tablename__ = 'notas'

    id = db.Column(db.Integer, primary_key=True)
    estudiante_id = db.Column(db.Integer, db.ForeignKey('estudiantes.id', ondelete="CASCADE"), nullable=False)
    materia_id = db.Column(db.Integer, db.ForeignKey('materias.id', ondelete="CASCADE"), nullable=False)
    primer_parcial = db.Column(db.Float, nullable=False)
    segundo_parcial = db.Column(db.Float, nullable=False)
    tercer_parcial = db.Column(db.Float, nullable=False)
    promedio = db.Column(db.Float, nullable=False)
    estado = db.Column(db.String(20), nullable=False)

    # Relación con materia → back_populates coincide con Materia.notas
    materia = db.relationship(
        'Materia',
        back_populates='notas'
    )

    # Relación con estudiante
    estudiante = db.relationship('Estudiante', back_populates='notas')
