#sistema de ingreso de datos de una persona a una clase con objetos
print("\n*** Sistema de Registro de datos de DOS personas ***")
print("___________________________________________________\n")

persona = []
for data in range(8):
    data = input(f'Ingrese un dato de la persona: ')
    persona.append(data)

class Persona:
    # Método constructor de la clase
    def __init__(self, nombre, apellidoPaterno, apellidoMaterno, edad, nacionalidad, genero, madre, padre):
        self.nombre = nombre
        self.apellidoPaterno = apellidoPaterno
        self.apellidoMaterno = apellidoMaterno
        self.edad = edad
        self.nacionalidad = nacionalidad
        self.genero = genero
        self.madre = madre
        self.padre = padre

    # Método para mostrar los datos de la persona
    def mostrar_datos(self):
        print(f"Nombre: {self.nombre}, Apellido Paterno: {self.apellidoPaterno}, Apellido Materno: {self.apellidoMaterno}, Edad: {self.edad}, Nacionalidad: {self.nacionalidad}, Genero: {self.genero}, Madre: {self.madre}, Padre: {self.padre}")

persona1 = Persona(persona[0], persona[1], persona[2], persona[3], persona[4], persona[5], persona[6], persona[7])

persona1.mostrar_datos()
