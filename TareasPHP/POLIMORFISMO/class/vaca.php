<?php

require_once __DIR__ . '/../abstractas/animal.php';

class Vaca extends Animal {

    private $entorno;

    public function __construct($tipo, $entorno, $estado) {
        parent::__construct($tipo, $estado);
        $this->entorno = $entorno;
    }

    public function habla() {
        echo "La vaca dice: Muuu<br>";
    }
}
