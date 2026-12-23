import random
from collections import Counter

# Generar una lista de 999 números aleatorios entre 1 y 100
numeros = [random.randint(0, 999) for _ in range(999)]

# Contar la frecuencia de cada número
conteo = Counter(numeros)

# Ordenar los números por frecuencia en orden descendente
ordenado = sorted(conteo.items(), key=lambda x: x[1], reverse=True)

# Imprimir los resultados
print("Número | Frecuencia")
print("-------------------")
for numero, frecuencia in ordenado:
    print(f"{numero:^6} | {frecuencia:^9}")