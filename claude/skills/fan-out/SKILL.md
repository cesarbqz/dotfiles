---
name: fan-out
description: Investiga una pregunta amplia con varios agentes en paralelo y sintetiza un único resultado. Úsala para comparar APIs, librerías o competidores, explorar un código grande o reunir información de muchas fuentes. No para preguntas que se resuelven con una búsqueda.
argument-hint: "[pregunta]"
---
# Fan-out / fan-in

Pregunta: $ARGUMENTS

1. **Divide** la pregunta en 3 a 6 líneas independientes que no se solapen. Si salen menos de 3, investígalo tú directamente. Enseña las líneas en una frase cada una y continúa.
2. **Lanza** un agente `investigador` por línea, todos en el mismo mensaje para que corran en paralelo. Cada encargo debe entenderse solo: contexto mínimo, su pregunta y qué queda fuera.
3. **Sintetiza** tú los resultados:
   - une lo repetido y di cuántos agentes coinciden;
   - conserva los hallazgos atípicos, marcados como tales;
   - si dos se contradicen, comprueba la fuente antes de elegir.
4. **Entrega** la respuesta primero, luego los hallazgos por impacto y esfuerzo con sus fuentes, y al final lo que queda sin resolver.

Si un agente falla o vuelve vacío, dilo; no lo suplas con suposiciones.
