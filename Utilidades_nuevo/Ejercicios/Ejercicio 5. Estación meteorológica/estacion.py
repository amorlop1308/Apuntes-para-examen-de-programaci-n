
# Calcula las medias de mañana, tarde y noche.
def calcular_medias(
    temperaturas: list[list[float]]
) -> tuple[float, float, float]:
    """Devuelve la media de cada una de las tres mediciones."""
    suma_manana: float = 0.0
    suma_tarde: float = 0.0
    suma_noche: float = 0.0

    fila: list[float]

    for fila in temperaturas:
        suma_manana += fila[0]
        suma_tarde += fila[1]
        suma_noche += fila[2]

    cantidad: int = len(temperaturas)

    if cantidad == 0:
        return (0.0, 0.0, 0.0)

    return (
        suma_manana / cantidad,
        suma_tarde / cantidad,
        suma_noche / cantidad
    )


# Busca la temperatura mínima y máxima.
def obtener_extremos(
    temperaturas: list[list[float]]
) -> tuple[float, float]:
    """Devuelve la temperatura mínima y la máxima."""
    valores: list[float] = []
    fila: list[float]
    temperatura: float

    for fila in temperaturas:
        for temperatura in fila:
            valores.append(temperatura)

    if len(valores) == 0:
        return (0.0, 0.0)

    return (min(valores), max(valores))


# Busca la temperatura máxima y el día en que se produjo.
def buscar_temperatura_maxima(
    temperaturas: list[list[float]]
) -> tuple[float, int] | None:
    """Devuelve la temperatura más alta y su día, empezando en 1."""
    if len(temperaturas) == 0:
        return None

    mayor: float = temperaturas[0][0]
    dia_mayor: int = 1
    numero_dia: int = 1
    fila: list[float]

    for fila in temperaturas:
        temperatura: float

        for temperatura in fila:
            if temperatura > mayor:
                mayor = temperatura
                dia_mayor = numero_dia

        numero_dia += 1

    return (mayor, dia_mayor)


# Calcula la media general de una localidad.
def media_localidad(temperaturas: list[list[float]]) -> float:
    """Calcula la media de todas las mediciones de una localidad."""
    suma: float = 0.0
    cantidad: int = 0
    fila: list[float]
    temperatura: float

    for fila in temperaturas:
        for temperatura in fila:
            suma += temperatura
            cantidad += 1

    if cantidad == 0:
        return 0.0

    return suma / cantidad


# Busca la localidad con mayor temperatura media.
def localidad_mas_calida(
    datos: dict[str, list[list[float]]]
) -> tuple[str, float] | None:
    """Devuelve la localidad con la media general más alta."""
    if len(datos) == 0:
        return None

    nombre: str
    mayor_nombre: str = ""
    mayor_media: float = float("-inf")

    for nombre in datos:
        media: float = media_localidad(datos[nombre])

        if media > mayor_media:
            mayor_media = media
            mayor_nombre = nombre

    return (mayor_nombre, mayor_media)


# Muestra un informe meteorológico.
def mostrar_informe(datos: dict[str, list[list[float]]]) -> None:
    """Muestra medias, extremos y máximas de cada localidad."""
    nombre: str

    for nombre in sorted(datos):
        temperaturas: list[list[float]] = datos[nombre]
        medias: tuple[float, float, float] = calcular_medias(
            temperaturas
        )
        extremos: tuple[float, float] = obtener_extremos(temperaturas)
        maxima: tuple[float, int] | None = buscar_temperatura_maxima(
            temperaturas
        )

        print(f"\nLocalidad: {nombre}")
        print(f"Media mañana: {medias[0]:.2f}")
        print(f"Media tarde: {medias[1]:.2f}")
        print(f"Media noche: {medias[2]:.2f}")
        print(f"Mínima: {extremos[0]:.2f}")
        print(f"Máxima: {extremos[1]:.2f}")

        if maxima is not None:
            print(
                f"Máxima registrada: {maxima[0]:.2f} "
                f"el día {maxima[1]}"
            )


# Ejecuta el programa.
def main() -> None:
    """Gestiona los datos de la estación meteorológica."""
    datos: dict[str, list[list[float]]] = {
        "Cadiz": [
            [18.0, 25.0, 20.0],
            [17.0, 26.0, 21.0],
            [19.0, 28.0, 22.0]
        ],
        "Sevilla": [
            [20.0, 32.0, 24.0],
            [21.0, 35.0, 26.0],
            [19.0, 34.0, 25.0]
        ],
        "Granada": [
            [12.0, 27.0, 16.0],
            [13.0, 29.0, 17.0],
            [11.0, 30.0, 15.0]
        ]
    }

    opcion: str = ""

    while opcion != "3":
        print("\n--- ESTACIÓN METEOROLÓGICA ---")
        print("1. Mostrar informe")
        print("2. Localidad más cálida")
        print("3. Salir")

        opcion = input("Opción: ")

        if opcion == "1":
            mostrar_informe(datos)

        elif opcion == "2":
            resultado: tuple[str, float] | None = localidad_mas_calida(
                datos
            )

            if resultado is None:
                print("No hay datos.")
            else:
                print(
                    f"Localidad más cálida: {resultado[0]} "
                    f"({resultado[1]:.2f} grados)"
                )

        elif opcion == "3":
            print("Fin del programa.")

        else:
            print("Opción incorrecta.")


if __name__ == "__main__":
    main()
