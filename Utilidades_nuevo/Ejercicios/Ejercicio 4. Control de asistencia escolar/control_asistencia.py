
# Calcula los alumnos que no han asistido.
def calcular_ausentes(
    matriculados: set[str],
    presentes: set[str]
) -> set[str]:
    """Devuelve los matriculados que no aparecen entre los presentes."""
    return matriculados - presentes


# Calcula los visitantes que no están matriculados.
def calcular_visitantes(
    matriculados: set[str],
    presentes: set[str]
) -> set[str]:
    """Devuelve los presentes que no están matriculados."""
    return presentes - matriculados


# Calcula el porcentaje de asistencia.
def porcentaje_asistencia(
    matriculados: set[str],
    presentes: set[str]
) -> float:
    """Calcula el porcentaje de matriculados que han asistido."""
    if len(matriculados) == 0:
        return 0.0

    asistentes: set[str] = matriculados & presentes
    return len(asistentes) / len(matriculados) * 100


# Compara los asistentes de dos días.
def comparar_dias(
    dia1: set[str],
    dia2: set[str]
) -> tuple[set[str], set[str], set[str]]:
    """Devuelve los asistentes comunes y los exclusivos de cada día."""
    comunes: set[str] = dia1 & dia2
    solo_dia1: set[str] = dia1 - dia2
    solo_dia2: set[str] = dia2 - dia1

    return (comunes, solo_dia1, solo_dia2)


# Muestra un resumen de asistencia.
def mostrar_resumen(
    matriculados: set[str],
    presentes: set[str]
) -> None:
    """Muestra presentes, ausentes, visitantes y porcentaje."""
    ausentes: set[str] = calcular_ausentes(matriculados, presentes)
    visitantes: set[str] = calcular_visitantes(matriculados, presentes)
    porcentaje: float = porcentaje_asistencia(matriculados, presentes)

    print("Presentes matriculados:", sorted(matriculados & presentes))
    print("Ausentes:", sorted(ausentes))
    print("Visitantes:", sorted(visitantes))
    print(f"Asistencia: {porcentaje:.2f} %")


# Ejecuta el programa.
def main() -> None:
    """Gestiona la asistencia de dos días."""
    matriculados: set[str] = {
        "Ana", "Luis", "Marta", "Pablo", "Lucía"
    }

    dia1: set[str] = {"Ana", "Luis", "Marta", "Lucía"}
    dia2: set[str] = {"Ana", "Pablo", "Lucía"}

    opcion: str = ""

    while opcion != "4":
        print("\n--- CONTROL DE ASISTENCIA ---")
        print("1. Resumen del día 1")
        print("2. Resumen del día 2")
        print("3. Comparar los dos días")
        print("4. Salir")

        opcion = input("Opción: ")

        if opcion == "1":
            mostrar_resumen(matriculados, dia1)

        elif opcion == "2":
            mostrar_resumen(matriculados, dia2)

        elif opcion == "3":
            comparacion: tuple[set[str], set[str], set[str]] = (
                comparar_dias(dia1, dia2)
            )

            print("Asistieron ambos días:", sorted(comparacion[0]))
            print("Solo el día 1:", sorted(comparacion[1]))
            print("Solo el día 2:", sorted(comparacion[2]))

        elif opcion == "4":
            print("Fin del programa.")

        else:
            print("Opción incorrecta.")


if __name__ == "__main__":
    main()
