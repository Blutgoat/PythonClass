import string

class Worker:
    
    def __init__(self, first_name: str, second_name: str, surname: str, birth_year = 0):
        
        self._first_name = first_name if self._is_valid_name(first_name) else 'Nombre invalido'
        self._second_name = second_name if self._is_valid_name(second_name) else ""
        self._surname = surname if self._is_valid_surname(surname) else 'Apellido invalido'
        self._birth_year = birth_year if self._is_valid_year(birth_year) else "Año invalido"
        
    def __str__(self):
        return f'''\nDatos ingresados: 
                    [Fullname: {self.full_name}]
                    [First name: {self._first_name}]
                    [Second Name: {self._second_name}]
                    [Surname: {self._surname}]
                    [Birth Year: {self._birth_year}]\n'''
    
    #get
    @property
    def full_name(self) -> str:
        parts = [self._first_name]
        
        if self._second_name:
            parts.append(self._second_name)
        
        parts.append(self._surname)
        
        return " ".join(parts)
    
    @property
    def first_name(self) -> str:
        return self._first_name
    @property
    def second_name(self) -> str:
        return self._second_name
    @property
    def surname(self) -> str:
        return self._surname
    @property
    def birth_year(self) -> int:
        return self._birth_year
    
    
    #set    
    @first_name.setter
    def first_name(self, first_name: str):
        if self._is_valid_word(first_name) and self._valid_character(first_name):
            self._first_name = first_name
        else:
            raise ValueError ("El nombre no puede contener numeros ni caracteres especiales")
        
    @second_name.setter
    def second_name(self, second_name: str):
        if self._is_valid_optional_string(second_name) and self._valid_character(second_name):
            self._second_name = second_name
        else:
            raise ValueError ("El nombre no puede contener numeros ni caracteres especiales")
        
    @surname.setter
    def surname(self, surname: str):
        if self._is_valid_word(surname) and self._valid_character(surname):
            self._surname = surname
        else:
            raise ValueError('Debe ingresar una cadena de Texto')
        
    @birth_year.setter
    def birth_year(self, birth_year: int):
        if self._is_valid_year(birth_year):
            self._birth_year = birth_year
        else:
            raise ValueError('Debe ingresar un numero entero dentro del rango')
    
    #Cheks
    def _is_valid_name(self, value):
        return isinstance(value, str) and value.strip() != ""
    
    def _is_valid_surname(self, value):
        return isinstance(value, str)
    
    def _valid_character(self, value):
        for char in value:
            if char in string.digits + string.punctuation:
                return False
        return True
    
    def _is_valid_year(self, value):
        return isinstance(value, int) and 1930 < value < 2050

#Test here
if __name__ == '__main__':
    
    Worker1 = Worker('Sergio', 'Andres', 'Galvis Pinzon', 1995)
    print(Worker1)
    