<?php

if (!isset($_POST["tipo"])) {
    echo "Acceso no válido";
    exit;
}

$tipo = $_POST["tipo"];
$l1 = isset($_POST["l1"]) ? floatval($_POST["l1"]) : 0;
$l2 = isset($_POST["l2"]) ? floatval($_POST["l2"]) : 0;
$l3 = isset($_POST["l3"]) ? floatval($_POST["l3"]) : 0;

$area = 0;
$perimetro = 0;

switch ($tipo) {

    case "cuadrado":
        if ($l1 <= 0) {
            die("Lado inválido");
        }
        $area = $l1 * $l1;
        $perimetro = 4 * $l1;
        break;

    case "rectangulo":
        if ($l1 <= 0 || $l2 <= 0) {
            die("Lados inválidos");
        }
        $area = $l1 * $l2;
        $perimetro = 2 * ($l1 + $l2);
        break;

    case "triangulo":
        if ($l1 <= 0 || $l2 <= 0 || $l3 <= 0) {
            die("Lados inválidos");
        }
        $perimetro = $l1 + $l2 + $l3;

        // Fórmula de Herón
        $s = $perimetro / 2;
        $area = sqrt($s * ($s - $l1) * ($s - $l2) * ($s - $l3));
        break;

    default:
        die("Figura no válida");
}

?>

<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Resultado</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f2f4f8;
        }

        .contenedor {
            width: 360px;
            margin: 80px auto;
            background: #ffffff;
            border-radius: 8px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.1);
            padding: 20px;
        }

        h2 {
            text-align: center;
            margin-bottom: 20px;
            color: #333;
        }

        table {
            width: 100%;
            border-collapse: collapse;
        }

        td, th {
            padding: 10px;
            border-bottom: 1px solid #ddd;
            color: #333;
        }

        th {
            background-color: #f5f5f5;
            text-align: center;
        }

        tr:last-child td {
            border-bottom: none;
        }

        .botones {
            text-align: center;
            margin-top: 20px;
        }

        input[type="submit"] {
            padding: 8px 16px;
            background-color: #3498db;
            border: none;
            border-radius: 4px;
            color: white;
            cursor: pointer;
            font-size: 14px;
        }

        input[type="submit"]:hover {
            background-color: #2980b9;
        }
    </style>
</head>
<body>

<div class="contenedor">

    <h2>Resultado</h2>

<table>

    <tr>
        <td><strong>Figura</strong></td>
        <td><?= ucfirst($tipo) ?></td>
    </tr>

    <?php if ($tipo === "cuadrado"): ?>
        <tr>
            <td><strong>Lado</strong></td>
            <td><?= $l1 ?></td>
        </tr>
    <?php endif; ?>

    <?php if ($tipo === "rectangulo"): ?>
        <tr>
            <td><strong>Lado 1</strong></td>
            <td><?= $l1 ?></td>
        </tr>
        <tr>
            <td><strong>Lado 2</strong></td>
            <td><?= $l2 ?></td>
        </tr>
    <?php endif; ?>

    <?php if ($tipo === "triangulo"): ?>
        <tr>
            <td><strong>Lado 1</strong></td>
            <td><?= $l1 ?></td>
        </tr>
        <tr>
            <td><strong>Lado 2</strong></td>
            <td><?= $l2 ?></td>
        </tr>
        <tr>
            <td><strong>Lado 3</strong></td>
            <td><?= $l3 ?></td>
        </tr>
    <?php endif; ?>

    <tr>
        <td><strong>Área</strong></td>
        <td><?= round($area, 2) ?></td>
    </tr>

    <tr>
        <td><strong>Perímetro</strong></td>
        <td><?= round($perimetro, 2) ?></td>
    </tr>
</table>

    <div class="botones">
        <form action="Formulario.html" method="get">
            <input type="submit" value="Regresar">
        </form>
    </div>

</div>

</body>
</html>

