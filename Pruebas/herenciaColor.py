class Color():
    def __init__(self, color: str):
        self._color = color if self._validar_Valor(color) else 'Ingrese Caracteres validos'

    def __str__(self):
        return f'Color: [color: {self._color}]'
    
    #get    
    @property
    def color(self) -> str:
        return self._color
    
    #set
    @color.setter
    def color(self, color: str):
        if self._validar_Valor(color):
            self._color = color
        else:
            raise ValueError('Caracteres Invalidos')
        
    def _validar_Valor(self, value):
        return isinstance(value, str) and value.strip()
        
if __name__ == '__main__':
    color1 = Color('')
    print(color1)
    
    print(__name__)