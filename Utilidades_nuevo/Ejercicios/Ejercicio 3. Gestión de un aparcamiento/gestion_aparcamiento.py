
# Crea una matriz que representa el aparcamiento.
def crear_aparcamiento(filas: int, columnas: int) -> list[list[int]]:
    """Crea un aparcamiento inicialmente con todas las plazas libres."""
    aparcamiento: list[list[int]] = []
    numero_fila: int

    for numero_fila in range(filas):
        aparcamiento.append([0] * columnas)

    return aparcamiento


# Muestra el estado del aparcamiento.
def mostrar_aparcamiento(aparcamiento: list[list[int]]) -> None:
    """Imprime la matriz con sus estados."""
    fila: list[int]

    for fila in aparcamiento:
        print(fila)


# Ocupa una plaza libre utilizando índices desde 1.
def ocupar_plaza(
    aparcamiento: list[list[int]],
    fila: int,
    columna: int
) -> bool:
    """Ocupa una plaza si está libre y las coordenadas son válidas."""
    if fila < 1 or fila > len(aparcamiento):
        return False

    if columna < 1 or columna > len(aparcamiento[0]):
        return False

    if aparcamiento[fila - 1][columna - 1] != 0:
        return False

    aparcamiento[fila - 1][columna - 1] = 1
    return True


# Libera una plaza ocupada.
def liberar_plaza(
    aparcamiento: list[list[int]],
    fila: int,
    columna: int
) -> bool:
    """Libera una plaza ocupada, pero no una reservada."""
    if fila < 1 or fila > len(aparcamiento):
        return False

    if columna < 1 or columna > len(aparcamiento[0]):
        return False

    if aparcamiento[fila - 1][columna - 1] != 1:
        return False

    aparcamiento[fila - 1][columna - 1] = 0
    return True


# Cuenta las plazas libres, ocupadas y reservadas.
def resumen_aparcamiento(
    aparcamiento: list[list[int]]
) -> tuple[int, int, int]:
    """Devuelve el número de plazas libres, ocupadas y reservadas."""
    libres: int = 0
    ocupadas: int = 0
    reservadas: int = 0
    fila: list[int]
    plaza: int

    for fila in aparcamiento:
        for plaza in fila:
            if plaza == 0:
                libres += 1
            elif plaza == 1:
                ocupadas += 1
            elif plaza == 2:
                reservadas += 1

    return (libres, ocupadas, reservadas)


# Busca la fila con más plazas ocupadas.
def fila_mas_ocupada(aparcamiento: list[list[int]]) -> int | None:
    """Devuelve el número de fila con más plazas ocupadas."""
    if len(aparcamiento) == 0:
        return None

    mayor: int = -1
    fila_mayor: int = 1
    numero_fila: int = 1
    fila: list[int]

    for fila in aparcamiento:
        ocupadas: int = fila.count(1)

        if ocupadas > mayor:
            mayor = ocupadas
            fila_mayor = numero_fila

        numero_fila += 1

    return fila_mayor


# Ejecuta el programa.
def main() -> None:
    """Gestiona las plazas del aparcamiento."""
    aparcamiento: list[list[int]] = crear_aparcamiento(4, 5)

    aparcamiento[0][2] = 2
    aparcamiento[1][1] = 1
    aparcamiento[1][2] = 1
    aparcamiento[2][4] = 2

    opcion: str = ""

    while opcion != "5":
        print("\n--- APARCAMIENTO ---")
        print("1. Mostrar aparcamiento")
        print("2. Ocupar plaza")
        print("3. Liberar plaza")
        print("4. Mostrar resumen")
        print("5. Salir")

        opcion = input("Opción: ")

        if opcion == "1":
            mostrar_aparcamiento(aparcamiento)

        elif opcion == "2":
            try:
                fila: int = int(input("Fila: "))
                columna: int = int(input("Columna: "))
                if ocupar_plaza(aparcamiento, fila, columna):
                    print("Plaza ocupada.")
                else:
                    print("No se puede ocupar esa plaza.")
            except ValueError:
                print("Introduce coordenadas enteras.")

        elif opcion == "3":
            try:
                fila: int = int(input("Fila: "))
                columna: int = int(input("Columna: "))
                if liberar_plaza(aparcamiento, fila, columna):
                    print("Plaza liberada.")
                else:
                    print("No se puede liberar esa plaza.")
            except ValueError:
                print("Introduce coordenadas enteras.")

        elif opcion == "4":
            resumen: tuple[int, int, int] = resumen_aparcamiento(
                aparcamiento
            )
            fila: int | None = fila_mas_ocupada(aparcamiento)

            print(f"Libres: {resumen[0]}")
            print(f"Ocupadas: {resumen[1]}")
            print(f"Reservadas: {resumen[2]}")
            print(f"Fila más ocupada: {fila}")

        elif opcion == "5":
            print("Fin del programa.")

        else:
            print("Opción incorrecta.")


if __name__ == "__main__":
    main()
