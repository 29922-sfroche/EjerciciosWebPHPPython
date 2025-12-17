from flask import Flask, request, send_from_directory

app = Flask(__name__)

# ===== SERVIR IMÁGENES =====
@app.route("/imagenes/<filename>")
def images(filename):
    return send_from_directory("imagenes", filename)


# ===== RUTA PRINCIPAL =====
@app.route("/", methods=["GET","POST"])
def factorial():

    # ------------ FORMULARIO ------------
    if request.method != "POST":

        return """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Factorial</title>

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

<h3>Cálculo de Factorial</h3>
<hr>

<form method="POST">

<label>Ingrese un número entero (0 a 20):</label><br><br>

<input 
  type="number"
  name="numero"
  required
  min="0"
  max="20"
  step="1"
  pattern="[0-9]+"
  title="Ingrese un número entero entre 0 y 20"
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


    # ------------ PROCESAMIENTO ------------
    n = int(request.form.get("numero", 0))
    factorial = 1

    for i in range(1, n+1):
        factorial *= i


    # ------------ RESULTADO ------------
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

<h2>Factorial de {n} = {factorial}</h2>

<hr>

<a href="factorial.py">Regresar</a><br><br>
<a href="/">Salir</a>

</div>
</center>

</div>
</body>
</html>
"""


if __name__ == "__main__":
    app.run(debug=True)
