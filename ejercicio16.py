# Enunciado: Calcular el cobro por minuto e impuestos de una llamada telefónica.

try:
    minutos = int(input("Introduce la duración de la llamada en minutos: "))
    es_domingo = input("¿Es domingo? (S/N): ").strip().upper()

    if minutos <= 0:
        print("Error: la duración de la llamada debe ser mayor que 0 minutos.")
    elif es_domingo not in ("S", "N"):
        print("Error: debes responder 'S' o 'N' a si es domingo.")
    else:
        if minutos <= 5:
            coste_base = minutos * 1.00
        elif minutos <= 8:
            coste_base = 5 * 1.00 + (minutos - 5) * 0.80
        elif minutos <= 10:
            coste_base = 5 * 1.00 + 3 * 0.80 + (minutos - 8) * 0.70
        else:
            coste_base = 5 * 1.00 + 3 * 0.80 + 2 * 0.70 + (minutos - 10) * 0.50

        if es_domingo == "S":
            impuesto = coste_base * 0.03
            total = coste_base + impuesto
            print("Coste base de la llamada:", round(coste_base, 2), "€")
            print("Impuesto aplicado:", round(impuesto, 2), "€")
            print("Total a pagar:", round(total, 2), "€")
        else:
            turno = input("Introduce el turno (M para mañana / T para tarde): ").strip().upper()
            if turno not in ("M", "T"):
                print("Error: el turno debe ser 'M' (mañana) o 'T' (tarde).")
            else:
                if turno == "M":
                    impuesto = coste_base * 0.15
                else:
                    impuesto = coste_base * 0.10
                total = coste_base + impuesto
                print("Coste base de la llamada:", round(coste_base, 2), "€")
                print("Impuesto aplicado:", round(impuesto, 2), "€")
                print("Total a pagar:", round(total, 2), "€")
except ValueError:
    print("Error: la duración en minutos debe ser un número entero.")