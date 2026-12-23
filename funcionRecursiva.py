# funcion recursiva para calcular factorial
def factorial(numero):
    if numero == 1:
        return 1
    else:
        return numero * factorial(numero - 1)

print(f"El factorial de 5 es: {factorial(5)}")

# otra forma de usar la funcion recursiva definiendo el valor fuera del print para luego llamar la funcion e imprimirlo
def factorial(numero):
    if numero == 1:
        return 1
    else:
        return numero * factorial(numero - 1)

numero = 5
resultado = factorial(numero)
print(f"El factorial de {numero} es: {resultado}")