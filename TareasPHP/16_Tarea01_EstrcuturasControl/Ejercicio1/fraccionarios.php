<?php
// FORMULARIO 
if (!isset($_POST["a_num"])) {
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>A + B × C − D</title>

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
            width: 100%;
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

<div>
    <h3>Operación: A + B × C − D</h3>
    <hr>

    <div>
        <form action="" method="POST">

            <!-- Fracción A -->
            <h4>Fracción A</h4>
            Numerador:  
            <input type="number" name="a_num" required step="1"><br><br>
            Denominador:  
            <input type="number" name="a_den" required step="1" min="1"><br><br>

            <hr>

            <!-- Fracción B -->
            <h4>Fracción B</h4>
            Numerador:  
            <input type="number" name="b_num" required step="1"><br><br>
            Denominador:  
            <input type="number" name="b_den" required step="1" min="1"><br><br>

            <hr>

            <!-- Fracción C -->
            <h4>Fracción C</h4>
            Numerador:  
            <input type="number" name="c_num" required step="1"><br><br>
            Denominador:  
            <input type="number" name="c_den" required step="1" min="1"><br><br>

            <hr>

            <!-- Fracción D -->
            <h4>Fracción D</h4>
            Numerador:  
            <input type="number" name="d_num" required step="1"><br><br>
            Denominador:  
            <input type="number" name="d_den" required step="1" min="1"><br><br>

            <button>Calcular</button>

        </form>
    </div>

    <br>
    <!-- BOTÓN SALIR -->
    <a href="index.php">Regresar</a><br><br>

</div>

</center>
</div>

</body>
</html>

<?php
exit;
}

// PROCESAMIENTO (VALIDADO POR HTML5)

function limpiar($v) { return intval($v); }

$A_num = limpiar($_POST["a_num"]);
$A_den = limpiar($_POST["a_den"]);
$B_num = limpiar($_POST["b_num"]);
$B_den = limpiar($_POST["b_den"]);
$C_num = limpiar($_POST["c_num"]);
$C_den = limpiar($_POST["c_den"]);
$D_num = limpiar($_POST["d_num"]);
$D_den = limpiar($_POST["d_den"]);


// FUNCIÓN MCD
function mcd($a, $b) {
    while ($b != 0) {
        $tmp = $b;
        $b = $a % $b;
        $a = $tmp;
    }
    return $a;
}
// OPERACIONES

// Paso 1: B × C
$BC_num = $B_num * $C_num;
$BC_den = $B_den * $C_den;

// Paso 2: A + (B × C)
$Amas_num = $A_num * $BC_den + $BC_num * $A_den;
$Amas_den = $A_den * $BC_den;

// Paso 3: (A + B×C) − D
$R_num = $Amas_num * $D_den - $D_num * $Amas_den;
$R_den = $Amas_den * $D_den;

// Paso 4: Simplificar
$g = mcd(abs($R_num), $R_den);
$R_snum = $R_num / $g;
$R_sden = $R_den / $g;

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
            width: 100%;
        }
    </style>

</head>

<body>

<!-- FONDO -->
<img id="background" src="Imagenes/fondo.jpg">

<div class="contenedor">

    <!-- SELLO -->
    <img src="Imagenes/selloespe.jpg" alt="ESPE" height="100">
    <br>

<center>

<div>
    <h3>Resultado de A + B × C − D</h3>
    <hr>

    <div>
        <h4>Fracciones ingresadas</h4>
        A = <strong><?= $A_num ?>/<?= $A_den ?></strong><br>
        B = <strong><?= $B_num ?>/<?= $B_den ?></strong><br>
        C = <strong><?= $C_num ?>/<?= $C_den ?></strong><br>
        D = <strong><?= $D_num ?>/<?= $D_den ?></strong><br>
    </div>

    <hr>

    <div>
        <h4>Paso 1: B × C</h4>
        Resultado: <?= $BC_num ?>/<?= $BC_den ?>
    </div>

    <hr>

    <div>
        <h4>Paso 2: A + (B × C)</h4>
        Resultado: <?= $Amas_num ?>/<?= $Amas_den ?>
    </div>

    <hr>

    <div>
        <h4>Paso 3: (A + B×C) − D</h4>
        Resultado: <?= $R_num ?>/<?= $R_den ?>
    </div>

    <hr>

    <div>
        <h3>Simplificación final</h3>
        <h2><?= $R_snum ?>/<?= $R_sden ?></h2>
    </div>

    <hr>

    <a href="">Regresar</a><br><br>
    <a href="index.php">Salir</a>

</div>

</center>
</div>

</body>
</html>
