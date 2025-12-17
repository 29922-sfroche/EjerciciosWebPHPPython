<?php
// ===============================================================
//     VALIDAR CÉDULA ECUATORIANA (CON ARREGLOS)
// ===============================================================
function validarCI($cedula)
{
    // Debe tener EXACTAMENTE 10 dígitos
    if (strlen($cedula) != 10) return false;

    // Convertir cedula en arreglo numérico
    $dig = [];
    for ($i = 0; $i < 10; $i++) {
        $dig[$i] = intval($cedula[$i]);
    }

    // Provincia (01–24)
    $prov = $dig[0] * 10 + $dig[1];
    if ($prov < 1 || $prov > 24) return false;

    // tercer dígito < 6
    if ($dig[2] >= 6) return false;

    // ===========================
    // CÁLCULO DEL VERIFICADOR
    // ===========================
    $suma = 0;

    for ($i = 0; $i < 9; $i++) {
        $valor = $dig[$i];

        if ($i % 2 == 0) {
            // posiciones pares (0,2,4...) → multiplicar por 2
            $valor *= 2;
            if ($valor > 9) $valor -= 9;
        }
        $suma += $valor;
    }

    $verificador = 10 - ($suma % 10);
    if ($verificador == 10) $verificador = 0;

    return ($verificador == $dig[9]);
}


// ===============================================================
//     TOMAR DATO DEL HTML
// ===============================================================
$cedula = isset($_POST["cedula"]) ? $_POST["cedula"] : "";
$valida = validarCI($cedula);
$mensaje = $valida ? "ES VÁLIDA" : "NO ES VÁLIDA";

?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Resultado</title>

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
    </style>
</head>

<body>

<!-- IMAGEN DE FONDO -->
<img id="background" src="../Imagenes/fondo.jpg"/>

<div id="fixed">

<br><br><br>
<div style="padding-left:510px;">
    <img src="../Imagenes/selloespe.jpg" alt="ESPE" height="100">
</div>

<div style="padding-left:395px;">
    <h2>
        <p style="text-align: center; color:#165014;">DEPARTAMENTO DE CIENCIAS DE LA COMPUTACIÓN</p>
        <p style="text-align: center; color:#165014;">INGENIERÍA EN SISTEMAS E INFORMÁTICA</p>
    </h2>
    <h3>
        <p style="text-align: center; color:#165014;">APLICACION DE TECNOLOGIAS WEB</p>
    </h3>
</div>

<div style="padding-left:250px;">
    <br><br><br>
    <h2><p style="text-align:center"> Resultado </p></h2>
</div>

<center>
<div>
    <h3>La cédula <b><?= $cedula ?></b> <?= $mensaje ?></h3>
    <hr>
    <a href="cedula.html">Regresar</a> <br><br>
    <a href="../index.html">Salir</a>
</div>
</center>

</div>

</body>
</html>
