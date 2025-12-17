<?php
$numero = $_POST["ingresoNumero"];

function factorial($numero)
{
	$total = 1;
	for ($i = $numero; $i >= 1; $i--) {
		$total = $total * $i;
	}
	return $total;
}

$resultado = factorial($numero);
?>

<!DOCTYPE html>
<html lang="es">
<head>
	<meta charset="utf-8">
	<meta name="viewport" content="width=device-width, initial-scale=1">

	<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha1/dist/css/bootstrap.min.css"
	      rel="stylesheet"
	      integrity="sha384-GLhlTQ8iRABdZLl6O3oVMWSktQOp6b7In1Zl3/Jr59b6EGGoI1aFkw7cmDA6j6gD"
	      crossorigin="anonymous">

	<title>Resultado Factorial</title>
</head>

<body class="bg-light">

<br><br>

<section class="container">
	<div class="row justify-content-center">
		<div class="col-md-6">

			<div class="card shadow-sm">
				<div class="card-body text-center">

					<h3 class="mb-4">
						Resultado del Factorial
					</h3>

					<p class="fs-5">
						<strong>Número ingresado:</strong><br>
						<?= $numero ?>
					</p>

					<p class="fs-5">
						<strong>Factorial:</strong><br>
						<?= $resultado ?>
					</p>

					<div class="d-grid gap-2 mt-4">
						<a href="index.html" class="btn btn-secondary">
							Intentar otra vez
						</a>
					</div>

				</div>
			</div>

		</div>
	</div>
</section>

</body>
</html>
