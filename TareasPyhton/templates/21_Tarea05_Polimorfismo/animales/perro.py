from abstracta.animal import Animal

class Perro(Animal):

    def __init__(self, tipo, estado, raza):
        super().__init__(tipo, estado)
        self.raza = raza

    def hablar(self):
        return "Guau Guau"
