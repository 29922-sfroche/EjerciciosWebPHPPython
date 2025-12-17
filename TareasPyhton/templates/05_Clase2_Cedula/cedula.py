from flask import Flask, request

app = Flask(__name__)

# VALIDAR CÉDULA ECUATORIANA
def validar_cedula(ced):

    if len(ced) != 10 or not ced.isdigit():
        return False

    dv = int(ced[9])  
    suma = 0

    for i in range(9):
        num = int(ced[i])

        if i % 2 == 0:
            num *= 2
            if num >= 10:
                num -= 9

        suma += num

    decena = ((suma + 9) // 10) * 10
    resta = decena - suma

    return resta == dv


@app.route('/', methods=['GET','POST'])
def index():

    resultado_html = ""

    if request.method == "POST":

        ced = request.form.get("cedula", "")

        if validar_cedula(ced):
            resultado_html = f"""
            <div class='alert alert-success text-center'>
                CÉDULA: <strong>{ced}</strong><br>
                Es válida
            </div>
            """
        else:
            resultado_html = f"""
            <div class='alert alert-danger text-center'>
                CÉDULA: <strong>{ced}</strong><br>
                No es válida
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

	<title>Validar Cédula</title>
</head>
<body>

<br><br>

<section class="container">

	<h3 class="text-center mb-4">Validar cédula</h3>

	<form class="form-group" method="POST" onsubmit="return validarJS()">

	  <label>Cédula:</label>
	  <input 
	    type="text"
	    name="cedula"
	    id="cedula"
	    class="form-control"
	    placeholder="Ingrese la cédula (10 dígitos)"
	    maxlength="10"
	    required
	  />

	  <br>

	  <button type="submit" class="btn btn-primary w-100">Validar Cédula</button>

	</form>
 
 <div class="text-center mt-3">
    <a href="/" class="btn btn-secondary btn-sm">Volver al Menú</a>
</div>

	<br>

""" + resultado_html + """

</section>

<script>
function validarJS() {
	let ced = document.getElementById("cedula").value;

	if (ced.length !== 10 || isNaN(ced)) {
		alert("La cédula debe contener exactamente 10 dígitos.");
		return false;
	}
	return true;
}
</script>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha1/dist/js/bootstrap.bundle.min.js"></script>

</body>
</html>
"""
    return html


if __name__ == "__main__":
    app.run(debug=True)
