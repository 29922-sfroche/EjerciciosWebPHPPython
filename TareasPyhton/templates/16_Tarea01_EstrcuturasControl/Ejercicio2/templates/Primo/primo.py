from flask import Flask, request, send_from_directory

app = Flask(__name__)

# ===== SERVIR IMÁGENES =====
@app.route("/imagenes/<filename>")
def images(filename):
    return send_from_directory("imagenes", filename)


# ===== RUTA PRINCIPAL =====
@app.route("/", methods=["GET","POST"])
def primo():

    # -------- FORMULARIO --------
    if request.method != "POST":

        return """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Número Primo</title>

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

<h3>Verificar si un número es primo</h3>
<hr>

<form method="POST">

<label>Ingrese un número entero:</label><br><br>

<input 
type="number"
name="numero"
required
min="1"
step="1"
pattern="[0-9]+"
title="Ingrese un número entero mayor o igual a 1"
>

<br><br>

<button>Verificar</button>

</form>

<br>
<a href="/">Salir</a>

</div>
</center>
</div>

</body>
</html>
"""


    # -------- LÓGICA --------
    n = int(request.form.get("numero", 0))
    es_primo = True

    if n <= 1:
        es_primo = False
    else:
        for i in range(2, n):
            if n % i == 0:
                es_primo = False
                break

    mensaje = "SÍ es primo" if es_primo else "NO es primo"


    # -------- RESULTADO --------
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

<h2>{n}: {mensaje}</h2>

<hr>

<a href="primo.py">Regresar</a><br><br>
<a href="/">Salir</a>

</div>
</center>
</div>

</body>
</html>
"""


if __name__ == "__main__":
    app.run(debug=True)
