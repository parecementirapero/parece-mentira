# Lote 2026-12-09-banco-h — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos). Hecho el 2026-12-09 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador). Temas reservados en `lotes/IDEAS.md` para el banco h._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **96, 96 y 96/100, sin ❌** (el único ⚠ es «pocos fondos distintos», justificado abajo; ninguno de lectura). Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | La basura que dejamos en la Luna (96 bolsas, 3 coches, 6 banderas, 2 pelotas de golf, la foto de Duke) | 142 (≈50 s) | 828 | 36 | 96/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | La tortuga del río Fitzroy, que respira por la cloaca | 134 (≈48 s) | 753 | 35 | 96/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | La señal Wow! (1977) — **experimento: gancho POV** | 140 (≈50 s) | 848 | 39 | 96/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.430 caracteres de ElevenLabs (828 + 753 + 848). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables.

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Ninguno está en `IDEAS.md` → «Usados» (las misiones Apolo salen en otros temas usados, pero con otro dato: la Luna que suena como campana, las estrellas en las fotos, las huellas, el ordenador del Apolo 11).
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1209h.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo): bolsas blancas de residuos (2 y montón), coche lunar genérico, bandera lisa descolorida (sin dibujo, sin bandera real), pelota y palo de golf, roca lunar, foto familiar en funda (fondo de jardín + cuatro personas genéricas con `p_de_pie`, de frente y sin `largo`) y su dorso manuscrito (garabatos ilegibles), fondo `bg_luna_tierra`; tortuga de río de perfil (2 fotogramas, marrón y gris), tortuga en sección con la cloaca y las dos bolsas, interior con papilas, mapa de Australia (silueta sin texto), presa, cara que aguanta la respiración (`busto`), fondos `bg_rio_fondo` y `bg_rio_orilla`; radiotelescopio genérico de reflector plano y pared curva, papel continuo de impresora (dibujo propio, columna «6EQUJ5»), «Wow!» manuscrito con trazos, impresora de los setenta sin marcas, estrellas de Sagitario (sin nombres), nube de hidrógeno (apagada y encendida), estrella muerta con haces, antena parabólica, monitor con ruido y con pico, átomo de hidrógeno, astrónomo genérico (`busto` sorpresa y concentrado, `p_mira_arriba`), fondo `bg_campo_noche`. `comun_1209h.py` = `comun_1209a` + `SUELO` de los fondos nuevos.
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 35–39 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: bolsa cortada por el borde, palo de golf lejos de las manos, etapa de ascenso pequeña, círculos de las bolsas de la tortuga mal puestos, zoom < 1 en «vulnerable», presa demasiado baja, tortuga gris tapada por el rótulo, cara del astrónomo tapada por el papel, franja oscura bajo el subtítulo en los planos claros de la sala, F0 del 03 con la impresora y el óvalo dibujándose desde 0,1 s, radiotelescopio más grande, rótulos acortados para que se lean).
- [x] `motor.calidad` provisional sin ❌ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 142, 134 y 140 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 02: «ℹ pocos datos concretos (8)»: el detector solo cuenta cifras y nombres propios; el guion tiene además cloaca, bolsas, papilas, branquias, presas y barro, todos con su imagen.
- 03: `motor.guion` cuenta «POV:» como gancho de 1 palabra (corta en los dos puntos); el subtítulo de gancho y `motor.calidad` toman la frase entera, «POV: recibes esta señal.» (4 palabras).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-09)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (la bolsa blanca que cae y levanta polvo · la tortuga enorme que cruza nadando con el agua entrando por la cola · el papel que sale de la impresora mientras un óvalo rojo rodea la señal) y primeras frases de 5, 4 y 4 palabras.
- **[firme] guiones cortos (130–145)**: 134–142 palabras (≈48–50 s; [tendencia] 40–50 s).
- **[firme] Latinoamérica 75 %**: nada de expresiones solo de España (se evitó «aparcados»: «siguen donde los dejaron»; «coches lunares», «campos de fútbol» y «estrella muerta» se entienden a los dos lados); cifras grandes en pantalla con su número.
- **[tendencia] Espacio gana** (2.630 vistas medias, 75 % visto): el 01 es de Espacio. 02 Ciencia (67,1 % se queda), 03 Misterio (poco medido: 2 vídeos).
- Estructuras distintas: 01 **reconstrucción** (gana en vistas y «se quedan», 68,2 %: qué dejaron y por qué), 02 **experimento** (68,1 % se queda: el estudio en el río y lo que midió), 03 **misterio por pistas** (fecha, lugar, señal, pistas de origen, hipótesis).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho POV en el 03** («POV: recibes esta señal.», 4 palabras). Es el único formato del análisis de Reels virales (AGENTE §3) que el canal aún no ha probado (no aparece en la tabla de ganchos). Lo demás como los que mejor van (≈140 palabras, un objeto en acción en el fotograma 0 que se entiende sin leer: el papel con el óvalo rojo). Se espera > 65 % «se quedaron viendo»; si pasa del 66 % del gancho de dato, repetir POV en otro tema. Etiquetado `gancho: pov` y `experimento` en `metadatos.json`.
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Una bolsa blanca enorme que cae sobre la Luna, rebota y levanta polvo, con la Tierra al fondo | «En la Luna hay basura.» (5) | universal |
| 02 | Una tortuga enorme que cruza nadando, con flechas de agua que le entran por la cola | «Respira por la cola.» (4) | universal |
| 03 | El papel de impresora que sube hacia la cámara mientras un óvalo rojo se dibuja alrededor de «6EQUJ5» y salta un «Wow!» | «POV: recibes esta señal.» (4) | nicho |

