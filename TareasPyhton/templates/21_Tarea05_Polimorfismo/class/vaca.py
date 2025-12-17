from abstractas.animal import Animal

class Vaca(Animal):

    def __init__(self, tipo, entorno, estado):
        super().__init__(tipo, estado)
        self.entorno = entorno

    def habla(self):
        return "La vaca dice: Muuu<br>"
