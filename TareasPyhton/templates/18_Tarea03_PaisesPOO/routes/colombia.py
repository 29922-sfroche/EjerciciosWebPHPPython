# Tarea03_PaisesPOO/routes/colombia.py

from flask import Blueprint, render_template
# 💥 IMPORTACIÓN ABSOLUTA 💥
from data.colombia import get_data_colombia

# Definición del Blueprint
bp_colombia = Blueprint('colombia_bp', __name__, url_prefix='/colombia')

@bp_colombia.route('/')
def colombia_home():
    """Ruta principal de Colombia: /colombia/"""
    datos = get_data_colombia()
    return render_template('colombia.html', pais_data=datos)