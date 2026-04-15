inventarionike = {
    "Basketball": {
        "Air Jordan": {
            "Chicago": {
                "40": 5,
                "41": 2,
                "42": 1
            },
            "Bred": {
                "39": 1,
                "40": 2,
                "41": 6,
                "42": 8
            }
        }
    },
    "Lifestyle": {
        "Air Force 1": {
            "Triple White": {
                "37": 2,
                "38": 4,
                "39": 11,
                "40": 9,
                "41": 7,
                "42": 5,
                "43": 3,
                "44": 1
            },
            "Triple Black": {
                "36": 2,
                "37": 4,
                "38": 6,
                "39": 8,
                "40": 7,
                "41": 5,
                "42": 3,
                "43": 1
            }
        }
    }
}
def validacion():
    while True:
        print("Bienvenido al sistema de inventario Nike.")
        accion = input("Introduzca 'iniciar' o 'salir': ").lower().strip()
        if accion == "salir":
            print("Saliendo de programa...")
            break
        elif accion == "iniciar":
            while True:
                try:
                    categoria = input("Categoría: ").title().strip()
                    modelo = input("Modelo: ").strip()
                    color = input("Color: ").strip()
                    talla = input("Talla: ").strip()
                    if categoria == "" or modelo == "" or color == "" or talla == "":
                        raise ValueError()
                    resultado = inventarionike.get(categoria, {}).get(modelo, {}).get(color, {}).get(talla)
                    if resultado is not None:
                        print(f"Producto registrado. Stock: {resultado}")
                        break
                    else:
                        print("El producto no existe en el sistema.")
                        break
                except ValueError:
                    print("Error, no hay datos introducidos.")
validacion()