<?php
class rectangulo extends figura implements formulas{
	private $lado1;
	private $lado2;
	
	function __construct($l1,$l2){
		//$this->tipo = "rectangulo";
		parent::__construct("rectangulo");
		$this->lado1=$l1;
		$this->lado2=$l2;
	}

	public function CalcularPerimetro(){
		return(($this->lado1 * 2) + ($this->lado2 *2));
		
	}

	public function CalcularArea(){

		return($this->lado1 * $this->lado2);

	}

	public function area(){
		echo "El área del " . $this->GetTipo() . " es: " . $this->CalcularArea();
	}

	public function perimetro(){
		echo "El perímetro del " . $this->GetTipo() . " es: " . $this->CalcularPerimetro();
	}
}
?>
