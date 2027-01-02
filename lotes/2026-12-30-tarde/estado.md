# Lote 2026-12-30-tarde — estado

_Agente 20:00 (Jorge). Chat: https://claude.ai/code/session_019BG1dJLzJzfggbLSFhzLyQ · correo de aviso id 1a2cca87d5332c9b_

## Estado: **cerrado sin vídeos** (02-01-2027: el banco #22–24 sale en el lote 2027-01-01-tarde)

_Antes: pendiente de voz — Mac de Jorge sin conexión_

La tarea de las 20:00 del 30-12 se disparó el 31-12 a las 15:53 (Madrid). Regla del banco (DECISIONS 2026-12-17): sin temas ni guiones nuevos. Toca el **banco #22–24**:

| # | Sale de | Vídeo |
|---|---|---|
| 01 | banco #22 · `2026-12-09-banco-d` 02 | Esta pata vuelve a CRECER (ajolote) |
| 02 | banco #23 · `2026-12-09-banco-d` 03 | NADIE sabe leer este libro (Voynich) |
| 03 | banco #24 · `2026-12-09-banco-e` 01 | Su señal tarda UN DÍA en llegar (Voyager 1) |

## Pasos
- [x] Reserva (35fa748).
- [x] Mac de Jorge respondió a las 15:55: ElevenLabs por la API = **20.777 caracteres** (≈8 lotes; el lote gasta ≈2.370).
- [x] Aviso de la Voyager 1 comprobado (31-12): dejó de mandar datos el 14-11-2026 (seguía la portadora), llegó a un día luz el 18-11 y volvió a mandar datos de ingeniería hacia el 10-12; la NASA sigue la misión (ciencia aún parada a 10-12). El guion («su señal todavía llega», «algún día dejará de hablarnos») sigue siendo cierto: **no se cambia**. Fuentes: https://www.popsci.com/science/voyager-1-back-online-2026/ (11-12-2026) y https://jnptravel.com/blog/voyager-1-resumes-data-transmission-dec-2026 (blog, menos fiable).
- [ ] **Bloqueo**: a las ≈15:58 el Mac se cayó del puente (un `device_commit_files` de `bloques.json` no contestó en 190 s) y seguía sin conexión a las 16:03, 16:08 y 16:17. Sin el Mac no hay clave de ElevenLabs (`claves.txt`) ni carpeta del lote: **no se ha gastado voz**.
- [ ] Voz (`voz.py --sin-contexto` con `bloques.json` de banco-d 2–3 y banco-e 1) → `gen_NN.py` con la voz → hoja → render → `motor.calidad --mp4` → portadas → chat → correo.

## Para retomar
Con el Mac encendido y la app de Claude abierta, escribe «sigue» en este chat. Puede que `lotes/2026-12-09-banco-d/bloques.json` y `lotes/2026-12-09-banco-e/bloques.json` ya estén en la carpeta local (la copia quedó a medias): `voz.py` no sobrescribe MP3, así que repetirla es inocuo.
