<?php
	class figura{
		private $lado1;
		private $lado2;
		private $lado3;
		private $tipo;
		private $a; //area
		private $p; //perimetro
		
		function __construct($tipo,$l1,$l2=NULL,$l3=NULL){
			$this->lado1=$l1;
			$this->lado2=$l2;
			$this->lado3=$l3;
			$this->tipo=$tipo;
		}

	
	/* 	function __construct($l1){
			$this->lado1=null;
			$this->lado2=null;
			$this->lado3=null;
			$this->tipo=null;
		} */
		
		public function area(){
			switch($this->tipo){
				case "cuadrado": $this->a = $this->lado1 * $this->lado1;break;
				case "rectangulo": $this->a =$this->lado1 * $this->lado2;break;
				case "triangulo": 
								  $this->perimetro();
								  $sp =$this->p/2;
								  $this->a = sqrt($sp*($sp - $this->lado1)*($sp - $this->lado2)*($sp - $this->lado3));break;
			}
			
		}
		
		public function perimetro(){
			switch($this->tipo){
				case "cuadrado": $this->p =$this->lado1 * 4; break;
				case "rectangulo": $this->p = ($this->lado1 * 2) + ($this->lado2 * 2);break;
				case "triangulo": $this->p = ($this->lado1 + $this->lado2 + $this->lado3);break;

			}
		}
		
		public function GetArea(){
			return $this->a;
		}	
		
		
		public function GetPerimetro(){
			return $this->p;
		}	
	}
?>
