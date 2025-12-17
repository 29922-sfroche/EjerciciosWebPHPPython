from abstractas.animal import Animal


class Gato(Animal):
    def habla(self) -> str:
        return "El gato dice: Miau!" if self.vivo else "El gato esta muerto, no emite sonido."
