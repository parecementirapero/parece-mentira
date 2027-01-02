# Lote 2027-01-01-tarde — estado

_Agente 20:00 (Jorge). Chat: https://claude.ai/code/session_019BG1dFaN8r2W87doH3cSSw · correo de aviso id 1a2d3ea5cde92fe3_

## Estado: **en revisión** (falta el «ok»)

La tarea de las 20:00 del 01-01 se disparó el 02-01 a la 01:48 (Madrid). Regla del banco (DECISIONS 2026-12-17): sin temas ni guiones nuevos. Toca el **banco #22–24**, que el lote 2026-12-30-tarde no llegó a poner con voz (Mac sin conexión el 31-12; ese lote queda cerrado sin vídeos).

| # | Sale de | Vídeo | Duración | Calidad | SHA-256 (Mac) |
|---|---|---|---|---|---|
| 1/3 | banco #22 · `2026-12-09-banco-d` 02 | Esta pata vuelve a CRECER (y sin cicatriz) 🦎✨ | 50,0 s | 81 | a7139f95… |
| 2/3 | banco #23 · `2026-12-09-banco-d` 03 | NADIE sabe leer este libro 📜🔍 | 56,6 s | 90 | 0a4ac07c… |
| 3/3 | banco #24 · `2026-12-09-banco-e` 01 | Su señal tarda UN DÍA en llegar 🛰️📡 | 51,3 s | 87 | 9c6fda81… |

Para publicar: 1/3 y 2/3 con `lotes/2026-12-09-banco-d/metadatos.json` (`--clave 02`, `--clave 03`); 3/3 con `lotes/2026-12-09-banco-e/metadatos.json` (`--clave 01`). MP4, SRT, manifiestos y portadas en el Mac: `lotes/2026-12-09-banco-d/` (`02-ajolote_v1.mp4`, `03-manuscrito-voynich_v1.mp4`) y `lotes/2026-12-09-banco-e/` (`01-voyager-1_v1.mp4`).

## Pasos
- [x] Reserva (f12a215).
- [x] ElevenLabs por la API desde el Mac: 20.777 → voz de los 3 (`voz.py --sin-contexto`, `bloques.json` copiados a la carpeta local) → 19.828.
- [x] `gen_NN.py` con la voz real sin cambios: «todos los textos se pueden leer» en los 3 (2 rótulos recolocados en el 3/3, mirados en la hoja).
- [x] Hojas miradas (cada 2 s): las cifras que no cuadran en la hoja (1976, +113, ≈563, 1890) son contadores en marcha hacia 1977, 200, 600 y 1912.
- [x] Render, ffprobe (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo), `motor.calidad --mp4` sin ❌ (81, 90, 87). Los ⚠ (ritmo, encuadre repetido, pocos fondos, primer segundo del 1/3) son de montaje, no de lectura; vienen del banco y no se tocan para no rehacer el arte.
- [x] Portadas (sin `--mp4`): 1/3 = la 3 (dato), 2/3 = la 1 (arriba), 3/3 = la 3 (abajo). Motivos en `metadatos.json`.
- [x] Descripciones cortas (DECISIONS 2026-12-17) en los tres.
- [x] Vídeos y portadas en el chat; archivos en el Mac; correo 1a2d3ea5cde92fe3; `BANCO.md` → «Usados».
- [ ] Fichas de variables, datos de Studio (§1.8), respuestas a comentarios (§8b): no hechos.
- [ ] «ok» → YouTube por API separados 1 h y TikTok por el navegador (AGENTE §8).
