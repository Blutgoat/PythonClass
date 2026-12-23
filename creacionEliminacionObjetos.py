from getSet import Mascota

print('Creacion de Objetos'.center(50,'-'))
mascota2 = Mascota('Balu', 3, 'ShiZu')
mascota2.mostrar_datos()

print('Eliminar Objetos'.center(30,'-'))
del mascota2

#!Este metodo se usa para liberar recursos
#Una ves declarado el Del en el Objeto padre
#Se van a eliminar de la memoria explicitamente
#Una ves sean utilizados




