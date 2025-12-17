# HerenciaPOO/poo_herencia/triangulo.py

from .figura import Figura
import math

class Triangulo(Figura):
    """Clase derivada Triangulo."""
    
    def __init__(self, tipo, l1, l2, l3):
        super().__init__(tipo)
        self.__lado1 = l1
        self.__lado2 = l2
        self.__lado3 = l3
        
    def perimetro(self):
        """Calcula el perímetro: l1 + l2 + l3."""
        self._perimetro = self.__lado1 + self.__lado2 + self.__lado3

    def area(self):
        """Calcula el área (Fórmula de Herón)."""
        self.perimetro() # Llama a perimetro antes de area, como en PHP
        sp = self._perimetro / 2
        
        try:
            self._area = math.sqrt(sp * (sp - self.__lado1) * (sp - self.__lado2) * (sp - self.__lado3))
        except ValueError:
            self._area = 0.0 

    def get_output(self):
        """Simula la función Imprimir() de PHP."""
        output = super().get_output()
        output.insert(1, f"LADO 1 = {self.__lado1}")
        output.insert(2, f"LADO 2 = {self.__lado2}")
        output.insert(3, f"LADO 3 = {self.__lado3}")
        return output