from .figura_abc import Figura
import math

class Pentagono(Figura):

    def __init__(self, tipo, l1, l2, l3):
        super().__init__(tipo)
        self.__lado_cuadrado = float(l1)
        self.__lado_b = float(l2)
        self.__lado_c = float(l3)

    def area(self):
        area_cuadrado = self.__lado_cuadrado ** 2

        p = (self.__lado_cuadrado + self.__lado_b + self.__lado_c) / 2
        try:
            area_triangulo = math.sqrt(
                p * (p - self.__lado_cuadrado) *
                (p - self.__lado_b) *
                (p - self.__lado_c)
            )
        except ValueError:
            area_triangulo = 0.0

        self._area = area_cuadrado + area_triangulo

    def perimetro(self):
        self._perimetro = (3 * self.__lado_cuadrado) + self.__lado_b + self.__lado_c
