<!DOCTYPE html>
<html>
<head>
	<meta charset="utf-8">
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha1/dist/css/bootstrap.min.css" rel="stylesheet">

	<title>Resultado</title>
</head>
<body>

<br><br>

<section class="container">

<?php

function esPrimo($numero) {
    if ($numero < 2) {
        return false;
    }

    for ($i = 2; $i <= sqrt($numero); $i++) {
        if ($numero % $i == 0) {
            return false;
        }
    }

    return true;
}

$numero = $_POST['ingresoNumero'];

echo "<h3 class='text-center mb-4'>Resultado</h3>";

if (esPrimo($numero)) {
    echo "<div class='alert alert-success text-center'>El número <strong>$numero</strong> si es primo </div>";
} else {
    echo "<div class='alert alert-danger text-center'>El número <strong>$numero</strong> no es primo </div>";
}

?>

<div class="text-center mt-4">
	<a href="index.html" class="btn btn-secondary">Volver</a>
</div>

</section>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha1/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
