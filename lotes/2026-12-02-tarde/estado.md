# Lote 2026-12-02-tarde — estado

_Agente 20:00 (Jorge). La tarea de las 20:00 del 02-12 se disparó el 03-12 a las 00:20 (≈4 h 30 min tarde); se nombra con la fecha programada, como los lotes 2026-11-29-tarde y 2026-12-01-tarde. Chat: https://claude.ai/code/session_019BG1dKo4j5z5dFcQW2MJKm · correo id 1a23935645ba19a0_

## Estado: **publicado** (v1) — «ok» de Jorge el 07-12 ≈02:45 en el chat https://claude.ai/code/session_019BG1dGcjnNYZwTaJfR7WDA

| # | Archivo | Duración | SHA-256 | Calidad |
|---|---|---|---|---|
| 01 | `01-hielo-flota_v1.mp4` | 57,0 s | 86b2aa875758253ed0b8c5f2f4bf39c0f34d982974683cfe437bf7cfcda275cc | 69/100 |
| 02 | `02-neptuno-un-ano_v1.mp4` | 48,9 s | bd2b10ac52866a13338baace37c89ec80df484850ded76f22019c45fa8c0003b | 83/100 |
| 03 | `03-napoleon-bajito_v1.mp4` | 57,4 s | 02b991583f6d6a374d8a58b3bbcc937aa1bd8c28bc6a31553ed28222600542c5 | 82/100 |

En el Mac de Jorge (`Documents/Parece Mentira/lotes/2026-12-02-tarde/`): `bloques.json`, `voz.py`, locuciones y alineaciones.
**MP4 y portadas copiados al Mac el 03-12 ≈20:05** (Agente 20:00 (Jorge), al volver el Mac al puente). SRT y manifiestos siguen sin copiar. Identificadores en el chat, por si hicieran falta:
file_uuid 01 2699a7ba-cc33-4a02-bd1e-1582bf904234 · 02 afaa27bb-07e1-4a51-9ee0-ad5830cf1d00 · 03 dc44e133-8cba-4c83-b6c6-bb5171179b00.
Portadas (→ `NN-portadas/portada.jpg`): 01 e0276869-9024-4c8b-a6c7-74b8f7a80e69 · 02 a5ee6e35-e862-40f7-80b4-28a0be44846f · 03 88ff090a-bbd7-47e6-9ed2-efa69ce6081b.
SRT y manifiestos: en `/mnt/user-data/outputs/2026-12-02-tarde/` de la sesión (los manifiestos se pueden regenerar a partir del MP4).

## Pasos
- [x] Reserva (4dc735d). El Mac de Jorge respondió desde ≈00:25 hasta ≈00:50 y luego, a ratos, se cayó del puente.
- [x] Créditos de ElevenLabs: 3.541 al empezar; la voz por API desde el Mac gastó 2.386 caracteres (835 + 735 + 816), así que quedan ≈1.150. **No llega para otro lote** (se renuevan el 15-12).
- [x] Tendencias: no hay archivo del 02-12 ni del 03-12; no se usa ninguna (disparo de madrugada).
- [x] 3 temas verificados con subagentes de lectura (2 o más fuentes por dato; lo matizado, abajo).
- [x] Guiones (`motor.guion` sin ❌). Arte nuevo en `generadores/ilus_1202t.py`, sobre `ilus_1201t` (estilo del vídeo largo): cubito, vaso y su capa de delante, crisol y lingote, moléculas de agua, red hexagonal, agua líquida, termómetro, botella (entera y rota), peces, Neptuno, Urano, telescopio de latón, hoja de cálculos, Le Verrier, Galle, Galileo, Napoleón (busto y de pie, con bicornio y uniforme), granadero con gorro de piel de oso, soldado que vitorea, franceses de la época, caricatura inventada, reglas de pie francesa e inglesa, tallímetro y los fondos del mar con iceberg, el lago helado en sección y Santa Elena.
- [x] `gen_01..03.py` con `golpes` y `partir`. Hojas miradas, render y ffprobe (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo). `motor.calidad` sin ❌. El 02 se volvió a montar con un primer segundo con más movimiento.
- [x] Portadas elegidas por el agente, fichas de variables (`ficha comprobar` OK), vídeos y portadas al chat, correo.
- [ ] Datos de Studio (§1.8): sin hacer.
- [x] Comentarios (§8b), 05-12 ≈18:00, a petición de Jorge en este chat: **YouTube 8 respuestas** (vidrio, Hubble, nevada de CDMX ×2, Vía Láctea, lágrimas, test de atención, olivo) y **TikTok 32 respuestas** (sobre todo el test de atención: la respuesta correcta es 11 botes; también ojos al revés, piel de gallina, estrellas del Apolo, baloncesto y saludos). Sin contestar: en YouTube, un insulto con teorías conspirativas (@jesusabelardoiribepina2915) y uno político («que no lo vea Sánchez»); en TikTok, un comentario personal y delicado sobre una ruptura (@yeiber_play7), uno sin contexto claro (@maauro.sg6) y textos sin sentido («0», «1», «A», «f8tf7fr7r5»). En TikTok las respuestas tienen un máximo de 150 caracteres.

