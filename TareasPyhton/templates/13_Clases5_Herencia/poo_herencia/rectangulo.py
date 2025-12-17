# HerenciaPOO/poo_herencia/rectangulo.py

from .figura import Figura

class Rectangulo(Figura):
    """Clase derivada Rectangulo."""
    
    def __init__(self, tipo, l1, l2):
        super().__init__(tipo)
        self.__lado1 = l1
        self.__lado2 = l2
        
    def area(self):
        """Calcula el área: lado1 * lado2."""
        self._area = self.__lado1 * self.__lado2
        
    def perimetro(self):
        """Calcula el perímetro: (l1*2) + (l2*2)."""
        self._perimetro = (self.__lado1 * 2) + (self.__lado2 * 2)

    def get_output(self):
        """Simula la función Imprimir() de PHP."""
        output = super().get_output()
        output.insert(1, f"LADO 1 = {self.__lado1}")
        output.insert(2, f"LADO 2 = {self.__lado2}")
        return output