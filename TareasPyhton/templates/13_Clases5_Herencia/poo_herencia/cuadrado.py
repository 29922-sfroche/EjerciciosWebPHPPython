# HerenciaPOO/poo_herencia/cuadrado.py

from .figura import Figura # Importa la clase base

class Cuadrado(Figura):
    """Clase derivada Cuadrado."""
    
    def __init__(self, l1=0):
        # Llama al constructor de la clase padre (figura)
        super().__init__("cuadrado")
        
        # Miembro privado (simulado con __)
        self.__lado = l1
        
    def area(self):
        """Calcula el área: lado * lado."""
        self._area = self.__lado * self.__lado
        
    def perimetro(self):
        """Calcula el perímetro: lado * 4."""
        self._perimetro = self.__lado * 4

    def get_output(self):
        """Simula la función Imprimir() de PHP."""
        output = super().get_output() # Obtiene TIPO, AREA, PERIMETRO
        output.insert(1, f"LADO = {self.__lado}")
        return output