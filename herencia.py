class Persona(): #en blanco es clase Object (es clase padre)
    def __init__(self, nombre: str, edad: int):
        self._nombre = nombre
        self._edad = edad
        
    #Este metodo muestra la informacion de la clase cuando se imprime
    #con un print ejemplo print(persona1)
    
        
    @property
    def nombre(self) ->str:
        return self._nombre
    
    @property
    def edad(self) ->int:
        return self._edad
    
    @nombre.setter
    def nombre(self, nombre:str):
        if not nombre.strip():
            raise ValueError('El nombre no puede estar vacio')
        self._nombre = nombre
        
    @edad.setter
    def edad(self, edad:int):
        if edad <= 0:
            raise ValueError('La edad no puede estar vacia')
        self._edad = edad
    
    #Este metodo muestra la informacion de la clase cuando se imprime
    #con un print ejemplo print(persona1)
    def __str__(self):
        return f'Persona: [nombre: {self._nombre} edad: {self._edad} años]'
    
        
#Se pueden crear varias clases en un solo documento
#Se coloca el nombre de la clase padre donde se hereda
class Empleado(Persona):
    def __init__(self, nombre: str, edad: int, sueldo: int = 0):  
        super().__init__(nombre, edad)
        self._sueldo = sueldo
        
    def __str__(self):
        return f'{super().__str__()} Empleado: [Sueldo: {self._sueldo}]'
        
    @property
    def sueldo(self) -> int:
        return self._sueldo
    
    @sueldo.setter
    def sueldo(self, sueldo: int):
        if sueldo < 0:
            raise ValueError('El campo de sueldo no puede estar vacio')
        self._sueldo = sueldo
        

if __name__ == '__main__':
    empleado1 = Empleado('Sergio', 30, 5000)
    print(empleado1.nombre)
    print(empleado1.edad)
    print(empleado1.sueldo)
    
    print(__name__)
        