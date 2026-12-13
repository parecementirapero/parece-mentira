# Lote 2026-12-13-tarde — estado

_Agente 20:00 (Jorge). La tarea de las 20:00 del 13-12 se disparó a las 23:36 (Europe/Madrid). Chat: https://claude.ai/code/session_019BG1dL1KvEdpfqvrCNG53z_

## Estado: **pendiente de voz** (guiones, locuciones y metadatos hechos; sin arte ni render)

ElevenLabs (API, 13-12 ≈23:40, plan starter): 39.171 de 40.000 usados → **quedan 829 caracteres** (igual desde el 05-12); el lote necesita ≈2.380 (01: 792, 02: 729, 03: 912 con salto de línea). Sin voz alternativa (AGENTE §4): no se genera nada ni se gasta el resto. Renovación el 15-12.

## Pasos
- [x] Reserva (99d00a7).
- [x] Mac de Jorge responde (carpeta local OK).
- [x] Créditos: 829 → no llega → «pendiente de voz».
- [x] Tendencias: no hay `lotes/tendencias/2026-12-13.md` (el último es del 28-11); no se hizo el análisis (lote sin voz). Ningún vídeo sale de tendencias.
- [x] 3 temas verificados (2 o más fuentes por dato; matices en `guiones.md`), sin repetir «Usados» (incluidos los bancos 2026-12-09/10). No hay lote de mañana del 13-12 con el que chocar.
- [x] Guiones (`motor.guion` sin ❌) en `guiones.md`, locuciones en `locuciones/NN.txt`, metadatos (con `portada`) en `metadatos.json`.
- [x] Correo de aviso [AVISO] (id 1a27195c6fe9ca72).
- [ ] Arte (`ilus_1213t.py` sobre los módulos del vídeo largo), `gen_NN.py`, voz → render → `motor.calidad --mp4` → portadas → fichas → chat → correo de revisión. Mismo camino que `lotes/2026-12-08-tarde/estado.md` → «Cuando haya voz».
- [ ] Datos de Studio (§1.8) y comentarios (§8b): sin hacer en este turno.

## Avisos de `motor.guion` (justificados)
- 142, 139 y 152 palabras (objetivo 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 02: «pocos datos concretos» (6 entre cifras y nombres): el vídeo es de imágenes distintas (agua por los brazos, nervios, pies, mejillón, estómago, ojo, brazo nuevo, especies): más de 10 planos de detalle.

## Decisiones según las estadísticas
- **[firme] primer segundo**: objeto grande en acción en el fotograma 0 y gancho de ≤ 5 palabras.
- **[firme] guiones cortos**: 139–152 palabras (≈49–54 s).
- **[firme] Latinoamérica 76 %**: sin expresiones de España; referencias universales (Saturno, estrella de mar, bosque).
- **[tendencia] Espacio gana**: el 01 es de Espacio (Encélado) y el 03 toca una roca espacial.
- **Experimento del lote: gancho de reto en el 03** («Busca el cráter.», 3 palabras), tema de misterio/histórico. Se espera > 65 % «se quedaron viendo». Los otros dos: dato (01) y negación (02), como en los que mejor van.
- **Propuesta para Nico/Jorge** (no aplicada, choca con AGENTE §8.2): [firme] en TikTok separar las subidas 1–2 h (ráfaga 265 vs solos 934 de mediana).

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Chorro de vapor y hielo disparado desde una luna helada, Saturno detrás | «Esta luna escupe agua.» (4) | nicho |
| 02 | Estrella de mar grande avanzando sobre una roca hacia la cámara | «Esto no tiene cerebro.» (4) | universal |
| 03 | Bosque entero cayendo en abanico visto desde arriba | «Busca el cráter.» (3) | universal |
