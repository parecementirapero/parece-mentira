# «El que copiaba en el colegio» — estado (pausado 2026-11-26, Jorge: «paramos y luego sigues»)

## Hecho
- Guion final = v3 (`guion.txt`, 749 palabras). Voz grabada en 3 bloques en el Mac de Jorge (`Documents/Parece Mentira/lotes/largo-el-que-copiaba/0N-locucion.mp3` + alineaciones), 285 s. En la nube: `voz/locucion-completa.wav` (no va a git) y `voz/alineacion-completa.json`; índices de palabra en `indices.txt`.
- Arte (3 generadores, revisados con hojas de contacto): `generadores/ilus_fondos.py` (9 fondos v+h: aula, colegio fuera, calle día, café dentro/triste, cocina, habitación, campo de barrio, estudio oscuro), `generadores/ilus_gente.py` (48 piezas: Marta/Lucas niños y adultos, profesora, clientes, regate, guitarrista, cocinero, bebé, padres, caras), `generadores/ilus_cosas.py` (49 piezas: cafeterías, persiana, hamburgueserías, pupitre, examen, timbre, hucha, billetes, móvil y apps genéricas, iconos, focos). Más `frame_prueba.py` (hamburguesería, cola de perfil, Lucas). Guía: `ARTE.md`.
- Decidido con Jorge: largo 16:9 solo YouTube con el estilo de la cueva; corto de ~1 min vertical (TikTok, Shorts, Reels) con el boceto **B** (fondo apagado, focos y contadores); una sola voz; música nueva con energía de emprender, distinta en cada vídeo.

## Falta
1. Música: estilo «emprende» en `motor/musica.py` (mayor, ~112 bpm, piano, bombo y palmas, crece) + `python3 -m motor.prueba`.
2. Montaje del largo (`generadores/gen.py` + `planos_*.py`, como la cueva: planos en coordenadas del vertical y `adaptar` a 16:9; anclas de suelo en el informe de fondos: aula 1420/870, colegio 1430/880, calle día 1440/880, café 1430/880, cocina 1440/880, habitación 1440/880, campo 1440/880, estudio 1400/860, ciudad 1390/830).
3. Corto: mismo audio con `Video(..., omitir=…)` quitando las palabras (18,28),(35,150),(173,211),(223,243),(270,290),(311,328),(335,592),(604,705),(739,749) → ≈ 62 s. Estilo B.
4. Render, `motor.calidad` sin ❌, portadas, entrega en el chat y en el Mac, correo, registro. Publicar solo con «ok».

## v2 (2026-11-27 00:45): música nueva
- Jorge no quería la música «emprende» (ni la prueba «ambicion»): «parece triste» con «cine»; aprobó «cine_epico» (Si m–Sol–Re–La, piano en golpes, metales, 808, batería a medio tiempo), hecha por código, sin ElevenLabs.
- Solo cambia el audio (vídeo copiado de la v1): largo v2 SHA 16beace90cf2, corto v2 SHA 28e46ca82205; −19,2/−19,3 LUFS; calidad igual (55 y 72, sin ❌).
- MP4 v2 y SRT copiados al Mac (`Documents/Parece Mentira/lotes/largo-el-que-copiaba/`).
- Pendiente: portadas, metadatos y «ok» para publicar.

## Publicado (2026-11-27, «súbelos a TikTok y YouTube con su portada»; luego «no quiero Short, solo el largo», Jorge)
- YouTube largo: https://youtu.be/olrobKKTa44 (público, portada `portada-16x9.jpg` puesta por API, comentario fijado).
- TikTok corto: https://www.tiktok.com/@parece.mentira85/video/7712633311755128086 (portada `portada-corto.jpg`, comentario escrito; la web no deja fijar).
- Short de YouTube zKW16umj_VE: subido programado y borrado sin publicarse, a petición de Jorge.

## v3 estilo «mono» (2026-11-30, Jorge: «mucho más simple con tonos negros y monigotes», con un vídeo de referencia de fondo negro y figuras blancas tipo peón)
- Mismos planos, misma voz y misma música: solo cambia el dibujo. `generadores/mono.py` transforma el episodio ya construido (personas → peones blancos con halo, Marta con coleta y la profesora con moño; fondos → negro con rejilla de puntos, suelo discontinuo y contornos; objetos → gris apagado con contorno blanco; colores de planos y rótulos a grises).
- `gen.py`: arreglado que cargara los `planos_p*.py` y `ilus_extra_p*` del vídeo de la cueva (mismo nombre; el `from comun import *` pisaba `AQUI`).
- Fotogramas de prueba enviados al chat (largo s. 21 y corto s. 40). Falta el visto bueno de Jorge → render completo, audio original (pista de la v2) → «ok» → publicar y entonces borrar YouTube olrobKKTa44 y TikTok 7712633311755128086.
- 2026-11-30 17:25 — Jorge: «vale, hazlo». **v3 renderizada**: largo 16:9 170 planos (4:45, SHA ecc64ff53fb4) y corto 9:16 36 planos (59,6 s, SHA e68220dc5fd2); audio = pista original de la v2 (mismo audio publicado). Enviados al chat y copiados al Mac (`el-que-copiaba-16x9_v3.mp4`, `el-que-copiaba-corto-9x16_v3.mp4`). Esperando «ok» para publicar y borrar los antiguos.
- 2026-11-30 ≈18:00 — Jorge: «que los monigotes sean como stickmans y que se muevan más natural, no como fantasmas dándole epilepsias». **v4**: `mono.monigote` dibuja stickmans (cabeza rellena, líneas gruesas, poses: camina a/b, sentado escribiendo, señala, idea, triste, primer plano; Marta con coleta, profesora con moño). `mono.calmar`: sin transparencias en personas, giros ×0,25 y latidos ×0,3, y los fotogramas a/b cambian de golpe (antes el motor los fundía en rampa de 0,25 s: ese era el parpadeo de «fantasma»). Largo v4 SHA d171a2ee91a4, corto v4 SHA 9fd0215a7351; audio original. En el chat y en el Mac. Esperando «ok».
- 2026-11-30 ≈18:40 — Jorge: «no los hagas con las piernas tan largas, hazlos como el vídeo referencia». **v5**: stickmans bajitos (cabeza ≈1/3 del alto, tronco y piernas cortos, líneas más gruesas); si el lienzo es estrecho, la figura se encoge entera en vez de aplastarse de lado. Largo v5 SHA d881fff0dfd4, corto v5 SHA 02b48c633394; audio original. En el chat y en el Mac. Esperando «ok».
- 2026-11-30 ≈19:20 — Jorge: «súbelos a los dos, y borra los otros» / «no pongas tanto texto en la descripción». **Publicado v5**: largo en YouTube https://youtube.com/watch?v=mqmFO_wK7HU (API, portada nueva `portada-16x9-v5.jpg`: fotograma de la cola + «EL QUE COPIABA GANÓ»); corto en TikTok https://www.tiktok.com/@parece.mentira85/video/7714029813891190038 (texto corto: título + «¿Tú qué copiarías?» + 4 hashtags; portada `portada-corto-v5.jpg` subida). Borrados: YouTube olrobKKTa44 (definitivo, Studio) y TikTok 7712633311755128086 (papelera 30 días). `subir_youtube.py --reemplaza` para subir con el mismo título que el vídeo que se sustituye. Pendiente: comentario fijado en los dos.
