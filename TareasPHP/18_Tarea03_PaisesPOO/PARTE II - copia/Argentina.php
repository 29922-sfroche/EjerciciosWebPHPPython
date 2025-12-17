<!DOCTYPE html>
<html>
<head>
	<title>Ecuador</title>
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
	include_once ("./Paises/Argentina/CantonesARG.php");
	

	$objARG = new Pais("ARGENTINA", ["ARGENTINA"=>$Argentina]);
					
	
?>

<!--kjtighrbg -->

	<div id="fixed" style="padding-left:30%; padding-top: 10%;">
		<br>	
		<img src="Imagenes/selloespe.jpg" width="65%" align="center">
		
		<?php	
		
			$html= "<h1 style='padding-left:25%;'>";
			$html .= "Argentina";
			$html .=  "</h1>";
			echo $html;

			//Mostrar la estructura del array
				echo "<pre>";
				print_r($Argentina);
				echo "</pre>";		

			//Mostrar la tabla POO
			$objARG->ImprimirNacion();

			  echo '</br><a href="index.php">REGRESAR</a></br>';
              echo '</br><a href="../index.html">REGRESAR AL INICIO</a></br>';
	
		
		?>

	</div>
	
</body>
</html>
