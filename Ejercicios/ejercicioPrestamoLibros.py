distancia = 3

user_distance = int(input('Distancia de la Biblioteca: '))
credencial = input('Tiene usted credencial:  ')

prestamo = (user_distance <= distancia 
             or credencial.strip().lower() == 'si')

    
print(f'Tienes Acceso al descuento VIP: {prestamo}')