## Matices de las fuentes
- 01 · bolsas: 96 (RMG, History.com); «casi 100 paquetes» (Britannica) → «noventa y seis bolsas con los residuos de los astronautas» (sin detallar el contenido: tono curioso, no escatológico).
- 01 · por qué las dejaron: el peso era crítico para despegar y traer rocas (History.com, cita de William Barry, historiador de la NASA; Space.com) → «cada kilo contaba: lo que dejaban en el suelo era sitio para traer rocas lunares a casa».
- 01 · pelotas de golf: **dos** (RMG, History.com, Britannica); Space.com dice tres → se usa «dos». El palo: cabeza de hierro llevada a escondidas y montada en una herramienta (RMG) → «un palo escondido en la nave»; el dibujo muestra un palo sencillo y un astronauta genérico (no se nombra a Shepard).
- 01 · coches lunares: uno en cada misión 15, 16 y 17 (NASA) y siguen allí (Wikipedia, «these three LRVs remain on the Moon»; NASA ALSJ con el sitio donde quedó aparcado cada uno). El coche del vídeo es genérico.
- 01 · banderas: seis (Britannica). Que hoy estén blanqueadas no se dice; la bandera del vídeo es lisa, sin dibujo (ARTE.md: sin banderas reales).
- 01 · la foto: Charles Duke, Apolo 16, 1972; foto de su familia en funda de plástico (Space.com, History.com) con un mensaje detrás «This is the family of astronaut Charlie Duke from planet Earth…» (IFLScience; Fox Weather da el mismo inicio). Traducción libre en la locución. «Seguramente ya está blanca»: RMG dice que probablemente la ha blanqueado la radiación solar; Britannica, que probablemente se ha desvaído → «seguramente». La familia del dibujo es genérica (no es un retrato de la foto real ni de los Duke).
- 01 · total: ≈400.000 libras de las misiones Apolo (RMG, History.com) ≈ 181 t → «unas ciento ochenta toneladas»; incluye etapas de cohete y módulos. Britannica da ≈500.000 libras para todos los objetos humanos (no solo Apolo).
- 01 · doce astronautas entre 1969 y 1972: NASA Science (Moon walkers), RMG.
- 02 · dónde vive: solo en la cuenca del Fitzroy, Queensland (Wikipedia; UQ: cuatro ríos cerca de Rockhampton, todos de esa cuenca) → «solo vive en un río de Australia, el Fitzroy».
- 02 · cómo: bombea agua por la cloaca a dos bursas con papilas, «como pulmones acuáticos» (Live Science); «branquias» en la cloaca (UQ); papilas ramificadas (Wikipedia) → «dos bolsas forradas de diminutas papilas, como branquias». «Respira por la cola. Bueno, casi»: la cloaca está bajo la cola, no es la cola.
- 02 · cuánto oxígeno: «hasta el 70 %» (Wikipedia; Gordos et al. 2004, que lo atribuye a Priest 1997 y Franklin 2000). Live Science cita que podría sacar el 100 % de su energía así (no se usa).
- 02 · tiempo bajo el agua: inmersión máxima media de 623 min (≈10,4 h) en el río frente a 67 min de *Emydura macquarii* (Journal of Zoology); máximas de 7,8–9,7 h y hasta 12 h registradas (Gordos et al. 2004) → «algunas pasaron más de diez horas» y «otra tortuga del mismo río apenas aguantaba una hora». Wikipedia dice «hasta tres semanas» sin buena fuente: no se usa. La UQ (1997) hablaba de 5 h con resultados preliminares.
- 02 · agua que corre: con más corriente sube menos a respirar (Gordos et al. 2004); prefiere agua rápida (Wikipedia); el agua fría ayuda (UQ). Amenazas: presas y sedimentos que afectan a su respiración cloacal (Wikipedia; UQ menciona la preocupación por las presas) → «las presas y el barro le quitan ese oxígeno». Estado: vulnerable (UICN y ley australiana, Wikipedia). La moneda de cinco céntimos de la UQ (tamaño de la cloaca) se quitó por tener una sola fuente.
- 03 · fecha, lugar y duración: 15-08-1977, Big Ear (Universidad Estatal de Ohio), 72 segundos (National Geographic, Wikipedia, EarthSky). Por qué 72 s: el telescopio no giraba y dependía de la rotación de la Tierra (Wikipedia); el resto de fuentes solo da los 72 s → «justo lo que el telescopio podía mirar ese punto mientras la Tierra gira». Smithsonian dice «al menos 72 segundos».
- 03 · tamaño: «tres campos de fútbol» (NASA APOD, Ohio State News; son de fútbol americano, ≈110 m: se dice «campos de fútbol» sin más).
- 03 · Ehman: la vio días después en el papel impreso, la rodeó y escribió «Wow!» (Wikipedia, EarthSky, Smithsonian, NatGeo — esta última dice tinta roja). Astrónomo dibujado genérico (no es un retrato). El papel es un dibujo propio con números al azar y la columna «6EQUJ5», no una copia del original.
- 03 · origen: hacia Sagitario y en 1.420 MHz, la línea del hidrógeno (NatGeo, Wikipedia, EarthSky). «Justo la que se escucha para buscar extraterrestres»: la búsqueda de señales se hace alrededor de esa línea (NatGeo: Project META; Wikipedia). La constelación del vídeo es una tetera dibujada sin nombres.
- 03 · búsquedas: Ehman en los meses siguientes, META 1987 y 1989, VLA 1995–96, Tasmania 1999 (Wikipedia; NatGeo menciona META) → contador «1977 → 1999» y «nunca se repitió» (todas las fuentes).
- 03 · hipótesis: preprint de 2024 (Méndez y su equipo, Laboratorio de Habitabilidad Planetaria): una nube fría de hidrógeno que brilló de golpe, quizá por un estallido de un magnetar (Smithsonian, Scientific American, NatGeo, EarthSky) → «quizá por el estallido de una estrella muerta» (un magnetar es una estrella de neutrones). Sin revisar por pares y discutida (Scientific American, Smithsonian) → «aún no está demostrado». En 2025 el mismo equipo volvió a calcular la señal (más fuerte, >250 Jy, arXiv 2508.10657): no se usa en la locución.
- 03 · Big Ear se desmontó en 1998 y el terreno se vendió para un campo de golf y viviendas (NASA APOD, bigear.org, Ohio State News): no se usa (guion lleno), queda para el comentario fijado o una parte 2.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 96/100, 02 96/100, 03 96/100; ningún ❌ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Aviso que queda:
- «Pocos fondos distintos» (01: 5, 02: 4, 03: 3): son temas de un solo sitio (la Luna, el río, la noche de 1977); se alternan con insertos (Vía Láctea, Luna quemada por el sol, mapa, interior de la bolsa, orilla con eucaliptos, sala de la impresora, cielo) y cada plano cambia de encuadre, sujeto y acción. `mismo_fondo_max_s` 12, 16 y 9 s.
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla). Ojo en el 02: con la voz, comprobar que el plano de la cara que aguanta la respiración (palabra 129) dura lo suficiente para verse; con los tiempos provisionales es corto.

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-09-banco-h/generadores/bloques.json 1 lotes/2026-12-09-banco-h --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-h/generadores/bloques.json 2 lotes/2026-12-09-banco-h --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-h/generadores/bloques.json 3 lotes/2026-12-09-banco-h --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1209h`. Al leer «Wow!» la voz puede decir «uau» o «guau»: escucharlo antes de montar.
2. **Montaje con la voz** (desde `lotes/2026-12-09-banco-h/generadores/` del repo):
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
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-09-banco-h-01-basura-luna_v1.mp4 --md lotes/2026-12-09-banco-h/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-09-banco-h-02-tortuga-cola_v1.mp4 --md lotes/2026-12-09-banco-h/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-09-banco-h-03-senal-wow_v1.mp4 --md lotes/2026-12-09-banco-h/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "BASURA EN LA LUNA" --clave "BASURA" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "RESPIRA POR LA COLA" --clave "COLA" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "LA SEÑAL WOW!" --clave "WOW!" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `gancho=pov` y `experimento=` el del gancho POV si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
