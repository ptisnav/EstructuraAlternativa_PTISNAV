# Enunciado: Realiza un algoritmo que calcule la potencia, para ello pide por teclado la base y el exponente.

try:
    base = float(input("Introduce la base: "))
    exponente = int(input("Introduce el exponente (entero): "))

    if base == 0 and exponente < 0:
        print("Error: no se puede elevar 0 a un exponente negativo.")
    elif exponente > 0:
        potencia = base ** exponente
        print("El resultado de la potencia es:", potencia)
    elif exponente == 0:
        print("El resultado de la potencia es: 1")
    else:
        potencia = 1 / (base ** abs(exponente))
        print("El resultado de la potencia es:", potencia)
except ValueError:
    print("Error: la base debe ser un número y el exponente un entero.")