# POOClases/POOClases.py

from flask import Flask, render_template
from poo_logic.figura import Figura
import sys
import os

# Agrega la ruta base del proyecto al path (NECESARIO para la ejecución con tu lanzador)
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

app = Flask(__name__)

@app.route('/')
def index():
    # --- Lógica de index.php traducida ---

    # 1. Objeto Triángulo (new figura("triangulo", 4, 6, 8))
    Objf = Figura("triangulo", 4, 6, 8)
    Objf.area()
    Objf.perimetro()
    
    # 2. Objeto Rectángulo (new figura("rectangulo", 4, 6))
    ObjC = Figura("rectangulo", 4, 6)
    ObjC.area()
    ObjC.perimetro()
    
    # Preparamos los datos para enviarlos a la plantilla
    resultados = [
        {
            'tipo': Objf.tipo,
            'lados': [Objf.lado1, Objf.lado2, Objf.lado3],
            'area': Objf.GetArea(),
            'perimetro': Objf.GetPerimetro(),
            'obj_repr': Objf.__dict__ # Similar a print_r()
        },
        {
            'tipo': ObjC.tipo,
            'lados': [ObjC.lado1, ObjC.lado2],
            'area': ObjC.GetArea(),
            'perimetro': ObjC.GetPerimetro(),
            'obj_repr': ObjC.__dict__
        }
    ]
    
    return render_template('figuras.html', resultados=resultados)

if __name__ == '__main__':
    # Usar un puerto diferente si Tarea03_PaisesPOO.py también está corriendo
    app.run(debug=True, port=5001)