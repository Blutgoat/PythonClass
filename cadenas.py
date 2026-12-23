#Metodos de cadenas

cadena1 = 'Hola mundo'
print(f'Cadena original: {cadena1}')
mayusculas = cadena1.upper()
print(f'Cadena en mayusculas: {mayusculas}')

#Tambien se puede convertir inmediatamente
print(f'Cadena en minusculas: {cadena1.lower()}')

cadena2 = ' Sergio Pinzon '
print(f'Cadena con espacios: {cadena2}')

#Eliminar espacios en Blanco al inicio y al final
print(f'Cadena sin espacios en blanco: {cadena2.strip()}')

#Largo de una cadena
print(f'Longitud de una cadena: {cadena1.__len__()}')
print(f'Longitud de la segunda cadena: {cadena2.__len__()}')

#SUBCADENAS
#Slicing es para extraer, buscar, remplazar subcadenas
#desde un indice de inicio y final sin incluirlo

cadena3 = 'Hola, mundo!'
subcadena_hola = cadena3[0:4]
print(subcadena_hola)
print(f'Subcadena de Hola: {cadena3[0:4]}')
print(f'Subcadena de Mundo: {cadena3[6:11]}')
      
#Buscar indice subcadena
cadena3 = 'Hola, mundo!'
cadena4 = 'Hola, mundo mundo mundo!'
indice = cadena3.find('mundo')
print(f'Indice de la subcadena mundo: {indice}')
print(f'Indice de la subcadena mundo: {cadena4.find('mundo')}')


#Remplazar una subcadena con metodo replace
cadena1 = 'Hola, mundo'
cadena2 = cadena1.replace('mundo','a todos')
print(F'Cadena original: {cadena1}\ncadena remplazada: {cadena2}')
print(f'Cadena original: {cadena1}\nCadena remplazada: {cadena1.replace('Hola','Adios')}')


#Extraer subcadenas de una cadena original con funcion split
#Se separa segun el elemento separados que usemos, en este caso una coma
datos = 'Juan 30 Mexico'
datos2 = 'Juan,30,Mexico'
lista = datos.split() #default separa elementos por espacio en blanco
print(lista)
print(datos2.split(',')) #separa por cada coma encontrada


#Multiplicacion en cadenas 
texto = 'Hola'
veces = 4
resultado = texto * veces

print(resultado)
print(f'Cadena multiplicada: {texto * veces}')


