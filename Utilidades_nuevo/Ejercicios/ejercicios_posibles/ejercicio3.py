"""Análisis de matrices cuadradas con lectura validada de filas y menú de consulta."""


# Valida que la matriz sea no vacía y cuadrada (N x N) y devuelve su dimensión N.
def validar_y_obtener_orden(matriz: list[list[int]]) -> int:
    """Devuelve N si matriz es cuadrada no vacía; lanza ValueError en caso contrario."""
    orden: int = len(matriz)
    if orden == 0:
        raise ValueError("La matriz no puede estar vacía.")

    fila: list[int]
    for fila in matriz:
        if len(fila) != orden:
            raise ValueError("Todas las filas deben tener longitud igual al número de filas.")

    return orden


# Lee una matriz cuadrada de orden N pidiendo fila por fila y validando con ValueError.
def pedir_matriz_cuadrada(orden: int, max_intentos: int = 4) -> list[list[int]]:
    """Solicita orden filas de orden enteros cada una y devuelve la matriz cuadrada."""
    if orden <= 0:
        raise ValueError("El orden de la matriz debe ser mayor que cero.")
    if max_intentos <= 0:
        raise ValueError("El número máximo de intentos debe ser positivo.")

    matriz_construida: list[list[int]] = []
    fila_num: int = 0

    while fila_num < orden:
        intento: int = 0
        fila_ok: bool = False
        fila_valores: list[int] = []

        while intento < max_intentos and not fila_ok:
            texto_fila: str = input(
                f"Introduce {orden} enteros para la fila {fila_num + 1} (separados por espacios): "
            ).strip()
            partes: list[str] = texto_fila.split()
            if len(partes) != orden:
                print(f"Error: debes introducir exactamente {orden} enteros.")
            else:
                convertidos: list[int] = []
                error_num: bool = False
                parte: str
                for parte in partes:
                    try:
                        valor_int: int = int(parte)
                        convertidos.append(valor_int)
                    except ValueError:
                        error_num = True

                if error_num:
                    print("Error: todos los valores de la fila deben ser enteros.")
                else:
                    fila_valores = convertidos
                    fila_ok = True
            intento += 1

        if not fila_ok:
            raise ValueError(f"No se pudo validar la fila {fila_num + 1}.")

        matriz_construida.append(fila_valores)
        fila_num += 1

    validar_y_obtener_orden(matriz_construida)
    return matriz_construida


# Calcula sumas de diagonal principal, diagonal secundaria y sumas de cada fila y columna.
def analizar_sumas_estructurales(
    matriz: list[list[int]]
) -> dict[str, object]:
    """Devuelve diagonales, sumas por fila y sumas por columna de una matriz cuadrada."""
    n: int = validar_y_obtener_orden(matriz)

    diag_principal: int = 0
    diag_secundaria: int = 0
    i: int
    for i in range(n):
        diag_principal += matriz[i][i]
        diag_secundaria += matriz[i][n - 1 - i]

    sumas_filas: list[int] = [sum(fila) for fila in matriz]
    sumas_cols: list[int] = []
    col: int
    for col in range(n):
        total_c: int = 0
        fila_idx: int
        for fila_idx in range(n):
            total_c += matriz[fila_idx][col]
        sumas_cols.append(total_c)

    es_simetrica: bool = True
    f: int
    c: int
    for f in range(n):
        for c in range(f + 1, n):
            if matriz[f][c] != matriz[c][f]:
                es_simetrica = False

    datos: dict[str, object] = {
        "orden": n,
        "diag_principal": diag_principal,
        "diag_secundaria": diag_secundaria,
        "sumas_filas": sumas_filas,
        "sumas_columnas": sumas_cols,
        "simetrica": es_simetrica,
    }
    return datos


# Construye una lista de tuplas (indice_fila, lista_filtrada) con valores >= umbral por fila.
def extraer_filas_filtradas(
    matriz: list[list[int]],
    umbral: int
) -> list[tuple[int, list[int]]]:
    """Devuelve [(idx_fila, [valores >= umbral])] sin mutar la matriz original."""
    validar_y_obtener_orden(matriz)
    resultado: list[tuple[int, list[int]]] = []

    idx_f: int
    fila: list[int]
    for idx_f, fila in enumerate(matriz):
        filtrados_fila: list[int] = [elem for elem in fila if elem >= umbral]
        resultado.append((idx_f, filtrados_fila))

    return resultado


# Muestra el menú de análisis matricial y devuelve una opción válida entre 0 y 3.
def pedir_opcion_matriz() -> int:
    """Imprime las opciones del ejercicio 3 y devuelve una opción entera en [0, 3]."""
    print("\n=== MENÚ MATRIZ CUADRADA ===")
    print("1. Ver diagonales y simetría")
    print("2. Ver sumas por fila y por columna")
    print("3. Ver filas filtradas por umbral")
    print("0. Salir")

    opcion: int = 0
    ok: bool = False
    intentos: int = 0

    while intentos < 5 and not ok:
        texto: str = input("Elige opción (0-3): ").strip()
        try:
            num: int = int(texto)
            if 0 <= num <= 3:
                opcion = num
                ok = True
            else:
                print("Error: opción fuera de rango (0-3).")
        except ValueError:
            print("Error: debes escribir un número entero.")
        intentos += 1

    if not ok:
        raise ValueError("Opción inválida tras varios intentos.")

    return opcion


# Coordina la lectura de matriz cuadrada, análisis y selección de salida con ValueError.
def main() -> None:
    """Ejecuta el ejercicio 3 completo manejando errores de entrada y rango."""
    try:
        texto_orden: str = input("Orden N de la matriz cuadrada (ej. 3): ").strip()
        orden: int = int(texto_orden)
        matriz: list[list[int]] = pedir_matriz_cuadrada(orden)

        texto_umbral: str = input("Umbral entero para filtrar filas: ").strip()
        umbral: int = int(texto_umbral)

        informe: dict[str, object] = analizar_sumas_estructurales(matriz)
        filtradas: list[tuple[int, list[int]]] = extraer_filas_filtradas(matriz, umbral)

        opcion: int = pedir_opcion_matriz()
        if opcion == 1:
            print("Diagonal principal:", informe["diag_principal"])
            print("Diagonal secundaria:", informe["diag_secundaria"])
            print("¿Es simétrica?:", informe["simetrica"])
        elif opcion == 2:
            print("Sumas por fila:", informe["sumas_filas"])
            print("Sumas por columna:", informe["sumas_columnas"])
        elif opcion == 3:
            print("Filas filtradas (>= umbral):", filtradas)
        else:
            print("Saliendo del análisis matricial.")
    except ValueError as err:
        print(f"Error controlado: {err}")


if __name__ == "__main__":
    main()