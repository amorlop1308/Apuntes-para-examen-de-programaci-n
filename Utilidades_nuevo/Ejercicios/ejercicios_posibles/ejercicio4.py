"""Gestión de turnos con validación de entrada, detección de duplicados y menú."""


# Solicita turnos en formato 'Empleado:Dia:Horas' y devuelve lista de tuplas validada.
def pedir_turnos_validados(mensaje: str) -> list[tuple[str, str, int]]:
    """Parsea 'Ana:Lunes:8, Luis:Martes:6' en [(empleado, dia, horas)]; lanza ValueError si falla."""
    entrada: str = input(mensaje).strip()
    if entrada == "":
        raise ValueError("Debes introducir al menos un turno.")

    bloques: list[str] = entrada.split(",")
    turnos: list[tuple[str, str, int]] = []
    bloque: str

    for bloque in bloques:
        partes: list[str] = [p.strip() for p in bloque.split(":")]
        if len(partes) != 3:
            raise ValueError(f"Formato incorrecto en '{bloque}'. Usa Empleado:Dia:Horas.")

        empleado: str = partes[0]
        dia: str = partes[1].capitalize()
        if empleado == "" or dia == "":
            raise ValueError("El nombre del empleado y el día no pueden estar vacíos.")

        try:
            horas: int = int(partes[2])
        except ValueError:
            raise ValueError(f"Las horas en '{bloque}' deben ser un número entero.")

        if horas <= 0:
            raise ValueError(f"Las horas en '{bloque}' deben ser mayores que cero.")

        turnos.append((empleado, dia, horas))

    return turnos


# Registra turnos (empleado, dia, horas) agrupando en dict[empleado, list[tuple[str, int]]].
def agrupar_turnos_por_empleado(
    registros: list[tuple[str, str, int]]
) -> dict[str, list[tuple[str, int]]]:
    """Agrupa (dia, horas) por empleado validando que las horas sean positivas."""
    agenda: dict[str, list[tuple[str, int]]] = {}
    empleado: str
    dia: str
    horas: int

    for empleado, dia, horas in registros:
        if horas <= 0:
            raise ValueError(f"Las horas de '{empleado}' el '{dia}' deben ser mayores que cero.")
        if empleado not in agenda:
            agenda[empleado] = []
        agenda[empleado].append((dia, horas))

    return agenda


# Detecta empleados que tienen más de un turno asignado en el mismo día.
def detectar_dias_duplicados_por_empleado(
    agenda: dict[str, list[tuple[str, int]]]
) -> dict[str, set[str]]:
    """Devuelve {empleado: {dias_repetidos}} solo para empleados con días duplicados."""
    conflictos: dict[str, set[str]] = {}
    empleado: str
    turnos: list[tuple[str, int]]

    for empleado, turnos in agenda.items():
        vistos_hoy: set[str] = set()
        repetidos_hoy: set[str] = set()
        dia_turno: str
        _horas: int

        for dia_turno, _horas in turnos:
            if dia_turno in vistos_hoy:
                repetidos_hoy.add(dia_turno)
            else:
                vistos_hoy.add(dia_turno)

        if len(repetidos_hoy) > 0:
            conflictos[empleado] = repetidos_hoy

    return conflictos


# Calcula total de horas por empleado y devuelve el empleado con mayor carga horaria.
def calcular_carga_horaria(
    agenda: dict[str, list[tuple[str, int]]]
) -> tuple[dict[str, int], str | None]:
    """Devuelve ({empleado: total_horas}, empleado_con_mas_horas_o_None)."""
    if len(agenda) == 0:
        vacio: dict[str, int] = {}
        return vacio, None

    totales_horas: dict[str, int] = {}
    empleado: str
    turnos: list[tuple[str, int]]

    for empleado, turnos in agenda.items():
        suma_emp: int = sum(horas_t for _dia_t, horas_t in turnos)
        totales_horas[empleado] = suma_emp

    top_empleado: str = max(totales_horas.keys(), key=lambda nombre: totales_horas[nombre])
    return totales_horas, top_empleado


# Muestra el menú de la agenda de turnos y devuelve una opción válida entre 0 y 3.
def pedir_opcion_turnos() -> int:
    """Imprime las opciones del ejercicio 4 y devuelve una opción entera en [0, 3]."""
    print("\n=== MENÚ AGENDA DE TURNOS ===")
    print("1. Ver agenda agrupada por empleado")
    print("2. Ver días duplicados por empleado")
    print("3. Ver total de horas y mayor carga")
    print("0. Salir")

    opcion: int = 0
    ok: bool = False
    intentos: int = 0

    while intentos < 5 and not ok:
        texto: str = input("Selecciona opción (0-3): ").strip()
        try:
            cand: int = int(texto)
            if 0 <= cand <= 3:
                opcion = cand
                ok = True
            else:
                print("Error: la opción debe estar entre 0 y 3.")
        except ValueError:
            print("Error: introduce un número entero.")
        intentos += 1

    if not ok:
        raise ValueError("Opción inválida tras varios intentos.")

    return opcion


# Coordina la lectura de turnos, cálculos y selección de informe controlando ValueError.
def main() -> None:
    """Ejecuta el ejercicio 4 con validación de entradas y manejo de ValueError."""
    try:
        entradas: list[tuple[str, str, int]] = pedir_turnos_validados(
            "Turnos (ej. Ana:Lunes:8, Ana:Lunes:4, Luis:Martes:6): "
        )
        agenda: dict[str, list[tuple[str, int]]] = agrupar_turnos_por_empleado(entradas)
        conflictos: dict[str, set[str]] = detectar_dias_duplicados_por_empleado(agenda)
        totales: dict[str, int]
        mayor_emp: str | None
        totales, mayor_emp = calcular_carga_horaria(agenda)

        opcion: int = pedir_opcion_turnos()
        if opcion == 1:
            print("Agenda:", agenda)
        elif opcion == 2:
            print("Días repetidos:", conflictos)
        elif opcion == 3:
            print("Horas totales:", totales)
            print("Mayor carga:", mayor_emp)
        else:
            print("Saliendo de la agenda de turnos.")
    except ValueError as err:
        print(f"Error controlado: {err}")


if __name__ == "__main__":
    main()