from database import db

class Semestre(db.Model):
    __tablename__ = "semestres"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(20), nullable=False)
    numero = db.Column(db.Integer, nullable=False)
    estado = db.Column(db.String(20), nullable=False)  # Activo / Inactivo

    def save(self):
        db.session.add(self)
        db.session.commit()
