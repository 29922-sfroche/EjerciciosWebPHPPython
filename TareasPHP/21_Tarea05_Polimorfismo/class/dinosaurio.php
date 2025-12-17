<?php

require_once __DIR__ . '/../abstractas/animal.php';

class Dinosaurio extends Animal {

    private $era;

    public function __construct($tipo, $era, $estado) {
        parent::__construct($tipo, $estado);
        $this->era = $era;
    }

    public function habla() {
        echo "El dinosaurio ruge: ROOOAR<br>";
    }
}
