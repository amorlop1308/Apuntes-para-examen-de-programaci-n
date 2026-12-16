# Guía rápida de utilidades — RA6 (Estructuras avanzadas de datos)

Carpeta de referencia para resolver los ejercicios prácticos en **Visual Studio Code**.
Todas las funciones siguen las mismas reglas:
- Sin `while True`, `continue` ni `break`.
- Tipos explícitos en variables, parámetros y retornos (`list[int]`, `dict[str, float]`, `set[str]`, `tuple[...]`).
- Comentario encima de cada función y `docstring` dentro.
- Lógica separada de `input()` y `print()` siempre que sea posible.

---

## 1. ¿Qué archivo abrir según lo que pida el enunciado?

- **Leer o validar datos del usuario / mostrar menú** -> `01_entradas.py`
- **Listas, vectores, `enumerate`, `zip`, `slicing`, copias, ordenar, filtrar o particionar** -> `02_listas_y_vectores.py`
- **Matrices, rejillas, salas, parking, filas/columnas, diagonales, simetría, bordes o vecinos** -> `03_matrices_y_rejillas.py`
- **Diccionarios, conjuntos (`set`), parejas, catálogos o cruzar matrices con colecciones** -> `04_diccionarios_y_conjuntos.py`
- **Totales, medias, mínimos/máximos con `key`, categorías, calificaciones o base para un problema** -> `05_agregaciones_y_plantilla.py`

---

## 2. Mapa detallado por archivo

### `01_entradas.py` — Entradas, validaciones y menús
- **Números con validación y rango opcional:** `pedir_entero`, `pedir_float` -> devuelven `int` o `float`.
- **Números obligatorios dentro de `[minimo, maximo]`:** `pedir_entero_rango`, `pedir_decimal_rango` -> devuelven `int` o `float` (lanza `ValueError` si `minimo > maximo`).
- **Texto y confirmación:** `pedir_texto_no_vacio` (devuelve `str`), `pedir_confirmacion` (devuelve `bool`).
- **Secuencia de enteros y menú:** `pedir_lista_enteros` (devuelve `list[int]`), `mostrar_y_pedir_opcion` (devuelve `int`, `0` para salir).

### `02_listas_y_vectores.py` — Listas, vectores, iteradores y tuplas
- **Vectores y puntos:** `producto_escalar_vectores` (`int`), `sumar_vectores` (`list[int]`), `multiplicar_por_escalar` (`list[int]`), `distancia_entre_puntos` (`float`), `indices_coincidentes` (`list[int]`).
- **Acceso, copias y métodos de lista:** `inspeccionar_lista_basica` (índices, `1:4`, `in`/`not in`), `demostrar_copia_vs_asignacion` (`.copy()` / `list()`), `practicar_metodos_lista` (`extend`, `insert`, `remove`, `pop`, `count`, `index`), `insertar_en_copia`.
- **Transformar, ordenar, limpiar y particionar:** `filtrar_precios_minimos` (`list[str]`), `concatenar_y_transformar_pares` (`list[int]`), `ordenar_listas_comparativa` (`sorted` y `.sort(reverse=True)`), `eliminar_duplicados_ordenados` (`list[int]`), `particionar_por_umbral` (`tuple[list[int], list[int]]`).
- **Iteradores y tuplas:** `combinar_etiquetas_y_valores` (`zip`), `combinar_tres_listas` (`zip` de 3 listas), `enumerar_elementos` (`enumerate`), `diferencias_consecutivas` (`range(len(...) - 1)`), `desempaquetar_tupla_con_resto` (`primero, *resto`).

