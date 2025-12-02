# controllers/inscripcion_controller.py
from flask import Blueprint, request, redirect, url_for, flash, session,render_template
from models.inscripcion_model import Inscripcion
from models.estudiante_model import Estudiante
from models.carrera_model import Carrera
from models.semestre_model import Semestre
from models.materia_model import Materia
from models.turno_model import Turno
from models.gestion_model import Gestion
from models.paralelo_model import Paralelo
from views import inscripcion_view
from datetime import datetime, date
from helpers.roles import roles_permitidos

inscripcion_bp = Blueprint('inscripciones', __name__, url_prefix='/inscripciones')

# LISTAR
@inscripcion_bp.route('/')
@roles_permitidos('admin', 'docente', 'estudiante')
def index():
    rol = session.get('rol')
    if rol == 'estudiante': 
        estudiante_id = session.get('usuario_id_estudiante')
        inscripciones = Inscripcion.query.filter_by(estudiante_id=estudiante_id).all()
    else:
        # Cargar todas las inscripciones con su paralelo
        inscripciones = Inscripcion.query.order_by(Inscripcion.id.desc()).all()

    return inscripcion_view.list(inscripciones)


# FORM CREAR
@inscripcion_bp.route('/create')
@roles_permitidos('admin', 'docente')
def create():
    estudiantes = Estudiante.query.all()
    carreras = Carrera.query.all()
    semestres = Semestre.query.all()
    materias = Materia.query.all()
    turnos = Turno.query.all()
    gestiones = Gestion.query.all()
    paralelos = Paralelo.query.all()
    return inscripcion_view.create(estudiantes, carreras, semestres, materias, turnos, gestiones,paralelos)


# GUARDAR
@inscripcion_bp.route('/store', methods=['POST'])
@roles_permitidos('admin', 'docente')
def store():
    try:
        estudiante_id = int(request.form.get('estudiante_id'))
        carrera_id = int(request.form.get('carrera_id'))
        semestre_id = int(request.form.get('semestre_id'))
        materia_id = int(request.form.get('materia_id'))
        turno_id = int(request.form.get('turno_id'))
        gestion_id = int(request.form.get('gestion_id'))
        paralelo_id = int(request.form.get('paralelo_id'))

        # Convertir fecha a objeto date
        fecha_str = request.form.get('fecha_inscripcion')  # string desde el formulario
        if fecha_str:
            fecha = datetime.strptime(fecha_str, '%Y-%m-%d').date()
        else:
            fecha = date.today()  # fecha actual si no se selecciona
    except (TypeError, ValueError):
        flash("Datos inválidos, revisa los campos", "danger")
        return redirect(url_for('inscripciones.create'))

    # Crear y guardar nueva inscripción
    nueva = Inscripcion(
        estudiante_id=estudiante_id,
        carrera_id=carrera_id,
        semestre_id=semestre_id,
        materia_id=materia_id,
        turno_id=turno_id,
        gestion_id=gestion_id,
        paralelo_id=paralelo_id,
        fecha_inscripcion=fecha
        
    )
    nueva.save()
    flash("Inscripción creada correctamente", "success")
    return redirect(url_for('inscripciones.index'))


# FORM EDITAR (GET)
@inscripcion_bp.route('/edit/<int:id>')
@roles_permitidos('admin', 'docente')
def edit(id):
    # Obtener la inscripción
    insc = Inscripcion.query.get_or_404(id)

    # Cargar datos para los selects
    estudiantes = Estudiante.query.all()
    carreras = Carrera.query.all()
    semestres = Semestre.query.all()
    materias = Materia.query.all()
    turnos = Turno.query.all()
    gestiones = Gestion.query.all()
    paralelos = Paralelo.query.all()

    # Renderizar el template de edición
    return inscripcion_view.edit(
        insc,
        estudiantes,
        carreras,
        semestres,
        materias,
        turnos,
        gestiones,
        paralelos
    )

@inscripcion_bp.route('/update/<int:id>', methods=['POST'])
@roles_permitidos('admin', 'docente')
def update(id):
    insc = Inscripcion.query.get_or_404(id)
    try:
        insc.estudiante_id = int(request.form.get('estudiante_id'))
        insc.carrera_id = int(request.form.get('carrera_id'))
        insc.semestre_id = int(request.form.get('semestre_id'))
        insc.materia_id = int(request.form.get('materia_id'))
        insc.turno_id = int(request.form.get('turno_id'))
        insc.gestion_id = int(request.form.get('gestion_id'))
        insc.paralelo_id = int(request.form.get('paralelo_id'))
        fecha_str = request.form.get('fecha_inscripcion')
        if fecha_str:
            insc.fecha_inscripcion = datetime.strptime(fecha_str, '%Y-%m-%d').date()
        else:
            insc.fecha_inscripcion = date.today()
    except (TypeError, ValueError):
        flash("Datos inválidos, revisa los campos", "danger")
        return redirect(url_for('inscripciones.edit', id=id))

    insc.save()
    flash("Inscripción actualizada correctamente", "success")
    return redirect(url_for('inscripciones.index'))

# ELIMINAR
@inscripcion_bp.route('/delete/<int:id>')
@roles_permitidos('admin')
def delete(id):
    insc = Inscripcion.query.get_or_404(id)
    insc.delete()
    flash("Inscripción eliminada correctamente", "success")
    return redirect(url_for('inscripciones.index'))


