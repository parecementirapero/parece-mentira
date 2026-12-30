# Lote 2026-12-29-tarde — estado

_Agente 20:00 (Jorge). Chat: https://claude.ai/code/session_019BG1dKUr6ykfHq4XMT9H4Y · correo de aviso id 1a2c490413802744_

## Estado: **en revisión** (v1 con voz, 30-12)

La tarea de las 20:00 del 29-12 se disparó el 30-12 a las 02:15 (Madrid). Regla del banco (DECISIONS 2026-12-17): sin temas ni guiones nuevos. Los 3 vídeos son el **banco #19–21** (guiones, fuentes, arte y metadatos en sus lotes de origen).

| # | Sale de | Archivo | Duración | SHA-256 (Mac) | `motor.calidad` | Portada |
|---|---|---|---|---|---|---|
| 01 | banco #19 · `2026-12-09-banco-c` 01 | `01-tantas-bacterias-como-celulas_v1.mp4` | 49,2 s | 39c7c601c694… | 96, sin ❌ | «NO ERES SOLO TÚ» · dato · 22,8 s |
| 02 | banco #20 · `2026-12-09-banco-c` 02 | `02-por-que-se-duerme-el-pie_v1.mp4` | 51,5 s | f12d22bd87e2… | 91, sin ❌ | «POR QUÉ SE DUERME» · arriba · 12,8 s |
| 03 | banco #21 · `2026-12-09-banco-d` 01 | `01-hexagono-saturno_v1.mp4` (en `banco-d`) | 50,6 s | 6b3eab5ed41a… | 96, sin ❌ | «SATURNO TIENE UN HEXÁGONO» · dato · 6,8 s |

## Pasos
- [x] Reserva (1d5d857). Mac de Jorge OK.
- [x] ElevenLabs (API): 21.692 → voz de los 3 (`voz.py --sin-contexto`, 2.287 caracteres) → 20.777 (≈8 lotes).
- [x] `gen_NN.py` con la voz real; hojas miradas (1 fotograma / 2 s); render; ffprobe (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo); `motor.calidad --mp4` sin ❌.
- [x] Arreglo en `2026-12-09-banco-c/generadores/gen_02.py`: «¿POR QUÉ?» y «¿HORMIGUEO?» pasan de rojo sin cápsula (contraste 2,4:1 y 2,1:1) a blanco con cápsula roja; nota 87 → 91.
- [x] Portadas: 4 candidatas por vídeo, elegidas mirando la hoja (01 = la 3, 02 = la 4, 03 = la 2). `metadatos.json` con portada, versión, SHA, duración y descripciones cortas.
- [x] Vídeos y portadas en el chat; MP4, SRT, manifiestos y portadas en `Documents/Parece Mentira/lotes/2026-12-09-banco-c/` y `banco-d/` del Mac; correo de aviso (1a2c490413802744).
- [ ] «ok» en el chat → publicar (YouTube API separados 1 h, TikTok navegador).
- [ ] Fichas de variables, datos de Studio (§1.8) y comentarios (§8b): sin hacer.

## SHA
`metadatos.json` → `sha256_mp4` = Mac (el que se publica); `sha256_mp4_render` = render.

## ⚠ justificados
- 01: mismo encuadre 28,5–33,4 s: es la balanza que se equilibra (el dato «una por cada célula»), a propósito en el mismo plano.
- 02: plano 15 «pobre» y 16→17 parecidos (16,3–22,4 s): el corte del nervio aplastado y los vasos estrechándose; es la explicación del mecanismo, con flechas y círculos que cambian.
- 03: pocos fondos (4): tema de un solo sitio (el polo de Saturno), ya justificado en el banco.
