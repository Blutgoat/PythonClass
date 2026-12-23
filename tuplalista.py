#Dada la siguiente tupla
#crear una lista que solo incluya los numeros menores a 5

tupla = (13, 1, 8, 3, 2, 5, 8)
#definimos lista
lista = []
#filtrado de elementos menores a 5 a la tupla
for elemento in tupla:
    if elemento < 5:
        lista.append(elemento)
#imprimimos la lista
print(lista)
