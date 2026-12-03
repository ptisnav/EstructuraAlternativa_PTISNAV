# Enunciado: Determinar el cobro por la entrega de un paquete internacional según su peso (máx 5 kg) y zona.

try:
    peso = float(input("Introduce el peso del paquete en gramos: "))

    if peso <= 0:
        print("Error: el peso debe ser mayor que 0.")
    elif peso > 5000:
        print("Entrega rechazada: el paquete supera el peso máximo permitido de 5 kg (5000 g).")
    else:
        print("Zonas: 1-América del Norte, 2-América Central, 3-América del Sur, 4-Europa, 5-Asia")
        zona = int(input("Introduce el número de zona (1-5): "))

        match zona:
            case 1:
                costo_gramo = 24.00
            case 2:
                costo_gramo = 20.00
            case 3:
                costo_gramo = 21.00
            case 4:
                costo_gramo = 10.00
            case 5:
                costo_gramo = 18.00
            case _:
                costo_gramo = 0

        if costo_gramo > 0:
            total = peso * costo_gramo
            print("El costo por la entrega del paquete es:", round(total, 2), "€")
        else:
            print("Error: zona de destino no válida (debe ser de 1 a 5).")
except ValueError:
    print("Error: el peso y la zona deben ser valores numéricos.")