from flask import Flask, request
import math

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def formulario():

    resultado = ""

    if request.method == 'POST':
        tipo = request.form.get('tipo')

        if tipo != "seleccione":

            l1 = float(request.form.get('l1', 0))
            l2 = float(request.form.get('l2', 0))
            l3 = float(request.form.get('l3', 0))

            if tipo == "cuadrado":
                area = l1 ** 2
                perimetro = 4 * l1
                figura = "Cuadrado"

            elif tipo == "rectangulo":
                area = l1 * l2
                perimetro = 2 * (l1 + l2)
                figura = "Rectángulo"

            elif tipo == "triangulo":
                perimetro = l1 + l2 + l3
                s = perimetro / 2
                area = math.sqrt(s * (s - l1) * (s - l2) * (s - l3))
                figura = "Triángulo"

            resultado = f"""
            <div class="alert alert-success mt-4 text-center">
                <h4>Resultado</h4>
                <p><b>Figura:</b> {figura}</p>
                <p><b>Área:</b> {area:.2f}</p>
                <p><b>Perímetro:</b> {perimetro:.2f}</p>

                <form method="GET">
                    <button class="btn btn-secondary">Regresar</button>
                </form>
            </div>S
            """

    return f"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Formulario Figuras</title>

<!-- BOOTSTRAP -->
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">

<script>
function cambiarFigura() {{
    let t = document.getElementById("tipo").value;

    l1.disabled = l2.disabled = l3.disabled = true;

    if (t === "cuadrado") l1.disabled = false;
    if (t === "rectangulo") {{ l1.disabled = l2.disabled = false; }}
    if (t === "triangulo") {{ l1.disabled = l2.disabled = l3.disabled = false; }}
}}
</script>

</head>

<body class="bg-light" onload="cambiarFigura()">

<div class="container mt-5">

    <div class="text-center mb-4">
        <h4>DEPARTAMENTO DE CIENCIAS DE LA COMPUTACIÓN</h4>
        <h5>INGENIERÍA EN TECNOLOGÍAS</h5>
        <h6>APLICACIONES DE TECNOLOGÍAS WEB – PHP BÁSICO</h6>
    </div>

    <div class="card mx-auto" style="max-width: 500px;">
        <div class="card-header text-center fw-bold">
            INGRESO DATOS DE LA FIGURA
        </div>

        <div class="card-body">

            <form method="POST">

                <div class="mb-3">
                    <label class="form-label">Tipo</label>
                    <select class="form-select" name="tipo" id="tipo" onchange="cambiarFigura()" required>
                        <option value="seleccione">Seleccione</option>
                        <option value="cuadrado">Cuadrado</option>
                        <option value="rectangulo">Rectángulo</option>
                        <option value="triangulo">Triángulo</option>
                    </select>
                </div>

                <div class="mb-3">
                    <label class="form-label">Lado 1</label>
                    <input class="form-control" type="number" step="any" name="l1" id="l1" min="0" required>
                </div>

                <div class="mb-3">
                    <label class="form-label">Lado 2</label>
                    <input class="form-control" type="number" step="any" name="l2" id="l2" min="0" required>
                </div>

                <div class="mb-3">
                    <label class="form-label">Lado 3</label>
                    <input class="form-control" type="number" step="any" name="l3" id="l3" min="0" required>
                </div>

                <div class="d-grid">
                    <button class="btn btn-primary">Calcular Fórmulas</button>
                </div>
                
                <div class="text-center mt-3">
                <a href="/" class="btn btn-secondary btn-sm">Volver al Menú</a>
                </div>

            </form>

            {resultado}

        </div>
    </div>

</div>

</body>
</html>
"""

if __name__ == "__main__":
    app.run(debug=True)
