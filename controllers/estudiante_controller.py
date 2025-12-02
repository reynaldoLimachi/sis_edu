# controllers/estudiante_controller.py
from flask import Blueprint, request, redirect, url_for, flash
from models.estudiante_model import db, Estudiante
from views import estudiante_view
from models.carrera_model import db as db_carrera
from helpers.roles import roles_permitidos
from models.carrera_model import Carrera
from time import time
import os
from werkzeug.utils import secure_filename

estudiante_bp = Blueprint('estudiantes', __name__,url_prefix='/estudiantes')

# LISTAR
@estudiante_bp.route('/')
@roles_permitidos('admin','docente')
def index():
    estudiantes = Estudiante.query.all()
    return estudiante_view.list(estudiantes)

# FORM CREAR
@estudiante_bp.route('/create')
@roles_permitidos('admin')
def create():    
    return estudiante_view.create()

# GUARDAR
@estudiante_bp.route('/store', methods=['POST'])
@roles_permitidos('admin')
def store():
    nombre = request.form['nombre']
    ci = request.form['ci']
    email = request.form['email']
    telefono = request.form['telefono']

    # --- Subida de foto ---
    foto_file = request.files.get('foto')  # Obtenemos el archivo del formulario
    foto_filename = None
    UPLOAD_FOLDER = 'static/uploads/fotos'
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

    def allowed_file(filename):
        return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

    if foto_file and allowed_file(foto_file.filename):
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        foto_filename = secure_filename(foto_file.filename)
        foto_file.save(os.path.join(UPLOAD_FOLDER, foto_filename))

    # Creamos el estudiante guardando el nombre de archivo
    nuevo = Estudiante(
        nombre=nombre,
        ci=ci,
        email=email,
        telefono=telefono,
        foto=foto_filename
    )
    nuevo.save()

    flash("Estudiante registrado correctamente", "success")
    return redirect(url_for('estudiantes.index'))

# FORM EDITAR
@estudiante_bp.route('/edit/<int:id>')
@roles_permitidos('admin')
def edit(id):
    estudiante = Estudiante.query.get(id)    
    return estudiante_view.edit(estudiante)

# ACTUALIZAR
@estudiante_bp.route('/update/<int:id>', methods=['POST'])
@roles_permitidos('admin')
def update(id):
    estudiante = Estudiante.query.get(id)

    # Campos básicos
    estudiante.nombre = request.form['nombre']
    estudiante.ci = request.form['ci']
    estudiante.email = request.form['email']
    estudiante.telefono = request.form['telefono']

    # ---- ACTUALIZAR FOTO (solo si se subió una nueva) ----
    foto_file = request.files.get('foto')

    if foto_file and foto_file.filename != "":
        from werkzeug.utils import secure_filename
        import os

        UPLOAD_FOLDER = "static/uploads/fotos"
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)

        foto_filename = secure_filename(foto_file.filename)
        foto_path = os.path.join(UPLOAD_FOLDER, foto_filename)
        foto_file.save(foto_path)

        # Guardar nuevo nombre en la BD
        estudiante.foto = foto_filename

    # Guardar cambios
    db.session.commit()

    flash("Estudiante actualizado correctamente", "success")
    return redirect(url_for('estudiantes.index'))

    


#delete
@estudiante_bp.route('/delete/<int:id>')
@roles_permitidos('admin')
def delete(id):
    estudiante = Estudiante.query.get(id)
    if not estudiante:
        flash("Estudiante no encontrado", "danger")
        return redirect(url_for('estudiantes.index'))

    # Eliminamos directamente, SQLAlchemy se encarga de todo lo relacionado
    db.session.delete(estudiante)
    db.session.commit()

    flash("Estudiante eliminado correctamente junto con todas sus inscripciones, notas y certificados", "success")
    return redirect(url_for('estudiantes.index'))

