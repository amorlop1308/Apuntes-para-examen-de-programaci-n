"""Módulo de operaciones agregadas, resúmenes y plantilla base para problemas de examen."""


# Calcula operaciones agregadas básicas sobre una lista de números.
def resumen_estadistico(valores: list[float]) -> dict[str, float]:
    """Calcula cantidad, suma, media, mínimo y máximo de una lista."""
    if len(valores) == 0:
        raise ValueError("La lista no puede estar vacía.")

    cantidad: int = len(valores)
    total: float = sum(valores)
    media: float = total / cantidad
    minimo: float = min(valores)
    maximo: float = max(valores)

    resumen: dict[str, float] = {
        "cantidad": float(cantidad),
        "total": total,
        "media": media,
        "minimo": minimo,
        "maximo": maximo,
    }
    return resumen


# Obtiene la tupla con mayor puntuación utilizando el parámetro key.
def obtener_mejor_registro(registros: list[tuple[str, float]]) -> tuple[str, float]:
    """Devuelve el registro con el valor numérico más alto."""
    if len(registros) == 0:
        raise ValueError("La lista de registros está vacía.")

    mejor: tuple[str, float] = max(registros, key=lambda elemento: elemento[1])
    return mejor


# Obtiene el elemento mínimo y máximo de una lista de tuplas usando el parámetro key.
def extremos_por_clave(
    elementos: list[tuple[str, int]]
) -> tuple[tuple[str, int], tuple[str, int]]:
    """Devuelve (tupla_minima, tupla_maxima) comparando por el segundo elemento (x[1])."""
    if len(elementos) == 0:
        raise ValueError("La lista de elementos está vacía.")

    minimo_par: tuple[str, int] = min(elementos, key=lambda par: par[1])
    maximo_par: tuple[str, int] = max(elementos, key=lambda par: par[1])
    return minimo_par, maximo_par


# Agrupa pares (categoria, importe) y calcula el total acumulado por cada categoría.
def acumular_por_categoria(
    registros: list[tuple[str, float]]
) -> dict[str, float]:
    """Devuelve un diccionario {categoria: suma_importes}."""
    totales: dict[str, float] = {}
    categoria: str
    importe: float

    for categoria, importe in registros:
        actual: float = totales.get(categoria, 0.0)
        totales[categoria] = actual + importe

    return totales


# Genera un resumen de aprobados, suspensos y nota media a partir de un diccionario {nombre: nota}.
def resumir_calificaciones(
    calificaciones: dict[str, float],
    nota_aprobado: float = 5.0
) -> dict[str, object]:
    """Devuelve aprobados, suspensos, media_general y mejor_alumno."""
    if len(calificaciones) == 0:
        raise ValueError("El diccionario de calificaciones está vacío.")

    aprobados: list[str] = []
    suspensos: list[str] = []
    alumno: str
    nota: float

    for alumno, nota in calificaciones.items():
        if nota >= nota_aprobado:
            aprobados.append(alumno)
        else:
            suspensos.append(alumno)

    notas_lista: list[float] = list(calificaciones.values())
    media_general: float = sum(notas_lista) / len(notas_lista)
    mejor_alumno: str = max(calificaciones.keys(), key=lambda nombre: calificaciones[nombre])

    resumen: dict[str, object] = {
        "aprobados": aprobados,
        "suspensos": suspensos,
        "total_aprobados": len(aprobados),
        "total_suspensos": len(suspensos),
        "media_general": round(media_general, 2),
        "mejor_alumno": mejor_alumno,
    }
    return resumen


# Resuelve la lógica principal de un problema a partir de datos ya validados.
def resolver_problema(dato_entrada: int) -> int:
    """Calcula y devuelve el resultado a partir de datos ya validados."""
    resultado: int = dato_entrada * 2
    return resultado


# Muestra el resultado final formateado por pantalla.
def mostrar_resultado_problema(dato_entrada: int, resultado: int) -> None:
    """Imprime de forma clara el resultado obtenido."""
    print(f"\nEntrada: {dato_entrada} -> Resultado: {resultado}")