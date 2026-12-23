cadena1 = 'Hola'
cadena2 = 'Mundo'

concatenacion = cadena1 + cadena2
print(concatenacion)

#(metodo join)
concatenacion = ''.join([cadena1, ' ', cadena2])
print(concatenacion)


#Otro tipo para concatenar cadenas

nombre = 'juan'
edad = '30'

#f-string
mensaje = f'Hola, me llamo {nombre} y tengo {edad} años.'
print(mensaje)

#metodo format
mensaje = 'Hola, me llamo {} y tengo {} años'.format(nombre, edad)