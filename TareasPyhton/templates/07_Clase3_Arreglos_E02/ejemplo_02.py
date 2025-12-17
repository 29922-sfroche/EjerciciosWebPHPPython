from flask import Flask

app = Flask(__name__)

@app.route('/')
def indices():


    # ARREGLO
    cantones = [
        ["QUITO", "CAYAMBE", "RUMIÑAHUI"],
        ["GUAYAQUIL", "DAULE"],
        ["CUENCA", "GUALACEO"],
        ["PORTOVIEJO", "MANTA", "ROCAFUERTE", "CHONE", "JIPIJAPA"]
    ]

    # ÍNDICES ASOCIATIVOS
    capitales = {
        "Pichincha": cantones[0],
        "Guayas": cantones[1],
        "Azuay": cantones[2],
        "Manabi": cantones[3],
        "Esmeraldas": ["ATACAMES", "TONSUPA", "QUININDE", "MUISNE"]
    }

    # IMPRIMIR
    estructura = "<pre>Array\n(\n"

    for provincia, datos in capitales.items():
        estructura += f"    [{provincia}] => Array\n    (\n"
        for i, valor in enumerate(datos):
            estructura += f"        [{i}] => {valor}\n"
        estructura += "    )\n"

    estructura += ")\n</pre>"

    # foreach($capitales as $data)
    foreach_1 = "<br><br> LAS CANTONES SON: <br>"

    for data in capitales.values():
        foreach_1 += "<pre>Array\n(\n"
        for i, valor in enumerate(data):
            foreach_1 += f"    [{i}] => {valor}\n"
        foreach_1 += ")\n</pre>"

    # foreach con índice
    foreach_2 = "<br><br>"

    for provincia, data in capitales.items():
        foreach_2 += f"La capital de {provincia} es: {data[0]}<br>"

    # HTML
    html = f"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>EJERCICIO 1</title>

<style>
    body {{
        font-family: Arial, sans-serif;
        background-color: #ffffff;
        padding: 30px;
    }}

    h1 {{
        text-align: center;
    }}

    pre {{
        background-color: #f7f7f7;
        padding: 10px;
        border: 1px solid #ccc;
    }}
</style>

</head>

<body>

<h1> CAPITALES DE LAS PROVINCIAS </h1>

{estructura}

{foreach_1}

{foreach_2}

<br>
<div>
    <a href="/" ">Volver al Menú</a>
</div> 

</body>
</html>
"""

    return html


if __name__ == "__main__":
    app.run(debug=True)
