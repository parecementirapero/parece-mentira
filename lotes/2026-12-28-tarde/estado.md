# Lote 2026-12-28-tarde — estado

_Agente 20:00 (Jorge). Chat: https://claude.ai/code/session_019BG1dJWV3pcUM3LeZY41ws · correo de aviso id 1a2bf4daf9d8d28e_

## Estado: **en revisión** (v1 con voz, 29-12)

La tarea de las 20:00 del 28-12 se disparó el 29-12 a la 01:42 (Madrid). Regla del banco (DECISIONS 2026-12-17): sin temas ni guiones nuevos. Los 3 vídeos son el **banco #16–18** = lote `2026-12-09-banco-b` 01–03 (guiones, fuentes, arte y metadatos en `lotes/2026-12-09-banco-b/`).

| # | Sale de | Archivo | Duración | SHA-256 (Mac) | `motor.calidad` | Portada |
|---|---|---|---|---|---|---|
| 01 | banco #16 · `2026-12-09-banco-b` 01 | `01-piedras-que-se-mueven-solas_v1.mp4` | 54,9 s | 9157b0454bac… | 83, sin ❌ | «SE MUEVEN SOLAS» · dato · 6,8 s |
| 02 | banco #17 · `2026-12-09-banco-b` 02 | `02-naranjas-verdes-maduras_v1.mp4` | 54,1 s | dbce1da3c05c… | 91, sin ❌ | «VERDE Y MADURA» · dato · 1,2 s (a mano) |
| 03 | banco #18 · `2026-12-09-banco-b` 03 | `03-sol-adelgaza_v1.mp4` | 50,9 s | cdd60299ba7a… | 100, sin ❌ | «EL SOL ADELGAZA» · dato · 49,8 s |

## Pasos
- [x] Reserva (e878c89). Mac de Jorge OK.
- [x] ElevenLabs (API): 23.576 → voz de los 3 (`voz.py --sin-contexto`, 2.361 caracteres) → ≈21.215 (≈9 lotes).
- [x] `gen_NN.py` con la voz real, sin cambios en los generadores; hojas miradas (1 fotograma / 2 s); render; ffprobe (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo); `motor.calidad --mp4` sin ❌ (`lotes/2026-12-09-banco-b/calidad-0N.md`).
- [x] Portadas: 4 candidatas por vídeo sacadas del episodio (sin subtítulos); 01 = la 2, 03 = la 1; 02 compuesta a mano con `motor.portadas.componer` sobre el fotograma de 1,2 s (las automáticas solo enseñaban las células de la cáscara). `metadatos.json` con portada, versión, SHA, duración y descripciones cortas.
- [x] Vídeos y portadas en el chat; MP4, SRT, manifiestos y portadas en `Documents/Parece Mentira/lotes/2026-12-09-banco-b/` del Mac; correo de aviso (1a2bf4daf9d8d28e).
- [ ] «ok» en el chat → publicar (YouTube API separados 1 h, TikTok navegador).
- [ ] Fichas de variables, datos de Studio (§1.8) y comentarios (§8b): sin hacer.

## SHA
El envío al chat reempaqueta el contenedor MP4: el archivo del Mac (el que se publica) tiene otro SHA que el render. `metadatos.json` → `sha256_mp4` = Mac; `sha256_mp4_render` = render.

## ⚠ justificados
- 01: ritmo poco variado (0,43), pocos fondos (6) y mismo encuadre 20–25 s y 41,5–49 s: la historia pasa en la misma playa (cambia la luz: día, noche, amanecer) y las pistas del hielo son la misma escena a propósito.
- 02: ritmo poco variado (0,39) y mismo encuadre 23,7–28,5 s (la noche fresca con el termómetro): explicación del mecanismo con cambio visual cada 1–2 s.
