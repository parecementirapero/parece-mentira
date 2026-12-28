# Lote 2026-12-27-tarde — estado

_Agente 20:00 (Jorge). Chat: https://claude.ai/code/session_019BG1dH7kZ1LJMRTt4VtvdP · correo de aviso id 1a2ba250da0d30de_

## Estado: **en revisión** (v1 con voz, 28-12)

La tarea de las 20:00 del 27-12 se disparó el 28-12 a las 01:43 (Madrid). Regla del banco (DECISIONS 2026-12-17): sin temas ni guiones nuevos. Los 3 vídeos son el **banco #13–15** = lote `2026-12-09-banco-a` 01–03 (guiones, fuentes, arte y metadatos en `lotes/2026-12-09-banco-a/`).

| # | Sale de | Archivo | Duración | SHA-256 (Mac) | `motor.calidad` | Portada |
|---|---|---|---|---|---|---|
| 01 | banco #13 · `2026-12-09-banco-a` 01 | `01-gran-mancha-roja_v1.mp4` | 52,3 s | 178a3d420e9f… | 87, sin ❌ | «AQUÍ CABE LA TIERRA» · dato · 52,25 s |
| 02 | banco #14 · `2026-12-09-banco-a` 02 | `02-corazon-ballena-azul_v1.mp4` | 53,2 s | 7630cf740f5b… | 79, sin ❌ | «2 LATIDOS POR MINUTO» · centro · 0,75 s |
| 03 | banco #15 · `2026-12-09-banco-a` 03 | `03-piramide-blanca_v1.mp4` | 53,8 s | 9c3fbf7c157b… | 66, sin ❌ | «ERA BLANCA» · arriba · 20,25 s (a mano) |

## Pasos
- [x] Reserva (499567d). Mac de Jorge OK.
- [x] ElevenLabs (API): 24.521 → voz de los 3 (`voz.py --sin-contexto`) → 23.576 (≈9 lotes).
- [x] `gen_NN.py` con la voz real; hojas miradas (1 fotograma / 2 s); render; ffprobe (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo); `motor.calidad --mp4` sin ❌ (`lotes/2026-12-09-banco-a/calidad-0N.md`).
- [x] Portadas: 4 candidatas por vídeo; 01 = la 4 (dato), 02 = la 1 (automática), 03 compuesta a mano con `motor.portadas.componer` sobre el fotograma de 20,25 s (las automáticas no enseñaban la pirámide blanca). `metadatos.json` con portada, versión, SHA, duración y descripción de YouTube corta.
- [x] Vídeos y portadas en el chat; MP4, SRT, manifiestos y portadas en `Documents/Parece Mentira/lotes/2026-12-09-banco-a/` del Mac; correo de aviso (1a2ba250da0d30de).
- [ ] «ok» en el chat → publicar (YouTube API separados 1 h, TikTok navegador).
- [ ] Fichas de variables, datos de Studio (§1.8) y comentarios (§8b): sin hacer.

## Cambios con la voz real
- 03: «50 PISOS» dura todo el plano (aviso de lectura: 0,67 s < 0,72 s).
- 03: plano 0 con más empuje (la pirámide sube desde más abajo, girando, y la cámara va de 1,4 a 1,0): movimiento del primer segundo 2,4 → 3,4.

## SHA
El envío al chat reempaqueta el contenedor MP4: el archivo del Mac (el que se publica) tiene otro SHA que el render. `metadatos.json` → `sha256_mp4` = Mac; `sha256_mp4_render` = render.

## ⚠ justificados
- Pocos fondos (5 / 4 / 3): cada historia pasa en un sitio (Júpiter, el mar, Guiza).
- 01: ritmo poco variado (0,39) y mismo encuadre 33–43 s (la mancha encogiendo: es la misma escena a propósito).
- 02: plano 3 «pobre» (corazón en la sala, 3 s), dos cortes casi iguales y primer segundo 3,6 (corazón latiendo que sube).
- 03: planos sencillos (pirámide sobre el desierto) y primer segundo 3,4.
