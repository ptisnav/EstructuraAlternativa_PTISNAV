# Enunciado: Crea un programa que pida al usuario dos números y muestre su división si el segundo no es cero, o un mensaje de aviso en caso contrario.

try:
    dividendo = float(input("Introduce el primer número (dividendo): "))
    divisor = float(input("Introduce el segundo número (divisor): "))

    if divisor == 0:
        print("Aviso: No se puede dividir entre cero.")
    else:
        division = dividendo / divisor
        print("El resultado de la división es:", round(division,2))
except ValueError:
    print("Error: debes introducir números válidos.")