<?php
/*
  indices.php   */
 
?>

<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN"
	"http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">
<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="en" lang="en">

<head>
	<title>EJERCICIO 1</title>
	<meta http-equiv="content-type" content="text/html;charset=utf-8" />
	<meta name="generator" content="Geany 1.31" />
</head>

<body>
<h1> CAPITALES DE LAS PROVINCIAS </h1>

<?php
	  
	  //INDICES NUMERICOS
	 $cantones=array(array("QUITO","CAYAMBE","RUMIÑAHUI"),
	                 array("GUAYAQUIL","DAULE"),
	                 array("CUENCA","GUALACEO"),
	                 array("PORTOVIEJO","MANTA","ROCAFUERTE","CHONE","JIPIJAPA"));
	  
	  
	 //INDICES ASOCIATIVOS     
	 $capitales=array('Pichincha' => $cantones[0],
	                  'Guayas' => $cantones[1],
	                  'Azuay' => $cantones[2],
					  'Manabi' => $cantones[3],
					  'Esmeraldas' => array ("ATACAMES","TONSUPA","QUININDE","MUISNE"));
	           
	       	
 // IMPRIME LA ESTRUCTURA DE UN ARREGLO DE FORMA RECURSIVA	
    echo "<pre>";
    	print_r($capitales);
	echo "</pre>";  
	 
	// foreach
	echo "<br><br> LAS CANTONES SON: <br>";
	foreach($capitales as $data){
		
		echo "<pre>";
    		print_r($data);
		echo "</pre>";  

	}
	echo "<br> <br> <br>"; 
	
	
	// foreach 2
	foreach($capitales as $indice => $data){
	  echo "La capital de $indice es: ";
	  echo $data[0] . "<br>";
	 
	   
	}          
 
	// CIERRA EL ALGORITMO PHP   
?>
  
	
</body>

</html>
