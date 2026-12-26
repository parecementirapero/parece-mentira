# Lote 2026-12-08-tarde — estado

_Agente 20:00 (Jorge). Arranque 19:52 (Europe/Madrid). Correo de aviso id 1a25707e0b986378. Chat: https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk_

## Estado: **listo para voz** (arte y generadores hechos; hojas con tiempos provisionales revisadas)

ElevenLabs (API, 08-12 ≈19:55, plan starter): 39.171 de 40.000 usados → **quedan 829 caracteres** (igual que el 05, 06 y 07-12); el lote necesita ≈2.425 (01: 803, 02: 831, 03: 791). Sin voz alternativa (AGENTE §4): no se genera nada ni se gasta el resto. Renovación el 15-12.

## Pasos
- [x] Reserva (7d5caf2).
- [x] Mac de Jorge responde (carpeta local OK).
- [x] Créditos: 829 → no llega → «pendiente de voz».
- [x] Tendencias: no hay `lotes/tendencias/2026-12-08.md` (el último es del 28-11); no se hizo el análisis (lote sin voz). Ningún vídeo sale de tendencias.
- [x] 3 temas verificados (2 o más fuentes por dato; matices abajo).
- [x] Guiones (`motor.guion` sin ❌) en `guiones.md`, locuciones en `locuciones/NN.txt`, metadatos en `metadatos.json`.
- [x] Correo de aviso [AVISO] (1a25707e0b986378).
- [x] Arte `generadores/ilus_1208t.py` (estilo del vídeo largo, sobre `ilus_1203t.generar`: 488 piezas anteriores + 47 nuevas). Piezas nuevas:
  01 Luna con escarpes (`luna_grietas`), Luna en corte fría, uva y pasa, plato y plato roto, dos bloques de suelo lunar en sección (`falla_a/b`: el b se monta encima), sonda tipo LRO, 3 fotos de escarpe, vehículo lunar con astronauta, fondo `bg_escarpe` (escarpe con huellas en zigzag y la Tierra);
  02 osito de agua (2 pasos `tardigrado_a/b`), osito seco (`tardigrado_tun`), huevo con pinchitos (cerrado y abierto), alfiler, satélite tipo FOTON (cerrado y con el bote de experimentos abierto);
  03 bloque de bronce verde con hueco, ruedas dentadas (oro grande y pequeña, verde corroída, rayos X), tus manos en POV, caja de zapatos, barca de esponjeros, buzo con escafandra, mapa del sur de Grecia sin rótulos, barco mercante griego, vitrina, 4 fragmentos, bloque en rayos X, mecanismo reconstruido (dibujo propio: caja, dial, agujas del Sol y de la Luna, manivela), dial de los juegos con laurel (sin anillos olímpicos), torre con reloj astronómico; fondos `bg_fondo_mar` y `bg_egeo`.
