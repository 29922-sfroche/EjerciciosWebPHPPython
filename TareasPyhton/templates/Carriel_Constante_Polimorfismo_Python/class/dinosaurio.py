from abstractas.animal import Animal


class Dinosaurio(Animal):
    def habla(self) -> str:
        return "El dinosaurio ruge!" if self.vivo else "El dinosaurio esta muerto, no emite sonido."
