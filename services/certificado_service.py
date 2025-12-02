# services/certificado_service.py
from database import db
from models.estudiante_model import Estudiante
from models.materia_model import Materia
from models.notas_model import Nota
from models.semestre_model import Semestre
from sqlalchemy import func

def estudiante_habilitado(estudiante_id, aprobado_text="Aprobado", semestre_minimo=7):
    estudiante = Estudiante.query.get(estudiante_id)
    if not estudiante:
        return False, "Estudiante no encontrado."

    carrera_id = getattr(estudiante, "carrera_id", None)
    if not carrera_id:
        return False, "Estudiante no tiene asignada una carrera."

    total_materias = Materia.query.filter_by(carrera_id=carrera_id).count()
    if total_materias == 0:
        return False, "La carrera no tiene materias registradas."

    aprobadas = (
        db.session.query(func.count(Nota.id))
        .join(Materia, Materia.id == Nota.materia_id)
        .filter(Nota.estudiante_id == estudiante_id)
        .filter(Nota.estado == aprobado_text)
        .filter(Materia.carrera_id == carrera_id)
        .scalar()
    ) or 0

    if aprobadas < total_materias:
        faltan = total_materias - aprobadas
        return False, f"Faltan {faltan} materia(s) aprobada(s)."

    max_semestre_num = (
        db.session.query(func.max(Semestre.numero))
        .join(Materia, Materia.semestre_id == Semestre.id)
        .join(Nota, Nota.materia_id == Materia.id)
        .filter(Nota.estudiante_id == estudiante_id)
        .filter(Nota.estado == aprobado_text)
        .filter(Materia.carrera_id == carrera_id)
        .scalar()
    )

    if not max_semestre_num or max_semestre_num < semestre_minimo:
        return False, f"El estudiante no alcanzó el {semestre_minimo}º semestre."

    return True, "Estudiante habilitado para certificado."
