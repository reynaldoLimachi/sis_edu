# views/semestre_view.py
from flask import render_template

# Listar semestres
def list(semestres):
    return render_template('semestres/index.html', semestres=semestres)

# Crear semestre
def create():
    return render_template('semestres/create.html')

# Editar semestre
def edit(semestre):
    return render_template('semestres/edit.html', semestre=semestre)
