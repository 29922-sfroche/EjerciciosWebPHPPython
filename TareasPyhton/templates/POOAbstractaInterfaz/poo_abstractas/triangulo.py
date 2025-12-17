from .figura_abc import Figura
import math

class Triangulo(Figura):

    def __init__(self, tipo, l1, l2, l3):
        super().__init__(tipo)
        self.__a = float(l1)
        self.__b = float(l2)
        self.__c = float(l3)

    def perimetro(self):
        self._perimetro = self.__a + self.__b + self.__c

    def area(self):
        self.perimetro()
        s = self._perimetro / 2
        try:
            self._area = math.sqrt(
                s * (s - self.__a) *
                (s - self.__b) *
                (s - self.__c)
            )
        except ValueError:
            self._area = 0.0
