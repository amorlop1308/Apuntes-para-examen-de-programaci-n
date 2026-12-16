
# Crea una matriz con las notas de los alumnos.
def crear_matriz_notas(
    filas: int,
    columnas: int
) -> list[list[float]]:
    """Crea una matriz inicializada con notas a cero."""
    matriz: list[list[float]] = []
    numero: int

    for numero in range(filas):
        matriz.append([0.0] * columnas)

    return matriz


# Crea un diccionario relacionando alumnos y sus notas.
def crear_diccionario_notas(
    alumnos: list[str],
    matriz: list[list[float]]
) -> dict[str, list[float]]:
    """Relaciona cada alumno con una copia de su fila de notas."""
    notas_alumnos: dict[str, list[float]] = {}
    nombre: str
    fila: list[float]

    for nombre, fila in zip(alumnos, matriz):
        notas_alumnos[nombre] = fila[:]

    return notas_alumnos


# Muestra las notas de cada alumno.
def mostrar_notas(
    alumnos: list[str],
    asignaturas: list[str],
    matriz: list[list[float]]
) -> None:
    """Muestra las notas indicando el alumno y la asignatura."""
    numero_alumno: int
    nombre: str
    fila: list[float]

    for numero_alumno, (nombre, fila) in enumerate(
        zip(alumnos, matriz), start=1
    ):
        print(f"\nAlumno {numero_alumno}: {nombre}")

        numero_asignatura: int
        asignatura: str
        nota: float

        for numero_asignatura, (asignatura, nota) in enumerate(
            zip(asignaturas, fila), start=1
        ):
            print(f"  {numero_asignatura}. {asignatura}: {nota}")


# Devuelve una copia independiente de la matriz.
def copiar_matriz(
    matriz: list[list[float]]
) -> list[list[float]]:
    """Crea una copia de cada fila para evitar compartir las listas."""
    copia: list[list[float]] = []
    fila: list[float]

    for fila in matriz:
        copia.append(fila[:])

    return copia


# Obtiene una parte de la matriz utilizando slicing.
def obtener_submatriz(
    matriz: list[list[float]],
    inicio: int,
    fin: int
) -> list[list[float]]:
    """Devuelve las filas comprendidas entre inicio y fin."""
    return matriz[inicio:fin]


# Obtiene las notas de una asignatura concreta.
def obtener_notas_asignatura(
    matriz: list[list[float]],
    indice_asignatura: int
) -> list[float]:
    """Devuelve las notas de una columna de la matriz."""
    notas: list[float] = []
    fila: list[float]

    for fila in matriz:
        if 0 <= indice_asignatura < len(fila):
            notas.append(fila[indice_asignatura])

    return notas


# Calcula la media de cada alumno.
def calcular_medias_alumnos(
    alumnos: list[str],
    matriz: list[list[float]]
) -> dict[str, float]:
    """Devuelve un diccionario con la media de cada alumno."""
    medias: dict[str, float] = {}
    nombre: str
    fila: list[float]

    for nombre, fila in zip(alumnos, matriz):
        if len(fila) > 0:
            medias[nombre] = sum(fila) / len(fila)
        else:
            medias[nombre] = 0.0

    return medias


# Calcula la media de cada asignatura.
def calcular_medias_asignaturas(
    asignaturas: list[str],
    matriz: list[list[float]]
) -> dict[str, float]:
    """Devuelve un diccionario con la media de cada asignatura."""
    medias: dict[str, float] = {}
    nombre: str
    indice: int

    for indice, nombre in enumerate(asignaturas):
        notas: list[float] = obtener_notas_asignatura(
            matriz, indice
        )

        if len(notas) > 0:
            medias[nombre] = sum(notas) / len(notas)
        else:
            medias[nombre] = 0.0

    return medias


# Obtiene la nota mínima y máxima de toda la clase.
def obtener_extremos(
    matriz: list[list[float]]
) -> tuple[float, float] | None:
    """Devuelve la nota mínima y máxima de la matriz."""
    todas_las_notas: list[float] = []
    fila: list[float]

    for fila in matriz:
        todas_las_notas.extend(fila)

    if len(todas_las_notas) == 0:
        return None

    return (min(todas_las_notas), max(todas_las_notas))


# Clasifica a los alumnos en aprobados y suspensos.
def clasificar_alumnos(
    medias: dict[str, float]
) -> tuple[set[str], set[str]]:
    """Devuelve dos conjuntos según la media sea al menos cinco o no."""
    aprobados: set[str] = set()
    suspensos: set[str] = set()
    nombre: str
    media: float

    for nombre, media in medias.items():
        if media >= 5:
            aprobados.add(nombre)
        else:
            suspensos.add(nombre)

    return (aprobados, suspensos)


