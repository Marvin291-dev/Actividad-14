Carrera = {}

while True:
    print("Bienvenido a la carrera")
    print("1. Agregar Participante")
    print("2. Salir")

    opcion = int(input("Ingrese una opcion: "))
    if opcion == "1":
        Cantidad = int(input("Ingrese la cantidad de participantes: "))
        for i in range(Cantidad):
            print(f"Participante: {i+1}")
            Dorsal = int(input("Ingrese la dorsal: "))
            Nombre_Completo = input("Ingrese el nombre completo: ")
            Edad = int(input("Ingrese la edad: "))
            Categoria = input("Ingrese la categoria (Juvenil/ Adulto/ Master: ")
            Carrera[Dorsal] = {
                "Dorsal": Nombre_Completo,
            }