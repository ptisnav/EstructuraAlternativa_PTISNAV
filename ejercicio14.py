# Enunciado: Calcular la ganancia obtenida por un productor de uva según tipo (A o B) y tamaño (1 o 2).

try:
    precio_inicial = float(input("Introduce el precio inicial por kilo (€): "))
    kilos = float(input("Introduce los kilos de uva entregados: "))
    tipo = input("Introduce el tipo de uva (A/B): ").strip().upper()
    tamano = int(input("Introduce el tamaño de uva (1/2): "))

    if precio_inicial <= 0 or kilos <= 0:
        print("Error: el precio inicial y los kilos deben ser mayores que 0.")
    elif tipo not in ("A", "B"):
        print("Error: el tipo de uva debe ser 'A' o 'B'.")
    elif tamano not in (1, 2):
        print("Error: el tamaño de uva debe ser 1 o 2.")
    else:
        if tipo == "A":
            if tamano == 1:
                ajuste = 0.20
            else:
                ajuste = 0.30
        else:
            if tamano == 1:
                ajuste = -0.30
            else:
                ajuste = -0.50

        precio_final = precio_inicial + ajuste
        ganancia = precio_final * kilos

        print("Precio final por kilo:", round(precio_final, 2), "€")
        print("Ganancia total obtenida:", round(ganancia, 2), "€")
except ValueError:
    print("Error: introduce valores numéricos válidos para precio, kilos y tamaño.")