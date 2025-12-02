from database import db

class Estudiante(db.Model):
    __tablename__ = 'estudiantes'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    ci = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(100), nullable=False)
    telefono = db.Column(db.String(20), nullable=False)
    foto = db.Column(db.String(200))

    # 🔹 Nuevo campo rol
    rol = db.Column(db.String(20), default="estudiante")

    notas = db.relationship('Nota', back_populates='estudiante', cascade='all, delete')
    inscripciones = db.relationship('Inscripcion', back_populates='estudiante', cascade='all, delete')
    certificados = db.relationship('Certificado', back_populates='estudiante', cascade='all, delete')

    def __init__(self, nombre, ci, email, telefono, foto=None, rol="estudiante"):
        self.nombre = nombre
        self.ci = ci
        self.email = email
        self.telefono = telefono
        self.foto = foto
        self.rol = rol

    def save(self):
        db.session.add(self)
        db.session.commit()
