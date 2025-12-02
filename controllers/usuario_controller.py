# controllers/usuario_controller.py
from flask import Blueprint, request, redirect, url_for, flash
from models.usuario_model import db, Usuario
from views import usuario_view
usuario_bp = Blueprint('usuario', __name__, url_prefix='/usuarios')


# LISTAR
@usuario_bp.route('/')
def index():
    usuarios = Usuario.query.all()
    return usuario_view.list(usuarios)

# FORM CREAR
@usuario_bp.route('/create')
def create():
    return usuario_view.create()

# GUARDAR
@usuario_bp.route('/store', methods=['POST'])
def store():
    nombre = request.form['nombre']
    email = request.form['email']
    password = request.form['password']  # No hacer hash aquí, el modelo lo hace
    rol = request.form['rol']

    # Revisar si el email ya está en la base
    existe = Usuario.query.filter_by(email=email).first()
    if existe:
        flash("El email ya está registrado", "danger")
        return redirect(url_for('usuario.create'))

    # Crear usuario y guardar
    nuevo = Usuario(nombre, email, password, rol)
    nuevo.save()  # Usa el método save() del modelo
    flash("Usuario creado exitosamente", "success")
    return redirect(url_for('usuario.index'))

# FORM EDITAR
@usuario_bp.route('/edit/<int:id>')
def edit(id):
    usuario = Usuario.query.get(id)
    return usuario_view.edit(usuario)

# ACTUALIZAR
@usuario_bp.route('/update/<int:id>', methods=['POST'])
def update(id):
    usuario = Usuario.query.get(id)
    nombre = request.form['nombre']
    email = request.form['email']
    password = request.form['password']
    rol = request.form['rol']

    usuario.update(nombre=nombre, email=email, password=password, rol=rol)
    return redirect(url_for('usuario.index'))

# ELIMINAR
@usuario_bp.route(' /delete/<int:id>')
def delete(id):
    usuario = Usuario.query.get(id)
    usuario.delete()
    return redirect(url_for('usuario.index'))
