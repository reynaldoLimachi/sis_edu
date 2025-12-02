from database import db

class Gestion(db.Model):
    __tablename__ = "gestiones"

    id = db.Column(db.Integer, primary_key=True)
    anio = db.Column(db.Integer, nullable=False)
    periodo = db.Column(db.String(20), nullable=False)

    def __init__(self, anio, periodo):
        self.anio = anio
        self.periodo = periodo
