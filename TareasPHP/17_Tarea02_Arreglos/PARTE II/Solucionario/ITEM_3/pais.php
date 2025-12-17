<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Menú Países</title>

    <style>
        #background {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 120%;
            z-index: -1;
            opacity: 0.25;
        }

        .contenedor {
            display: flex;
            flex-direction: column;
            align-items: center;
            margin-top: 40px;
            text-align: center;
            font-family: Arial, sans-serif;
        }

        .opcion {
            font-size: 22px;
            margin: 10px;
        }

        a {
            text-decoration: none;
            font-size: 22px;
        }

        a:hover {
            color: #0a4d19;
            font-weight: bold;
        }
    </style>
</head>

<body>

<!-- Fondo -->
<img id="background" src="../../Imagenes/fondo.jpg" alt="">

<div class="contenedor">

    <!-- Sello ESPE -->
    <img src="../../Imagenes/selloespe.jpg" alt="ESPE" height="110">
    <br>

    <h2 style="color:#165014;">
        DEPARTAMENTO DE CIENCIAS DE LA COMPUTACIÓN <br>
        INGENIERÍA EN SISTEMAS E INFORMÁTICA
    </h2>

    <h3 style="color:#165014;">
        APLICACIÓN DE TECNOLOGÍAS WEB – PHP BÁSICO
    </h3>

    <h1>MENÚ DE PAÍSES</h1>
    <h3>Seleccione un país para ver sus ciudades</h3>

    <div class="opcion">
        <a href="ecuador.php">Ecuador</a>
    </div>

    <div class="opcion">
        <a href="colombia.php">Colombia</a>
    </div>

    <div class="opcion">
        <a href="usa.php">Estados Unidos</a>
    </div>

	<a href="../../index.html">Salir</a>

</div>

</body>
</html>
