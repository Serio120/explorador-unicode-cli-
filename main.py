import unicodedata


def analizar_caracter(caracter):
    codigo = ord(caracter)
    hex_code = hex(codigo)[2:].upper().zfill(4)

    # Obtener el nombre oficial en Unicode (muy útil para emojis y símbolos)
    try:
        nombre = unicodedata.name(caracter)
    except ValueError:
        nombre = "Sin nombre oficial (carácter de control)"

    print(f"\nAnálisis de '{caracter}':")
    print(f"  • Nombre Unicode : {nombre}")
    print(f"  • Punto de código: {codigo} (Decimal) | U+{hex_code} (Hex)")

    # Comprobar si tiene atajo clásico en Windows (tabla Windows-1252)
    try:
        byte_win = caracter.encode("cp1252")[0]
        if byte_win >= 32:  # Ignoramos caracteres de control invisibles
            print(f"  • Atajo Windows  : Alt + {str(byte_win).zfill(4)}")
        else:
            print("  • Atajo Windows  : Carácter de control no imprimible")
    except UnicodeEncodeError:
        print(
            "  • Atajo Windows  : No tiene Alt clásico. Usa"
            f" '{hex_code}' + Alt+X (en Word/Bloc) o Win + ."
        )


def conversor_avanzado():
    while True:
        print("\n=== Explorador Unicode y Emojis ===")
        print("1. Analizar carácter o emoji")
        print("2. Convertir número a carácter o emoji")
        print("3. Salir")

        opcion = input("Elige una opción (1-3): ").strip()

        if opcion == "1":
            texto = input("Introduce un carácter o emoji (ej. €, ñ, 🚀): ")
            if len(texto) == 1:
                analizar_caracter(texto)
            elif len(texto) > 1:
                # Algunos emojis complejos combinan varios puntos de código
                print(
                    f"\nNota: '{texto}' está formado por {len(texto)} puntos"
                    " de código:"
                )
                for char in texto:
                    analizar_caracter(char)
            else:
                print("Error: No has introducido ningún carácter.")

        elif opcion == "2":
            entrada = input(
                "Introduce un número decimal (ej. 128640 para 🚀) o hex"
                " (0x1F680): "
            ).strip()
            try:
                # int(entrada, 0) detecta automáticamente si escribes decimal o 0x...
                numero = int(entrada, 0)
                caracter = chr(numero)
                analizar_caracter(caracter)
            except ValueError:
                print(
                    "Error: Número inválido o fuera de rango (0 a 1.114.111)."
                )

        elif opcion == "3":
            print("¡Hasta pronto!")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    conversor_avanzado()
