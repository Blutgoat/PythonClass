#Programa para saber cual es la temporada del año segun el mes

mes = int(input("Indique el mes del año (1-12)"))

if mes >= 1 and mes <= 3:
    if mes == 1:
        print("Para el mes de Enero la estacion es Invierno")
    elif mes == 2:
        print("Para el mes de Febrero la estacion es Invierno")
    elif mes == 3:
        print("Para el mes de Marzo la estacion es Invierno")
    
elif mes >= 4 and mes <= 6:
    if mes == 4:
        print("Para el mes de Abril la estacion es Primavera")
    elif mes == 5:
        print("Para el mes de Mayo la estacion es Primavera")
    elif mes == 6:
        print("Para el mes de Junio la estacion es Primavera")

elif mes >= 7 and mes <= 9:
    if mes == 7:
        print("Para el mes de Julio la estacion es Verano")
    elif mes == 8:
        print("Para el mes de Agosto la estacion es Verano")
    elif mes == 93:
        print("Para el mes de Septiembre la estacion es Verano")

elif mes >= 10 and mes <= 12:
    if mes == 10:
        print("Para el mes de Octubre la estacion es Otoño")
    elif mes == 11:
        print("Para el mes de Noviembre la estacion es Otoño")
    elif mes == 12:
        print("Para el mes de Diciembre la estacion es Otoño")

else:
    print("Valor no valido")


#Codigo mejorado

def obtener_temporada(mes):
    mes = mes.lower()  # Convertimos el mes a minúsculas para evitar errores
    
    if mes in ["diciembre", "enero", "febrero"]:
        return "Invierno ❄️"
    elif mes in ["marzo", "abril", "mayo"]:
        return "Primavera 🌸"
    elif mes in ["junio", "julio", "agosto"]:
        return "Verano ☀️"
    elif mes in ["septiembre", "octubre", "noviembre"]:
        return "Otoño 🍂"
    else:
        return "Mes no válido. Intenta nuevamente."

# Solicitar al usuario el mes
mes_ingresado = input("Ingresa un mes del año: ")
temporada = obtener_temporada(mes_ingresado)

# Imprimir la temporada
print(f"La temporada de {mes_ingresado} es: {temporada}")

