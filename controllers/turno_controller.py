# controllers/turno_controller.py
from flask import Blueprint, request, redirect, url_for, flash, render_template
from models.turno_model import db, Turno
from models.paralelo_model import Paralelo
from views import turno_view
from helpers.roles import roles_permitidos

turno_bp = Blueprint('turnos', __name__, url_prefix='/turnos')

# LISTAR
@turno_bp.route('/')
@roles_permitidos('admin')
def index():
    turnos = Turno.query.all()
    paralelos = Paralelo.query.all()
    return turno_view.list(turnos,paralelos)
    

# FORM CREAR
@turno_bp.route('/create')
@roles_permitidos('admin')
def create():
    return turno_view.create()

# GUARDAR
@turno_bp.route('/store', methods=['POST'])
@roles_permitidos('admin')
def store():
    nombre = request.form['nombre']
    estado = request.form['estado']

    nuevo = Turno(nombre=nombre, estado=estado)
    db.session.add(nuevo)
    db.session.commit()

    flash("Turno registrado exitosamente", "success")
    return redirect(url_for('turnos.index'))

# FORM EDITAR
@turno_bp.route('/edit/<int:id>')
@roles_permitidos('admin')
def edit(id):
    turno = Turno.query.get(id)
    return turno_view.edit(turno)

# ACTUALIZAR
@turno_bp.route('/update/<int:id>', methods=['POST'])
@roles_permitidos('admin')
def update(id):
    turno = Turno.query.get(id)
    turno.nombre = request.form['nombre']
    turno.estado = request.form['estado']

    db.session.commit()
    flash("Turno actualizado correctamente", "success")
    return redirect(url_for('turnos.index'))

# ELIMINAR
@turno_bp.route('/delete/<int:id>')
@roles_permitidos('admin')
def delete(id):
    turno = Turno.query.get(id)
    db.session.delete(turno)
    db.session.commit()
    flash("Turno eliminado", "danger")
    return redirect(url_for('turnos.index'))