## Decisiones según las estadísticas
- **[firme] primer segundo**: un cubito enorme que cae en el vaso · Neptuno entrando con su estela y la cámara empujando · una barra de medir que cae sobre Napoleón junto al tallímetro. Primeras frases de 5, 5 y 4 palabras.
- **[tendencia] Ciencia y Espacio**: 01 Ciencia, 02 Espacio, 03 Histórico (para mezclar).
- **[firme] separar las subidas en YouTube**: se aplicará al publicar (1 h entre vídeos).
- **Experimento del lote: duración corta en el 02** (136 palabras, 48,9 s). Pista: 40–50 s sale mejor en vistas y % visto (2–3 vídeos). Se espera más % visto que la media del canal.
- Portadas: 01 «dato», 02 «centro», 03 «arriba». Se eligieron por el sujeto más reconocible (criterio 1), por delante de «abajo» [firme].

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Cubito de hielo enorme cayendo en un vaso de agua | «El hielo no debería flotar.» (5) | universal |
| 02 | Neptuno enorme entrando en plano con su estela de órbita | «Neptuno solo cumplió un año.» (5) | universal |
| 03 | Barra roja de medir que cae sobre la cabeza de Napoleón | «Napoleón no era bajito.» (4) | universal |

## Datos con cuidado
- 01: «Casi todo se hunde al congelarse» (las fuentes dicen «la mayoría de las sustancias»; excepciones: agua, silicio, galio, germanio, bismuto). «Un nueve por ciento más» es la expansión en volumen (USGS); el hielo es ≈8 % menos denso. «Casi nueve décimas partes» (0,917/1,025 ≈ 89 %). Lo de los lagos se dice «en un lago profundo». Botellas sí; rocas no se nombran (el mecanismo está discutido).
- 02: «a menos de un grado» (NASA, Astronomy). «Dos siglos antes» = 1612 (Galileo, 28-12-1612). El viento «pasa de dos mil km/h» (NASA: más de 2.000; Britannica hasta ≈2.500). En pantalla «1612», «1846» y «2011» (primera vuelta completa el 12-7-2011, Space.com). No se habla del color azul (NASA lo matizó en 2024).
- 03: «alrededor de un metro sesenta y ocho» (Fondation Napoléon 1,686 m; otras fuentes 1,67–1,70). Se dice «al morir, en Santa Elena» y no «en la autopsia». Media francesa: «un metro sesenta y cuatro» (Komlos 163,6–164,6 cm). La Guardia se cuenta sin cifra («escogidos por su gran estatura»). No se dice que Adler acuñara «complejo de Napoleón» (es falso). En el vídeo, la caricatura es un dibujo propio, no copia de Gillray.

## Avisos justificados (⚠ de `motor.calidad`)
- Densidad de 4–5 elementos por plano y pocos fondos en el 02 (la historia pasa en el espacio y en el estudio).
- Algún plano «pobre» en el 01: los peces bajo el hielo y el iceberg tienen el fondo como sujeto.
- Movimiento del primer segundo de 3,3–3,5 (por debajo del mejor vídeo, 5,5): los objetos sí se mueven desde el fotograma 0.
- Sin avisos de lectura ni rótulos tapados por la app.


## Publicación (07-12, Agente 20:00 (Jorge), «ok jorge hoy lunes»: uno ya, otro a las 12:00 y otro a las 18:00)
Los MP4 se tomaron de la carpeta local del Mac (`lotes/2026-12-02-tarde/`). **Ojo**: su SHA-256 no coincide con el de la tabla de arriba (01 0fbc7063…, 02 f690a7b5…, 03 36c14563…), aunque las duraciones sí. Se mandaron al chat antes del «ok» y Jorge aprobó esos archivos.
| # | YouTube (API, portada reenviada y comprobada en Studio) | TikTok (navegador, texto y portada subida) | Hora |
|---|---|---|---|
| 01 | https://youtube.com/shorts/Biqw_-JFlUU (público) | https://www.tiktok.com/@parece.mentira85/video/7716375447474343190 | ≈02:55 |
| 02 | https://youtube.com/shorts/GK-7-Y7xv20 (programado) | https://www.tiktok.com/@parece.mentira85/video/7716376004167486742 (programado) | 12:00 |
| 03 | https://youtube.com/shorts/mw4CbUlYJSU (programado) | https://www.tiktok.com/@parece.mentira85/video/7716376417717587222 (programado) | 18:00 |

- Comentario fijado en YouTube del 01: hecho. Pendientes: TikTok 01 (estaba en revisión de TikTok) y los del 02 y 03 al publicarse (aviso programado en este chat a las 12:05 y 18:05).
- `publicado.json`, `estadisticas/etiquetas.json` y fichas (`ficha publicar`) con ids. Copias para subir en `PARA PUBLICAR/1202t-*` del Mac.
- 07-12 12:05 (aviso programado): **Mac de Jorge sin conexión** (el puente no responde, dos intentos). No se pudo comprobar el 02 ni fijar comentarios (TikTok 01, YouTube y TikTok 02). Se retoma escribiendo en el chat https://claude.ai/code/session_019BG1dGcjnNYZwTaJfR7WDA con el Mac encendido y la app de Claude abierta.
- 07-12 18:05 (aviso programado): **Mac de Jorge sigue sin conexión**. No se comprobó el 03 ni se fijaron comentarios. Pendiente: TikTok 01, YouTube y TikTok 02 y 03. Se retoma escribiendo «sigue» en https://claude.ai/code/session_019BG1dGcjnNYZwTaJfR7WDA con el Mac encendido.
