"""Módulo de diccionarios, conjuntos (set), catálogos y emparejamientos."""


# Empareja elementos iguales usando un conjunto de pendientes sin modificar la lista original.
def emparejar_elementos(elementos: list[int]) -> tuple[list[int], set[int]]:
    """Devuelve (lista_de_parejas_formadas, conjunto_de_sin_pareja)."""
    pendientes: set[int] = set()
    parejas: list[int] = []

    elemento: int
    for elemento in elementos:
        if elemento in pendientes:
            pendientes.remove(elemento)
            parejas.append(elemento)
        else:
            pendientes.add(elemento)

    return parejas, pendientes


# Muestra las parejas ordenadas de menor a mayor, el total y los elementos sin pareja.
def mostrar_resultado_parejas(parejas: list[int], sin_pareja: set[int]) -> None:
    """Imprime las parejas formadas, el total y los elementos restantes ordenados."""
    parejas_ordenadas: list[int] = sorted(parejas)
    numero: int
    for numero in parejas_ordenadas:
        print(f"Pareja formada: ({numero}, {numero})")

    print(f"Parejas totales: {len(parejas_ordenadas)}")

    if len(sin_pareja) > 0:
        restantes_ordenados: list[int] = sorted(sin_pareja)
        texto_restantes: str = ", ".join(str(elem) for elem in restantes_ordenados)
        print(f"Elementos sin pareja: {texto_restantes}")
    else:
        print("No quedan elementos sin pareja")


# Rellena la matriz de cada entrada del diccionario (clave -> (filas, columnas, matriz)).
def inicializar_catalogo_rejillas(
    catalogo: dict[int, tuple[int, int, list[list[int]]]],
    min_val: int = 0,
    max_val: int = 1
) -> None:
    """Genera y guarda en el diccionario la matriz correspondiente a cada clave."""
    if min_val > max_val:
        raise ValueError("min_val no puede ser mayor que max_val.")

    clave: int
    datos: tuple[int, int, list[list[int]]]
    for clave, datos in catalogo.items():
        filas: int = datos[0]
        columnas: int = datos[1]
        if filas <= 0 or columnas <= 0:
            raise ValueError("Filas y columnas deben ser mayores que cero.")
        nueva_matriz: list[list[int]] = [
            [
                __import__("random").randint(min_val, max_val)
                for _ in range(columnas)
            ]
            for _ in range(filas)
        ]
        catalogo[clave] = (filas, columnas, nueva_matriz)


# Devuelve la referencia directa a la matriz almacenada para una clave dada.
def obtener_matriz_catalogo(
    catalogo: dict[int, tuple[int, int, list[list[int]]]],
    clave: int
) -> list[list[int]]:
    """Devuelve la matriz original de la entidad para conservar cambios en memoria."""
    if clave not in catalogo:
        raise ValueError(f"No existe el identificador {clave}.")
    matriz_actual: list[list[int]] = catalogo[clave][2]
    return matriz_actual


# Devuelve una lista con todas las claves ordenadas del catálogo.
def listar_claves_ordenadas(catalogo: dict[int, tuple[int, int, list[list[int]]]]) -> list[int]:
    """Devuelve las claves del diccionario ordenadas de menor a mayor."""
    claves: list[int] = sorted(catalogo.keys())
    return claves


# Calcula unión, intersección, diferencia y diferencia simétrica entre dos conjuntos de texto.
def comparar_conjuntos(conjunto_a: set[str], conjunto_b: set[str]) -> dict[str, set[str]]:
    """Devuelve las principales operaciones de teoría de conjuntos entre A y B."""
    resultado: dict[str, set[str]] = {
        "union": conjunto_a | conjunto_b,
        "interseccion": conjunto_a & conjunto_b,
        "solo_a": conjunto_a - conjunto_b,
        "diferencia_simetrica": conjunto_a ^ conjunto_b,
    }
    return resultado


