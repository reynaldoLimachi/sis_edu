from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.paralelo_model import Paralelo
from models.materia_model import Materia
from models.docente_model import Docente
from models.semestre_model import Semestre
from models.turno_model import Turno
from database import db

paralelos = Blueprint('paralelos', __name__)

# Listar paralelos
@paralelos.route('/paralelos')
def index():
    lista = Paralelo.query.all()
    return render_template('paralelos/index.html', paralelos=lista)

# Crear paralelo
@paralelos.route('/paralelos/create', methods=['GET', 'POST'])
def create():
    materias = Materia.query.all()
    docentes = Docente.query.all()
    semestres = Semestre.query.all()
    turnos = Turno.query.all()

    if request.method == 'POST':
        nombre = request.form['nombre']
        materia_id = request.form['materia_id']
        docente_id = request.form['docente_id']
        semestre_id = request.form['semestre_id']
        turno_id = request.form['turno_id']

        nuevo = Paralelo(
            nombre=nombre,
            materia_id=materia_id,
            docente_id=docente_id,
            semestre_id=semestre_id,
            turno_id=turno_id
        )
        db.session.add(nuevo)
        db.session.commit()
        flash('Paralelo creado correctamente', 'success')
        return redirect(url_for('paralelos.index'))

    return render_template('paralelos/create.html',
                           materias=materias,
                           docentes=docentes,
                           semestres=semestres,
                           turnos=turnos)

########### EDITAR
@paralelos.route('/paralelos/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    paralelo = Paralelo.query.get(id)

    # Traer listas para los select
    materias = Materia.query.all()
    docentes = Docente.query.all()
    semestres = Semestre.query.all()
    turnos = Turno.query.all()

    if request.method == 'POST':
        paralelo.nombre = request.form['nombre']
        paralelo.materia_id = request.form['materia_id']
        paralelo.docente_id = request.form['docente_id']
        paralelo.semestre_id = request.form['semestre_id']
        paralelo.turno_id = request.form['turno_id']
        db.session.commit()
        flash('Paralelo actualizado', 'success')
        return redirect(url_for('paralelos.index'))

    return render_template('paralelos/edit.html',
                           paralelo=paralelo,
                           materias=materias,
                           docentes=docentes,
                           semestres=semestres,
                           turnos=turnos)

#Eliminar Paralelo
@paralelos.route('/paralelos/delete/<int:id>', methods=['POST'])
def delete(id):
    paralelo = Paralelo.query.get(id)
    db.session.delete(paralelo)
    db.session.commit()
    flash('Paralelo eliminado', 'success')
    return redirect(url_for('paralelos.index'))
