<?php
class triangulo extends figura{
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
        $this->perimetro();
        $sp = $this->p / 2;
        $this->a = sqrt($sp * ($sp - $this->lado1) * ($sp - $this->lado2) * ($sp - $this->lado3));
    }

    public function perimetro(){
        $this->p = $this->lado1 + $this->lado2 + $this->lado3;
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
