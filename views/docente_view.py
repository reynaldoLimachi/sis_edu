from flask import render_template

def list(docentes):
    return render_template('docentes/index.html', docentes=docentes)

def create():
    return render_template('docentes/create.html')

def edit(docente):
    return render_template('docentes/edit.html', docente=docente)
