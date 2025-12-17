<?php

require_once __DIR__ . '/../abstractas/animal.php';

class Cucu extends Animal {

    private $tipoVuelo;

    public function __construct($tipo, $tipoVuelo, $estado) {
        parent::__construct($tipo, $estado);
        $this->tipoVuelo = $tipoVuelo;
    }

    public function habla() {
        echo "El cucú canta: Cucu cucú<br>";
    }
}
