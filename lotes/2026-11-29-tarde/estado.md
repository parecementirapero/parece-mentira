# Lote 2026-11-29-tarde — estado

_Agente 20:00 (Jorge). La tarea de las 20:00 del 29-11 se disparó el 30-11 a las 16:53 (≈21 h tarde); se nombra con la fecha programada, como el lote 2026-11-19-tarde. Chat: https://claude.ai/code/session_019BG1dHvwhLiWDy2KBkMVz6 · correo id 1a22d47e8dc86a07_

## Estado: **publicado** (2026-12-05, Jorge en el chat del lote 2026-12-02-tarde: «vamos a subirlos con 1 hora de diferencia», «súbelo con sus miniaturas») — Agente 20:00 (Jorge)

## Publicación
- YouTube (API desde el Mac): 01 https://youtube.com/shorts/X2KvLcC-CW0 (público ≈16:50) · 02 https://youtube.com/shorts/9buzGBkAzlA (programado 17:55) · 03 https://youtube.com/shorts/aaFvxziCamc (programado 18:55). Portada propia: la primera vez YouTube puso un fotograma; se reenvió con `--solo-portada` ya procesado y se comprobó en Studio en los tres.
- TikTok (navegador integrado; Jorge eligió los archivos de `PARA PUBLICAR/2911t-*`; texto de `metadatos.json` y portada subida): 01 …/video/7715848628996148502 (≈17:05) · 02 …/7715849296494546198 (programado 17:55) · 03 …/7715849919583571222 (programado 18:55).
- Antes se comprobó que no estaban subidos (datos del canal del 05-12 09:19 y TikTok Studio).
- Pendiente: comentarios fijados.

| # | Archivo | Duración | SHA-256 |
|---|---|---|---|
| 01 | `01-sonreir-fotos_v1.mp4` | 57,6 s | 0b78f698a7f39f7435c28d43238f35ed88d0b0e9c43f9c1d8579753a19118538 |
| 02 | `02-olympus-mons_v1.mp4` | 54,5 s | 0d09fbeca261851b150a0a0bc0f03c037e5330bc471954a9a1a7fe9b6dfca4e4 |
| 03 | `03-fosfenos_v1.mp4` | 49,5 s | b86954277eda44bc33da3b847942c8ee2ddf8db5d601efa15d40477424ffc996 |

MP4, SRT, manifiestos, locuciones y portadas en el Mac de Jorge: `Documents/Parece Mentira/lotes/2026-11-29-tarde/`.
file_uuid en el chat: 01 101ade64-f2c7-4120-a473-8013ceaedd5a · 02 bde222ac-41e8-4ab8-bb39-92a3543cf5c0 · 03 294c86ac-7310-4a67-b03f-4a88c08dcb5e.

## Pasos
- [x] Reserva (4988124). Mac de Jorge respondió en todo el turno.
- [x] Créditos ElevenLabs: 7.342 al empezar; voz por API desde el Mac (2.416 caracteres) → quedan ≈4.926 (≈2 lotes; renuevan el 15-12).
- [x] Tendencias: sin archivo del 29 ni del 30; los feeds RSS de Google Trends no respondieron (permiso de la petición sin contestar a tiempo). No se usa ninguna tendencia.
- [x] 3 temas verificados (subagentes de lectura; 2+ fuentes por dato; lo de una sola fuente se quitó: soportes para la cabeza, Mark Twain, el 80 % de astronautas, la presión en la cima).
- [x] Guiones (`motor.guion` sin ❌). Arte nuevo `generadores/ilus_1129t.py` encima de `ilus_1128t` (estilo del vídeo largo).
- [x] Generadores `gen_01..03.py` (33, 28 y 28 planos), hojas miradas, render, ffprobe (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo), `motor.calidad` sin ❌ (76, 52, 66).
- [x] Portadas (elegidas por el agente), fichas de variables (`ficha comprobar` OK), vídeos y portadas al chat, copia al Mac, correo.
- [ ] Datos de Studio (§1.8) y comentarios (§8b): sin hacer en este turno.

## Decisiones según las estadísticas
- **[firme] primer segundo**: retrato serio enorme que cae · el volcán sale del suelo detrás del Everest · cara con los ojos apretados y luces. Primeras frases de 5, 5 y 3 palabras.
- **[firme] guiones cortos (130–145)**: 147, 147 y 138 palabras (AGENTE pide 150–160: se sigue la conclusión firme, como en lotes anteriores).
- **[tendencia] Ciencia y Espacio**: 02 Espacio, 03 Ciencia.
- **Experimento del lote: duración corta en el 03** (138 palabras, 49,5 s; pista «40–50 s» con 2–3 vídeos). Se espera más % visto que la media de 50–60 s.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Retrato antiguo enmarcado que cae y se balancea | «Nadie sonreía en las fotos.» (5) | universal |
| 02 | El volcán que sube del suelo detrás de un Everest pequeño | «El Everest parece pequeño aquí.» (5) | universal |
| 03 | Cara con los ojos apretados y luces de colores que estallan | «Cierra los ojos.» (3) | universal |

## Datos con cuidado
- 01: «una sonrisa no aguanta tanto» es deducción nuestra; el tiempo de exposición se dice «hasta un cuarto de hora» (Getty: más de 15 min; History Facts: hasta 20 min; Imaging Resource: 10–15 min). Los dientes, como «cosa de pocos» (Getty; History Facts recoge el debate).
- 02: altura según la referencia (21,9–25 km); se dice «unos veintidós». «Seis horas por carretera» es cuenta nuestra (600 km a 100 km/h). Acantilado: «varios kilómetros» (6–10 km según la fuente). En pantalla «pendiente 5 %» (Space.com y Wikipedia).
- 03: «muchos astronautas» (Duke da más del 80 %, solo una fuente). Se avisa de no frotarse fuerte (Duke, Science Focus).

## Avisos justificados (⚠ de `motor.calidad`)
Densidad 4–5 elementos por plano, pocos micro planos (< 0,7 s), pocos fondos en el 01 y el 02 (la historia pasa en un estudio y en Marte) y algún encuadre repetido. Los textos se leen todos (sin avisos de lectura), cada plano tiene acción y no hay rótulos tapados por la app.
