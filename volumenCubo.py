print("*** Programa que calcula el Volumen de un cubo ***")

class VolumenCubo:
    
    def __init__(self, alto, ancho, profundidad):
        self.alto = alto
        self.ancho = ancho
        self.profundidad = profundidad
        
    def resultado(self):
        print(f"El resultado del volumen del cubo es: {self.alto * self.ancho * self.profundidad}")

alto = float(input("Indique el Alto del cubo: "))
ancho = float(input("Indique el Ancho del cubo: "))
profundidad = float(input("Indique la Profundidad del cubo: "))

volumen = VolumenCubo(alto, ancho, profundidad)
volumen.resultado()

