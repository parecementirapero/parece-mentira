# Lote 2026-12-07-tarde — estado

_Agente 20:00 (Jorge). Correo de aviso id 1a256f0e22dafe30. La tarea de las 20:00 del 07-12 se disparó el 08-12 a las 19:32 (≈24 h tarde); se nombra con la fecha programada, como los lotes 12-01, 12-02, 12-04 y 12-05. Chat: https://claude.ai/code/session_019BG1dHZCzUiKU5T2QJQD59_

## Estado: **en revisión** (v1 con voz, 17-12, como lote del turno `2026-12-17-tarde`: ver su `estado.md`)

_Antes:_ **listo para voz** (arte y generadores hechos; hojas con tiempos provisionales revisadas)

ElevenLabs (API, 08-12 19:35, plan starter): 39.171 de 40.000 usados → **quedan 829 caracteres** (igual que el 05 y el 06-12); el lote necesita ≈2.400 (01: 752, 02: 819, 03: 835 caracteres de locución). Sin voz alternativa (AGENTE §4): no se genera nada ni se gasta el resto. Renovación el 15-12.

## Pasos
- [x] Reserva (de658cf).
- [x] Mac de Jorge responde (carpeta local OK).
- [x] Créditos: 829 → no llega → «pendiente de voz».
- [x] Tendencias: no hay `lotes/tendencias/2026-12-07.md` ni del 08; no se hizo el análisis (lote sin voz). Ningún vídeo sale de tendencias.
- [x] 3 temas verificados (2 o más fuentes por dato; matices abajo).
- [x] Guiones (`motor.guion` sin ❌) en `guiones.md`, locuciones en `locuciones/NN.txt`, metadatos en `metadatos.json`.
- [x] Correo de aviso [AVISO] (1a256f0e22dafe30).
- [x] Arte: `generadores/ilus_1207t.py` (reutiliza todo lo anterior vía `ilus_1203t.generar` y añade solo las piezas nuevas; estilo del vídeo largo) y `comun_1207t.py` (copia de `comun_1203t` con `SUELO` de los fondos nuevos).
- [x] `generadores/gen_01..03.py` (método denso) + `NN-guion.txt` (copia exacta de `locuciones/NN.txt`) + `bloques.json` (las 3 locuciones, para `voz.py`).
- [x] Hojas con tiempos provisionales (2,85 palabras/s) miradas y corregidas: `hojas/NN-hoja-provisional.jpg`. `motor.calidad` sin ❌ (`calidad-NN-provisional.md`).
- [ ] Voz (créditos: se renuevan el 15-12) → gen con la voz → hoja otra vez → render → `motor.calidad --mp4` → portadas → fichas → chat → correo de revisión.
- [ ] Datos de Studio (§1.8) y comentarios (§8b): sin hacer en este turno.

