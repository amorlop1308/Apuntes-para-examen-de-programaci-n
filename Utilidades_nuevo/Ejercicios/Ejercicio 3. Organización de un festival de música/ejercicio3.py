
# Muestra los artistas de cada escenario.
def mostrar_escenarios(escenarios: dict[str, list[str]]) -> None:
    """Muestra los artistas numerados por escenario."""
    for nombre, artistas in escenarios.items():
        print(f"\n{nombre}:")
        for numero, artista in enumerate(artistas, start=1):
            print(f"{numero}. {artista}")


# Añade un artista a un escenario.
def anadir_artista(
    escenarios: dict[str, list[str]],
    escenario: str,
    artista: str
) -> bool:
    """Añade un artista si el escenario existe y no está repetido."""
    if escenario in escenarios and artista not in escenarios[escenario]:
        escenarios[escenario].append(artista)
        return True
    return False


# Elimina un artista de un escenario.
def eliminar_artista(
    escenarios: dict[str, list[str]],
    escenario: str,
    artista: str
) -> bool:
    """Elimina un artista si existe."""
    if escenario in escenarios and artista in escenarios[escenario]:
        escenarios[escenario].remove(artista)
        return True
    return False


# Obtiene todos los artistas sin duplicados.
def obtener_todos(escenarios: dict[str, list[str]]) -> set[str]:
    """Devuelve un conjunto con todos los artistas."""
    todos: set[str] = set()
    for artistas in escenarios.values():
        todos.update(artistas)
    return todos


# Obtiene los artistas programados que aún no están confirmados.
def obtener_no_confirmados(
    escenarios: dict[str, list[str]],
    confirmados: set[str]
) -> set[str]:
    """Devuelve los artistas pendientes de confirmación."""
    programados: set[str] = obtener_todos(escenarios)
    return programados - confirmados


# Obtiene el escenario con más artistas.
def obtener_escenario_mayor(
    escenarios: dict[str, list[str]]
) -> str | None:
    """Devuelve el nombre del escenario con más artistas."""
    if len(escenarios) == 0:
        return None

    def cantidad_artistas(nombre: str) -> int:
        """Devuelve el número de artistas de un escenario."""
        return len(escenarios[nombre])

    return max(escenarios, key=cantidad_artistas)


# Compara dos listas de artistas posición a posición.
def comparar_listas(
    lista1: list[str],
    lista2: list[str]
) -> list[tuple[str, str]]:
    """Devuelve parejas de artistas usando zip."""
    parejas: list[tuple[str, str]] = list(zip(lista1, lista2))
    return parejas


# Ejecuta un ejemplo de funcionamiento.
def main() -> None:
    """Prueba la organización del festival."""
    escenarios: dict[str, list[str]] = {
        "Principal": ["Grupo A", "Grupo B", "Grupo C"],
        "Electronica": ["DJ Uno", "DJ Dos"],
        "Acustico": ["Cantante X", "Cantante Y"]
    }

    confirmados: set[str] = {
        "Grupo A", "Grupo B", "DJ Uno", "Cantante X"
    }
    cancelados: set[str] = {"Grupo C", "DJ Tres"}

    anadir_artista(escenarios, "Principal", "Grupo D")
    eliminar_artista(escenarios, "Acustico", "Cantante Y")

    mostrar_escenarios(escenarios)

    todos: set[str] = obtener_todos(escenarios)
    print("Todos:", todos)
    print("Confirmados y cancelados:", confirmados & cancelados)
    print("Pendientes de confirmación:", obtener_no_confirmados(escenarios, confirmados))
    print("Confirmados programados:", confirmados & todos)
    print("Confirmados no programados:", confirmados - todos)
    print("¿Todos los confirmados están programados?", confirmados.issubset(todos))
    print("Artistas ordenados:", sorted(todos))

    escenario_mayor: str | None = obtener_escenario_mayor(escenarios)
    print("Escenario con más artistas:", escenario_mayor)

    lista1: list[str] = ["Grupo A", "Grupo B"]
    lista2: list[str] = ["DJ Uno", "DJ Dos"]
    print("Comparación:", comparar_listas(lista1, lista2))


if __name__ == "__main__":
    main()
