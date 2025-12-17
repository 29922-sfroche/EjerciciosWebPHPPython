# AbstractasPOO/poo_abstractas/rectangulo.py

from .figura_abc import Figura

class Rectangulo(Figura):
    
    def __init__(self, tipo, l1, l2):
        super().__init__(tipo)
        self.__lado1 = float(l1) # private $lado1
        self.__lado2 = float(l2) # private $lado2

    def area(self):
        self._area = (self.__lado1 * self.__lado2)

    def perimetro(self):
        self._perimetro = (self.__lado1 * 2) + (self.__lado2 * 2)

    def get_area(self):
        return self._area
        
    def get_perimetro(self):
        return self._perimetro
        
    def get_tipo(self):
        return self._tipo