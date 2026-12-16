Un centro comercial necesita gestionar las plazas de su aparcamiento.

El aparcamiento estará representado mediante una matriz de números enteros:
- 0: plaza libre.
- 1: plaza ocupada.
- 2: plaza reservada para personas con movilidad reducida.
Ejemplo de una matriz:
parking: list[list[int]] = [    [0, 1, 0, 1, 2],    [1, 1, 0, 0, 2],    [0, 0, 1, 1, 2],    [1, 0, 0, 1, 2]]


Se pide desarrollar:
1. crear_parking(filas, columnas)
   
   Crea una matriz inicializada con plazas libres.
2. mostrar_parking(parking)
   
   Representa las plazas con:
   - L: libre.
   - O: ocupada.
   - R: reservada.
3. ocupar_plaza(parking, fila, columna)
   
   Ocupa una plaza libre. Las coordenadas empiezan en 1. Devuelve True si se ha realizado la operación.
4. liberar_plaza(parking, fila, columna)
   
   Libera una plaza ocupada. No debe permitir liberar una plaza reservada.
5. resumen_parking(parking)
   
   Devuelve una tupla con:
   - Número de plazas libres.
   - Número de plazas ocupadas.
   - Número de plazas reservadas.
6. fila_mas_ocupada(parking)
   
   Devuelve el índice de la fila con mayor número de plazas ocupadas, numerado desde 1.
Condiciones:
- No utilizar dimensiones fijas dentro de las funciones.
- No modificar la matriz en las funciones de consulta.
- Utilizar recorridos anidados.
- Resolver los empates de forma coherente, escogiendo la primera fila.