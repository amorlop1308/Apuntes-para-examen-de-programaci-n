Una estación meteorológica registra las temperaturas de varias localidades durante una semana.

Los datos se almacenarán en un diccionario donde cada localidad tendrá una matriz de 7 filas y 3 columnas:
- Columna 1: temperatura mínima.
- Columna 2: temperatura máxima.
- Columna 3: temperatura media.
Ejemplo:
temperaturas: dict[str, list[list[float]]] = {    "Cadiz": [        [15.0, 23.0, 19.0],        [16.0, 24.0, 20.0],        [14.0, 22.0, 18.0]    ],    "Sevilla": [        [18.0, 30.0, 24.0],        [19.0, 32.0, 25.5],        [17.0, 29.0, 23.0]    ]}


Para simplificar el ejercicio, los datos pueden contener cualquier número de días.

Se pide desarrollar:
1. registrar_temperaturas(temperaturas, localidad, registros)
   
   Añade una localidad con su matriz de temperaturas.
2. calcular_media_localidad(temperaturas, localidad)
   
   Calcula la media de las temperaturas medias registradas.
3. temperatura_extrema(temperaturas, localidad)
   
   Devuelve una tupla con la temperatura máxima registrada y el día en que se produjo.
4. localidad_mas_calida(temperaturas)
   
   Devuelve la localidad con mayor temperatura media general.
5. calcular_resumen(temperaturas)
   
   Devuelve un diccionario con la temperatura media de cada localidad.
6. mostrar_informe(temperaturas)
   
   Muestra un informe ordenado por temperatura media, de mayor a menor.
Condiciones:
- Utilizar índices para acceder a las columnas.
- Utilizar max() y min() con key cuando corresponda.
- No modificar las matrices originales al generar el informe.
- Controlar localidades sin registros.