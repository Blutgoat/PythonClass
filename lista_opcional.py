#Esta es la manera mas basica de hacer una lista con opciones

numero = int(input("Proporciona un numero: "))

numeroTexto = ''

if numero == 1:
    numeroTexto = 'Numero uno'

elif numero == 2:
    numeroTexto = 'Numero dos'

elif numero == 3:
    numeroTexto = 'Numero tres'

else:
    numeroTexto = 'Valor fuera de rango'

print("Numero proporcionado es: ", numeroTexto)