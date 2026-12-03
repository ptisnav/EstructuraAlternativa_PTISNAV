# Enunciado: Determinar el pago a la compañía de autobuses y lo que debe pagar cada alumno por el viaje de estudios.

try:
    alumnos = int(input("Introduce el número de alumnos: "))

    if alumnos <= 0:
        print("Error: el número de alumnos debe ser mayor que 0.")
    else:
        if alumnos >= 100:
            costo_alumno = 65
            total_compania = alumnos * costo_alumno
        elif alumnos >= 50:
            costo_alumno = 70
            total_compania = alumnos * costo_alumno
        elif alumnos >= 30:
            costo_alumno = 95
            total_compania = alumnos * costo_alumno
        else:
            total_compania = 4000
            costo_alumno = total_compania / alumnos

        print("Pago a la compañía de autobuses:", round(total_compania, 2), "€")
        print("Costo por cada alumno:", round(costo_alumno, 2), "€")
except ValueError:
    print("Error: debes introducir un número entero de alumnos.")