#Un SET no mantiene un orden, no hay indice
#Puede ser un Set de objetos, un set de juegos, un set de discos etc...
#Se define con llaves {}

planetas = {'Marte', 'Jupiter', 'Venus'}
print(planetas)

#Conocer el largo del Set
print(len(planetas))

#Revisar elemento presente
print('Marte' in planetas)
print('Saturno' in planetas)

#Agregar un elemento al Set
planetas.add('Tierra')
print(planetas)

#no se pueden duplicar
planetas.add('Tierra')
print(planetas)

#remove
planetas.remove('Tierra')
print(planetas)

#discard
planetas.discard('Jupiter')
print(planetas)

#clear
planetas.clear()
print(planetas)

#del
del planetas
print(planetas)