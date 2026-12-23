from clasesYObjetos import Persona

print("*** Sistema de Registro de datos de una persona ***")
print("___________________________________________________\n")

persona = []
for data in range(8):
    if data == 0:
        data = input('Nombre: ')
        persona.append(data)
    elif data == 1:
        data = input('Primer Apellido: ')
        persona.append(data)
    elif data == 2:
        data = input('Segundo Apellido: ')
        persona.append(data)
    elif data == 3:
        data = int(input('Edad: '))
        persona.append(data)
    elif data == 4:
        data = input('Nacionalidad: ')
        persona.append(data)
    elif data == 5:
        data = input('Genero: ')
        persona.append(data)
    elif data == 6:
        data = input('Madre: ')
        persona.append(data)
    elif data == 7:
        data = input('Padre: ')
        persona.append(data)
    else:
        break
    
persona1 = Persona(persona[0], persona[1], persona[2], persona[3], persona[4], persona[5], persona[6], persona[7])
persona1.mostrar_datos()