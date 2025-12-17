# AbstractasPOO/poo_abstractas/pentagono.py

from .figura_abc import Figura
import math

class Pentagono(Figura):
    
    def __init__(self, tipo, l1, l2, l3):
        super().__init__(tipo)
        
        # L1 es Lado del cuadrado y Lado A del triángulo
        self.__lado_cuadrado = float(l1)
        self.__lado_a = float(l1) 
        self.__lado_b = float(l2) # Lado B del triángulo
        self.__lado_c = float(l3) # Lado C del triángulo

    def area(self):
        # Área del cuadrado
        area_cuadrado = self.__lado_cuadrado * self.__lado_cuadrado
        
        # Área triángulo (Herón)
        p_triangulo = self.__lado_a + self.__lado_b + self.__lado_c
        s = p_triangulo / 2 
        
        try:
            area_triangulo = math.sqrt(
                s * (s - self.__lado_a) * (s - self.__lado_b) * (s - self.__lado_c)
            )
        except ValueError:
            area_triangulo = 0.0

        self._area = area_cuadrado + area_triangulo

    def perimetro(self):
        # Perímetro = 3 lados del cuadrado + 2 lados del triángulo
        perimetro_cuadrado = 3 * self.__lado_cuadrado
        perimetro_triangulo = self.__lado_b + self.__lado_c
        
        self._perimetro = perimetro_cuadrado + perimetro_triangulo

    def get_area(self):
        return self._area
        
    def get_perimetro(self):
        return self._perimetro
        
    def get_tipo(self):
        return self._tipo