"""Módulo de matrices, rejillas, salas, aparcamientos y operaciones bidimensionales."""

import random


# Crea una matriz rectangular con filas independientes inicializadas a un mismo valor.
def crear_matriz(filas: int, columnas: int, valor_inicial: int = 0) -> list[list[int]]:
    """Construye una matriz de filas x columnas sin referencias compartidas."""
    if filas <= 0 or columnas <= 0:
        raise ValueError("El número de filas y columnas debe ser mayor que cero.")

    matriz: list[list[int]] = [
        [valor_inicial for _ in range(columnas)]
        for _ in range(filas)
    ]
    return matriz


# Crea una matriz rectangular con un valor fijo repetido usando bucles while.
def crear_matriz_constante(filas: int, columnas: int, valor: int) -> list[list[int]]:
    """Construye una matriz de filas x columnas rellena con un valor fijo."""
    if filas <= 0 or columnas <= 0:
        raise ValueError("Filas y columnas deben ser mayores que cero.")

    matriz: list[list[int]] = []
    fila_idx: int = 0

    while fila_idx < filas:
        fila: list[int] = []
        col_idx: int = 0
        while col_idx < columnas:
            fila.append(valor)
            col_idx += 1
        matriz.append(fila)
        fila_idx += 1

    return matriz


# Construye una matriz con números consecutivos empezando en inicio (1, 2, 3... por defecto).
def crear_matriz_consecutiva(filas: int, columnas: int, inicio: int = 1) -> list[list[int]]:
    """Genera una matriz rellena secuencialmente por filas sin usar random."""
    if filas <= 0 or columnas <= 0:
        raise ValueError("Filas y columnas deben ser mayores que cero.")

    matriz: list[list[int]] = []
    actual: int = inicio
    f: int

    for f in range(filas):
        fila: list[int] = []
        c: int
        for c in range(columnas):
            fila.append(actual)
            actual += 1
        matriz.append(fila)

    return matriz


# Construye una matriz cuadrada identidad (1 en diagonal principal, 0 en el resto).
def crear_matriz_identidad(tamano: int) -> list[list[int]]:
    """Crea una matriz cuadrada de tamano x tamano con 1 en la diagonal y 0 fuera."""
    if tamano <= 0:
        raise ValueError("El tamaño debe ser mayor que cero.")

    identidad: list[list[int]] = []
    i: int
    j: int

    for i in range(tamano):
        fila: list[int] = []
        for j in range(tamano):
            if i == j:
                fila.append(1)
            else:
                fila.append(0)
        identidad.append(fila)

    return identidad


# Genera una matriz de filas x columnas rellena aleatoriamente con valores entre min_val y max_val.
def crear_rejilla_aleatoria(
    filas: int,
    columnas: int,
    min_val: int = 0,
    max_val: int = 1
) -> list[list[int]]:
    """Crea una nueva matriz independiente con enteros aleatorios."""
    if filas <= 0 or columnas <= 0:
        raise ValueError("Filas y columnas deben ser mayores que cero.")
    if min_val > max_val:
        raise ValueError("min_val no puede ser mayor que max_val.")

    rejilla: list[list[int]] = []
    idx_fila: int
    for idx_fila in range(filas):
        fila_actual: list[int] = []
        idx_col: int
        for idx_col in range(columnas):
            aleatorio: int = random.randint(min_val, max_val)
            fila_actual.append(aleatorio)
        rejilla.append(fila_actual)

    return rejilla


# Crea una matriz de plantas por plazas con estados aleatorios (0 libre, 1 ocupado).
def crear_parking(plantas: int, plazas: int) -> list[list[int]]:
    """Crea una matriz de plantas x plazas rellena aleatoriamente con 0 y 1."""
    matriz_parking: list[list[int]] = crear_rejilla_aleatoria(plantas, plazas, 0, 1)
    return matriz_parking


