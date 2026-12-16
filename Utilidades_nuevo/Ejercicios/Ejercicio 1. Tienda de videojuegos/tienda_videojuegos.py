
# Muestra todos los videojuegos del catálogo.
def mostrar_catalogo(catalogo: dict[int, tuple[str, float, int]]) -> None:
    """Muestra los datos de todos los videojuegos."""
    codigo: int
    datos: tuple[str, float, int]

    for codigo, datos in catalogo.items():
        nombre: str = datos[0]
        precio: float = datos[1]
        stock: int = datos[2]
        print(f"{codigo}: {nombre} | {precio:.2f} € | Stock: {stock}")


# Consulta un videojuego por su código.
def consultar_videojuego(
    catalogo: dict[int, tuple[str, float, int]],
    codigo: int
) -> None:
    """Muestra los datos de un videojuego concreto."""
    if codigo in catalogo:
        datos: tuple[str, float, int] = catalogo[codigo]
        print(f"Nombre: {datos[0]}")
        print(f"Precio: {datos[1]:.2f} €")
        print(f"Stock: {datos[2]}")
    else:
        print("El código no existe.")


# Actualiza las unidades disponibles de un videojuego.
def actualizar_stock(
    catalogo: dict[int, tuple[str, float, int]],
    codigo: int,
    cantidad: int
) -> bool:
    """Suma o resta unidades al stock si el resultado no es negativo."""
    if codigo not in catalogo:
        return False

    datos: tuple[str, float, int] = catalogo[codigo]
    nuevo_stock: int = datos[2] + cantidad

    if nuevo_stock < 0:
        return False

    catalogo[codigo] = (datos[0], datos[1], nuevo_stock)
    return True


# Calcula el valor económico de todo el inventario.
def calcular_valor_inventario(
    catalogo: dict[int, tuple[str, float, int]]
) -> float:
    """Devuelve la suma del precio por las unidades de cada videojuego."""
    total: float = 0.0
    datos: tuple[str, float, int]

    for datos in catalogo.values():
        total += datos[1] * datos[2]

    return total


# Busca el videojuego con el precio más alto.
def videojuego_mas_caro(
    catalogo: dict[int, tuple[str, float, int]]
) -> tuple[int, str, float] | None:
    """Devuelve el código, nombre y precio del videojuego más caro."""
    if len(catalogo) == 0:
        return None

    codigo: int
    datos: tuple[str, float, int]
    codigo_mayor: int = max(
        catalogo,
        key=lambda clave: catalogo[clave][1]
    )

    datos = catalogo[codigo_mayor]
    return (codigo_mayor, datos[0], datos[1])


# Ejecuta el menú principal.
def main() -> None:
    """Gestiona el catálogo de videojuegos."""
    catalogo: dict[int, tuple[str, float, int]] = {
        101: ("Minecraft", 25.99, 10),
        102: ("Zelda", 59.99, 5),
        103: ("Mario Kart", 49.99, 8),
        104: ("FIFA", 69.99, 3)
    }

    opcion: str = ""

    while opcion != "6":
        print("\n--- TIENDA DE VIDEOJUEGOS ---")
        print("1. Mostrar catálogo")
        print("2. Consultar videojuego")
        print("3. Actualizar stock")
        print("4. Valor total del inventario")
        print("5. Videojuego más caro")
        print("6. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            mostrar_catalogo(catalogo)

        elif opcion == "2":
            try:
                codigo: int = int(input("Código: "))
                consultar_videojuego(catalogo, codigo)
            except ValueError:
                print("Introduce un código válido.")

        elif opcion == "3":
            try:
                codigo: int = int(input("Código: "))
                cantidad: int = int(input("Cantidad que añadir o quitar: "))
                resultado: bool = actualizar_stock(
                    catalogo, codigo, cantidad
                )
                if resultado:
                    print("Stock actualizado.")
                else:
                    print("No se pudo actualizar el stock.")
            except ValueError:
                print("Introduce números enteros.")

        elif opcion == "4":
            total: float = calcular_valor_inventario(catalogo)
            print(f"Valor del inventario: {total:.2f} €")

        elif opcion == "5":
            resultado_mayor: tuple[int, str, float] | None = (
                videojuego_mas_caro(catalogo)
            )
            if resultado_mayor is not None:
                print(
                    f"Más caro: {resultado_mayor[1]} "
                    f"({resultado_mayor[2]:.2f} €)"
                )

        elif opcion == "6":
            print("Fin del programa.")

        else:
            print("Opción incorrecta.")


if __name__ == "__main__":
    main()
