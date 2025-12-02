from flask import Flask, session, redirect, url_for, render_template, request
from controllers import login_controller
from controllers import usuario_controller
from controllers import materia_controller
from controllers import docente_controller
from controllers import carrera_controller
from controllers import estudiante_controller
from controllers import inscripcion_controller
from controllers import notas_controller
from controllers import gestion_controller
from controllers import semestre_controller
from controllers import turno_controller
from controllers import certificado_controller
from controllers import horario_controller
from controllers import aula_controller
from controllers import paralelo_controller

from controllers.panel_docente_controller import panel_docente_bp
from controllers.panel_notas_controller import panel_notas_bp
from controllers.panel_estudiante_controller import panel_estudiante_bp
#from controllers.inscripcion_controller import inscripcion_bp



from database import db

app = Flask(__name__)
app.secret_key = "clave_super_secreta"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///sis_edu.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Blueprints
app.register_blueprint(login_controller.login_bp)
app.register_blueprint(usuario_controller.usuario_bp)
app.register_blueprint(materia_controller.materia_bp)
app.register_blueprint(docente_controller.docente_bp)
app.register_blueprint(carrera_controller.carrera_bp)
app.register_blueprint(estudiante_controller.estudiante_bp)
app.register_blueprint(inscripcion_controller.inscripcion_bp)
app.register_blueprint(notas_controller.notas_bp)
app.register_blueprint(gestion_controller.gestion_bp)
app.register_blueprint(semestre_controller.semestre_bp)
app.register_blueprint(turno_controller.turno_bp)
app.register_blueprint(certificado_controller.certificado_bp)
app.register_blueprint(horario_controller.horarios_bp)
app.register_blueprint(paralelo_controller.paralelos)
app.register_blueprint(aula_controller.aula_bp)

app.register_blueprint(panel_docente_bp)
app.register_blueprint(panel_notas_bp)
app.register_blueprint(panel_estudiante_bp)




#app.register_blueprint(inscripcion_bp)


@app.context_processor
def inject_active_path():
    def is_active(path):
        return 'active' if path in str(session.get('last_path', '')) else ''
    return dict(is_active=is_active)

@app.before_request
def store_path():
    session['last_path'] = str(request.path)

@app.route('/')
def inicio_publico():
    # Mostrar la landing pública (index.html) siempre
    return render_template("index.html")

@app.route('/home')
def home():
    if not session.get('usuario_id'):
        return redirect(url_for('login.login'))

    nombre = session.get('nombre')
    rol = session.get('rol')
    return render_template("home.html", nombre=nombre, rol=rol)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
