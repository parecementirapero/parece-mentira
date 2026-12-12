# Lote 2026-12-11-tarde — estado

_Agente 20:00 (Jorge). La tarea de las 20:00 del 11-12 se disparó el 12-12 a las 18:07 (Europe/Madrid). Chat: https://claude.ai/code/session_019BG1dJ6BGad4v1wEtBB6de_

## Estado: **pendiente de voz** (guiones, locuciones y metadatos hechos; sin arte ni render)

ElevenLabs (API, 12-12 ≈18:10, plan starter): 39.171 de 40.000 usados → **quedan 829 caracteres** (igual desde el 05-12); el lote necesita ≈2.300 (01: 737, 02: 785, 03: 775). Sin voz alternativa (AGENTE §4): no se genera nada ni se gasta el resto. Renovación el 15-12.

## Pasos
- [x] Reserva (da1ece7).
- [x] Mac de Jorge responde (carpeta local OK).
- [x] Créditos: 829 → no llega → «pendiente de voz».
- [x] Tendencias: no hay `lotes/tendencias/2026-12-11.md` ni del 12 (el último es del 28-11); no se hizo el análisis (lote sin voz). Ningún vídeo sale de tendencias.
- [x] 3 temas verificados (2 o más fuentes por dato; matices en `guiones.md`), sin repetir «Usados» (incluidos los bancos 2026-12-09/10). No hay lote de mañana del 11-12 con el que chocar.
- [x] Guiones (`motor.guion` sin ❌) en `guiones.md`, locuciones en `locuciones/NN.txt`, metadatos (con `portada`) en `metadatos.json`.
- [x] Correo de aviso [AVISO] (id 1a26b3d045e569c4).
- [ ] Arte (`ilus_1211t.py` sobre los módulos del vídeo largo), `gen_NN.py`, voz → render → `motor.calidad --mp4` → portadas → fichas → chat → correo de revisión. Mismo camino que `lotes/2026-12-08-tarde/estado.md` → «Cuando haya voz».
- [ ] Datos de Studio (§1.8) y comentarios (§8b): sin hacer en este turno.

## Avisos de `motor.guion` (justificados)
- Los tres: 137–142 palabras (objetivo 150–160): a propósito, [firme] guiones hacia 130–145 palabras.

## Decisiones según las estadísticas
- **[firme] primer segundo**: objeto grande en acción en el fotograma 0 y gancho de ≤ 5 palabras.
- **[firme] guiones cortos**: 137–142 palabras (≈49–50 s).
- **[firme] Latinoamérica 76 %**: sin expresiones de España («ruedita», «tenderos», referencias universales).
- **[tendencia] Espacio gana**: el 01 es de Espacio (agujero negro de Perseo).
- **Experimento del lote: gancho de pregunta en el 03** («¿Sabías que brillas?», 3 palabras): la pregunta gana en % visto y a los 3 s (3 vídeos) pero solo hay 1 dato de «se quedaron viendo» (47,7 %). Se espera > 65 % «se quedaron viendo». Los otros dos: dato (01) y negación (02), como en los que mejor van.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Agujero negro enorme con anillos de onda que se expanden por el gas | «Este agujero negro canta.» (4) | nicho |
| 02 | Martillo que golpea un cincel sobre una lata y saltan chispas | «Las latas no tenían abrelatas.» (5) | universal |
| 03 | Silueta de una persona en la oscuridad que empieza a brillar | «¿Sabías que brillas?» (3) | universal |
