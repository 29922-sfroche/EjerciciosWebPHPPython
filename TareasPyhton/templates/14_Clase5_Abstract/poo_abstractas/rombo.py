# AbstractasPOO/poo_abstractas/rombo.py

from .figura_abc import Figura
import math

class Rombo(Figura):
    
    def __init__(self, tipo, l1, l2, l3):
        super().__init__(tipo)
        self.__lado1 = float(l1) # Lado para perímetro y Lado A del triángulo
        self.__lado2 = float(l2) # Lado B del triángulo
        self.__lado3 = float(l3) # Lado C del triángulo

    def area(self):
        # Área calculada como 2 triángulos iguales (Herón * 2)
        p = (self.__lado1 + self.__lado2 + self.__lado3) / 2
        
        try:
            area_triangulo = math.sqrt(
                p * (p - self.__lado1) * (p - self.__lado2) * (p - self.__lado3)
            )
        except ValueError:
            area_triangulo = 0.0

        self._area = area_triangulo * 2

    def perimetro(self):
        # El perímetro es el lado del rombo (lado1) * 4
        self._perimetro = self.__lado1 * 4

    def get_area(self):
        return self._area
        
    def get_perimetro(self):
        return self._perimetro
        
    def get_tipo(self):
        return self._tipo