# views/estudiante_view.py
from flask import render_template

def list(estudiantes):
    return render_template('estudiantes/index.html', estudiantes=estudiantes)

def create():
    return render_template('estudiantes/create.html')

def edit(estudiante):
    return render_template("estudiantes/edit.html", estudiante=estudiante)
