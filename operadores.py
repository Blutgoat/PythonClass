#Esta es un ejercicio basico de operaciones algebraicas sencillas

print("A continuacion ingrese dos numeros:")


variable1 = int(input("Primer numero: "))
variable2 = int(input("Primer numero: "))

print("Estos son los resultados:")

suma = variable1 + variable2
print("El resultado de la suma", suma)

resta = variable1 - variable2
print("El resultado de la resta", resta)

multiplicacion = variable1 * variable2
print("El resultado de la multiplicacion", multiplicacion)

division = variable1 / variable2
print("El resultado de la division", division)

modulo = variable1 % variable2
print("El resultado de la modulo", modulo)

exponente = variable1 ** variable2
print("El resultado de la exponente", exponente)

# esta es la manera basica para sumar en una funcion

# def sumar(a =0, b =0) con valores iniciales 0
def sumar(a, b):  
    return a + b

resultado = sumar(5, 3)
print(f"Resultado suma: {resultado}")

# esta es la forma simplificada

print(f"Resultado suma: {sumar(5, 3)}")
# En el ejemplo de arriba
# mandamos a llamar la funcion sumar dentro del mismo print
# ahorramos la creacion de una variable extra

a = int(input('Ingrese el primer Numero: '))
b = int(input('Ingrese el segundo Numero: '))

suma = a + b

print(f'El resultado de la suma {a} + {b} es: {suma}')

# Asignacion multiple de valores

x, y, z, = 20, 'hola', 19.5
print(f'Los valores de las variables multiples son: {x,y,z} o x= {x} y= {y} z= {z}') #vemos dos formas de imprimir las variables mult

#Sintaxis de asigancion encadenada
numero = int(input('Ingrese un numero cualquiera: '))
a = b = c = numero
print(f'Variable a = {a}, b = {b}, c = {c}')

#invertir valores
a = int(input('Vamos a invertir los valores, diga el primero numero: '))
b = int(input('Vamos a invertir los valores, diga el segundo numero: '))
a, b = b, a
print(f'Variable a = {a}, b = {b}')

#Necesito dos valores y un solo ingreso
nombre, apellido = input('Ingrese su Nombre completo separados por una coma: ').split(',')
#usamos split para separar los valores y que se guarden en variables independientes
print(f'Tu nombre completo es: {nombre} y tu apellido es: {apellido.strip()}') 


#valores de operacion compuesto
#operadores compuesto de suma

a, b = 10, 15
print(f'Valor inicial de a: {a} y de b: {b}')

a += b #seria igual a = a + b
print(f'El valor con la operacion compuesta de a += b es: {a}')

#operadores compuesto de resta
a, b = 10, 15
print(f'Valor inicial de a: {a} y de b: {b}')

a -= b #seria igual a = a - b
print(f'El valor con la operacion compuesta de a -= b es: {a}')

#operadores compuesto de multiplicacion
a, b = 10, 15
print(f'Valor inicial de a: {a} y de b: {b}')

a *= b #seria igual a = a * b
print(f'El valor con la operacion compuesta de a *= b es: {a}')

#operadores compuesto de division
a, b = 10, 15
print(f'Valor inicial de a: {a} y de b: {b}')

a /= b #seria igual a = a / b
print(f'El valor con la operacion compuesta de a /= b es: {a}')

#Operadore NOT
print('*** Operador not ***')

condicion1 = True
resultado = not condicion1
print(f'Operador not sobre {condicion1}: {resultado}')

# Revisar si una variable es cadena vacia
nombre = ''
es_cadena_vacia = not nombre
print(f'\nLa variable NO tiene ningún valor? {es_cadena_vacia}')

# Revisar si una variable no tiene ningún valor asignado
variable = None
es_variable_sin_valor = not variable
print(f'\nLa variable NO tiene ningún valor asignado? {es_variable_sin_valor}')

#Operador OR
print('*** Operador lógico or ***')
condicion1 = True
condicion2 = True
# El operador or regresa True si cualquiera de los operandos es True
resultado = condicion1 or condicion2
print(f'Resultado {condicion1} or {condicion2} es: {resultado}')