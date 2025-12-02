# controllers/login_controller.py
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.usuario_model import Usuario
from models.docente_model import Docente
from models.estudiante_model import Estudiante
from views import login_view

login_bp = Blueprint('login', __name__, url_prefix='/login')

@login_bp.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        session.clear()

        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()

        if not email or not password:
            return login_view.error("Por favor ingresa email y contraseña.")

        # -------------------------------------------
        # 1) Buscar en usuarios (administradores)
        # -------------------------------------------
        usuario = Usuario.get_by_email(email)

        if usuario and usuario.verify_password(password):
            session['usuario_id'] = usuario.id
            session['rol'] = usuario.rol
            session['nombre'] = usuario.nombre
            session.permanent = True
            flash(f"Bienvenido {usuario.nombre}!", "success")
            return redirect(url_for('home'))

        # -------------------------------------------
        # 2) Buscar en docentes
        # -------------------------------------------
        docente = Docente.query.filter_by(email=email).first()

        # Si existe docente, la contraseña será CI (como acordamos)
        if docente and password == docente.ci:
            session['usuario_id'] = docente.id
            session['rol'] = docente.rol   # rol = "docente"
            session['nombre'] = docente.nombre
            session.permanent = True
            flash(f"Bienvenido docente {docente.nombre}!", "success")
            return redirect(url_for('home'))

        # -------------------------------------------
        # 3) Buscar en estudiantes
        # -------------------------------------------
        estudiante = Estudiante.query.filter_by(email=email).first()

        # Si existe estudiante, la contraseña será CI
        if estudiante and password == estudiante.ci:
            session['usuario_id'] = estudiante.id
            session['rol'] = estudiante.rol   # rol = "estudiante"
            session['nombre'] = estudiante.nombre
            session.permanent = True
            flash(f"Bienvenido estudiante {estudiante.nombre}!", "success")
            return redirect(url_for('home'))

        # -------------------------------------------
        # Ninguno coincide
        # -------------------------------------------
        return login_view.error("Usuario o contraseña incorrectos")

    return login_view.index()


@login_bp.route('/logout')
def logout():
    session.clear()
    flash("Has cerrado sesión correctamente.", "info")
    #return redirect(url_for('inicio_publico'))  # Va a la landing
    return redirect(url_for('login.login'))
