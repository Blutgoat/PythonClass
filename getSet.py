# Set = Para modificar los valores
# Get = Obtener atributos de nuestra clase


class Mascota:
    # Objetos de la clase Animal
    def __init__(self, nombre, edad, raza):
        self._nombre = nombre
        self._edad = edad
        self._raza = raza
    
    @property
    def nombre(self):   #asi se crea un metodo get
        return self._nombre
    
    @nombre.setter      #asi se crea un metodo set
    def nombre(self, nombre):
        self._nombre = nombre
        
    @property
    def edad(self):
        return self._edad
    
    @edad.setter
    def edad(self, edad):
        self._edad = edad
    
    @property
    def raza(self):
        return self._raza
    
    @raza.setter
    def raza(self, raza):
        self._raza = raza
        
    def __del__(self):
        print(f'Mascota: {self._nombre} {self._edad}')

    # Método para mostrar los datos de la persona
    def mostrar_datos(self):
        print(f'Mi nombre es {self.nombre} soy un {self.raza} y tengo {self.edad} años de edad')

#asi podemos hacer pruebas dentro del modulo
#sin ejecutar la prueba en un modulo hijo

if __name__ == '__main__':
    animal1 = Mascota('Pancho', 15, 'Borde Collie')
    animal1.mostrar_datos()

    animal1.nombre = 'Balu'
    animal1.edad = 50
    animal1.raza = 'Golden Retriver'

    animal1.mostrar_datos()

    print(__name__)