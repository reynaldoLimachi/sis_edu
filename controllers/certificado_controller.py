from flask import Blueprint, render_template, redirect, url_for, flash, request
from models.certificado_model import Certificado, db
from models.estudiante_model import Estudiante
from models.carrera_model import Carrera
from services.certificado_service import estudiante_habilitado
from helpers.roles import roles_permitidos

certificado_bp = Blueprint('certificados', __name__, url_prefix='/certificados')

# LISTAR CERTIFICADOS
@certificado_bp.route('/')
@roles_permitidos('admin')
def index():
    certificados = Certificado.query.all()
    return render_template('certificados/index.html', certificados=certificados)

# FORMULARIO CREAR
@certificado_bp.route('/create')
@roles_permitidos('admin')
def create():
    estudiantes = Estudiante.query.all()
    carreras = Carrera.query.all()
    return render_template('certificados/create.html', estudiantes=estudiantes, carreras=carreras)

# GUARDAR CERTIFICADO
@certificado_bp.route('/store', methods=['POST'])
@roles_permitidos('admin')
def store():
    estudiante_id = int(request.form['estudiante_id'])
    carrera_id = int(request.form['carrera_id'])
    descripcion = request.form['descripcion']

    # VALIDAR HABILITACIÓN
    habilitado, mensaje = estudiante_habilitado(estudiante_id)

    if not habilitado:
        flash(mensaje, "danger")
        return redirect(url_for('certificados.create'))

    certificado = Certificado(
        estudiante_id=estudiante_id,
        carrera_id=carrera_id,
        descripcion=descripcion
    )

    db.session.add(certificado)
    db.session.commit()

    flash("Certificado emitido correctamente", "success")
    return redirect(url_for('certificados.index'))
# VISTA DETALLE CERTIFICADO
@certificado_bp.route('/view/<int:id>')
@roles_permitidos('admin')
def view(id):
    certificado = Certificado.query.get_or_404(id)
    return render_template('certificados/view.html', certificado=certificado)

# GENERAR PDF DEL CERTIFICADO
@certificado_bp.route('/pdf/<int:id>')
@roles_permitidos('admin')
def pdf(id):
    certificado = Certificado.query.get_or_404(id)
    rendered = render_template('certificados/pdf.html', certificado=certificado)

    import pdfkit
    pdf = pdfkit.from_string(rendered, False)
    from flask import make_response
    response = make_response(pdf)
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = f'attachment; filename=certificado_{certificado.id}.pdf'
    return response

