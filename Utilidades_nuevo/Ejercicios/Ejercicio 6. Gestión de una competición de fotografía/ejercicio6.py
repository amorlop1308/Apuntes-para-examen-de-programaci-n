
# Calcula la media de las puntuaciones de un participante.
def calcular_media(puntuaciones: list[float]) -> float:
    """Devuelve la media o cero si no hay puntuaciones."""
    if len(puntuaciones) == 0:
        return 0.0
    return sum(puntuaciones) / len(puntuaciones)


# Calcula las medias de todos los participantes.
def calcular_medias(
    fotografias: dict[str, list[float]]
) -> dict[str, float]:
    """Devuelve un diccionario con las medias."""
    medias: dict[str, float] = {}

    for participante, notas in fotografias.items():
        medias[participante] = calcular_media(notas)

    return medias


# Obtiene la puntuación máxima y mínima de un participante.
def obtener_extremos(
    puntuaciones: list[float]
) -> tuple[float | None, float | None]:
    """Devuelve la nota máxima y mínima."""
    if len(puntuaciones) == 0:
        return None, None

    return max(puntuaciones), min(puntuaciones)


# Obtiene el participante con mayor media.
def obtener_ganador(medias: dict[str, float]) -> str | None:
    """Devuelve el nombre del participante ganador."""
    if len(medias) == 0:
        return None

    def media_participante(nombre: str) -> float:
        """Devuelve la media del participante."""
        return medias[nombre]

    return max(medias, key=media_participante)


# Ordena los participantes por su media de mayor a menor.
def crear_clasificacion(
    medias: dict[str, float]
) -> list[tuple[str, float]]:
    """Devuelve una clasificación descendente."""
    clasificacion: list[tuple[str, float]] = sorted(
        medias.items(),
        key=lambda elemento: elemento[1],
        reverse=True
    )
    return clasificacion


# Agrupa participantes por categoría.
def agrupar_categorias(
    categorias: dict[str, str]
) -> dict[str, list[str]]:
    """Devuelve una lista de participantes por categoría."""
    grupos: dict[str, list[str]] = {}

    for participante, categoria in categorias.items():
        if categoria not in grupos:
            grupos[categoria] = []
        grupos[categoria].append(participante)

    return grupos


# Calcula la media de las puntuaciones de cada categoría.
def medias_categorias(
    fotografias: dict[str, list[float]],
    categorias: dict[str, str]
) -> dict[str, float]:
    """Devuelve la media global de cada categoría."""
    grupos: dict[str, list[str]] = agrupar_categorias(categorias)
    resultado: dict[str, float] = {}

    for categoria, participantes in grupos.items():
        notas_categoria: list[float] = []

        for participante in participantes:
            notas_categoria.extend(fotografias.get(participante, []))

        resultado[categoria] = calcular_media(notas_categoria)

    return resultado


# Obtiene los participantes con una media superior a un límite.
def obtener_destacados(medias: dict[str, float], limite: float) -> list[str]:
    """Devuelve los participantes que superan el límite."""
    destacados: list[str] = [
        nombre for nombre, media in medias.items() if media > limite
    ]
    return destacados


# Muestra una clasificación numerada.
def mostrar_clasificacion(clasificacion: list[tuple[str, float]]) -> None:
    """Imprime los participantes y sus medias."""
    for posicion, (nombre, media) in enumerate(clasificacion, start=1):
        print(f"{posicion}. {nombre}: {media:.2f}")


# Ejecuta un ejemplo de funcionamiento.
def main() -> None:
    """Prueba la gestión del concurso."""
    participantes: list[str] = ["Ana", "Luis", "Marta", "Pablo"]

    fotografias: dict[str, list[float]] = {
        "Ana": [8.5, 9.0, 7.5],
        "Luis": [6.0, 7.0, 8.0],
        "Marta": [9.5, 9.0, 9.5],
        "Pablo": [7.0, 8.0, 7.5]
    }

    categorias: dict[str, str] = {
        "Ana": "Naturaleza",
        "Luis": "Arquitectura",
        "Marta": "Naturaleza",
        "Pablo": "Retrato"
    }

    # Registra un participante nuevo.
    participantes.append("Elena")
    fotografias["Elena"] = [8.0, 8.5, 9.0]
    categorias["Elena"] = "Retrato"

    # Modifica una puntuación y elimina la última.
    fotografias["Ana"][0] = 9.0
    ultima: float | None = fotografias["Luis"].pop() if len(fotografias["Luis"]) > 0 else None
    print("Puntuación eliminada:", ultima)

    medias: dict[str, float] = calcular_medias(fotografias)
    print("Medias:", medias)

    for participante, puntuaciones in fotografias.items():
        maximo, minimo = obtener_extremos(puntuaciones)
        print(f"{participante}: máximo {maximo}, mínimo {minimo}")

    print("Ganador:", obtener_ganador(medias))

    clasificacion: list[tuple[str, float]] = crear_clasificacion(medias)
    mostrar_clasificacion(clasificacion)

    print("Agrupación:", agrupar_categorias(categorias))
    print("Medias por categoría:", medias_categorias(fotografias, categorias))

    naturaleza: set[str] = {
        nombre for nombre, categoria in categorias.items()
        if categoria == "Naturaleza"
    }
    print("Participantes de Naturaleza:", naturaleza)
    print("Participantes destacados:", obtener_destacados(medias, 8.0))

    for numero, (participante, media) in enumerate(zip(participantes, medias.values()), start=1):
        print(f"{numero}. {participante}: {media:.2f}")


if __name__ == "__main__":
    main()
