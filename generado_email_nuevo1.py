nombre = input('Escribe tu nombre: ')
apellidos = input('Escribe tus apellidos: ')
empresa =  input('Escribe el nombre de la empresa: ')
dominio = '.com.mx'

nombre = nombre.strip().lower().replace(' ','.')
apellidos = apellidos.strip().lower().replace(' ','.')
empresa = empresa.strip().lower().replace(' ', '.')
nombre_nuevo = f'{nombre}.{apellidos}'
dominio_nuevo = f'@{empresa}{dominio}'
correo = f'{nombre_nuevo}{apellidos}{dominio_nuevo}'

print(f''' Hola 
    Tu nuevo correo es: 
    {correo}
'''
)