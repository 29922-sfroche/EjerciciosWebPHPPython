# AbstractasPOO/AbstractasPOO.py

from flask import Flask, render_template, request
import sys
import os
import math
import pprint
import random

# 1. Configuración de Rutas de Importación
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

# 2. Importa todas las clases concretas
try:
    from poo_abstractas.cuadrado import Cuadrado
    from poo_abstractas.rectangulo import Rectangulo
    from poo_abstractas.triangulo import Triangulo
    from poo_abstractas.rombo import Rombo
    from poo_abstractas.pentagono import Pentagono
except ImportError as e:
    print(f"ERROR CRÍTICO DE IMPORTACIÓN: {e}")

app = Flask(__name__, template_folder='templates')
app.config['TEMPLATES_AUTO_RELOAD'] = True

CLASE_MAP = {
    "cuadrado": Cuadrado,
    "rectangulo": Rectangulo,
    "triangulo": Triangulo,
    "rombo": Rombo,
    "pentagono": Pentagono,
}

# Función auxiliar para formatear arrays (simula print_r)
def format_array_output(data, name):
    html = f"PETICION {name}<br>"
    html += "<pre>Array\n(\n"
    data_dict = dict(data)
    post_array_str = pprint.pformat(data_dict, indent=4)
    post_array_str = post_array_str.replace('{', '').replace('}', '').replace("'", "")
    for line in post_array_str.splitlines():
        if ':' in line:
            key, value = line.split(':', 1)
            html += f"    [{key.strip()}] => {value.strip()}\n"
        else:
            html += f"    {line}\n"
    html += ")\n</pre>"
    return html


# ✅ IMPORTANTE: esta app internamente es '/', el menú es quien la “monta” en /POOAbstracta/AbstractasPOO.py
@app.route('/', methods=['GET', 'POST'])
def index():

    # --- Manejo POST ---
    if request.method == 'POST' and 'calcular' in request.form:

        tipo = request.form.get('tipo')
        error_message = None
        objf = None

        try:
            l1 = float(request.form.get('l1') or 0.0)
            l2 = float(request.form.get('l2') or 0.0)
            l3 = float(request.form.get('l3') or 0.0)

            ClaseFigura = CLASE_MAP.get(tipo)

            if ClaseFigura:
                if tipo == "cuadrado":
                    objf = ClaseFigura(tipo, l1)
                elif tipo == "rectangulo":
                    objf = ClaseFigura(tipo, l1, l2)
                else:
                    objf = ClaseFigura(tipo, l1, l2, l3)

                objf.area()
                objf.perimetro()

                area = f"{objf.get_area():.2f}".rstrip('0').rstrip('.')
                perimetro = int(round(objf.get_perimetro()))
            else:
                error_message = "Figura no reconocida."

        except ValueError:
            error_message = "Error de Datos: Asegúrate de ingresar solo valores numéricos válidos."
        except Exception as e:
            error_message = f"Error de Cálculo ({tipo}): {str(e)}. Verifica la validez de los lados."

        # Construir HTML resultados
        html_output = "<html><head>"

        # ✅ REDIRECCIÓN CORRECTA: vuelve EXACTAMENTE a /POOAbstracta/AbstractasPOO.py (la ruta real usada)
        if not error_message:
            random_key = random.randint(1, 999)

            # request.path = la ruta exacta con la que estás accediendo (ej: /POOAbstracta/AbstractasPOO.py)
            redirect_url = f"{request.path}?key={random_key}"

            html_output += f'<meta http-equiv="refresh" content="10;url={redirect_url}">'

        html_output += "</head><body>"

        # Mostrar POST
        html_output += format_array_output(request.form, 'POST')

        # Mostrar resultados / errores
        if error_message:
            html_output += f"<h3 style='color:red;'>ERROR: {error_message}</h3>"
        elif objf:
            html_output += "<h2>Resultados</h2>"
            html_output += f"El área del {objf.get_tipo()} es: <strong>{area}</strong>"
            html_output += f"<br>El perímetro del {objf.get_tipo()} es: <strong>{perimetro}</strong>"

        html_output += "</body></html>"
        return html_output

    # --- Manejo GET ---
    else:
        html_content = ""

        if request.args.get('key'):
            mensaje_get = "CARITA .... has regresado de nuevo !!!!!<br><br><br>"
            html_content += f"<p>{mensaje_get}</p>"

        html_content += format_array_output(request.args, 'GET')

        html_content += render_template(
            'form_figuras.html',
            tipo_seleccionado=request.args.get('tipo', 'cuadrado')
        )

        return html_content


if __name__ == "__main__":
    app.run(debug=True)
