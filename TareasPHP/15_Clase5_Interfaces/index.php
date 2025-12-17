<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">
<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="en" lang="en">

<head>
	<title>Figuras</title>
	<meta http-equiv="content-type" content="text/html;charset=utf-8" />
	<script src="./script/habilitar.js"> </script>

</head>

<body>
	<?php
	include_once("include/class.figura.php");
	include_once("include/Interface.formulas.php");
	include_once("figuras/class.rectangulo.php");
	include_once("figuras/class.cuadrado.php");
	include_once("figuras/class.triangulo.php");
	include_once("figuras/class.triangulo.php");
	include_once("figuras/class.rombo.php");
	include_once("figuras/class.pentagono.php");


	echo "<pre>";
	print_r($_POST);
	echo "</pre>";


	if (isset($_POST['calcular'])) {
		switch ($_POST['tipo']) {
			case "cuadrado":
				$f = new cuadrado($_POST['lado_1']);
				break;
			case "rectangulo":
				$f = new rectangulo($_POST['lado_1'], $_POST['lado_2']);
				break;
			case "triangulo":
				$f = new triangulo($_POST['lado_1'], $_POST['lado_2'], $_POST['lado_3']);
				break;
			case "rombo":
				$f = new rombo($_POST['lado_1'], $_POST['lado_2'], $_POST['lado_3']);
				break;

			case "pentagono":
				$f = new pentagono($_POST['lado_1'], $_POST['lado_2'], $_POST['lado_3'], $_POST['lado_3']);
				break;
			default:
				$f = null;
		}

		if ($f != null)
			mostrar($f);
		else
			echo figura::get_form();
	} else {
		echo figura::get_form();
	}

	function mostrar(formulas $fig)
	{
		$fig->area();
		echo "<br>";
		$fig->perimetro();
		//echo "El área del " . $fig->GetTipo() . " es: " . $fig->GetArea();
		//echo "<br>El perímetro del " . $fig->GetTipo() . " es: " . $fig->GetPerimetro();

		echo "<br><br>";
		echo "<h2><a href='./index.php'>Regresar</a></h2>";
	}

	?>

</body>

</html>