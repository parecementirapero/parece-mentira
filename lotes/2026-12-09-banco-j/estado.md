# Lote 2026-12-09-banco-j — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos). Hecho el 2026-12-09 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **96, 96 y 96/100, sin ❌** (⚠ justificados abajo). Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | En Titán llueve metano (lagos y mares de metano) | 144 (≈51 s) | 802 | 40 | 96/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | El caracol tiene miles de dientes (rádula; dientes de lapa) | 139 (≈49 s) | 778 | 34 | 96/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | El sonido Bloop (parecía un monstruo, era hielo) | 133 (≈47 s) | 824 | 37 | 96/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.400 caracteres de ElevenLabs (802 + 778 + 824). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables.

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Los tres venían de `IDEAS.md` → «Reservados para los bancos 2026-12-09-d … m» (línea «j»); ninguno está en «Usados».
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1209j.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo; la ballena azul de perfil se dibuja con la función de `ilus_1209a`, cargada por ruta): Titán con su neblina, Saturno con anillos, nube y gota de metano, cortina de lluvia, sonda Huygens con paracaídas y posada, nave Cassini, guijarros de hielo, mar Kraken desde arriba, silueta del mar Caspio, fogón con llama azul, molécula de metano, flotador; caracol de jardín (2 fotogramas), rádula (cinta y vista al microscopio), hoja entera y raspada, lima, lapa, diente de lapa, fibras del mineral, mineral de hierro, telaraña, microscopio, científica (`p_de_pie`, de frente, `_pj` sin `largo`); hidrófono, iceberg entero y partido en dos mitades, calamar gigante, criatura imaginada de las profundidades (dibujo propio, sin parecido con monstruos conocidos), volcán submarino, mapa del Pacífico sur, oceanógrafa con cascos (`busto` de frente); fondos `bg_titan_lago`, `bg_titan_aire`, `bg_jardin`, `bg_rocas_marea`, `bg_abismo`, `bg_antartida`. `comun_1209j.py` = `comun_1209a` + `SUELO` de `bg_titan_lago` (1500), `bg_jardin` (1450), `bg_rocas_marea` (1420) y `bg_antartida` (1180, línea del agua).
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 34–40 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: la gota del gancho no se veía (opacidad), cauces de Titán que parecían árboles → ríos serpenteantes vistos desde arriba, caracol transparente al alternar fotogramas → cambio seco (`alterna`), criatura del 03 invisible sobre el fondo oscuro → silueta con borde de luz y manchas luminosas y más pequeña para que el ojo entre en cuadro, rótulos dentro de y ≤ 1250 y fuera de la franja del subtítulo, planos fusionados para tener planos largos y ritmo variado, «la Tierra» con su plano).
- [x] `motor.calidad` provisional sin ❌ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitarlos de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 144, 139 y 133 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- Ningún otro aviso (afirmación antes del segundo 4,2, tramos sin pregunta ni dato y frases largas arreglados en el guion).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-09)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (la gota de metano que cae al lago · el caracol que raspa una hoja · la criatura de las profundidades que avanza con el ojo brillando) y primeras frases de 3, 4 y 3 palabras.
- **[firme] guiones cortos (130–145)**: 133–144 palabras (≈47–51 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada de expresiones solo de España; cifras grandes en pantalla con su número; «Estados Unidos», «Inglaterra», «mar Caspio» como referencias que se entienden a los dos lados.
- **[tendencia] Espacio gana** (2.630 vistas medias, 75 % visto): el 01 es de Espacio. 02 Ciencia (67,1 % se queda), 03 Misterio (tema pedido para el banco).
- Estructuras distintas: 01 **comparación** (gana en % visto, 72,3 %: Titán frente a la Tierra, el Kraken frente al Caspio), 02 **experimento** (68,1 % se queda: la prueba de 2015 de los dientes de lapa), 03 **misterio por pistas** (64,5 % se queda: el sonido, las hipótesis y la respuesta).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de contraste en el 03** («Parecía un monstruo. Era hielo.», 3 + 2 palabras). Hasta hoy «contraste» va flojo en «se quedan» (59,6 %, 6 vídeos) pero bien en vistas (2.739, 7); la hipótesis (como en banco-a) es que fallaba por ganchos largos y sin imagen literal. Aquí las dos frases son muy cortas y la primera se ve literal en el fotograma 0 (la criatura); la segunda cae en un corte seco al iceberg que se parte en el segundo ≈1,7. Se espera > 65 % «se quedaron viendo». Si banco-a 03 y este salen a la vez, conviene separarlos en el calendario para poder atribuir el resultado.
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Una gota de metano enorme que cae y salpica en un lago negro bajo lluvia naranja | «Aquí llueve metano.» (3) | universal |
| 02 | Un caracol enorme que avanza y raspa una hoja con la rádula | «Tiene miles de dientes.» (4) | universal |
| 03 | Una criatura enorme de las profundidades que avanza con el ojo brillando y lanza ondas de sonido | «Parecía un monstruo.» (3) | universal |

## Matices de las fuentes
- 01 · «único lugar conocido, aparte de la Tierra, con líquido en la superficie»: NASA Science y The Planetary Society, literal. NASA (10 años de Huygens) lo dice como «el único otro lugar con un ciclo de líquidos parecido al de la Tierra».
- 01 · temperatura: −179 °C (NASA, Planetary Society) → «unos ciento ochenta grados bajo cero» (rótulo «−180 °C»). Que el metano en la Tierra es un gas (gas natural) es un dato básico; que allí es líquido por el frío lo dicen NASA y Planetary Society. Los mares llevan también etano (NASA): la locución dice solo «metano», que es lo principal (Wikipedia: Kraken sobre todo metano).
- 01 · Huygens: se posó el 14-01-2005 (NASA); «más de dos horas» de descenso (NASA) y 2 h 28 min (ESA). Cauces: «canales oscuros, redes de drenaje» (NASA) y «erosión por líquidos, lecho seco» (ESA). Guijarros de hielo de agua (ESA, NASA); «redondeados» (NASA: crecidas que los redondearon) → «como las de un río».
- 01 · Kraken Mare: 400.000 km² (Space.com, 2014) y ≈500.000 km² (Wikipedia) → «más de cuatrocientos mil kilómetros cuadrados»; el mar Caspio mide ≈371.000 km², así que las dos cifras son mayores (Wikipedia lo dice explícito). Cornell (2020) lo compara con los cinco Grandes Lagos juntos: no se usa. No se nombra «Kraken» en la locución. «Lo encontró el radar de Cassini»: Cassini lo descubrió en 2006 (Wikipedia) y el radar lo cartografió y midió su profundidad (Space.com).
- 01 · lo de que las gotas de Titán caen despacio, como copos (Astronomy, 2015), solo tenía una fuente: no se usa.
- 02 · número de dientes: «entre 1.000 y 12.000» (BBC Science Focus) y «más de 100.000 en algunas especies» (Wikipedia) → «entre mil y doce mil, y algunas muchos más»; NPR da ≈2.640 en un caracol concreto. «Miles» queda cubierto por las tres.
- 02 · recambio: filas nuevas que se forman detrás y avanzan (NPR, Wikipedia); «cinta transportadora» es nuestra comparación. Raspa «como una lima» (BBC Science Focus, Wikipedia: «rasping»).
- 02 · lapa: material natural/biológico más resistente conocido, más que la seda de araña (ScienceDaily/Portsmouth, NatGeo, Smithsonian); goethita = mineral con hierro (Smithsonian, NatGeo, ScienceDaily); raspa algas de las rocas (ScienceDaily, NatGeo). «Menos de un milímetro»: solo ScienceDaily («algo menos de un milímetro»), se deja por ser una medida de tamaño y no el dato central. Estudio de la Universidad de Portsmouth publicado en 2015 → «en dos mil quince, en Inglaterra». El kevlar (marca) no se nombra. La científica del vídeo es genérica.
- 03 · distancia: «más de 5.000 km» (Wikipedia para el Bloop; NOAA PMEL para estos terremotos de hielo) y «sensores a más de 3.000 millas» (Popular Science, ≈4.800 km); NOAA Ocean Service: hidrófonos a más de 2.000 millas entre sí → «se oyó a más de cinco mil kilómetros».
- 03 · ballena azul: Popular Science (su canto llega a ≈1.000 millas; el Bloop, más de tres veces más lejos) y Wikipedia (mucho más fuerte que cualquier ballena). No se dice «el animal más ruidoso» (el cachalote también se cita como tal).
- 03 · duración ≈1 minuto: Popular Science y Wikipedia. Hipótesis: calamar gigante (Popular Science, NOAA Ocean Service), animal mayor que cualquier ballena (Wikipedia), «criaturas desconocidas» (NOAA). Los hidrófonos estaban para volcanes y terremotos submarinos (NOAA Ocean Service).
- 03 · cuándo se resolvió: NOAA Ocean Service da 2005 (hidrófonos más cerca de la Antártida) y Wikipedia 2012 → «años después», sin año. Que eran icebergs que se rajan y rompen (terremoto de hielo): las cuatro fuentes. El origen exacto (qué iceberg) no se conoce: «un pedazo de hielo rompiéndose».
- 03 · «micrófonos submarinos de Estados Unidos» = hidrófonos de la NOAA (agencia de EE. UU.); la investigadora del vídeo es genérica. La criatura imaginada es un dibujo propio, sin parecido con ningún monstruo de cine o libro.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 96/100, 02 96/100, 03 96/100; ningún ❌ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Avisos que quedan:
- «Pocos fondos distintos» (5 en los tres): son temas de un solo sitio (Titán, el jardín y la costa, el fondo del mar); se alternan con insertos (espacio, cocina, taller, laboratorio, fondo neón, la Tierra desde arriba, Antártida) y cada plano cambia de encuadre, sujeto y acción.
- 03 · ℹ «el mismo fondo 15 s seguidos» (el fondo del mar entre la ballena, el calamar, la sombra y los volcanes): cada plano tiene un sujeto distinto; con la voz real los cortes se recolocan.
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-09-banco-j/generadores/bloques.json 1 lotes/2026-12-09-banco-j --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-j/generadores/bloques.json 2 lotes/2026-12-09-banco-j --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-j/generadores/bloques.json 3 lotes/2026-12-09-banco-j --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1209j`.
2. **Montaje con la voz** (desde `lotes/2026-12-09-banco-j/generadores/` del repo):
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
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-09-banco-j-01-lluvia-metano-titan_v1.mp4 --md lotes/2026-12-09-banco-j/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-09-banco-j-02-dientes-caracol_v1.mp4 --md lotes/2026-12-09-banco-j/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-09-banco-j-03-sonido-bloop_v1.mp4 --md lotes/2026-12-09-banco-j/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "AQUÍ LLUEVE METANO" --clave "METANO" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "MILES DE DIENTES" --clave "DIENTES" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "PARECÍA UN MONSTRUO" --clave "MONSTRUO" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de contraste si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
