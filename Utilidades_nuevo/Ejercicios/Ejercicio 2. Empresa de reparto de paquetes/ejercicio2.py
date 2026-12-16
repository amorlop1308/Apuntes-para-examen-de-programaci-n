
# Calcula el peso total de los paquetes que tienen un estado determinado.
def calcular_peso_estado(
    paquetes: dict[int, tuple[str, str, float, str]],
    estado: str
) -> float:
    """Suma el peso de los paquetes de un estado."""
    total: float = 0.0
    for datos in paquetes.values():
        if datos[3] == estado:
            total += datos[2]
    return total


# Agrupa los códigos de los paquetes por localidad.
def agrupar_por_localidad(
    paquetes: dict[int, tuple[str, str, float, str]]
) -> dict[str, list[int]]:
    """Devuelve un diccionario de localidad y códigos."""
    grupos: dict[str, list[int]] = {}

    for codigo, datos in paquetes.items():
        localidad: str = datos[1]
        if localidad not in grupos:
            grupos[localidad] = []
        grupos[localidad].append(codigo)

    return grupos


# Obtiene el código del paquete de mayor peso.
def obtener_paquete_mayor_peso(
    paquetes: dict[int, tuple[str, str, float, str]]
) -> int | None:
    """Devuelve el código del paquete más pesado."""
    if len(paquetes) == 0:
        return None

    def peso_paquete(codigo: int) -> float:
        """Obtiene el peso de un paquete."""
        return paquetes[codigo][2]

    return max(paquetes, key=peso_paquete)


# Devuelve los códigos de paquetes con un estado concreto.
def obtener_codigos_estado(
    paquetes: dict[int, tuple[str, str, float, str]],
    estado: str
) -> set[int]:
    """Devuelve un conjunto de códigos filtrados por estado."""
    codigos: set[int] = set()
    for codigo, datos in paquetes.items():
        if datos[3] == estado:
            codigos.add(codigo)
    return codigos


# Muestra los datos de todos los paquetes.
def mostrar_paquetes(
    paquetes: dict[int, tuple[str, str, float, str]]
) -> None:
    """Imprime todos los paquetes."""
    for codigo, datos in paquetes.items():
        destinatario: str = datos[0]
        localidad: str = datos[1]
        peso: float = datos[2]
        estado: str = datos[3]
        print(f"{codigo}: {destinatario}, {localidad}, {peso} kg, {estado}")


# Ejecuta un ejemplo de funcionamiento.
def main() -> None:
    """Prueba la gestión de paquetes."""
    paquetes: dict[int, tuple[str, str, float, str]] = {
        101: ("Laura", "Cádiz", 2.5, "pendiente"),
        102: ("Carlos", "Sevilla", 5.0, "entregado"),
        103: ("Marta", "Cádiz", 1.2, "pendiente"),
        104: ("Pedro", "Málaga", 3.8, "entregado")
    }

    paquetes[105] = ("Lucía", "Cádiz", 4.0, "pendiente")

    paquete: tuple[str, str, float, str] | None = paquetes.get(101)
    print("Consulta:", paquete)

    paquetes[101] = ("Laura", "Cádiz", 2.5, "entregado")
    eliminado: tuple[str, str, float, str] | None = paquetes.pop(104, None)
    print("Paquete eliminado:", eliminado)

    mostrar_paquetes(paquetes)

    localidades: set[str] = {datos[1] for datos in paquetes.values()}
    print("Localidades:", localidades)
    print("Agrupación:", agrupar_por_localidad(paquetes))
    print("Peso pendiente:", calcular_peso_estado(paquetes, "pendiente"))

    codigo_mayor: int | None = obtener_paquete_mayor_peso(paquetes)
    print("Paquete más pesado:", codigo_mayor)

    pendientes: set[int] = obtener_codigos_estado(paquetes, "pendiente")
    entregados: set[int] = obtener_codigos_estado(paquetes, "entregado")

    print("Pendientes:", pendientes)
    print("Entregados:", entregados)

    ordenados: list[tuple[int, tuple[str, str, float, str]]] = sorted(
        paquetes.items(), key=lambda elemento: elemento[1][2]
    )
    print("Ordenados por peso:", ordenados)


if __name__ == "__main__":
    main()
