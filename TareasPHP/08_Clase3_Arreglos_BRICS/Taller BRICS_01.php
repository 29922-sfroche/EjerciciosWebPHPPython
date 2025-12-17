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
<h1> FIFA </h1>

<?php
   $COMEBOL = array("BRASIL","ARGENTINA", "ECUADOR");
   $UEFA = array("ALEMANIA","ITALIA", "AUSTRIA");
   $AFC = array("RUSIA","CHINA", "COREA DEL SUR", "JAPON", "INDIA");
   $SAF = array("SENEGAL", "SUDAFRICA", "NIGERIA");
   $OFC = array("AUSTRALIA");
   $CONCACAF = array ("USA", "MEXICO", "CANADA");  
   
   $fifa = array(
					'sudamerica' => $COMEBOL,
					'europa' => $UEFA,
					'asia' => $AFC,
					'africa' => $SAF,
					'oceania' => $OFC
				);
	
	
	/* echo "<pre>";
    	print_r($fifa);
	echo "</pre>";  */ 
	 
	$BRICS = ["BRASIL", "RUSIA", "INDIA", "CHINA", "SUDAFRICA"];
	
	foreach($fifa as $indice => $data){
	   echo "<h2>" . $indice . "</h2>";
	  
		/* echo "<pre>";
    		print_r($data);
		echo "</pre>";  */ 

       for ($i=0; $i < count($data) ; $i++){  
		 $bandera = (in_array($data[$i], $BRICS)) ? true : false;
		 
		 if($bandera)
			 echo $data[$i] . " SI ES UN BRICS <br>";	 
		 
	   }
	}
	echo "<br> <br> <br>"; 
	
	
	
	
?>
  
	
</body>

</html>