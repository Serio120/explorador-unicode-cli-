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

# Diccionario de traducción rápida Español -> Inglés (sin tildes para normalizar)
DICCIONARIO_ES_EN = {
    "CARA": "FACE",
    "SONRISA": "SMILE",
    "RISA": "LAUGH",
    "LLORAR": "CRY",
    "CORAZON": "HEART",
    "AMOR": "LOVE",
    "BESO": "KISS",
    "OJO": "EYE",
    "MANO": "HAND",
    "PERRO": "DOG",
    "GATO": "CAT",
    "OSO": "BEAR",
    "LEON": "LION",
    "MONO": "MONKEY",
    "PAJARO": "BIRD",
    "PEZ": "FISH",
    "SOL": "SUN",
    "LUNA": "MOON",
    "ESTRELLA": "STAR",
    "FUEGO": "FIRE",
    "AGUA": "WATER",
    "LLUVIA": "RAIN",
    "ARBOL": "TREE",
    "FLOR": "FLOWER",
    "COMIDA": "FOOD",
    "CAFE": "COFFEE",
    "CERVEZA": "BEER",
    "VINO": "WINE",
    "MANZANA": "APPLE",
    "PASTEL": "CAKE",
    "COCHE": "CAR",
    "AVION": "AIRPLANE",
    "COHETE": "ROCKET",
    "TREN": "TRAIN",
    "BICICLETA": "BICYCLE",
    "CASA": "HOUSE",
    "MUSICA": "MUSIC",
    "LIBRO": "BOOK",
    "RELOJ": "CLOCK",
    "TELEFONO": "PHONE",
    "ORDENADOR": "COMPUTER",
    "DINERO": "MONEY",
    "FIESTA": "PARTY",
    "REGALO": "GIFT",
    "FANTASMA": "GHOST",
    "ROBOT": "ROBOT",
    "CALAVERA": "SKULL",
    "RAYO": "ZAP",
    "MUNDO": "GLOBE",
    "TIERRA": "EARTH",
    "BANDERA": "FLAG",
}


def quitar_tildes(texto):
    # Descompone caracteres con tilde y elimina las marcas diacríticas
    normalizado = unicodedata.normalize("NFD", texto)
    return "".join(c for c in normalizado if unicodedata.category(c) != "Mn")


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
    entrada_limpia = quitar_tildes(palabra_clave.strip().upper())
    if not entrada_limpia:
        print("Error: Escribe una palabra para buscar.")
        return

    # Traduce si está en el diccionario; si no, usa la palabra tal cual (en inglés)
    termino_en = DICCIONARIO_ES_EN.get(entrada_limpia, entrada_limpia)

    if termino_en != entrada_limpia:
        print(f"Buscando '{entrada_limpia}' (traducido como '{termino_en}')...")

    resultados = []
    for inicio, fin in RANGOS_EMOJIS:
        for codigo in range(inicio, fin + 1):
            caracter = chr(codigo)
            try:
                nombre = unicodedata.name(caracter)
                if termino_en in nombre:
                    resultados.append((caracter, codigo, nombre))
            except ValueError:
                continue

    if resultados:
        print(
            f"Se encontraron {len(resultados)} coincidencias para"
            f" '{termino_en}':"
        )
        for char, cod, nom in resultados:
            print(f"  {char}  |  Decimal: {cod:<7} |  Nombre: {nom}")
    else:
        print(
            f"No se encontraron emojis con '{termino_en}'. Prueba con otra"
            " palabra en español o inglés."
        )


def explorador_unicode():
    while True:
        print("\n=== Explorador Unicode y Emojis ===")
        print("1. Analizar carácter o emoji")
        print("2. Convertir número a carácter o emoji")
        print("3. Buscar emojis (Español o Inglés)")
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
                "Escribe una palabra (ej. corazón, fuego, perro, star): "
            )
            buscar_emojis(busqueda)

        elif opcion == "4":
            print("¡Hasta pronto!")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    explorador_unicode()
