#Esta es la forma de agregar nuevos valores a una lista

lista = []

for i in range(5):
    nombre = input(f'ingrese un nombre: ')
    lista.append(nombre)

print(lista)

lista = []

#Lista ordenada
lista_ordenada = sorted(lista)
print(f'Esta es la lista ordenada de mayor a menor')
print(lista_ordenada)

    
    