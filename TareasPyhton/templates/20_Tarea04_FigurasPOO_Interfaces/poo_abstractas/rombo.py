from .figura_abc import Figura
import math

class Rombo(Figura):

    def __init__(self, tipo, l1, l2, l3):
        super().__init__(tipo)
        self.__a = float(l1)
        self.__b = float(l2)
        self.__c = float(l3)

    def area(self):
        p = (self.__a + self.__b + self.__c) / 2
        try:
            area_triangulo = math.sqrt(
                p * (p - self.__a) *
                (p - self.__b) *
                (p - self.__c)
            )
        except ValueError:
            area_triangulo = 0.0

        self._area = area_triangulo * 2

    def perimetro(self):
        self._perimetro = self.__a * 4
