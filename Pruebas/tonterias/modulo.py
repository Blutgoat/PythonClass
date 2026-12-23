import string

class MiNombre:
    def __init__(self, name):
      self._name = name if self._caracteresValidos(name) and self._cadenaValidos else 'Caracter Invalido'
      
    def __str__(self):
       return f'[Minombre] Nombre: {self._name}'
   
    #get
    @property
    def name(self) ->str:
        return self._name
        
    #set
    @name.setter
    def name(self, name:str):
        if self._cadenaValidos(name) and self._caracteresValidos(name):
            self._name = name
        else:
            raise ValueError ('Error de entrada')
        
        
    #cheks
       
    def _cadenaValidos(self, value):
        return isinstance(value, str) and value.strip() != ''
    
    def _caracteresValidos(self, value):
        for char in value:
            if char in string.punctuation and string.digits:
                return False
        return True
    
