# AbstractasPOO/poo_abstractas/cuadrado.py

from .figura_abc import Figura

class Cuadrado(Figura):
    
    def __init__(self, tipo, l1):
        super().__init__(tipo)
        self.__lado1 = float(l1) # private $lado1

    def area(self):
        self._area = (self.__lado1 * self.__lado1)

    def perimetro(self):
        self._perimetro = (self.__lado1 * 4)

    def get_area(self):
        return self._area
        
    def get_perimetro(self):
        return self._perimetro
        
    def get_tipo(self):
        return self._tipo