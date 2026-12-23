#La tupla es inmutable no se puede modificar y se inician con ()

frutas = ('Naranjas', 'Platanos', 'Guayabas')
print(frutas)

#Saber el largo de una tupla
print(len(frutas))

#Acceder a un indice de la tupla
print(frutas[0])

#Navegacion inversa
print(frutas[-1])

#Rango de valores en la tupla
print(frutas[0:1])

#Cuando solo hay un elemento en la tupla lleva una coma
#frutas = ('Naranjas',)

for fruta in frutas:
    print(fruta)

#Imrpimir con for en la misma linea
for fruta in frutas:
    print(fruta, end=' ')

#Para modificar una tupla se debe convertir en lista
#Aqui en ejemplo
frutaLista = list(frutas)

frutaLista[0] = 'Pera'

frutas = tuple(frutaLista)
print("\n", frutas, end=' ')


#Eliminar la tupla por completo
del frutas
