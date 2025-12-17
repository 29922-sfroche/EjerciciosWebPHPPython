<?php
/*
  indices.php   */
 
?>

<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN"
	"http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">
<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="en" lang="en">

<head>
	<title>EJEMPLO 02</title>
	<meta http-equiv="content-type" content="text/html;charset=utf-8" />
	<meta name="generator" content="Geany 1.31" />
</head>

<body>
<h1> PAISES DEL G8 </h1>

<?php
	  
	   
	 //INDICES ASOCIATIVOS     
	 $G8=array('EUROPA' => array("Alemania","Francia","Italia","Reino Unido"),
	           'ASIA' => array("Rusia","Japón"),
	           'AMERICA' => array ("USA","Canada"), 
			   'AFRICA' => null,
	           'OCEANIA' => null );
	       	
 // IMPRIME LA ESTRUCTURA DE UN ARREGLO DE FORMA RECURSIVA	
    echo "<pre>";
    	print_r($G8);
	echo "</pre>";  
	 
    echo  "</br> </br>"; 
	echo "<h2> CONTINENTES: </h2>";


	foreach($G8 as $indice => $data){
		echo $indice . "<br>"; 
	  
	   if (isset($data)){
		foreach($data as $info){
			echo  " $info  <br>";
		 }
	   }else{
		    echo "No existe paises que forman parte del G8 en ese continente <br>";	
	   }
				
		
		
		 echo  "<br><br>";
	}          

	

?>
  
	
</body>

</html>
