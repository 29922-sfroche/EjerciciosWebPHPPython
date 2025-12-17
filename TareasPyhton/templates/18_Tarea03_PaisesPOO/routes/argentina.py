from flask import Blueprint, render_template
from data.argentina import get_data_argentina
bp_argentina = Blueprint('argentina_bp', __name__, url_prefix='/argentina')
@bp_argentina.route('/')
def argentina_home():
    return render_template('argentina.html', pais_data=get_data_argentina())