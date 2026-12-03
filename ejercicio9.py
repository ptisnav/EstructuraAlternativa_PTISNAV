# Enunciado: Algoritmo que pida tres números y los muestre ordenados (de mayor a menor).

try:
    a = float(input("Introduce el primer número: "))
    b = float(input("Introduce el segundo número: "))
    c = float(input("Introduce el tercer número: "))

    if a < b:
        a, b = b, a
    if a < c:
        a, c = c, a
    if b < c:
        b, c = c, b

    print("Ordenados de mayor a menor:", a, ">=", b, ">=", c)
except ValueError:
    print("Error: debes introducir tres números válidos.")