# views/certificado_view.py
from flask import render_template

def list(certificados):
    return render_template('certificados/index.html', certificados=certificados)

def create(estudiantes, carreras):
    return render_template('certificados/create.html', estudiantes=estudiantes, carreras=carreras)

def edit(certificado, estudiantes, carreras):
    return render_template('certificados/edit.html', certificado=certificado, estudiantes=estudiantes, carreras=carreras)
