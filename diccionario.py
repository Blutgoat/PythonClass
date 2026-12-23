#diccionario  (key, value)

diccionario = {
    'IDE': 'Integrated Development Environment',
    'OOP':'Object Oriented Programming',
    'DBMS': 'Database Management System'
}
print(diccionario)
print(len(diccionario))

#Acceder unicamente con llave (Key)
print(diccionario['IDE'])

#Recuperar un documento
print(diccionario.get('OOP'))

#modificar un elemento
diccionario['IDE'] = 'integrated development environment'
print(diccionario)

#recorrer elementos del diccionario tal cual estan en la sintaxis
#del mismo diccionario
for termino in diccionario:
    print(termino)

#Imprimir terminos de forma mas limpia
#imrpimir el termino y valor con funcion items
for termino, valor in diccionario.items():
    print(termino, valor)

#funcion Keys imprime solo las llaves
for termino in diccionario.keys():
    print(termino)

#funcion value imprime solo el valor de la llave
for termino in diccionario.values():
    print(termino)

#Comprobar existencia
print('IDE' in diccionario)
print('IDe' in diccionario)

#agregar elemento
diccionario['PK'] = 'Primary Key'
print(diccionario)
print(len(diccionario))

#remover elemento funcion pop
diccionario.pop('DBMS')
print(diccionario)

#Limpiar diccionario
diccionario.clear()
print(diccionario)

#del
del diccionario