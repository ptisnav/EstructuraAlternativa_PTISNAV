# Enunciado: Algoritmo que pida dos números 'nota' y 'edad' y un carácter 'sexo' y muestre 'ACEPTADA', 'POSIBLE' o 'NO ACEPTADA'.

try:
    nota = float(input("Introduce la nota (0-10): "))
    edad = int(input("Introduce la edad: "))
    sexo = input("Introduce el sexo (F/M): ").strip().upper()

    if nota < 0 or nota > 10:
        print("Error: la nota debe estar entre 0 y 10.")
    elif edad < 0:
        print("Error: la edad no puede ser negativa.")
    elif sexo not in ("F", "M"):
        print("Error: el sexo debe ser 'F' o 'M'.")
    elif nota >= 5 and edad >= 18 and sexo == "F":
        print("ACEPTADA")
    elif nota >= 5 and edad >= 18 and sexo == "M":
        print("POSIBLE")
    else:
        print("NO ACEPTADA")
except ValueError:
    print("Error: la nota y la edad deben ser valores numéricos.")