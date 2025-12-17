<?php
// ARREGLO DE ECUADOR 
$Ecuador = [

    "Pichincha" => ["Quito", "Cayambe", "Rumiñahui"],
    "Guayas"    => ["Guayaquil", "Daule", "Samborondón"],
    "Azuay"     => ["Cuenca", "Gualaceo", "Paute"]

];
?>
<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="UTF-8">
    <title>Cantones del Ecuador</title>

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
            background-color: #EC7063;
            font-size: 20px;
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

<img id="background" src="../../Imagenes/fondo.jpg" alt="">

<div class="contenedor">

    <img src="../../Imagenes/selloespe.jpg" alt="ESPE" height="110">
    <br>

    <h2 style="color:#165014;">
        DEPARTAMENTO DE CIENCIAS DE LA COMPUTACIÓN <br>
        INGENIERÍA EN SISTEMAS E INFORMÁTICA
    </h2>

    <h3 style="color:#165014;">APLICACIÓN DE TECNOLOGÍAS WEB – PHP</h3>

    <h1>Provincias y Cantones de Ecuador</h1>

    <?php
    echo "<pre>";
    print_r($Ecuador);
    echo "</pre><br>";

    // CÁLCULO DE LA TABLA
    $maxColum = 0;
    foreach ($Ecuador as $prov => $lista)
        $maxColum = max($maxColum, count($lista));

    $html = "";

    $html .= '<table>';
    $html .= '<tr><th colspan="' . $maxColum . '">ECUADOR</th></tr>';

    $bandera = true;

    foreach ($Ecuador as $provincia => $listaCantones) {

        if ($bandera)
            $html .= '<tr bgcolor="#D6FAF2">';
        else
            $html .= '<tr bgcolor="#D6DEFA">';

        $bandera = !$bandera;

        for ($i = 0; $i < $maxColum; $i++) {
            if (empty($listaCantones[$i]))
                $html .= '<td bgcolor="#454444"></td>';
            else
                $html .= '<td>' . $listaCantones[$i] . '</td>';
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
