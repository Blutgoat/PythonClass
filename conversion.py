numero = '10'
numero2 = 20
numero3 = 30.4

print(type(numero))
print(type(numero2))
print(type(numero3))

print(type(int(numero)))
print(type(int(numero2)))
print(type(int(numero3)))

numero = int(input('ingrese numero'))  #convierte numero float en int
numero2 = float(input('ingrese numero'))  #convierte numero int en float
numero3 = str(input('ingrese numero'))  #convierte numero en cadena de texto