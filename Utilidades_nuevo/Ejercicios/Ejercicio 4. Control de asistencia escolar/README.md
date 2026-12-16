Un instituto necesita controlar la asistencia de sus alumnos durante una jornada.

Se dispone de dos conjuntos:
matriculados: set[str] = {    "Ana", "Luis", "Marta", "Pablo", "Carlos", "Lucia"}presentes: set[str] = {    "Ana", "Marta", "Carlos"}


Se pide desarrollar:
1. calcular_ausentes(matriculados, presentes)
   
   Devuelve los alumnos que están matriculados pero no han asistido.
2. calcular_visitantes(presentes, matriculados)
   
   Devuelve los alumnos presentes que no aparecen matriculados.
3. calcular_asistencia(matriculados, presentes)
   
   Devuelve el porcentaje de asistencia.
4. comparar_jornadas(dia1, dia2)
   
   Recibe dos conjuntos de alumnos presentes y devuelve:
   - Alumnos que asistieron ambos días.
   - Alumnos que solamente asistieron el primer día.
   - Alumnos que asistieron exactamente uno de los dos días.
5. registrar_asistencia(asistencia, fecha, presentes)
   
   Almacena los alumnos presentes en un diccionario cuya clave sea la fecha y cuyo valor sea un conjunto.
6. resumen_asistencia(asistencia)
   
   Muestra el número de asistentes de cada jornada y calcula qué alumnos han asistido más días.
Condiciones:
- Utilizar union(), intersection(), difference() y symmetric_difference().
- Utilizar issubset() o issuperset() en alguna comprobación.
- Gestionar correctamente un conjunto vacío para evitar divisiones entre cero.
- No utilizar listas para resolver operaciones que corresponden a conjuntos.