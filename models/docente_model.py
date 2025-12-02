# models/docente_model.py
from database import db

class Docente(db.Model):
    __tablename__ = "docentes"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    ci = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    telefono = db.Column(db.String(20))

    # 🔹 Nuevo campo rol
    rol = db.Column(db.String(20), default="docente")

    # Relaciones con cascade
    materias = db.relationship(
        'Materia',
        back_populates='docente',
        cascade='all, delete-orphan',
        passive_deletes=True
    )

    def __init__(self, nombre, ci, email, telefono, rol="docente"):
        self.nombre = nombre
        self.ci = ci
        self.email = email
        self.telefono = telefono
        self.rol = rol

    # Métodos CRUD
    def save(self):
        db.session.add(self)
        db.session.commit()

    def update(self, nombre=None, ci=None, email=None, telefono=None, rol=None):
        if nombre:
            self.nombre = nombre
        if ci:
            self.ci = ci
        if email:
            self.email = email
        if telefono:
            self.telefono = telefono
        if rol:
            self.rol = rol
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
