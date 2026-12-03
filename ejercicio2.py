# Enunciado: Algoritmo que pida un número y diga si es positivo, negativo o 0.

try:
    numero = float(input("Introduce un número: "))

    if numero > 0:
        print("El número es positivo.")
    elif numero < 0:
        print("El número es negativo.")
    else:
        print("El número es 0.")
except ValueError:
    print("Error: debes introducir un número válido.")