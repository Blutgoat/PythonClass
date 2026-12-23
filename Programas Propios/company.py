import tldextract

class Company():
    def __init__(self, company: str, tld: str):
        self._company = company if self._is_valid_name(company) else "El campo no puede estar vacio"
        self._tld = tld if self._is_valid_name(tld) else "com"
        
    #get
    @property
    def company(self) -> str:
        return self._company
    @property
    def tld(self) -> str:
        return self._tld
    
    #set
    @company.setter
    def company(self, company: str):
        if self._is_valid_name(company):
            self._company = company
        else:
            raise TypeError("El espacio no puede estar en blanco ni contener caracteres numericos ni especiales.")
    @tld.setter
    def tld(self, tld: str):
        self._tld = tld
    
    #checks
    def _is_valid_name(self, value):
        return isinstance(value, str) and value.strip() != ""
    
    def _is_valid_tld(self, value):
        value = value.lstrip(".")
        test_domain = f'domain.{value}'
        extracted = tldextract.extract(test_domain)
        return extracted.suffix == value
