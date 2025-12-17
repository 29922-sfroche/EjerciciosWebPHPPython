<?php
	class figura{
		private $tipo;
		protected $a; //area
		protected $p; //perimetro
		
		function __construct($dato=NULL){
			$this->tipo=$dato;
			$this->a=0;
			$this->p=0;
		}

		public function GetTipo(){
			return $this->tipo;
		}


	}
?>
