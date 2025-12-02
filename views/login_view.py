# views/login_view.py
from flask import render_template

def index():
    return render_template("login/index.html", error=None)

def error(msg):
    return render_template("login/index.html", error=msg)
