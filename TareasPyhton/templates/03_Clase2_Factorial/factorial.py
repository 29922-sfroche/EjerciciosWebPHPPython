from flask import Flask, request

app = Flask(__name__)

def factorial(numero):
    total = 1
    for i in range(1, numero + 1):
        total *= i
    return total

@app.route('/', methods=['GET','POST'])
def index():

    resultado_html = ""

    if request.method == 'POST':
        numero = int(request.form.get("ingresoNumero", 0))
        resultado = factorial(numero)

        resultado_html = f"""
        <p>El factorial del número: {numero}</p>
        <p>Da como resultado: {resultado}</p>
        """
        resultado_html += """
        <div class="text-center mt-4">
            <a href="/" class="btn btn-secondary">Volver</a>
        </div>
        """

    html = """
<!DOCTYPE html>
<html>
<head>
	<meta charset="utf-8">
	<meta name="viewport" content="width=device-width, initial-scale=1">

	<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha1/dist/css/bootstrap.min.css" rel="stylesheet">

	<title>Factorial Python</title>
</head>
<body>

<br><br>
<section class="container">

<h3 class="text-center mb-4">Calcular Factorial</h3>

<form class="form-group" method="POST">
  <input type="number" name="ingresoNumero" value="0" min="0" max="10" step="1" class="form-control" />

  <br>

  <button type="submit" class="btn btn-primary">Calcular</button>
</form>

<div class="text-center mt-3">
    <a href="/" class="btn btn-secondary btn-sm">Volver al Menú</a>
</div>

<br>

""" + resultado_html + """

</section>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha1/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
"""

    return html


if __name__ == "__main__":
    app.run(debug=True)
