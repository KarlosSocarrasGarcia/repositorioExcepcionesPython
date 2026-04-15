def calcularNomina():
    auxilioTransporteMensual = 140606
    salarioMinimoLegal = 1300000
    while True:
        print("Sistema de calculo de nomina quincenal")
        accionUsuario = input("Introduzca 'iniciar' para calcular o 'salir': ").lower().strip()
        if accionUsuario == "salir":
            print("Saliendo de programa...")
            break
        elif accionUsuario == "iniciar":
            while True:
                try:
                    sueldoBaseMensual = float(input("Introduzca el sueldo mensual base: "))
                    if sueldoBaseMensual <= 0:
                        raise ValueError()
                    pagoQuincena = sueldoBaseMensual/2
                    if sueldoBaseMensual <= (salarioMinimoLegal*2):
                        auxilioQuincena = auxilioTransporteMensual/2
                    else:
                        auxilioQuincena = 0
                    totalPagoQuincenal = pagoQuincena + auxilioQuincena
                    print(f"Sueldo quincenal: {pagoQuincena}")
                    print(f"Auxilio transporte quincenal: {auxilioQuincena}")
                    print(f"Total a pagar en la quincena: {totalPagoQuincenal}")
                    break
                except ValueError:
                    print("Error, introduzca un valor numerico valido.")
                    break
calcularNomina()