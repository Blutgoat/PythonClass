#Convertir de Cadena a Numero
numero_cadena = '10'
print(f'Numero {numero_cadena} es de tipo {type(numero_cadena)}')
numero = int(numero_cadena)
print(f'Numero {numero_cadena} se convierte a tipo: {type(numero)}')
print('\n')

#Los numeros flotantes se toman como cadenas, es importante convertirlos
numero_cadena = '10.14'
print(f'Numero {numero_cadena} es de tipo {type(numero_cadena)}')
numero = float(numero_cadena)
print(f'Numero {numero_cadena} se convierte a tipo: {type(numero)}')
print('\n')

#de numero a cadena
numero_cadena = '25'
print(f'Numero {numero_cadena} es de tipo {type(numero_cadena)}')
numero = int(numero_cadena)
print(f'Numero {numero_cadena} se convierte a tipo: {type(numero)}')
print('\n')

#Convertir a booleano regresa falso o verdadero en los siguientes casos
#False = valor 0, cadena vacia o None
#True = si es distinto a los anteriores

numero_entero = 0
print(f'El dato: {numero_entero} es de tipo {type(numero_entero)}')
booleano = bool(numero_entero)
print(f'Booleano es: {booleano}')
print('\n')

numero_entero = 5
print(f'El dato: {numero_entero} es de tipo {type(numero_entero)}')
booleano = bool(numero_entero)
print(f'Booleano es: {booleano}')
print('\n')

numero_entero = 'Sergio'
print(f'El dato: {numero_entero} es de tipo {type(numero_entero)}')
booleano = bool(numero_entero)
print(f'Booleano es: {booleano}')
print('\n')

numero_entero = ''
print(f'El dato: {numero_entero} es de tipo {type(numero_entero)}')
booleano = bool(numero_entero)
print(f'Booleano es: {booleano}')
print('\n')

#para convertir en tipo booleano no se puede hacer de manera directa
#desde un input,  por lo cual hay que convertirlo aparte de otra forma
#agregando una logica

empleado = input('¿Es jefe de personal? responda Si o No: ')
empleado = empleado.lower() == 'si'
#aqui normalizamos todo a minusculas para evitar errores
#luego comparamos la cadena ingresada con la cadena 'si'
#si es la misma regresara true, de lo contrario dara false
print(f'Es jefe de personal: {empleado}')