- [x] `generadores/comun_1208t.py` (copia de `comun_1203t` + `SUELO` de los fondos nuevos), `NN-guion.txt` (copia exacta de `locuciones/NN.txt`), `bloques.json` (las 3 locuciones, para `voz.py`) y `gen_01..03.py` (método denso: 38 / 37 / 34 planos con golpes y micro planos; fotograma 0 con el objeto grande en acción; rótulos de dato; sonido; música generada a −13 dB).
- [x] Hojas con tiempos provisionales miradas y corregidas → `hojas/NN-hoja-provisional.jpg`; `motor.calidad` sin ❌ → `calidad-NN-provisional.md`.
- [x] **Con voz el 26-12 en el lote del turno `2026-12-25-tarde`** (banco #10–12): ver `lotes/2026-12-25-tarde/estado.md`. En revisión.
- [x] Voz → `gen_NN.py` con voz → hoja otra vez → render → `motor.calidad --mp4` → portadas → fichas → chat → correo de revisión (ver «Cuando haya voz»).
- [ ] Datos de Studio (§1.8) y comentarios (§8b): sin hacer en este turno.

## Avisos de `motor.guion` (justificados)
- Los tres: 137–138 palabras (objetivo 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 02: un tramo de ≈15 s sin pregunta ni dato (secado y salida al vacío): es acción visual continua (la bolita, la bandeja abierta, la radiación); se revisa con la voz real.

## Decisiones según las estadísticas
- **[firme] primer segundo**: objeto grande en acción en el fotograma 0 (la Luna arrugándose · osito de agua flotando en el espacio · bloque de bronce que sale del agua con un engranaje girando). Primeras frases de 4–5 palabras.
- **[firme] guiones cortos**: 137–138 palabras (≈49 s).
- **[firme] Latinoamérica 75 %**: «vehículo lunar» en vez de «coche», «computadora» en vez de «ordenador».
- **[tendencia] Espacio gana**: el 01 es de Espacio y el 02 toca el espacio.
- **Experimento del lote: gancho POV en el 03** («Pov: sacas esto del mar.»). Los otros dos, gancho de dato (el más estable: 66 % «se quedaron viendo», 19 vídeos). Se espera > 65 % «se quedaron viendo» en el 03.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | La Luna girando que se arruga y se agrieta | «La Luna está encogiendo.» (4) | universal |
| 02 | Osito de agua que mueve las patas flotando en el espacio | «Sobrevivió al espacio sin traje.» (5) | universal |
| 03 | Bloque de bronce que sale del agua con un engranaje girando | «Pov: sacas esto del mar.» (5) | universal |

## Matices de las fuentes
- 01: «más de 50 m más estrecha» (NASA, EarthSky) → «unos cincuenta metros». La NASA da «decenas de metros» de altura para los escarpes, pero el Lee-Lincoln mide ≈80 m (NASA, EarthSky). 28 terremotos son los poco profundos (EarthSky dice «miles» en total: no se usa). El sismógrafo del Apolo 11 solo funcionó tres semanas; los datos son de 1969 a 1977 → se dice «hasta mil novecientos setenta y siete».
- 02: tamaño 0,1–1,5 mm solo en ScienceDaily (detalle de fondo). «Primeros animales en sobrevivir» (NatGeo) frente a «primera vez que se prueba un animal» (ScienceDaily) → «los primeros animales en aguantar el espacio abierto». La cifra de ultravioleta no coincide (×1.000 frente a 350–700 veces un bañista) → «muchísimo más fuerte que en cualquier playa», sin número. «Diez días» solo en NatGeo: no se usa. La página de la ESA no se pudo leer.
- 03: el pecio se encontró en 1900 y el mecanismo salió en 1901 (CACM, History; Euronews: 1901) → «en mil novecientos uno». Engranajes: «decenas» (History), «más de 30» (Euronews), «más de 40» con la reconstrucción (CACM) → «decenas». Fecha: 205–50 a. C. según estudios; naufragio ≈60 a. C. → «hace unos dos mil años». Lo de 1902 (ruedas como monedas en el museo) solo en History: detalle narrativo. «Siglo catorce, más de mil años después» solo literal en CACM; History: «no antes de la Edad Media».

## Calidad provisional (sin voz, tiempos a 2,85 palabras/s; sin `--mp4`)
| # | Planos | Duración prov. | Nota | Avisos |
|---|---|---|---|---|
| 01 | 38 | 49,0 s | 91/100 | ⚠ ritmo poco variado (0,40); ⚠ 5 fondos (casi todo pasa en el espacio y la Luna) |
| 02 | 37 | 48,6 s | 91/100 | ⚠ ritmo poco variado (0,36); ⚠ menos de 3 planos ≥ 2 s |
| 03 | 34 | 49,0 s | 95/100 | ⚠ ritmo poco variado (0,40) |

Ningún ❌ ni ⚠ de lectura. El ritmo se recalcula con la voz real (los cortes y los golpes se recolocan solos): si sigue en ⚠, meter 1–2 micro planos más o dejar algún plano largo sin `partir`.
Pendiente de mirar con la voz: en el 02, el osito que sale del huevo (plano «nacieron»); en el 03, que la caja de zapatos y el bloque se lean del mismo tamaño y que los dedos de las manos POV no tapen la rueda.

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; 2.373 caracteres: 791 + 809 + 773):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-08-tarde/generadores/bloques.json 1 lotes/2026-12-08-tarde --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-08-tarde/generadores/bloques.json 2 lotes/2026-12-08-tarde --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-08-tarde/generadores/bloques.json 3 lotes/2026-12-08-tarde --sin-contexto
   ```
   → `NN-locucion.mp3` y `NN-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1208`.
2. **Montaje con la voz** (desde la raíz del repo):
   ```
   python3 lotes/2026-12-08-tarde/generadores/gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 lotes/2026-12-08-tarde/generadores/gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 lotes/2026-12-08-tarde/generadores/gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida; si sale alguno, acortar el rótulo o adelantarlo.
3. **Con la voz real hay que volver a mirar la hoja** (los cortes se recolocan solos y cambian los golpes y micro planos):
   ```
   python3 -m motor.render $DIR/0N/episodio.json --hoja --cada 1
   python3 -m motor.render $DIR/0N/episodio.json --salida $DIR/0N/out
   ```
4. **Calidad con el MP4**: `python3 -m motor.calidad $DIR/0N/episodio.json --mp4 $DIR/0N/out/<id>.mp4 --md $DIR/0N/calidad.md` (ningún ❌; mide también el primer segundo y la mezcla) y `ffprobe`.
5. **Portadas** (`metadatos.json` no trae `portada`; propuesta):
   - 01: `--texto "LA LUNA SE ENCOGE" --clave ENCOGE`
   - 02: `--texto "SOBREVIVIÓ AL ESPACIO" --clave ESPACIO`
   - 03: `--texto "UNA COMPUTADORA DE 2.000 AÑOS" --clave COMPUTADORA`
   ```
   python3 -m motor.portadas $DIR/0N/episodio.json --mp4 $DIR/0N/out/<id>.mp4 --texto "…" --clave … --salida $DIR/0N/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas K --motivo "…"
   ```
   y apuntar la elegida en `metadatos.json` (AGENTE §6b).
6. Fichas de variables, chat y correo de revisión como siempre (AGENTE §6–7).
