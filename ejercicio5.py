# Enunciado: Escribe un programa que pida un nombre de usuario y una contraseña y si se ha introducido "pepe" y "asdasd" se indica "Has entrado al sistema", sino se da un error.

usuario = input("Introduce el nombre de usuario: ").strip()
contrasena = input("Introduce la contraseña: ")

if usuario == "" or contrasena == "":
    print("Error: el usuario y la contraseña no pueden estar vacíos.")
elif usuario == "pepe" and contrasena == "asdasd":
    print("Has entrado al sistema")
else:
    print("Error: usuario o contraseña incorrectos.")