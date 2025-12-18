from abstracta.animal import Animal

class Dinosaurio(Animal):

    def __init__(self, tipo, estado, era):
        super().__init__(tipo, estado)
        self.era = era

    def hablar(self):
        return "Roarrr"