# Calcula unión, intersección, diferencias y diferencia simétrica entre dos conjuntos de enteros.
def operaciones_completas_conjuntos(
    conjunto_a: set[int],
    conjunto_b: set[int]
) -> dict[str, set[int]]:
    """Devuelve todas las operaciones binarias principales entre conjunto_a y conjunto_b."""
    operaciones: dict[str, set[int]] = {
        "union": conjunto_a.union(conjunto_b),
        "interseccion": conjunto_a.intersection(conjunto_b),
        "diferencia_a_b": conjunto_a.difference(conjunto_b),
        "diferencia_b_a": conjunto_b.difference(conjunto_a),
        "diferencia_simetrica": conjunto_a.symmetric_difference(conjunto_b),
    }
    return operaciones


# Comprueba relaciones entre conjuntos: subconjunto, superconjunto, igualdad y disjunción.
def analizar_relaciones_conjuntos(
    sub: set[str],
    super_set: set[str]
) -> dict[str, bool]:
    """Devuelve relaciones booleanas entre sub y super_set."""
    relaciones: dict[str, bool] = {
        "es_subconjunto": sub.issubset(super_set),
        "es_superconjunto": super_set.issuperset(sub),
        "son_iguales": sub == super_set,
        "son_disjuntos": sub.isdisjoint(super_set),
    }
    return relaciones


# Comprueba si todos los elementos requeridos están presentes en el conjunto disponible.
def cumple_requisitos(disponibles: set[str], requeridos: set[str]) -> bool:
    """Devuelve True si requeridos es subconjunto de disponibles."""
    resultado: bool = requeridos.issubset(disponibles)
    return resultado


# Comprueba si dos conjuntos no comparten ningún elemento en común.
def son_conjuntos_disjuntos(conjunto_a: set[str], conjunto_b: set[str]) -> bool:
    """Devuelve True si conjunto_a y conjunto_b no tienen intersección."""
    disjuntos: bool = conjunto_a.isdisjoint(conjunto_b)
    return disjuntos


# Elimina de forma segura un elemento de un conjunto usando discard (sin error si no existe).
def descartar_de_conjunto(conjunto: set[int], elemento: int) -> set[int]:
    """Devuelve una copia del conjunto sin el elemento indicado."""
    resultado: set[int] = conjunto.copy()
    resultado.discard(elemento)
    return resultado


# Añade un elemento con add() o lo elimina con remove() o discard() sobre una copia.
def modificar_conjunto_seguro(
    base: set[str],
    anadir: str | None = None,
    quitar_estricto: str | None = None,
    quitar_seguro: str | None = None
) -> set[str]:
    """Devuelve una copia del conjunto tras aplicar add, remove y/o discard."""
    conjunto: set[str] = base.copy()

    if anadir is not None:
        conjunto.add(anadir)

    if quitar_estricto is not None:
        if quitar_estricto not in conjunto:
            raise ValueError(f"'{quitar_estricto}' no está en el conjunto para remove().")
        conjunto.remove(quitar_estricto)

    if quitar_seguro is not None:
        conjunto.discard(quitar_seguro)

    return conjunto


# Devuelve los elementos que están en todas las colecciones recibidas.
def interseccion_multiple(colecciones: list[set[str]]) -> set[str]:
    """Calcula la intersección común de una lista no vacía de conjuntos."""
    if len(colecciones) == 0:
        raise ValueError("Debe haber al menos un conjunto.")

    comunes: set[str] = colecciones[0].copy()
    actual: set[str]
    for actual in colecciones[1:]:
        comunes = comunes & actual

    return comunes


# Agrupa elementos de una lista de pares (clave, valor) dentro de un diccionario.
def agrupar_elementos(pares: list[tuple[str, str]]) -> dict[str, list[str]]:
    """Agrupa valores bajo su clave correspondiente."""
    grupos: dict[str, list[str]] = {}
    clave: str
    valor: str
    for clave, valor in pares:
        if clave not in grupos:
            grupos[clave] = []
        grupos[clave].append(valor)

    return grupos


