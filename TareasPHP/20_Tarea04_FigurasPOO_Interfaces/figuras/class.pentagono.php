<?php
class pentagono extends figura implements formulas {

    private $cuadrado;
    private $triangulo;

    function __construct($ladoCuadrado, $l1, $l2, $l3) {
        parent::__construct("pentagono");

        $this->cuadrado  = new cuadrado($ladoCuadrado);
        $this->triangulo = new triangulo($l1, $l2, $l3);
    }

    public function CalcularArea() {
        return $this->cuadrado->CalcularArea() + $this->triangulo->CalcularArea();
    }

    public function CalcularPerimetro() {
        return $this->cuadrado->CalcularPerimetro() + $this->triangulo->CalcularPerimetro();
    }

    public function area() {
        echo "El área del pentágono es: " . $this->CalcularArea();
    }

    public function perimetro() {
        echo "El perímetro del pentágono es: " . $this->CalcularPerimetro();
    }
}
?>
