# Tarea03_PaisesPOO/app.py

from flask import Flask, render_template

# 💥 IMPORTACIONES ABSOLUTAS (Crucial para el lanzador dinámico) 💥
from routes.argentina import bp_argentina
from routes.colombia import bp_colombia
from routes.ecuador import bp_ecuador
from routes.mexico import bp_mexico
from routes.usa import bp_usa

# Inicialización de la aplicación
# NOTA: El template_folder se resolverá automáticamente dentro del lanzador.
app = Flask(__name__) 

# 2. Registro de TODOS los Blueprints
app.register_blueprint(bp_argentina)
app.register_blueprint(bp_colombia)
app.register_blueprint(bp_ecuador)
app.register_blueprint(bp_mexico)
app.register_blueprint(bp_usa)

# 3. Ruta principal (el menú)
@app.route('/')
def index():
    # El lanzador espera la URL con el nombre de la carpeta y el archivo
    # Basado en tu estructura, la carpeta es 'Tarea03_PaisesPOO'
    BASE_URL = '/Tarea03_PaisesPOO/app.py'

    # Lista de los 5 países y la URL completa
    paises = [
        {'nombre': 'Argentina', 'url_path': f'{BASE_URL}/argentina/'},
        {'nombre': 'Colombia', 'url_path': f'{BASE_URL}/colombia/'},
        {'nombre': 'Ecuador', 'url_path': f'{BASE_URL}/ecuador/'},
        {'nombre': 'México', 'url_path': f'{BASE_URL}/mexico/'},
        {'nombre': 'USA', 'url_path': f'{BASE_URL}/usa/'},
    ]
    
    return render_template('menu.html', paises=paises)

if __name__ == '__main__':
    app.run(debug=True)