# Obtiene el número de filas y columnas de una matriz.
def obtener_dimensiones(matriz: list[list[int]]) -> tuple[int, int]:
    """Devuelve una tupla con (filas, columnas)."""
    num_filas: int = len(matriz)
    num_columnas: int = len(matriz[0]) if num_filas > 0 else 0
    return (num_filas, num_columnas)


# Muestra una matriz alineada en pantalla fila por fila.
def mostrar_matriz(matriz: list[list[int]]) -> None:
    """Imprime los elementos de la matriz alineados por columnas."""
    fila: list[int]
    for fila in matriz:
        celdas: list[str] = [f"{valor:4d}" for valor in fila]
        print(" ".join(celdas))


# Muestra el mapa del aparcamiento usando 'L' para libre (0) y 'X' para ocupado (1).
def mostrar_parking(parking: list[list[int]]) -> None:
    """Imprime cada planta del aparcamiento separando las plazas con espacios."""
    planta: list[int]
    for planta in parking:
        simbolos: list[str] = []
        estado: int
        for estado in planta:
            if estado == 0:
                simbolos.append("L")
            else:
                simbolos.append("X")
        print(" ".join(simbolos))


# Muestra una matriz convirtiendo cada valor numérico mediante un diccionario de símbolos.
def mostrar_rejilla_simbolos(rejilla: list[list[int]], simbolos: dict[int, str]) -> None:
    """Imprime cada fila separada por espacios usando los símbolos indicados."""
    fila: list[int]
    for fila in rejilla:
        celdas_texto: list[str] = []
        celda: int
        for celda in fila:
            simbolo: str = simbolos.get(celda, str(celda))
            celdas_texto.append(simbolo)
        print(" ".join(celdas_texto))


# Recorre la matriz mostrando posición (fila, col) y valor usando enumerate().
def mostrar_con_coordenadas(matriz: list[list[int]]) -> None:
    """Muestra cada elemento junto a sus índices (fila, columna)."""
    idx_f: int
    fila: list[int]
    for idx_f, fila in enumerate(matriz):
        idx_c: int
        valor: int
        for idx_c, valor in enumerate(fila):
            print(f"({idx_f}, {idx_c}) -> {valor}")


# Muestra la matriz con formato de tabla numerada de filas y columnas.
def mostrar_tabla_numerada(matriz: list[list[int]]) -> None:
    """Imprime la matriz alineada con cabecera de columnas."""
    filas: int
    columnas: int
    filas, columnas = obtener_dimensiones(matriz)
    if filas == 0 or columnas == 0:
        print("Matriz vacía.")
        return

    cabecera: str = "Fila\\Col | " + " ".join(f"C{c:2d}" for c in range(columnas))
    print(cabecera)
    print("-" * len(cabecera))

    idx_f: int
    fila: list[int]
    for idx_f, fila in enumerate(matriz):
        celdas: str = " ".join(f"{val:3d}" for val in fila)
        print(f"F{idx_f:7d} | {celdas}")


# Calcula la suma de cada fila de una matriz.
def sumar_filas(matriz: list[list[int]]) -> list[int]:
    """Devuelve una lista con la suma total de cada fila."""
    totales_filas: list[int] = [sum(fila) for fila in matriz]
    return totales_filas


# Calcula la suma de cada columna de una matriz.
def sumar_columnas(matriz: list[list[int]]) -> list[int]:
    """Devuelve una lista con la suma total de cada columna."""
    num_filas: int
    num_columnas: int
    num_filas, num_columnas = obtener_dimensiones(matriz)

    if num_filas == 0 or num_columnas == 0:
        vacia: list[int] = []
        return vacia

    totales_columnas: list[int] = []
    col: int
    for col in range(num_columnas):
        suma_col: int = 0
        fila_idx: int
        for fila_idx in range(num_filas):
            suma_col += matriz[fila_idx][col]
        totales_columnas.append(suma_col)

    return totales_columnas


