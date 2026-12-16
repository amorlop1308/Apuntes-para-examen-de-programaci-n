"""Análisis de cuadrícula térmica con validación segura (ValueError) y menú de opciones."""


# Solicita un entero positivo (> 0) controlando ValueError sin usar while True ni break.
def pedir_entero_positivo(mensaje: str, maximo_intentos: int = 5) -> int:
    """Lee un entero > 0 reintentando hasta maximo_intentos; lanza ValueError si se agotan."""
    if maximo_intentos <= 0:
        raise ValueError("El número máximo de intentos debe ser mayor que cero.")

    intento: int = 0
    valor_valido: int = 0
    encontrado: bool = False

    while intento < maximo_intentos and not encontrado:
        texto: str = input(mensaje).strip()
        try:
            candidato: int = int(texto)
            if candidato > 0:
                valor_valido = candidato
                encontrado = True
            else:
                print("Error: debes introducir un número entero mayor que cero.")
        except ValueError:
            print("Error: entrada no válida, introduce un número entero.")
        intento += 1

    if not encontrado:
        raise ValueError("Se superó el número máximo de intentos válidos.")

    return valor_valido


# Solicita una lista de números decimales (acepta coma o punto) controlando ValueError.
def pedir_lista_floats_segura(mensaje: str, maximo_intentos: int = 5) -> list[float]:
    """Lee floats separados por espacios o comas; reintenta si hay algún dato inválido."""
    if maximo_intentos <= 0:
        raise ValueError("El número máximo de intentos debe ser mayor que cero.")

    intento: int = 0
    resultado_lista: list[float] = []
    lectura_ok: bool = False

    while intento < maximo_intentos and not lectura_ok:
        entrada: str = input(mensaje).strip().replace(",", ".")
        if entrada == "":
            print("Error: no puedes dejar la secuencia vacía.")
        else:
            partes: list[str] = entrada.split()
            numeros_temp: list[float] = []
            error_parcial: bool = False
            parte: str
            for parte in partes:
                try:
                    numero_float: float = float(parte)
                    numeros_temp.append(numero_float)
                except ValueError:
                    error_parcial = True

            if error_parcial:
                print("Error: todos los elementos deben ser números decimales válidos.")
            else:
                resultado_lista = numeros_temp
                lectura_ok = True
        intento += 1

    if not lectura_ok:
        raise ValueError("No se pudo obtener una secuencia válida de números.")

    return resultado_lista


# Construye una matriz rectangular de lecturas a partir de una lista plana y un número de columnas.
def reconstruir_matriz_lecturas(
    lecturas: list[float],
    num_columnas: int
) -> list[list[float]]:
    """Convierte una lista plana en matriz de filas x num_columnas; valida longitud exacta."""
    if num_columnas <= 0:
        raise ValueError("El número de columnas debe ser mayor que cero.")
    if len(lecturas) == 0 or len(lecturas) % num_columnas != 0:
        raise ValueError("La cantidad de lecturas no es múltiplo válido de las columnas.")

    matriz: list[list[float]] = []
    num_filas: int = len(lecturas) // num_columnas
    fila_idx: int = 0

    while fila_idx < num_filas:
        inicio: int = fila_idx * num_columnas
        fin: int = inicio + num_columnas
        fila_actual: list[float] = [float(val) for val in lecturas[inicio:fin]]
        matriz.append(fila_actual)
        fila_idx += 1

    return matriz


# Identifica las coordenadas (fila, col) estrictamente mayores que todos sus vecinos ortogonales.
def detectar_maximos_locales(matriz: list[list[float]]) -> list[tuple[int, int, float]]:
    """Devuelve [(fila, col, valor)] de celdas mayores que sus vecinos arriba/abajo/izq/der."""
    if len(matriz) == 0 or len(matriz[0]) == 0:
        raise ValueError("La matriz de lecturas está vacía.")

    num_filas: int = len(matriz)
    desplazamientos: list[tuple[int, int]] = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    picos: list[tuple[int, int, float]] = []

    f: int
    fila: list[float]
    for f, fila in enumerate(matriz):
        c: int
        valor_actual: float
        for c, valor_actual in enumerate(fila):
            es_pico: bool = True
            df: int
            dc: int
            for df, dc in desplazamientos:
                nf: int = f + df
                nc: int = c + dc
                if 0 <= nf < num_filas and 0 <= nc < len(matriz[nf]):
                    if matriz[nf][nc] >= valor_actual:
                        es_pico = False
            if es_pico:
                picos.append((f, c, valor_actual))

    return picos