# Cuenta cuántas veces aparece cada elemento en una colección y devuelve un diccionario.
def contar_frecuencias(elementos: list[str]) -> dict[str, int]:
    """Devuelve un diccionario con el recuento de cada elemento."""
    frecuencias: dict[str, int] = {}
    elemento: str
    for elemento in elementos:
        frecuencias[elemento] = frecuencias.get(elemento, 0) + 1

    return frecuencias


# Ordena los pares (clave, valor) de un diccionario según su valor numérico.
def ordenar_diccionario_por_valor(datos: dict[str, int], descendente: bool = True) -> list[tuple[str, int]]:
    """Devuelve una lista de tuplas (clave, valor) ordenada por valor."""
    ordenados: list[tuple[str, int]] = sorted(
        datos.items(),
        key=lambda par: par[1],
        reverse=descendente,
    )
    return ordenados


# Fusiona dos diccionarios sin alterar el original; el segundo sobrescribe claves repetidas.
def fusionar_diccionarios(
    base: dict[str, int],
    adicionales: dict[str, int]
) -> dict[str, int]:
    """Devuelve un nuevo diccionario combinando base y adicionales."""
    combinado: dict[str, int] = {}
    clave: str
    valor: int

    for clave, valor in base.items():
        combinado[clave] = valor

    for clave, valor in adicionales.items():
        combinado[clave] = valor

    return combinado


# Filtra un diccionario dejando solo los pares cuyo valor cumple un mínimo.
def filtrar_por_valor_minimo(
    datos: dict[str, float],
    minimo: float
) -> dict[str, float]:
    """Devuelve un nuevo diccionario con las entradas cuyo valor >= minimo."""
    filtrados: dict[str, float] = {}
    clave: str
    valor: float

    for clave, valor in datos.items():
        if valor >= minimo:
            filtrados[clave] = valor

    return filtrados


# Calcula la nota media de cada alumno en un diccionario {nombre: [notas]}.
def calcular_medias_anidadas(
    expedientes: dict[str, list[float]]
) -> dict[str, float]:
    """Devuelve {nombre: media} para cada alumno con lista de notas no vacía."""
    medias: dict[str, float] = {}
    alumno: str
    notas: list[float]

    for alumno, notas in expedientes.items():
        if len(notas) == 0:
            raise ValueError(f"El alumno '{alumno}' no tiene notas.")
        media_alumno: float = sum(notas) / len(notas)
        medias[alumno] = media_alumno

    return medias


# Consulta de forma segura una clave con get() y devuelve su valor o un valor por defecto.
def consultar_valor_seguro(diccionario: dict[str, int], clave: str, defecto: int = 0) -> int:
    """Devuelve diccionario.get(clave, defecto)."""
    valor: int = diccionario.get(clave, defecto)
    return valor


# Extrae listas de claves, valores y pares (clave, valor) a partir de un diccionario.
def extraer_vistas_diccionario(
    diccionario: dict[str, float]
) -> tuple[list[str], list[float], list[tuple[str, float]]]:
    """Devuelve (lista_claves, lista_valores, lista_pares) usando keys(), values() e items()."""
    claves: list[str] = list(diccionario.keys())
    valores: list[float] = list(diccionario.values())
    pares: list[tuple[str, float]] = list(diccionario.items())
    return claves, valores, pares


# Extrae y elimina una clave con pop() devolviendo (valor_eliminado, nuevo_diccionario_copia).
def extraer_y_eliminar_clave(
    diccionario: dict[str, int],
    clave: str
) -> tuple[int, dict[str, int]]:
    """Elimina clave de una copia del diccionario y devuelve (valor_extraido, copia_actualizada)."""
    if clave not in diccionario:
        raise ValueError(f"La clave '{clave}' no existe en el diccionario.")

    copia: dict[str, int] = diccionario.copy()
    valor_extraido: int = copia.pop(clave)
    return valor_extraido, copia


