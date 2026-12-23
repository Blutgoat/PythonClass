cliente = []
room_type = False

cliente.append(input('Nombre del cliente: '))
cliente.append(input('Duracion Estancia: '))
cliente.append(input('Tarifa diaria:  '))

room_type = bool(input('Habitacion con vista al mar: '))

if room_type == True:
    cliente.append(True)
elif room_type == False:
    cliente.append(False)
else:
    print('El dato introducido es erroneo')
    
print('\n'*3)

print('*** SISTEMA DE RESERVA DEL HOTEL NH ***' )
print(f"Nombre del cliente: {cliente[0]} \nDuracion de la estancia: {cliente[1]} \nTarifa diaria: {cliente[2]} \nHabitacion con vista al mar: {cliente[3]}" + "\n"*2)

print(cliente)
