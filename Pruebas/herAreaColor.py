from herenciaCuadrado import Cuadrado
from herenciaRectangulo import Rectangulo

print(f'Creacion Objeto Cuadrado'.center(50, '-'))
cuadrado1 = Cuadrado(color='Rojo', lado=5)
print(f'Area del Cauadrado: {cuadrado1.area()} y color {cuadrado1.color}')
print(cuadrado1)

print('\n')
print(f'Creacion Objeto Rectangulo'.center(50, '-'))
rectangulo1 = Rectangulo (color= 'azul', ancho= 8, alto=5)
print(f'Area del Rectangulo: {rectangulo1.areaRec()} y es de color {rectangulo1.color}')
print(rectangulo1)