## Avisos de `motor.guion` (justificados)
- 01 y 03: 143 palabras (objetivo 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 03: un tramo de ≈14 s sin pregunta ni dato (la parte del palo y la ventana): es acción visual continua; se revisa con la voz real.

## Decisiones según las estadísticas
- **[firme] primer segundo**: objeto grande en acción en el fotograma 0 (la Tierra girando y abombándose · abeja meneándose · palo golpeando una ventana). Primeras frases de 4 palabras.
- **[firme] guiones cortos**: 143–152 palabras (≈51–54 s).
- **[firme] Latinoamérica 75 %**: el 01 es de Ecuador y sin expresiones de España.
- **[tendencia] Espacio gana**: el 01 es de Espacio (la Tierra vista desde su centro).
- **Experimento del lote: gancho de pregunta en el 03** («¿Y antes del despertador?»): solo 3 vídeos con ese gancho (77 % de % visto, pero 1 solo dato de «se quedaron viendo»: 47,7 %). Las otras variables como los que mejor van. Se espera > 65 % «se quedaron viendo».

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | La Tierra girando que se abomba por el ecuador | «El Everest no gana.» (4) | universal |
| 02 | Abeja enorme meneándose sobre el panal | «Mira bailar esta abeja.» (4) | universal |
| 03 | Palo largo golpeando una ventana de noche | «¿Y antes del despertador?» (4) | universal |

## Matices de las fuentes
- 01: altura 6.268 m (NOAA) o 6.270 m (Guinness) → «unos seis mil doscientos setenta». Diferencia con el Everest: 2.072 m (NOAA), «más de 2 km» (Guinness), 2.163 m (LoC) → «unos dos kilómetros». Latitud: «un grado al sur» (NOAA); Guinness da 158 km (≈1,4°) → se dice «casi encima del ecuador, a solo un grado al sur». La distancia absoluta al centro (6.384 km) solo la da Guinness: no se usa.
- 02: «un segundo por kilómetro» solo lo da Sussex como aproximación (Wikipedia: más lejos = meneo más largo, con «dialectos» por especie) → «más o menos». Los umbrales de la danza en círculo se contradicen (10–40 m vs 75 m): no se usan. No se da fecha del desciframiento (las fuentes no la dan).
- 03: «Mary Smith» usaba «un tubo» (Wikipedia: tubo de goma; Atlas: cerbatana). Final del oficio: años 40–50, con restos hasta principios de los 70 (Wikipedia, Atlas). La foto de Topham (1931) no se usa: dibujo propio sin parecido.

## Arte nuevo (`generadores/ilus_1207t.py`)
- 01: el Chimborazo (volcán ancho con casquete de nieve; `chimborazo_paramo` con la base fundida para posarlo en el páramo), la Tierra en corte un poco aplastada (`tierra_seccion`), banderín de cumbre sin símbolos, montañera con parka naranja señalando al cielo; fondo `bg_andes` (páramo de paja dorada con lomas lejanas).
- 02: abeja vista desde arriba en 2 fotogramas de meneo (`abeja_a/b`) y abeja volando de lado (`abeja_vuela_a/b`), colmena de cajas, científico mayor inventado con gafas (`cient_cara`, `cient_sonrie`; no es un retrato de von Frisch), mapa de papel desplegado sin letras; fondos `bg_panal` (panal vertical oscuro con miel) y `bg_prado`.
- 03: ventana de guillotina en pared de ladrillo, oscura y con luz (`ventana_vic`, `ventana_vic_luz`), palo largo y bambú, el despertador humano (abrigo, bufanda, gorra plana; con el palo alzado en 2 fotogramas y andando con el palo al hombro en 2 fotogramas), obrero con gorro de dormir dormido y despierto, obrero de pie con chaleco y gorra, Mary Smith (dibujo propio sin parecido con la foto de 1931: sombrero de fieltro, de frente y de perfil soplando un tubo), guisante, penique de cobre inventado (sin cara de rey), etiqueta de precio, estante; fondos `bg_calle_victoriana` (de noche y `_alba`) y `bg_fabrica`.
- Se reutilizan: Tierra de dibujo, Everest, chincheta, pelota de playa, flores, Sol, cronómetro, medalla, lupa, despertador, farola, zzz, monedas, nota musical; fondos Vía Láctea, Alpes, cocina, estudio, dormitorio.

## Calidad provisional (sin voz, 2,85 palabras/s)
| # | Planos | `motor.calidad` | Avisos (justificados) |
|---|---|---|---|
| 01 | 36 (9 micro < 0,7 s) | 96/100, sin ❌ | ⚠ 4 fondos (espacio, Andes, Alpes/Himalaya, cocina): el tema va de la Tierra entera a las dos montañas. |
| 02 | 43 (12 micro) | 96/100, sin ❌ | ⚠ 3 fondos (panal, prado, estudio): el baile pasa en el panal y se traduce al prado; cambian encuadre, ángulos y escala de la abeja. |
| 03 | 39 (10 micro) | 96/100, sin ❌ | ⚠ 4 fondos (calle de noche, calle al alba para Mary Smith, fábrica, dormitorio). |
Sin ⚠ de lectura en `construir`; ningún rótulo por debajo de y=1250.
Lo que no queda perfecto: en el 01 la Tierra «gira» con una flecha y un leve balanceo (es un dibujo plano, no un globo 3D); en el 03 los obreros que van a la fábrica están de frente y se deslizan (no hay pose de andar de frente), y en el 03 el estante de despertadores sale recortado en el golpe de detalle; Mary Smith de perfil sujeta el tubo con la mano algo por encima.

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; 2.376 caracteres: 765 + 795 + 816):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-07-tarde/generadores/bloques.json 1 lotes/2026-12-07-tarde --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-07-tarde/generadores/bloques.json 2 lotes/2026-12-07-tarde --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-07-tarde/generadores/bloques.json 3 lotes/2026-12-07-tarde --sin-contexto
   ```
   → `NN-locucion.mp3` y `NN-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1207`.
2. **Montaje con la voz** (desde la raíz del repo):
   ```
   python3 lotes/2026-12-07-tarde/generadores/gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 lotes/2026-12-07-tarde/generadores/gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 lotes/2026-12-07-tarde/generadores/gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida; si sale alguno, acortar el rótulo o adelantarlo.
3. **Con la voz real hay que volver a mirar la hoja** (los cortes se recolocan solos y cambian los golpes y micro planos):
   ```
   python3 -m motor.render $DIR/0N/episodio.json --hoja --cada 1
   python3 -m motor.render $DIR/0N/episodio.json --salida $DIR/0N/out
   ```
4. **Calidad con el MP4**: `python3 -m motor.calidad $DIR/0N/episodio.json --mp4 $DIR/0N/out/<id>.mp4 --md $DIR/0N/calidad.md` (ningún ❌; mide también el primer segundo y la mezcla) y `ffprobe`.
5. **Portadas** (`metadatos.json` no trae `portada`; propuesta):
   - 01: `--texto "EL EVEREST NO GANA" --clave EVEREST`
   - 02: `--texto "ESTA ABEJA DA DIRECCIONES" --clave DIRECCIONES`
   - 03: `--texto "TE DESPERTABA UNA PERSONA" --clave PERSONA`
   ```
   python3 -m motor.portadas $DIR/0N/episodio.json --mp4 $DIR/0N/out/<id>.mp4 --texto "…" --clave … --salida $DIR/0N/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas K --motivo "…"
   ```
   y apuntar la elegida en `metadatos.json` (AGENTE §6b).
6. Fichas de variables, chat y correo de revisión como siempre (AGENTE §6–7).
