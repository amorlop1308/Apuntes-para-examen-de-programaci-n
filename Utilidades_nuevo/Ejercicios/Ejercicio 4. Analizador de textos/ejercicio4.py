
# Limpia un texto y devuelve sus palabras.
def separar_palabras(texto: str) -> list[str]:
    """Convierte el texto en una lista de palabras."""
    palabras: list[str] = texto.lower().split()
    return palabras


# Cuenta las apariciones de cada palabra.
def contar_palabras(palabras: list[str]) -> dict[str, int]:
    """Devuelve un diccionario con las frecuencias."""
    frecuencias: dict[str, int] = {}

    for palabra in palabras:
        frecuencias[palabra] = frecuencias.get(palabra, 0) + 1

    return frecuencias


# Obtiene las palabras que se repiten.
def obtener_repetidas(frecuencias: dict[str, int]) -> list[str]:
    """Devuelve las palabras con más de una aparición."""
    repetidas: list[str] = [
        palabra for palabra, cantidad in frecuencias.items()
        if cantidad > 1
    ]
    return repetidas


# Obtiene la palabra más repetida.
def obtener_mas_repetida(frecuencias: dict[str, int]) -> str | None:
    """Devuelve la palabra con mayor frecuencia."""
    if len(frecuencias) == 0:
        return None

    def frecuencia(palabra: str) -> int:
        """Devuelve la frecuencia de una palabra."""
        return frecuencias[palabra]

    return max(frecuencias, key=frecuencia)


# Obtiene la palabra más larga.
def obtener_mas_larga(palabras: list[str]) -> str | None:
    """Devuelve la palabra de mayor longitud."""
    if len(palabras) == 0:
        return None

    def longitud(palabra: str) -> int:
        """Devuelve la longitud de una palabra."""
        return len(palabra)

    return max(palabras, key=longitud)


# Obtiene las palabras que superan una longitud.
def filtrar_longitud(palabras: list[str], minimo: int) -> list[str]:
    """Devuelve las palabras con más caracteres que el mínimo."""
    resultado: list[str] = [
        palabra for palabra in palabras if len(palabra) > minimo
    ]
    return resultado


# Compara las palabras de dos textos.
def comparar_textos(texto1: str, texto2: str) -> tuple[set[str], set[str]]:
    """Devuelve la intersección y diferencia de dos textos."""
    conjunto1: set[str] = set(separar_palabras(texto1))
    conjunto2: set[str] = set(separar_palabras(texto2))

    comunes: set[str] = conjunto1 & conjunto2
    exclusivas_primero: set[str] = conjunto1 - conjunto2

    return comunes, exclusivas_primero


# Ejecuta un ejemplo de funcionamiento.
def main() -> None:
    """Prueba el analizador de textos."""
    texto: str = "Python es sencillo y Python es potente"
    palabras: list[str] = separar_palabras(texto)
    frecuencias: dict[str, int] = contar_palabras(palabras)

    palabras_unicas: list[str] = list(dict.fromkeys(palabras))

    print("Palabras:", palabras)
    print("Frecuencias:", frecuencias)
    print("Palabras sin duplicados:", palabras_unicas)
    print("Repetidas:", obtener_repetidas(frecuencias))
    print("Más repetida:", obtener_mas_repetida(frecuencias))
    print("Más larga:", obtener_mas_larga(palabras))
    print("Total de palabras:", len(palabras))
    print("Palabras diferentes:", len(set(palabras)))
    print("Más de cuatro caracteres:", filtrar_longitud(palabras, 4))

    ordenadas: list[str] = sorted(palabras)
    print("Orden alfabético:", ordenadas)
    print("Tres primeras:", palabras[:3])
    print("Tres últimas:", palabras[-3:])

    comunes, exclusivas = comparar_textos(
        texto, "Python permite crear programas sencillos"
    )
    print("Palabras comunes:", comunes)
    print("Exclusivas del primer texto:", exclusivas)

    if "python" in palabras:
        print("Python aparece en la lista.")
    if "java" not in palabras:
        print("Java no aparece en la lista.")

    print("Apariciones de Python:", palabras.count("python"))
    print("Primera posición de Python:", palabras.index("python"))


if __name__ == "__main__":
    main()
