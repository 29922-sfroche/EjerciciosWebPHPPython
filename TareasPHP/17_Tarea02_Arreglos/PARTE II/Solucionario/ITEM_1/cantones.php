<?php
?>
htm
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN"
	"http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">
<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="es" lang="es">

<head>
	<title>Cantones del Ecuador</title>
	<meta http-equiv="content-type" content="text/html;charset=utf-8" />

	<style>
		#background{
			position:absolute;
			width:99%;
			height:130%;
			z-index:-1;
		}
		#fixed{
			position:absolute;
			top:0;
			left:0;
			width:100%;
			text-align:center;
		}

		.contenedor{
			width:100%;
			text-align:center;
		}

		pre{
			display:inline-block;
			text-align:left;
			background:rgba(255,255,255,0.6);
			padding:10px;
			border-radius:8px;
		}

		table{
			margin:auto;
		}

		a{
			font-size:18px;
		}
	</style>
</head>

<body>

<!-- FONDO -->
<style>
    body {
        margin: 0;
        padding: 0;
        background-image: url("../../Imagenes/fondo.jpg");
        background-size: cover;       
        background-position: center;   
        background-repeat: no-repeat;  
        height: 300vh;                 /* Ocupa todo el alto de la pantalla */
    }
</style>

<div id="fixed">

<!-- SELLO ESPE -->
<br/><br/><br/>
<div style="padding-left:0;">
	<img src="../../Imagenes/selloespe.jpg" height="100"/>
</div>

<!-- ENCABEZADO -->
<h2 style="color:#165014;">DEPARTAMENTO DE CIENCIAS DE LA COMPUTACIÓN</h2>
<h2 style="color:#165014;">INGENIERÍA EN SISTEMAS E INFORMÁTICA</h2>
<h3 style="color:#165014;">APLICACIÓN DE TECNOLOGÍAS WEB – PHP</h3>

<h1 style="text-align:center;">CANTONES POR PROVINCIAS DEL ECUADOR</h1>

<div class="contenedor">

<?php
	
// MATRIZ ASOCIATIVA REAL DEL ECUADOR
$ciudades = [

	"Pichincha" => array("Quito", "Cayambe", "Rumiñahui", "Pedro Moncayo"),
	"Guayas" => array("Guayaquil", "Daule", "Samborondón", "Playas"),
	"Azuay" => array("Cuenca", "Gualaceo", "Paute", "Girón"),
	"Manabí" => array("Portoviejo", "Manta", "Chone", "Bahía de Caráquez"),
	"Tungurahua" => array("Ambato", "Baños", "Pelileo", "Patate"),
	"El Oro" => array("Machala", "Pasaje", "Santa Rosa", "Arenillas"),
	"Loja" => array("Loja", "Catamayo", "Macará", "Saraguro"),
	"Esmeraldas" => array("Esmeraldas", "Atacames", "Quinindé", "Muisne")
  
];

// MOSTRAR MATRIZ COMPLETA
echo "<pre>";
print_r($ciudades);
echo "</pre><br>";

?>


<!-- TABLA DINÁMICA -->

<table border="1" style="text-align:center; width:80%;">

<?php

$tam = count($ciudades);
echo "<br>NUMERO DE PROVINCIAS: $tam <br>";

$maxColum = 0;
$html = "";

foreach ($ciudades as $prov => $lista) {
	$tam2 = count($lista);
	$maxColum = ($tam2 > $maxColum) ? $tam2 : $maxColum;
}

echo "<br>MAXCOLUM: $maxColum <br>";

$html .= ' <tr>  
			 <th colspan="' . $maxColum . '" bgcolor="#EC7063">ECUADOR</th>
		   </tr>';

$bandera = true;

foreach ($ciudades as $provincia => $listaCantones) {

	if ($bandera)
		$html .= '<tr bgcolor="#D6FAF2">';
	else
		$html .= '<tr bgcolor="#D6DEFA">';

	$bandera = !$bandera;

	for ($c=0; $c < $maxColum; $c++) {

		if (empty($listaCantones[$c]))
			$html .= '<td bgcolor="#454444"> </td>';
		else
			$html .= '<td>' . $listaCantones[$c] . '</td>';
	}

	$html .= '</tr>';
}

echo $html;

?>

</table>

<br/><br/>
<a href="../../index.html">Regresar</a>

</div>

</div>

</body>
</html>
