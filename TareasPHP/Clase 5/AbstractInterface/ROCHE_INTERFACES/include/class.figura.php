<?php
abstract class figura
{
	private $tipo;
	private $a; //area
	private $p; //perimetro

	// CONSTRUCTOR
	public function __construct($tipo)
	{
		$this->tipo = $tipo;
	}
	public static function get_form()
	{
		$html = '
			<form name="figuras" method="POST" action="" id="FRMform" >
			<table border=0 align="center">
				<tr>
					<th colspan="2">INGRESO DATOS DELA FIGURA</th>
				</tr>
				<tr>
					<td>Tipo: </td>
					<td>
						<select name="tipo" OnChange=habilitar(document.figuras);>
							<option value="sel">Seleccione...</option>
							<option value="cuadrado">Cuadrado</option>
							<option value="rectangulo">Rectángulo</option>
							<option value="triangulo">Triángulo</option>
							<option value="rombo">Rombo</option>
							<option value="pentagono">Pentágono</option>
						</select>
					</td>
				</tr>
				<tr>
					<td id="t1">Lado 1:</td>
					<td><input type="text" name="lado_1" id="lado_1" size="4" disabled></td>
				</tr>
				<tr>
					<td id="t2">Lado 2:</td>
					<td><input type="text" name="lado_2" id="lado_2" size="4" disabled></td>
				</tr>
				<tr>
					<td id="t3">Lado 3:</td>
					<td><input type="text" name="lado_3" id="lado_3" size="4" disabled></td>
				</tr>


							
				<tr>
					<th colspan="2"><input type="submit" name="calcular" value="Calcular"></th>
				</tr>
			</table>
			</form>';
		return $html;
	}

	// METODOS IMPLEMENTADOS
	public function GetArea()
	{
		return $this->a;
	}

	public function GetPerimetro()
	{
		return $this->p;
	}

	public function GetTipo()
	{
		return $this->tipo;
	}

	//SETTERS
	public function setTipo($tipo)
	{
		$this->tipo = $tipo;
	}

	public function setArea($a)
	{
		$this->a = $a;
	}
	public function SetPerimetro($p)
	{
		$this->p = $p;
	}




	// METODOS ABSTRACTOS	
	public abstract function CalcularPerimetro();
	public abstract function CalcularArea();
}
