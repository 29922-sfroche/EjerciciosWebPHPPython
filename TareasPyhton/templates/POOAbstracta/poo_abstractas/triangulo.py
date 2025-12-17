# AbstractasPOO/poo_abstractas/triangulo.py

from .figura_abc import Figura
import math

class Triangulo(Figura):
    
    def __init__(self, tipo, l1, l2, l3):
        super().__init__(tipo)
        self.__lado1 = float(l1) # private $lado1
        self.__lado2 = float(l2) # private $lado2
        self.__lado3 = float(l3) # private $lado3

    def perimetro(self):
        self._perimetro = self.__lado1 + self.__lado2 + self.__lado3

    def area(self):
        # Fórmula de Herón
        self.perimetro() 
        sp = self._perimetro / 2
        
        try:
            self._area = math.sqrt(
                sp * (sp - self.__lado1) * (sp - self.__lado2) * (sp - self.__lado3)
            )
        except ValueError:
            self._area = 0.0

    def get_area(self):
        return self._area
        
    def get_perimetro(self):
        return self._perimetro
        
    def get_tipo(self):
        return self._tipo