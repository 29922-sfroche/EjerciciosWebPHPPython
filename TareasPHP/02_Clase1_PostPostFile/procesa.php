<?php

//****************************************************************
function get_name_file($nombre_original, $tamanio){
	$tmp = explode(".",$nombre_original);
	$numElm = count($tmp);
	$ext = $tmp[$numElm-1];

	$cadena = "";
	for($i=1;$i<=$tamanio;$i++){
		$c = rand(65,122);
		if(($c >= 91) && ($c <=96)){
			$i--;
		}else{
		    $cadena .= chr($c);
		}
	}
	return $cadena . "." . $ext;
}

//*******************************************************************
function show_data($post, $files){

	$nombre_foto = 'images/' . get_name_file($files['foto']['name'],15);
	move_uploaded_file($files['foto']['tmp_name'], $nombre_foto);

	$accesorios = "";
	if(isset($post['radio'])){
		$accesorios = "Radio<br />";
	}
	if(isset($post['aros'])){
		$accesorios .= "Aros";
	}

	$html = '
	<!DOCTYPE html>
	<html lang="es">
	<head>
		<meta charset="utf-8" />
		<title>Resultado</title>

		<style>
			body {
				font-family: Arial, Helvetica, sans-serif;
				background-color: #f2f4f8;
			}

			.contenedor {
				width: 500px;
				margin: 60px auto;
				background-color: #ffffff;
				border-radius: 8px;
				box-shadow: 0 4px 10px rgba(0,0,0,0.1);
				padding: 20px;
			}

			h2 {
				text-align: center;
				margin-bottom: 20px;
				color: #333;
			}

			table {
				width: 100%;
				border-collapse: collapse;
			}

			td, th {
				padding: 10px;
				border-bottom: 1px solid #ddd;
				color: #333;
				vertical-align: top;
			}

			th {
				background-color: #f5f5f5;
				text-align: center;
			}

			tr:last-child td {
				border-bottom: none;
			}

			img {
				border-radius: 6px;
				margin-top: 10px;
			}
		</style>
	</head>

	<body>

	<div class="contenedor">
		<h2>Datos del Vehículo</h2>

		<table>
			<tr>
				<td><strong>Placa</strong></td>
				<td>' . $post['placa'] . '</td>
			</tr>
			<tr>
				<td><strong>Marca</strong></td>
				<td>' . $post['marca'] . '</td>
			</tr>
			<tr>
				<td><strong>Combustible</strong></td>
				<td>' . $post['combustible'] . '</td>
			</tr>
			<tr>
				<td><strong>Accesorios</strong></td>
				<td>' . $accesorios . '</td>
			</tr>
			<tr>
				<td><strong>Comentarios</strong></td>
				<td>' . nl2br($post['comentarios']) . '</td>
			</tr>
			<tr>
				<th colspan="2">
					<img src="' . $nombre_foto . '" width="300" />
				</th>
			</tr>
		</table>
	</div>

	</body>
	</html>';

	return $html;
}

//*********************************************************************************

echo "<br /><pre>";
print_r($_POST);
echo "</pre>";

echo show_data($_POST, $_FILES);

?>
