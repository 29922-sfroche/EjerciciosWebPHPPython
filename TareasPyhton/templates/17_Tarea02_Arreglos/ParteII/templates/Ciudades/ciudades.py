from flask import Flask, send_from_directory
import os

app = Flask(__name__)

@app.route('/')
def cantones_vertical():

    # MATRIZ ASOCIATIVA
    ciudades = {
        "Pichincha": ["Quito", "Cayambe", "Rumiñahui", "Pedro Moncayo"],
        "Guayas": ["Guayaquil", "Daule", "Samborondón", "Playas"],
        "Azuay": ["Cuenca", "Gualaceo", "Paute", "Girón"],
        "Manabí": ["Portoviejo", "Manta", "Chone", "Bahía de Caráquez"],
        "Tungurahua": ["Ambato", "Baños", "Pelileo", "Patate"],
        "El Oro": ["Machala", "Pasaje", "Santa Rosa", "Arenillas"],
        "Loja": ["Loja", "Catamayo", "Macará", "Saraguro"],
        "Esmeraldas": ["Esmeraldas", "Atacames", "Quinindé", "Muisne"]
    }

    # IMPRIMIR 
    salida_pre = "<pre>Array\n(\n"
    for prov, lista in ciudades.items():
        salida_pre += f"    [{prov}] => Array\n    (\n"
        for i, c in enumerate(lista):
            salida_pre += f"        [{i}] => {c}\n"
        salida_pre += "    )\n\n"
    salida_pre += ")</pre><br>"

    # TABLA VERTICAL
    tabla = "<table border='1' style='text-align:center; width:80%;'>"

    # Encabezado provincias
    tabla += "<tr bgcolor='#EC7063'>"
    for prov in ciudades.keys():
        tabla += f"<th>{prov}</th>"
    tabla += "</tr>"

    # Máximo de filas
    maxFilas = max(len(v) for v in ciudades.values())

    # Filas de cantones
    for i in range(maxFilas):
        color = "#D6FAF2" if i % 2 == 0 else "#D6DEFA"
        tabla += f"<tr bgcolor='{color}'>"

        for lista in ciudades.values():
            if i >= len(lista):
                tabla += "<td bgcolor='#454444'></td>"
            else:
                # CAPITAL = PRIMER ELEMENTO
                if i == 0:
                    tabla += f"<td class='capital'>{lista[i]}</td>"
                else:
                    tabla += f"<td>{lista[i]}</td>"

        tabla += "</tr>"

    tabla += "</table>"

    # HTML 
    html = f"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Cantones del Ecuador</title>

<style>
body {{
    margin: 0;
    padding: 0;
    background-image: url("/Imagenes/fondo.jpg");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    height: 300vh;
    font-family: Arial;
}}

#fixed {{
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    text-align: center;
}}

pre {{
    display: inline-block;
    text-align: left;
    background: rgba(255,255,255,0.6);
    padding: 10px;
    border-radius: 8px;
}}

table {{
    margin: auto;
}}

a {{
    font-size: 18px;
}}

/* ===============================
   PARPADEO DE CAPITALES
   =============================== */
@keyframes parpadeo {{
    0%   {{ background-color: #FFD700; }}
    50%  {{ background-color: #FFFFFF; }}
    100% {{ background-color: #FFD700; }}
}}

.capital {{
    animation: parpadeo 1s infinite;
    font-weight: bold;
}}
</style>
</head>

<body>

<div id="fixed">

<br><br><br>

<img src="/Imagenes/selloespe.jpg" height="100"/>

<h2 style="color:#165014;">DEPARTAMENTO DE CIENCIAS DE LA COMPUTACIÓN</h2>
<h2 style="color:#165014;">INGENIERÍA EN SISTEMAS E INFORMÁTICA</h2>
<h3 style="color:#165014;">APLICACIÓN DE TECNOLOGÍAS WEB – PYTHON</h3>

<h1>CANTONES POR PROVINCIAS DEL ECUADOR</h1>

{salida_pre}

{tabla}

<br><br>
<a href="/index.html">Regresar</a>

</div>

</body>
</html>
"""
    return html


# ==============================
# RUTA PARA IMÁGENES
# ==============================
@app.route('/Imagenes/<path:filename>')
def imagenes(filename):
    base = os.path.dirname(os.path.abspath(__file__))
    return send_from_directory(os.path.join(base, "../../Imagenes"), filename)


if __name__ == "__main__":
    app.run(debug=True)
