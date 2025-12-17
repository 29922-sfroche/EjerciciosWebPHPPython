from flask import Flask, request, send_from_directory

app = Flask(__name__)

# ---------- SERVIR IMÁGENES ----------
@app.route("/imagenes/<filename>")
def images(filename):
    return send_from_directory("imagenes", filename)


# ---------- RUTA PRINCIPAL ----------
@app.route("/", methods=["GET","POST"])
def serie():

    # ---------- FORMULARIO ----------
    if request.method != "POST":

        return """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Serie Matemática</title>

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
    width: 100%;
    margin-top: 40px;
}
</style>
</head>
<body>

<img id="background" src="../imagenes/fondo.jpg">

<div class="contenedor">

<img src="../imagenes/selloespe.jpg" height="100"><br>
<center>
<div>

<h3>Serie matemática</h3>
<hr>

<form method="POST">

<label>Ingrese un número:</label><br><br>

<input
type="number"
name="n"
required
min="1"
step="1"
pattern="[0-9]+"
title="Ingrese un número entero mayor o igual a 1"
>

<br><br>
<button>Calcular</button>

</form>

<br>
<a href="/">Salir</a>

</div>
</center>
</div>

</body>
</html>
"""


    # ---------- PROCESAMIENTO ----------
    n = int(request.form.get("n", 0))
    suma = 0
    texto_serie = ""      # sin usar arreglos

    for i in range(1, n+1):
        suma += i

        if i < n:
            texto_serie += f"{i} + "
        else:
            texto_serie += f"{i}"


    # ---------- RESULTADO ----------
    return f"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Resultado</title>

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
    width: 100%;
    margin-top: 40px;
}}
</style>
</head>

<body>

<img id="background" src="../imagenes/fondo.jpg">

<div class="contenedor">

<img src="../imagenes/selloespe.jpg" height="100"><br>
<center>
<div>

<h3>Resultado</h3>
<hr>

<div>

<h4>Serie:</h4>
<p>{texto_serie}</p>

<h4>Resultado:</h4>
<h2>{suma}</h2>

</div>

<hr>

<a href="serie.py">Regresar</a><br><br>
<a href="/">Salir</a>

</div>
</center>
</div>

</body>
</html>
"""


if __name__ == "__main__":
    app.run(debug=True)
