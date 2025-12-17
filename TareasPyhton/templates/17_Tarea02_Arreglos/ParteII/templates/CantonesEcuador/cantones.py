from flask import Flask

app = Flask(__name__)

@app.route('/')
def cantones():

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


    salida_pre = "<pre>"
    salida_pre += "Array\n(\n"
    for prov, lista in ciudades.items():
        salida_pre += f"    [{prov}] => Array\n    (\n"
        for i, c in enumerate(lista):
            salida_pre += f"        [{i}] => {c}\n"
        salida_pre += "    )\n\n"
    salida_pre += ")</pre>"

    # ==============================
    # CÁLCULOS
    # ==============================
    tam = len(ciudades)

    maxColum = 0
    for lista in ciudades.values():
        if len(lista) > maxColum:
            maxColum = len(lista)

    # ==============================
    # TABLA DINÁMICA
    # ==============================
    tabla = ""
    tabla += f"""
    <br>NUMERO DE PROVINCIAS: {tam} <br>
    <br>MAXCOLUM: {maxColum} <br>

    <table border="1" style="text-align:center; width:80%;">
        <tr>
            <th colspan="{maxColum}" bgcolor="#EC7063">ECUADOR</th>
        </tr>
    """

    bandera = True

    for provincia, cantones in ciudades.items():
        color = "#D6FAF2" if bandera else "#D6DEFA"
        bandera = not bandera

        tabla += f'<tr bgcolor="{color}">'
        for c in range(maxColum):
            if c >= len(cantones):
                tabla += '<td bgcolor="#454444"></td>'
            else:
                tabla += f'<td>{cantones[c]}</td>'
        tabla += '</tr>'

    tabla += "</table>"

    # ==============================
    # HTML FINAL
    # ==============================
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
# SERVIR IMÁGENES
# ==============================
@app.route('/Imagenes/<path:filename>')
def imagenes(filename):
    from flask import send_from_directory
    import os
    base = os.path.dirname(os.path.abspath(__file__))
    return send_from_directory(os.path.join(base, "../../Imagenes"), filename)


if __name__ == "__main__":
    app.run(debug=True)
