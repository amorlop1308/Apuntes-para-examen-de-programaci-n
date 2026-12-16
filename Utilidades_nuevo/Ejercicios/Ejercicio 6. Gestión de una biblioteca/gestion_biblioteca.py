
# Presta un libro a un lector.
def prestar_libro(
    libros: dict[int, tuple[str, str, int]],
    prestamos: dict[str, set[int]],
    lector: str,
    codigo: int
) -> bool:
    """Presta un libro si existe y no está prestado a otro lector."""
    if codigo not in libros:
        return False

    if lector not in prestamos:
        prestamos[lector] = set()

    lector: str
    conjunto: set[int]

    for lector, conjunto in prestamos.items():
        if codigo in conjunto:
            return False

    prestamos[lector].add(codigo)
    return True


# Devuelve un libro.
def devolver_libro(
    prestamos: dict[str, set[int]],
    lector: str,
    codigo: int
) -> bool:
    """Elimina un libro del conjunto de préstamos de un lector."""
    if lector not in prestamos:
        return False

    if codigo not in prestamos[lector]:
        return False

    prestamos[lector].remove(codigo)
    return True


# Consulta los libros prestados a un lector.
def libros_de_lector(
    libros: dict[int, tuple[str, str, int]],
    prestamos: dict[str, set[int]],
    lector: str
) -> list[str]:
    """Devuelve los títulos que tiene prestados un lector."""
    titulos: list[str] = []

    if lector not in prestamos:
        return titulos

    codigo: int

    for codigo in sorted(prestamos[lector]):
        titulos.append(libros[codigo][0])

    return titulos


# Busca qué lectores tienen un libro.
def lectores_de_libro(
    prestamos: dict[str, set[int]],
    codigo: int
) -> list[str]:
    """Devuelve los nombres de los lectores que tienen el libro."""
    lectores: list[str] = []
    lector: str
    conjunto: set[int]

    for lector, conjunto in prestamos.items():
        if codigo in conjunto:
            lectores.append(lector)

    return lectores


# Cuenta cuántas veces se ha prestado cada libro.
def contar_prestamos(
    prestamos: dict[str, set[int]]
) -> dict[int, int]:
    """Devuelve un diccionario con el número de préstamos por libro."""
    frecuencias: dict[int, int] = {}
    lector: str
    conjunto: set[int]
    codigo: int

    for conjunto in prestamos.values():
        for codigo in conjunto:
            frecuencias[codigo] = frecuencias.get(codigo, 0) + 1

    return frecuencias


# Busca el libro con más préstamos.
def libro_mas_prestado(
    libros: dict[int, tuple[str, str, int]],
    prestamos: dict[str, set[int]]
) -> tuple[int, str, int] | None:
    """Devuelve el código, título y número de préstamos del libro más prestado."""
    frecuencias: dict[int, int] = contar_prestamos(prestamos)

    if len(frecuencias) == 0:
        return None

    codigo_mayor: int = max(
        frecuencias,
        key=lambda codigo: frecuencias[codigo]
    )

    cantidad: int = frecuencias[codigo_mayor]
    titulo: str = libros[codigo_mayor][0]

    return (codigo_mayor, titulo, cantidad)


# Muestra un resumen de todos los préstamos.
def mostrar_resumen(
    libros: dict[int, tuple[str, str, int]],
    prestamos: dict[str, set[int]]
) -> None:
    """Muestra los lectores, sus libros y el libro más prestado."""
    lector: str

    for lector in sorted(prestamos):
        titulos: list[str] = libros_de_lector(
            libros, prestamos, lector
        )
        print(f"{lector}: {titulos}")

    resultado: tuple[int, str, int] | None = libro_mas_prestado(
        libros, prestamos
    )

    if resultado is None:
        print("Todavía no hay préstamos.")
    else:
        print(
            f"Libro más prestado: {resultado[1]} "
            f"({resultado[2]} préstamos)"
        )


# Ejecuta el programa.
def main() -> None:
    """Gestiona los libros y los préstamos de la biblioteca."""
    libros: dict[int, tuple[str, str, int]] = {
        1: ("Don Quijote", "Cervantes", 1605),
        2: ("La sombra del viento", "Carlos Ruiz Zafón", 2001),
        3: ("El principito", "Antoine de Saint-Exupéry", 1943),
        4: ("1984", "George Orwell", 1949)
    }

    prestamos: dict[str, set[int]] = {
        "Ana": {1, 3},
        "Luis": {2},
        "Marta": {4}
    }

    opcion: str = ""

    while opcion != "6":
        print("\n--- BIBLIOTECA ---")
        print("1. Prestar libro")
        print("2. Devolver libro")
        print("3. Consultar libros de un lector")
        print("4. Consultar lectores de un libro")
        print("5. Mostrar resumen")
        print("6. Salir")

        opcion = input("Opción: ")

        if opcion == "1":
            try:
                lector: str = input("Nombre del lector: ").strip()
                codigo: int = int(input("Código del libro: "))

                if prestar_libro(libros, prestamos, lector, codigo):
                    print("Préstamo realizado.")
                else:
                    print("No se pudo realizar el préstamo.")
            except ValueError:
                print("El código debe ser un número entero.")

        elif opcion == "2":
            try:
                lector: str = input("Nombre del lector: ").strip()
                codigo: int = int(input("Código del libro: "))

                if devolver_libro(prestamos, lector, codigo):
                    print("Devolución realizada.")
                else:
                    print("No se pudo realizar la devolución.")
            except ValueError:
                print("El código debe ser un número entero.")

        elif opcion == "3":
            lector: str = input("Nombre del lector: ").strip()
            titulos: list[str] = libros_de_lector(
                libros, prestamos, lector
            )
            print("Libros prestados:", titulos)

        elif opcion == "4":
            try:
                codigo: int = int(input("Código del libro: "))

                if codigo in libros:
                    lectores: list[str] = lectores_de_libro(
                        prestamos, codigo
                    )
                    print("Lectores:", lectores)
                else:
                    print("El libro no existe.")
            except ValueError:
                print("El código debe ser un número entero.")

        elif opcion == "5":
            mostrar_resumen(libros, prestamos)

        elif opcion == "6":
            print("Fin del programa.")

        else:
            print("Opción incorrecta.")


if __name__ == "__main__":
    main()
