<?php
require_once __DIR__ . '/interface/parlanchin.php';
require_once __DIR__ . '/abstractas/animal.php';

require_once __DIR__ . '/class/perro.php';
require_once __DIR__ . '/class/gato.php';
require_once __DIR__ . '/class/vaca.php';
require_once __DIR__ . '/class/dinosaurio.php';
require_once __DIR__ . '/class/cucu.php';

$resultado = "";
$estadoTexto = "";
$tipoSeleccionado = "";
$labelTipo = "";
$sonido = "";
$estado = false;

if ($_SERVER["REQUEST_METHOD"] === "POST") {

    $animal = $_POST["animal"];
    $tipoSeleccionado = $_POST["tipo"];

    // Checkbox: marcado = vivo, no marcado = muerto
    $estado = isset($_POST["estado"]);
    $estadoTexto = $estado ? "VIVO" : "MUERTO";

    switch ($animal) {
        case "perro":
            $obj = new Perro("Mamífero", $tipoSeleccionado, $estado);
            $labelTipo = "Tipo de raza";
            $sonido = "http://localhost/WebSites/POLIMORFISMO/sounds/perro.mp3";
            break;

        case "gato":
            $obj = new Gato("Mamífero", $tipoSeleccionado, $estado);
            $labelTipo = "Tipo de hábitat";
            $sonido = "http://localhost/WebSites/POLIMORFISMO/sounds/gato.mp3";
            break;

        case "vaca":
            $obj = new Vaca("Mamífero", $tipoSeleccionado, $estado);
            $labelTipo = "Tipo de entorno";
            $sonido = "http://localhost/WebSites/POLIMORFISMO/sounds/vaca.mp3";
            break;

        case "dinosaurio":
            $obj = new Dinosaurio("Reptil", $tipoSeleccionado, $estado);
            $labelTipo = "Era";
            $sonido = "http://localhost/WebSites/POLIMORFISMO/sounds/dinosaurio.mp3";
            break;

        case "cucu":
            $obj = new Cucu("Ave", $tipoSeleccionado, $estado);
            $labelTipo = "Tipo de vuelo";
            $sonido = "http://localhost/WebSites/POLIMORFISMO/sounds/cucu.mp3";
            break;
    }

    ob_start();
    $obj->habla();
    $resultado = ob_get_clean();
}
?>

<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="UTF-8">
    <title>Polimorfismo con Sonido</title>

    <style>
        body {
            font-family: Arial;
            background: #f4f4f4;
        }

        .box {
            width: 520px;
            background: #fff;
            padding: 20px;
            margin: 40px auto;
            border-radius: 8px;
        }

        select,
        button {
            width: 100%;
            padding: 8px;
            margin-top: 10px;
        }

        .grupo {
            margin-bottom: 14px;
        }

        .resultado {
            margin-top: 20px;
            font-weight: bold;
            color: green;
        }

        audio {
            margin-top: 10px;
            width: 100%;
        }
    </style>

    <script>
        function actualizarOpciones() {

            const radios = document.getElementsByName("animal");
            let animal = null;

            for (let r of radios) {
                if (r.checked) {
                    animal = r.value;
                    break;
                }
            }

            if (!animal) return;

            const tipo = document.getElementById("tipo");
            tipo.innerHTML = "";

            const opciones = {
                perro: ["Pastor Alemán", "Bulldog", "Labrador"],
                gato: ["Casa", "Campo", "Tejado"],
                vaca: ["Granja", "Campo", "Establo"],
                dinosaurio: ["Jurásico", "Cretácico", "Triásico"],
                cucu: ["Planeado", "Corto", "Alto"]
            };

            opciones[animal].forEach(op => {
                const option = document.createElement("option");
                option.value = op;
                option.text = op;
                tipo.add(option);
            });
        }
    </script>

</head>

<body>

    <div class="box">
        <h2>Seleccione un animal</h2>

        <form method="post">

            <div class="grupo">
                <strong>Animal:</strong><br>
                <label><input type="radio" name="animal" value="perro" onclick="actualizarOpciones()" required> Perro</label><br>
                <label><input type="radio" name="animal" value="gato" onclick="actualizarOpciones()"> Gato</label><br>
                <label><input type="radio" name="animal" value="vaca" onclick="actualizarOpciones()"> Vaca</label><br>
                <label><input type="radio" name="animal" value="dinosaurio" onclick="actualizarOpciones()"> Dinosaurio</label><br>
                <label><input type="radio" name="animal" value="cucu" onclick="actualizarOpciones()"> Cucu (Ave)</label>
            </div>

            <div class="grupo">
                <label>Tipo:</label>
                <select name="tipo" id="tipo" required></select>
            </div>

            <div class="grupo">
                <strong>Estado:</strong><br>
                <label><input type="checkbox" name="estado"> Vivo</label>
            </div>

            <button type="submit">Hablar</button>
        </form>

        <?php if ($resultado): ?>
            <div class="resultado">
                <?= $resultado ?><br>
                <?= $labelTipo ?>: <?= $tipoSeleccionado ?><br>
                Estado: <?= $estadoTexto ?><br><br>

                <?php if ($estado): ?>
                    <audio id="sonidoAnimal" controls>
                        <source src="<?= $sonido ?>" type="audio/mpeg">
                    </audio>

                    <script>
                        window.addEventListener("load", function() {
                            const audio = document.getElementById("sonidoAnimal");
                            if (audio) {
                                audio.play(); // se reproduce UNA sola vez
                            }
                        });
                    </script>
                <?php else: ?>
                    <em>El animal está muerto, no emite sonido.</em>
                <?php endif; ?>

            </div>
        <?php endif; ?>

    </div>

</body>

</html>