# Enunciado: Pedir el resultado de un dado de 6 caras y mostrar en letras la cara opuesta.

try:
    dado = int(input("Introduzca número del dado: "))

    match dado:
        case 1:
            print('En la cara opuesta está el "seis".')
        case 2:
            print('En la cara opuesta está el "cinco".')
        case 3:
            print('En la cara opuesta está el "cuatro".')
        case 4:
            print('En la cara opuesta está el "tres".')
        case 5:
            print('En la cara opuesta está el "dos".')
        case 6:
            print('En la cara opuesta está el "uno".')
        case _:
            print("ERROR: número incorrecto.")
except ValueError:
    print("ERROR: número incorrecto.")
