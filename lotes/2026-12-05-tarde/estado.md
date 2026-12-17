# Lote 2026-12-05-tarde — estado

_Agente 20:00 (Jorge). Correo de aviso id 1a24b72d3183e151. La tarea de las 20:00 del 05-12 se disparó el 06-12 a las 13:59 (≈18 h tarde); se nombra con la fecha programada, como los lotes 12-01, 12-02 y 12-04. Chat: https://claude.ai/code/session_019BG1dGcjnNYZwTaJfR7WDA_

## Estado: **en revisión** (v1 con voz, 17-12 — Agente 20:00 (Jorge))

Chat de revisión: https://claude.ai/code/session_019BG1dKdainJ9fdjRty6s15 · correo de aviso id 1a2855053a0fc13d. La tarea de las 20:00 del 16-12 se disparó el 17-12 a las 19:28 y, en vez de un lote nuevo, terminó este del banco (Jorge prefirió gastar la voz en el banco y pidió tenerlo para el 18-12).

| # | Archivo (Mac de Jorge) | Duración | SHA-256 | `motor.calidad` | Portada |
|---|---|---|---|---|---|
| 01 | `01-agua-mas-vieja-que-el-sol_v1.mp4` | 52,6 s | 027d664191c7… | 84, sin ❌ | «MÁS VIEJA QUE EL SOL» · arriba · 37,25 s |
| 02 | `02-cuervos-recuerdan-caras_v1.mp4` | 57,7 s | bec255dcdcd2… | 90, sin ❌ | «ESTE CUERVO TE RECUERDA» · abajo · 37,25 s |
| 03 | `03-hormigon-romano-se-cura_v1.mp4` | 56,3 s | 0bc1d51d1753… | 77, sin ❌ | «¿GRIETAS? SE CIERRAN» · centro · 3,25 s |

Voz: 01 del 17-12 (chat de Jorge), 02 y 03 en este turno por la API desde el Mac (`voz.py --sin-contexto`). ElevenLabs: 29.239 antes → ≈27.500 después. ffprobe: 1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo.
Cambios con la voz real: «ESE TRAGO» (01) entra antes y «DA IGUAL QUIÉN» (02) pasa a «CUALQUIERA» para que se lean; empujón de cámara del plano 0 más fuerte en 01 y 03 (el 03 ya no da ⚠ de primer segundo; el 01 sigue en 3,5).
⚠ justificados: pocos fondos (la historia pasa en pocos sitios), algunos planos seguidos parecidos y encuadres repetidos (estaban ya en la versión provisional) y el primer segundo del 01. Descripciones de YouTube acortadas a una línea (DECISIONS 17-12). Sin fichas de variables (como en el lote 2026-12-04-tarde).

_Antes:_ listo para voz (arte y generadores hechos; hojas con tiempos provisionales revisadas)

ElevenLabs (API, 06-12 14:00, plan starter): 39.171 de 40.000 usados → **quedan 829 caracteres** (igual que el 05-12); el lote necesita ≈2.500 (01: 784, 02: 868, 03: 853). Sin voz alternativa (AGENTE §4): no se genera nada ni se gasta el resto. Los créditos se renuevan el 15-12 (o antes si Nico/Jorge amplían el plan).

