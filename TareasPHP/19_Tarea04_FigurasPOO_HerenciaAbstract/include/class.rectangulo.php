<?php
class rectangulo extends figura{
    private $lado1;
    private $lado2;

    function __construct($tipo,$l1,$l2){
        $this->tipo = $tipo;
        $this->lado1 = $l1;
        $this->lado2 = $l2;
    }

    public function area(){
        $this->a = ($this->lado1 * $this->lado2);
    }

    public function perimetro(){
        $this->p = ($this->lado1 * 2) + ($this->lado2 * 2);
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
