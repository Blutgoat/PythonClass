from worker import Worker
from company import Company
from random import randint

class Email_Generator(Worker, Company):
    def __init__(self, first_name, second_name, surname, birth_year, company, tld):
        Worker.__init__(self, first_name, second_name, surname, birth_year)
        Company.__init__(self, company, tld)
    
    def __str__(self):
        return f'{Worker.__str__(self)}'  

    def _security_number(self):
        return randint(100,900)
    def num_year(self):
        return str(self.birth_year)[2:4]
    
    def username(self):
        return (f"{self.first_name[0:2]}."
                f"{self.second_name[0:2]}"
                f"{self.num_year()}"
                f"{self._security_number()}").lower()
    
    def create_email(self):
        return f'{self.username()}@{self.company}.{self.tld}'

if __name__ == "__main__":
    Email1 = Email_Generator('Sergio', 'Andres', 'Galvis Pinzon', 1995, 'Blutgoat', 'com')
    print(Email1.create_email())
    
    print(__name__)