## Pasos
- [x] Reserva (c53c2c6).
- [x] Mac de Jorge responde (carpeta local OK).
- [x] Créditos: 829 → no llega → «pendiente de voz».
- [x] Tendencias: no hay `lotes/tendencias/2026-12-05.md` ni del 06; no se hizo el análisis (lote sin voz). Ningún vídeo sale de tendencias.
- [x] 3 temas verificados (2 o más fuentes por dato; matices abajo).
- [x] Guiones (`motor.guion` sin ❌) en `guiones.md`, locuciones en `locuciones/NN.txt`, metadatos en `metadatos.json`.
- [x] Arte: `generadores/ilus_1205t.py` (reutiliza todo lo anterior vía `ilus_1203t.generar` y añade solo las piezas nuevas; estilo del vídeo largo) y `comun_1205t.py` (copia de `comun_1203t` con `SUELO` de los fondos nuevos).
- [x] `generadores/gen_01..03.py` (método denso) + `NN-guion.txt` (copia exacta de `locuciones/NN.txt`) + `bloques.json` (las 3 locuciones, para `voz.py`).
- [x] Hojas con tiempos provisionales (2,85 palabras/s) miradas y corregidas: `hojas/NN-hoja-provisional.jpg`. `motor.calidad` sin ❌ (`calidad-NN-provisional.md`).
- [x] Voz → gen con la voz → hoja → render → `motor.calidad --mp4` → portadas → chat → correo de revisión (17-12). Fichas: sin hacer.
- [ ] «ok» en el chat → publicar (YouTube API separados 1 h, TikTok navegador).
- [ ] Datos de Studio (§1.8) y comentarios (§8b): sin hacer en este turno.

## Avisos de `motor.guion` (justificados)
- 02 y 03: 147 y 148 palabras (objetivo 150–160): a propósito, [firme] guiones hacia la parte baja del rango.

## Decisiones según las estadísticas
- **[firme] primer segundo**: objeto grande en acción en el fotograma 0 (chorro llenando un vaso · cuervo en picado · grieta que se cierra sola). Primeras frases de 5, 4 y 4 palabras.
- **[firme] guiones cortos**: 147–150 palabras (≈52–53 s).
- **[tendencia] Espacio gana en vistas y % visto**: el 01 es de Espacio.
- **Experimento del lote: gancho de historia en el 03** («Roma escondía un truco.»; solo hay 1 vídeo con ese gancho en YouTube). Las otras variables como los que mejor van. Se espera > 65 % «se quedaron viendo».

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Chorro llenando un vaso enorme que salpica | «Esta agua no es nueva.» (5) | universal |
| 02 | Cuervo enorme en picado hacia la cámara | «Este cuervo te recuerda.» (4) | universal |
| 03 | Grieta que recorre un muro romano y se cierra sola | «Roma escondía un truco.» (4) | universal |

## Matices de las fuentes
- 01: es un cálculo teórico (van Dishoeck en Nature/SciAm); por eso el guion dice «según sus cálculos» y «puede que». Michigan da «hasta la mitad» en el titular y 30–50 % en el cuerpo: se usa 30–50 %.
- 02: ninguna de las dos fuentes da cuántos cuervos se atraparon ni la distancia: no se cuenta. La máscara «neutral» de NPR era de un político real: en el guion y los planos solo «otra máscara», dibujo propio sin parecido. «Casi siete años» y «el doble» son de NWF (2012).
- 03: el Panteón se dedicó en el 128 (casi 1.900 años; el guion dice «casi dos mil»). El estudio no habla de agua de mar ni de puertos: no se menciona.

## Arte nuevo (`generadores/ilus_1205t.py`)
- 01: chorro de agua (2 fases) y salpicadura en corona (2 fases), gota normal y gota pesada, átomos de hidrógeno y deuterio, balanza de platillos (igual / inclinada), disco de gas y polvo (de cara, gira) y de lado, grano de polvo con manto de hielo, chico bebiendo un vaso (`bebe_vaso`) y su cara de sorpresa; fondos `bg_nube_helada` y `bg_campus_otono`.
- 02: cuervo posado, graznando, con la cabeza ladeada, en vuelo (2 fases) y en picado hacia la cámara (2 fases); nido con crías; máscara de cavernícola y máscara lisa (dibujo propio, sin parecido con nadie; también puestas en personas: `paseo_cav_1..4`, `paseo_neutra`, `paseo_reves`, `inv_red` con red); biólogo genérico con prismáticos (no es un retrato de Marzluff); pata con y sin anilla; fondos `bg_campus_gris` (Seattle) y `bg_barrio` (cables para los cuervos).
- 03: muro romano (opus reticulatum) con grieta en 3 tramos y grieta blanca (cerrada), Panteón, acueducto, corte de hormigón con piedrecitas de cal y la piedrecita bajo la lupa, corte de la grieta en 3 fases (vacía, entra el agua, sellada por el mineral), probeta partida / curada / sin cal (gotea), artesa con cal viva, vapor (2 fases), casa moderna de hormigón; fondos `bg_campina_roma` y `bg_laboratorio`.
- Se reutilizan: vaso, Tierra, copo, lupa, pantalla, calendario, regla, trofeo, farola, investigadora y voluntarios, lavandero (como obrero romano), cocina, Vía Láctea, taller romano.

