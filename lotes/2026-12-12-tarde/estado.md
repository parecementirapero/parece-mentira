# Lote 2026-12-12-tarde — estado

_Agente 20:00 (Jorge). La tarea de las 20:00 del 12-12 se disparó el 13-12 a las 13:19 (Europe/Madrid). Chat: https://claude.ai/code/session_019BG1dJpNLHcjjksmALRf5t_

## Estado: **pendiente de voz** (guiones, locuciones y metadatos hechos; sin arte ni render)

ElevenLabs (API, 13-12 ≈13:25, plan starter): 39.171 de 40.000 usados → **quedan 829 caracteres** (igual desde el 05-12); el lote necesita ≈2.480 (01: 829, 02: 800, 03: 851). Sin voz alternativa (AGENTE §4): no se genera nada ni se gasta el resto. Renovación el 15-12.

## Pasos
- [x] Reserva (b89562a).
- [x] Mac de Jorge responde (carpeta local OK).
- [x] Créditos: 829 → no llega → «pendiente de voz».
- [x] Tendencias: no hay `lotes/tendencias/2026-12-12.md` ni del 13 (el último es del 28-11); no se hizo el análisis (lote sin voz). Ningún vídeo sale de tendencias.
- [x] 3 temas verificados (2 o más fuentes por dato; matices en `guiones.md`), sin repetir «Usados» (incluidos los bancos 2026-12-09/10). No hay lote de mañana del 12-12 con el que chocar.
- [x] Guiones (`motor.guion` sin ❌) en `guiones.md`, locuciones en `locuciones/NN.txt`, metadatos (con `portada`) en `metadatos.json`.
- [x] Correo de aviso [AVISO] (id 1a26f5c48d0689f1).
- [ ] Arte (`ilus_1212t.py` sobre los módulos del vídeo largo), `gen_NN.py`, voz → render → `motor.calidad --mp4` → portadas → fichas → chat → correo de revisión. Mismo camino que `lotes/2026-12-08-tarde/estado.md` → «Cuando haya voz».
- [ ] Datos de Studio (§1.8) y comentarios (§8b): sin hacer en este turno.

## Avisos de `motor.guion` (justificados)
- 140, 149 y 141 palabras (objetivo 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 02 y 03: un tramo de ≈14 s sin pregunta ni dato (en el límite); se cubre con planos de detalle cada 1–2 s.

## Decisiones según las estadísticas
- **[firme] primer segundo**: objeto grande en acción en el fotograma 0 y gancho de ≤ 5 palabras.
- **[firme] guiones cortos**: 140–149 palabras (≈50–53 s).
- **[firme] Latinoamérica 76 %**: sin expresiones de España; referencias universales (dado, Coliseo, planetas).
- **[tendencia] Espacio gana**: el 01 es de Espacio (lluvia de diamantes).
- **Experimento del lote: gancho POV en el 03** («POV: el Coliseo se inunda.», 5 palabras con «POV»), con tema histórico. Se espera > 65 % «se quedaron viendo». Los otros dos: dato (01) y negación (02), como en los que mejor van.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Diamante grande girando mientras cae entre una lluvia de diamantes en atmósfera azul | «Aquí llueven diamantes.» (3) | nicho |
| 02 | Cubo marrón que cae y rebota sobre una roca como un dado | «Esto no es un dado.» (5) | universal |
| 03 | Agua que entra a chorro en la arena del Coliseo y sube | «POV: el Coliseo se inunda.» (5) | universal |
