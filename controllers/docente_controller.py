from flask import Blueprint, request, redirect, url_for, flash
from models.docente_model import db, Docente
from views import docente_view

docente_bp = Blueprint('docentes', __name__, url_prefix='/docentes')

# LISTAR
@docente_bp.route('/')
def index():
    docentes = Docente.query.all()
    return docente_view.list(docentes)

# FORM CREAR
@docente_bp.route('/create')
def create():
    return docente_view.create()

# GUARDAR
@docente_bp.route('/store', methods=['POST'])
def store():
    nombre = request.form['nombre']
    email = request.form['email']
    telefono = request.form['telefono']
    ci = request.form['ci']

    # Revisar si el email ya existe
    existe = Docente.query.filter_by(email=email).first()
    if existe:
        flash("El email ya está registrado", "danger")
        return redirect(url_for('docentes.create'))

    # Crear docente y guardar
    nuevo = Docente(nombre, email, telefono, ci)  # eliminamos especialidad
    db.session.add(nuevo)
    db.session.commit()

    flash("Docente creado exitosamente", "success")
    return redirect(url_for('docentes.index'))

# FORM EDITAR
@docente_bp.route('/edit/<int:id>')
def edit(id):
    docente = Docente.query.get(id)
    return docente_view.edit(docente)

# ACTUALIZAR
@docente_bp.route('/update/<int:id>', methods=['POST'])
def update(id):
    docente = Docente.query.get(id)
    docente.nombre = request.form['nombre']
    docente.email = request.form['email']
    docente.telefono = request.form['telefono']
    docente.ci = request.form['ci']
    db.session.commit()
    flash("Docente actualizado correctamente", "success")
    return redirect(url_for('docentes.index'))

# ELIMINAR
@docente_bp.route('/delete/<int:id>')
def delete(id):
    docente = Docente.query.get(id)
    db.session.delete(docente)
    db.session.commit()
    flash("Docente eliminado", "danger")
    return redirect(url_for('docentes.index'))
