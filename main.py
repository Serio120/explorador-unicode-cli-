import unicodedata

# Bloques principales de Unicode donde viven los emojis y pictogramas
RANGOS_EMOJIS = [
    (0x2600, 0x27BF),  # Símbolos varios y Dingbats (☀, ✂, ❤, ✨...)
    (0x1F300, 0x1F5FF),  # Símbolos varios y pictogramas (🌍, 🍕, 🎉, 🚀...)
    (0x1F600, 0x1F64F),  # Emoticonos y caras (😀, 😂, 😍, 😭...)
    (0x1F680, 0x1F6FF),  # Transporte y mapas (🚗, ✈, 🛸...)
    (0x1F900, 0x1F9FF),  # Símbolos suplementarios (🤖, 🥑, 🦖, 🧠...)
    (0x1FA70, 0x1FAFF),  # Pictogramas extendidos (🪐, 🪄, 🫶...)
]


def analizar_caracter(caracter):
    codigo = ord(caracter)
    hex_code = hex(codigo)[2:].upper().zfill(4)

    try:
        nombre = unicodedata.name(caracter)
    except ValueError:
        nombre = "Sin nombre oficial (carácter de control)"

    print(f"\nAnálisis de '{caracter}':")
    print(f"  • Nombre Unicode : {nombre}")
    print(f"  • Punto de código: {codigo} (Decimal) | U+{hex_code} (Hex)")

    try:
        byte_win = caracter.encode("cp1252")[0]
        if byte_win >= 32:
            print(f"  • Atajo Windows  : Alt + {str(byte_win).zfill(4)}")
        else:
            print("  • Atajo Windows  : Carácter de control no imprimible")
    except UnicodeEncodeError:
        print(
            "  • Atajo Windows  : No tiene Alt clásico. Usa"
            f" '{hex_code}' + Alt+X (en Word/Bloc) o Win + ."
        )


def buscar_emojis(palabra_clave):
    termino = palabra_clave.strip().upper()
    if not termino:
        print("Error: Escribe una palabra para buscar.")
        return

    resultados = []
    # Recorremos los rangos oficiales buscando coincidencias en el nombre
    for inicio, fin in RANGOS_EMOJIS:
        for codigo in range(inicio, fin + 1):
            caracter = chr(codigo)
            try:
                nombre = unicodedata.name(caracter)
                if termino in nombre:
                    resultados.append((caracter, codigo, nombre))
            except ValueError:
                continue  # Ignora puntos de código aún no asignados

    if resultados:
        print(f"\nSe encontraron {len(resultados)} coincidencias para '{termino}':")
        for char, cod, nom in resultados:
            print(f"  {char}  |  Decimal: {cod:<7} |  Nombre: {nom}")
    else:
        print(
            f"\nNo se encontraron emojis con '{termino}'. Prueba con otra"
            " palabra en inglés (ej. CAT, HEART, STAR, FIRE, FACE)."
        )


def explorador_unicode():
    while True:
        print("\n=== Explorador Unicode y Emojis ===")
        print("1. Analizar carácter o emoji")
        print("2. Convertir número a carácter o emoji")
        print("3. Buscar emojis por nombre (en inglés)")
        print("4. Salir")

        opcion = input("Elige una opción (1-4): ").strip()

        if opcion == "1":
            texto = input("Introduce un carácter o emoji (ej. €, ñ, 🚀): ")
            if len(texto) == 1:
                analizar_caracter(texto)
            elif len(texto) > 1:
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
                "Introduce un número decimal (ej. 128640) o hex (0x1F680): "
            ).strip()
            try:
                numero = int(entrada, 0)
                caracter = chr(numero)
                analizar_caracter(caracter)
            except ValueError:
                print(
                    "Error: Número inválido o fuera de rango (0 a 1.114.111)."
                )

        elif opcion == "3":
            busqueda = input(
                "Escribe palabras clave en inglés (ej. DOG, ROCKET, SUN): "
            )
            buscar_emojis(busqueda)

        elif opcion == "4":
            print("¡Hasta pronto!")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    explorador_unicode()
