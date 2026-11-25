from flask import Blueprint

bienvenido_bp = Blueprint('bienvenido', __name__)

@bienvenido_bp.route('/bienvenido/')
def mensaje_bienvenida():
    return "Hola, bienvenido a la aplicación Amigos"