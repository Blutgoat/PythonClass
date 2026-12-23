import random

triplex_numeros = []
contador = 0

while contador < 999:
    numero_aleatorio = int(random.randint(0,999))
    triplex_numeros.append(numero_aleatorio)
    
    print(numero_aleatorio)
    contador = contador + 1
    

print("Iterraciones terminadas")
print(contador)
print(len(triplex_numeros))


triplex_numeros.sort()
print(triplex_numeros)
    


    





