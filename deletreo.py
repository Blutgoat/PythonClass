#Este for deletrea las letras en una palabra predefinida

cadena = 'hola'

for letra in cadena:
    print(letra)
else:
    print("fin del ciclo for")
    
#Este for deletrea las letras en una palabra solicitada
nombre = str(input("Ingrese su nombre completo"))

for letra in nombre:
    print(letra)
else:
    print("fin del ciclo for")
    
#Algoritmo para encontrar una letra y saber cuantas hay en una palabra
#Palabra pre definida

a = 0
for letra in 'holanda':
    if letra == 'a':
        print("La letra encontrada", letra)
        a = a + 1
else:
    print("fin del ciclo for")

print("total letra", letra, "encontrada", a)

#Algoritmo para encontrar una letra y saber cuantas hay en una palabra
#se puede ingresar la palabra

palabra = str(input("Ingrese palabra"))
a = 0 #Esta es una banderilla

for letra in palabra:
    if letra == 'a':
        print("La letra encontrada", letra)
        a = a + 1
else:
    print("fin del ciclo for")

print("total letra", letra, "encontrada", a)