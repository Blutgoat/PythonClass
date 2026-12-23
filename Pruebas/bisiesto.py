
print("Digite el año de partida: ")
bisiesto = int(input())

for i in range (10):
    num = 4
    bisiesto += num
    print(bisiesto)

print(" ")

while bisiesto > 0:
    bisiesto -= 4
    print(bisiesto)

