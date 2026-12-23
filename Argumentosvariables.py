#argumentos variables en python
#desconocemos el valor total de los argumentos a pasar
#vamos a iterar una cantidad desconocida

def listarNombres(*nombres): # al colocar *nombres es desconocido
    for nombre in nombres:   # al ser desconocido pasa a ser tupla
        print(f"Tu nombre es: {nombre}")
        
listarNombres('Juan','karla','Maria','Ernesto')

# comunmente los argumentos variables se escriben como *args

#funcion para sumar valores con args
def sumar_valores(*args):
    resultado = 0
    #iteramos cada elemento
    for valor in args:
        resultado += valor
    return resultado

print(sumar_valores(3, 5, 9))

#funcion para multiplicar valores con args
def multiplicar_valores(*numeros):
    resultado = 1
    for valor in numeros:
        resultado *= valor
    return resultado

print(multiplicar_valores(2, 2, 2, 3))

# argumentos variables con llave y valor **kwargs
# kwargs = key word arguments
def listarTerminos(**terminos):
    for llave, valor in terminos.items():
        print(f'{llave}: {valor}')
        
listarTerminos(IDE='Integrated Development Environment',OOP='Object Oriented Programming')
listarTerminos(DBMS='Database Management System')
#Imprimir llave y valor da como resultado en pantalla un mejor lexico

#ejemplo de argumentos variables con listas
def desplegarNombres(nombres):
    for nombre in nombres:
        print(f'Nombre: {nombre}')

nombres = ['Juan', 'Karla', 'Maria']
desplegarNombres(nombres)
