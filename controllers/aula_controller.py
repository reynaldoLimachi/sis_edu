from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.aula_model import Aula
from database import db

aula_bp = Blueprint('aulas', __name__)

# Listar aulas
@aula_bp.route('/aulas')
def index():
    aulas = Aula.query.all()
    return render_template('aulas/index.html', aulas=aulas)

# Crear aula
@aula_bp.route('/aulas/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        nombre = request.form['nombre']
        capacidad = request.form['capacidad']

        nueva_aula = Aula(nombre=nombre, capacidad=capacidad)
        db.session.add(nueva_aula)
        db.session.commit()
        flash('Aula creada correctamente', 'success')
        return redirect(url_for('aulas.index'))

    return render_template('aulas/create.html')

# Editar aula
@aula_bp.route('/aulas/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    aula = Aula.query.get(id)
    if request.method == 'POST':
        aula.nombre = request.form['nombre']
        aula.capacidad = request.form['capacidad']
        db.session.commit()
        flash('Aula actualizada', 'success')
        return redirect(url_for('aulas.index'))

    return render_template('aulas/edit.html', aula=aula)

# Eliminar aula
@aula_bp.route('/aulas/delete/<int:id>', methods=['POST'])
def delete(id):
    aula = Aula.query.get(id)
    db.session.delete(aula)
    db.session.commit()
    flash('Aula eliminada', 'success')
    return redirect(url_for('aulas.index'))
