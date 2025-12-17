from .figura_abc import Figura

class Rectangulo(Figura):

    def __init__(self, tipo, l1, l2):
        super().__init__(tipo)
        self.__base = float(l1)
        self.__altura = float(l2)

    def area(self):
        self._area = self.__base * self.__altura

    def perimetro(self):
        self._perimetro = (2 * self.__base) + (2 * self.__altura)
