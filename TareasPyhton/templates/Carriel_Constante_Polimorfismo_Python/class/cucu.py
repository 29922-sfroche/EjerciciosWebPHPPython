from abstractas.animal import Animal


class Cucu(Animal):
    def habla(self) -> str:
        return "El cucu canta: cucu!" if self.vivo else "El cucu esta muerto, no emite sonido."
