from herenciaColor import Color
from herenciaGeometrica import FiguraGeometrica

class Rectangulo(FiguraGeometrica, Color):
    def __init__(self, color: str, ancho = 0, alto = 0):
        FiguraGeometrica.__init__(self, ancho, alto)
        Color.__init__(self, color)
        
    def __str__(self):
        return f'{FiguraGeometrica.__str__(self)} y {Color.__str__(self)}'
        
    def areaRec(self):
        return self.ancho * self.alto

if __name__ == '__main__':
    print(f'Creacion Objeto Rectangulo'.center(50, '-'))
    rectangulo1 = Rectangulo(2, 5, 'rojo')
    
    print(FiguraGeometrica)
        
    