
<?php
	class Pais extends Nacion{
		
		private $ciudades;      // LA MATRIZ
        private $Numcuidades;   // Numero MAXIMO de Ciudades que tiene cualquier provincia
       
	        
    // CONSTRUCTOR
	function __construct($NomPais,$data){
		parent::__construct($NomPais,count($data));
		$tope=count($data);
		$this->ciudades = $data;
		
	}

	// IMPLEMENTAR METODOS	
     
	  
	  public function GetNumCuidades(){
		    return $this->Numcuidades;
	  } 
	    
	 
	  public function GetCiudades(){
		 foreach($this->ciudades as $pais => $data){
		    return $data;
		 }
	  } 
	 
	
	 
	// METODO PARA CALCULAR EL MAXCOLUM
	public function CalcularMaxColum($cara){
	   $maxColum=0;
		foreach($cara as $prov=>$arreglo) {
				// $numProv = count($data[$prov]);
				$tam=count($cara[$prov]);
				// echo "TAM: " . $tam. "<br>";
				$maxColum=($maxColum >= $tam) ? $maxColum : $tam;
		}	
	    
	    //echo "MAXCOLUM: " . $maxColum. "<br>";
		$this->Numcuidades=$maxColum;
	    
	} 
	 
	 
	 //Override
	 public function ImprimirNacion(){
		 //PRIMERA CARA 
		    
			foreach($this->ciudades as $pais => $data){
					
				/*
					echo "<pre>";
						print_r($data);
					echo "</pre>";  
				*/
				
			// ALGORITMO PARA LA CABECERA				   
			$html='
				<table border=1 alingn="center">
				<tr>';
				
				//CALCULO EL MAXIMO DE LAS COLUMAS DE LA MATRIZ
				$this->CalcularMaxColum($data);
								
				$tam = count($data);
				//echo "NUMERO DE FILAS: " . $tam. "<br>";
				
				// TITULO DE LA TABLA
				$html.=' <tr>  
						 <th colspan=" ' . $tam . '" bgcolor="#EC7063"> ' . $this->GetNombPais() . ' </th>
						 </tr>';
						 
				// IMPRIMIR LA CABECERA
				 foreach($data as $prov=>$arreglo){
					 $html.="<th> $prov </th>"; 
				 }
			  // ALGORITMO PARA IMPRIMIR LA TABLA EN HTML 
				for($f=0;$f < $this->GetNumCuidades(); $f++){   // $max para recorrer hacia abajo
					$html.='<tr>';
					 foreach($data as $c){
					 /*
						echo "<pre>";
							print_r($c);
						echo "</pre>";  
                     */
						$html.=( isset($c[$f]) ) ? '<td bgcolor="#D6FAF2">' . $c[$f] . '</td>' : '<td bgcolor="#D6DEFA">&nbsp;</td>';					
					 }
					$html.='</tr>';
				}	
			}	
				$html .= "</tr>";
				$html .= "</table>"; 
				$html .= "<br> <br>";
			  
				echo $html;
			 }
		 
	     
	    
	}
?>