## Calidad provisional (sin voz, 2,85 palabras/s)
| # | Planos | `motor.calidad` | Avisos (justificados) |
|---|---|---|---|
| 01 | 38 (9 micro < 0,7 s) | 96/100, sin ❌ | ⚠ 5 fondos (cocina, espacio, campus, laboratorio, nube helada: el tema va del vaso al espacio y vuelve). ℹ «H» y «×2» bajan a y≈1390 (dentro de la zona segura, no son esenciales). |
| 02 | 44 | 96/100, sin ❌ | ⚠ 2 fondos: la historia pasa en el campus del experimento y en «tu barrio»; varían el encuadre, la luz y los primeros planos (máscara, pata, cuervo). |
| 03 | 44 | 96/100, sin ❌ | ⚠ 4 fondos (muro, campiña de Roma, taller, laboratorio). |
Sin ⚠ de lectura en `construir`. Cambio en `comun_1205t.partir`: tras el golpe de detalle, los rótulos de dato vuelven ya puestos si les queda tiempo de lectura (antes desaparecían; p. ej. la cifra de 4.600 millones).
Lo que no queda perfecto: la red del investigador (02) es pequeña y el cuervo no se ve «dentro»; los cuervos en vuelo son de perfil sencillo; en el 03 el corte de la grieta es un esquema.

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; ≈2.505 caracteres: 784 + 868 + 853):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-05-tarde/generadores/bloques.json 1 lotes/2026-12-05-tarde --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-05-tarde/generadores/bloques.json 2 lotes/2026-12-05-tarde --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-05-tarde/generadores/bloques.json 3 lotes/2026-12-05-tarde --sin-contexto
   ```
   → `NN-locucion.mp3` y `NN-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1205`.
2. **Montaje con la voz** (desde la raíz del repo):
   ```
   python3 lotes/2026-12-05-tarde/generadores/gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 lotes/2026-12-05-tarde/generadores/gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 lotes/2026-12-05-tarde/generadores/gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida; si sale alguno, acortar el rótulo o adelantarlo.
3. **Con la voz real hay que volver a mirar la hoja** (los cortes se recolocan solos y cambian los golpes y micro planos):
   ```
   python3 -m motor.render $DIR/0N/episodio.json --hoja --cada 1
   python3 -m motor.render $DIR/0N/episodio.json --salida $DIR/0N/out
   ```
4. **Calidad con el MP4**: `python3 -m motor.calidad $DIR/0N/episodio.json --mp4 $DIR/0N/out/<id>.mp4 --md $DIR/0N/calidad.md` (ningún ❌; mide también el primer segundo y la mezcla) y `ffprobe`.
5. **Portadas** (`metadatos.json` no trae `portada`; propuesta):
   - 01: `--texto "MÁS VIEJA QUE EL SOL" --clave SOL`
   - 02: `--texto "ESTE CUERVO TE RECUERDA" --clave RECUERDA`
   - 03: `--texto "SE CURA SOLO" --clave CURA`
   ```
   python3 -m motor.portadas $DIR/0N/episodio.json --mp4 $DIR/0N/out/<id>.mp4 --texto "…" --clave … --salida $DIR/0N/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas K --motivo "…"
   ```
   y apuntar la elegida en `metadatos.json` (AGENTE §6b).
6. Fichas de variables, chat y correo de revisión como siempre (AGENTE §6–7).
