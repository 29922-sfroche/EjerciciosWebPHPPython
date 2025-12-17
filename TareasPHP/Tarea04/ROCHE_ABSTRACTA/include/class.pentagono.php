<?php
class pentagono extends figura {

    private $ladoCuadrado;
    private $ladoA; // este será igual que lado cuadrado
    private $ladoB;
    private $ladoC;

    // Ahora SOLO recibe 3 valores + tipo
    function __construct($tipo, $l1, $l2, $l3){
        $this->tipo = $tipo;

        // L1 = lado del cuadrado Y lado A del triángulo
        $this->ladoCuadrado = $l1;
        $this->ladoA = $l1;

        // L2 y L3 = lados restantes del triángulo
        $this->ladoB = $l2;
        $this->ladoC = $l3;
    }

    public function area(){

        // Área del cuadrado
        $areaCuadrado = $this->ladoCuadrado * $this->ladoCuadrado;

        // Área triángulo con fórmula de Herón
        $p = $this->ladoA + $this->ladoB + $this->ladoC;
        $s = $p / 2;

        $areaTriangulo = sqrt(
            $s * ($s - $this->ladoA) * ($s - $this->ladoB) * ($s - $this->ladoC)
        );

        // Área total = cuadrado + triángulo
        $this->a = $areaCuadrado + $areaTriangulo;
    }

    public function perimetro(){

        // El cuadrado tiene 4 lados, pero 1 lado se comparte con el triángulo → quedan 3
        $perimetroCuadrado = 3 * $this->ladoCuadrado;

        // El triángulo tiene 3 lados, pero 1 se comparte con el cuadrado → quedan 2
        $perimetroTriangulo = $this->ladoB + $this->ladoC;

        // Perímetro total del pentágono
        $this->p = $perimetroCuadrado + $perimetroTriangulo;
    }

    public function GetArea(){
        return $this->a;
    }

    public function GetPerimetro(){
        return $this->p;
    }

    public function GetTipo(){
        return $this->tipo;
    }
}
?>
