# es el codigo base para definir una funcion
def mi_funcion():
    print("Saludos desde mi funcion")

mi_funcion()

# los parametros son las variables dentro de la funcion
# los argumentos son el valor que enviamos a la funcion
# acontinuacion definimos los parametros
def mi_funcion(nombre, apellido):
    print("Saludos desde mi funcion")
    print(f"nombre: {nombre}, apellido {apellido}")

# acontinuacion definimos los argumentos 
mi_funcion("juan", "perez")
# pueden ser tipo String o tipo dato

# aca podemos ingresar varios argumentos
def mi_funcion(nombre, apellido):
    print(f"Saludos desde mi funcion {nombre} {apellido}")

mi_funcion("Carla", "Martinez")
mi_funcion("Felipe", "Roa")
mi_funcion("Zoraida", "Pinzon")

# funcion para sumar valores
def sumar(a, b):
    resultado = a + b
    print(f"El resultado de la suma es: {resultado}")
    
sumar(3, 5)
sumar(10, 20)
sumar(-3, 7)

# funcion para restar valores
def restar(a, b):
    resultado = a - b
    print(f"El resultado de la resta es: {resultado}")

restar(10, 5)
restar(20, 8)
restar(5, 15)

# funcion para multiplicar valores
def multiplicar(a, b):
    resultado = a * b
    print(f"El resultado de la multiplicacion es: {resultado}")
    
multiplicar(4, 5)
multiplicar(7, 3)
multiplicar(6, 6)

# llamar la funcion directamente en la impresion
def sumar(a, b):
    return a + b

print(f"El resultado de la suma es: {sumar(10, 2)}")

# funcion con valores por defecto
def sumar(a = 0, b = 0):
    return a + b   
print(f"El resultado de la suma es: {sumar()}")
print(f"El resultado de la suma es: {sumar(2,8)}")

# funcion con anotacion de tipos enteros (int)
def sumar(a = 0, b = 0) -> int:  #este es un indicio pero no es obligatorio ni lo convierte a int y es opcional
    return a + b
print(f"El resultado de la suma es: {sumar(5.5,5.5)}")

