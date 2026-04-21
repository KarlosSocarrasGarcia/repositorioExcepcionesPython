#Ejercicio 1 - Validación de correos
correovalidado = "kaaljusoga18@gmail.com"
def validacion():
    while True:
        print("Hola, bienvenido a la validación de correos electronicos en el sistema.")
        accion = input("Introduzca 'iniciar' para poder ejecutar el programa, si desea salir, escriba 'salir': ").lower()
        if accion == "salir":
            print("Saliendo de programa...")
            break
        elif accion == "iniciar":
                    while True:
                        try:
                            correointroducido = input("Introduzca su correo: ").lower().strip()
                            if correointroducido == "":
                                raise ValueError()
                            if correovalidado == correointroducido and "@" in correointroducido and "." in correointroducido  and " " not in correointroducido:
                                print("El correo esta registrado en el sistema")
                                break
                            elif "@" in correointroducido  and "." in correointroducido  and " " not in correointroducido:
                                print("El correo no está registrado.")
                                break
                            else:
                                print("El formato esta mal introducido.")
                        except ValueError:
                            print("Error, no hay datos introducidos.")
validacion()

