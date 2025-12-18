from interface.parlanchin import Parlanchin
from abc import ABC, abstractmethod

class Animal(Parlanchin, ABC):

    def __init__(self, tipo, estado):
        self.tipo = tipo
        self.estado = estado  

    def get_tipo(self):
        return self.tipo

    def get_estado(self):
        return self.estado

    def set_tipo(self, tipo):
        self.tipo = tipo

    def set_estado(self, estado):
        self.estado = estado

    @abstractmethod
    def hablar(self):
        pass
