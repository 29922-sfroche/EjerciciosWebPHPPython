<?php
// FORMULARIO INICIAL
if (!isset($_POST["numero"])) {
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Número Primo</title>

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

<!-- Imagen de fondo -->
<img id="background" src="Imagenes/fondo.jpg">

<div class="contenedor">
    <!-- Sello ESPE -->
    <img src="Imagenes/selloespe.jpg" alt="ESPE" height="100">

    <br>

<center>

<div>
    <h3>Verificar si un número es primo</h3>
    <hr>

    <form method="POST" action="">
        <label>Ingrese un número entero:</label><br><br>

        <input 
            type="number" 
            name="numero" 
            required
            min="1"
            step="1"
            pattern="[0-9]+"
            title="Ingrese un número entero mayor o igual a 1"
        >
        <br><br>

        <button>Verificar</button>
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
// LÓGICA 
$n = intval($_POST["numero"]);
$esPrimo = true;

if ($n <= 1) {
    $esPrimo = false;
} else {
    for ($i = 2; $i < $n; $i++) {
        if ($n % $i == 0) {
            $esPrimo = false;
            break;
        }
    }
}

$mensaje = $esPrimo ? "SÍ es primo" : "NO es primo";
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
    <!-- Sello -->
    <img src="Imagenes/selloespe.jpg" alt="ESPE" height="100">
    <br>

<center>

<div>
    <h3>Resultado</h3>
    <hr>

    <h2><?= $n ?>: <?= $mensaje ?></h2>

    <hr>

    <a href="">Regresar</a><br><br>
    <a href="index.php">Salir</a>
</div>

</center>
</div>

</body>
</html>
