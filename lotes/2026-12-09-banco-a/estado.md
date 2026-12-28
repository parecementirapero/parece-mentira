# Lote 2026-12-09-banco-a — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos). Hecho el 2026-12-09 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **96, 91 y 96/100, sin ❌** (⚠ justificados abajo). Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | La Gran Mancha Roja de Júpiter (cabe la Tierra y encoge) | 131 (≈46 s) | 756 | 35 | 96/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | El corazón de la ballena azul (2 latidos por minuto) | 144 (≈51 s) | 784 | 39 | 91/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | La Gran Pirámide de Guiza era blanca | 144 (≈51 s) | 822 | 38 | 96/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.360 caracteres de ElevenLabs (756 + 784 + 822). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables.

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Ninguno está en `IDEAS.md` → «Usados» (las pirámides solo salen de pasada en «Cleopatra…» y «Los mamuts y las pirámides», con otro dato).
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1209a.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo): Júpiter con la Gran Mancha Roja, la mancha de cerca en espiral (3 fotogramas, ovalada y redonda), Júpiter abierto en cuña, huracán de la Tierra visto desde arriba, astrónomo de perfil (`_pj` + `p_mira_arriba`); ballena azul de perfil (cola en 2 fotogramas), corazón, lancha neumática, pértiga con sensor, sensor de ventosas, krill (suelto y en nube), soplido; pirámide blanca con piramidión y pirámide de hoy (mismo lienzo), bloque blanco y bloque del núcleo, barca del Nilo con bloques, catedral gótica, edificio de cincuenta pisos, ciudad medieval de cúpulas y alminares, busto de Keops con nemes y collar (`busto` de frente, `_pj` sin `largo`), obrero (`p_de_pie`); fondos `bg_jupiter_nubes`, `bg_mar_arriba`, `bg_oceano`, `bg_mar_superficie`, `bg_giza`, `bg_nilo`. `comun_1209a.py` = `comun_1203t` + `SUELO` de `bg_giza` (1380), `bg_nilo` (1540) y `bg_mar_superficie` (880, línea del agua).
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 35–39 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: rótulos que tapaban a Júpiter, flecha que acababa dentro del huracán, personas dentro de la lancha, corazones bajo los rótulos, pantalla del laboratorio, golpe de detalle de la caliza, sol doble en Guiza, más fondos distintos, rótulos dentro de y ≤ 1250).
- [x] `motor.calidad` provisional sin ❌ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 131, 144 y 144 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- Ningún otro aviso (gancho, afirmación antes del segundo 4,2, tramos sin dato y frases largas arreglados en el guion).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-09)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (la mancha que gira y la Tierra que cae dentro · un corazón enorme latiendo · la pirámide blanca que sube con un reflejo de sol) y primeras frases de 5, 4 y 2 palabras.
- **[firme] guiones cortos (130–145)**: 131–144 palabras (≈46–51 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada de expresiones solo de España («lancha», «faraón», «tierra firme» se entienden igual a los dos lados); cifras grandes en pantalla con su número.
- **[tendencia] Espacio gana** (2.630 vistas medias, 75 % visto): el 01 es de Espacio. 02 Ciencia (67,1 % se queda), 03 Histórico (tema pedido para el banco).
- Estructuras distintas: 01 **comparación** (gana en % visto, 72,3 %: la mancha con 3 Tierras y con 1), 02 **experimento** (68,1 % se queda: el sensor y lo que midió), 03 **reconstrucción** (gana en vistas y en «se quedan», 68,2 %: cómo era y qué pasó).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de contraste muy corto en el 03** («Era blanca.», 2 palabras). Hasta hoy «contraste» va flojo en «se quedan» (59,6 %, 6 vídeos) pero bien en vistas (2.739, 7); la hipótesis es que fallaba por ganchos largos y sin imagen literal. Aquí el contraste es de 2 palabras y se ve en el fotograma 0 (la pirámide blanca que todo el mundo conoce color arena). Lo demás como los que mejor van (Histórico, reconstrucción, 144 palabras). Se espera > 65 % «se quedaron viendo».
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | La Gran Mancha Roja enorme girando y la Tierra que cae dentro y encaja | «Aquí dentro cabe la Tierra.» (5) | universal |
| 02 | Un corazón enorme latiendo en el mar oscuro, con el electro dibujando un pico | «Dos latidos por minuto.» (4) | universal |
| 03 | La Gran Pirámide, blanca y reluciente, que sube a pantalla con un reflejo de sol barriendo su cara | «Era blanca.» (2) | universal |

## Matices de las fuentes
- 01 · tamaño de hoy: 14.000 km (AGU y EarthSky, estudio de 2024) frente a 16.500 km (JPL, Hubble 2014; ya ha seguido encogiendo) → «unos catorce mil». La Tierra mide ≈12.700 km: «cabe una, y casi justa» (NASA/Juno: «poco más de una Tierra»).
- 01 · en 1879: 39.000 km (AGU, EarthSky) y «hasta 41.000 km a finales del siglo XIX» (JPL) → «unos cuarenta mil kilómetros de largo». «Cabían tres Tierras»: NASA/Juno.
- 01 · edad: la mancha actual se sigue desde 1831 (AGU, EarthSky, NASA/Juno) y «al menos 190 años» (AGU). La «mancha permanente» que vio Cassini en 1665 puede ser otra tormenta (estudio de 2024): por eso no se dice «desde hace siglos» ni se nombra a Cassini.
- 01 · vientos: 450 km/h (AGU, EarthSky) frente a 680 km/h en los bordes (Space.com) → «más de cuatrocientos».
- 01 · por qué dura tanto: solo The Conversation lo dice explícito (en la Tierra la tierra firme frena los huracanes por rozamiento; sin ella las tormentas de Júpiter duran más), y añade que la longevidad no se entiende del todo. Que Júpiter no tiene suelo firme es un dato básico; la locución lo da como explicación sencilla («allí nada la frena») y cierra con «nadie sabe todavía por qué encoge» (JPL: causa sin explicar).
- 01 · el astrónomo es genérico (no es ningún astrónomo real).
- 02 · latidos: 2 lpm mínimo y 4–8 de media en lo más hondo (Smithsonian, Live Science); 37 lpm máximo al subir (Smithsonian, EurekAlert/PNAS, The Scientist; Live Science da 25–37). «Casi al límite»: Live Science y EurekAlert («cerca de su máximo»). Que por eso «quizá» no haya un animal más grande es la hipótesis de los autores (Live Science) → «quizá».
- 02 · corazón de ≈180 kg (≈400 libras): Live Science y NOAA. «Como tres personas juntas» es una comparación nuestra (≈60 kg por persona). Lo de «del tamaño de un carrito de golf» (solo Live Science) no se usa.
- 02 · el sensor: ventosas con electrodos detrás de la aleta izquierda (The Scientist) → «junto a la aleta»; pértiga de 20 pies ≈ 6 m (Smithsonian, The Scientist); 8,5 horas (Smithsonian, EurekAlert); lancha neumática (The Scientist). El equipo lo dirigía Jeremy Goldbogen (Stanford); las personas del vídeo son genéricas.
- 02 · «el animal más grande del mundo»: título del propio estudio en PNAS («the world's largest animal»).
- 03 · altura: 146,6 m (Wikipedia), 146 m (Smarthistory), 481 pies (NatGeo, Mental Floss) → «unos ciento cuarenta y seis metros». «Cincuenta pisos» es una comparación nuestra (≈3 m por piso). Hoy, 138,5 m (Wikipedia) y ≈25 pies menos (Mental Floss) → «unos ocho metros más bajo».
- 03 · «casi cuatro mil años»: la superó la aguja de la antigua catedral de San Pablo de Londres en 1221 (Wikipedia, Smarthistory) o la catedral de Lincoln en 1311 (Mental Floss). Las dos son catedrales medievales de Inglaterra → «hasta las catedrales de la Edad Media, en Inglaterra», sin nombre ni año. Desde ≈2560 a. C. son ≈3.800 años (rótulo «≈3.800 AÑOS»).
- 03 · fecha: ≈2600 a. C. (Wikipedia), ≈2550 a. C. (NatGeo), 2589–2566 a. C. (NMS) → «hace unos cuatro mil quinientos años».
- 03 · Tura: «a unos 15 km» (NMS) y «unas 8 millas», ≈13 km (NatGeo) → «a unos quince kilómetros»; «al otro lado del Nilo» (Wikipedia: llevada en barco cruzando el Nilo).
- 03 · «pulida hasta relucir al sol»: NMS, Live Science y Smarthistory. Bloques: ≈2,3 millones (Wikipedia, Britannica, Mental Floss), ≈2,5 millones (NatGeo) → «más de dos millones».
- 03 · el revestimiento: reutilizado en otras obras (NMS, Mental Floss), llevado a El Cairo (Wikipedia, 1356); Live Science lo da arrancado a lo largo de siglos y suelto en parte por el terremoto de 1303 → «con los siglos, la fueron arrancando para levantar otros edificios» (sin fecha ni nombres). Piezas que quedan en la base: NMS. La ciudad del vídeo es una ciudad medieval genérica de cúpulas y alminares.
- 03 · Keops: busto genérico con nemes (no es un retrato). El piramidión dorado es una reconstrucción habitual (Live Science y Smarthistory hablan de un remate de electrum u oro), no se nombra en la locución.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 96/100, 02 91/100, 03 96/100; ningún ❌ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Avisos que quedan:
- «Pocos fondos distintos» (01: 5, 02: 4, 03: 3): son temas de un solo sitio (Júpiter, el mar, el desierto de Guiza); se alternan con insertos (estudio antiguo, costa desde arriba, ciudad de noche, laboratorio, fondo neón, Nilo, atardecer) y cada plano cambia de encuadre, sujeto y acción.
- 02 · «ritmo poco variado» (0,44 frente a 0,45): depende de los tiempos provisionales; con la voz real los cortes se recolocan. Si sigue, añadir un micro plano más o quitar un golpe.
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-09-banco-a/generadores/bloques.json 1 lotes/2026-12-09-banco-a --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-a/generadores/bloques.json 2 lotes/2026-12-09-banco-a --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-a/generadores/bloques.json 3 lotes/2026-12-09-banco-a --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1209a`.
2. **Montaje con la voz** (desde `lotes/2026-12-09-banco-a/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo o alargar el plano. La primera vez genera todo el arte anterior (≈500 piezas) en `$DIR/0N/_svg_lote`; después solo las piezas nuevas.
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02 y 03).
4. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-09-banco-a-01-gran-mancha-roja_v1.mp4 --md lotes/2026-12-09-banco-a/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-09-banco-a-02-corazon-ballena-azul_v1.mp4 --md lotes/2026-12-09-banco-a/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-09-banco-a-03-piramide-blanca_v1.mp4 --md lotes/2026-12-09-banco-a/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "AQUÍ CABE LA TIERRA" --clave "TIERRA" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "2 LATIDOS POR MINUTO" --clave "2 LATIDOS" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "ERA BLANCA" --clave "BLANCA" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de contraste si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.

## Con voz (2026-12-28, Agente 20:00 (Jorge))
Banco #13–15 → lote del turno **2026-12-27-tarde** (ver `lotes/2026-12-27-tarde/estado.md`). Estado: **en revisión** en https://claude.ai/code/session_019BG1dH7kZ1LJMRTt4VtvdP. `calidad-0N.md` = versión con voz (87, 79, 66; sin ❌).
