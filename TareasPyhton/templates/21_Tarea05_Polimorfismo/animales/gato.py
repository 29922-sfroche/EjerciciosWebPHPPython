from abstracta.animal import Animal

class Gato(Animal):

    def __init__(self, tipo, estado, habitat):
        super().__init__(tipo, estado)
        self.habitat = habitat

    def hablar(self):
        return "Miau Miau"
