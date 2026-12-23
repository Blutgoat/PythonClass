#Aca vemos como definir un un inicio, un rango y un incremento
#Recordar que el valor del rango siempre debe ser +1
#Si tu rango es de 10 entonces se debe colocar 11

# Iterar un rango de 1 a 10 e imprmir divisibles por 3
print(f"Primera iteracion")

for i in range(11):
    if i % 3 == 0:
        print(i)

# Crear un rango de numeros de 2 a 6 e imprimirlos
print(f"Segunda iteracion")

for i in range(7):
    if i % 2 == 0 and i != 0:
        print(i)

rango = range(2, 7)
for i in rango:
    print(i)

# Crear un rango de 3 a 10 pero incremento de 2 en 2 en lugar de 1
print(f"Tercera iteracion")
rango = range(3, 11, 2)
for i in rango:
    print(i)


#Imprimir los numeros dentro de un rango
#El rango se definer dentro de la clase range
#En este caso solo se imprimen los valores pares dentro de un rango

for i in range(6):
    if i % 2 == 0:
        print("Valor: ", i)

for i in range(6):
    if i % 2 != 0:
        continue
    print("Valor: ", i)
    