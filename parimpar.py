#Este es el algoritmo base para saber si un numero es PAR o IMPAR
#Si el residuo de una division es 0 entonces es PAR
#Si el residuo de una division es diferente a 0 entonces es IMPAR

a = int(input("Escribe un valor numero: "))

if a % 2 == 0:
    print(f"El valor de {a} es par")
elif a % 2 != 0:
    print(f"El valor de {a} es impar")
else:
    print(F'Has ingresado un numero erroneo')