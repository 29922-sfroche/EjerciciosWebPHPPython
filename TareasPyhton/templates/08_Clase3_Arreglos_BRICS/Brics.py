from flask import Flask

app = Flask(__name__)

@app.route('/')
def fifa():

    # ARREGLOS (CONFEDERACIONES)
    COMEBOL = ["BRASIL", "ARGENTINA", "ECUADOR"]
    UEFA = ["ALEMANIA", "ITALIA", "AUSTRIA"]
    AFC = ["RUSIA", "CHINA", "COREA DEL SUR", "JAPON", "INDIA"]
    SAF = ["SENEGAL", "SUDAFRICA", "NIGERIA"]
    OFC = ["AUSTRALIA"]
    CONCACAF = ["USA", "MEXICO", "CANADA"]

    # DICCIONARIO FIFA
    fifa = {
        "sudamerica": COMEBOL,
        "europa": UEFA,
        "asia": AFC,
        "africa": SAF,
        "oceania": OFC
    }

    # ARREGLO BRICS
    BRICS = ["BRASIL", "RUSIA", "INDIA", "CHINA", "SUDAFRICA"]

    # SALIDA 
    salida = "<h1> FIFA </h1>"

    for indice, data in fifa.items():
        salida += f"<h2>{indice}</h2>"

        for pais in data:
            bandera = True if pais in BRICS else False

            if bandera:
                salida += f"{pais} SI ES UN BRICS <br>"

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
        padding: 30px;
    }}

    h1 {{
        text-align: center;
    }}

    h2 {{
        margin-top: 20px;
        color: #003366;
    }}
</style>

</head>

<body>

{salida}

<div>
    <a href="/" ">Volver al Menú</a>
</div> 

</body>
</html>
"""

    return html


if __name__ == "__main__":
    app.run(debug=True)
