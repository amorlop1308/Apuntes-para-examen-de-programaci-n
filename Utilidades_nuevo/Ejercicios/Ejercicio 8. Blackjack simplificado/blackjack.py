
import random


# Crea una baraja de 52 cartas.
def crear_baraja() -> list[tuple[str, int]]:
    """Genera las cartas de los cuatro palos."""
    palos: list[str] = ["Corazones", "Diamantes", "Picas", "Tréboles"]
    valores: list[tuple[str, int]] = [
        ("As", 11),
        ("Dos", 2),
        ("Tres", 3),
        ("Cuatro", 4),
        ("Cinco", 5),
        ("Seis", 6),
        ("Siete", 7),
        ("Ocho", 8),
        ("Nueve", 9),
        ("Diez", 10),
        ("Jota", 10),
        ("Reina", 10),
        ("Rey", 10)
    ]

    baraja: list[tuple[str, int]] = []
    palo: str
    carta: tuple[str, int]

    for palo in palos:
        for carta in valores:
            nombre: str = carta[0] + " de " + palo
            puntos: int = carta[1]
            baraja.append((nombre, puntos))

    random.shuffle(baraja)
    return baraja


# Reparte dos cartas a cada jugador.
def repartir_cartas(
    baraja: list[tuple[str, int]],
    jugadores: dict[str, list[tuple[str, int]]]
) -> bool:
    """Reparte dos cartas a cada jugador si hay cartas suficientes."""
    necesarias: int = len(jugadores) * 2

    if len(baraja) < necesarias:
        return False

    nombre: str

    for nombre in jugadores:
        jugadores[nombre].append(baraja.pop())
        jugadores[nombre].append(baraja.pop())

    return True


# Calcula los puntos de una mano teniendo en cuenta los ases.
def calcular_puntos(
    mano: list[tuple[str, int]]
) -> int:
    """Ajusta los ases de 11 a 1 cuando se superan los 21 puntos."""
    total: int = 0
    ases: int = 0
    carta: tuple[str, int]

    for carta in mano:
        total += carta[1]

        if carta[0].startswith("As de"):
            ases += 1

    while total > 21 and ases > 0:
        total -= 10
        ases -= 1

    return total


# Calcula las puntuaciones de todos los jugadores.
def calcular_puntuaciones(
    jugadores: dict[str, list[tuple[str, int]]]
) -> dict[str, int]:
    """Devuelve un diccionario con los puntos de cada jugador."""
    puntuaciones: dict[str, int] = {}
    nombre: str

    for nombre in jugadores:
        puntuaciones[nombre] = calcular_puntos(jugadores[nombre])

    return puntuaciones


# Devuelve la puntuación de un jugador para utilizarla como criterio.
def obtener_puntuacion(
    elemento: tuple[str, int]
) -> int:
    """Devuelve los puntos de un elemento de la clasificación."""
    return elemento[1]


# Crea una clasificación de mayor a menor puntuación.
def crear_clasificacion(
    puntuaciones: dict[str, int]
) -> list[tuple[str, int]]:
    """Ordena los jugadores por puntuación descendente."""
    clasificacion: list[tuple[str, int]] = []
    nombre: str
    puntos: int

    for nombre, puntos in puntuaciones.items():
        clasificacion.append((nombre, puntos))

    clasificacion.sort(key=obtener_puntuacion, reverse=True)
    return clasificacion


# Busca los ganadores entre los jugadores que no superan 21.
def obtener_ganadores(
    puntuaciones: dict[str, int]
) -> list[str]:
    """Devuelve todos los jugadores empatados con la puntuación ganadora."""
    validos: dict[str, int] = {}
    nombre: str
    puntos: int

    for nombre, puntos in puntuaciones.items():
        if puntos <= 21:
            validos[nombre] = puntos

    if len(validos) == 0:
        return []

    puntuacion_maxima: int = max(validos.values())
    ganadores: list[str] = []

    for nombre, puntos in validos.items():
        if puntos == puntuacion_maxima:
            ganadores.append(nombre)

    return ganadores


# Muestra las cartas y puntuaciones de los jugadores.
def mostrar_resultados(
    jugadores: dict[str, list[tuple[str, int]]],
    puntuaciones: dict[str, int]
) -> None:
    """Muestra las manos utilizando enumerate y zip."""
    nombres: list[str] = list(jugadores.keys())
    valores: list[int] = list(puntuaciones.values())

    for nombre, puntos in zip(nombres, valores):
        print(f"\nJugador: {nombre}")

        numero: int
        carta: tuple[str, int]

        for numero, carta in enumerate(jugadores[nombre], start=1):
            print(f"  Carta {numero}: {carta[0]}")

        print(f"  Puntuación: {puntos}")

        if puntos > 21:
            print("  Se ha pasado de 21.")


# Cuenta cuántos jugadores han superado los 21 puntos.
def contar_perdedores(puntuaciones: dict[str, int]) -> int:
    """Cuenta las puntuaciones superiores a 21."""
    contador: int = 0
    puntos: int

    for puntos in puntuaciones.values():
        if puntos > 21:
            contador += 1

    return contador


# Ejecuta una partida simplificada.
def main() -> None:
    """Crea los jugadores, reparte las cartas y muestra el resultado."""
    baraja: list[tuple[str, int]] = crear_baraja()

    jugadores: dict[str, list[tuple[str, int]]] = {
        "Ana": [],
        "Luis": [],
        "Marta": [],
        "Pablo": []
    }

    resultado_reparto: bool = repartir_cartas(baraja, jugadores)

    if resultado_reparto:
        puntuaciones: dict[str, int] = calcular_puntuaciones(jugadores)

        mostrar_resultados(jugadores, puntuaciones)

        clasificacion: list[tuple[str, int]] = crear_clasificacion(
            puntuaciones
        )

        print("\n--- CLASIFICACIÓN ---")
        posicion: int = 1
        elemento: tuple[str, int]

        for elemento in clasificacion:
            print(
                f"{posicion}. {elemento[0]}: "
                f"{elemento[1]} puntos"
            )
            posicion += 1

        ganadores: list[str] = obtener_ganadores(puntuaciones)
        perdedores: int = contar_perdedores(puntuaciones)

        print("\nJugadores que superaron 21:", perdedores)

        if len(ganadores) == 0:
            print("No hay ganador.")
        else:
            print("Ganador/es:", ganadores)

    else:
        print("No hay cartas suficientes.")


if __name__ == "__main__":
    main()
