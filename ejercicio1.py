#Enunciado: Algoritmo que pida dos números e indique si el primero es mayor que el segundo o no.

try:
    num1 = float(input("Introduce el primer número: "))
    num2 = float(input("Introduce el segundo número: "))

    if num1 > num2:
        print("El primer número es mayor que el segundo.")
    else:
        print("El primer número NO es mayor que el segundo.")
except ValueError:
    print("Error: debes introducir números válidos.")