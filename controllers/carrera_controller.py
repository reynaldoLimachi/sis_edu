# controllers/carrera_controller.py
from flask import Blueprint, request, redirect, url_for, flash
from models.carrera_model import db, Carrera
from helpers.roles import roles_permitidos
from views import carrera_view

carrera_bp = Blueprint('carreras', __name__,url_prefix='/carreras')

# LISTAR
@carrera_bp.route('/')
@roles_permitidos('admin')
def index():
    carreras = Carrera.query.all()
    return carrera_view.list(carreras)

# FORM CREAR
@carrera_bp.route('create')
def create():
    return carrera_view.create()

# GUARDAR
@carrera_bp.route('/store', methods=['POST'])
def store():
    nombre = request.form['nombre']
    duracion = request.form['duracion']
    descripcion = request.form['descripcion']

    # Revisar si ya existe la carrera con mismo nombre
    existe = Carrera.query.filter_by(nombre=nombre).first()
    if existe:
        flash("La carrera ya está registrada", "danger")
        return redirect(url_for('carreras.create'))

    nueva = Carrera(nombre, duracion, descripcion)
    db.session.add(nueva)
    db.session.commit()
    flash("Carrera creada exitosamente", "success")
    return redirect(url_for('carreras.index'))

# FORM EDITAR
@carrera_bp.route('/edit/<int:id>')
def edit(id):
    carrera = Carrera.query.get(id)
    return carrera_view.edit(carrera)

# ACTUALIZAR
@carrera_bp.route('/update/<int:id>', methods=['POST'])
def update(id):
    carrera = Carrera.query.get(id)
    carrera.nombre = request.form['nombre']
    carrera.duracion = request.form['duracion']
    carrera.descripcion = request.form['descripcion']

    db.session.commit()
    flash("Carrera actualizada correctamente", "success")
    return redirect(url_for('carreras.index'))

# ELIMINAR
@carrera_bp.route('/delete/<int:id>')
def delete(id):
    carrera = Carrera.query.get(id)
    db.session.delete(carrera)
    db.session.commit()
    flash("Carrera eliminada", "danger")
    return redirect(url_for('carreras.index'))
