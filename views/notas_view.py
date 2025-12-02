from flask import render_template

# 1) Mostrar carreras
def carreras(carreras):
    return render_template('notas/carreras.html', carreras=carreras)

# 2) Mostrar estudiantes por carrera
def estudiantes(estudiantes, carrera):
    return render_template('notas/estudiantes.html', estudiantes=estudiantes, carrera=carrera)

# 3) Mostrar notas del estudiante
def notas(estudiante, notas, materias):
    return render_template('notas/notas.html', estudiante=estudiante, notas=notas, materias=materias)

# 4) Editar nota
def edit(nota, estudiantes, materias):
    return render_template('notas/edit.html',nota=nota,estudiantes=estudiantes,materias=materias)