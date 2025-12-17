<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Fibonacci</title>

    <style>
        #background {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 120%;
            z-index: -1;
        }

        .contenedor {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: flex-start;
            width: 100%;
            margin-top: 40px;
        }
    </style>

</head>
<body>

<!-- IMAGEN DE FONDO -->
<img id="background" src="Imagenes/fondo.jpg">

<div class="contenedor">
    <!-- SELLO ESPE -->
    <img src="Imagenes/selloespe.jpg" alt="ESPE" height="100">
    <br>

<center>

<?php
// Formulario
if (!isset($_POST['num'])) {
?>

<div>
    <h3>Secuencia de Fibonacci</h3>
    <hr>

    <div>
        <form action="" method="POST">
            <label>Ingresa un número del 1 al 50:</label><br><br>

            <input 
                type="number" 
                name="num" 
                required 
                min="1" 
                max="50"
                step="1"
                pattern="[0-9]+"
                title="Ingrese un número entre 1 y 50"
            >
            <br><br>

            <button>Generar</button>
        </form>
    </div>

    <br>
    <!-- BOTÓN SALIR -->
    <a href="index.php">Salir</a>

</div>

<?php
//Fibonacci
} else {

    $n = intval($_POST['num']);

    echo "<div>";
    echo "<h3>Resultado de Fibonacci</h3>";
    echo "<hr>";
    echo "<div>";

    // Cálculo de Fibonacci
    $f1 = 1;
    $f2 = 1;
    $contador = 1;

    while ($contador <= $n) {

        if ($contador == 1) {
            echo "1<br>";
        } elseif ($contador == 2) {
            echo "1<br>";
        } else {
            $fn = $f1 + $f2;
            echo $fn . "<br>";

            $f1 = $f2;
            $f2 = $fn;
        }

        $contador++;
    }

    echo "</div>";
    echo "<hr>";
    echo "<a href=''>Regresar</a><br><br>";
    echo "</div>";

    echo '<a href="index.php">Salir</a>';

    
}
?>

</center>

</div>
</body>
</html>
