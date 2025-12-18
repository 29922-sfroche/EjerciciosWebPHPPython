from abstracta.animal import Animal

class Vaca(Animal):

    def __init__(self, tipo, estado, color_pelaje):
        super().__init__(tipo, estado)
        self.color_pelaje = color_pelaje

    def hablar(self):
        return "Muuuu"
