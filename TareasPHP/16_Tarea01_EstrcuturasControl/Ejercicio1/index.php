<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>MENÚ PRINCIPAL</title>

    <style>
        #background {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -1;
        }

        /* CENTRAR TODO EL CONTENIDO */
        .contenedor {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: flex-start;
            width: 100%;
            margin-top: 40px;
        }

        pre {
            text-align: left;
            font-size: 16px;
        }
    </style>

</head>
<body>

<!-- IMAGEN DE FONDO -->
<img id="background" src="Imagenes/fondo.jpg">

<div class="contenedor">

    <!-- LOGO ESPE -->
    <img src="Imagenes/selloespe.jpg" alt="ESPE" height="100">
    <br>

    <h2>MENU</h2>
    <hr style="width:300px">

    <pre>
1. Fibonacci
2. Cubo 
3. Fraccionarios
S. Salir
    </pre>

    <form method="POST" action="">
        <label>Escoja una opción:</label><br><br>
        <input type="text" name="opcion" required pattern="[1-3sS]" title="Ingrese 1, 2, 3 o S">
        <br><br>
        <button>Ingresar</button>
    </form>

    <hr style="width:300px">

</div>


<?php
// PROCESAR OPCIÓN
if (isset($_POST["opcion"])) {

    $op = strtolower($_POST["opcion"]);

    if ($op == "1") {
        header("Location: fibonacci.php");
        exit;
    }
    if ($op == "2") {
        header("Location: cubos.php");
        exit;
    }
    if ($op == "3") {
        header("Location: fraccionarios.php");
        exit;
    }
    if ($op == "s") {
        header("Location: ../index.html");
        exit;
    }
}
?>

</body>
</html>

