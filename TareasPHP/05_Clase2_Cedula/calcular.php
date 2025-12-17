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

<h3 class="text-center mb-4">Resultado</h3>

<?php

// FUNCIÓN VALIDAR CÉDULA 

function validarCedula($ced) {

	// Digito verificador (último dígito)
	$dv = substr($ced, 9, 1);  

	// Cálculo manual 
	$suma = 0;

	// Posición 0
	$d0 = substr($ced, 0, 1) * 2;
	if ($d0 >= 10) $d0 -= 9;
	$suma += $d0;

	// Posición 1
	$d1 = substr($ced, 1, 1);
	$suma += $d1;

	// Posición 2
	$d2 = substr($ced, 2, 1) * 2;
	if ($d2 >= 10) $d2 -= 9;
	$suma += $d2;

	// Posición 3
	$d3 = substr($ced, 3, 1);
	$suma += $d3;

	// Posición 4
	$d4 = substr($ced, 4, 1) * 2;
	if ($d4 >= 10) $d4 -= 9;
	$suma += $d4;

	// Posición 5
	$d5 = substr($ced, 5, 1);
	$suma += $d5;

	// Posición 6
	$d6 = substr($ced, 6, 1) * 2;
	if ($d6 >= 10) $d6 -= 9;
	$suma += $d6;

	// Posición 7
	$d7 = substr($ced, 7, 1);
	$suma += $d7;

	// Posición 8
	$d8 = substr($ced, 8, 1) * 2;
	if ($d8 >= 10) $d8 -= 9;
	$suma += $d8;

	// Decena superior
	$decena = ( (int)(($suma + 9) / 10) ) * 10;

	$resta = $decena - $suma;

	// Comparar con el dígito verificador
	return ($resta == $dv);
}

// PROCESAR RESULTADO

$ced = $_POST['cedula'];

if (validarCedula($ced)) {
	echo "<div class='alert alert-success text-center'>
			CÉDULA: <strong>$ced</strong><br>Es válida 
		  </div>";
} else {
	echo "<div class='alert alert-danger text-center'>
			CÉDULA: <strong>$ced</strong><br>No es válida
		  </div>";
}
?>

<div class="text-center mt-4">
	<a href="index.html" class="btn btn-secondary">Volver</a>
</div>

</section>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha1/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
