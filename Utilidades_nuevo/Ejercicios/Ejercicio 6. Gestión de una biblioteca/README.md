Una biblioteca quiere gestionar sus libros y los préstamos realizados.

Cada libro se identificará mediante un código y almacenará:
- Título.
- Autor.
- Número de ejemplares disponibles.
Se utilizará un diccionario:
libros: dict[int, tuple[str, str, int]] = {    1: ("Don Quijote", "Cervantes", 3),    2: ("La Celestina", "Fernando de Rojas", 2),    3: ("El principito", "Saint-Exupery", 5),    4: ("1984", "George Orwell", 4)}


Los préstamos se almacenarán en otro diccionario, donde la clave será el nombre del lector y el valor será un conjunto de códigos de libros prestados.
prestamos: dict[str, set[int]] = {    "Ana": {1, 3},    "Luis": {2},    "Marta": {1, 4}}


Se pide desarrollar:
1. prestar_libro(libros, prestamos, lector, codigo)
   
   Registra un préstamo si el libro existe y quedan ejemplares disponibles. No permite que un lector solicite dos veces el mismo libro.
2. devolver_libro(libros, prestamos, lector, codigo)
   
   Registra la devolución y actualiza las existencias.
3. libros_de_lector(prestamos, lector)
   
   Devuelve los códigos de los libros que tiene prestados un lector.
4. lectores_de_libro(prestamos, codigo)
   
   Devuelve un conjunto con todos los lectores que tienen prestado ese libro.
5. libro_mas_prestado(prestamos)
   
   Devuelve el código del libro que aparece en más conjuntos de préstamos.
6. resumen_biblioteca(libros, prestamos)
   
   Muestra:
   - Total de libros registrados.
   - Total de ejemplares disponibles.
   - Total de préstamos activos.
   - Lector con más libros prestados.
   - Libro prestado a más lectores.
Condiciones:
- Utilizar conjuntos para almacenar los préstamos.
- Utilizar add(), remove() o discard() según corresponda.
- Utilizar diccionarios para mantener las existencias.
- Utilizar sum(), max() y len() cuando proceda.
- Controlar correctamente los lectores sin préstamos y los libros sin préstamos.