#Descuento por la compra de 10 o mas productos
#preguntar cuantos productos ha comprado hoy y si tiene membresia
#en caso de ser positivo ambas respuestas entonces aplicar descuento VIP

requisito_productos = 10

cantidad_productos = int(input('Cuantos productos ha comprado hoy: '))
tiene_membresia = input('Tiene usted memebresia de la tienda: ')

descuento = (cantidad_productos >= requisito_productos 
             and tiene_membresia.strip().lower() == 'si')

    
print(f'Tienes Acceso al descuento VIP: {descuento}')