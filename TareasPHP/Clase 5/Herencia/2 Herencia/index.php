<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN"
	"http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">
<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="en" lang="en">

<head>
	<title>Figuras</title>
	<meta http-equiv="content-type" content="text/html;charset=utf-8" />
</head>

<body>
	<?php
		include_once("include/figura.php");
		include_once("include/class.cuadrado.php");
		include_once("include/class.rectangulo.php");
		include_once("include/class.triangulo.php");
		
		$C1 = new cuadrado(4);
		$C1->area();
		$C1->perimetro();
		echo "<br><br>DATOS DEL CUADRADO: <br>";
		$C1->Imprimir();
		
		$R1 = new rectangulo("rectangulo",5,4);
		$R1->area();
		$R1->perimetro();
		echo "<br><br>DATOS DEL RECTANGULO: <br>";
		$R1->Imprimir();
		
		$T1 = new triangulo("triangulo",5,4,3);
		$T1->area();
		echo "<br><br>DATOS DEL TRIANGULO: <br>";
		$T1->Imprimir();
	
	?>
	
</body>

</html>
