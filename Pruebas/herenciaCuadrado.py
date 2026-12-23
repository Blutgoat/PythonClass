from herenciaColor import Color
from herenciaGeometrica import FiguraGeometrica

class Cuadrado(FiguraGeometrica, Color):
    def __init__(self, color: str, lado = 0):
        FiguraGeometrica.__init__(self, lado, lado)
        Color.__init__(self, color)
        
    def __str__(self):
        return f'{FiguraGeometrica.__str__(self)} y {Color.__str__(self)}'
        
    def area(self):
        return self.alto * self.ancho

