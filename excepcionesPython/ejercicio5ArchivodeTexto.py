def guardarPalabras():
    while True:
        print("Sistema de guardado de archivos de texto")
        accionUsuario = input("Introduzca 'iniciar' para empezar o 'salir': ").lower().strip()
        if accionUsuario == "salir":
            print("Saliendo de programa...")
            break
        elif accionUsuario == "iniciar":
            try:
                listaPalabras = []
                print("Por favor, introduzca 10 palabras:")
                for i in range(10):
                    palabraIngresada = input(f"Palabra {i+1}: ").strip()
                    if palabraIngresada == "":
                        raise ValueError()
                    listaPalabras.append(palabraIngresada)
                with open("palabras.txt", "w") as archivoTexto:
                    for palabra in listaPalabras:
                        archivoTexto.write(palabra + "\n")
                print("Archivo 'palabras.txt' guardado con éxito.")
                break
            except ValueError:
                print("Error, no puede ingresar espacios vacios.")
                break
guardarPalabras()