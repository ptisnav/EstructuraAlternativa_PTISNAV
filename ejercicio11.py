# Enunciado: Programa que lea 3 datos de entrada A, B y C (lados de un triángulo) y determine qué tipo de triángulo es.

import math

try:
    a = float(input("Introduce el lado A: "))
    b = float(input("Introduce el lado B: "))
    c = float(input("Introduce el lado C: "))

    if a <= 0 or b <= 0 or c <= 0:
        print("Error: los lados de un triángulo deben ser mayores que 0.")
    else:
        if a < b:
            a, b = b, a
        if a < c:
            a, c = c, a
        if b < c:
            b, c = c, b

        if a >= b + c:
            print("Error: los lados introducidos no forman un triángulo válido.")
        elif math.isclose(a ** 2, b ** 2 + c ** 2):
            print("Triángulo rectángulo")
        elif math.isclose(a, b) and math.isclose(b, c):
            print("Triángulo equilátero")
        elif math.isclose(a, b) or math.isclose(b, c) or math.isclose(a, c):
            print("Triángulo isósceles")
        else:
            print("Triángulo escaleno")
except ValueError:
    print("Error: las longitudes de los lados deben ser números válidos.")