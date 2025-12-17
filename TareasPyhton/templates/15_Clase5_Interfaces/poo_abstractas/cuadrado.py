from .figura_abc import Figura

class Cuadrado(Figura):

    def __init__(self, tipo, l1):
        super().__init__(tipo)
        self.__lado = float(l1)

    def area(self):
        self._area = self.__lado ** 2

    def perimetro(self):
        self._perimetro = self.__lado * 4
