"""Módulo de entrada, validación de datos y selección de menús."""


# Solicita un número entero válido y comprueba opcionalmente un rango mínimo y máximo.
def pedir_entero(mensaje: str, minimo: int | None = None, maximo: int | None = None) -> int:
    """Solicita un entero válido y verifica un rango opcional."""
    if minimo is not None and maximo is not None and minimo > maximo:
        raise ValueError("El mínimo no puede ser mayor que el máximo.")

    valido: bool = False
    resultado: int = 0

    while not valido:
        entrada: str = input(mensaje).strip()
        try:
            numero: int = int(entrada)
            fuera_rango: bool = False

            if minimo is not None and numero < minimo:
                print(f"El valor debe ser mayor o igual que {minimo}.")
                fuera_rango = True

            if maximo is not None and numero > maximo:
                print(f"El valor debe ser menor o igual que {maximo}.")
                fuera_rango = True

            if not fuera_rango:
                resultado = numero
                valido = True
        except ValueError:
            print("Error: debes introducir un número entero válido.")

    return resultado


# Solicita un número decimal válido (acepta coma o punto) y comprueba un rango opcional.
def pedir_float(mensaje: str, minimo: float | None = None, maximo: float | None = None) -> float:
    """Solicita un número decimal válido dentro de un rango opcional."""
    if minimo is not None and maximo is not None and minimo > maximo:
        raise ValueError("El mínimo no puede ser mayor que el máximo.")

    valido: bool = False
    resultado: float = 0.0

    while not valido:
        entrada: str = input(mensaje).strip().replace(",", ".")
        try:
            numero: float = float(entrada)
            fuera_rango: bool = False

            if minimo is not None and numero < minimo:
                print(f"El valor debe ser mayor o igual que {minimo}.")
                fuera_rango = True

            if maximo is not None and numero > maximo:
                print(f"El valor debe ser menor o igual que {maximo}.")
                fuera_rango = True

            if not fuera_rango:
                resultado = numero
                valido = True
        except ValueError:
            print("Error: debes introducir un número decimal válido.")

    return resultado


# Solicita un número entero obligatorio dentro del intervalo [minimo, maximo].
def pedir_entero_rango(mensaje: str, minimo: int, maximo: int) -> int:
    """Lee un entero válido comprendido entre minimo y maximo."""
    if minimo > maximo:
        raise ValueError("El mínimo no puede ser mayor que el máximo.")

    numero_elegido: int = pedir_entero(mensaje, minimo, maximo)
    return numero_elegido


# Solicita un número decimal obligatorio dentro del intervalo [minimo, maximo].
def pedir_decimal_rango(mensaje: str, minimo: float, maximo: float) -> float:
    """Lee un float válido (con punto o coma) dentro del intervalo indicado."""
    if minimo > maximo:
        raise ValueError("El mínimo no puede ser mayor que el máximo.")

    decimal_elegido: float = pedir_float(mensaje, minimo, maximo)
    return decimal_elegido


# Solicita una cadena no vacía y devuelve su versión sin espacios exteriores.
def pedir_texto_no_vacio(mensaje: str) -> str:
    """Solicita una cadena no vacía."""
    texto_valido: str = ""
    hay_texto: bool = False

    while not hay_texto:
        texto: str = input(mensaje).strip()
        if texto != "":
            texto_valido = texto
            hay_texto = True
        else:
            print("Error: el texto no puede estar vacío.")

    return texto_valido


# Solicita una confirmación de sí o no y devuelve un booleano.
def pedir_confirmacion(mensaje: str) -> bool:
    """Solicita 's' o 'n' y devuelve True para sí o False para no."""
    confirmado: bool = False
    respuesta_final: bool = False

    while not confirmado:
        respuesta: str = input(f"{mensaje} (s/n): ").strip().lower()
        if respuesta in ("s", "si", "sí"):
            respuesta_final = True
            confirmado = True
        elif respuesta in ("n", "no"):
            respuesta_final = False
            confirmado = True
        else:
            print("Error: responde con 's' o 'n'.")

    return respuesta_final


# Solicita una secuencia de enteros separados por espacios o comas y devuelve una lista.
def pedir_lista_enteros(mensaje: str) -> list[int]:
    """Lee enteros separados por comas o espacios; devuelve [] si está vacío."""
    entrada: str = input(mensaje).strip()
    if entrada == "":
        vacia: list[int] = []
        return vacia

    limpia: str = entrada.replace(",", " ")
    partes: list[str] = limpia.split()
    numeros: list[int] = []

    parte: str
    for parte in partes:
        try:
            valor: int = int(parte)
            numeros.append(valor)
        except ValueError:
            raise ValueError("Todos los identificadores deben ser números enteros")

    return numeros


# Muestra un menú numerado a partir de una lista de opciones y devuelve la elegida (0 para salir).
def mostrar_y_pedir_opcion(titulo: str, opciones: list[str]) -> int:
    """Muestra título, opciones enumeradas del 1..N y 0 para salir; devuelve opción."""
    print(f"\n=== {titulo} ===\n")
    indice: int
    texto_opcion: str
    for indice, texto_opcion in enumerate(opciones, start=1):
        print(f"{indice}. {texto_opcion}")
    print("0. Salir")

    opcion: int = pedir_entero_rango("\nSelecciona una opción: ", 0, len(opciones))
    return opcion