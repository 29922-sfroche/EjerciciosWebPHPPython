# HerenciaPOO/poo_herencia/figura.py

class Figura:
    """Clase base para figuras geométricas."""
    
    def __init__(self, dato=None):
        # Miembros privados (simulados con __)
        self.__tipo = dato
        # Miembros protegidos (simulados con _) para herencia
        self._area = 0.0
        self._perimetro = 0.0

    def get_tipo(self):
        """Método público GetTipo() de PHP."""
        return self.__tipo
    
    # Métodos a ser sobrescritos por las clases hijas
    def area(self):
        raise NotImplementedError("El método 'area' debe ser implementado en la clase derivada.")

    def perimetro(self):
        raise NotImplementedError("El método 'perimetro' debe ser implementado en la clase derivada.")
    
    def get_output(self):
        # Esta función simulará el formato de salida Imprimir() para la clase base.
        output = [
            f"TIPO = {self.get_tipo()}",
            f"AREA = {self._area:.2f}",
            f"PERIMETRO = {int(self._perimetro)}"
        ]
        return output