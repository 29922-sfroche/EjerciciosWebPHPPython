<?php

require_once __DIR__ . '/../abstractas/animal.php';

class Gato extends Animal {

    private $habitat;

    public function __construct($tipo, $habitat, $estado) {
        parent::__construct($tipo, $estado);
        $this->habitat = $habitat;
    }

    public function habla() {
        echo "El gato maulla: Miau<br>";
    }
}
