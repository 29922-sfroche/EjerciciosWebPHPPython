from abc import ABC
from .interfaz_figura import InterfazFigura

class Figura(InterfazFigura, ABC):
    """
    Clase abstracta que IMPLEMENTA la interfaz
    y centraliza atributos comunes
    """

    def __init__(self, tipo):
        self._tipo = tipo
        self._area = 0.0
        self._perimetro = 0.0

    def get_tipo(self):
        return self._tipo

    def get_area(self):
        return self._area

    def get_perimetro(self):
        return self._perimetro
