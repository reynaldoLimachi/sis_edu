from flask import render_template

def list(inscripciones):
    return render_template('inscripciones/index.html', inscripciones=inscripciones)

def create(estudiantes, carreras, semestres, materias, turnos, gestiones, paralelos):
    return render_template(
        'inscripciones/create.html',
        estudiantes=estudiantes,
        carreras=carreras,
        semestres=semestres,
        materias=materias,
        turnos=turnos,
        gestiones=gestiones,
        paralelos=paralelos  # agregado
    )

def edit(inscripcion, estudiantes, carreras, semestres, materias, turnos, gestiones, paralelos):
    return render_template(
        'inscripciones/edit.html',
        inscripcion=inscripcion,
        estudiantes=estudiantes,
        carreras=carreras,
        semestres=semestres,
        materias=materias,
        turnos=turnos,
        gestiones=gestiones,
        paralelos=paralelos  # agregado
    )
