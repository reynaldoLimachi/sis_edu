from run import app
from database import db
from eralchemy import render_er

with app.app_context():
    try:
        # Obtener la URI de la base de datos desde Flask
        database_uri = app.config['SQLALCHEMY_DATABASE_URI']

        # Generar el diagrama ER
        render_er(database_uri, 'diagrama_sis_edu.png')
        print("Diagrama generado correctamente: diagrama_sis_edu.png")

    except Exception as e:
        print("Error generando el diagrama:", e)
