#Crear un programa que genere un email con los siguientes datos
#Nombre, Empresa, Dominio

cliente = []
nombre = ()
empresa = ()
dominio = ()

    
nombre_cliente = input('Nombre: ')  
empresa = input('Empresa: ')
dominio = input('Dominio: ')

nombre_cliente = nombre_cliente.strip()
cliente.append(nombre_cliente)

nombre_usuario = nombre_cliente
nombre_usuario = nombre_usuario.replace(' ', '.').lower()
cliente.append(nombre_usuario)

dominio = dominio.replace(' ', '').lower()
cliente.append(dominio)

nombre_empresa = empresa.strip()
cliente.append(nombre_empresa)

nombre_empresa = nombre_empresa.replace(' ', '').lower() 
dominio_usuario = f'@{nombre_empresa}{dominio}'
cliente.append(dominio_usuario)

email = f'{nombre_usuario}{dominio_usuario}'
cliente.append(email)

    
print('\n*** Generador de Email ***')

print(f'Nombre: {cliente[0]}')
print(f'Nombre Usuario: {cliente[1]}')
print(f'\nNombre empresa: {cliente[2]}')
print(f'Extension del dominio: {cliente[3]}')
print(f'Dominio del email personalizado: {cliente[4]}')
print(f'Corre electronico Corporativo: {cliente[5]}')

print(f'\nDatos en la cadena: {cliente}')


