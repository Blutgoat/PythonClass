#Programa que evalua y califica con una letra la calificacion de un alumno

califiacion = (float(input(f'Indique su califiacion')))

if califiacion >= 9 and califiacion <= 10 :
    print(f'A')
elif califiacion >=8 and califiacion < 9 :
    print(f'B')
elif califiacion >=7 and califiacion < 8 :
    print(f'C')
elif califiacion >=6 and califiacion < 7 :
    print(f'D')
elif califiacion >=0 and califiacion < 6 :
    print(f'F')
     
#ahora de la forma simplificada

califiacion = (float(input(f'Indique su califiacion')))


if 9 <= califiacion <=10:
    print(f'A')
elif 8 <= califiacion <9:
    print(f'B')
elif 7 <= califiacion <8:
    print(f'C')
elif 6 <= califiacion <7:
    print(f'D')
elif 0 <= califiacion <6:
    print(f'F')