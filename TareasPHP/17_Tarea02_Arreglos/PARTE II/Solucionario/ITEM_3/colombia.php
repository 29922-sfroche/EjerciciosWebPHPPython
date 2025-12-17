<?php
// ARREGLO DE COLOMBIA 
$Colombia = [

    "Antioquia" => ["Medellín", "Envigado", "Bello"],
    "Valle del Cauca" => ["Cali", "Palmira", "Buenaventura"],
    "Santander" => ["Bucaramanga", "Floridablanca", "Girón"]

];
?>
<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="UTF-8">
    <title>Departamentos de Colombia</title>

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
            background-color: #3498DB;
            font-size: 20px;
            color: white;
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

    <h1>COLOMBIA</h1>

    <?php
    // Mostrar estructura completa
    echo "<pre>";
    print_r($Colombia);
    echo "</pre><br>";

    // Cálculo dinámico del número máximo de columnas
    $maxColum = 0;
    foreach ($Colombia as $lista)
        $maxColum = max($maxColum, count($lista));

    $html = "";

    // Encabezado de la tabla
    $html .= '<table>';
    $html .= '<tr><th colspan="' . $maxColum . '">COLOMBIA</th></tr>';

    $bandera = true;

    // Construcción de filas dinámicas
    foreach ($Colombia as $departamento => $listaCiudades) {

        if ($bandera)
            $html .= '<tr bgcolor="#D6FAF2">';
        else
            $html .= '<tr bgcolor="#D6DEFA">';

        $bandera = !$bandera;

        for ($i = 0; $i < $maxColum; $i++) {
            if (empty($listaCiudades[$i]))
                $html .= '<td bgcolor="#454444"></td>';
            else
                $html .= '<td>' . $listaCiudades[$i] . '</td>';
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
