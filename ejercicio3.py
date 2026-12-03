# Enunciado: Escribe un programa que lea un número e indique si es par o impar.

try:
    numero = int(input("Introduce un número entero: "))

    if numero % 2 == 0:
        print("El número es par.")
    else:
        print("El número es impar.")
except ValueError:
    print("Error: debes introducir un número entero.")