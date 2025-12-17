# Tarea03_PaisesPOO/routes/ecuador.py
from flask import Blueprint, render_template
from data.ecuador import get_data_ecuador

bp_ecuador = Blueprint('ecuador_bp', __name__, url_prefix='/ecuador')

@bp_ecuador.route('/')
def ecuador_home():
    datos = get_data_ecuador()
    return render_template('ecuador.html', pais_data=datos)