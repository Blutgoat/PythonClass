# Definición de una clase vacía llamada 'persona'
class persona:
    pass

print(type(persona))

#Definición de una clase con atributos y métodos
class Persona:
    # definimos método constructor de la clase
    def __init__(self, nombre, apellidoPaterno, apellidoMaterno, edad, nacionalidad, genero, madre, padre):
        self.nombre = nombre
        self.apellidoPaterno = apellidoPaterno
        self.apellidoMaterno = apellidoMaterno
        self.edad = edad
        self.nacionalidad = nacionalidad
        self.genero = genero
        self.madre = madre
        self.padre = padre

    # Definimos método para mostrar los datos de la persona
    def mostrar_datos(self):
        print(f"Nombre: {self.nombre}, Apellido Paterno: {self.apellidoPaterno}, Apellido Materno: {self.apellidoMaterno}, Edad: {self.edad}, Nacionalidad: {self.nacionalidad}, Genero: {self.genero}, Madre: {self.madre}, Padre: {self.padre}")

persona1 = Persona("Sophia", "Galvis", "Martinez", 2, "Colombia", "Femenino", "Carla Martinez", "Sergio Galvis") #definimos datos
persona1.mostrar_datos() #llamamos el metodo para mostrar los datos