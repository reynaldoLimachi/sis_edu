from flask import render_template


# Listar materias
def list(materias, docentes, carreras, semestres):
    return render_template(
        'materias/index.html',
        materias=materias,
        docentes=docentes,
        carreras=carreras,
        semestres=semestres
    )

# Crear materia
def create(docentes, carreras, semestres):
    return render_template(
        'materias/create.html',
        docentes=docentes,
        carreras=carreras,
        semestres=semestres
    )

# Editar materia
def edit(materia, docentes, carreras, semestres):
    return render_template(
        'materias/edit.html',
        materia=materia,
        docentes=docentes,
        carreras=carreras,
        semestres=semestres
    )
