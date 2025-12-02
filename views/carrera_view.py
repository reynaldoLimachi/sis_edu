# views/carrera_view.py
from flask import render_template

def list(carreras):
    return render_template('carreras/index.html', carreras=carreras)

def create():
    return render_template('carreras/create.html')

def edit(carrera):
    return render_template('carreras/edit.html', carrera=carrera)