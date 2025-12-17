from flask import Flask, send_from_directory
import os

app = Flask(__name__)

# =========================================
# RUTA PARA IMÁGENES
# =========================================
@app.route("/Imagenes/<path:filename>")
def imagenes(filename):
    base = os.path.dirname(os.path.abspath(__file__))
    return send_from_directory(os.path.join(base, "Imagenes"), filename)


# =========================================
# MENÚ PRINCIPAL (PAÍS)
# =========================================
@app.route("/")
def pais():
    return """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Menú Países</title>

<style>
#background{
    position: fixed;
    width: 100%;
    height: 120%;
    z-index: -1;
    opacity: 0.25;
}
.contenedor{
    display:flex;
    flex-direction:column;
    align-items:center;
    margin-top:40px;
    font-family:Arial;
}
.opcion{font-size:22px;margin:10px;}
a{text-decoration:none;}
a:hover{color:#0a4d19;font-weight:bold;}
</style>
</head>

<body>
<img id="background" src="/Imagenes/fondo.jpg">

<div class="contenedor">
<img src="/Imagenes/selloespe.jpg" height="110">

<h2 style="color:#165014;">
DEPARTAMENTO DE CIENCIAS DE LA COMPUTACIÓN<br>
INGENIERÍA EN SISTEMAS E INFORMÁTICA
</h2>

<h3 style="color:#165014;">APLICACIÓN DE TECNOLOGÍAS WEB – PYTHON</h3>

<h1>MENÚ DE PAÍSES</h1>
<h3>Seleccione un país</h3>

<div class="opcion"><a href="/ecuador">Ecuador</a></div>
<div class="opcion"><a href="/colombia">Colombia</a></div>
<div class="opcion"><a href="/usa">Estados Unidos</a></div>

<br>
<a href="/index.html">Salir</a>
</div>
</body>
</html>
"""


# =========================================
# ECUADOR
# =========================================
@app.route("/ecuador")
def ecuador():
    datos = {
        "Pichincha": ["Quito", "Cayambe", "Rumiñahui"],
        "Guayas": ["Guayaquil", "Daule", "Samborondón"],
        "Azuay": ["Cuenca", "Gualaceo", "Paute"]
    }

    maxc = max(len(v) for v in datos.values())

    tabla = "<table border='1' width='80%'>"
    tabla += "<tr><th colspan='" + str(maxc) + "' bgcolor='#EC7063'>ECUADOR</th></tr>"

    for prov, lista in datos.items():
        tabla += "<tr bgcolor='#D6FAF2'>"
        for i in range(maxc):
            tabla += f"<td>{lista[i] if i < len(lista) else ''}</td>"
        tabla += "</tr>"
    tabla += "</table>"

    return f"""
<body background="/Imagenes/fondo.jpg">
<center>
<img src="/Imagenes/selloespe.jpg" height="100">
<h1>ECUADOR</h1>
{tabla}
<br><br>
<a href="/">Regresar</a>
</center>
</body>
"""


# =========================================
# COLOMBIA
# =========================================
@app.route("/colombia")
def colombia():
    return """
<body background="/Imagenes/fondo.jpg">
<center>
<img src="/Imagenes/selloespe.jpg" height="100">
<h1>COLOMBIA</h1>
<p>Bogotá, Medellín, Cali</p>
<br>
<a href="/">Regresar</a>
</center>
</body>
"""


# =========================================
# USA
# =========================================
@app.route("/usa")
def usa():
    return """
<body background="/Imagenes/fondo.jpg">
<center>
<img src="/Imagenes/selloespe.jpg" height="100">
<h1>ESTADOS UNIDOS</h1>
<p>New York, Miami, Los Angeles</p>
<br>
<a href="/">Regresar</a>
</center>
</body>
"""


if __name__ == "__main__":
    app.run(debug=True)
