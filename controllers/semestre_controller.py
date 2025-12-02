from flask import Blueprint, request, redirect, url_for, flash
from models.semestre_model import db, Semestre
from views import semestre_view
from helpers.roles import roles_permitidos

semestre_bp = Blueprint('semestres', __name__, url_prefix='/semestres')

# LISTAR
@semestre_bp.route('/')
@roles_permitidos('admin')
def index():
    semestres = Semestre.query.all()
    return semestre_view.list(semestres)

# FORM CREAR
@semestre_bp.route('/create')
@roles_permitidos('admin')
def create():
    return semestre_view.create()

# GUARDAR
@semestre_bp.route('/store', methods=['POST'])
@roles_permitidos('admin')
def store():
    nombre = request.form['nombre']
    numero = request.form['numero']
    estado = request.form['estado']

    nuevo = Semestre(nombre=nombre, estado=estado, numero=numero)

    db.session.add(nuevo)
    db.session.commit()

    flash("Semestre registrado exitosamente", "success")
    return redirect(url_for('semestres.index'))

# FORM EDITAR
@semestre_bp.route('/edit/<int:id>')
@roles_permitidos('admin')
def edit(id):
    semestre = Semestre.query.get(id)
    return semestre_view.edit(semestre)

# ACTUALIZAR
@semestre_bp.route('/update/<int:id>', methods=['POST'])
@roles_permitidos('admin')
def update(id):
    semestre = Semestre.query.get(id)

    semestre.nombre = request.form['nombre']
    semestre.estado = request.form['estado']

    db.session.commit()
    flash("Semestre actualizado correctamente", "success")
    return redirect(url_for('semestres.index'))

# ELIMINAR
@semestre_bp.route('/delete/<int:id>')
@roles_permitidos('admin')
def delete(id):
    semestre = Semestre.query.get(id)
    db.session.delete(semestre)
    db.session.commit()
    flash("Semestre eliminado", "danger")
    return redirect(url_for('semestres.index'))
