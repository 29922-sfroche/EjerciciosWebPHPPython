<?php

require_once __DIR__ . '/../interface/parlanchin.php';

abstract class Animal implements Parlachin {

    protected $tipo;
    protected $estado;

    public function __construct($tipo, $estado) {
        $this->tipo = $tipo;
        $this->estado = $estado;
    }

    public function estadoAnimal($info) {
        echo "Estado del animal: $info<br>";
    }

    abstract public function habla();
}
