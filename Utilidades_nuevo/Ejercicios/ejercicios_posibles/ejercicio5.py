"""Procesamiento de series numéricas con validación de entrada, umbral y menú."""


# Lee una lista de floats separada por espacios o comas controlando ValueError y reintentos.
def pedir_serie_floats(mensaje: str, max_intentos: int = 5) -> list[float]:
    """Solicita una serie de decimales y devuelve list[float]; lanza ValueError si falla."""
    if max_intentos <= 0:
        raise ValueError("El número de intentos debe ser mayor que cero.")

    intentos: int = 0
    valido: bool = False
    serie_ok: list[float] = []

    while intentos < max_intentos and not valido:
        texto: str = input(mensaje).strip().replace(",", ".")
        if texto == "":
            print("Error: la serie no puede estar vacía.")
        else:
            trozos: list[str] = texto.split()
            temp: list[float] = []
            fallo: bool = False
            trozo: str
            for trozo in trozos:
                try:
                    num: float = float(trozo)
                    temp.append(num)
                except ValueError:
                    fallo = True

            if fallo:
                print("Error: todos los elementos deben ser números decimales válidos.")
            else:
                serie_ok = temp
                valido = True
        intentos += 1

    if not valido:
        raise ValueError("No se pudo leer una serie válida tras varios intentos.")

    return serie_ok


# Lee un umbral decimal controlando ValueError y reintentos sin usar while True ni break.
def pedir_umbral_float(mensaje: str, max_intentos: int = 5) -> float:
    """Lee un número decimal para el umbral; lanza ValueError si se agotan los intentos."""
    if max_intentos <= 0:
        raise ValueError("El número de intentos debe ser mayor que cero.")

    intentos: int = 0
    valido: bool = False
    umbral_ok: float = 0.0

    while intentos < max_intentos and not valido:
        texto: str = input(mensaje).strip().replace(",", ".")
        try:
            umbral_ok = float(texto)
            valido = True
        except ValueError:
            print("Error: introduce un número decimal válido para el umbral.")
        intentos += 1

    if not valido:
        raise ValueError("No se pudo introducir un umbral válido.")

    return umbral_ok


# Combina dos series numéricas de igual longitud calculando diferencia absoluta y media por par.
def combinar_series_paralelas(
    serie_a: list[float],
    serie_b: list[float]
) -> list[tuple[float, float, float, float]]:
    """Devuelve [(a, b, diferencia_abs, media_par)] para cada posición."""
    if len(serie_a) != len(serie_b):
        raise ValueError("Ambas series deben tener la misma longitud.")
    if len(serie_a) == 0:
        raise ValueError("Las series no pueden estar vacías.")

    filas_combinadas: list[tuple[float, float, float, float]] = []
    val_a: float
    val_b: float

    for val_a, val_b in zip(serie_a, serie_b):
        dif_abs: float = abs(val_a - val_b)
        media_par: float = (val_a + val_b) / 2.0
        filas_combinadas.append((val_a, val_b, dif_abs, media_par))

    return filas_combinadas


# Separa las medias de cada par según un umbral y devuelve estadísticas de ambos grupos.
def analizar_medias_por_umbral(
    combinadas: list[tuple[float, float, float, float]],
    umbral: float
) -> dict[str, object]:
    """Clasifica media_par >= umbral vs < umbral y calcula agregados de cada grupo."""
    if len(combinadas) == 0:
        raise ValueError("La lista combinada está vacía.")

    altas: list[float] = []
    bajas: list[float] = []
    _a: float
    _b: float
    _dif: float
    media_p: float

    for _a, _b, _dif, media_p in combinadas:
        if media_p >= umbral:
            altas.append(media_p)
        else:
            bajas.append(media_p)

    media_altas: float = (sum(altas) / len(altas)) if len(altas) > 0 else 0.0
    media_bajas: float = (sum(bajas) / len(bajas)) if len(bajas) > 0 else 0.0

    informe: dict[str, object] = {
        "altas": altas,
        "bajas": bajas,
        "count_altas": len(altas),
        "count_bajas": len(bajas),
        "promedio_altas": round(media_altas, 2),
        "promedio_bajas": round(media_bajas, 2),
    }
    return informe


# Muestra el menú del ejercicio 5 y lee una opción válida entre 0 y 3.
def pedir_opcion_series() -> int:
    """Imprime las opciones del ejercicio 5 y devuelve una opción entera en [0, 3]."""
    print("\n=== MENÚ SERIES PARALELAS ===")
    print("1. Ver pares combinados (a, b, diferencia, media)")
    print("2. Ver grupos por umbral y promedios")
    print("3. Ver todo el análisis de series")
    print("0. Salir")

    opcion: int = 0
    ok: bool = False
    intentos: int = 0

    while intentos < 5 and not ok:
        texto: str = input("Selecciona opción (0-3): ").strip()
        try:
            cand: int = int(texto)
            if 0 <= cand <= 3:
                opcion = cand
                ok = True
            else:
                print("Error: la opción debe estar entre 0 y 3.")
        except ValueError:
            print("Error: introduce un número entero.")
        intentos += 1

    if not ok:
        raise ValueError("Opción inválida tras varios intentos.")

    return opcion


# Coordina la entrada de dos series, validación de longitudes, umbral y menú de salida.
def main() -> None:
    """Ejecuta el ejercicio 5 completo controlando ValueError y opciones."""
    try:
        s1: list[float] = pedir_serie_floats("Serie A (separada por espacios): ")
        s2: list[float] = pedir_serie_floats("Serie B (misma longitud): ")
        umbral: float = pedir_umbral_float("Umbral de media por par: ")

        combinadas: list[tuple[float, float, float, float]] = combinar_series_paralelas(s1, s2)
        resumen: dict[str, object] = analizar_medias_por_umbral(combinadas, umbral)

        opcion: int = pedir_opcion_series()
        if opcion == 1:
            print("Pares combinados:", combinadas)
        elif opcion == 2:
            print("Resumen por umbral:", resumen)
        elif opcion == 3:
            print("Pares combinados:", combinadas)
            print("Resumen por umbral:", resumen)
        else:
            print("Saliendo del análisis de series.")
    except ValueError as err:
        print(f"Error controlado: {err}")


if __name__ == "__main__":
    main()