from abc import ABC, abstractmethod
from interface.parlanchin import Parlanchin

class Animal(Parlanchin, ABC):

    def __init__(self, tipo, estado):
        self.tipo = tipo
        self.estado = estado

    @abstractmethod
    def habla(self):
        pass
