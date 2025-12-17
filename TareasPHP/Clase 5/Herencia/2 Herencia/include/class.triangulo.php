<?php

   class triangulo extends figura{
	  private $lado1;
	  private $lado2;
	  private $lado3;

		function __construct($tipo,$l1,$l2,$l3){
			parent::__construct($tipo);
			//$this->tipo=$tipo;
			$this->lado1=$l1;
			$this->lado2=$l2;
			$this->lado3=$l3;
		}
		
		public function Imprimir(){
			echo "TIPO =" . $this->GetTipo() . "<br>";  // dato miembro protegido
			//echo "TIPO =" . $this->tipo . "<br>";  // dato miembro protegido
		    echo "LADO 1 =" . $this->lado1 . "<br>";
			echo "LADO 2 =" . $this->lado2 . "<br>";
			echo "LADO 3 =" . $this->lado3 . "<br>";
		    echo "AREA =" . $this->a . "<br>";	
		    echo "PERIMETRO =" . $this->p . "<br>";	
		}
		
		public function area(){
			$this->perimetro();
		    $sp =$this->p/2;
		    $this->a = sqrt($sp*($sp - $this->lado1)*($sp - $this->lado2)*($sp - $this->lado3));
	    }
	    
	    
	   /* public function area($perimetro){
			$sp =$perimetro/2;
		    $this->a = sqrt($sp*($sp - $this->lado1)*($sp - $this->lado2)*($sp - $this->lado3));
	    } */
	    
	    public function perimetro(){
			$this->p= ($this->lado1 + $this->lado2 + $this->lado3);
	    }
   }
?>

