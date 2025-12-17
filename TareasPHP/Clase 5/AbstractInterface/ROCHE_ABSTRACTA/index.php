<!DOCTYPE html>
<html lang="es">

<head>
    <title>Figuras Geométricas</title>
    <meta charset="utf-8" />
</head>

<body>
    <?php

    // Incluir todas las clases
    include_once("include/class.figura.php");
    include_once("include/class.cuadrado.php");
    include_once("include/class.rectangulo.php");
    include_once("include/class.triangulo.php");
    include_once("include/class.rombo.php");
    include_once("include/class.pentagono.php");

    if(isset($_POST['calcular'])){
			echo "PETICION POST";
			echo "<pre>";
   				 print_r($_POST);
			echo "</pre>";
    }
    // Si presionaron el botón "Calcular"
    if (isset($_POST['calcular'])) {

        switch ($_POST['tipo']) {

            case "cuadrado":
                $objf = new cuadrado($_POST['tipo'], $_POST['l1']);
                break;

            case "rectangulo":
                $objf = new rectangulo($_POST['tipo'], $_POST['l1'], $_POST['l2']);
                break;

            case "triangulo":
                $objf = new triangulo($_POST['tipo'], $_POST['l1'], $_POST['l2'], $_POST['l3']);
                break;

            case "rombo":
                $objf = new rombo($_POST['tipo'], $_POST['l1'], $_POST['l2'], $_POST['l3']);
                break;

            case "pentagono":
                $objf = new pentagono($_POST['tipo'], $_POST['l1'], $_POST['l2'], $_POST['l3']);
                break;
        }


        // Calcular área y perímetro
        $objf->area();
        $objf->perimetro();

        echo "<h2>Resultados</h2>";
        echo "El área del " . $objf->GetTipo() . " es: <strong>" . $objf->GetArea() . "</strong>";
        echo "<br>El perímetro del " . $objf->GetTipo() . " es: <strong>" . $objf->GetPerimetro() . "</strong>";

        // Redirección automática en 5 segundos
        header("refresh:5;url=index.php?key=1");
    } else {

        // Mostrar formulario dinámico
        echo figura::get_form();

        if(isset($_GET['key'])){
                echo "CARITA .... has regresado de nuevo !!!!!<br><br><br>";
			}

			echo "PETICION GET";
			echo "<pre>";
   				 print_r($_GET);
			echo "</pre>";
    }
    ?>
</body>

</html>