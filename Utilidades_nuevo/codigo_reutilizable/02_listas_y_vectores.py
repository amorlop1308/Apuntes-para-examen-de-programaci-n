"""Módulo de listas, vectores, iteradores, tuplas y operaciones sobre secuencias."""


# Crea una copia ordenada de una lista de enteros sin modificar la original.
def copiar_ordenada(elementos: list[int], descendente: bool = False) -> list[int]:
    """Devuelve una copia ordenada sin mutar la lista original."""
    copia: list[int] = elementos.copy()
    copia.sort(reverse=descendente)
    return copia


# Filtra valores numéricos por un umbral mínimo y los formatea como euros.
def filtrar_precios_minimos(precios: list[float], minimo: float) -> list[str]:
    """Devuelve una lista formateada con los precios mayores o iguales al mínimo."""
    formateados: list[str] = [f"{precio:.2f} €" for precio in precios if precio >= minimo]
    return formateados


# Combina dos listas de igual longitud mediante zip y desempaquetado de tuplas.
def combinar_etiquetas_y_valores(etiquetas: list[str], valores: list[float]) -> list[tuple[str, float]]:
    """Une dos colecciones paralelas en una lista de tuplas."""
    if len(etiquetas) != len(valores):
        raise ValueError("Ambas listas deben tener la misma longitud.")

    combinada: list[tuple[str, float]] = []
    etiqueta: str
    valor: float
    for etiqueta, valor in zip(etiquetas, valores):
        combinada.append((etiqueta, valor))

    return combinada


# Calcula y devuelve el producto escalar de dos vectores recibidos por parámetro usando zip.
def producto_escalar_vectores(vector_a: list[int], vector_b: list[int]) -> int:
    """Devuelve el producto escalar de vector_a y vector_b."""
    if len(vector_a) != len(vector_b):
        raise ValueError("Los dos vectores deben tener la misma longitud.")

    suma_escalar: int = 0
    elem_a: int
    elem_b: int
    for elem_a, elem_b in zip(vector_a, vector_b):
        suma_escalar += elem_a * elem_b

    return suma_escalar


# Suma elemento a elemento dos listas de igual longitud y devuelve una nueva lista.
def sumar_vectores(vector_a: list[int], vector_b: list[int]) -> list[int]:
    """Devuelve una lista con la suma posición a posición de dos vectores."""
    if len(vector_a) != len(vector_b):
        raise ValueError("Los dos vectores deben tener la misma longitud.")

    suma_lista: list[int] = []
    elem_a: int
    elem_b: int
    for elem_a, elem_b in zip(vector_a, vector_b):
        suma_lista.append(elem_a + elem_b)

    return suma_lista


# Multiplica cada elemento de una lista por un escalar y devuelve una nueva lista sin mutar la original.
def multiplicar_por_escalar(vector: list[int], escalar: int) -> list[int]:
    """Devuelve una nueva lista con cada elemento multiplicado por escalar."""
    resultado_vector: list[int] = []
    valor: int
    for valor in vector:
        resultado_vector.append(valor * escalar)

    return resultado_vector


# Calcula la distancia euclídea entre dos puntos representados como listas de coordenadas.
def distancia_entre_puntos(punto_a: list[float], punto_b: list[float]) -> float:
    """Devuelve la distancia euclídea entre dos puntos de igual dimensión."""
    if len(punto_a) != len(punto_b):
        raise ValueError("Ambos puntos deben tener el mismo número de dimensiones.")
    if len(punto_a) == 0:
        raise ValueError("Los puntos no pueden estar vacíos.")

    suma_cuadrados: float = 0.0
    coord_a: float
    coord_b: float
    for coord_a, coord_b in zip(punto_a, punto_b):
        diferencia: float = coord_a - coord_b
        suma_cuadrados += diferencia ** 2

    distancia: float = suma_cuadrados ** 0.5
    return distancia


# Devuelve una lista con los índices donde dos listas coinciden en el mismo valor.
def indices_coincidentes(lista_a: list[int], lista_b: list[int]) -> list[int]:
    """Devuelve los índices i donde lista_a[i] == lista_b[i]."""
    if len(lista_a) != len(lista_b):
        raise ValueError("Las dos listas deben tener la misma longitud.")

    coincidencias: list[int] = []
    indice: int
    for indice in range(len(lista_a)):
        if lista_a[indice] == lista_b[indice]:
            coincidencias.append(indice)

    return coincidencias


# Devuelve el primer elemento, el último, una rebanada y si un valor existe en la lista.
def inspeccionar_lista_basica(elementos: list[str], buscado: str) -> tuple[str, str, list[str], bool]:
    """Devuelve (primero, ultimo, sublista_1_a_3, esta_presente) de una lista no vacía."""
    if len(elementos) == 0:
        raise ValueError("La lista no puede estar vacía.")

    primero: str = elementos[0]
    ultimo: str = elementos[-1]
    sublista: list[str] = elementos[1:4]
    esta_presente: bool = buscado in elementos
    ausente: bool = buscado not in elementos
    confirmado: bool = esta_presente and (not ausente)
    return primero, ultimo, sublista, confirmado


# Muestra la diferencia entre copiar una lista de forma independiente sin dañar la original.
def demostrar_copia_vs_asignacion(original: list[int], extra: int) -> tuple[list[int], list[int]]:
    """Devuelve (copia_independiente_modificada, copia_sin_modificar) sin dañar original."""
    copia_modificada: list[int] = original.copy()
    copia_modificada.append(extra)

    copia_limpia: list[int] = list(original)
    return copia_modificada, copia_limpia


