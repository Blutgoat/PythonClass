print('\n*** AREA Y PERIMETRO DE UN RECTANGULO ***')

base = float(input('Ingrese el Base del rectangulo: '))
altura = float(input('Ingrese el Altura del rectangulo: '))

area = base * altura
perimetro = 2 * (base + altura)

print(f'\nEl area del Rectangulo es: {area:.2f} y su Perimetro es: {perimetro:.2f}')