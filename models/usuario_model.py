# models/usuario_model.py
from database import db  # 🔹 Asegúrate de usar el db de database.py
from werkzeug.security import generate_password_hash, check_password_hash

class Usuario(db.Model):
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    rol = db.Column(db.String(20), nullable=False)

    def __init__(self, nombre, email, password, rol):
        self.nombre = nombre
        self.email = email
        self.password = self.hash_password(password)
        self.rol = rol

    # Hash de contraseña
    @staticmethod
    def hash_password(password):
        return generate_password_hash(password)

    # Verificar contraseña
    def verify_password(self, password):
        return check_password_hash(self.password, password)

    # CRUD
    def save(self):
        db.session.add(self)
        db.session.commit()

    def update(self, nombre=None, email=None, password=None, rol=None):
        if nombre:
            self.nombre = nombre
        if email:
            self.email = email
        if password:
            self.password = self.hash_password(password)
        if rol:
            self.rol = rol
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    @staticmethod
    def get_by_email(email):
        return Usuario.query.filter_by(email=email).first()
