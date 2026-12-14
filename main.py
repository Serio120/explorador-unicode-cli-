def conversor_unicode():
    while True:
        print("\n--- Conversor Carácter <-> Unicode ---")
        print("1. Carácter a Número (ord)")
        print("2. Número a Carácter (chr)")
        print("3. Salir")

        opcion = input("Elige una opción (1, 2 o 3): ").strip()

        if opcion == "1":
            caracter = input("Introduce un único carácter: ")
            if len(caracter) == 1:
                codigo = ord(caracter)
                print(
                    f"-> '{caracter}' corresponde al número decimal: {codigo}"
                    f" (Hexadecimal: {hex(codigo)})"
                )
            else:
                print("Error: Debes introducir exactamente un carácter.")

        elif opcion == "2":
            entrada = input("Introduce un número entero (ej. 233): ").strip()
            try:
                numero = int(entrada)
                caracter = chr(numero)
                print(
                    f"-> El número {numero} corresponde al carácter:"
                    f" '{caracter}'"
                )
            except ValueError:
                print(
                    "Error: Introduce un número entero válido entre 0 y"
                    " 1.114.111."
                )

        elif opcion == "3":
            print("Programa finalizado.")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    conversor_unicode()
