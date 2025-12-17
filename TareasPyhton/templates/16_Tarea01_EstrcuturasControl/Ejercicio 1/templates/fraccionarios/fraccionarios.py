from flask import Flask, request, send_from_directory

app = Flask(__name__)

# ======== SERVIR IMÁGENES =========
@app.route("/imagenes/<filename>")
def images(filename):
    return send_from_directory("images", filename)


# ======== FUNCIONES =========
def limpiar(v):
    return int(v)


def mcd(a, b):
    while b != 0:
        a, b = b, a % b
    return abs(a)


# ======== RUTA PRINCIPAL =========
@app.route("/", methods=["GET","POST"])
def fracciones():

    # ================= FORMULARIO ===================
    if request.method != "POST":

        return """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>A + B × C − D</title>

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
    width: 100%;
}
</style>
</head>

<body>

<img id="background" src="../imagenes/fondo.jpg">

<div class="contenedor">

<img src="../imagenes/selloespe.jpg" height="100"><br>
<center>
<div>

<h3>Operación: A + B × C − D</h3>
<hr>

<form method="POST">

<h4>Fracción A</h4>
Numerador:    <input type="number" name="a_num" required step="1"><br><br>
Denominador: <input type="number" name="a_den" required step="1" min="1"><br><br>

<hr>

<h4>Fracción B</h4>
Numerador:    <input type="number" name="b_num" required step="1"><br><br>
Denominador: <input type="number" name="b_den" required step="1" min="1"><br><br>

<hr>

<h4>Fracción C</h4>
Numerador:    <input type="number" name="c_num" required step="1"><br><br>
Denominador: <input type="number" name="c_den" required step="1" min="1"><br><br>

<hr>

<h4>Fracción D</h4>
Numerador:    <input type="number" name="d_num" required step="1"><br><br>
Denominador: <input type="number" name="d_den" required step="1" min="1"><br><br>

<button>Calcular</button>

</form>

<br>
<a href="/">Regresar</a>

</div>
</center>
</div>

</body>
</html>
"""


    # ================= PROCESAMIENTO ===================
    A_num = limpiar(request.form.get("a_num",0))
    A_den = limpiar(request.form.get("a_den",1))
    B_num = limpiar(request.form.get("b_num",0))
    B_den = limpiar(request.form.get("b_den",1))
    C_num = limpiar(request.form.get("c_num",0))
    C_den = limpiar(request.form.get("c_den",1))
    D_num = limpiar(request.form.get("d_num",0))
    D_den = limpiar(request.form.get("d_den",1))

    # PASO 1: B × C
    BC_num = B_num * C_num
    BC_den = B_den * C_den

    # PASO 2: A + (B × C)
    Amas_num = A_num * BC_den + BC_num * A_den
    Amas_den = A_den * BC_den

    # PASO 3: (A + B×C) − D
    R_num = Amas_num * D_den - D_num * Amas_den
    R_den = Amas_den * D_den

    # PASO 4: SIMPLIFICAR
    g = mcd(R_num, R_den)
    R_snum = R_num // g
    R_sden = R_den // g


    # ================= RESULTADO ===================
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
    width: 100%;
}}
</style>

</head>

<body>

<img id="background" src="../imagenes/fondo.jpg">

<div class="contenedor">

<img src="../imagenes/selloespe.jpg" height="100"><br>
<center>
<div>

<h3>Resultado de A + B × C − D</h3>
<hr>

<div>
<h4>Fracciones ingresadas</h4>
A = <strong>{A_num}/{A_den}</strong><br>
B = <strong>{B_num}/{B_den}</strong><br>
C = <strong>{C_num}/{C_den}</strong><br>
D = <strong>{D_num}/{D_den}</strong><br>
</div>

<hr>

<div>
<h4>Paso 1: B × C</h4>
Resultado: {BC_num}/{BC_den}
</div>

<hr>

<div>
<h4>Paso 2: A + (B × C)</h4>
Resultado: {Amas_num}/{Amas_den}
</div>

<hr>

<div>
<h4>Paso 3: (A + B×C) − D</h4>
Resultado: {R_num}/{R_den}
</div>

<hr>

<div>
<h3>Simplificación final</h3>
<h2>{R_snum}/{R_sden}</h2>
</div>

<hr>

<a href="fraccionarios.py">Regresar</a><br><br>
<a href="/">Salir</a>

</div>
</center>
</div>

</body>
</html>
"""


if __name__ == "__main__":
    app.run(debug=True)
