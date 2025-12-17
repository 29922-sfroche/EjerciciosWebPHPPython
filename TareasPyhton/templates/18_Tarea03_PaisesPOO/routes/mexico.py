# Tarea03_PaisesPOO/routes/mexico.py
from flask import Blueprint, render_template
from data.mexico import get_data_mexico

bp_mexico = Blueprint('mexico_bp', __name__, url_prefix='/mexico')

@bp_mexico.route('/')
def mexico_home():
    datos = get_data_mexico()
    return render_template('mexico.html', pais_data=datos)