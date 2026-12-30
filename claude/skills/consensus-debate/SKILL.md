---
name: consensus-debate
description: Explora o decide un problema difícil con varios agentes que lo analizan desde encuadres distintos. Consenso para generar y votar ideas; debate por rondas para elegir entre opciones. Úsala cuando el usuario pida consenso, debate, sondear agentes o poner a prueba una decisión. Gasta muchos tokens.
argument-hint: "[consenso|debate] [problema]"
---
<!-- Basada en la idea de MagnusTautra/agent-debate-skill (MIT) y en el curso de Nick Saraev. -->
# Consensus and debate

Petición: $ARGUMENTS

Elige el modo si no viene indicado: **consenso** para "¿qué opciones hay?", **debate** para "¿cuál de estas elijo?". Si la respuesta es evidente, contéstala y no lances agentes.

Usa agentes `general-purpose` con modelo `sonnet`. Dales a todos el mismo contexto y cambia solo el encuadre. Pídeles que no modifiquen nada.

Encuadres: conservador (mínimo riesgo) · ambicioso (máximo impacto) · a contracorriente (qué se da por hecho y es falso) · primeros principios · usuario final · presupuesto mínimo (80% del valor con el 20% del esfuerzo) · modos de fallo · cazador de ideas poco obvias.

## Consenso
1. Lanza de 5 a 8 agentes en paralelo, cada uno con un encuadre. Cada uno devuelve de 5 a 10 ideas, con una frase de justificación.
2. Agrupa las ideas equivalentes y cuenta cuántos agentes proponen cada una.
3. Entrega una tabla de idea, votos y motivo. Separa **consenso** (60% o más), **división** (varios, sin mayoría) y **atípicas** que merezcan atención.

## Debate
1. Ronda 1: de 3 a 5 agentes, en paralelo y sin verse, eligen una opción y la justifican.
2. Ronda 2: cada uno recibe todas las respuestas. Puede cambiar de opinión, combinar o rebatir, explicando por qué.
3. Ronda 3 solo si sigue habiendo desacuerdo de fondo. No hagas más de 3.
4. Entrega: recomendación, confianza (alta, media o baja), en qué coincidieron, en qué no, y la duda que más podría cambiar la decisión.

Los votos no son pruebas: los agentes comparten modelo y sesgos. Comprueba los datos que sostienen la conclusión y deja la decisión al usuario.
