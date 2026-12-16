Desarrolla un programa que permita gestionar una partida de Buscaminas mediante matrices.

El tablero tendrá:
- Una matriz con las minas: True si hay una mina y False si no.
- Una matriz visible para el jugador: -1 si la casilla está oculta, -2 si contiene una bandera y un número de 0 a 8 si está descubierta.
El programa debe tener estas funciones:
1. crear_tablero(filas, columnas): crea las matrices.
2. colocar_minas(tablero, minas): coloca las minas.
3. contar_minas_vecinas(tablero, fila, columna): cuenta las minas de las ocho casillas vecinas.
4. descubrir_casilla(tablero, visible, fila, columna): descubre una casilla.
5. poner_bandera(visible, fila, columna): coloca o quita una bandera.
6. contar_casillas_descubiertas(visible): cuenta las casillas descubiertas.
7. mostrar_tablero(visible): muestra el tablero.
8. comprobar_victoria(tablero, visible): comprueba si se han descubierto todas las casillas sin minas.
Qué practicarías especialmente:
- Matrices de dos dimensiones.
- Recorridos anidados.
- Índices y límites de las matrices.
- Búsqueda y recuento de elementos.
- Procesamiento de vecinos.
- Parámetros y retornos de funciones.