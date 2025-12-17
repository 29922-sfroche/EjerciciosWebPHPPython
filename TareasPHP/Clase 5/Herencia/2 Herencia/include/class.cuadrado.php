<?php

   class cuadrado extends figura{
	  private $lado;

		function __construct($l1=0,$tipo="cuadrado"){
			parent::__construct($tipo);
			//$this->tipo=$tipo;
			$this->lado=$l1;
		}
		
	/*	function __construct(){
			$this->tipo=NULL;
			$this->lado=0;
		} */
		
		public function Imprimir(){
		    echo "TIPO =" . $this->GetTipo() . "<br>";  // dato miembro privado
			//echo "TIPO =" . $this->tipo . "<br>";  // dato miembro protegido
		    echo "LADO =" . $this->lado . "<br>";
		    echo "AREA =" . $this->a . "<br>";	
		    echo "PERIMETRO =" . $this->p . "<br>";	
		}
		
		public function area(){
			$this->a = $this->lado * $this->lado;
	    }
	    
	    public function perimetro(){
			$this->p = $this->lado * 4;
	    }
   }
?>

