
# Crea una matriz de consumos inicializada a cero.
def crear_consumos(filas: int, columnas: int) -> list[list[float]]:
    """Crea una matriz de consumos."""
    matriz: list[list[float]] = []
    for i in range(filas):
        fila: list[float] = [0.0] * columnas
        matriz.append(fila)
    return matriz


# Muestra la matriz con los nombres de las plantas y los días.
def mostrar_matriz(matriz: list[list[float]], plantas: list[str], dias: list[str]) -> None:
    """Muestra los consumos organizados."""
    for nombre, fila in zip(plantas, matriz):
        print(f"{nombre}: ", end="")
        for dia, consumo in zip(dias, fila):
            print(f"{dia}: {consumo:.1f} kWh", end=" | ")
        print()


# Calcula el consumo total de todas las plantas.
def calcular_total(matriz: list[list[float]]) -> float:
    """Devuelve el consumo total."""
    total: float = 0.0
    for fila in matriz:
        total += sum(fila)
    return total


# Calcula el consumo medio de cada planta.
def calcular_medias_plantas(matriz: list[list[float]]) -> list[float]:
    """Devuelve una lista con las medias por planta."""
    medias: list[float] = []
    for fila in matriz:
        media: float = sum(fila) / len(fila) if len(fila) > 0 else 0.0
        medias.append(media)
    return medias


# Calcula el consumo total de cada día.
def calcular_totales_dias(matriz: list[list[float]]) -> list[float]:
    """Devuelve los totales por columna."""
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


# Obtiene el índice del día con mayor consumo.
def obtener_dia_mayor_consumo(matriz: list[list[float]]) -> int:
    """Devuelve el índice del día de mayor consumo."""
    totales: list[float] = calcular_totales_dias(matriz)
    return totales.index(max(totales)) if len(totales) > 0 else -1


# Obtiene el índice de la planta que más consume.
def obtener_planta_mayor_consumo(matriz: list[list[float]]) -> int:
    """Devuelve el índice de la planta con mayor consumo."""
    if len(matriz) == 0:
        return -1
    totales: list[float] = [sum(fila) for fila in matriz]
    return totales.index(max(totales))


# Filtra los consumos superiores a una cantidad.
def filtrar_consumos(matriz: list[list[float]], limite: float) -> list[float]:
    """Devuelve los consumos que superan el límite."""
    resultado: list[float] = []
    for fila in matriz:
        for consumo in fila:
            if consumo > limite:
                resultado.append(consumo)
    return resultado


# Crea una matriz nueva con los consumos reducidos.
def reducir_consumos(matriz: list[list[float]]) -> list[list[float]]:
    """Devuelve una nueva matriz reducida un diez por ciento."""
    nueva: list[list[float]] = []
    for fila in matriz:
        nueva_fila: list[float] = [consumo * 0.9 for consumo in fila]
        nueva.append(nueva_fila)
    return nueva


# Copia una matriz sin compartir sus filas.
def copiar_matriz(matriz: list[list[float]]) -> list[list[float]]:
    """Devuelve una copia independiente de la matriz."""
    copia: list[list[float]] = [fila.copy() for fila in matriz]
    return copia


# Ejecuta un ejemplo de funcionamiento.
def main() -> None:
    """Prueba las funciones del ejercicio."""
    plantas: list[str] = ["Planta 1", "Planta 2", "Planta 3"]
    dias: list[str] = ["L", "M", "X", "J", "V", "S", "D"]

    consumos: list[list[float]] = [
        [120.5, 115.0, 130.2, 140.0, 125.5, 90.0, 85.0],
        [95.0, 100.0, 105.5, 110.0, 108.0, 80.0, 75.0],
        [150.0, 145.0, 160.0, 155.0, 170.0, 120.0, 110.0]
    ]

    mostrar_matriz(consumos, plantas, dias)
    print("Consumo total:", calcular_total(consumos))
    print("Medias:", calcular_medias_plantas(consumos))

    indice_dia: int = obtener_dia_mayor_consumo(consumos)
    indice_planta: int = obtener_planta_mayor_consumo(consumos)

    if indice_dia != -1:
        print("Día de mayor consumo:", dias[indice_dia])
    if indice_planta != -1:
        print("Planta de mayor consumo:", plantas[indice_planta])

    print("Consumos superiores a 120:", filtrar_consumos(consumos, 120))
    print("Matriz reducida:", reducir_consumos(consumos))
    print("Últimos tres días:", [fila[-3:] for fila in consumos])


if __name__ == "__main__":
    main()
