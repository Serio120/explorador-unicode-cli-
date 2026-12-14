# 🔍 Explorador Unicode y Emojis (CLI)

Una herramienta interactiva de línea de comandos (CLI) desarrollada en **Python puro** para inspeccionar caracteres, convertir puntos de código Unicode, descubrir atajos de teclado en Windows y buscar emojis en **español e inglés** sin depender de librerías externas.

## ✨ Características principales

* **🔎 Inspector de caracteres y emojis:** Muestra el nombre oficial en el estándar Unicode, su punto de código en formato decimal y hexadecimal (`U+XXXX`), y desglosa emojis compuestos.
* **⌨️ Detector de atajos de Windows:** Calcula automáticamente si un símbolo tiene combinación clásica `Alt + XXXX` (tabla `Windows-1252`) o indica cómo escribirlo mediante `Alt + X`.
* **🔢 Conversor inverso:** Transforma cualquier número decimal (ej. `128640`) o hexadecimal (ej. `0x1F680`) en su carácter o emoji correspondiente.
* **🌍 Buscador bilingüe inteligente (ES/EN):** Permite buscar emojis escribiendo palabras clave en español (con o sin tildes) o en inglés, agrupando términos relacionados (por ejemplo, buscar *"tiempo"* devuelve relojes, cronómetros y relojes de arena).
* **📦 Cero dependencias:** Funciona únicamente con la biblioteca estándar de Python (`unicodedata`).

## 🚀 Requisitos e instalación

Solo necesitas tener instalado **Python 3.6 o superior**.

1. Clona este repositorio en tu equipo:
   ```bash
   git clone https://github.com
   ```

2. Entra en la carpeta del proyecto:
   ```bash
   cd explorador-unicode-cli
   ```

3. Ejecuta el programa:
   ```bash
   python explorador.py
   ```

## 💻 Ejemplo de uso

```text
=== Explorador Unicode y Emojis ===
1. Analizar carácter o emoji
2. Convertir número a carácter o emoji
3. Buscar emojis (Español o Inglés)
4. Salir
Elige una opción (1-4): 3
Escribe una palabra (ej. tiempo, clima, corazón, perro): tiempo

Buscando 'TIEMPO' (términos Unicode: CLOCK, WATCH, HOURGLASS, TIMER, STOPWATCH)...
Se encontraron 34 coincidencias:
  ⌚  |  Decimal: 8986    |  Nombre: WATCH
  ⌛  |  Decimal: 8987    |  Nombre: HOURGLASS
  ⏰  |  Decimal: 9200    |  Nombre: ALARM CLOCK
  ⏱  |  Decimal: 9201    |  Nombre: STOPWATCH
...
```

## 🛠️ Cómo ampliar el diccionario en español

El buscador cuenta con un diccionario integrado (`DICCIONARIO_ES_EN`) que traduce términos del español al inglés antes de consultar la base de datos Unicode. Puedes añadir tus propias palabras editando el diccionario en el código:

```python
DICCIONARIO_ES_EN = {
    "TIEMPO": ["CLOCK", "WATCH", "HOURGLASS"],
    "ESPACIO": ["ROCKET", "STAR", "PLANET", "GALAXY"],
    "DEPORTE": "SOCCER",
}
```
## Notas 
> Desarrollo de esta aplicación en: https://www.online-python.com/
>
> Ayuda con I.A
> https://share.google/aimode/75y1rxKnHjkplhEtN


## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Siéntete libre de usarlo, modificarlo y compartirlo.
