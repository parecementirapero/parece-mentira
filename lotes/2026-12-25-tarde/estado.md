# Lote 2026-12-25-tarde — estado

_Agente 20:00 (Jorge). Chat: https://claude.ai/code/session_019BG1dFmMgdrLHLWTAsMv4k · correo de aviso id 1a2afba44b7a9f92_

## Estado: **en revisión** (v1 con voz, 26-12)

La tarea de las 20:00 del 25-12 se disparó el 26-12 a las 01:00 (Madrid). Regla del banco (DECISIONS 2026-12-17): sin temas ni guiones nuevos. Los 3 vídeos son el **banco #10–12** = lote `2026-12-08-tarde` 01–03 (guiones, fuentes, arte y metadatos en `lotes/2026-12-08-tarde/`).

| # | Sale de | Archivo | Duración | SHA-256 (Mac) | `motor.calidad` | Portada |
|---|---|---|---|---|---|---|
| 01 | banco #10 · `2026-12-08-tarde` 01 | `01-la-luna-encoge_v1.mp4` | 54,1 s | 3d7b861ff78a… | 81, sin ❌ | «LA LUNA SE ENCOGE» · dato · 36,75 s |
| 02 | banco #11 · `2026-12-08-tarde` 02 | `02-osito-de-agua-en-el-espacio_v1.mp4` | 52,8 s | 50a02b708c03… | 83, sin ❌ | «SOBREVIVIÓ AL ESPACIO» · dato · 52,25 s |
| 03 | banco #12 · `2026-12-08-tarde` 03 | `03-mecanismo-de-anticitera_v1.mp4` | 51,3 s | 2dd74e5ec032… | 91, sin ❌ | «UNA COMPUTADORA DE 2.000 AÑOS» · dato · 50,75 s |

## Pasos
- [x] Reserva (0671757). Mac de Jorge OK (se cayó del puente ≈1 min a las 01:03 y volvió).
- [x] ElevenLabs (API): 25.779 → voz de los 3 (`voz.py --sin-contexto`, 2.373 caracteres) → 24.521 (≈10 lotes).
- [x] `gen_NN.py` con la voz real; hojas miradas (1 fotograma/s); render; ffprobe (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo); `motor.calidad --mp4` sin ❌.
- [x] Portadas: 4 candidatas por vídeo; las automáticas (sismógrafo, el Sol, el mapa del naufragio) no enseñaban el tema → elegidas a mano las de diseño «dato». `metadatos.json` con portada, versión, SHA, duración y descripción de YouTube corta.
- [x] Vídeos y portadas en el chat; MP4, SRT, manifiestos, portadas y calidad en `Documents/Parece Mentira/lotes/2026-12-08-tarde/` del Mac; correo de aviso (1a2afba44b7a9f92).
- [ ] «ok» en el chat → publicar (YouTube API separados 1 h, TikTok navegador).
- [ ] Fichas de variables, datos de Studio (§1.8) y comentarios (§8b): sin hacer.

## Cambios con la voz real
- 02: «SATÉLITE» dura todo el plano (0,68 → 0,72 s) para que se pueda leer (`gen_02.py`).

## SHA
El envío al chat reempaqueta el contenedor MP4: el archivo del Mac (el que se publica) tiene otro SHA que el render, con las mismas pistas (MD5 de vídeo y audio decodificados idéntico, comprobado en el 03). `metadatos.json` → `sha256_mp4` = Mac; `sha256_mp4_render` = render.

## ⚠ justificados
- Ritmo poco variado (0,45 / 0,37 / 0,40): ya salía en la versión provisional; es un plano por frase atado a la voz.
- 01: 5 fondos (todo pasa en el espacio y la Luna) y primer segundo con movimiento 3,8 (la Luna girando y arrugándose).
- 02: menos de 3 micro planos; encuadres repetidos en el satélite y la bolita (misma escena seguida).
- Mismo encuadre 2–3 planos seguidos en los tres: escenas que continúan.