### `03_matrices_y_rejillas.py` — Matrices, rejillas y tableros
- **Crear matrices (con o sin `random`):** `crear_matriz`, `crear_matriz_constante`, `crear_matriz_consecutiva`, `crear_matriz_identidad`, `crear_rejilla_aleatoria`, `crear_parking`.
- **Dimensiones y visualización:** `obtener_dimensiones` (`tuple[int, int]`), `mostrar_matriz`, `mostrar_parking`, `mostrar_rejilla_simbolos`, `mostrar_con_coordenadas` (`enumerate`), `mostrar_tabla_numerada`.
- **Filas, columnas y búsquedas:** `sumar_filas`, `sumar_columnas`, `media_de_fila`, `fila_con_mayor_suma`, `buscar_valor_matriz`, `buscar_y_contar_valor`, `contar_valor_rejilla`, `contar_plazas_libres`.
- **Modificar y reservar:** `ocupar_celda_base_uno` (coordenadas base 1), `ocupar_plaza` (coordenadas base 1), `modificar_en_copia` (sin mutar original).
- **Operaciones matemáticas / de tablero:** `trasponer_matriz`, `obtener_diagonal_principal`, `maximo_con_posicion`, `sumar_diagonales_cuadrada`, `es_matriz_simetrica`, `sumar_borde_matriz`, `reflejar_horizontalmente`, `contar_vecinos_ortogonales`.
- **Casos aplicados y aplanado:** `calcular_porcentaje_ocupacion`, `hay_dos_libres_juntas_en_fila`, `analizar_temperaturas_semanales`, `actualizar_stock_almacen`, `calcular_promedios_por_fila`, `aplanar_filtrar_y_ordenar`.

### `04_diccionarios_y_conjuntos.py` — Diccionarios, conjuntos y cruces
- **Emparejamiento y catálogo:** `emparejar_elementos`, `mostrar_resultado_parejas`, `inicializar_catalogo_rejillas`, `obtener_matriz_catalogo`, `listar_claves_ordenadas`.
- **Conjuntos (`set`):** `comparar_conjuntos` (`|`, `&`, `-`, `^`), `operaciones_completas_conjuntos` (`union`, `intersection`, `difference`, `symmetric_difference`), `analizar_relaciones_conjuntos` (`issubset`, `issuperset`, `==`, `isdisjoint`), `cumple_requisitos`, `son_conjuntos_disjuntos`, `descartar_de_conjunto` (`discard`), `modificar_conjunto_seguro` (`add`, `remove`, `discard`), `interseccion_multiple`.
- **Diccionarios (`dict`):** `agrupar_elementos`, `contar_frecuencias`, `ordenar_diccionario_por_valor`, `fusionar_diccionarios`, `filtrar_por_valor_minimo`, `calcular_medias_anidadas`, `consultar_valor_seguro` (`get`), `extraer_vistas_diccionario` (`keys`, `values`, `items`), `extraer_y_eliminar_clave` (`pop`), `aplicar_actualizaciones` (`update`), `construir_diccionario_desde_listas`.
- **Cruce matriz <-> colecciones:** `matriz_a_diccionario_coordenadas`, `valores_comunes_entre_matrices`, `resumir_tabla_por_etiqueta`.

### `05_agregaciones_y_plantilla.py` — Agregaciones, resúmenes y plantilla
- **Estadísticas y máximos/mínimos:** `resumen_estadistico`, `obtener_mejor_registro` (`max` con `key`), `extremos_por_clave` (`min` y `max` con `key`).
- **Agrupación y resúmenes:** `acumular_por_categoria`, `resumir_calificaciones`.
- **Base para armar un ejercicio:** `resolver_problema`, `mostrar_resultado_problema`.

---

## 3. Rutina rápida durante el examen en VS Code
1. Pulsa `Ctrl + Shift + F` para buscar una palabra clave (`diagonal`, `set`, `zip`, `get`, `fila`, `media`) en todos los archivos.
2. Pulsa `Ctrl + Shift + O` dentro de un archivo para saltar directo a la función que necesites.
3. Copia solo las funciones necesarias a tu archivo del problema, adapta nombres/mensajes al enunciado y comprueba que no quede código muerto ni `while True` / `break` / `continue`.