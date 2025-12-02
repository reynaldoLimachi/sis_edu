from database import db

class Horario(db.Model):
    __tablename__ = 'horarios'

    id = db.Column(db.Integer, primary_key=True)
    
    paralelo_id = db.Column(db.Integer, db.ForeignKey('paralelos.id'), nullable=False)
    dia = db.Column(db.String(20), nullable=False)
    hora_inicio = db.Column(db.Time, nullable=False)
    hora_fin = db.Column(db.Time, nullable=False)

    aula_id = db.Column(db.Integer, db.ForeignKey('aulas.id'), nullable=False)

    paralelo = db.relationship('Paralelo', backref='horarios')
    aula = db.relationship('Aula', backref='horarios')
