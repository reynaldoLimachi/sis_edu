from flask import render_template

def list(gestiones, aulas):
    return render_template('gestiones/index.html', gestiones=gestiones, aulas=aulas)

def create():
    return render_template('gestiones/create.html')

def edit(gestion):
    return render_template('gestiones/edit.html', gestion=gestion)
