# controllers/panel_estudiante_controller.py
from flask import Blueprint, session, redirect, url_for, flash, render_template
from models.estudiante_model import Estudiante
from models.inscripcion_model import Inscripcion
from models.notas_model import Nota
from models.materia_model import Materia

import io
from flask import make_response
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors

panel_estudiante_bp = Blueprint('panel_estudiante', __name__, url_prefix='/panel_estudiante')

# -------------------------------
# PANEL PRINCIPAL DEL ESTUDIANTE
# -------------------------------
@panel_estudiante_bp.route('/')
def index():
    if session.get('rol') != 'estudiante':
        return redirect(url_for('home'))

    estudiante_id = session.get('usuario_id')
    estudiante = Estudiante.query.get(estudiante_id)
    
    # Traemos todas las notas del estudiante
    notas = Nota.query.filter_by(estudiante_id=estudiante_id).all()

    materias = []
    for n in notas:
        materia = n.materia
        docente = materia.docente if materia else None
        materias.append({
            "materia": materia,
            "docente": docente,
            "nota": n
        })

    return render_template('panel_estudiante/mis_notas.html', materias=materias, estudiante=estudiante)



# -------------------------------------------
# REPORTE PDF SIMPLIFICADO DE NOTAS DEL ESTUDIANTE
# Solo campos: Materia, Primer Parcial, Segundo Parcial, Tercer Parcial, Nota Final, Estado
# -------------------------------------------
@panel_estudiante_bp.route('/reporte/<int:estudiante_id>')
def reporte_notas_simple(estudiante_id):
    if session.get('rol') != 'estudiante':
        return redirect(url_for('home'))

    estudiante = Estudiante.query.get_or_404(estudiante_id)
    
    # Traemos todas sus notas
    notas = Nota.query.filter_by(estudiante_id=estudiante_id).all()

    # PDF en memoria
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter

    # Logo
    c.drawImage("static/images/logo_cetal.jpg", 465, height-80, width=100, height=50)

    # Encabezado
    c.setFont("Helvetica-Bold", 16)
    c.drawString(170, height-50, "Centro de Estudios Acelerados ")
    c.drawString(240, height-65, "Loreto 'CETAL'")
    c.setFont("Helvetica", 12)

    # Datos estudiante
    c.drawString(40, height-110, f"Estudiante: {estudiante.nombre}")
    c.drawString(40, height-125, f"Nro de Carnet: {getattr(estudiante, 'ci', 'N/A')}")
    c.drawString(40, height-140, f"Email: {estudiante.email}")
    c.drawString(40, height-155, f"Teléfono: {estudiante.telefono}")

    # Tabla de notas
    data = [["Materia", "1er Parcial", "2do Parcial", "3er Parcial", "Nota Final", "Estado"]]
    for n in notas:
        data.append([
            n.materia.nombre,
            f"{int(n.primer_parcial)}",
            f"{int(n.segundo_parcial)}",
            f"{int(n.tercer_parcial)}",
            f"{int(n.promedio)}",
            n.estado
        ])

    table = Table(data, colWidths=[140, 75, 75, 75, 75, 80], hAlign='LEFT')
    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
        ('TEXTCOLOR', (0,0), (-1,0), colors.black),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 12),
        ('GRID', (0,0), (-1,-1), 1, colors.black),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))

    table.wrapOn(c, width, height)
    table.drawOn(c, 40, 630 - len(data)*20)
    c.showPage()
    c.save()

    buffer.seek(0)
    response = make_response(buffer.read())
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = f'inline; filename=Notas_{estudiante.nombre}.pdf'
    return response