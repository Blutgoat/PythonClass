class Sophia:
    
    def __init__(self, nombre: str, apellidos: str, edad = int):
        self._nombre = nombre if self._validarCadena(nombre) else 'dato invalido'
        self._apellidos = apellidos if self._validarCadena(apellidos) else 'dato invalido'
        self._edad = edad if self._validarNumero(edad) else 0
    
        self._mayoria = self._edad >= 18
    
    #Get
    @property
    def nombre(self) -> str:
        return self._nombre
    @property
    def apellidos(self) -> str:
        return self._apellidos
    @property
    def edad(self) -> int:
        return self._edad
    @property
    def mayoria(self) -> bool:
        return self._mayoria
    
    #Set
    @nombre.setter            
    def nombre(self, nombre: str):
        self._nombre = nombre
    @apellidos.setter
    def apellidos(self, apellidos: str):
        self._apellidos = apellidos
    @edad.setter
    def edad(self, edad: str):
        self._edad = edad
    @mayoria.setter
    def mayoria(self, mayoria: bool):
        self._mayoria = mayoria
        
    #str
    def __str__(self):
        return f'Datos ingresados: {self._nombre}, {self._apellidos}, {self._edad} mayoria de edad: {self._mayoria}'
    
    #Checks
    def _validarCadena(self, validar):
        return isinstance(validar, str)
    def _validarNumero(Self, validar):
        return isinstance(validar, int)

    
        


if __name__ == '__main__':
    Sophia1 = Sophia('Sophia', 'Galvis Martinez', 21)
    print(Sophia1)
    
    print(__name__)
