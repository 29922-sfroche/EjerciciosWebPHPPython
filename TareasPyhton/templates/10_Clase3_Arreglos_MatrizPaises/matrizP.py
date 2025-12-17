from flask import Flask

app = Flask(__name__)


def print_r_php(data, indent=0):
    sp = "    " * indent

    # Lista (Array)
    if isinstance(data, list):
        out = "Array\n" + sp + "(\n"
        for i, v in enumerate(data):
            if isinstance(v, (list, dict)):
                out += f"{sp}    [{i}] => {print_r_php(v, indent + 1)}\n"
            else:
                out += f"{sp}    [{i}] => {v}\n"
        out += sp + ")"
        return out

    # Diccionario (Array asociativo)
    if isinstance(data, dict):
        out = "Array\n" + sp + "(\n"
        for k, v in data.items():
            if isinstance(v, (list, dict)):
                out += f"{sp}    [{k}] => {print_r_php(v, indent + 1)}\n"
            else:
                out += f"{sp}    [{k}] => {v}\n"
        out += sp + ")"
        return out

    # Otros
    return str(data)


@app.route("/")
def indices_asociativos():

    # DATOS 
    cantones = [
        ["QUITO", "CAYAMBE"],
        ["GUAYAQUIL", "DAULE"],
        ["CUENCA", "GUALACEO"],
        ["PORTOVIEJO", "MANTA", "CHONE", "CRUCITA",]
    ]

    ciudades = {
        "Pichincha": ["QUITO", "CAYAMBE", "RUMIÑAHUI"],
        "Guayas":   [cantones[1][0], cantones[1][1], "PLAYAS"],
        "Azuay":    ["Cuenca"],
        "Manabi":   cantones[3],
        "Tunguragua": ["Ambato"]
    }


    # NUM PROVINCIAS y MAXCOLUM
    tam = len(ciudades)
    maxColum = 0
    for _, info in ciudades.items():
        maxColum = max(maxColum, len(info))


    # TABLA 
    html_table = f"""
    <div class="info">
        <div>NUMERO DE PROVINCIAS: {tam}</div>
        <div style="margin-top:12px;">MAXCOLUM: {maxColum}</div>
    </div>

    <table class="ecuador">
        <tr>
            <th class="titulo" colspan="{maxColum}">ECUADOR</th>
        </tr>
    """

    bandera = True
    for _, info in ciudades.items():
        row_color = "#D6FAF2" if bandera else "#D6DEFA"
        bandera = not bandera

        html_table += f'<tr style="background:{row_color};">'
        for c in range(maxColum):
            if c >= len(info) or info[c] == "" or info[c] is None:
                html_table += '<td class="vacio"></td>'
            else:
                html_table += f"<td>{info[c]}</td>"
        html_table += "</tr>"

    html_table += "</table>"

    estructura = print_r_php(ciudades)
    
    

    html = f"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>INDICES ASOCIATIVOS</title>

<style>
    body {{
        font-family: "Times New Roman", serif;
        margin: 24px;
        color: #000;
    }}

    h1 {{
        font-size: 26px;
        margin: 0 0 20px 0;
        font-weight: 900;
        letter-spacing: 1px;
    }}

    /* print_r */
    pre {{
        font-family: "Courier New", monospace;
        font-size: 12px;
        line-height: 1.35;
        margin: 18px 0 22px 0;
        white-space: pre-wrap;
    }}

    .info {{
        font-size: 16px;
        margin: 18px 0 10px 0;
    }}

    /* Tabla ECUADOR */
    table.ecuador {{
        border-collapse: collapse;
        width: 760px;
        max-width: 100%;
        margin-top: 10px;
        border: 2px solid #000;
    }}

    table.ecuador th,
    table.ecuador td {{
        border: 2px solid #000;
        text-align: center;
        padding: 6px 10px;
        font-weight: 700;
        font-size: 14px;
    }}

    table.ecuador th.titulo {{
        background: #EC7063;   /* igual al PHP */
        color: #000;
        font-size: 20px;
        letter-spacing: 1px;
    }}

    td.vacio {{
        background: #454444 !important; /* celdas vacías negras */
        color: transparent;
    }}
</style>
</head>

<body>

<h1>INDICES ASOCIATIVOS</h1>

<pre>{estructura}</pre>

{html_table}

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
