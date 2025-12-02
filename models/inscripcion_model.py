# models/inscripcion_model.py
from database import db
from datetime import date

class Inscripcion(db.Model):
    __tablename__ = 'inscripciones'

    id = db.Column(db.Integer, primary_key=True)
    estudiante_id = db.Column(db.Integer, db.ForeignKey('estudiantes.id', ondelete='CASCADE'), nullable=False)
    carrera_id = db.Column(db.Integer, db.ForeignKey('carreras.id', ondelete='CASCADE'), nullable=False)
    semestre_id = db.Column(db.Integer, db.ForeignKey('semestres.id', ondelete='CASCADE'), nullable=False)
    materia_id = db.Column(db.Integer, db.ForeignKey('materias.id', ondelete='CASCADE'), nullable=False)
    turno_id = db.Column(db.Integer, db.ForeignKey('turnos.id', ondelete='CASCADE'), nullable=False)
    gestion_id = db.Column(db.Integer, db.ForeignKey('gestiones.id', ondelete='CASCADE'), nullable=False)
    paralelo_id = db.Column(db.Integer, db.ForeignKey('paralelos.id', ondelete='CASCADE'), nullable=True)  # NUEVO CAMPO
    fecha_inscripcion = db.Column(db.Date, nullable=False, default=date.today)

    # Relaciones
    estudiante = db.relationship('Estudiante', back_populates='inscripciones')
    carrera = db.relationship('Carrera', backref=db.backref('inscripciones', cascade='all, delete-orphan', passive_deletes=True))
    semestre = db.relationship('Semestre', backref=db.backref('inscripciones', cascade='all, delete-orphan', passive_deletes=True))
    materia = db.relationship('Materia', backref=db.backref('inscripciones', cascade='all, delete-orphan', passive_deletes=True))
    turno = db.relationship('Turno', backref=db.backref('inscripciones', cascade='all, delete-orphan', passive_deletes=True))
    gestion = db.relationship('Gestion', backref=db.backref('inscripciones', cascade='all, delete-orphan', passive_deletes=True))
    paralelo = db.relationship('Paralelo', backref=db.backref('inscripciones', cascade='all, delete-orphan', passive_deletes=True))  # RELACIÓN

    def __init__(self, estudiante_id, carrera_id, semestre_id, materia_id, turno_id, gestion_id, paralelo_id=None, fecha_inscripcion=None):
        self.estudiante_id = estudiante_id
        self.carrera_id = carrera_id
        self.semestre_id = semestre_id
        self.materia_id = materia_id
        self.turno_id = turno_id
        self.gestion_id = gestion_id
        self.paralelo_id = paralelo_id
        self.fecha_inscripcion = fecha_inscripcion or date.today()

    # CRUD
    def save(self):
        db.session.add(self)
        db.session.commit()

    def update(self, estudiante_id=None, carrera_id=None, semestre_id=None, materia_id=None, turno_id=None, gestion_id=None, paralelo_id=None, fecha_inscripcion=None):
        if estudiante_id is not None:
            self.estudiante_id = estudiante_id
        if carrera_id is not None:
            self.carrera_id = carrera_id
        if semestre_id is not None:
            self.semestre_id = semestre_id
        if materia_id is not None:
            self.materia_id = materia_id
        if turno_id is not None:
            self.turno_id = turno_id
        if gestion_id is not None:
            self.gestion_id = gestion_id
        if paralelo_id is not None:
            self.paralelo_id = paralelo_id
        if fecha_inscripcion is not None:
            self.fecha_inscripcion = fecha_inscripcion
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
