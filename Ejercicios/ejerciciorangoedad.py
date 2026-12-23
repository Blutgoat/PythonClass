#Valores dentro de un rango
#Este es otro algoritmo de como definir rangos, en este caso de edad

edadMinima = 18
edadMaxima = 30

edadUsuario = int(input("Indique su edad: "))
rango = (edadUsuario >= edadMinima) and (edadUsuario <= edadMaxima)

if rango == True:
    print("Usted esta dentro de rango")
elif rango == False:
    print("Usted esta fuera de rango")
else:
    print('El valor ingresado no es valido')


#Otra forma de escribir el codigo
edadadulto = 18
edadPersona = int(input("indique su edad: "))

if edadadulto <= edadPersona:
    print(f"Usted tiene {edadadulto} y es un adulto")
elif edadadulto >= edadPersona:
    print(f"Usted tiene {edadadulto}y no es menor de edad")
else:
    print('El valor ingresado no es valido')
    
    
#Codigo para saber si una persona es mayor de edad simplificado sin variante
edadPersona = int(input("indique su edad: "))

if edadPersona >= 18:
    print(f"Usted tiene {edadPersona} y es un adulto")
elif edadPersona <= 18:
    print(f"Usted tiene {edadPersona} y es menor de edad")
else:
    print('El valor ingresado no es valido')

