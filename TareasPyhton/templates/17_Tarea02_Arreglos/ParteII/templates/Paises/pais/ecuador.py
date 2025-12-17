from flask import Flask, send_from_directory

app = Flask(__name__)

@app.route("/")
def ecuador():

    ecuador = {
        "Pichincha": ["Quito", "Cayambe", "Rumiñahui"],
        "Guayas": ["Guayaquil", "Daule", "Samborondón"],
        "Azuay": ["Cuenca", "Gualaceo", "Paute"]
    }

    max_col = max(len(v) for v in ecuador.values())

    tabla = "<table border='1' style='width:85%; border-collapse:collapse;'>"
    tabla += f"<tr><th colspan='{max_col}' bgcolor='#EC7063'>ECUADOR</th></tr>"

    bandera = True
    for prov, lista in ecuador.items():
        color = "#D6FAF2" if bandera else "#D6DEFA"
        bandera = not bandera
        tabla += f"<tr bgcolor='{color}'>"

        for i in range(max_col):
            if i < len(lista):
                tabla += f"<td>{lista[i]}</td>"
            else:
                tabla += "<td bgcolor='#454444'></td>"

        tabla += "</tr>"

    tabla += "</table>"

    return f"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Ecuador</title>
<style>
body{{font-family:Arial;text-align:center}}
#background{{position:fixed;width:100%;height:120%;z-index:-1;opacity:0.25}}
td{{padding:6px}}
</style>
</head>

<body>
<img id="background" src="/Imagenes/fondo.jpg">

<img src="/Imagenes/selloespe.jpg" height="110"><br>

<h2 style="color:#165014;">DEPARTAMENTO DE CIENCIAS DE LA COMPUTACIÓN</h2>
<h3 style="color:#165014;">INGENIERÍA EN SISTEMAS E INFORMÁTICA</h3>

<h1>Provincias y Cantones de Ecuador</h1>

{tabla}

<br><br>
<a href="http://localhost:5000">Regresar</a>
</body>
</html>
"""

@app.route("/Imagenes/<path:filename>")
def imagenes(filename):
    return send_from_directory("Imagenes", filename)

if __name__ == "__main__":
    app.run(port=5001, debug=True)
