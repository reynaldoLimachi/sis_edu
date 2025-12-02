# controllers/panel_notas_controller.py
import io
from flask import Blueprint, request, redirect, url_for, session, flash, render_template, make_response
from models.notas_model import db, Nota
from models.estudiante_model import Estudiante
from models.materia_model import Materia
from models.inscripcion_model import Inscripcion
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

panel_notas_bp = Blueprint('panel_notas', __name__, url_prefix='/panel_notas')

# -------------------------------------------
# 1) LISTA DE MATERIAS DEL DOCENTE
# -------------------------------------------
@panel_notas_bp.route('/')
def index():
    if session.get('rol') != 'docente':
        return redirect(url_for('home'))

    docente_id = session.get('usuario_id')
    materias = Materia.query.filter_by(docente_id=docente_id).all()
    return render_template('panel_notas/index.html', materias=materias)

# -------------------------------------------
# 2) LISTAR ESTUDIANTES DE UNA MATERIA
# -------------------------------------------
@panel_notas_bp.route('/materia/<int:materia_id>/estudiantes')
def materia_estudiantes(materia_id):
    if session.get('rol') != 'docente':
        return redirect(url_for('home'))

    docente_id = session.get('usuario_id')

    # Validar que la materia pertenece al docente
    materia = Materia.query.filter_by(id=materia_id, docente_id=docente_id).first()
    if not materia:
        flash("No tienes acceso a esta materia", "danger")
        return redirect(url_for('panel_notas.index'))

    # Traer inscripciones de esa materia
    inscripciones = Inscripcion.query.filter_by(materia_id=materia_id).all()

    # Diccionario para evitar estudiantes duplicados
    estudiantes_dict = {}
    for ins in inscripciones:
        estudiante = ins.estudiante
        if estudiante.id not in estudiantes_dict:
            estudiante.semestre_nombre = ins.semestre.nombre if ins.semestre else "No asignado"
            estudiantes_dict[estudiante.id] = estudiante

    estudiantes = list(estudiantes_dict.values())

    return render_template('panel_notas/materia_estudiantes.html',
                           materia=materia,
                           estudiantes=estudiantes)

# -------------------------------------------
# 3) REGISTRAR NOTAS
# -------------------------------------------
@panel_notas_bp.route('/notas/registrar/<int:estudiante_id>/<int:materia_id>', methods=['GET', 'POST'])
def registrar_notas(estudiante_id, materia_id):
    if session.get('rol') != 'docente':
        return redirect(url_for('home'))

    docente_id = session.get('usuario_id')
    materia = Materia.query.filter_by(id=materia_id, docente_id=docente_id).first()
    if not materia:
        flash("No tienes acceso a esta materia", "danger")
        return redirect(url_for('panel_notas.index'))

    estudiante = Estudiante.query.get_or_404(estudiante_id)

    if request.method == 'POST':
        p1 = float(request.form['primer_parcial'])
        p2 = float(request.form['segundo_parcial'])
        p3 = float(request.form['tercer_parcial'])

        promedio = (p1 + p2 + p3)
        estado = "Aprobado" if promedio >= 51 else "Reprobado"

        nueva = Nota()
        nueva.estudiante_id = estudiante_id
        nueva.materia_id = materia_id
        nueva.primer_parcial = p1
        nueva.segundo_parcial = p2
        nueva.tercer_parcial = p3
        nueva.promedio = promedio
        nueva.estado = estado

        db.session.add(nueva)
        db.session.commit()

        flash(f"Notas registradas correctamente para {estudiante.nombre}", "success")
        return redirect(url_for('panel_notas.materia_estudiantes', materia_id=materia_id))

    return render_template('panel_notas/registrar_notas.html',
                           estudiante=estudiante,
                           materia=materia)

# -------------------------------------------
# 4) EDITAR NOTAS
# -------------------------------------------
@panel_notas_bp.route('/notas/edit/<int:id>', methods=['GET', 'POST'])
def editar_nota(id):
    if session.get('rol') != 'docente':
        return redirect(url_for('home'))

    nota = Nota.query.get_or_404(id)
    docente_id = session.get('usuario_id')

    if nota.materia.docente_id != docente_id:
        flash("No tienes acceso a esta nota", "danger")
        return redirect(url_for('panel_notas.index'))

    if request.method == 'POST':
        nota.primer_parcial = float(request.form['primer_parcial'])
        nota.segundo_parcial = float(request.form['segundo_parcial'])
        nota.tercer_parcial = float(request.form['tercer_parcial'])
        nota.promedio = nota.primer_parcial + nota.segundo_parcial + nota.tercer_parcial
        nota.estado = "Aprobado" if nota.promedio >= 51 else "Reprobado"

        db.session.commit()
        flash("Nota actualizada correctamente", "success")
        return redirect(url_for('panel_notas.materia_estudiantes', materia_id=nota.materia_id))

    return render_template('panel_notas/    r_notas.html', nota=nota)
    
    #return redirect(url_for('panel_notas.registrar_notas', estudiante_id=nota.estudiante_id, materia_id=nota.materia_id))


# -------------------------------------------
# 5) ELIMINAR NOTAS
# -------------------------------------------
@panel_notas_bp.route('/notas/delete/<int:id>')
def eliminar_nota(id):
    if session.get('rol') != 'docente':
        return redirect(url_for('home'))

    nota = Nota.query.get_or_404(id)
    docente_id = session.get('usuario_id')

    if nota.materia.docente_id != docente_id:
        flash("No tienes acceso a esta nota", "danger")
        return redirect(url_for('panel_notas.index'))

    materia_id = nota.materia_id
    db.session.delete(nota)
    db.session.commit()
    flash("Nota eliminada correctamente", "success")
    return redirect(url_for('panel_notas.materia_estudiantes', materia_id=materia_id))