# Calcula la media por fila y devuelve la fila con mayor media junto a la lista de picos detectados.
def resumir_cuadricula_termica(
    matriz: list[list[float]]
) -> tuple[list[float], int, list[tuple[int, int, float]]]:
    """Devuelve (medias_por_fila, indice_fila_mayor_media, picos_locales)."""
    if len(matriz) == 0:
        raise ValueError("La matriz no puede estar vacía.")

    medias_filas: list[float] = []
    fila: list[float]
    for fila in matriz:
        if len(fila) == 0:
            raise ValueError("Existe una fila vacía en la matriz.")
        media_actual: float = sum(fila) / len(fila)
        medias_filas.append(media_actual)

    mejor_fila_idx: int = 0
    mejor_media: float = medias_filas[0]
    idx: int
    media_val: float
    for idx, media_val in enumerate(medias_filas):
        if media_val > mejor_media:
            mejor_media = media_val
            mejor_fila_idx = idx

    picos_locales: list[tuple[int, int, float]] = detectar_maximos_locales(matriz)
    return medias_filas, mejor_fila_idx, picos_locales


# Muestra el menú de operaciones del ejercicio 1 y lee una opción válida entre 0 y 3.
def pedir_opcion_termica() -> int:
    """Imprime el menú del ejercicio 1 y devuelve la opción elegida (0 para salir)."""
    print("\n=== MENÚ SENSORES TÉRMICOS ===")
    print("1. Mostrar medias por fila y fila más cálida")
    print("2. Detectar picos locales")
    print("3. Mostrar todo el diagnóstico")
    print("0. Salir")

    opcion_elegida: int = -1
    opcion_valida: bool = False
    intentos: int = 0

    while intentos < 5 and not opcion_valida:
        texto_op: str = input("Elige una opción (0-3): ").strip()
        try:
            num_op: int = int(texto_op)
            if 0 <= num_op <= 3:
                opcion_elegida = num_op
                opcion_valida = True
            else:
                print("Error: la opción debe estar entre 0 y 3.")
        except ValueError:
            print("Error: introduce un número entero para la opción.")
        intentos += 1

    if not opcion_valida:
        raise ValueError("Demasiados intentos inválidos al elegir opción.")

    return opcion_elegida


# Coordina la entrada de datos y la ejecución del menú del ejercicio 1 controlando ValueError.
def main() -> None:
    """Ejecuta el flujo completo del ejercicio 1 con control de excepciones."""
    try:
        num_cols: int = pedir_entero_positivo("Columnas de la cuadrícula: ")
        lecturas: list[float] = pedir_lista_floats_segura("Lecturas separadas por espacios: ")
        rejilla: list[list[float]] = reconstruir_matriz_lecturas(lecturas, num_cols)
        medias: list[float]
        fila_top: int
        picos: list[tuple[int, int, float]]
        medias, fila_top, picos = resumir_cuadricula_termica(rejilla)

        opcion: int = pedir_opcion_termica()
        if opcion == 1:
            idx_f: int
            m_val: float
            for idx_f, m_val in enumerate(medias):
                print(f"Fila {idx_f}: media = {m_val:.2f}")
            print(f"Fila con mayor media: {fila_top}")
        elif opcion == 2:
            print(f"Picos locales (fila, col, valor): {picos}")
        elif opcion == 3:
            idx_f2: int
            m_val2: float
            for idx_f2, m_val2 in enumerate(medias):
                print(f"Fila {idx_f2}: media = {m_val2:.2f}")
            print(f"Fila con mayor media: {fila_top}")
            print(f"Picos locales (fila, col, valor): {picos}")
        else:
            print("Saliendo del análisis térmico.")
    except ValueError as err:
        print(f"Error controlado: {err}")


if __name__ == "__main__":
    main()