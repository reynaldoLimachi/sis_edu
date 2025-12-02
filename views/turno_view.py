# views/turno_view.py
from flask import render_template
from models.paralelo_model import Paralelo

# Listar turnos
def list(turnos, paralelos):
    # Ambas listas deben llegar aquí
    return render_template('turnos/index.html', turnos=turnos, paralelos=paralelos)

# Crear turno
def create():
    return render_template('turnos/create.html')

# Editar turno
def edit(turno):
    return render_template('turnos/edit.html', turno=turno)
