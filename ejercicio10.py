# Enunciado: Algoritmo que pida los puntos centrales x1,y1,x2,y2 y los radios r1,r2 de dos circunferencias y las clasifique.

import math

try:
    x1 = float(input("Introduce x1: "))
    y1 = float(input("Introduce y1: "))
    r1 = float(input("Introduce r1: "))
    x2 = float(input("Introduce x2: "))
    y2 = float(input("Introduce y2: "))
    r2 = float(input("Introduce r2: "))

    if r1 <= 0 or r2 <= 0:
        print("Error: los radios de las circunferencias deben ser mayores que 0.")
    else:
        distancia = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
        suma_radios = r1 + r2
        resta_radios = abs(r1 - r2)

        if math.isclose(distancia, 0):
            print("Circunferencias concéntricas")
        elif distancia > suma_radios:
            print("Circunferencias exteriores")
        elif math.isclose(distancia, suma_radios):
            print("Circunferencias tangentes exteriores")
        elif resta_radios < distancia < suma_radios:
            print("Circunferencias secantes")
        elif math.isclose(distancia, resta_radios):
            print("Circunferencias tangentes interiores")
        else:
            print("Circunferencias interiores")
except ValueError:
    print("Error: todas las coordenadas y radios deben ser números válidos.")