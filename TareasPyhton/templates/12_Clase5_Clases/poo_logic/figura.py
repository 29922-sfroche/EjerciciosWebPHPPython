# POOClases/poo_logic/figura.py

import math

class Figura:
    """Clase para calcular el área y perímetro de figuras geométricas (Traducida de PHP)."""
    
    def __init__(self, tipo, l1, l2=None, l3=None):
        self.lado1 = l1
        self.lado2 = l2
        self.lado3 = l3
        self.tipo = tipo.lower()
        self._area = 0.0
        self._perimetro = 0.0
        
    def area(self):
        """Calcula el área de la figura según su tipo."""
        if self.tipo == "cuadrado":
            self._area = self.lado1 * self.lado1
        elif self.tipo == "rectangulo":
            self._area = self.lado1 * self.lado2
        elif self.tipo == "triangulo":
            # Fórmula de Herón:
            self.perimetro()
            sp = self._perimetro / 2  # Semiperímetro
            
            try:
                # La lógica de PHP usa sqrt(sp*(sp - l1)*(sp - l2)*(sp - l3))
                self._area = math.sqrt(sp * (sp - self.lado1) * (sp - self.lado2) * (sp - self.lado3))
            except ValueError:
                 # Evitar errores si los lados son inválidos para un triángulo
                self._area = 0.0 
        
    def perimetro(self):
        """Calcula el perímetro de la figura según su tipo."""
        if self.tipo == "cuadrado":
            self._perimetro = self.lado1 * 4
        elif self.tipo == "rectangulo":
            self._perimetro = (self.lado1 * 2) + (self.lado2 * 2)
        elif self.tipo == "triangulo":
            self._perimetro = (self.lado1 + self.lado2 + self.lado3) # Suma de lados
            
    # Getters
    def GetArea(self):
        return self._area
        
    def GetPerimetro(self):
        return self._perimetro