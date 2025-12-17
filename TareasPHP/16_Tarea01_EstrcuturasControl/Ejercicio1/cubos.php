<?php
//FORMULARIO
if (!isset($_POST["numero"])) {
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Verificar Número</title>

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
            margin-top: 40px;
        }
    </style>
</head>

<body>

<!-- IMAGEN DE FONDO -->
<img id="background" src="Imagenes/fondo.jpg">

<div class="contenedor">
    <img src="Imagenes/selloespe.jpg" alt="ESPE" height="100">
    <br>

    <center>
    <div>
        <h3>Verificar número</h3>
        <hr>

        <form method="POST" action="">
            <label>Ingrese un número entero positivo:</label><br><br>

            <input 
                type="number" 
                name="numero" 
                required
                min="0"
                step="1"
                pattern="[0-9]+"
                title="Ingrese solo números enteros positivos"
            >
            <br><br>

            <button>Verificar</button>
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

//MOSTRAR RESULTADOS
function mostrarResultado($n, $m) {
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
            margin-top: 40px;
        }
    </style>
</head>

<body>

<img id="background" src="Imagenes/fondo.jpg">

<div class="contenedor">
    <img src="Imagenes/selloespe.jpg" alt="ESPE" height="100">
    <br>

    <center>
    <div>
        <h3>Resultado</h3>
        <hr>

        <h2><?php echo $n . ": " . $m; ?></h2>

        <hr>

        <a href="">Regresar</a><br><br>
        <a href="index.php">Salir</a>
    </div>
    </center>

</div>

</body>
</html>
<?php
}

// PROCESAR NÚMERO
$numero = intval($_POST["numero"]);
$original = $numero;


// CASO ESPECIAL PARA NÚMEROS DE 1 DÍGITO
if ($numero < 10) {

    if ($numero == 0 || $numero == 1) {
        $mensaje = "SÍ cumple la condición";
    } else {
        $mensaje = "NO cumple la condición";
    }

    mostrarResultado($numero, $mensaje);
    exit;
}


// CONTAR DÍGITOS
$digitos = 0;
$temp = $numero;

while ($temp > 0) {
    $temp = ($temp - ($temp % 10)) / 10; 
    $digitos++;
}


// CALCULAR SUMA DE CUBOS
$suma = 0;
$temp = $numero;

while ($temp > 0) {

    $d = $temp % 10;
    $pot = 1;

    for ($i = 1; $i <= $digitos; $i++) {
        $pot *= $d;
    }

    $suma += $pot;

    $temp = ($temp - ($temp % 10)) / 10;
}


// COMPARAR
$mensaje = ($suma == $original)
    ? "SÍ cumple la condición"
    : "NO cumple la condición";

mostrarResultado($original, $mensaje);
?>
