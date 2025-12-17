<?php
abstract class figura{
    protected $tipo;
    protected $a; //area
    protected $p; //perimetro

    public static function get_form(){

        // Recuperar selección si existe
        $tipoSel = isset($_GET['tipo']) ? $_GET['tipo'] : 'cuadrado';

        $html = '
        <script>
        function habilitar(FRMform) {

            var input1 = FRMform.l1;
            var input2 = FRMform.l2;
            var input3 = FRMform.l3;

            var t1 = document.getElementById("t1");
            var t2 = document.getElementById("t2");
            var t3 = document.getElementById("t3");

            var TipoFigura = FRMform.tipo.value;

            // CUADRADO
            if (TipoFigura === "cuadrado") {
                input1.disabled = false;
                input2.disabled = true;
                input3.disabled = true;

                input2.value = "";
                input3.value = "";

                t1.innerHTML = "Lado del cuadrado:";
                t2.innerHTML = "No aplica:";
                t3.innerHTML = "No aplica:";
            }

            // RECTÁNGULO
            else if (TipoFigura === "rectangulo") {
                input1.disabled = false;
                input2.disabled = false;
                input3.disabled = true;

                input3.value = "";

                t1.innerHTML = "Base del rectángulo:";
                t2.innerHTML = "Altura del rectángulo:";
                t3.innerHTML = "No aplica:";
            }

            // TRIÁNGULO
            else if (TipoFigura === "triangulo") {
                input1.disabled = false;
                input2.disabled = false;
                input3.disabled = false;

                t1.innerHTML = "Lado A :";
                t2.innerHTML = "Lado B :";
                t3.innerHTML = "Lado C :";
            }

            // ROMBO (unión de 2 triángulos)
            else if (TipoFigura === "rombo") {
                input1.disabled = false;
                input2.disabled = false;
                input3.disabled = false;

                t1.innerHTML = "Lado A:";
                t2.innerHTML = "Lado B:";
                t3.innerHTML = "Lado C:";
            }

            // PENTÁGONO (cuadrado + triángulo)
            else if (TipoFigura === "pentagono") {
                input1.disabled = false;
                input2.disabled = false;
                input3.disabled = false;

                t1.innerHTML = "Lado del cuadrado (Lado 1):";
                t2.innerHTML = "Triángulo - (Lado 2):";
                t3.innerHTML = "Triángulo - (Lado 4):";
            }
        }
        </script>

        <form name="figuras" method="POST" action="">
        <table border=1 align="center">
            <tr>
                <th colspan="2">INGRESO DATOS DE LA FIGURA</th>
            </tr>

            <tr>
                <td>Tipo: </td>
                <td>
                    <select name="tipo" onchange="habilitar(document.figuras);">
                        <option value="cuadrado"   '.($tipoSel=="cuadrado"?"selected":"").'>Cuadrado</option>
                        <option value="rectangulo" '.($tipoSel=="rectangulo"?"selected":"").'>Rectángulo</option>
                        <option value="triangulo"  '.($tipoSel=="triangulo"?"selected":"").'>Triángulo</option>
                        <option value="rombo"      '.($tipoSel=="rombo"?"selected":"").'>Rombo</option>
                        <option value="pentagono"  '.($tipoSel=="pentagono"?"selected":"").'>Pentágono</option>
                    </select>
                </td>
            </tr>

            <tr>
                <td id="t1">Lado 1:</td>
                <td><input type="number" name="l1" size="4"></td>
            </tr>

            <tr>
                <td id="t2">Lado 2:</td>
                <td><input type="number" name="l2" size="4"></td>
            </tr>

            <tr>
                <td id="t3">Lado 3:</td>
                <td><input type="number" name="l3" size="4"></td>
            </tr>

            <tr>
                <th colspan="2"><input type="submit" name="calcular" value="Calcular Formulas"></th>
            </tr>
        </table>
        </form>

        <script>
            // MUY IMPORTANTE: ejecutar al cargar la página
            window.onload = function(){
                habilitar(document.figuras);
            };
        </script>
        ';

        return $html;
    }

    public abstract function GetArea();
    public abstract function GetPerimetro();
    public abstract function GetTipo();
}
?>
