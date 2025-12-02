from database import db

class Paralelo(db.Model):
    __tablename__ = 'paralelos'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(10), nullable=False)  # A, B, C

    materia_id = db.Column(db.Integer, db.ForeignKey('materias.id'), nullable=False)
    docente_id = db.Column(db.Integer, db.ForeignKey('docentes.id'), nullable=False)
    semestre_id = db.Column(db.Integer, db.ForeignKey('semestres.id'), nullable=False)
    turno_id = db.Column(db.Integer, db.ForeignKey('turnos.id'), nullable=False)

    # Relaciones
    materia = db.relationship('Materia', backref='paralelos')
    docente = db.relationship('Docente', backref='paralelos')
    semestre = db.relationship('Semestre', backref='paralelos')
    turno = db.relationship('Turno', backref='paralelos')
