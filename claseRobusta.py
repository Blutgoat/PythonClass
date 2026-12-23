#Si queremos robustcer una clase agregando tuplas y diccionarios usamos primero
# args para tuplsa de tipo variable y luego kwars para diccionarios
print("*** Sistema de Registro de datos de una persona ***")
print("___________________________________________________\n")

class Persona:
    # Objetos de la clase Persona
    def __init__(self, nombre, apellido, edad, *valores, **frutas ):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.valores = valores
        self.frutas = frutas

    # Método para mostrar los datos de la persona
    def mostrar_datos(self):
        print(f"Datos persona: {self.nombre} {self.apellido} {self.edad} {self.valores} {self.frutas}")

persona1 = Persona('Sophia', 'Galivis', 2, '622399390', '612270506', 'Sergio', 'Carla', p='Pera', m='Manzana')
persona1.mostrar_datos()


persona2 = Persona('Sergio', 'Galvis', 30)
persona2.mostrar_datos()
