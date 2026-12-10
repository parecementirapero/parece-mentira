# Estado — lote 2026-11-20-manana

**Estado**: en revisión (v1) · Agente 08:00 (Nico) · rama `main`
**Chat del lote** (vídeos y «ok»): https://claude.ai/code/session_019BG1dLEec78Rq3eZBDrkLR
**Correo de aviso**: `1a1f9e9c2c12292c` (enviado a parecementirapero.media@gmail.com)

## Cronología
- 17:26 (Madrid) se dispara la tarea de las 07:52 (≈9,5 h tarde). El lote no existía → se crea.
- 17:28 reserva en `TASKS.md` + regla «Temas según las tendencias del día» registrada en `DECISIONS.md` y `AGENTE.md` §2 (push `a970cb4`).
- 17:35–17:50 análisis de tendencias → `lotes/tendencias/2026-11-20.md` (push antes de los guiones).
- Voz oficial por API desde el Mac de Nico (créditos antes: 24.158). Montaje, render y control en la nube.
- El puente con el Mac se cayó un rato durante el render y volvió; los MP4 sí se copiaron a `Documents/Parece Mentira/lotes/2026-11-20-manana/`.

## Tendencias de hoy
Archivo: [`lotes/tendencias/2026-11-20.md`](../tendencias/2026-11-20.md). Fuentes: Google Trends MX/AR/CO/ES ✅; TikTok Creative Center ❌ (pide iniciar sesión); YouTube Studio → Investigación ❌ («se ha producido un error»).
Los **tres** vídeos salen de tendencias del día (encajaban sin forzar y sin depender de la noticia):
- 01 ← «fiona hipopótamo» (MX, CO, ES): no se habla de la noticia (la hipopótamo del zoo se tragó un gorro y está bien); el vídeo es sobre cómo «nadan» los hipopótamos.
- 02 ← «gran premio de las vegas» (MX, AR): física de la carga aerodinámica; Las Vegas solo en la descripción. Sin equipos, pilotos ni marcas.
- 03 ← «tesla argentina» (AR): historia del coche eléctrico, sin nombrar ninguna marca.
Quedan para la tarde: Vuelta de Obligado (con cuidado: batalla y fecha patria), Sierra Nevada / África, cambio climático.

## Decisiones según las estadísticas
- **[firme] primer segundo**: los tres arrancan con un único objeto grande ya moviéndose (hipopótamo hundiéndose, monoplaza en el techo, bólido levantando polvo) y gancho de 4–5 palabras. Espero > 65 % «se quedaron viendo».
- **[firme] Latinoamérica**: sin expresiones de España; «coche» se mantiene (lo marca `motor.guion` como ℹ) y en descripciones/hashtags va también «autos».
- **[tendencia] más Espacio, menos Histórico**: hoy ninguna tendencia daba un tema de espacio; el 01 usa la Luna como comparación (astronauta botando). El 03 es histórico, pero contado desde algo de hoy (los eléctricos).
- **Experimento (uno)**: 03 → gancho de **contraste de época en dos golpes** («Este bólido es eléctrico. / Y de 1899.»). Espero que el contraste antiguo/moderno retenga como un gancho de dato. 01 (negación) y 02 (dato) siguen lo que mejor va.
- Etiqueta nueva `tendencia` en `metadatos.json` → `etiquetas` para medir si los temas de tendencia funcionan mejor.

## Prueba del primer segundo
| Vídeo | Objeto grande moviéndose en el fotograma 0 | Primera frase |
|---|---|---|
| 01 | el hipopótamo cayendo al fondo del río | «Los hipopótamos no nadan.» (4) |
| 02 | el monoplaza boca abajo pegado al techo del túnel | «Podría ir por el techo.» (5) |
| 03 | el bólido de torpedo corriendo con polvo | «Este bólido es eléctrico.» (4) |
Alcance: los tres `universal`.

## Vídeos (v1)
| # | Archivo | Duración | SHA-256 (corto) | Calidad | Portada |
|---|---|---|---|---|---|
| 01 | `01-hipopotamos-no-nadan_v1.mp4` | 57,7 s | `3852405fbcb2` | 75/100, sin ❌ | «NO SABEN NADAR» · arriba · 3,8 s |
| 02 | `02-formula-uno-por-el-techo_v1.mp4` | 56,1 s | `842aac2f2ca8` | 69/100, sin ❌ | «BOCA ABAJO A 200» · dato · 2,8 s |
| 03 | `03-bolido-electrico-1899_v1.mp4` | 55,7 s | `1b6e4dcf7197` | 74/100, sin ❌ | «ELÉCTRICO EN 1899» · arriba · 0,8 s |

ffprobe: 1080×1920, 30 fps, H.264 + AAC 48 kHz en los tres. Hojas de fotogramas revisadas (se corrigieron: hipopótamo en la orilla dibujado dentro del agua → fondo de sabana sin río; agua de la cabeza que dejaba un rectángulo; coche del techo pegado al subtítulo; anillos de orejas/nariz; rótulos de poco contraste con cápsula).
**Versión corta (`omitir`)**: 01 sin «Unas tres décimas de segundo.» y 03 sin «Su nombre, en francés…» y «Y no era una rareza.», para no pasar de 60 s. Oír los empalmes antes del «ok» (01 a los ≈54 s; 03 a los ≈4,4 s y ≈18,6 s).

