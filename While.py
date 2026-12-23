#este es el codigo para iterar un contador e imprimirlo en pantalla
contador = 0

while contador < 50:
    print(contador)
    contador = contador + 1
else:
    print("Iterraciones terminadas")
    print("Contador ha llegado al limite")
    print(contador)


#Este es un contador simplificado hecho con un rango de fin
print(f'Ciclo for 1')
for i in range(0,51):
    if i != 0:
        print(f'iteracion numero {i}')
        
##Este es un contador simplificado hecho con un rango de inicio y fin

print(f'Ciclo for 2')
for i in range(1,51):
    print(f'iteracion numero {i}')

#Este ciclo repite la condicion mientnras sea verdadera
#Solo activar en caso de querer ver el resultado
#Esto es un bucle sin fin
"""
 condicion = True
while condicion:
    print("Ejecutando ciclo While")

else:
    print("Fin del ciclo")   
"""

