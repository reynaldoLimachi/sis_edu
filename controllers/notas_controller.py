# controllers/notas_controller.py
import io
from flask import Blueprint, request, redirect, url_for, session,flash,render_template
from models.notas_model import db, Nota
from models.estudiante_model import Estudiante
from models.carrera_model import Carrera
from models.materia_model import Materia
from reportlab.lib import colors
from reportlab.platypus import Table, TableStyle
from views import notas_view
from flask import make_response
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
#from weasyprint import HTML
from models.inscripcion_model import Inscripcion
from helpers.roles import roles_permitidos  

notas_bp = Blueprint('notas', __name__, url_prefix='/notas')

# 1) ADMIN: Lista de carreras
@notas_bp.route('/')
@roles_permitidos('admin')
def index():
    carreras = Carrera.query.all()
    return notas_view.carreras(carreras)

# 2) ADMIN: Estudiantes por carrera
@notas_bp.route('/carrera/<int:id_carrera>')
@roles_permitidos('admin')
def estudiantes_por_carrera(id_carrera):
    estudiantes = Estudiante.query.filter_by(carrera_id=id_carrera).all()
    carrera = Carrera.query.get(id_carrera)
    return notas_view.estudiantes(estudiantes, carrera)

# 3) ADMIN: Notas del estudiante
@notas_bp.route('/estudiante/<int:id_estudiante>')
@roles_permitidos('admin')
def notas_por_estudiante(id_estudiante):
    estudiante = Estudiante.query.get(id_estudiante)
    notas = Nota.query.filter_by(estudiante_id=id_estudiante).all()
    materias = Materia.query.all()
    return notas_view.notas(estudiante, notas, materias)


@notas_bp.route('/store', methods=['POST'])
@roles_permitidos('admin', 'Docente')
def store():
    estudiante_id = request.form['estudiante_id']
    materia_id = request.form['materia_id']
    p1 = float(request.form['primer_parcial'])
    p2 = float(request.form['segundo_parcial'])
    p3 = float(request.form['tercer_parcial'])

      # Calcular promedio y estado
    promedio = (p1 + p2 + p3)
    estado = "Aprobado" if promedio >= 51 else "Reprobado"

    nueva = Nota()  # constructor por defecto
    nueva.estudiante_id = estudiante_id
    nueva.materia_id = materia_id
    nueva.primer_parcial = p1
    nueva.segundo_parcial = p2
    nueva.tercer_parcial = p3
    nueva.promedio = promedio
    nueva.estado = estado
    db.session.add(nueva)
    db.session.commit()

    flash("Notas registradas correctamente", "success")
    return redirect(url_for('notas.notas_por_estudiante', id_estudiante=estudiante_id))

@notas_bp.route('/edit/<int:id>')
@roles_permitidos('admin', 'Docente')
def edit(id):
    nota = Nota.query.get(id)
    estudiantes = Estudiante.query.all()
    materias = Materia.query.all()
    return notas_view.edit(nota, estudiantes, materias)

# ACTUALIZAR
@notas_bp.route('/update/<int:id>', methods=['POST'])
@roles_permitidos('admin', 'Docente')
def update(id):
    nota = Nota.query.get(id)
    estudiante_id = nota.estudiante_id
    nota.estudiante_id = request.form['estudiante_id']
    nota.materia_id = request.form['materia_id']
    nota.primer_parcial = float(request.form['primer_parcial'])
    nota.segundo_parcial = float(request.form['segundo_parcial'])
    nota.tercer_parcial = float(request.form['tercer_parcial'])

    nota.promedio = nota.primer_parcial + nota.segundo_parcial + nota.tercer_parcial
    nota.estado = "Aprobado" if nota.promedio >= 51 else "Reprobado"

    db.session.commit()
    flash("Nota actualizada correctamente", "success")
    return redirect(url_for('notas.notas_por_estudiante', id_estudiante=estudiante_id))

# ELIMINAR
@notas_bp.route('/delete/<int:id>')
@roles_permitidos('admin', 'Docente')
def delete(id):
    nota = Nota.query.get(id)
    estudiante_id = nota.estudiante_id 
    db.session.delete(nota)
    db.session.commit()
    flash("Nota eliminada correctamente", "success")
    # Redirige a la página del estudiante
    return redirect(url_for('notas.notas_por_estudiante', id_estudiante=estudiante_id))

