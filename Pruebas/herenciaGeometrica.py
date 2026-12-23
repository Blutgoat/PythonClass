class FiguraGeometrica():
    def __init__(self, ancho: int=0, alto: int=0):
        self._ancho = ancho if self._caracterValidoRangoValido(ancho) else 'Valor fuera de rango'
        self._alto = alto if self._caracterValidoRangoValido(alto) else 'Valor fuera de rango'
                
    #__str__
    def __str__(self):
        return f'Figura Geometrica: [ancho: {self._ancho} alto: {self._alto}]'

    #get
    @property
    def ancho(self) -> int:
        return self._ancho
    @property
    def alto(self) -> int:
        return self._alto
    
    #set
    @ancho.setter
    def ancho(self, ancho: int):
        if self._caracterValidoRangoValido(ancho):
            self._ancho = ancho
        else:
            raise ValueError('Caracter invalido o Valor fuera de rango')
    @alto.setter
    def alto(self, alto: int):
        if self._caracterValidoRangoValido(alto):
            self._alto = alto
        else:
            raise ValueError('Caracter invalido o Valor fuera de rango')
    
    def _caracterValidoRangoValido(self, value):
        return isinstance(value, int) and 0 < value < 100
    
    
if __name__ == '__main__':
    
    print('\n')
    print('DATOS FIGURA GEOMETRICA'.center(30, '-'))
    figura1 = FiguraGeometrica(5, 8)
    print(figura1)
    
    print('\n')
    print(__name__)