# Calcula la media de los elementos de una fila concreta de una matriz.
def media_de_fila(matriz: list[list[float]], indice_fila: int) -> float:
    """Devuelve el promedio de los valores de la fila indicada."""
    if indice_fila < 0 or indice_fila >= len(matriz):
        raise ValueError("Índice de fila fuera de rango.")
    fila: list[float] = matriz[indice_fila]
    if len(fila) == 0:
        raise ValueError("La fila está vacía.")
    promedio: float = sum(fila) / len(fila)
    return promedio


# Devuelve el índice de la fila con mayor suma y dicho total máximo.
def fila_con_mayor_suma(matriz: list[list[int]]) -> tuple[int, int]:
    """Devuelve (indice_fila, suma_maxima) de la fila cuya suma sea mayor."""
    if len(matriz) == 0:
        raise ValueError("La matriz está vacía.")

    sumas: list[int] = sumar_filas(matriz)
    mejor_idx: int = 0
    mejor_suma: int = sumas[0]
    idx: int
    total: int

    for idx, total in enumerate(sumas):
        if total > mejor_suma:
            mejor_suma = total
            mejor_idx = idx

    return mejor_idx, mejor_suma


# Busca todas las coordenadas (fila, columna) donde aparece un valor buscado.
def buscar_valor_matriz(matriz: list[list[int]], buscado: int) -> list[tuple[int, int]]:
    """Devuelve las posiciones (fila, columna) donde se encuentra el valor."""
    posiciones: list[tuple[int, int]] = []
    idx_fila: int
    fila: list[int]
    for idx_fila, fila in enumerate(matriz):
        idx_col: int
        valor: int
        for idx_col, valor in enumerate(fila):
            if valor == buscado:
                posiciones.append((idx_fila, idx_col))

    return posiciones


# Cuenta cuántas veces aparece un valor en la matriz y devuelve todas sus posiciones (f, c).
def buscar_y_contar_valor(matriz: list[list[int]], objetivo: int) -> tuple[int, list[tuple[int, int]]]:
    """Devuelve (veces_encontrado, lista_de_coordenadas_fc)."""
    veces: int = 0
    posiciones: list[tuple[int, int]] = []
    f: int
    fila: list[int]

    for f, fila in enumerate(matriz):
        c: int
        valor: int
        for c, valor in enumerate(fila):
            if valor == objetivo:
                veces += 1
                posiciones.append((f, c))

    return veces, posiciones


# Cuenta cuántas celdas de la matriz coinciden con un valor dado sin modificar la matriz.
def contar_valor_rejilla(rejilla: list[list[int]], valor_buscado: int) -> int:
    """Devuelve el número total de apariciones de valor_buscado en la matriz."""
    total: int = 0
    fila: list[int]
    for fila in rejilla:
        celda: int
        for celda in fila:
            if celda == valor_buscado:
                total += 1
    return total


# Cuenta cuántas plazas libres (valor 0) hay en todo el aparcamiento.
def contar_plazas_libres(parking: list[list[int]]) -> int:
    """Devuelve el número total de plazas libres sin modificar la matriz."""
    libres: int = contar_valor_rejilla(parking, 0)
    return libres


# Intenta cambiar una celda (coordenadas base 1) de valor_libre a valor_ocupado.
def ocupar_celda_base_uno(
    rejilla: list[list[int]],
    fila_uno: int,
    columna_uno: int,
    valor_libre: int = 0,
    valor_ocupado: int = 1
) -> bool:
    """Marca la celda como ocupada si está libre; devuelve True si se ocupa, False si no."""
    idx_fila: int = fila_uno - 1
    idx_col: int = columna_uno - 1

    if idx_fila < 0 or idx_fila >= len(rejilla):
        raise ValueError("Fila fuera de rango.")
    if idx_col < 0 or idx_col >= len(rejilla[idx_fila]):
        raise ValueError("Columna fuera de rango.")

    ocupada_ok: bool = False
    if rejilla[idx_fila][idx_col] == valor_libre:
        rejilla[idx_fila][idx_col] = valor_ocupado
        ocupada_ok = True

    return ocupada_ok


