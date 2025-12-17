from flask import Flask, request, send_from_directory
import os

app = Flask(__name__)

# ======================================================
# RUTA BASE DEL ARCHIVO
# ======================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGENES_DIR = os.path.join(BASE_DIR, "..", "..", "Imagenes")

# ======================================================
# SERVIR IMÁGENES
# ======================================================
@app.route("/Imagenes/<path:filename>")
def imagenes(filename):
    return send_from_directory(IMAGENES_DIR, filename)

# ======================================================
# FUNCIONES
# ======================================================
def factorial(num):
    if num <= 1:
        return 1
    f = 1
    for i in range(2, num + 1):
        f *= i
    return f

def combinaciones(n, r):
    return factorial(n) // (factorial(r) * factorial(n - r))

# ======================================================
# RUTA PRINCIPAL
# ======================================================
@app.route("/", methods=["GET", "POST"])
def pascal():

    triangulo_html = ""
    num = None

    if request.method == "POST":
        try:
            num = int(request.form.get("num", 0))
            if num < 1 or num > 10:
                raise ValueError
        except:
            num = None

        if num:
            espacio_num = 7
            triangulo_html += "<pre class='triangulo'>"

            for fila in range(num):
                triangulo_html += " " * int((num - fila) * (espacio_num / 2))

                for col in range(fila + 1):
                    valor = combinaciones(fila, col)
                    texto = str(valor).center(espacio_num)
                    texto = texto.replace(" ", "&nbsp;")
                    triangulo_html += texto

                triangulo_html += "\n"

            triangulo_html += "</pre>"

    return f"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Triángulo de Pascal</title>

<style>
    body {{
        margin: 0;
        font-family: Arial;
    }}

    #background {{
        position: absolute;
        width: 99%;
        height: 190%;
        z-index: -1;
    }}

    #fixed {{
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
    }}

    .triangulo {{
        font-family: monospace;
        font-size: 22px;
        line-height: 1.4;
        text-align: center;
    }}
    
    .triangulo-wrapper {{
    width: 100%;
    display: flex;
    justify-content: center;
    margin-top: 40px;
}}

.triangulo-box {{
    background-color: rgba(255, 255, 255, 0.85);
    padding: 20px 40px;
    border-radius: 10px;
}}
   
</style>

</head>

<body>

<img id="background" src="/Imagenes/fondo.jpg">

<div id="fixed">

<br><br><br>

<div style="padding-left:510px;">
    <img src="/Imagenes/selloespe.jpg" height="100">
</div>

<div style="padding-left:395px;">
    <h2>
        <p style="text-align:center; color:#165014;">DEPARTAMENTO DE CIENCIAS DE LA COMPUTACIÓN</p>
        <p style="text-align:center; color:#165014;">INGENIERÍA EN SISTEMAS E INFORMÁTICA</p>
    </h2>
    <h3>
        <p style="text-align:center; color:#165014;">APLICACION DE TECNOLOGIAS WEB</p>
    </h3>
</div>

<div style="padding-left:100px;">
    <h4><p style="color:#1f1450;">Integrante: Alisson Cuenca</p></h4>
    <h4><p style="color:#1f1450;">NRC: 29071</p></h4>
</div>

<div style="padding-left:250px;">
    <br><br><br>
    <h2><p style="text-align:center">Triángulo de Pascal</p></h2>
</div>

<center>
<form method="POST">
    <p><b>Ingrese un número (1 a 10):</b></p>

    <input type="number"
           name="num"
           required
           min="1"
           max="10"
           step="1">

    <br><br>
    <input type="submit" value="Generar Triángulo">
</form>
</center>

<br>

<div class="triangulo-wrapper">
    <div class="triangulo-box">
        {triangulo_html}
    </div>
</div>


<br>
<center>

    <a href="/">Salir</a>
</center>

</div>

</body>
</html>
"""

# ======================================================
# EJECUCIÓN
# ======================================================
if __name__ == "__main__":
    app.run(debug=True)
