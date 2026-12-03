# Enunciado: Realiza un programa que pida el día de la semana (del 1 al 7) y escriba el día correspondiente.

try:
    dia = int(input("Introduce un número del 1 al 7: "))

    match dia:
        case 1:
            print("Lunes")
        case 2:
            print("Martes")
        case 3:
            print("Miércoles")
        case 4:
            print("Jueves")
        case 5:
            print("Viernes")
        case 6:
            print("Sábado")
        case 7:
            print("Domingo")
        case _:
            print("Error: número de día incorrecto (debe estar entre 1 y 7).")
except ValueError:
    print("Error: debes introducir un número entero entre 1 y 7.")