# Ocupa una plaza (planta y plaza numeradas desde 1) si está libre; devuelve True si se ocupó.
def ocupar_plaza(parking: list[list[int]], planta: int, plaza: int) -> bool:
    """Marca la plaza como ocupada (1) si está libre (0) y devuelve el resultado."""
    ocupada: bool = ocupar_celda_base_uno(parking, planta, plaza, 0, 1)
    return ocupada


# Modifica una posición (f, c) devolviendo una copia nueva de la matriz sin mutar el original.
def modificar_en_copia(
    matriz: list[list[int]],
    fila_idx: int,
    col_idx: int,
    nuevo_valor: int
) -> list[list[int]]:
    """Devuelve una nueva matriz con matriz[fila_idx][col_idx] actualizada."""
    if fila_idx < 0 or fila_idx >= len(matriz):
        raise ValueError("Índice de fila fuera de rango.")
    if col_idx < 0 or col_idx >= len(matriz[fila_idx]):
        raise ValueError("Índice de columna fuera de rango.")

    copia_matriz: list[list[int]] = []
    fila_actual: list[int]
    for fila_actual in matriz:
        copia_matriz.append(fila_actual.copy())

    copia_matriz[fila_idx][col_idx] = nuevo_valor
    return copia_matriz


# Devuelve la matriz traspuesta (intercambia filas y columnas) sin modificar la original.
def trasponer_matriz(matriz: list[list[int]]) -> list[list[int]]:
    """Construye y devuelve una nueva matriz con filas y columnas intercambiadas."""
    num_filas: int = len(matriz)
    if num_filas == 0:
        vacia: list[list[int]] = []
        return vacia

    num_columnas: int = len(matriz[0])
    traspuesta: list[list[int]] = []

    col: int
    for col in range(num_columnas):
        nueva_fila: list[int] = []
        fila_idx: int
        for fila_idx in range(num_filas):
            nueva_fila.append(matriz[fila_idx][col])
        traspuesta.append(nueva_fila)

    return traspuesta


# Extrae los elementos de la diagonal principal de una matriz cuadrada.
def obtener_diagonal_principal(matriz: list[list[int]]) -> list[int]:
    """Devuelve una lista con los elementos (i, i) de una matriz cuadrada."""
    dimension: int = len(matriz)
    fila_idx: int
    for fila_idx in range(dimension):
        if len(matriz[fila_idx]) != dimension:
            raise ValueError("La matriz debe ser cuadrada para tener diagonal principal.")

    diagonal: list[int] = []
    idx: int
    for idx in range(dimension):
        diagonal.append(matriz[idx][idx])

    return diagonal


# Encuentra el valor máximo y su primera posición (fila, columna) en una matriz.
def maximo_con_posicion(matriz: list[list[int]]) -> tuple[int, tuple[int, int]]:
    """Devuelve (valor_maximo, (fila, columna)) de una matriz no vacía."""
    if len(matriz) == 0 or len(matriz[0]) == 0:
        raise ValueError("La matriz está vacía.")

    mayor_valor: int = matriz[0][0]
    posicion_mayor: tuple[int, int] = (0, 0)

    idx_fila: int
    fila: list[int]
    for idx_fila, fila in enumerate(matriz):
        idx_col: int
        valor: int
        for idx_col, valor in enumerate(fila):
            if valor > mayor_valor:
                mayor_valor = valor
                posicion_mayor = (idx_fila, idx_col)

    return mayor_valor, posicion_mayor


# Calcula la suma de la diagonal principal y la diagonal secundaria de una matriz cuadrada.
def sumar_diagonales_cuadrada(matriz: list[list[int]]) -> tuple[int, int]:
    """Devuelve (suma_diagonal_principal, suma_diagonal_secundaria)."""
    n: int = len(matriz)
    if n == 0:
        raise ValueError("La matriz está vacía.")

    fila_idx: int
    for fila_idx in range(n):
        if len(matriz[fila_idx]) != n:
            raise ValueError("La matriz debe ser cuadrada.")

    suma_principal: int = 0
    suma_secundaria: int = 0
    i: int

    for i in range(n):
        suma_principal += matriz[i][i]
        suma_secundaria += matriz[i][n - 1 - i]

    return suma_principal, suma_secundaria