@notas_bp.route('/carrera/<int:id_carrera>/semestres')
@roles_permitidos('admin')
def semestres_por_carrera(id_carrera):
    carrera = Carrera.query.get(id_carrera)
    # Lista de semestres
    semestres = [
        "1ro", "2do", "3ro", "4to", "5to", "6to", "7mo"
    ]
    return render_template('notas/semestres.html', carrera=carrera, semestres=semestres)


#LISTAR ESTUDIANTES
@notas_bp.route('/carrera/<int:id_carrera>/semestre/<int:semestre>')
@roles_permitidos('admin')
def estudiantes_por_semestre(id_carrera, semestre):
    # Filtramos inscripciones por carrera y semestre
    inscripciones = Inscripcion.query.filter_by(carrera_id=id_carrera, semestre_id=semestre).all()
    
    # Sacamos los estudiantes desde las inscripciones
    estudiantes = [i.estudiante for i in inscripciones]  # estudiante es la relación en tu modelo Inscripcion
    
    carrera = Carrera.query.get(id_carrera)
    return render_template('notas/estudiantes.html', carrera=carrera, estudiantes=estudiantes, semestre=semestre)

# REPORTE PDF
import io
from flask import make_response
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

@notas_bp.route('/estudiante/<int:id_estudiante>/reporte')
@roles_permitidos('admin', 'Docente')
def reporte_historial(id_estudiante):
    estudiante = Estudiante.query.get(id_estudiante)
    notas = Nota.query.filter_by(estudiante_id=id_estudiante).all()

    # Primera inscripción para la carrera
    primera_inscripcion = Inscripcion.query.filter_by(estudiante_id=id_estudiante).first()
    carrera = primera_inscripcion.carrera if primera_inscripcion else None

    # PDF en memoria
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter

    # Logo
    #c.drawImage("static/images/logo.jpg", 470, height-80, width=100, height=50)
    c.drawImage("static/images/logo_cetal.jpg", 465, height-80, width=100, height=50)

    # Títulos
    c.setFont("Helvetica-Bold", 16)
    c.drawString(170, height-50, "Centro de Estudios Acelerados ")
    c.drawString(240, height-65, "Loreto 'CETAL'")
    c.setFont("Helvetica", 12)
    if carrera:
        c.drawString(230, height-85, f"Carrera: {carrera.nombre}")
        c.line(40, height-90, width-40, height-90)

    # Datos estudiante
    c.drawString(40, height-110, f"Estudiante: {estudiante.nombre} ")
    c.drawString(40, height-125, f"Nro de Carnet: {getattr(estudiante, 'ci', 'N/A')}")
    c.drawString(40, height-140, f"Email: {estudiante.email} ")
    c.drawString(40, height-155, f"telefono: {estudiante.telefono} ")

    # Tabla de notas
   # Preparar los datos de la tabla
    data = [["Materia", "1er Parcial", "2do Parcial", "3er Parcial", "Promedio", "Estado"]]
    for n in notas:
        data.append([
            n.materia.nombre,
            f"{n.primer_parcial:.0f}",
            f"{n.segundo_parcial:.0f}",
            f"{n.tercer_parcial:.0f}",
            f"{n.promedio:.0f}",
            n.estado
        ])

# Crear la tabla
    table = Table(data, colWidths=[135, 80, 80, 80, 80, 80], hAlign='LEFT')

# Estilos de la tabla
    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),  # color de cabecera
        ('TEXTCOLOR', (0,0), (-1,0), colors.black),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 12),
        ('GRID', (0,0), (-1,-1), 1, colors.black),  # borde de toda la tabla
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))

# Dibujar la tabla en el PDF
    table.wrapOn(c, width, height)
    table.drawOn(c, 40, 630 - len(data)*20)  # Ajusta la posición vertical
    c.showPage()
    c.save()

    # Pasamos el buffer a Flask Response
    buffer.seek(0)
    response = make_response(buffer.read())
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = f'inline; filename=Historial_{estudiante.nombre}.pdf'
    return response
