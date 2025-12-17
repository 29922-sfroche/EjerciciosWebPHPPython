<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN"
	"http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">
<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="en" lang="en">

<head>
	<title>Figuras</title>
	<meta http-equiv="content-type" content="text/html;charset=utf-8" />
</head>

<body>
	<?php
		include_once("include/class.figura.php");
		
		$Objf = new figura("triangulo",4,6,8);
	echo "<pre>";
	   print_r($Objf);
	echo "</pre>"; 
	
		
		
		$Objf->area();
		$Objf->perimetro();
		echo "El area de la figura es: " . number_format($Objf->GetArea(),2) . "    y el perímetro: " . $Objf->GetPerimetro();
	
	    echo "<br><br><br>";
		
		$ObjC = new figura("rectangulo",4,6);
	echo "<pre>";
	   print_r($ObjC);
	echo "</pre>"; 
		$ObjC->area();
		$ObjC->perimetro();
		echo "El area de la figura es: " . number_format($ObjC->GetArea(),2) . "    y el perímetro: " . $ObjC->GetPerimetro();
	
	?>
	
</body>

</html>
