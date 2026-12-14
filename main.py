import unicodedata

# Bloques principales de Unicode donde viven los emojis y pictogramas
RANGOS_EMOJIS = [
    (0x2300, 0x23FF),  # Símbolos técnicos (incluye ⌚, ⌛, ⏰, ⏱...)
    (0x2600, 0x27BF),  # Símbolos varios y Dingbats (☀, ✂, ❤, ✨...)
    (0x1F300, 0x1F5FF),  # Símbolos varios y pictogramas (🌍, 🍕, 🎉, 🚀...)
    (0x1F600, 0x1F64F),  # Emoticonos y caras (😀, 😂, 😍, 😭...)
    (0x1F680, 0x1F6FF),  # Transporte y mapas (🚗, ✈, 🛸...)
    (0x1F900, 0x1F9FF),  # Símbolos suplementarios (🤖, 🥑, 🦖, 🧠...)
    (0x1FA70, 0x1FAFF),  # Pictogramas extendidos (🪐, 🪄, 🫶...)
]

# Diccionario Español -> Inglés (admite una palabra o una lista de palabras)
DICCIONARIO_ES_EN = {
    # Tiempo y clima
    "TIEMPO": ["CLOCK", "WATCH", "HOURGLASS", "TIMER", "STOPWATCH"],
    "RELOJ": ["CLOCK", "WATCH", "HOURGLASS"],
    "CLIMA": ["SUN", "CLOUD", "RAIN", "SNOW", "STORM", "WIND", "THERMOMETER"],
    "SOL": "SUN",
    "LUNA": "MOON",
    "ESTRELLA": "STAR",
    "FUEGO": "FIRE",
    "AGUA": ["WATER", "DROPLET", "WAVE"],
    "LLUVIA": "RAIN",
    "RAYO": "ZAP",
    # Emociones y personas
    "CARA": "FACE",
    "SONRISA": "SMILE",
    "RISA": ["LAUGH", "JOY", "TEARS"],
    "LLORAR": ["CRY", "SOB"],
    "CORAZON": "HEART",
    "AMOR": ["LOVE", "HEART"],
    "BESO": "KISS",
    "OJO": "EYE",
    "MANO": "HAND",
    # Animales y naturaleza
    "PERRO": "DOG",
    "GATO": "CAT",
    "OSO": "BEAR",
    "LEON": "LION",
    "MONO": "MONKEY",
    "PAJARO": "BIRD",
    "PEZ": "FISH",
    "ARBOL": "TREE",
    "FLOR": ["FLOWER", "BLOSSOM", "ROSE"],
    # Comida y bebida
    "COMIDA": ["FOOD", "PIZZA", "BURGER", "TACO", "BREAD"],
    "CAFE": "COFFEE",
    "CERVEZA": "BEER",
    "VINO": "WINE",
    "MANZANA": "APPLE",
    "PASTEL": "CAKE",
    # Transporte y objetos
    "COCHE": ["CAR", "AUTOMOBILE"],
    "AVION": "AIRPLANE",
    "COHETE": "ROCKET",
    "TREN": "TRAIN",
    "BICICLETA": "BICYCLE",
    "CASA": "HOUSE",
    "MUSICA": ["MUSIC", "NOTE", "GUITAR"],
    "LIBRO": "BOOK",
    "TELEFONO": ["PHONE", "MOBILE"],
    "ORDENADOR": ["COMPUTER", "LAPTOP"],
    "DINERO": ["MONEY", "DOLLAR", "EURO", "COIN"],
    "FIESTA": ["PARTY", "CONFETTI", "BALLOON"],
    "REGALO": "GIFT",
    "FANTASMA": "GHOST",
    "ROBOT": "ROBOT",
    "CALAVERA": "SKULL",
    "MUNDO": ["GLOBE", "EARTH"],
    "TIERRA": ["EARTH", "GLOBE"],
    "BANDERA": "FLAG",
}


def quitar_tildes(texto):
    """Elimina tildes y diéresis para facilitar la búsqueda."""
    normalizado = unicodedata.normalize("NFD", texto)
    return "".join(c for c in normalizado if unicodedata.category(c) != "Mn")


def analizar_caracter(caracter):
    """Muestra detalles Unicode, código decimal/hex y atajo de Windows."""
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
    """Busca emojis por palabra clave en español o inglés."""
    entrada_limpia = quitar_tildes(palabra_clave.strip().upper())
    if not entrada_limpia:
        print("Error: Escribe una palabra para buscar.")
        return

    traduccion = DICCIONARIO_ES_EN.get(entrada_limpia, entrada_limpia)
    terminos_en = traduccion if isinstance(traduccion, list) else [traduccion]

    if terminos_en != [entrada_limpia]:
        print(
            f"Buscando '{entrada_limpia}' (términos Unicode:"
            f" {', '.join(terminos_en)})..."
        )

    resultados = []
    vistos = set()  # Evita duplicados si un emoji coincide con varias palabras

    for inicio, fin in RANGOS_EMOJIS:
        for codigo in range(inicio, fin + 1):
            if codigo in vistos:
                continue
            caracter = chr(codigo)
            try:
                nombre = unicodedata.name(caracter)
                if any(termino in nombre for termino in terminos_en):
                    resultados.append((caracter, codigo, nombre))
                    vistos.add(codigo)
            except ValueError:
                continue

    if resultados:
        print(f"Se encontraron {len(resultados)} coincidencias:")
        for char, cod, nom in resultados:
            print(f"  {char}  |  Decimal: {cod:<7} |  Nombre: {nom}")
    else:
        print(
            f"No se encontraron emojis para '{entrada_limpia}'. Prueba con"
            " otra palabra en español o inglés."
        )


def explorador_unicode():
    """Menú principal interactivo."""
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
                "Escribe una palabra (ej. tiempo, clima, corazón, perro): "
            )
            buscar_emojis(busqueda)

        elif opcion == "4":
            print("¡Hasta pronto!")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    explorador_unicode()

