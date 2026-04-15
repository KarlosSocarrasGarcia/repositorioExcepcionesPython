from datetime import date
def calcular():
    while True:
        print("Hola, bienvenido al programa de cálculo de edad.")
        accion = input("Escriba 'iniciar' para calcular o 'salir': ").lower().strip()
        if accion == "salir":
            print("Saliendo del programa...")
            break
        elif accion == "iniciar":
            while True:
                try:
                    print("Introduzca su fecha de nacimiento:")
                    dia = int(input("Día (DD): "))
                    mes = int(input("Mes (MM): "))
                    año = int(input("Año (AAAA): "))
                    if not (1 <= mes <= 12) or not (1 <= dia <= 31):
                        raise ValueError()
                    hoy = date.today()
                    nacimiento = date(año, mes, dia)
                    edad = hoy.year - nacimiento.year - ((hoy.month, hoy.day) < (nacimiento.month, nacimiento.day))
                    if edad < 0:
                        print("Error: ¡Aún no has nacido!")
                    else:
                        print(f"Tienes {edad} años.")
                    break
                except ValueError:
                    print("Error: Formato de fecha inválido o datos no numéricos.")
                    break
calcular()