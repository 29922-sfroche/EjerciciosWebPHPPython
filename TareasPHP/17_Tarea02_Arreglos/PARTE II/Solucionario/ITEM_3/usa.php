<?php
// ARREGLO DE ESTADOS UNIDOS 
$USA = [

    "California" => ["Los Ángeles", "San Diego", "San José"],
    "Florida"    => ["Miami", "Orlando", "Tampa"],
    "Texas"      => ["Houston", "Dallas", "Austin"]

];
?>
<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="UTF-8">
    <title>Ciudades de Estados Unidos</title>

    <style>
        #background {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 120%;
            z-index: -1;
            opacity: 0.25;
        }

        .contenedor {
            display: flex;
            flex-direction: column;
            align-items: center;
            margin-top: 40px;
            text-align: center;
            font-family: Arial, sans-serif;
        }

        table {
            width: 85%;
            border-collapse: collapse;
            margin-top: 30px;
        }

        th, td {
            border: 1px solid black;
            padding: 6px;
        }

        th {
            background-color: #F4D03F; 
            font-size: 20px;
            color: black;
        }

        a {
            font-size: 20px;
            text-decoration: none;
        }

        a:hover {
            color: #0a4d19;
            font-weight: bold;
        }
    </style>
</head>

<body>

<!-- Fondo -->
<img id="background" src="../../Imagenes/fondo.jpg" alt="">

<div class="contenedor">

    <!-- Sello ESPE -->
    <img src="../../Imagenes/selloespe.jpg" alt="ESPE" height="110">
    <br>

    <h2 style="color:#165014;">
        DEPARTAMENTO DE CIENCIAS DE LA COMPUTACIÓN <br>
        INGENIERÍA EN SISTEMAS E INFORMÁTICA
    </h2>

    <h3 style="color:#165014;">APLICACIÓN DE TECNOLOGÍAS WEB – PHP BÁSICO</h3>

    <h1>ESTADOS UNIDOS</h1>

    <?php
    // Mostrar estructura completa
    echo "<pre>";
    print_r($USA);
    echo "</pre><br>";

    // Calcular número máximo de columnas
    $maxColum = 0;
    foreach ($USA as $lista)
        $maxColum = max($maxColum, count($lista));

    $html = "";

    // Encabezado de la tabla
    $html .= '<table>';
    $html .= '<tr><th colspan="' . $maxColum . '">USA</th></tr>';

    $bandera = true;

    // Construcción de las filas
    foreach ($USA as $estado => $ciudadesLista) {

        if ($bandera)
            $html .= '<tr bgcolor="#D6FAF2">';
        else
            $html .= '<tr bgcolor="#D6DEFA">';

        $bandera = !$bandera;

        for ($i = 0; $i < $maxColum; $i++) {
            if (empty($ciudadesLista[$i]))
                $html .= '<td bgcolor="#454444"></td>';
            else
                $html .= '<td>' . $ciudadesLista[$i] . '</td>';
        }

        $html .= '</tr>';
    }

    $html .= '</table>';

    echo $html;
    ?>

    <br><br>
    <a href="pais.php">Regresar</a>

</div>

</body>

</html>
