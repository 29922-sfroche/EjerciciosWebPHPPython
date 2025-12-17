from flask import Flask, request, send_from_directory
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@app.route("/Imagenes/<path:filename>")
def imagenes(filename):
    return send_from_directory(
        os.path.join(BASE_DIR, "../Imagenes"),
        filename
    )


# VALIDAR CÉDULA ECUATORIANA
def validar_ci(cedula):

    # Debe tener EXACTAMENTE 10 dígitos
    if len(cedula) != 10 or not cedula.isdigit():
        return False

    # Convertir cédula en arreglo numérico
    dig = [int(d) for d in cedula]

    # Provincia (01–24)
    prov = dig[0] * 10 + dig[1]
    if prov < 1 or prov > 24:
        return False

    # Tercer dígito < 6
    if dig[2] >= 6:
        return False


    # CÁLCULO DEL VERIFICADOR
    suma = 0

    for i in range(9):
        valor = dig[i]

        if i % 2 == 0:
            valor *= 2
            if valor > 9:
                valor -= 9

        suma += valor

    verificador = 10 - (suma % 10)
    if verificador == 10:
        verificador = 0

    return verificador == dig[9]

# RUTA PRINCIPAL
@app.route("/", methods=["GET", "POST"])
def cedula():

    cedula = ""
    mensaje = ""

    if request.method == "POST":
        cedula = request.form.get("cedula", "")
        valida = validar_ci(cedula)
        mensaje = "ES VÁLIDA" if valida else "NO ES VÁLIDA"

    html = f"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Validación de Cédula</title>

<style>
#background {{
    position:absolute;
    width:99%;
    height:130%;
    z-index:-1;
}}

#fixed {{
    position:absolute;
    top:0;
    left:0;
}}

body {{
    font-family: "Times New Roman", serif;
}}
</style>
</head>

<body>

<!-- IMAGEN DE FONDO -->
<img id="background" src="/Imagenes/fondo.jpg" alt="Fondo">

<div id="fixed">

<br><br><br>

<div style="padding-left:510px;">
    <img src="/Imagenes/selloespe.jpg" height="100">
</div>

<div style="padding-left:395px;">
    <h2>
        <p style="text-align:center; color:#165014;">
            DEPARTAMENTO DE CIENCIAS DE LA COMPUTACIÓN
        </p>
        <p style="text-align:center; color:#165014;">
            INGENIERÍA EN SISTEMAS E INFORMÁTICA
        </p>
    </h2>
    <h3>
        <p style="text-align:center; color:#165014;">
            APLICACION DE TECNOLOGIAS WEB
        </p>
    </h3>
</div>

<div style="padding-left:100px;">
    <h4 style="color:#1f1450;">Integrante: Alisson Cuenca</h4>
    <h4 style="color:#1f1450;">NRC: 29074</h4>
</div>

<div style="padding-left:250px;">
    <br><br><br>
    <h2><p style="text-align:center;">Ejercicio</p></h2>
</div>

<center>
<form method="POST">
    <p style="text-align:center;">Validación de Cédula</p>
    <b>Cédula:</b>
    <input type="text" name="cedula" maxlength="10" required>
    <input type="submit" value="Verificar">
</form>
</center>
"""

    # MOSTRAR RESULTADO SOLO SI SE ENVÍA
    if mensaje:
        html += f"""
<center>
<br><br>
<h3>La cédula <b>{cedula}</b> {mensaje}</h3>
<hr>
<a href="cedula.py">Regresar</a>
</center>
"""

    html += """
<br><br>
<center>
<a href="/">Salir</a>
</center>

</div>
</body>
</html>
"""

    return html


if __name__ == "__main__":
    app.run(debug=True)
