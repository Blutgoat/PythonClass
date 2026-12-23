# Generacion ticet de venta con sus impuestos 

p_leche = float(input('Ingrese precio de Leche: '))
p_pan = float(input('Ingrese precio de Pan: '))
p_lechuga = float(input('Ingrese precio de Lechuga: '))
p_platanos = float(input('Ingrese precio de Platanos: '))

#Sin impuestos
subtotal = p_leche + p_pan + p_lechuga + p_platanos

#con impuestos del 19%

impuesto = subtotal * 0.19

#calculo total de la compra
total = subtotal + impuesto

print(f'''
Subtotal: {subtotal:.2f}€
Impuesto (19%): {impuesto:.2f}€
Costo total de la compra: {total:.2f}€''')