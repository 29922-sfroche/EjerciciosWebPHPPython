<!DOCTYPE html>
<html>
<head>
	<title>Mexico</title>
	<link rel="stylesheet" href="https://use.fontawesome.com/releases/v5.8.1/css/all.css" integrity="sha384-50oBUHEmvpQ+1lW4y57PTFmhCaXp0ML5d60M1M7uH2+nqUivzIebhndOJK28anvf" crossorigin="anonymous">
	<style type="text/css">
		#background{position:absolute; width:99%; height:180%;}
		#fixed {position:absolute; top: 0px; left: 0px;}
	</style>
</head>
<body>
	<div>
		<img id="background" src="Imagenes/fondo.jpg"/> 
	</div>

<?php
	include_once ("POO/class.Nacion.php");
	include_once ("POO/class.Pais.php");
	include_once ("./Paises/Mexico/CantonesMEX.php");
	
	$objMEX = new Pais("MEXICO", ["MEXICO"=>$Mexico]);
?>

	<div id="fixed" style="padding-left:30%; padding-top: 10%;">
		<br>	
		<img src="Imagenes/selloespe.jpg" width="65%" align="center">
		
		<?php	
		
			$html= "<h1 style='padding-left:25%;'>";
			$html .= "Mexico";
			$html .=  "</h1>";
			echo $html;

			
		//  Mostrar estructura del arreglo
			echo "<pre>";
   				print_r($Mexico);
 		 	echo "</pre>"; 

		//Mostrar tabla POO
			$objMEX->ImprimirNacion();

			  echo '</br><a href="index.php">REGRESAR</a></br>';
			  echo '</br><a href="../index.html">REGRESAR AL INICIO</a></br>';
	
		
		?>

	</div>
	
</body>
</html>