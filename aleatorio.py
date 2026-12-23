#import random
from random import randint
#Se especifica un parametro entre (a,b)

numero_aleatorio = randint(1,50)
print(f'Numero aleatorio: {numero_aleatorio}')

#simular dado de 6 caras
dado = randint(1,6)
print(f'Resultado de lanzar el dado: {dado}')