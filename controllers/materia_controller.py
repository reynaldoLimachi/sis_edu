from flask import Blueprint, request, redirect, url_for, flash
from models.materia_model import db, Materia
from models.docente_model import Docente
from models.carrera_model import Carrera
from models.semestre_model import Semestre
from views import materia_view
from helpers.roles import roles_permitidos


materia_bp = Blueprint('materias', __name__, url_prefix='/materias')

# LISTAR
@materia_bp.route('/')
@roles_permitidos('admin', 'Docente')
def index():
    materias = Materia.query.all()
    docentes = Docente.query.all()
    carreras = Carrera.query.all()
    semestres = Semestre.query.all()
    return materia_view.list(materias, docentes, carreras, semestres)

# FORM CREAR
@materia_bp.route('/create')
@roles_permitidos('admin')
def create():
    docentes = Docente.query.all()
    carreras = Carrera.query.all()
    semestres = Semestre.query.all()
    return materia_view.create(docentes, carreras, semestres)

# GUARDAR
@materia_bp.route('/store', methods=['POST'])
@roles_permitidos('admin')
def store():
    nueva = Materia(
        nombre=request.form['nombre'],
        codigo=request.form['codigo'],
        docente_id=int(request.form['docente_id']),
        carrera_id=int(request.form['carrera_id']),
        semestre_id=int(request.form['semestre_id'])
    )
    db.session.add(nueva)
    db.session.commit()

    flash("Materia registrada exitosamente", "success")
    return redirect(url_for('materias.index'))

# FORM EDITAR
@materia_bp.route('/edit/<int:id>')
@roles_permitidos('admin')
def edit(id):
    materia = Materia.query.get_or_404(id)
    docentes = Docente.query.all()
    carreras = Carrera.query.all()
    semestres = Semestre.query.all()
    return materia_view.edit(materia, docentes, carreras, semestres)

# ACTUALIZAR
@materia_bp.route('/update/<int:id>', methods=['POST'])
@roles_permitidos('admin')
def update(id):
    materia = Materia.query.get_or_404(id)

    materia.nombre = request.form['nombre']
    materia.codigo = request.form['codigo']
    materia.docente_id = int(request.form['docente_id'])
    materia.carrera_id = int(request.form['carrera_id'])
    materia.semestre_id = int(request.form['semestre_id'])

    db.session.commit()
    flash("Materia actualizada correctamente", "success")
    return redirect(url_for('materias.index'))

# ELIMINAR
@materia_bp.route('/delete/<int:id>')
@roles_permitidos('admin')
def delete(id):
    materia = Materia.query.get_or_404(id)
    db.session.delete(materia)
    db.session.commit()

    flash("Materia eliminada", "danger")
    return redirect(url_for('materias.index'))
