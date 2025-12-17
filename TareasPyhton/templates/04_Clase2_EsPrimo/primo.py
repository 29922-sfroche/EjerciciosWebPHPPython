from flask import Flask, request

app = Flask(__name__)

def es_primo(numero):
    if numero < 2:
        return False

    for i in range(2, int(numero ** 0.5) + 1):
        if numero % i == 0:
            return False
    return True


@app.route('/', methods=['GET','POST'])
def index():

    resultado_html = ""

    if request.method == "POST":

        numero = int(request.form.get("ingresoNumero", 0))

        if es_primo(numero):
            resultado_html = f"""
            <div class='alert alert-success text-center'>
                El número <strong>{numero}</strong> sí es primo
            </div>
            """
        else:
            resultado_html = f"""
            <div class='alert alert-danger text-center'>
                El número <strong>{numero}</strong> no es primo
            </div>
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

	<title>Número Primo</title>
</head>
<body>

<br><br>

<section class="container">

	<h3 class="text-center mb-4">Verificar si un número es primo</h3>

	<form class="form-group" method="POST">
	  
	  <input 
	    type="number" 
	    name="ingresoNumero" 
	    id="ingresoNumero" 
	    class="form-control"
	    placeholder="Ingrese un número"
	    min="0"
	    required
	  />

	  <br>

	  <button type="submit" class="btn btn-primary w-100">Calcular</button>
   
   <div class="text-center mt-3">
        <a href="/" class="btn btn-secondary btn-sm">Volver al Menú</a>
    </div>

	</form>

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
