<?php
class cuadrado extends figura{
    private $lado1;

    function __construct($tipo,$l1){
        $this->tipo = $tipo;
        $this->lado1 = $l1;
    }

    public function area(){
        $this->a = ($this->lado1 * $this->lado1);
    }

    public function perimetro(){
        $this->p = ($this->lado1 * 4);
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