# Comprueba si una matriz cuadrada es simétrica respecto a su diagonal principal (M[i][j] == M[j][i]).
def es_matriz_simetrica(matriz: list[list[int]]) -> bool:
    """Devuelve True si la matriz es cuadrada y simétrica respecto a su diagonal principal."""
    n: int = len(matriz)
    if n == 0:
        return True

    fila_idx: int
    for fila_idx in range(n):
        if len(matriz[fila_idx]) != n:
            return False

    simetrica: bool = True
    i: int
    j: int

    for i in range(n):
        for j in range(i + 1, n):
            if matriz[i][j] != matriz[j][i]:
                simetrica = False

    return simetrica


# Suma únicamente los elementos situados en el borde exterior de una matriz no vacía.
def sumar_borde_matriz(matriz: list[list[int]]) -> int:
    """Devuelve la suma de primera fila, última fila, primera columna y última columna."""
    num_filas: int = len(matriz)
    if num_filas == 0:
        raise ValueError("La matriz está vacía.")
    num_cols: int = len(matriz[0])
    if num_cols == 0:
        raise ValueError("La matriz no tiene columnas.")

    total_borde: int = 0
    i: int
    j: int

    for i in range(num_filas):
        for j in range(num_cols):
            es_borde: bool = (
                i == 0 or i == num_filas - 1 or j == 0 or j == num_cols - 1
            )
            if es_borde:
                total_borde += matriz[i][j]

    return total_borde


# Invierte el orden de cada fila de izquierda a derecha (espejo horizontal) sin mutar la original.
def reflejar_horizontalmente(matriz: list[list[int]]) -> list[list[int]]:
    """Devuelve una nueva matriz con cada fila invertida."""
    reflejada: list[list[int]] = []
    fila: list[int]

    for fila in matriz:
        fila_invertida: list[int] = fila[::-1]
        reflejada.append(fila_invertida)

    return reflejada


# Cuenta cuántos vecinos ortogonales (arriba, abajo, izquierda, derecha) coinciden con un valor.
def contar_vecinos_ortogonales(
    matriz: list[list[int]],
    fila_idx: int,
    col_idx: int,
    valor_objetivo: int
) -> int:
    """Cuenta vecinos en 4 direcciones (base 0) que sean iguales a valor_objetivo."""
    num_filas: int = len(matriz)
    if num_filas == 0 or fila_idx < 0 or fila_idx >= num_filas:
        raise ValueError("Fila fuera de rango.")
    num_cols: int = len(matriz[fila_idx])
    if col_idx < 0 or col_idx >= num_cols:
        raise ValueError("Columna fuera de rango.")

    desplazamientos: list[tuple[int, int]] = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    coincidencias: int = 0
    df: int
    dc: int

    for df, dc in desplazamientos:
        nf: int = fila_idx + df
        nc: int = col_idx + dc
        if 0 <= nf < num_filas and 0 <= nc < len(matriz[nf]):
            if matriz[nf][nc] == valor_objetivo:
                coincidencias += 1

    return coincidencias


# Calcula el porcentaje de ocupación de una matriz donde 0 es libre y 1 es ocupado.
def calcular_porcentaje_ocupacion(matriz: list[list[int]], valor_ocupado: int = 1) -> float:
    """Devuelve el porcentaje (0.0 a 100.0) de celdas ocupadas en la matriz."""
    total_celdas: int = 0
    ocupadas: int = 0
    fila: list[int]

    for fila in matriz:
        celda: int
        for celda in fila:
            total_celdas += 1
            if celda == valor_ocupado:
                ocupadas += 1

    if total_celdas == 0:
        raise ValueError("La matriz no contiene celdas.")

    porcentaje: float = (ocupadas / total_celdas) * 100.0
    return porcentaje


