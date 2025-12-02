from flask import Blueprint, request, redirect, url_for, session, flash
from models.gestion_model import db, Gestion
from models.aula_model import Aula
from flask import render_template
from views import gestion_view
from helpers.roles import roles_permitidos

gestion_bp = Blueprint('gestiones', __name__, url_prefix='/gestiones')

# LISTAR
@gestion_bp.route('/')
@roles_permitidos('admin')
def index():
    gestiones = Gestion.query.all()
    aulas = Aula.query.all() #
    return gestion_view.list(gestiones, aulas) 

# MOSTRAR FORMULARIO CREAR
@gestion_bp.route('/create')
@roles_permitidos('admin')
def create():
    return gestion_view.create()

# GUARDAR
@gestion_bp.route('/store', methods=['POST'])
@roles_permitidos('admin')
def store():
    anio = request.form['anio']
    periodo = request.form['periodo']

    nueva = Gestion(anio, periodo)
    db.session.add(nueva)
    db.session.commit()

    flash("Gestión registrada correctamente", "success")
    return redirect(url_for('gestiones.index'))

# EDITAR FORM
@gestion_bp.route('/edit/<int:id>')
@roles_permitidos('admin')
def edit(id):
    gestion = Gestion.query.get(id)
    return gestion_view.edit(gestion)

# ACTUALIZAR
@gestion_bp.route('/update/<int:id>', methods=['POST'])
@roles_permitidos('admin')
def update(id):
    gestion = Gestion.query.get(id)
    gestion.anio = request.form['anio']
    gestion.periodo = request.form['periodo']

    db.session.commit()
    flash("Gestión actualizada", "success")
    return redirect(url_for('gestiones.index'))

# ELIMINAR
@gestion_bp.route('/delete/<int:id>')
@roles_permitidos('admin')
def delete(id):
    gestion = Gestion.query.get(id)
    db.session.delete(gestion)
    db.session.commit()

    flash("Gestión eliminada", "success")
    return redirect(url_for('gestiones.index'))
