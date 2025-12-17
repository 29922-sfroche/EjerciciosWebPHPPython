<?php
// FORMULARIO 
if (!isset($_POST["n"])) {
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Serie Matemática</title>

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
    <img src="Imagenes/selloespe.jpg" alt="ESPE" height="100"><br>

<center>

<div>
    <h3>Serie matemática</h3>
    <hr>

    <form method="POST" action="">
        <label>Ingrese un número:</label><br><br>

        <input 
            type="number"
            name="n"
            required
            min="1"
            step="1"
            pattern="[0-9]+"
            title="Ingrese un número entero mayor o igual a 1"
        >
        <br><br>

        <button>Calcular</button>
    </form>

    <br>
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

// LOGICA

$n = intval($_POST["n"]);
$suma = 0;

// construir la serie sin arreglos
$serieTexto = "";

for ($i = 1; $i <= $n; $i++) {
    $suma += $i;

    // generar texto de la serie
    if ($i < $n) {
        $serieTexto .= $i . " + ";
    } else {
        $serieTexto .= $i;
    }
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
    <!-- Sello -->
    <img src="Imagenes/selloespe.jpg" alt="ESPE" height="100"><br>

<center>

<div>
    <h3>Resultado</h3>
    <hr>

    <div>
        <h4>Serie:</h4>
        <p><?= $serieTexto ?></p>

        <h4>Resultado:</h4>
        <h2><?= $suma ?></h2>
    </div>

    <hr>

    <a href="">Regresar</a><br><br>
    <a href="index.php">Salir</a>

</div>

</center>
</div>

</body>
</html>
