from worker import Worker
from company import Company
from emailGenerator import Email_Generator

Email1 = Email_Generator('Sergio', 'Andres', 'Galvis Pinzon', 1995, 'Blutgoat', 'com')
print(f'\n{Email1.create_email()}')
print(Email1)


