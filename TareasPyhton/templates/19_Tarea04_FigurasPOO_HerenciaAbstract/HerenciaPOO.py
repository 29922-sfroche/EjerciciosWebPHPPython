# HerenciaPOO/HerenciaPOO.py

from flask import Flask, render_template
import sys
import os

# Ajuste de ruta necesario para importar las clases correctamente
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Importa las clases derivadas
from poo_herencia.cuadrado import Cuadrado
from poo_herencia.rectangulo import Rectangulo
from poo_herencia.triangulo import Triangulo

app = Flask(__name__)

@app.route('/')
def index():
    # --- Lógica de index.php traducida ---

    # 1. Objeto Cuadrado ($C1 = new cuadrado(4))
    C1 = Cuadrado(4)
    C1.area()
    C1.perimetro()
    
    # 2. Objeto Rectángulo ($R1 = new rectangulo("rectangulo", 5, 4))
    R1 = Rectangulo("rectangulo", 5, 4)
    R1.area()
    R1.perimetro()
    
    # 3. Objeto Triángulo ($T1 = new triangulo("triangulo", 5, 4, 3))
    T1 = Triangulo("triangulo", 5, 4, 3)
    T1.area()
    T1.perimetro()
    
    # Preparamos los datos de salida (simulando los echo y Imprimir() de PHP)
    resultados = [
        {'titulo': "DATOS DEL CUADRADO", 'output': C1.get_output()},
        {'titulo': "DATOS DEL RECTANGULO", 'output': R1.get_output()},
        {'titulo': "DATOS DEL TRIANGULO", 'output': T1.get_output()},
    ]
    
    return render_template('figuras_herencia.html', resultados=resultados)

if __name__ == '__main__':
    # Usar un puerto diferente al predeterminado 5000 para evitar conflictos
    # con Tarea03_PaisesPOO.py
    app.run(debug=True, port=5002)# HerenciaPOO/HerenciaPOO.py

from flask import Flask, render_template
import sys
import os

# Ajuste de ruta necesario para importar las clases correctamente
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Importa las clases derivadas
from poo_herencia.cuadrado import Cuadrado
from poo_herencia.rectangulo import Rectangulo
from poo_herencia.triangulo import Triangulo

app = Flask(__name__)

@app.route('/')
def index():
    # --- Lógica de index.php traducida ---

    # 1. Objeto Cuadrado ($C1 = new cuadrado(4))
    C1 = Cuadrado(4)
    C1.area()
    C1.perimetro()
    
    # 2. Objeto Rectángulo ($R1 = new rectangulo("rectangulo", 5, 4))
    R1 = Rectangulo("rectangulo", 5, 4)
    R1.area()
    R1.perimetro()
    
    # 3. Objeto Triángulo ($T1 = new triangulo("triangulo", 5, 4, 3))
    T1 = Triangulo("triangulo", 5, 4, 3)
    T1.area()
    T1.perimetro()
    
    # Preparamos los datos de salida (simulando los echo y Imprimir() de PHP)
    resultados = [
        {'titulo': "DATOS DEL CUADRADO", 'output': C1.get_output()},
        {'titulo': "DATOS DEL RECTANGULO", 'output': R1.get_output()},
        {'titulo': "DATOS DEL TRIANGULO", 'output': T1.get_output()},
    ]
    
    return render_template('figuras_herencia.html', resultados=resultados)

if __name__ == '__main__':
    # Usar un puerto diferente al predeterminado 5000 para evitar conflictos
    # con Tarea03_PaisesPOO.py
    app.run(debug=True, port=5002)