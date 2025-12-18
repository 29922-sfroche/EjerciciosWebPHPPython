from abstracta.animal import Animal

class Cucu(Animal):

    def __init__(self, tipo, estado, tipo_canto):
        super().__init__(tipo, estado)
        self.tipo_canto = tipo_canto

    def hablar(self):
        return "Cucu Cucu"
