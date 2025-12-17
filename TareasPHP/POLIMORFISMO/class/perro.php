<?php

require_once __DIR__ . '/../abstractas/animal.php';

class Perro extends Animal {

    private $raza;

    public function __construct($tipo, $raza, $estado) {
        parent::__construct($tipo, $estado);
        $this->raza = $raza;
    }

    public function habla() {
        echo "El perro ladra: Guau guau<br>";
    }
}
