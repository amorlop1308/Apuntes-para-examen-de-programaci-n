Una tienda de videojuegos necesita un programa para gestionar su catálogo de productos.

Cada videojuego tendrá:
- Código identificador.
- Nombre.
- Precio.
- Unidades disponibles.
La información se almacenará en un diccionario donde la clave será el código del videojuego y el valor será una tupla con el nombre, precio y unidades disponibles.

Ejemplo:
catalogo: dict[int, tuple[str, float, int]] = {    101: ("Minecraft", 24.99, 10),    102: ("FIFA", 49.99, 5),    103: ("Mario Kart", 39.99, 8)}


Se pide desarrollar las siguientes funciones:
1. mostrar_catalogo(catalogo)
   
   Muestra todos los videojuegos con sus datos.
2. buscar_videojuego(catalogo, codigo)
   
   Devuelve la información del videojuego o None si no existe.
3. actualizar_stock(catalogo, codigo, unidades)
   
   Modifica las unidades disponibles de un videojuego. No permite cantidades negativas.
4. calcular_valor_inventario(catalogo)
   
   Calcula el valor económico total del inventario:
   
   \[
   \sum (precio \times unidades)
   \]
5. videojuego_mas_caro(catalogo)
   
   Devuelve el videojuego con el precio más elevado utilizando max() y key.
6. main()
   
   Implementa un menú para consultar el catálogo, buscar videojuegos, actualizar existencias y consultar el valor total.
Condiciones:
- No modificar las tuplas directamente.
- Utilizar items() para recorrer el diccionario.
- No ordenar el catálogo durante el procesamiento.