from flask import Flask

app = Flask(__name__)

@app.route('/')
def arreglos():

    #ARREGLO 
    ciudades = [
        ["PICHINCHA", "CAYAMBE", "RUMIÑAHUI"],
        ["GUAYAQUIL", "DAULE"],
        ["CUENCA", "GUALACEO"],
        ["PORTOVIEJO", "MANABI", "ROCAFUERTE", "CHONE", "JIPIJAPA"]
    ]
    
    # MOSTRAR CIUDADES 
    tabla_ciudades = "<div class='bloque'>"
    for fila in ciudades:
        tabla_ciudades += " ".join(fila) + "<br>"
    tabla_ciudades += "</div>"

    # IMPRIMIR 
    estructura = "<pre>Array\n(\n"

    for i, grupo in enumerate(ciudades):
        estructura += f"    [{i}] => Array\n    (\n"
        for j, ciudad in enumerate(grupo):
            estructura += f"        [{j}] => {ciudad}\n"
        estructura += "    )\n"

    estructura += ")\n</pre>"

    # HTML
    html = f"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Arreglos Multidimensionales</title>

<style>
    body {{
        font-family: Arial, sans-serif;
        background-color: #f4f6f8;
        padding: 30px;
    }}

    h2 {{
        text-align: center;
    }}

    .contenedor {{
        background: white;
        padding: 20px;
        border-radius: 10px;
        max-width: 700px;
        margin: auto;
        box-shadow: 0 0 10px rgba(0,0,0,0.15);
    }}

    .bloque {{
        font-weight: bold;
        line-height: 1.6;
        margin-bottom: 30px;
    }}

    pre {{
        background-color: #fafafa;
        padding: 15px;
        border: 1px solid #ccc;
    }}
</style>

</head>
<body>

<div class="contenedor">

    <h2>PROVINCIAS</h2>

    {tabla_ciudades}

    {estructura}
    
    <div>
        <a href="/" ">Volver al Menú</a>
    </div> 

</div>

</body>
</html>
"""

    return html


if __name__ == "__main__":
    app.run(debug=True)
