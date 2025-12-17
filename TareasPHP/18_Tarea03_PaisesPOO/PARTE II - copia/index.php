<!DOCTYPE html>
<html>
<head>
	<title>TALLER</title>
	<link rel="stylesheet" href="https://use.fontawesome.com/releases/v5.8.1/css/all.css" integrity="sha384-50oBUHEmvpQ+1lW4y57PTFmhCaXp0ML5d60M1M7uH2+nqUivzIebhndOJK28anvf" crossorigin="anonymous">
	<style type="text/css">
		#background{position:absolute; width:99%; height:130%;}
		#fixed {position:absolute; top: 0px; left: 0px;}
	</style>
</head>
<body>
	<div>
		<img id="background" src="Imagenes/fondo.jpg"/> 
	</div>

<?php
	include ("./Paises/Ecuador/CantonesECU.php");
	include ("./Paises/Mexico/CantonesMEX.php");
	include ("./Paises/Usa/CantonesUSA.php");

	$Paises= array('ECUADOR' => $Ecuador,
					'MEXICO' => $Mexico,
					'USA' => $USA
	);


?>

	<div id="fixed" style="padding-left:30%; padding-top: 10%;">
		<br>	
		<img src="Imagenes/selloespe.jpg" width="65%" align="center">
		<h1 style="padding-left:25%;">TALLER</h1> 
		<?php	
		
		echo '</br><a href="Ecuador.php">ECUADOR</a></br>';
		echo '</br><a href="Mexico.php">MEXICO</a></br>';
		echo '</br><a href="Usa.php">USA</a></br>';
		echo '</br><a href="Argentina.php">ARGENTINA</a></br>';
		echo '</br><a href="Colombia.php">COLOMBIA</a></br>';
		?>
		<div style="text-align:center;">
			<a href="../index.html">Salir</a>
		</div>

	</div>
	

</body>
</html>
