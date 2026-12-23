#Sistema bancario que pregunta a los clientes si desean salir del sistema
#Usar operador NOT para realizar logica inversa

print('*** SISTEMA BANCARIO ***')

print('Usted se encuetra dentro del Sistema del banco')
respuesta_cliente_txt = input(print('Desea mantener la sesion activa (Si/No): '))

respuesta_cliente = respuesta_cliente_txt.lower().strip() == 'si'

if not respuesta_cliente:
    print('Continuamos dentro del sistema')
else:
    print('Salimos de Sistema')

