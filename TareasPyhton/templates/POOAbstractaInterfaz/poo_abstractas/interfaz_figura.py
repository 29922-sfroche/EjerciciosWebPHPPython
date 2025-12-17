from abc import ABC, abstractmethod

class InterfazFigura(ABC):
    """
    Interfaz que define el contrato
    de todas las figuras geométricas
    """

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimetro(self):
        pass

    @abstractmethod
    def get_area(self):
        pass

    @abstractmethod
    def get_perimetro(self):
        pass

    @abstractmethod
    def get_tipo(self):
        pass
