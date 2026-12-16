
import random


# Crea las matrices del juego.
def crear_tablero(
    filas: int,
    columnas: int
) -> tuple[list[list[bool]], list[list[int]]]:
    """Crea el tablero de minas y el tablero visible."""
    tablero: list[list[bool]] = []
    visible: list[list[int]] = []
    numero: int

    for numero in range(filas):
        tablero.append([False] * columnas)
        visible.append([-1] * columnas)

    return (tablero, visible)


# Coloca una cantidad de minas en posiciones aleatorias.
def colocar_minas(
    tablero: list[list[bool]],
    cantidad: int
) -> bool:
    """Coloca minas sin repetir posiciones."""
    filas: int = len(tablero)

    if filas == 0:
        return False

    columnas: int = len(tablero[0])
    total_casillas: int = filas * columnas

    if cantidad < 0 or cantidad > total_casillas:
        return False

    posiciones: list[tuple[int, int]] = []
    fila: int
    columna: int

    for fila in range(filas):
        for columna in range(columnas):
            posiciones.append((fila, columna))

    random.shuffle(posiciones)

    posicion: tuple[int, int]

    for posicion in posiciones[:cantidad]:
        tablero[posicion[0]][posicion[1]] = True

    return True


# Cuenta las minas que rodean una casilla.
def contar_minas_vecinas(
    tablero: list[list[bool]],
    fila: int,
    columna: int
) -> int:
    """Cuenta las minas de las ocho posiciones vecinas."""
    contador: int = 0
    numero_filas: int = len(tablero)

    if numero_filas == 0:
        return 0

    numero_columnas: int = len(tablero[0])
    fila_vecina: int
    columna_vecina: int

    for fila_vecina in range(fila - 1, fila + 2):
        for columna_vecina in range(columna - 1, columna + 2):

            if (
                0 <= fila_vecina < numero_filas
                and 0 <= columna_vecina < numero_columnas
                and (fila_vecina != fila or columna_vecina != columna)
            ):
                if tablero[fila_vecina][columna_vecina]:
                    contador += 1

    return contador


# Descubre una casilla del tablero.
def descubrir_casilla(
    tablero: list[list[bool]],
    visible: list[list[int]],
    fila: int,
    columna: int
) -> str:
    """Descubre una casilla y devuelve el resultado de la operación."""
    numero_filas: int = len(tablero)

    if numero_filas == 0:
        return "Tablero vacío."

    numero_columnas: int = len(tablero[0])

    if not (1 <= fila <= numero_filas):
        return "Fila incorrecta."

    if not (1 <= columna <= numero_columnas):
        return "Columna incorrecta."

    fila_real: int = fila - 1
    columna_real: int = columna - 1

    if visible[fila_real][columna_real] != -1:
        return "La casilla ya está descubierta o tiene una bandera."

    if tablero[fila_real][columna_real]:
        visible[fila_real][columna_real] = -3
        return "mina"

    minas: int = contar_minas_vecinas(
        tablero, fila_real, columna_real
    )

    visible[fila_real][columna_real] = minas
    return "Casilla descubierta."


# Coloca o quita una bandera.
def poner_bandera(
    visible: list[list[int]],
    fila: int,
    columna: int
) -> bool:
    """Cambia una casilla oculta por una bandera o viceversa."""
    if len(visible) == 0:
        return False

    if not (1 <= fila <= len(visible)):
        return False

    if not (1 <= columna <= len(visible[0])):
        return False

    fila_real: int = fila - 1
    columna_real: int = columna - 1

    if visible[fila_real][columna_real] == -1:
        visible[fila_real][columna_real] = -2
        return True

    if visible[fila_real][columna_real] == -2:
        visible[fila_real][columna_real] = -1
        return True

    return False


# Cuenta las casillas descubiertas.
def contar_casillas_descubiertas(
    visible: list[list[int]]
) -> int:
    """Cuenta las casillas que contienen un número o una mina."""
    contador: int = 0
    fila: list[int]
    casilla: int

    for fila in visible:
        for casilla in fila:
            if casilla >= 0 or casilla == -3:
                contador += 1

    return contador


# Comprueba si se han descubierto todas las casillas sin minas.
def comprobar_victoria(
    tablero: list[list[bool]],
    visible: list[list[int]]
) -> bool:
    """Devuelve True si todas las casillas sin minas están descubiertas."""
    fila: int
    columna: int

    for fila in range(len(tablero)):
        for columna in range(len(tablero[fila])):
            if not tablero[fila][columna]:
                if visible[fila][columna] < 0:
                    return False

    return True


# Muestra el tablero visible.
def mostrar_tablero(visible: list[list[int]]) -> None:
    """Imprime el tablero con sus números, banderas y casillas ocultas."""
    fila: list[int]
    casilla: int
    representacion: list[str]

    for fila in visible:
        representacion = []

        for casilla in fila:
            if casilla == -1:
                representacion.append("#")
            elif casilla == -2:
                representacion.append("F")
            elif casilla == -3:
                representacion.append("*")
            else:
                representacion.append(str(casilla))

        print(" ".join(representacion))


# Ejecuta una partida sencilla.
def main() -> None:
    """Gestiona una partida simplificada de Buscaminas."""
    matrices: tuple[list[list[bool]], list[list[int]]] = (
        crear_tablero(5, 5)
    )

    tablero: list[list[bool]] = matrices[0]
    visible: list[list[int]] = matrices[1]

    colocar_minas(tablero, 5)

    partida_terminada: bool = False

    while not partida_terminada:
        mostrar_tablero(visible)

        print("1. Descubrir casilla")
        print("2. Poner o quitar bandera")
        print("3. Salir")

        opcion: str = input("Opción: ")

        if opcion == "1":
            try:
                fila: int = int(input("Fila: "))
                columna: int = int(input("Columna: "))

                resultado: str = descubrir_casilla(
                    tablero, visible, fila, columna
                )

                if resultado == "mina":
                    mostrar_tablero(visible)
                    print("Has encontrado una mina. Fin de la partida.")
                    partida_terminada = True
                else:
                    print(resultado)

                    if comprobar_victoria(tablero, visible):
                        mostrar_tablero(visible)
                        print("¡Has ganado!")
                        partida_terminada = True

            except ValueError:
                print("Introduce coordenadas enteras.")

        elif opcion == "2":
            try:
                fila: int = int(input("Fila: "))
                columna: int = int(input("Columna: "))

                if poner_bandera(visible, fila, columna):
                    print("Bandera modificada.")
                else:
                    print("No se puede modificar esa casilla.")

            except ValueError:
                print("Introduce coordenadas enteras.")

        elif opcion == "3":
            partida_terminada = True

        else:
            print("Opción incorrecta.")


if __name__ == "__main__":
    main()
