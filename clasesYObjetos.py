#sistema de ingreso de datos de una persona a una clase con objetos
print("*** Sistema de Registro de datos de una persona ***")
print("___________________________________________________\n")

persona = []
for data in range(8):
    if data == 0:
        data = input('Primer Nombre: ')
        persona.append(data)
    elif data == 1:
        data = input('Primer Apellido: ')
        persona.append(data)
    elif data == 2:
        data = input('Segundo Apellido: ')
        persona.append(data)
    elif data == 3:
        data = int(input('Edad: '))
        persona.append(data)
    elif data == 4:
        data = input('Nacionalidad: ')
        persona.append(data)
    elif data == 5:
        data = input('Genero: ')
        persona.append(data)
    elif data == 6:
        data = input('Madre: ')
        persona.append(data)
    elif data == 7:
        data = input('Padre: ')
        persona.append(data)
    else:
        break
        
class Persona:
    # Objetos de la clase Persona
    def __init__(self, nombre, apellidoPaterno, apellidoMaterno, edad, nacionalidad, genero, madre, padre):
        self._nombre = nombre
        self._apellidoPaterno = apellidoPaterno
        self._apellidoMaterno = apellidoMaterno
        self._edad = edad
        self._nacionalidad = nacionalidad
        self._genero = genero
        self._madre = madre
        self._padre = padre
        
    #get
    @property
    def nombre(self):
        return self._nombre
    @property
    def apellidoPaterno(self):
        return self._apellidoPaterno
    @property
    def apellidoMaterno(self):
        return self._apellidoMaterno
    @property
    def edad(self):
        return self._edad
    @property
    def nacionalidad(self):
        return self._nacionalidad
    @property
    def genero(self):
        return self._genero
    @property
    def madre(self):
        return self._madre
    @property
    def padre(self):
        return self._padre
    
    #set
    @nombre.setter
    def nombre(self, nombre):
        self._nombre = nombre
    @apellidoPaterno.setter
    def apellidoPaterno(self, apellidoPaterno):
        self._apellidoPaterno = apellidoPaterno
    @apellidoMaterno.setter
    def apellidoMaterno(self, apellidoMaterno):
        self._apellidoMaterno = apellidoMaterno
    @genero.setter
    def genero(self, genero):
        self._genero = genero
    @madre.setter
    def madre(self, madre):
        self._madre = madre
    @padre.setter
    def padre(self, padre):
        self._padre = padre

    # Método para mostrar los datos de la persona
    def mostrar_datos(self):
        print(f"""Nombre: {self.nombre}, Apellido Paterno: {self.apellidoPaterno}, 
              Apellido Materno: {self.apellidoMaterno}, Edad: {self.edad}, Nacionalidad: {self.nacionalidad}, 
              Genero: {self.genero}, Madre: {self.madre}, Padre: {self.padre}""")

if __name__ == '__main__':
    persona1 = Persona(persona[0], persona[1], persona[2], persona[3], persona[4], persona[5], persona[6], persona[7])
    persona1.mostrar_datos()

    print("\nRegistro completado exitosamente.")
    print("___________________________________\n")

    print("Algunos datos extra de informacion: ")
    print(f"Longitud de los datos ingresados: {len(persona)}\n Tipo {type(persona)}")
    print(f"Tambien puedo seleccionar un dato en especifico: {persona1.edad} años de edad tiene {persona1.nombre} ")
    print("___________________________________________________\n")
    print("Otra forma mas sencilla seria la siguiente: ")
    print(persona1.nombre)
    print(persona1.edad)


    #podemos modificar datos directamente desde el objeto
    persona1.edad = 3
    print(f"Ahora {persona1.nombre} tiene {persona1.edad} años de edad")
    
    print(__name__)
