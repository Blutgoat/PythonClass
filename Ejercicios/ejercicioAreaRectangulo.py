class AreaRectangulo:
    
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    
    def resultado(self):
        print(f"El area del Rectangulo es: \n{self.base * self.altura}")
        
area1 = AreaRectangulo(8,10)
area1.resultado()


print("*** PROGRAMA PARA CALCULAR EL AREA DE UN RECTANGULO ***")


class AreaRectangulo:
    
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    
    def resultado(self):
        return self.base * self.altura


base = float(input("Indique la base del Rectangulo: "))
altura = float(input("Indique la Altura del Rectangulo: "))

area1 = AreaRectangulo(base,altura)
print(f"El resultado es: {area1.resultado()}")