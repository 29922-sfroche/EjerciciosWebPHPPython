from flask import Flask

app = Flask(__name__)


# imprimir
def print_r_php(data, indent=0):
    space = "    " * indent
    salida = "Array\n" + space + "(\n"

    if isinstance(data, dict):
        for k, v in data.items():
            if isinstance(v, (dict, list)):
                salida += f"{space}    [{k}] => {print_r_php(v, indent + 1)}\n"
            else:
                salida += f"{space}    [{k}] => {v}\n"

    elif isinstance(data, list):
        for i, v in enumerate(data):
            if isinstance(v, (dict, list)):
                salida += f"{space}    [{i}] => {print_r_php(v, indent + 1)}\n"
            else:
                salida += f"{space}    [{i}] => {v}\n"

    salida += space + ")"
    return salida


@app.route("/")
def taller_paises():


    # DATOS
    cantones = [
        ["QUITO", "CAYAMBE", "RUMIÑAHUI"],
        ["GUAYAQUIL", "DAULE", "SAMBORONDON", "BAEZA"],
        ["CUENCA", "LOJA"],
        ["ROCAFUERTE", "CHONE"]
    ]

    Pais = {
        "ECUADOR": {
            "Pichincha": ["QUITO", "CAYAMBE", "RUMIÑAHUI"],
            "Guayas": cantones[1],
            "Azuay": ["Cuenca"],
            "Manabi": cantones[3],
            "Tunguragua": ["Ambato"]
        },
        "ESTADOS UNIDOS": {
            "NEW YORK": ["BUFALO", "ALBANY", "TROY", "NEW YORK"],
            "PENSILVANNIA": ["FILALDEFIA", "PISTBURG"],
            "FLORIDA": ["MIAMI", "ORLANDO", "TAMPA", "FORT LOUDARLE"],
            "COLORADO": ["GOLDEN", "AVON", "DURANGO", "COMMERCECITY", "STERLING", "PUEBLOWEST"]
        },
        "ARGENTINA": {
            "BUENOS AIRES": ["BUFALO", "ALBANY", "TROY", "NEW YORK"],
            "JUJUY": ["FILALDEFIA", "PISTBURG"],
            "LA PAMPA": ["MIAMI", "ORLANDO", "TAMPA"]
        },
        "COLOMBIA": {
            "ANTIOQUIA": ["MEDELLIN", "PASTO"],
            "ARAUCA": ["RUMBA", "BOGOTA", "BARANQUILLA"],
        }
    }

    # HTML
    html = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>TALLER CUBOS</title>

<style>
body{
    font-family: "Times New Roman", serif;
    margin: 25px;
}

h1{
    font-size: 26px;
}

pre{
    font-family: "Courier New", monospace;
    font-size: 13px;
    line-height: 1.3;
}

table{
    border-collapse: collapse;
    margin-top: 10px;
}

th, td{
    border: 2px solid black;
    padding: 6px 10px;
    text-align: center;
    font-weight: bold;
}

th.titulo{
    background: #EC7063;
    font-size: 18px;
}

td.dato{
    background: #D6FAF2;
}

td.vacio{
    background: #D6DEFA;
}
</style>

</head>
<body>

<h1>TALLER - PAISES</h1>

<pre>
""" + print_r_php(Pais) + """
</pre>
"""

    # TABLAS POR PAÍS (CUBOS)
    for pais, provincias in Pais.items():

        html += f"<br><br><strong>PAIS : {pais}</strong><br>"

        # MAXCOLUM
        maxColum = 0
        for prov in provincias.values():
            maxColum = max(maxColum, len(prov))

        html += f"MAXCOLUM: {maxColum} <br>"
        html += f"NUMERO DE PROVINCIAS: {len(provincias)} <br>"

        # TABLA
        html += "<table>"

        # TÍTULO
        html += f'<tr><th class="titulo" colspan="{len(provincias)}">{pais}</th></tr>'

        # CABECERA
        html += "<tr>"
        for prov in provincias.keys():
            html += f"<th>{prov}</th>"
        html += "</tr>"

        # CUERPO
        for f in range(maxColum):
            html += "<tr>"
            for prov in provincias.values():
                if f < len(prov):
                    html += f'<td class="dato">{prov[f]}</td>'
                else:
                    html += '<td class="vacio">&nbsp;</td>'
            html += "</tr>"

        html += "</table><br>"

    html += """
    
    <div>
    <a href="/" ">Volver al Menú</a>
</div> 

</body>
</html>
"""

    return html


if __name__ == "__main__":
    app.run(debug=True)
