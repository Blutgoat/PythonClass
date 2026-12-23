#listas en python con varios elementos se inicia con []

nombres = ['Juan', 'Carla', 'Ricardo', 'Maria']
print(nombres)
print(nombres[1])

#Acceder de forma inversa
print(nombres[-1])

#Preguntar el largo de una lista
print(len(nombres))

#Agregar un elemento
nombres.append('Lorenzo')
print(nombres)
print(len(nombres))

#Insertar un elemento en un indice
nombres.insert(1, 'Octavio')
print(nombres)
print(len(nombres))

#Remover un elemento
nombres.remove('Octavio')
print(nombres)
print(len(nombres))

#Remover el ultimo valor agregado
nombres.pop()
print(nombres)
print(len(nombres))

#Eliminar un indice especifico
del nombres[0]
print(nombres)
print(len(nombres))

#Limpiar todos los elementos de la lista
nombres.clear()
print(nombres)
print(len(nombres))


#Borrar la lista por completo
del nombres
#no se puede imprimir porque da error ya que la variable
#se ha eliminado

#Vuelvo a declarar la variable
nombres = ['Juan', 'Carla', 'Ricardo', 'Maria']

#Imprimir un rango de la lista
print(nombres[0:2])

#Ir del inicio de la lista al indice (sin incluirlo)
print(nombres[ :3])

#Desde el indice indicado hasta el final
print(nombres[1: ])

#Cambiar un valor
nombres[3] = 'Ivone'
print(nombres)
print(len(nombres))

#Iterar una lista
for nombre in nombres:
    print(nombre)
else:
    print("No hay mas nombres en la lista")

