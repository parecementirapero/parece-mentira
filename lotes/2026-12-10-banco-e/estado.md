# Lote 2026-12-10-banco-e — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos). Hecho el 2026-12-10 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **100, 100 y 100/100, sin ❌ ni ⚠** (solo un ℹ en el 01, abajo). Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | El Sol, la esfera natural más redonda medida (≈10 km de diferencia en 1,4 millones) | 142 (≈50 s) | 783 | 36 | 100/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | El corazón de la gamba (camarón) está en la cabeza | 139 (≈49 s) | 762 | 37 | 100/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | El «OK» nació de una broma de periódico (Boston, 1839) | 131 (≈46 s) | 818 | 38 | 100/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.363 caracteres de ElevenLabs (783 + 762 + 818). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables. Los tres estaban en `IDEAS.md` → «Reservados para los bancos 2026-12-10-a … q» (línea «e»), ninguno en «Usados».

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo).
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1210e.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo): satélite solar genérico (`sdo`), observatorio de cumbre, pelo al microscopio, fondo `bg_cumbre_noche`; gamba viva en 2 fotogramas (`gamba_a`/`gamba_b`), gamba en rayos X con órganos (`gamba_rx`; posiciones en `ORG`), gamba doblando la cola (`gamba_coletazo`), gamba cocida entera y partida en cabeza y cola del mismo lienzo (`cabeza_cocida`/`cola_cocida`, también vivas), corazón de gamba con ostiolos, estómago abierto con el molinillo en 2 fotogramas (`molinillo_a`/`_b`), plato; tipos de imprenta O y K, prensa de mano en 2 fotogramas (`imprenta_a`/`_b`), periódico de 1839 inventado (sin cabecera ni nombre), pluma y tintero, pancarta «OK», guirnalda de banderines lisos, fondo `bg_imprenta`; personas genéricas (`_pj`, de frente sin `largo`): tres periodistas jóvenes (`per1/2/3`: bustos que ríen, de pie y vitoreando) y un candidato de 1840 (`cand_saluda`, `cand_cara`, `cand_triste`, genérico: no es un retrato). Reutiliza por ruta piezas de los bancos del 2026-12-09: `sol_grande` (b), `sol_disco` (f), `mapa_eeuu` (g), `quinque` (k) y los fondos `bg_nucleo_sol` (b), `bg_espacio_hondo` (e), `bg_oceano` (a), `bg_rocas_marea` (j), `bg_calle_1839` y `bg_patio_1839` (k), `bg_laboratorio` (l) y `bg_cuerpo` (m). `comun_1210e.py` = `comun_1209l` (con el `flip` corregido, cambio en seco sin fundido) + `SUELO` de `bg_cumbre_noche` (1400), `bg_imprenta` (1460), `bg_calle_1839` (1420), `bg_patio_1839` (1400) y `bg_rocas_marea` (1420).
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 36–38 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: micro planos que duraban casi 3 s, flechas que no se veían en la Tierra, rótulos «CABEZA»/«PECHO» que se pisaban, calendario cortado por el borde, pelo demasiado fino, fondo de neuronas fuera de tema, tipos O y K del fotograma 0 tapados por el gancho, rótulos fuera de y ≤ 1250, efectos que saturaban en el plano de los «OK», más fondos distintos).
- [x] `motor.calidad` provisional sin ❌ ni ⚠ (`calidad-0N-provisional.md`); `construir` sin ⚠ de lectura en los tres.
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 142, 139 y 131 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 02: «pocos datos concretos detectados (4 entre cifras y nombres propios)»: es informativo (ℹ); el vídeo es una cadena de órganos (cerebro, branquias, corazón, estómago, dientes, riñón, antenas, músculo), con una imagen distinta en cada frase, aunque casi no lleva cifras.
- Ningún otro aviso (la afirmación sorprendente se dice antes del segundo 3,5 en los tres y no hay frases de más de 22 palabras).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-10)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (el Sol enorme que sube girando y una circunferencia perfecta que encaja · una gamba enorme nadando con una luz roja que late en la cabeza · los tipos de imprenta O y K que caen de golpe) y primeras frases de 4 palabras.
- **[firme] guiones cortos (130–145)**: 131–142 palabras (≈46–50 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada de expresiones solo de España; en el 02 se dice «gamba» y «camarón» («O del camarón, como tú lo llames»), y el título usa 🦐 y «camarón» en las etiquetas; cifras grandes en pantalla con su número.
- **[tendencia] Espacio gana** (2.612 vistas medias, 76,2 % visto): el 01 es de Espacio. 02 Ciencia (67,1 % se queda), 03 Histórico (tema pedido para el banco).
- Estructuras distintas: 01 **comparación** (la que más sigue a los 3 s, 125,6 %: el Sol frente a la Tierra y a una pelota), 02 **cadena de datos** (órgano tras órgano; 123,1 % a los 3 s), 03 **reconstrucción** (gana en «se quedan», 68,2 %, y en % visto).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de reto en el 03** («Adivina qué significa OK.», 4 palabras, y la O y la K caen enormes en el fotograma 0). Hasta hoy «reto» solo tiene 1 vídeo (52,0 % se queda, 61,1 % visto, 1.212 vistas): es una pista, no una conclusión. La hipótesis es que el reto funciona si es corto, sobre algo que todo el mundo usa a diario y con la respuesta a la vista (las dos letras), y que además invita a ver hasta el final para «comprobar» y a comentar (el cierre devuelve el reto: «¿Lo habías adivinado?»). Lo demás como los que mejor van (Histórico con reconstrucción, 131 palabras). Se espera > 60 % «se quedaron viendo» y más comentarios que la media.
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | El Sol enorme que sube girando, con el halo que respira; una circunferencia perfecta se dibuja y le encaja justa | «Nada es tan redondo.» (4) | universal |
| 02 | Una gamba enorme nadando (patas y antenas que se mueven) con una luz roja que late dentro de la cabeza y una flecha que la señala | «Su corazón está aquí.» (4) | universal |
| 03 | Dos tipos de imprenta enormes, la O y la K, que caen de golpe y levantan una onda | «Adivina qué significa OK.» (4) | universal |

## Matices de las fuentes
- 01 · «la más redonda»: «el objeto natural más redondo medido con precisión» (National Geographic) y «el objeto natural más redondo conocido» (Smithsonian). Hay cosas más redondas que no son «bolas naturales» medidas así (electrones, esferas de vidrio pulidas a mano: Smithsonian) → «Ninguna bola natural medida le gana».
- 01 · diámetro: 1,4 millones de km (Smithsonian, Physics Today) → «un millón cuatrocientos mil kilómetros».
- 01 · la diferencia: 10 km entre el diámetro del ecuador y el de polo a polo (Smithsonian); Physics Today da 7,2 milisegundos de arco ≈ 5 km de diferencia entre radios (≈ 10 km en diámetro) → «unos diez kilómetros».
- 01 · «más fina que un pelo»: Universidad de Hawái (17 millonésimas de metro con un Sol de un metro, «mucho menos que un pelo») y National Geographic (17 micras, menos que un pelo fino). Ojo: 17 micras por metro equivaldrían a ≈ 24 km a escala real, más que los 10 km de Smithsonian (≈ 7 micras por metro); con cualquiera de las dos cifras la diferencia es más fina que un pelo (50–100 micras), que es lo único que dice la locución.
- 01 · giro: una vuelta cada ≈ 25 días en el ecuador (National Geographic) y 24,5 días (Physics Today); la Universidad de Hawái da ≈ 28 días (sin decir dónde) → «en el ecuador da una vuelta cada veinticinco días».
- 01 · la Tierra: el radio polar es 21 km más corto (Physics Today) → ≈ 43 km menos de polo a polo que por el ecuador → «unos cuarenta kilómetros menos». En el vídeo el achatamiento de la Tierra está exagerado y lo dice el rótulo «(EXAGERADO)».
- 01 · quién y con qué: equipo dirigido por Jeffrey Kuhn, del Instituto de Astronomía de la Universidad de Hawái (con Stanford y una universidad de Brasil), con el instrumento HMI del satélite SDO de la NASA, publicado en Science en agosto de 2012 (Universidad de Hawái, Smithsonian, National Geographic). Las personas y el observatorio del vídeo son genéricos; el satélite está dibujado a nuestra manera (sin logos).
- 01 · «más redondo de lo que dicen los cálculos, y nadie sabe bien por qué»: «demasiado pequeño para su rotación» y quizá influyan el magnetismo o la turbulencia (Universidad de Hawái), «más redondo que lo que predice cualquier modelo» y «no entendemos la turbulencia de las capas externas» (National Geographic), tres desviaciones por debajo de lo predicho (Physics Today).
- 02 · «en la cabeza»: técnicamente es el **cefalotórax** (cabeza y tórax soldados, bajo el caparazón: Britannica). La locución lo aclara («en lo que llamamos cabeza: en realidad es cabeza y pecho soldados en una sola pieza»). American Shrimp Processors lo da como «en la cabeza».
- 02 · el corazón «justo detrás»: «detrás en el caparazón, sobre el intestino» (Britannica) y «en el techo de la parte de atrás del tórax» (Lander). El corazón de verdad es pálido, casi incoloro (Lander): en el vídeo se pinta rojo para que se vea (rayos X con colores inventados).
- 02 · cerebro entre los ojos (entre los pedúnculos oculares: Lander); branquias bajo el caparazón (Britannica, Lander); estómago con molinillo gástrico de dientes (Lander en un camarón peneido; Britannica «gastric mill»; Scientific Reports en un cangrejo de río: dientes medial y laterales que cortan y trituran) → «Dientes. Un molinillo de piezas duras».
- 02 · «lo que hace de riñón»: la glándula antenal o glándula verde, órgano excretor que se abre en la base de las antenas (Britannica; Lander la sitúa en el suelo de la cabeza) → «expulsa los desechos por la base de las antenas».
- 02 · la cola: grandes músculos del abdomen que doblan la cola y lanzan al animal hacia atrás (Wikipedia, reacción de escape caridoide; Scientific Reports 2023 la estudia en la quisquilla *Crangon crangon*) → «sobre todo músculo, para escapar hacia atrás de un coletazo». Por la cola pasa también el intestino (la «vena»): no se dice.
- 02 · «gamba» en España y «camarón» en casi toda Latinoamérica; en España «camarón» es otra especie pequeña, pero los dos son decápodos con la misma anatomía.
- 03 · fecha y periódico: Boston Morning Post, 23 de marzo de 1839 (HISTORY); Merriam-Webster y NPR: 1839, periódico de Boston. No se nombra el periódico en la locución («un periódico de Boston») y en el vídeo el periódico es inventado, sin cabecera.
- 03 · la moda: abreviaturas de palabras mal escritas a propósito, como O.W. («oll wright») o K.G. («know go») (Merriam-Webster, HISTORY). HISTORY dice que la moda era de «jóvenes cultos» y que el autor fue seguramente el director del periódico, Charles Gordon Greene; Merriam-Webster habla de «una pulla de un director de periódico a otro» → «Entre los periodistas jóvenes se puso de moda» es una simplificación razonable (la moda corría en la prensa de Boston).
- 03 · «una burla contra otro periódico»: contra un periódico de Providence (HISTORY); «de un director a otro» (Merriam-Webster).
- 03 · «la moda pasó enseguida»: las demás abreviaturas desaparecieron y el OK «podría haber caído en el olvido» sin las elecciones de 1840 (Merriam-Webster, HISTORY).
- 03 · 1840: Van Buren, presidente desde 1837, buscaba la reelección; le llamaban «Old Kinderhook» por su pueblo natal de Nueva York, y sus seguidores montaron «O.K. Clubs» (HISTORY, NPR, Merriam-Webster). Perdió con William Henry Harrison (HISTORY, NPR). El presidente del vídeo es un hombre genérico de 1840 (no es un retrato).
- 03 · «se entiende en medio mundo»: NPR (se ha extendido «hasta los confines de la Tierra»); es una afirmación general, no una cifra.
- 03 · el móvil del plano «lo dices a diario» es de la biblioteca (pantalla genérica, sin marcas).

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 100/100, 02 100/100, 03 100/100; ningún ❌ ni ⚠ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Queda:
- 01 · ℹ «(EXAGERADO)» llega a y = 1269 (franja de anuncios, visible en el feed). Es una aclaración pequeña, no un dato: se deja así.
Con la voz real hay que volver a mirar la hoja (los micro planos y los golpes se recolocan solos) y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-10-banco-e/generadores/bloques.json 1 lotes/2026-12-10-banco-e --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-e/generadores/bloques.json 2 lotes/2026-12-10-banco-e --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-e/generadores/bloques.json 3 lotes/2026-12-10-banco-e --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1210e`.
2. **Montaje con la voz** (desde `lotes/2026-12-10-banco-e/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo o alargar el plano. La primera vez genera todo el arte anterior (≈500 piezas) y las piezas cargadas de los bancos del 2026-12-09 en `$DIR/0N/_svg_lote`; después solo las piezas nuevas.
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02 y 03).
4. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-10-banco-e-01-sol-redondo_v1.mp4 --md lotes/2026-12-10-banco-e/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-10-banco-e-02-corazon-gamba_v1.mp4 --md lotes/2026-12-10-banco-e/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-10-banco-e-03-ok-1839_v1.mp4 --md lotes/2026-12-10-banco-e/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "NADA ES TAN REDONDO" --clave "REDONDO" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "SU CORAZÓN ESTÁ AQUÍ" --clave "CORAZÓN" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "¿QUÉ SIGNIFICA OK?" --clave "OK" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de reto si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
