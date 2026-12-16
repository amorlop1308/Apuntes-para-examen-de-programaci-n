Desarrolla un programa que gestione una partida simplificada de Blackjack entre varios jugadores.

Cada carta será una tupla:

(valor, puntos)

Por ejemplo, un as podría representarse como ("As", 11) y un rey como ("Rey", 10).

Los jugadores se almacenarán en un diccionario:

dict[str, list[tuple[str, int]]]

El programa debe permitir:
1. Crear una baraja utilizando listas y tuplas.
2. Repartir dos cartas a cada jugador.
3. Calcular los puntos de cada jugador.
4. Ajustar el valor del as cuando sea necesario para no superar 21.
5. Mostrar las cartas y puntuaciones utilizando enumerate().
6. Comparar las puntuaciones de todos los jugadores.
7. Obtener el ganador utilizando max() y key.
8. Mostrar cuántos jugadores han superado los 21 puntos.
9. Mostrar una clasificación ordenada.
Qué practicarías especialmente:
- Listas de tuplas.
- Diccionarios con valores que son listas.
- enumerate() y zip().
- Ordenación y agregaciones.
- Tuplas y desempaquetado.
- Funciones con listas como parámetros y retornos.
No hace falta implementar una partida profesional: interesa practicar las estructuras de datos.