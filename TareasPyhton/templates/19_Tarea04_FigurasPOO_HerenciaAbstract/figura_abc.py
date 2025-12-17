# AbstractasPOO/poo_abstractas/figura.py

from abc import ABC, abstractmethod

class Figura(ABC):
    def __init__(self, tipo, a=0, p=0):
        self._tipo = tipo
        self._a = a  # area
        self._p = p  # perimetro

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimetro(self):
        pass

    def get_tipo(self):
        return self._tipo

    def get_area(self):
        return self._a

    def get_perimetro(self):
        return self._p