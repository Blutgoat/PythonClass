#El break para el ciclo cuando encuentra el valor que se busca
#Puede ser una letra, una cadena o un valor

for letra in 'elefante':
    if letra == 'f':
        print("La letra encontrada", letra)
        break
else:
    print("fin del ciclo for")

print(f'Letra {letra} encontrada')