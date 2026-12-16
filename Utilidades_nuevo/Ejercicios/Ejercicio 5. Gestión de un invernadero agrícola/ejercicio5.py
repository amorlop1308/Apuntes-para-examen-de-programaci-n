
# Calcula los totales de cada cultivo.
def totales_cultivos(matriz: list[list[float]]) -> list[float]:
    """Devuelve el total de agua consumida por cultivo."""
    totales: list[float] = [sum(fila) for fila in matriz]
    return totales


# Calcula los totales de cada semana.
def totales_semanas(matriz: list[list[float]]) -> list[float]:
    """Devuelve el total de agua consumida por semana."""
    if len(matriz) == 0:
        return []

    columnas: int = len(matriz[0])
    totales: list[float] = []

    for columna in range(columnas):
        total: float = 0.0
        for fila in matriz:
            total += fila[columna]
        totales.append(total)

    return totales


# Calcula la media de consumo de cada semana.
def medias_semanas(matriz: list[list[float]]) -> list[float]:
    """Devuelve las medias semanales."""
    if len(matriz) == 0:
        return []

    columnas: int = len(matriz[0])
    medias: list[float] = []

    for columna in range(columnas):
        valores: list[float] = [fila[columna] for fila in matriz]
        media: float = sum(valores) / len(valores)
        medias.append(media)

    return medias


# Devuelve el nombre del cultivo con mayor consumo.
def cultivo_mayor_consumo(
    cultivos: list[str],
    matriz: list[list[float]]
) -> str | None:
    """Obtiene el cultivo que más agua consume."""
    totales: list[float] = totales_cultivos(matriz)
    if len(totales) == 0 or len(cultivos) != len(totales):
        return None

    indice: int = totales.index(max(totales))
    return cultivos[indice]


# Devuelve la semana con menor consumo total.
def semana_menor_consumo(
    semanas: list[int],
    matriz: list[list[float]]
) -> int | None:
    """Obtiene la semana con menor consumo."""
    totales: list[float] = totales_semanas(matriz)
    if len(totales) == 0 or len(semanas) != len(totales):
        return None

    indice: int = totales.index(min(totales))
    return semanas[indice]


# Filtra los cultivos que superan un consumo indicado.
def filtrar_cultivos(
    cultivos: list[str],
    matriz: list[list[float]],
    limite: float
) -> list[str]:
    """Devuelve los nombres de los cultivos que superan el límite."""
    totales: list[float] = totales_cultivos(matriz)
    resultado: list[str] = []

    for cultivo, total in zip(cultivos, totales):
        if total > limite:
            resultado.append(cultivo)

    return resultado


# Crea un diccionario con el consumo de cada cultivo.
def crear_diccionario(
    cultivos: list[str],
    matriz: list[list[float]]
) -> dict[str, float]:
    """Relaciona cada cultivo con su consumo total."""
    totales: list[float] = totales_cultivos(matriz)
    resultado: dict[str, float] = dict(zip(cultivos, totales))
    return resultado


# Reduce los consumos sin modificar la matriz original.
def reducir_consumos(matriz: list[list[float]]) -> list[list[float]]:
    """Devuelve una matriz reducida un cinco por ciento."""
    nueva: list[list[float]] = []
    for fila in matriz:
        nueva_fila: list[float] = [valor * 0.95 for valor in fila]
        nueva.append(nueva_fila)
    return nueva


# Obtiene los consumos de las semanas pares.
def consumos_semanas_pares(matriz: list[list[float]]) -> list[list[float]]:
    """Devuelve las columnas de las semanas pares."""
    resultado: list[list[float]] = []
    for fila in matriz:
        resultado.append(fila[1::2])
    return resultado


# Obtiene el máximo y el mínimo de toda la matriz.
def extremos(matriz: list[list[float]]) -> tuple[float | None, float | None]:
    """Devuelve el consumo máximo y mínimo."""
    valores: list[float] = [valor for fila in matriz for valor in fila]

    if len(valores) == 0:
        return None, None

    return max(valores), min(valores)


# Ejecuta un ejemplo de funcionamiento.
def main() -> None:
    """Prueba la gestión del invernadero."""
    agua: list[list[float]] = [
        [20.0, 22.0, 18.0, 25.0],
        [15.0, 17.0, 16.0, 19.0],
        [30.0, 28.0, 35.0, 32.0]
    ]

    cultivos: list[str] = ["Tomates", "Lechugas", "Pimientos"]
    semanas: list[int] = [1, 2, 3, 4]

    print("Totales por cultivo:", totales_cultivos(agua))
    print("Totales por semana:", totales_semanas(agua))
    print("Medias semanales:", medias_semanas(agua))
    print("Mayor consumo:", cultivo_mayor_consumo(cultivos, agua))
    print("Semana menor consumo:", semana_menor_consumo(semanas, agua))
    print("Cultivos que superan 70:", filtrar_cultivos(cultivos, agua, 70))
    print("Diccionario:", crear_diccionario(cultivos, agua))
    print("Matriz reducida:", reducir_consumos(agua))
    print("Semanas pares:", consumos_semanas_pares(agua))
    print("Extremos:", extremos(agua))

    for numero, (cultivo, fila) in enumerate(zip(cultivos, agua), start=1):
        print(f"{numero}. {cultivo}: {fila}")


if __name__ == "__main__":
    main()
