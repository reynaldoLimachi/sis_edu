from functools import wraps
from flask import session, redirect, url_for, flash

def roles_permitidos(*roles):
    roles_lower = [r.lower() for r in roles]

    def decorador(f):
        @wraps(f)
        def decorada(*args, **kwargs):
            rol_actual = session.get('rol', '').lower()

            # No hay sesión
            if not rol_actual:
                flash("Debes iniciar sesión", "warning")
                return redirect(url_for('login.login'))

            # Rol no permitido
            if rol_actual not in roles_lower:
                flash("No tienes permiso para acceder a esta sección", "danger")
                return redirect(url_for('home'))

            return f(*args, **kwargs)
        return decorada
    return decorador
