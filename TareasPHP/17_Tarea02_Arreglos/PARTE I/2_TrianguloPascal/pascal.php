<?php

// =====================================
// FUNCIONES
// =====================================

// Factorial sin recursión
function Factorial($num) {
    if ($num <= 1) return 1;

    $f = 1;
    for ($i = 2; $i <= $num; $i++) {
        $f *= $i;
    }
    return $f;
}

// Combinaciones C(n,r)
function Combinaciones($n, $r) {
    return Factorial($n) / (Factorial($r) * Factorial($n - $r));
}


// =====================================
// RECIBIR DATOS
// =====================================
$num = isset($_POST["num"]) ? intval($_POST["num"]) : 0;

if ($num < 1 || $num > 10) {
    die("Número fuera de rango (1 a 10)");
}

// =====================================
// GENERAR TRIÁNGULO DE PASCAL
// =====================================
$triangulo = [];

for ($fila = 0; $fila < $num; $fila++) {
    $triangulo[$fila] = [];
    for ($col = 0; $col <= $fila; $col++) {
        $triangulo[$fila][$col] = Combinaciones($fila, $col);
    }
}

?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Resultado Pascal</title>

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
        }
        .triangulo-contenedor {
            width: 100%;
            display: flex;
            justify-content: center;
            margin-top: 20px;
        }
        .triangulo {
            font-family: monospace;
            font-size: 22px;
            white-space: pre;
            line-height: 1.3;
            text-align: center;
        }
    </style>

</head>

<body>

<!-- FONDO -->
<img id="background" src="../Imagenes/fondo.jpg"/>

<!-- ENCABEZADO ESTILO ESPE -->
<div id="fixed">

<br><br><br>

<div style="padding-left:510px;">
    <img src="../Imagenes/selloespe.jpg" height="100">
</div>

<div style="padding-left:395px;">
    <h2>
        <p style="text-align:center; color:#165014;">DEPARTAMENTO DE CIENCIAS DE LA COMPUTACIÓN</p>
        <p style="text-align:center; color:#165014;">INGENIERÍA EN SISTEMAS E INFORMÁTICA</p>
    </h2>
    <h3>
        <p style="text-align:center; color:#165014;">APLICACION DE TECNOLOGIAS WEB</p>
    </h3>
</div>

<div style="padding-left:250px;">
    <br><br><br>
    <h2><p style="text-align:center">Resultado Triángulo de Pascal</p></h2>
</div>


<!-- TRIÁNGULO CENTRADO -->
<div class="triangulo-contenedor">
<pre class="triangulo">
<?php
// ANCHO FIJO PARA CADA NÚMERO
$espacio_num = 7;

foreach ($triangulo as $fila => $valores) {

    // Espacios previos para centrar
    echo str_repeat(" ", ($num - $fila) * ($espacio_num / 2));

    // Imprimir valores
    foreach ($valores as $v) {

        // Ancho igual para todos los números
        $texto = str_pad($v, $espacio_num, " ", STR_PAD_BOTH);

        // Convertir espacios a &nbsp;
        $texto = str_replace(" ", "&nbsp;", $texto);

        echo $texto;
    }

    echo "\n";
}
?>
</pre>
</div>

<br>
<center>
    <a href="pascal.html">Regresar</a><br><br>
    <a href="../index.html">Salir</a>
</center>

</div>

</body>
</html>
