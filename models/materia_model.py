# models/materia_model.py
from database import db

class Materia(db.Model):
    __tablename__ = "materias"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    codigo = db.Column(db.String(20), unique=True, nullable=False)
    docente_id = db.Column(db.Integer, db.ForeignKey('docentes.id', ondelete="CASCADE"), nullable=False)
    carrera_id = db.Column(db.Integer, db.ForeignKey('carreras.id'), nullable=False)
    semestre_id = db.Column(db.Integer, db.ForeignKey('semestres.id'), nullable=False)

    # Relación con notas
    notas = db.relationship(
        'Nota',
        back_populates='materia',
        cascade='all, delete-orphan',
        passive_deletes=True
    )

    # Relación con docente
    docente = db.relationship(
        'Docente',
        back_populates='materias',
        passive_deletes=True
    )

    # Relación con carrera
    carrera = db.relationship(
        "Carrera",
        backref=db.backref('materias', cascade='all, delete-orphan', lazy=True)
    )

    # Relación con semestre
    semestre = db.relationship(
        "Semestre",
        backref=db.backref('materias', lazy=True)
    )
