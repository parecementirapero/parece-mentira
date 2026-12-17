# Lote 2026-12-17-tarde — estado

_Agente 20:00 (Jorge). Chat: https://claude.ai/code/session_019BG1dL4mHc8AnGnbD2SaAu · correo de aviso id 1a28563988f64595_

## Estado: **en revisión** (v1 con voz, 17-12)

Primer turno con la regla «cada turno pone voz al banco» (DECISIONS 2026-12-17, Jorge): sin temas ni guiones nuevos. Los 3 vídeos son el **banco #7–9** = lote `2026-12-07-tarde` 01–03 (guiones, arte, metadatos y registro completo en `lotes/2026-12-07-tarde/`).

| # | Sale de | Archivo | Duración | SHA-256 | `motor.calidad` | Portada |
|---|---|---|---|---|---|---|
| 01 | banco #7 · `2026-12-07-tarde` 01 | `01-chimborazo-mas-cerca-del-espacio_v1.mp4` | 50,1 s | 38ded7fa99d7… | 86, sin ❌ | «EL EVEREST NO GANA» · dato · 13,75 s |
| 02 | banco #8 · `2026-12-07-tarde` 02 | `02-baile-de-las-abejas_v1.mp4` | 51,7 s | 19ebe9d7f906… | 75, sin ❌ | «ESTA ABEJA DA DIRECCIONES» · abajo · 49,25 s |
| 03 | banco #9 · `2026-12-07-tarde` 03 | `03-despertador-humano_v1.mp4` | 51,5 s | dedf966d8050… | 96, sin ❌ | «¿Y ANTES DEL DESPERTADOR?» · dato · 0,75 s |

## Pasos
- [x] Reserva (dcafc96). Mac de Jorge OK al empezar.
- [x] ElevenLabs (API): 27.945 → voz de los 3 (`voz.py --sin-contexto`, 2.376 caracteres) → ≈25.570.
- [x] `gen_NN.py` con la voz real; hojas miradas; render; ffprobe (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo); `motor.calidad --mp4` sin ❌.
- [x] Portadas (8 candidatas por vídeo, elegidas mirando las hojas) y `metadatos.json` (portada, versión, SHA, duración, descripción de YouTube corta).
- [x] Vídeos y portadas en el chat; correo de aviso (1a28563988f64595).
- [ ] **Copia de MP4, SRT, manifiestos y portadas al Mac**: el Mac se desconectó del puente a las ≈20:05. En el Mac solo están las voces (`lotes/2026-12-07-tarde/NN-locucion.mp3` y `NN-alineacion.json`). Los archivos están en el chat y en el contenedor del turno; copiar al Mac antes de publicar.
- [ ] «ok» en el chat → publicar (YouTube API separados 1 h, TikTok navegador).
- [ ] Fichas de variables, datos de Studio (§1.8) y comentarios (§8b): sin hacer.

## Cambios con la voz real
- 01: «NO GANA» empieza al cortar y dura todo el plano (salía 0,57 s, hacían falta 0,66). «¿CÓMO?» bajado de y=600 a y=1080: lo tapaba la etiqueta «8.848 m».
- 02: «EL SOL SE MUEVE» dura todo el plano (1,05 → 1,20 s).

## ⚠ justificados
- Pocos fondos (3–4): ya estaban en la versión provisional (ver `lotes/2026-12-07-tarde/estado.md`).
- 02: ritmo 0,44 (umbral 0,45) y planos seguidos parecidos en el panal: el baile pasa en el mismo sitio.
- 01: planos 17→18 parecidos y encuadres repetidos en la Tierra en corte.
