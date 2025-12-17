<?php
class rombo extends figura implements formulas {

    private $lado; // lado del rombo
    private $t1;   // triangulo 1
    private $t2;   // triangulo 2

    function __construct($l1, $l2, $l3) {
        parent::__construct("rombo");

        $this->lado = $l1;  // lado del rombo

        // rombo formado por dos triángulos
        $this->t1 = new triangulo($l1, $l2, $l3);
        $this->t2 = new triangulo($l1, $l2, $l3);
    }

    public function CalcularArea() {
        return $this->t1->CalcularArea() + $this->t2->CalcularArea();
    }

    public function CalcularPerimetro() {
        return 4 * $this->lado;
    }

    public function area() {
        echo "El área del rombo es: " . $this->CalcularArea();
    }

    public function perimetro() {
        echo "El perímetro del rombo es: " . $this->CalcularPerimetro();
    }
}
?>
