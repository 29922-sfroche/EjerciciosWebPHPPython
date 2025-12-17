<?php
class rombo extends figura {

    private $lado1;
    private $lado2;
    private $lado3;

    function __construct($tipo, $l1, $l2, $l3){
        $this->tipo = $tipo;
        $this->lado1 = $l1;
        $this->lado2 = $l2;
        $this->lado3 = $l3;
    }

    public function area(){

        // Área de un triángulo usando fórmula de Herón
        $p = ($this->lado1 + $this->lado2 + $this->lado3) / 2;

        $areaTriangulo = sqrt(
            $p * ($p - $this->lado1) *
                 ($p - $this->lado2) *
                 ($p - $this->lado3)
        );

        // Rombo = 2 triángulos iguales
        $this->a = $areaTriangulo * 2;
    }

    public function perimetro(){

        // Todos los lados del rombo son iguales
        // Usamos lado1 como lado del rombo
        $this->p = $this->lado1 * 4;
    }

    public function GetArea(){ return $this->a; }
    public function GetPerimetro(){ return $this->p; }
    public function GetTipo(){ return $this->tipo; }
}
?>
