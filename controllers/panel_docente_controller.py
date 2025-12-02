# controllers/panel_docente_controller.py
from flask import Blueprint, render_template, session, redirect, url_for, flash
from models.materia_model import Materia
from models.paralelo_model import Paralelo
from models.horario_model import Horario
from models.inscripcion_model import Inscripcion
from models.estudiante_model import Estudiante
from models.semestre_model import Semestre

panel_docente_bp = Blueprint('panel_docente', __name__, url_prefix='/panel_docente')

# -------------------------------------------
# PANEL PRINCIPAL DEL DOCENTE
# -------------------------------------------
@panel_docente_bp.route('/')
def index():
    if session.get('rol') != 'docente':
        return redirect(url_for('home'))

    docente_id = session.get('usuario_id')

    materias = Materia.query.filter_by(docente_id=docente_id).all()
    paralelos = Paralelo.query.filter_by(docente_id=docente_id).all()
    horarios = Horario.query.join(Paralelo).filter(Paralelo.docente_id == docente_id).all()

    return render_template('panel_docentes/index.html',
                           materias=materias,
                           paralelos=paralelos,
                           horarios=horarios)

# -------------------------------------------
# HORARIOS DEL DOCENTE
# -------------------------------------------
@panel_docente_bp.route('/horarios')
def horarios():
    if session.get('rol') != 'docente':
        return redirect(url_for('home'))

    docente_id = session.get('usuario_id')
    horarios = Horario.query.join(Paralelo).filter(Paralelo.docente_id == docente_id).all()
    
    return render_template('panel_docentes/horarios.html', horarios=horarios)

# -------------------------------------------
# VER ESTUDIANTES DE UNA MATERIA
# -------------------------------------------
@panel_docente_bp.route('/materia/<int:materia_id>/estudiantes')
def materia_estudiantes(materia_id):
    if session.get('rol') != 'docente':
        return redirect(url_for('home'))

    docente_id = session.get('usuario_id')

    # Validar que la materia pertenece al docente logueado
    materia = Materia.query.filter_by(id=materia_id, docente_id=docente_id).first()
    if not materia:
        flash("No tienes acceso a esta materia", "danger")
        return redirect(url_for('panel_docente.index'))

    # Traer inscripciones de esa materia
    inscripciones = Inscripcion.query.filter_by(materia_id=materia_id).all()

    estudiantes = []
    for ins in inscripciones:
        e = ins.estudiante  # Trae el estudiante relacionado
        # Obtenemos semestre desde inscripcion, no desde estudiante
        e.semestre_nombre = ins.semestre.nombre if ins.semestre else "No asignado"
        estudiantes.append(e)

    return render_template('panel_docentes/materia_estudiantes.html',
                           materia=materia,
                           estudiantes=estudiantes)
