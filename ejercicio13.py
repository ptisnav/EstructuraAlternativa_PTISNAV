# Enunciado: Escribe un programa que pida una fecha (día, mes y año) y diga si es correcta.

try:
    dia = int(input("Introduce el día: "))
    mes = int(input("Introduce el mes: "))
    anio = int(input("Introduce el año: "))

    if anio <= 0:
        print("La fecha es incorrecta: el año debe ser mayor que 0.")
    elif mes < 1 or mes > 12:
        print("La fecha es incorrecta: el mes debe estar entre 1 y 12.")
    else:
        bisiesto = (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0
        if mes in (4, 6, 9, 11):
            dias_mes = 30
        elif mes == 2:
            dias_mes = 29 if bisiesto else 28
        else:
            dias_mes = 31

        if 1 <= dia <= dias_mes:
            print("La fecha es correcta.")
        else:
            print("La fecha es incorrecta: el día no corresponde a ese mes.")
except ValueError:
    print("Error: día, mes y año deben ser números enteros.")