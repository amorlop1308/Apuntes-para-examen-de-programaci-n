Un club deportivo necesita gestionar los resultados de un campeonato de natación.

Cada nadador participa en varias pruebas y obtiene un tiempo en segundos.

Los resultados se almacenarán en un diccionario:
resultados: dict[str, list[float]] = {    "Ana": [32.5, 31.8, 33.1],    "Luis": [29.4, 30.2, 28.9],    "Marta": [34.1, 33.5, 32.8],    "Pablo": [30.5, 29.8, 31.0]}


Se pide desarrollar:
1. registrar_nadador(resultados, nombre, tiempos)
   
   Añade un nadador con sus tiempos. No permite nombres repetidos ni listas vacías.
2. calcular_media(tiempos)
   
   Devuelve el tiempo medio de un nadador.
3. obtener_clasificacion(resultados)
   
   Devuelve una lista de tuplas con el nombre y la media de cada nadador, ordenada de menor a mayor tiempo.
4. mejor_nadador(resultados)
   
   Devuelve el nadador con la media más baja.
5. contar_marcas(resultados, limite)
   
   Devuelve un diccionario con los nadadores que han conseguido al menos una marca inferior al límite indicado y el número de veces que lo han conseguido.
6. mostrar_estadisticas(resultados)
   
   Muestra:
   - Número de participantes.
   - Mejor tiempo individual.
   - Tiempo medio general.
   - Clasificación de nadadores.
Condiciones:
- Utilizar sum(), min(), max() y len() cuando corresponda.
- Utilizar key en alguna operación de ordenación o búsqueda.
- No modificar los resultados originales al calcular la clasificación.