# Actualiza una copia de un diccionario con nuevas entradas y devuelve el resultado.
def aplicar_actualizaciones(
    base: dict[str, int],
    actualizaciones: dict[str, int]
) -> dict[str, int]:
    """Devuelve una copia de base tras aplicar update(actualizaciones)."""
    resultado: dict[str, int] = base.copy()
    resultado.update(actualizaciones)
    return resultado


# Construye un diccionario a partir de dos listas paralelas (claves y valores).
def construir_diccionario_desde_listas(
    claves: list[str],
    valores: list[int]
) -> dict[str, int]:
    """Crea un diccionario {clave: valor} a partir de dos listas de igual longitud."""
    if len(claves) != len(valores):
        raise ValueError("Las listas de claves y valores deben tener la misma longitud.")

    construido: dict[str, int] = {}
    clave_actual: str
    valor_actual: int
    for clave_actual, valor_actual in zip(claves, valores):
        construido[clave_actual] = valor_actual
    return construido


# Convierte una matriz con etiquetas de fila y columna en un diccionario {(fila, col): valor}.
def matriz_a_diccionario_coordenadas(
    matriz: list[list[int]],
    etiquetas_filas: list[str],
    etiquetas_cols: list[str]
) -> dict[tuple[str, str], int]:
    """Construye un diccionario de clave tupla (etiqueta_fila, etiqueta_col) a valor."""
    if len(matriz) != len(etiquetas_filas):
        raise ValueError("Las etiquetas de filas no coinciden con el número de filas.")

    resultado: dict[tuple[str, str], int] = {}
    f: int
    fila: list[int]

    for f, fila in enumerate(matriz):
        if len(fila) != len(etiquetas_cols):
            raise ValueError("Las etiquetas de columnas no coinciden con el número de columnas.")
        c: int
        valor: int
        for c, valor in enumerate(fila):
            clave: tuple[str, str] = (etiquetas_filas[f], etiquetas_cols[c])
            resultado[clave] = valor

    return resultado


# Devuelve el conjunto de valores únicos presentes en dos matrices (intersección de elementos).
def valores_comunes_entre_matrices(
    matriz_a: list[list[int]],
    matriz_b: list[list[int]]
) -> set[int]:
    """Devuelve un set con los enteros que aparecen en ambas matrices."""
    set_a: set[int] = set()
    set_b: set[int] = set()
    fila: list[int]
    valor: int

    for fila in matriz_a:
        for valor in fila:
            set_a.add(valor)

    for fila in matriz_b:
        for valor in fila:
            set_b.add(valor)

    comunes: set[int] = set_a & set_b
    return comunes


# Resume cada fila (por ejemplo alumno y sus notas) en un diccionario {nombre: {"media": ..., "max": ...}}.
def resumir_tabla_por_etiqueta(
    etiquetas: list[str],
    matriz_valores: list[list[float]]
) -> dict[str, dict[str, float]]:
    """Combina etiquetas y filas numéricas usando zip para generar un resumen por fila."""
    if len(etiquetas) != len(matriz_valores):
        raise ValueError("Debe haber una etiqueta por cada fila de valores.")

    resumen: dict[str, dict[str, float]] = {}
    etiqueta: str
    fila_vals: list[float]

    for etiqueta, fila_vals in zip(etiquetas, matriz_valores):
        if len(fila_vals) == 0:
            raise ValueError(f"La fila de '{etiqueta}' está vacía.")
        media: float = sum(fila_vals) / len(fila_vals)
        maximo: float = max(fila_vals)
        minimo: float = min(fila_vals)
        resumen[etiqueta] = {
            "media": media,
            "maximo": maximo,
            "minimo": minimo,
        }

    return resumen