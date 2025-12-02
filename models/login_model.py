# models/login_model.py
from database import db
from werkzeug.security import check_password_hash

class LoginModel:

    @staticmethod
    def verificar_usuario(email, password):
        from models.usuario_model import Usuario

        # Buscar usuario por email
        usuario = Usuario.query.filter_by(email=email).first()

        # Verificar password
        if usuario and usuario.verify_password(password):
            return usuario

        return None
