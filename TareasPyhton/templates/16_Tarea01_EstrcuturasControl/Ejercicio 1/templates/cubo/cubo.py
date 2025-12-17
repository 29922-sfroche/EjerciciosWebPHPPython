from flask import Flask, request, send_from_directory

app = Flask(__name__)

# ----- SERVIR IMÁGENES -----
@app.route("/imagenes/<filename>")
def images(filename):
    return send_from_directory("imagenes", filename)


# ----- VERIFICAR NÚMERO -----
def verificar_numero(numero):

    original = numero

    # CASO ESPECIAL PARA NÚMEROS DE 1 DÍGITO
    if numero < 10:
        if numero == 0 or numero == 1:
            return "SÍ cumple la condición"
        else:
            return "NO cumple la condición"

    # CONTAR DÍGITOS
    digitos = len(str(numero))

    # CALCULAR SUMA DE POTENCIAS
    suma = 0

    temp = numero
    while temp > 0:
        d = temp % 10
        suma += d ** digitos
        temp //= 10

    # COMPARAR
    return "SÍ cumple la condición" if suma == original else "NO cumple la condición"


# ----- RUTA PRINCIPAL -----
@app.route("/", methods=["GET","POST"])
def index():

    if request.method != "POST":

        # ----- FORMULARIO -----
        return """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Verificar Número</title>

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
    margin-top: 40px;
}
</style>
</head>

<body>

<img id="background" src="../imagenes/fondo.jpg">

<div class="contenedor">

<img src="../imagenes/selloespe.jpg" alt="ESPE" height="100">
<br>

<center>
<div>
<h3>Verificar número</h3>
<hr>

<form method="POST">

<label>Ingrese un número entero positivo:</label><br><br>

<input 
    type="number"
    name="numero"
    required
    min="0"
    step="1"
    pattern="[0-9]+"
    title="Ingrese solo números enteros positivos"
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


    # ----- PROCESAR NÚMERO -----
    numero = int(request.form.get("numero",0))

    mensaje = verificar_numero(numero)

    # ----- RESULTADO -----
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
    margin-top: 40px;
}}
</style>
</head>

<body>

<img id="background" src="../imagenes/fondo.jpg">

<div class="contenedor">

<img src="../imagenes/selloespe.jpg" alt="ESPE" height="100">
<br>

<center>
<div>
<h3>Resultado</h3>
<hr>

<h2>{numero}: {mensaje}</h2>

<hr>

<a href="cubo.py">Regresar</a><br><br>
<a href="/">Salir</a>

</div>
</center>
</div>

</body>
</html>
"""


if __name__ == "__main__":
    app.run(debug=True)
