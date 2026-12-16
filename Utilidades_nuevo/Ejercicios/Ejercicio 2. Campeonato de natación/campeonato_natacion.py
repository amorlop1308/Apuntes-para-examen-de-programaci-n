
# Añade un nadador al diccionario.
def añadir_nadador(
    resultados: dict[str, list[float]],
    nombre: str
) -> bool:
    """Añade un nadador si todavía no está registrado."""
    if nombre in resultados:
        return False

    resultados[nombre] = []
    return True


# Añade un tiempo a un nadador.
def añadir_tiempo(
    resultados: dict[str, list[float]],
    nombre: str,
    tiempo: float
) -> bool:
    """Registra un tiempo positivo para un nadador existente."""
    if nombre not in resultados or tiempo <= 0:
        return False

    resultados[nombre].append(tiempo)
    return True


# Calcula la media de tiempos de un nadador.
def calcular_media(
    resultados: dict[str, list[float]],
    nombre: str
) -> float | None:
    """Devuelve la media de tiempos o None si no hay resultados."""
    if nombre not in resultados:
        return None

    tiempos: list[float] = resultados[nombre]

    if len(tiempos) == 0:
        return None

    return sum(tiempos) / len(tiempos)


# Crea una clasificación ordenada por media.
def crear_clasificacion(
    resultados: dict[str, list[float]]
) -> list[tuple[str, float]]:
    """Devuelve una lista de nadadores ordenada por su media."""
    clasificacion: list[tuple[str, float]] = []
    nombre: str

    for nombre in resultados:
        media: float | None = calcular_media(resultados, nombre)

        if media is not None:
            clasificacion.append((nombre, media))

    clasificacion.sort(key=lambda elemento: elemento[1])
    return clasificacion


# Devuelve el nadador con menor media.
def mejor_nadador(
    resultados: dict[str, list[float]]
) -> tuple[str, float] | None:
    """Busca el nadador con la media más baja."""
    clasificacion: list[tuple[str, float]] = crear_clasificacion(
        resultados
    )

    if len(clasificacion) == 0:
        return None

    return clasificacion[0]


# Cuenta los tiempos inferiores a una marca.
def contar_tiempos_inferiores(
    resultados: dict[str, list[float]],
    marca: float
) -> int:
    """Cuenta todos los tiempos inferiores a la marca indicada."""
    contador: int = 0
    tiempos: list[float]
    tiempo: float

    for tiempos in resultados.values():
        for tiempo in tiempos:
            if tiempo < marca:
                contador += 1

    return contador


# Muestra la clasificación.
def mostrar_clasificacion(
    resultados: dict[str, list[float]]
) -> None:
    """Imprime los nadadores ordenados por su media."""
    clasificacion: list[tuple[str, float]] = crear_clasificacion(
        resultados
    )

    posicion: int = 1
    elemento: tuple[str, float]

    for elemento in clasificacion:
        print(
            f"{posicion}. {elemento[0]}: "
            f"{elemento[1]:.2f} segundos"
        )
        posicion += 1


# Ejecuta el programa.
def main() -> None:
    """Permite gestionar los resultados del campeonato."""
    resultados: dict[str, list[float]] = {
        "Ana": [62.5, 61.8, 63.0],
        "Luis": [59.2, 60.1],
        "Marta": [64.0, 62.7],
        "Pablo": []
    }

    opcion: str = ""

    while opcion != "6":
        print("\n--- CAMPEONATO DE NATACIÓN ---")
        print("1. Mostrar clasificación")
        print("2. Añadir nadador")
        print("3. Añadir tiempo")
        print("4. Consultar mejor nadador")
        print("5. Contar tiempos inferiores a una marca")
        print("6. Salir")

        opcion = input("Opción: ")

        if opcion == "1":
            mostrar_clasificacion(resultados)

        elif opcion == "2":
            nombre: str = input("Nombre: ").strip()
            if añadir_nadador(resultados, nombre):
                print("Nadador añadido.")
            else:
                print("Ese nadador ya existe.")

        elif opcion == "3":
            try:
                nombre: str = input("Nombre: ").strip()
                tiempo: float = float(input("Tiempo: "))
                if añadir_tiempo(resultados, nombre, tiempo):
                    print("Tiempo añadido.")
                else:
                    print("No se pudo añadir.")
            except ValueError:
                print("Introduce un tiempo válido.")

        elif opcion == "4":
            mejor: tuple[str, float] | None = mejor_nadador(resultados)
            if mejor is None:
                print("No hay resultados.")
            else:
                print(f"Mejor nadador: {mejor[0]} ({mejor[1]:.2f})")

        elif opcion == "5":
            try:
                marca: float = float(input("Marca límite: "))
                cantidad: int = contar_tiempos_inferiores(
                    resultados, marca
                )
                print(f"Tiempos inferiores: {cantidad}")
            except ValueError:
                print("Introduce una marca válida.")

        elif opcion == "6":
            print("Fin del programa.")

        else:
            print("Opción incorrecta.")


if __name__ == "__main__":
    main()
