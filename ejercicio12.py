# Enunciado: Escribir un programa que lea un año e indicar si es bisiesto.

try:
    a = int(input("Introduce un año: "))

    if a <= 0:
        print("Error: el año debe ser un número entero positivo.")
    else:
        bisiesto = (a % 4 == 0 and a % 100 != 0) or a % 400 == 0
        if bisiesto:
            print("El año", a, "es bisiesto.")
        else:
            print("El año", a, "NO es bisiesto.")
except ValueError:
    print("Error: debes introducir un año entero válido.")