<?php
// FORMULARIO INICIAL

if (!isset($_POST["numero"])) {
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Factorial</title>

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
            width: 100%;
            margin-top: 40px;
        }
    </style>

</head>
<body>

<!-- Fondo -->
<img id="background" src="Imagenes/fondo.jpg">

<div class="contenedor">

    <!-- Sello ESPE -->
    <img src="Imagenes/selloespe.jpg" alt="ESPE" height="100"><br>

<center>

<div>
    <h3>Cálculo de Factorial</h3>
    <hr>

    <form method="POST" action="">
        <label>Ingrese un número entero (0 a 20):</label><br><br>

        <input 
            type="number"
            name="numero"
            required
            min="0"
            max="20"
            step="1"
            pattern="[0-9]+"
            title="Ingrese un número entero entre 0 y 20"
        >
        <br><br>

        <button>Calcular</button>
    </form>

    <br>
    <!-- Botón Salir -->
    <a href="index.php">Salir</a>

</div>

</center>
</div>

</body>
</html>

<?php
exit;
}
?>

<?php

// PROCESAR FACTORIAL
$n = intval($_POST["numero"]);
$factorial = 1;

// factorial sin arreglos
for ($i = 1; $i <= $n; $i++) {
    $factorial *= $i;
}
?>

<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Resultado</title>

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
            width: 100%;
            margin-top: 40px;
        }
    </style>

</head>
<body>

<!-- Fondo -->
<img id="background" src="Imagenes/fondo.jpg">

<div class="contenedor">

    <!-- Sello ESPE -->
    <img src="Imagenes/selloespe.jpg" alt="ESPE" height="100"><br>

<center>

<div>
    <h3>Resultado</h3>
    <hr>

    <div>
        <h2>Factorial de <?= $n ?> = <?= $factorial ?></h2>
    </div>

    <hr>

    <a href="">Regresar</a><br><br>
    <a href="index.php">Salir</a>
</div>

</center>
</div>

</body>
</html>
