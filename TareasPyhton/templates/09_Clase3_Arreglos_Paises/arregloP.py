from flask import Flask

app = Flask(__name__)

@app.route('/')
def g8():

    # DICCIONARIO G8
    G8 = {
        "EUROPA": ["Alemania", "Francia", "Italia", "Reino Unido"],
        "ASIA": ["Rusia", "Japón"],
        "AMERICA": ["USA", "Canada"],
        "AFRICA": None,
        "OCEANIA": None
    }


    # HTML
    html = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>EJEMPLO 02</title>

<style>
    body {
        font-family: Arial, sans-serif;
        padding: 20px;
    }
    h1 {
        color: #003366;
    }
    pre {
        background: #f4f4f4;
        padding: 10px;
        border-radius: 5px;
    }
</style>

</head>
<body>

<h1>PAISES DEL G8</h1>
"""

    # IMPRIMIR 
    html += "<pre>"

    for continente, paises in G8.items():
        html += f"[{continente}] => "
        if paises is not None:
            html += "Array (\n"
            for i, p in enumerate(paises):
                html += f"    [{i}] => {p}\n"
            html += ")\n"
        else:
            html += "None\n"

    html += "</pre><br><br>"

    # CONTINENTES

    html += "<h2>CONTINENTES:</h2>"

    for continente, paises in G8.items():
        html += f"<strong>{continente}</strong><br>"

        if paises is not None:
            for p in paises:
                html += f"{p}<br>"
        else:
            html += "No existe paises que forman parte del G8 en ese continente<br>"

        html += "<br><br>"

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