### ⚠ de `motor.calidad` que se quedan (justificados)
- Densidad 4,4–4,7 elementos por plano y algunos «planos pobres» (gotas, NO, etiquetas): son planos de golpe con un solo objeto a propósito.
- «Mismo encuadre» y «planos casi iguales» en tramos del túnel (02) y de la calle de 1900 (03): es el mismo escenario con acciones distintas.
- Movimiento del primer segundo 3,3–3,9 (objetivo 5,5): el sujeto entra con muelle y la cámara empuja; no hay ❌.
- 03 con 2 micro planos (pide 3); el ritmo pasa (variación 0,5).

## Fichas de variables
`estadisticas/fichas.json` → 2026-11-20-manana/01, 02, 03 (antes de publicar; `ficha comprobar` sin problemas).

## No hecho en este turno
- Lectura de YouTube Studio (§1.8) y respuestas a comentarios (§8b): el turno empezó 9,5 h tarde y el puente con el Mac se cortó durante el render; se priorizó entregar el lote.
- Nada publicado: falta el «ok».

## Siguiente paso
«ok» (o «ok 1 y 3») en el chat del lote → AGENTE §8 desde el Mac de Nico (YouTube por API con `--portada`, TikTok desde el navegador integrado). Instagram ya no se usa.

## v2 — estilo del vídeo largo (2026-12-09, Jorge con el agente, chat https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk)
Petición de Jorge: «cambialos a como los hemos hecho ultimamente» (antes de publicar el lote).
- Voz y tiempos originales recuperados del chat del lote (zip `PARA PUBLICAR/2026-11-20-manana-voz-y-tiempos.zip` en el Mac de Jorge): sin gastar créditos ni cambiar la voz.
- Dibujo rehecho con el estilo del vídeo largo, mismas piezas, nombres y lienzos: `generadores/ilus_1120m_v01.py` (hipopótamos, sabana, río…), `ilus_1120m_v02.py` (F1, túnel, pista…), `ilus_1120m_v03.py` (bólido de 1899, taxis y coche de 1912 con conductores del estilo del vídeo largo…). `ilus_1120m2.py` las junta encima de la biblioteca reciente (`ilus_1203t`). `gen_0N.py` usan `ilus_1120m2`; en el 01 la Luna es `bg_luna_superficie` y el astronauta, el del estilo nuevo; en el 03 los taxis ahora miran a la derecha y en los planos 75 y 84 avanzan hacia la derecha.
- Mismo montaje, mismos planos y misma versión corta (omitir). Render en la nube.
- Control: ffprobe 1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo; 57,7 / 56,1 / 55,7 s. `motor.calidad` sin ❌: **79 / 76 / 74** (v1: 75 / 69 / 74) → `calidad-0N-v2.md`. Hojas de fotogramas miradas.
- Portadas nuevas (mismo texto, fotogramas sin subtítulo): 01 dato t=17,3 · 02 arriba t=2,3 · 03 arriba t=0,8.

| # | Archivo en el Mac (`PARA PUBLICAR/`) | SHA-256 corto (Mac) | Portada |
|---|---|---|---|
| 01 | `2011m-01-hipopotamos_v2.mp4` | `6f6703e31a14` | `2011m-01-portada_v2.jpg` |
| 02 | `2011m-02-formula-uno_v2.mp4` | `162e52215802` | `2011m-02-portada_v2.jpg` |
| 03 | `2011m-03-electrico-1899_v2.mp4` | `62fe15ff880e` | `2011m-03-portada_v2.jpg` |

Nota: al pasar por el chat el MP4 cambia de huella (≈6 KB más de cabecera, mismo vídeo y misma duración); vale la del Mac, que es la que se sube. Lo mismo explica la diferencia de huella de la v1 (y del lote 12-02).
Estado: **en revisión (v2)**, esperando «ok» en el chat.

## Publicación v2 (2026-12-09)
«ok» de Jorge a las ≈17:55 en el chat («quiero que los subas con una hora de diferencia»), tras ver la v2. YouTube por API desde el Mac de Jorge, con portada (sin duplicados: el script mira las últimas subidas):
- 01 https://youtube.com/shorts/hHQ3QmTn7bQ — **público** ≈17:58.
- 02 https://youtube.com/shorts/Y14sj_hIMNg — **programado** 19:00.
- 03 https://youtube.com/shorts/DIqX7Nbbu5A — **programado** 20:00.
- TikTok (navegador integrado del Mac de Jorge; Jorge eligió cada MP4 y cada portada; texto de `metadatos.json`, comprobado con innerText):
  - 01 https://www.tiktok.com/@parece.mentira85/video/7717349971024006422 — **público** 17:59.
  - 02 https://www.tiktok.com/@parece.mentira85/video/7717350393025531138 — **programado** 19:00.
  - 03 https://www.tiktok.com/@parece.mentira85/video/7717350670717881602 — **programado** 20:00.
- Portada de YouTube del 01 reenviada con `--solo-portada` (puesta). La del 02 y el 03 se reenvían cuando sean públicos.
- Pendiente: comentarios fijados (YouTube y TikTok), portadas de YouTube del 02 y 03 comprobadas en Studio, `etiquetas.json` y fichas.

- 2026-12-09 20:10: aviso para reenviar las portadas de YouTube del 02 (Y14sj_hIMNg) y 03 (DIqX7Nbbu5A). **El Mac de Jorge no estaba conectado** («not connected to the bridge»): sin hacer. Pendiente: `python3 publicar/subir_youtube.py --claves claves.txt --solo-portada <id> --portada "PARA PUBLICAR/2011m-NN-portada_v2.jpg"` con el Mac encendido y comprobar en Studio.
- 2026-12-10 ≈12:35: portadas de YouTube del 02 y 03 reenviadas con `--solo-portada` («puesta»). Falta comprobarlas en Studio.