# Devuelve el nombre de un alumno para ordenar por su media.
def obtener_media(
    elemento: tuple[str, float]
) -> float:
    """Devuelve la media de un elemento del diccionario."""
    return elemento[1]


# Ordena los alumnos por su media.
def crear_clasificacion(
    medias: dict[str, float]
) -> list[tuple[str, float]]:
    """Devuelve una lista ordenada de mayor a menor media."""
    clasificacion: list[tuple[str, float]] = []
    nombre: str
    media: float

    for nombre, media in medias.items():
        clasificacion.append((nombre, media))

    clasificacion.sort(key=obtener_media, reverse=True)
    return clasificacion


# Obtiene los alumnos cuya media es superior a cinco.
def obtener_alumnos_destacados(
    medias: dict[str, float]
) -> list[str]:
    """Utiliza una lista por comprensión para filtrar alumnos."""
    nombre: str
    destacados: list[str] = [
        nombre for nombre in medias if medias[nombre] > 5
    ]

    return destacados


# Muestra un informe general de la clase.
def mostrar_informe(
    alumnos: list[str],
    asignaturas: list[str],
    matriz: list[list[float]]
) -> None:
    """Muestra medias, clasificación, extremos y conjuntos."""
    medias_alumnos: dict[str, float] = calcular_medias_alumnos(
        alumnos, matriz
    )

    medias_asignaturas: dict[str, float] = calcular_medias_asignaturas(
        asignaturas, matriz
    )

    clasificacion: list[tuple[str, float]] = crear_clasificacion(
        medias_alumnos
    )

    conjuntos: tuple[set[str], set[str]] = clasificar_alumnos(
        medias_alumnos
    )

    extremos: tuple[float, float] | None = obtener_extremos(matriz)

    print("\n--- MEDIAS DE LOS ALUMNOS ---")
    nombre: str
    media: float

    for nombre, media in medias_alumnos.items():
        print(f"{nombre}: {media:.2f}")

    print("\n--- MEDIAS DE LAS ASIGNATURAS ---")
    for nombre, media in medias_asignaturas.items():
        print(f"{nombre}: {media:.2f}")

    print("\n--- CLASIFICACIÓN ---")
    posicion: int = 1
    elemento: tuple[str, float]

    for elemento in clasificacion:
        print(
            f"{posicion}. {elemento[0]}: "
            f"{elemento[1]:.2f}"
        )
        posicion += 1

    print("\nAprobados:", sorted(conjuntos[0]))
    print("Suspensos:", sorted(conjuntos[1]))

    print(
        "Intersección entre aprobados y suspensos:",
        conjuntos[0] & conjuntos[1]
    )

    print(
        "Alumnos destacados:",
        obtener_alumnos_destacados(medias_alumnos)
    )

    if extremos is not None:
        print(f"Nota mínima: {extremos[0]}")
        print(f"Nota máxima: {extremos[1]}")


# Ejecuta el programa.
def main() -> None:
    """Gestiona las notas de los alumnos de una clase."""
    alumnos: list[str] = ["Ana", "Luis", "Marta", "Pablo"]

    asignaturas: list[str] = [
        "Programación",
        "Bases de datos",
        "Sistemas",
        "Entornos"
    ]

    matriz: list[list[float]] = [
        [8.0, 7.0, 6.0, 9.0],
        [4.0, 6.0, 5.0, 5.0],
        [9.0, 8.0, 9.0, 8.0],
        [3.0, 4.0, 6.0, 4.0]
    ]

    notas_alumnos: dict[str, list[float]] = crear_diccionario_notas(
        alumnos, matriz
    )

    mostrar_notas(alumnos, asignaturas, matriz)

    mostrar_informe(alumnos, asignaturas, matriz)

    print("\n--- DICCIONARIO DE NOTAS ---")
    print(notas_alumnos)

    print("\n--- COPIA Y SLICING ---")
    copia: list[list[float]] = copiar_matriz(matriz)
    submatriz: list[list[float]] = obtener_submatriz(
        matriz, 0, 2
    )

    print("Matriz original:", matriz)
    print("Copia:", copia)
    print("Submatriz de los dos primeros alumnos:", submatriz)

    print("\n--- NOTAS DE PROGRAMACIÓN ---")
    notas_programacion: list[float] = obtener_notas_asignatura(
        matriz, 0
    )
    print(notas_programacion)


if __name__ == "__main__":
    main()
