<?php

   class rectangulo extends figura{
	  private $lado1;
	  private $lado2;

		function __construct($tipo,$l1,$l2){
			parent::__construct($tipo);
			//$this->tipo=$tipo;
			$this->lado1=$l1;
			$this->lado2=$l2;
		}
		
		public function Imprimir(){
		    echo "TIPO =" . $this->GetTipo() . "<br>";  // dato miembro protegido
			//echo "TIPO =" . $this->tipo . "<br>";  // dato miembro protegido
		    echo "LADO 1 =" . $this->lado1 . "<br>";
			echo "LADO 2 =" . $this->lado2 . "<br>";
		    echo "AREA =" . $this->a . "<br>";	
		    echo "PERIMETRO =" . $this->p . "<br>";	
		}
		
		public function area(){
			$this->a=$this->lado1 * $this->lado2;
	    }
	    
	    public function perimetro(){
			$this->p= ($this->lado1 * 2) + ($this->lado2 * 2);
	    }
   }
?>

