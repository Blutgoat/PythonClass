# Generacion ticet de venta con sus impuestos 

p_leche = float(input('Ingrese precio de Leche: '))
p_pan = float(input('Ingrese precio de Pan: '))
p_lechuga = float(input('Ingrese precio de Lechuga: '))
p_platanos = float(input('Ingrese precio de Platanos: '))
descuento_porcentaje = int(input('Desea aplicar algun descuento: '))

#Sin impuestos
subtotal = p_leche + p_pan + p_lechuga + p_platanos

#Descuento extra
descuento_extra = (subtotal * descuento_porcentaje) / 100

subtotal_descuento_extra = subtotal - descuento_extra

#con impuestos del 19%
impuesto = subtotal_descuento_extra * 0.19

#calculo total de la compra
total = subtotal_descuento_extra + impuesto


print(f'''
Subtotal: {subtotal:.2f}€
Descuento Exta de: {descuento_extra:.2f}€
Apliaccion de descuento extra: {subtotal_descuento_extra:.2f}€
Impuesto (19%): {impuesto:.2f}€
Costo total de la compra: {total:.2f}€
''')