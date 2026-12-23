#ENCAPSULAMIENTO
# self.nombre es accesible
# self._nombre son atributos no accesibles fuera de la clase
# self.__nombre no permite la modificacion fuera de la clase


mascota = []
for data in range(3):
    
    if data == 0:
        data = input(f'Ingrese el Nombre de su mascota: ')
        mascota.append(data)
    elif data == 1:
        data = input(f'Ingrese Edad de su mascota: ')
        mascota.append(data)
    elif data == 2:
        data = input(f'Ingrese la Raza de su mascota: ')
        mascota.append(data)
    else:
        break

class Mascota:
    # Objetos de la clase Animal
    def __init__(self, nombre, edad, raza):
        self.nombre = nombre
        self._edad = edad
        self.__raza = raza
    
    
    def nombre(self):
        return self._edad

    # Método para mostrar los datos de la persona
    def mostrar_datos(self):
        print(f'Mi nombre es {self.nombre} soy un {self.raza} y tengo {self.edad}')

animal1 = Mascota(mascota[0], mascota[1], mascota[2])
animal1.mostrar_datos()  