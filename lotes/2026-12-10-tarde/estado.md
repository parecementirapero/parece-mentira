# Lote 2026-12-10-tarde — estado

_Agente 20:00 (Jorge). Arranque 19:52 (Europe/Madrid). Chat: https://claude.ai/code/session_019BG1dK1qtrykqRBDQsK7c8_

## Estado: **pendiente de voz** (guiones, locuciones y metadatos hechos; sin arte ni render)

ElevenLabs (API, 10-12 ≈19:55, plan starter): 39.171 de 40.000 usados → **quedan 829 caracteres** (igual desde el 05-12); el lote necesita ≈2.565 (01: 834, 02: 882, 03: 849). Sin voz alternativa (AGENTE §4): no se genera nada ni se gasta el resto. Renovación el 15-12.

## Pasos
- [x] Reserva (85efa24).
- [x] Mac de Jorge responde (carpeta local OK).
- [x] Créditos: 829 → no llega → «pendiente de voz».
- [x] Tendencias: no hay `lotes/tendencias/2026-12-10.md` (el último es del 28-11); no se hizo el análisis (lote sin voz). Ningún vídeo sale de tendencias.
- [x] 3 temas verificados (2 o más fuentes por dato; matices en `guiones.md`), sin repetir «Usados» ni los reservados para los bancos 2026-12-10-a…q.
- [x] Guiones (`motor.guion` sin ❌) en `guiones.md`, locuciones en `locuciones/NN.txt`, metadatos (con `portada`) en `metadatos.json`.
- [x] Correo de aviso [AVISO] (id 1a26150471135464).
- [ ] Arte (`ilus_1210t.py` sobre los módulos del vídeo largo), `gen_NN.py`, voz → render → `motor.calidad --mp4` → portadas → fichas → chat → correo de revisión. Mismo camino que `lotes/2026-12-08-tarde/estado.md` → «Cuando haya voz».
- [ ] Datos de Studio (§1.8) y comentarios (§8b): sin hacer en este turno.

## Avisos de `motor.guion` (justificados)
- Los tres: 136–146 palabras (objetivo 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 01 y 02: un tramo de 13–17 s sin pregunta ni dato (el experimento de los abrigos; las heladas y el encierro): es acción visual continua; se revisa con la voz real.
- 01 y 03: «pocos datos concretos» (8–9): las imágenes distintas por frase son más de 10 (ver «Planos»).

## Decisiones según las estadísticas
- **[firme] primer segundo**: objeto grande en acción en el fotograma 0 y gancho de ≤ 5 palabras, con la segunda frase corta que remata el dato antes del segundo 3,5.
- **[firme] guiones cortos**: 136–146 palabras (≈48–52 s).
- **[firme] Latinoamérica 75 %**: «el noreste de Estados Unidos» en vez de «Nueva Inglaterra»; sin expresiones de España.
- **[tendencia] Espacio gana**: no hay tema de Espacio en este lote (los de Espacio buenos están reservados para los bancos); el 03 toca el espacio como pista.
- **Experimento del lote: gancho de paradoja en el 02** («Un volcán creó a Frankenstein.»: causa absurda en 5 palabras). Los otros dos, gancho de dato. Se espera > 65 % «se quedaron viendo» en el 02.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Cebra de perfil; un tábano choca contra sus rayas y rebota | «Estas rayas marean moscas.» (4) | universal |
| 02 | Volcán que explota con la columna de ceniza tapando el cielo | «Un volcán creó a Frankenstein.» (5) | universal |
| 03 | Gotas rojas enormes cayendo y manchando una camisa blanca | «Esta lluvia es roja.» (4) | universal |
