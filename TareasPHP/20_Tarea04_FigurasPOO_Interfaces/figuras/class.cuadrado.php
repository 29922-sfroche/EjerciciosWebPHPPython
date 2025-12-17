<?php
class cuadrado extends figura implements formulas {
    private $lado1;

    function __construct($l1) {
        parent::__construct("cuadrado");
        $this->lado1 = $l1;
    }

    public function CalcularPerimetro() {
        return ($this->lado1 * 4);
    }

    public function CalcularArea() {
        return ($this->lado1 * $this->lado1);
    }

    public function area() {
        echo "El área del " . $this->GetTipo() . " es: " . $this->CalcularArea();
    }

    public function perimetro() {
        echo "El perímetro del " . $this->GetTipo() . " es: " . $this->CalcularPerimetro();
    }
}
?>
