"""Conciliación de stock con lectura validada de movimientos, sets, dicts y menú."""


# Solicita un entero >= 0 controlando ValueError sin usar while True ni break.
def pedir_entero_no_negativo(mensaje: str, max_intentos: int = 5) -> int:
    """Lee un entero >= 0 controlando ValueError y límites de reintento."""
    if max_intentos <= 0:
        raise ValueError("El máximo de intentos debe ser positivo.")

    intentos: int = 0
    valido: bool = False
    numero_ok: int = 0

    while intentos < max_intentos and not valido:
        texto: str = input(mensaje).strip()
        try:
            candidato: int = int(texto)
            if candidato >= 0:
                numero_ok = candidato
                valido = True
            else:
                print("Error: el número no puede ser negativo.")
        except ValueError:
            print("Error: debes introducir un número entero válido.")
        intentos += 1

    if not valido:
        raise ValueError("Se agotaron los intentos para introducir un entero válido.")

    return numero_ok


# Solicita movimientos en formato 'COD:DELTA, COD2:DELTA2' validando tipos con ValueError.
def pedir_movimientos_stock(mensaje: str) -> list[tuple[str, int]]:
    """Convierte 'A1:-4, C3:6' en lista de tuplas (codigo, delta); lanza ValueError si falla."""
    entrada: str = input(mensaje).strip()
    if entrada == "":
        vacia: list[tuple[str, int]] = []
        return vacia

    elementos_raw: list[str] = entrada.split(",")
    movimientos: list[tuple[str, int]] = []
    item_raw: str

    for item_raw in elementos_raw:
        limpio: str = item_raw.strip()
        if ":" not in limpio:
            raise ValueError(f"Formato inválido en '{limpio}'. Usa CODIGO:DELTA.")
        partes_par: list[str] = limpio.split(":")
        if len(partes_par) != 2:
            raise ValueError(f"Formato inválido en '{limpio}'. Usa CODIGO:DELTA.")

        codigo: str = partes_par[0].strip().upper()
        if codigo == "":
            raise ValueError("El código de producto no puede estar vacío.")

        try:
            delta: int = int(partes_par[1].strip())
        except ValueError:
            raise ValueError(f"El movimiento de '{codigo}' debe ser un número entero.")

        movimientos.append((codigo, delta))

    return movimientos


# Aplica una lista de tuplas (codigo_producto, delta_unidades) sobre un diccionario de stock.
def aplicar_movimientos_stock(
    stock_inicial: dict[str, int],
    movimientos: list[tuple[str, int]]
) -> tuple[dict[str, int], list[tuple[str, int]]]:
    """Devuelve (stock_actualizado, movimientos_rechazados) sin mutar stock_inicial."""
    actualizado: dict[str, int] = stock_inicial.copy()
    rechazados: list[tuple[str, int]] = []

    codigo: str
    delta: int
    for codigo, delta in movimientos:
        if codigo not in actualizado:
            rechazados.append((codigo, delta))
        else:
            nuevo_valor: int = actualizado[codigo] + delta
            if nuevo_valor < 0:
                rechazados.append((codigo, delta))
            else:
                actualizado[codigo] = nuevo_valor

    return actualizado, rechazados


# Clasifica productos comparando conjunto esperado, conjunto en stock y conjunto con stock bajo.
def auditar_conjuntos_catalogo(
    stock_actual: dict[str, int],
    codigos_oficiales: set[str],
    umbral_minimo: int
) -> dict[str, set[str]]:
    """Devuelve conjuntos de faltantes, no_catalogados, bajo_minimo y sin_stock."""
    if umbral_minimo < 0:
        raise ValueError("El umbral mínimo no puede ser negativo.")

    en_stock_set: set[str] = set(stock_actual.keys())
    faltantes: set[str] = codigos_oficiales - en_stock_set
    no_catalogados: set[str] = en_stock_set - codigos_oficiales

    bajo_minimo: set[str] = set()
    sin_stock: set[str] = set()
    prod: str
    uds: int
    for prod, uds in stock_actual.items():
        if uds == 0:
            sin_stock.add(prod)
        if uds < umbral_minimo:
            bajo_minimo.add(prod)

    informe: dict[str, set[str]] = {
        "faltantes": faltantes,
        "no_catalogados": no_catalogados,
        "bajo_minimo": bajo_minimo,
        "sin_stock": sin_stock,
    }
    return informe


# Ordena los productos por unidades (ascendente o descendente) y devuelve el producto con más stock.
def ranking_y_lider_stock(
    stock_actual: dict[str, int],
    descendente: bool = True
) -> tuple[list[tuple[str, int]], tuple[str, int] | None]:
    """Devuelve (lista_ordenada_tuplas, par_maximo_o_None)."""
    if len(stock_actual) == 0:
        vacio: list[tuple[str, int]] = []
        return vacio, None

    ranking: list[tuple[str, int]] = sorted(
        stock_actual.items(),
        key=lambda item: (item[1], item[0]),
        reverse=descendente,
    )
    lider: tuple[str, int] = max(stock_actual.items(), key=lambda item: item[1])
    return ranking, lider


# Muestra el menú de inventario y devuelve la opción seleccionada (0 a 3) controlando ValueError.
def pedir_opcion_inventario() -> int:
    """Muestra opciones de auditoría de stock y devuelve opción válida entre 0 y 3."""
    print("\n=== MENÚ DE INVENTARIO ===")
    print("1. Ver stock actualizado y movimientos rechazados")
    print("2. Ver auditoría de conjuntos (faltantes, bajo mínimo, sin stock)")
    print("3. Ver ranking y producto líder")
    print("0. Salir")

    opcion: int = 0
    valido: bool = False
    intento: int = 0

    while intento < 5 and not valido:
        texto: str = input("Selecciona opción (0-3): ").strip()
        try:
            cand: int = int(texto)
            if 0 <= cand <= 3:
                opcion = cand
                valido = True
            else:
                print("Error: elige entre 0 y 3.")
        except ValueError:
            print("Error: introduce un número entero.")
        intento += 1

    if not valido:
        raise ValueError("No se eligió una opción válida de inventario.")

    return opcion


# Coordina la conciliación de inventario, validación de entradas y menú de salida.
def main() -> None:
    """Ejecuta el ejercicio 2 con validación de entradas y manejo de ValueError."""
    stock_base: dict[str, int] = {"A1": 10, "B2": 3, "C3": 0}
    oficiales: set[str] = {"A1", "B2", "C3", "D4"}

    try:
        umbral: int = pedir_entero_no_negativo("Umbral mínimo de stock: ")
        movs: list[tuple[str, int]] = pedir_movimientos_stock(
            "Movimientos (ej. A1:-4, C3:6): "
        )
        stock_ok: dict[str, int]
        rechazos: list[tuple[str, int]]
        stock_ok, rechazos = aplicar_movimientos_stock(stock_base, movs)
        auditoria: dict[str, set[str]] = auditar_conjuntos_catalogo(stock_ok, oficiales, umbral)
        ranking: list[tuple[str, int]]
        lider: tuple[str, int] | None
        ranking, lider = ranking_y_lider_stock(stock_ok, True)

        opcion: int = pedir_opcion_inventario()
        if opcion == 1:
            print("Stock final:", stock_ok)
            print("Movimientos rechazados:", rechazos)
        elif opcion == 2:
            print("Auditoría de conjuntos:", auditoria)
        elif opcion == 3:
            print("Ranking:", ranking)
            print("Líder:", lider)
        else:
            print("Saliendo del control de inventario.")
    except ValueError as err:
        print(f"Error controlado: {err}")


if __name__ == "__main__":
    main()