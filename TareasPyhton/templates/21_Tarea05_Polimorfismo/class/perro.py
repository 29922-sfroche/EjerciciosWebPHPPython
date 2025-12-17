from abstractas.animal import Animal


class Perro(Animal):
    def habla(self) -> str:
        return "El perro dice: Guau!" if self.vivo else "El perro esta muerto, no emite sonido."
