from flask import Flask, request, send_from_directory

app = Flask(__name__)

# ---- SERVIR IMÁGENES ----
@app.route("/imagenes/<filename>")
def images(filename):
    return send_from_directory("imagenes", filename)


@app.route("/", methods=["GET", "POST"])
def fibonacci():

    if request.method != "POST":
        # ---------- FORMULARIO ----------
        return """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Fibonacci</title>

<style>
#background {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 120%;
    z-index: -1;
}
.contenedor {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: flex-start;
    width: 100%;
    margin-top: 40px;
}
</style>

</head>
<body>

<img id="background" src="../imagenes/fondo.jpg">

<div class="contenedor">

<img src="../imagenes/selloespe.jpg" alt="ESPE" height="100"><br>
<center>
<div>
<h3>Secuencia de Fibonacci</h3>
<hr>

<form method="POST">
<label>Ingresa un número del 1 al 50:</label><br><br>

<input 
type="number"
name="num"
required
min="1"
max="50"
step="1"
pattern="[0-9]+"
title="Ingrese un número entre 1 y 50"
>

<br><br>

<button>Generar</button>
</form>

<br>
<a href="/">Salir</a>
</div>
</center>

</div>
</body>
</html>
"""


    # ---------- RESULTADO ----------
    n = int(request.form.get("num", 0))

    salida = ""
    
    f1 = 1
    f2 = 1
    contador = 1

    while contador <= n:
        if contador == 1 or contador == 2:
            salida += "1<br>"
        else:
            fn = f1 + f2
            salida += f"{fn}<br>"

            f1 = f2
            f2 = fn
        
        contador += 1


    return f"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Resultado Fibonacci</title>

<style>
#background {{
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 120%;
    z-index: -1;
}}
.contenedor {{
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: flex-start;
    width: 100%;
    margin-top: 40px;
}}
</style>

</head>
<body>

<img id="background" src="../imagenes/fondo.jpg">

<div class="contenedor">

<img src="../imagenes/selloespe.jpg" alt="ESPE" height="100"><br>
<center>
<div>
<h3>Resultado de Fibonacci</h3>
<hr>

<div>
{salida}
</div>

<hr>

<a href="fibonnacci.py">Regresar</a><br><br>
<a href="/">Salir</a>

</div>
</center>

</div>
</body>
</html>
"""


if __name__ == "__main__":
    app.run(debug=True)
