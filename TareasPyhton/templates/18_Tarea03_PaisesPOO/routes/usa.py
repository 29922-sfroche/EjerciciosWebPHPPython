# Tarea03_PaisesPOO/routes/usa.py
from flask import Blueprint, render_template
from data.usa import get_data_usa

bp_usa = Blueprint('usa_bp', __name__, url_prefix='/usa')

@bp_usa.route('/')
def usa_home():
    datos = get_data_usa()
    return render_template('usa.html', pais_data=datos)