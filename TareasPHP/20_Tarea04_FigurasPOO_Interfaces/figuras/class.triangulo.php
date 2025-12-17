<?php
class triangulo extends figura implements formulas {
    private $lado1;
    private $lado2;
    private $lado3;

    function __construct($l1, $l2, $l3) {
        parent::__construct("triangulo");
        $this->lado1 = $l1;
        $this->lado2 = $l2;
        $this->lado3 = $l3;
    }

    public function CalcularPerimetro() {
        return ($this->lado1 + $this->lado2 + $this->lado3);
    }

    public function CalcularArea() {
        // Fórmula de Herón
        $p = $this->CalcularPerimetro();
        $sp = $p / 2;
        return sqrt($sp * ($sp - $this->lado1) * ($sp - $this->lado2) * ($sp - $this->lado3));
    }

    public function area() {
        echo "El área del " . $this->GetTipo() . " es: " . $this->CalcularArea();
    }

    public function perimetro() {
        echo "El perímetro del " . $this->GetTipo() . " es: " . $this->CalcularPerimetro();
    }
}
?>
