#fuera de rango con el operador NOT

edad = int(input('Indique su edad: '))

dentro_rango = 18 <= edad <= 30
print(f'La edad {edad} esta dentro del rango {dentro_rango} ')

rango_invertido = not(edad >= 18 and edad <=30)
print(f'La edad {edad} esta dentro del rango {rango_invertido} ')