# Comprueba si existe al menos una butaca libre contigua (dos ceros seguidos) en una misma fila.
def hay_dos_libres_juntas_en_fila(
    matriz: list[list[int]],
    fila_uno: int,
    valor_libre: int = 0
) -> bool:
    """Devuelve True si en la fila indicada (base 1) hay dos posiciones libres consecutivas."""
    idx_fila: int = fila_uno - 1
    if idx_fila < 0 or idx_fila >= len(matriz):
        raise ValueError("Número de fila fuera de rango.")

    fila: list[int] = matriz[idx_fila]
    juntas: bool = False
    col: int

    for col in range(len(fila) - 1):
        if fila[col] == valor_libre and fila[col + 1] == valor_libre:
            juntas = True

    return juntas


# Calcula la temperatura media de cada día (filas) y el día con temperatura máxima global.
def analizar_temperaturas_semanales(
    temperaturas: list[list[float]]
) -> tuple[list[float], int, float]:
    """Devuelve (medias_por_fila, indice_dia_mas_caluroso, temp_maxima)."""
    if len(temperaturas) == 0:
        raise ValueError("La matriz de temperaturas está vacía.")

    medias_dias: list[float] = []
    dia_max: int = 0
    temp_max: float = temperaturas[0][0]

    idx_dia: int
    lecturas_dia: list[float]
    for idx_dia, lecturas_dia in enumerate(temperaturas):
        if len(lecturas_dia) == 0:
            raise ValueError(f"El día {idx_dia} no tiene lecturas.")

        media_dia: float = sum(lecturas_dia) / len(lecturas_dia)
        medias_dias.append(media_dia)

        temp_actual: float
        for temp_actual in lecturas_dia:
            if temp_actual > temp_max:
                temp_max = temp_actual
                dia_max = idx_dia

    return medias_dias, dia_max, temp_max


# Actualiza el stock de un producto en una matriz (filas = productos, columnas = almacenes).
def actualizar_stock_almacen(
    stock: list[list[int]],
    fila_producto_uno: int,
    col_almacen_uno: int,
    variacion: int
) -> int:
    """Suma o resta unidades al stock (base 1); impide stock negativo y devuelve el nuevo valor."""
    idx_prod: int = fila_producto_uno - 1
    idx_alm: int = col_almacen_uno - 1

    if idx_prod < 0 or idx_prod >= len(stock):
        raise ValueError("Producto fuera de rango.")
    if idx_alm < 0 or idx_alm >= len(stock[idx_prod]):
        raise ValueError("Almacén fuera de rango.")

    nuevo_stock: int = stock[idx_prod][idx_alm] + variacion
    if nuevo_stock < 0:
        raise ValueError("El stock resultante no puede ser negativo.")

    stock[idx_prod][idx_alm] = nuevo_stock
    return nuevo_stock


# Calcula el promedio de cada alumno (filas) sobre distintas evaluaciones (columnas).
def calcular_promedios_por_fila(matriz_notas: list[list[float]]) -> list[float]:
    """Devuelve una lista con la nota media de cada fila."""
    promedios: list[float] = []
    fila_notas: list[float]

    for fila_notas in matriz_notas:
        if len(fila_notas) == 0:
            raise ValueError("Una de las filas de notas está vacía.")
        media: float = sum(fila_notas) / len(fila_notas)
        promedios.append(media)

    return promedios


# Aplana una matriz en una sola lista filtrando por condición y ordenando el resultado.
def aplanar_filtrar_y_ordenar(
    matriz: list[list[int]],
    umbral: int,
    descendente: bool = False
) -> list[int]:
    """Extrae valores >= umbral de toda la matriz y devuelve una lista ordenada."""
    extraidos: list[int] = [
        valor
        for fila in matriz
        for valor in fila
        if valor >= umbral
    ]
    ordenada: list[int] = sorted(extraidos, reverse=descendente)
    return ordenada