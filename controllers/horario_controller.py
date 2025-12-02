from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.horario_model import Horario
from models.paralelo_model import Paralelo
from models.aula_model import Aula
from datetime import datetime
from database import db

horarios_bp = Blueprint('horarios', __name__, url_prefix='/horarios')

#  LISTAR HORARIOS
@horarios_bp.route('/')
def index():
    horarios = Horario.query.all()
    return render_template('horarios/index.html', horarios=horarios)


# FORMULARIO PARA CREAR
@horarios_bp.route('/create')
def create():
    paralelos = Paralelo.query.all()
    aulas = Aula.query.all()
    dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado"]

    return render_template('horarios/create.html',
                           paralelos=paralelos,
                           aulas=aulas,
                           dias=dias)


#  GUARDAR NUEVO HORARIO
@horarios_bp.route('/store', methods=['POST'])
def store():
    paralelo_id = request.form['paralelo_id']
    dia = request.form['dia']
    aula_id = request.form['aula_id']

    # Convertir horas de string a datetime.time
    hora_inicio = datetime.strptime(request.form['hora_inicio'], '%H:%M').time()
    hora_fin = datetime.strptime(request.form['hora_fin'], '%H:%M').time()

    # VALIDAR CHOQUE DE HORARIO DEL DOCENTE
    paralelo = Paralelo.query.get(paralelo_id)
    docente_id = paralelo.docente_id

    choque_docente = Horario.query.join(Paralelo).filter(
        Paralelo.docente_id == docente_id,
        Horario.dia == dia,
        Horario.hora_inicio < hora_fin,
        Horario.hora_fin > hora_inicio
    ).first()

    if choque_docente:
        flash("El docente ya tiene un horario que choca.", "danger")
        return redirect(url_for('horarios.create'))

    # VALIDAR CHOQUE DE AULA
    choque_aula = Horario.query.filter(
        Horario.aula_id == aula_id,
        Horario.dia == dia,
        Horario.hora_inicio < hora_fin,
        Horario.hora_fin > hora_inicio
    ).first()

    if choque_aula:
        flash("El aula está ocupada en ese horario.", "danger")
        return redirect(url_for('horarios.create'))

    # GUARDAR
    nuevo = Horario(
        paralelo_id=paralelo_id,
        dia=dia,
        hora_inicio=hora_inicio,
        hora_fin=hora_fin,
        aula_id=aula_id
    )

    db.session.add(nuevo)
    db.session.commit()

    flash("Horario registrado correctamente", "success")
    return redirect(url_for('horarios.index'))

#EDITAR
@horarios_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    horario = Horario.query.get(id)
    if not horario:
        flash("Horario no encontrado", "danger")
        return redirect(url_for('horarios.index'))

    paralelos = Paralelo.query.all()
    aulas = Aula.query.all()
    dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado"]

    if request.method == 'POST':
        try:
            # Convertir horas string a datetime.time
            hora_inicio = datetime.strptime(request.form['hora_inicio'], '%H:%M').time()
            hora_fin = datetime.strptime(request.form['hora_fin'], '%H:%M').time()

            # Asignar valores al modelo
            horario.paralelo_id = int(request.form['paralelo_id'])
            horario.aula_id = int(request.form['aula_id'])
            horario.dia = request.form['dia']
            horario.hora_inicio = hora_inicio
            horario.hora_fin = hora_fin

            db.session.commit()
            flash("Horario actualizado correctamente", "success")
        except Exception as e:
            db.session.rollback()
            flash(f"Error al actualizar horario: {e}", "danger")

        return redirect(url_for('horarios.index'))

    # GET: mostrar formulario con datos existentes
    return render_template('horarios/edit.html',
                           horario=horario,
                           paralelos=paralelos,
                           aulas=aulas,
                           dias=dias)

# 👉 ACTUALIZAR
@horarios_bp.route('/update/<int:id>', methods=['POST'])
def update(id):
    horario = Horario.query.get(id)
    if not horario:
        flash("Horario no encontrado", "danger")
        return redirect(url_for('horarios.index'))

    # Convertir strings a datetime.time
    horario.hora_inicio = datetime.strptime(request.form['hora_inicio'], '%H:%M').time()
    horario.hora_fin = datetime.strptime(request.form['hora_fin'], '%H:%M').time()

    # Asignar los demás campos
    horario.paralelo_id = int(request.form['paralelo_id'])
    horario.dia = request.form['dia']
    horario.aula_id = int(request.form['aula_id'])

    db.session.commit()
    flash("✔ Horario actualizado correctamente", "success")
    return redirect(url_for('horarios.index'))