# Aplica métodos habituales de lista (extend, insert, remove, pop, index, count) sobre una copia.
def practicar_metodos_lista(
    base: list[str],
    anadidos: list[str],
    valor_insertar: str,
    pos_insertar: int,
    valor_quitar: str,
    valor_contar: str
) -> dict[str, object]:
    """Ejecuta operaciones típicas de list sin mutar la lista original."""
    if pos_insertar < 0 or pos_insertar > len(base):
        raise ValueError("Posición de inserción fuera de rango.")
    if valor_quitar not in base:
        raise ValueError(f"El elemento '{valor_quitar}' no existe para eliminar.")

    trabajo: list[str] = base.copy()
    trabajo.extend(anadidos)
    trabajo.insert(pos_insertar, valor_insertar)
    trabajo.remove(valor_quitar)
    ultimo_sacado: str = trabajo.pop()
    veces_contado: int = trabajo.count(valor_contar)
    indice_encontrado: int = trabajo.index(valor_contar) if valor_contar in trabajo else -1

    resumen: dict[str, object] = {
        "lista_resultante": trabajo,
        "ultimo_sacado": ultimo_sacado,
        "veces_contado": veces_contado,
        "indice_encontrado": indice_encontrado,
    }
    return resumen


# Inserta un elemento en una posición dada sin modificar la lista original.
def insertar_en_copia(elementos: list[str], indice: int, nuevo_valor: str) -> list[str]:
    """Devuelve una nueva lista con nuevo_valor insertado en indice."""
    if indice < 0 or indice > len(elementos):
        raise ValueError("Índice fuera de rango para insertar.")

    copia: list[str] = elementos.copy()
    copia.insert(indice, nuevo_valor)
    return copia


# Concatena dos listas y genera una nueva lista por comprensión con los pares multiplicados.
def concatenar_y_transformar_pares(lista_a: list[int], lista_b: list[int], factor: int) -> list[int]:
    """Concatena lista_a y lista_b y devuelve los valores pares multiplicados por factor."""
    unida: list[int] = lista_a + lista_b
    transformada: list[int] = [num * factor for num in unida if num % 2 == 0]
    return transformada


# Ordena una lista sin mutar la original usando sorted() y también devuelve otra ordenada in-place.
def ordenar_listas_comparativa(numeros: list[int]) -> tuple[list[int], list[int]]:
    """Devuelve (nueva_ordenada_asc, copia_ordenada_desc)."""
    ascendente: list[int] = sorted(numeros)
    descendente_lista: list[int] = numeros.copy()
    descendente_lista.sort(reverse=True)
    return ascendente, descendente_lista


# Recorre una lista con enumerate() devolviendo una lista de cadenas 'indice: valor'.
def enumerar_elementos(elementos: list[str], inicio: int = 1) -> list[str]:
    """Devuelve líneas numeradas desde inicio usando enumerate()."""
    lineas: list[str] = []
    indice: int
    valor: str
    for indice, valor in enumerate(elementos, start=inicio):
        linea: str = f"{indice}: {valor}"
        lineas.append(linea)
    return lineas


# Recorre tres colecciones a la vez con zip() y desempaqueta cada tupla resultante.
def combinar_tres_listas(
    codigos: list[str],
    nombres: list[str],
    cantidades: list[int]
) -> list[str]:
    """Combina tres listas de igual longitud y devuelve una descripción por elemento."""
    if not (len(codigos) == len(nombres) == len(cantidades)):
        raise ValueError("Las tres listas deben tener la misma longitud.")

    descripciones: list[str] = []
    cod: str
    nom: str
    cant: int
    for cod, nom, cant in zip(codigos, nombres, cantidades):
        texto: str = f"[{cod}] {nom} -> {cant} uds."
        descripciones.append(texto)
    return descripciones


# Recorre una lista por índices con range() y calcula diferencias entre elementos consecutivos.
def diferencias_consecutivas(valores: list[int]) -> list[int]:
    """Devuelve una lista con valores[i + 1] - valores[i] para cada índice válido."""
    if len(valores) < 2:
        vacia: list[int] = []
        return vacia

    diferencias: list[int] = []
    idx: int
    for idx in range(len(valores) - 1):
        salto: int = valores[idx + 1] - valores[idx]
        diferencias.append(salto)
    return diferencias


# Demuestra desempaquetado con *resto sobre una tupla y devuelve (primero, resto_como_lista, longitud).
def desempaquetar_tupla_con_resto(datos: tuple[str, ...]) -> tuple[str, list[str], int]:
    """Extrae el primer elemento y el resto de una tupla no vacía."""
    if len(datos) == 0:
        raise ValueError("La tupla no puede estar vacía.")

    primero: str
    resto_lista: list[str]
    primero, *resto_lista = datos
    longitud_total: int = len(datos)
    return primero, resto_lista, longitud_total


# Elimina duplicados preservando el orden original de aparición en la lista.
def eliminar_duplicados_ordenados(elementos: list[int]) -> list[int]:
    """Devuelve una nueva lista sin repetidos manteniendo el primer orden visto."""
    vistos: set[int] = set()
    sin_duplicados: list[int] = []
    elemento: int

    for elemento in elementos:
        if elemento not in vistos:
            vistos.add(elemento)
            sin_duplicados.append(elemento)

    return sin_duplicados


# Divide una lista en dos sublistas: elementos que cumplen condición y los que no.
def particionar_por_umbral(
    numeros: list[int],
    umbral: int
) -> tuple[list[int], list[int]]:
    """Devuelve (mayores_o_iguales_que_umbral, menores_que_umbral)."""
    cumplen: list[int] = []
    no_cumplen: list[int] = []
    numero: int

    for numero in numeros:
        if numero >= umbral:
            cumplen.append(numero)
        else:
            no_cumplen.append(numero)

    return cumplen, no_cumplen