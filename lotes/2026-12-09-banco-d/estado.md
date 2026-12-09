# Lote 2026-12-09-banco-d — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos). Hecho el 2026-12-09 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **96, 95 y 100/100, sin ❌** (⚠ justificados abajo). Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | El hexágono del polo norte de Saturno | 141 (≈50 s) | 762 | 38 | 96/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | El ajolote regenera patas, cola y partes del corazón y del cerebro | 135 (≈48 s) | 737 | 39 | 95/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | El manuscrito Voynich, el libro que nadie sabe leer | 142 (≈50 s) | 850 | 39 | 100/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.350 caracteres de ElevenLabs (762 + 737 + 850). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables. Ninguno está en `IDEAS.md` → «Usados» (Saturno sale en «Saturno flotaría en el agua», con otro dato: densidad; el hexágono no). Estaban en «Reservados» para este lote (`d`).

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo).
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1209d.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo): Saturno desde encima del polo con el hexágono (3 fotogramas + versión dorada), el hexágono de cerca en disco (3 fotogramas + dorado, casa con el fondo `bg_saturno_nubes`), Saturno inclinado con anillos y el hexágono arriba, sonda de los años setenta y sonda grande de los noventa (genéricas, sin logos), tanque giratorio desde arriba y en su mesa; ajolote rosa de perfil (branquias en 2 fotogramas, con y sin la pata delantera), pata suelta con el hombro en el centro para que crezca desde él (normal y a rayos X), ajolote a rayos X (columna, médula, corazón, cerebro), ajolote salvaje oscuro, cara de frente (2 fotogramas), doble hélice de ADN, plano azul del ajolote, interruptor encendido/apagado, trajinera de colores sin letras, acuario, brazo con cicatriz (sobre `brazo_liso`); el libro cerrado, el libro abierto (planta, estrellas, piscinas), tres páginas de cerca y una línea de letra enorme — **letra, plantas, estrellas y piscinas inventadas, no copiadas de páginas reales** —, lupa, tubo de ensayo con la tira de pergamino, máquina de cifrar genérica, candado, bocadillo con letra inventada, gorro de bufón, vitrina, librero genérico de 1912 (`p_de_pie` de frente sin `largo` y `busto`), descifradora y lingüista (`busto`); fondos `bg_saturno_nubes`, `bg_esp_saturno` y `bg_esp_sondas` (`bg_espacio_rico`, sin suelo), `bg_laboratorio`, `bg_xochimilco`, `bg_agua_dulce`, `bg_villa`, `bg_biblioteca`. `comun_1209d.py` = `comun_1209a` + `SUELO` de `bg_laboratorio` (1420), `bg_villa` (1400), `bg_biblioteca` (1450) y `bg_xochimilco` (1120, línea del agua).
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 38–39 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: Saturno sobre el horizonte de la Vía Láctea → cielo sin suelo; sombra del planeta que salía de los anillos; cuadrado del hexágono que se veía al girar → disco que casa con el fondo; branquias de la cara demasiado finas; figuritas tapadas en las piscinas; libro cerrado plano; planta que pisaba el texto; librero vestido de negro; libro gigante junto al librero; poca densidad en 02 y 03 → ambiente de burbujas y motas; más fondos en 01 y 03; rótulos sin tiempo de lectura acortados).
- [x] `motor.calidad` provisional sin ❌ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitar la línea «d» de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 141, 135 y 142 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 02: «Pocos datos concretos detectados (9)» (ℹ): el detector solo cuenta cifras y nombres propios; el guion tiene además 8 partes del cuerpo distintas (pata, huesos, dedos, cola, corazón, médula, cerebro, branquias), cada una con su plano.

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-09)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (el hexágono que gira con el vórtice · la pata que crece en el ajolote · el libro que se abre de golpe con la lupa encima) y primeras frases de 4, 5 y 3 palabras.
- **[firme] guiones cortos (130–145)**: 135–142 palabras (≈48–50 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada de expresiones solo de España; el 02 es de México (Xochimilco), el 03 cierra en Estados Unidos; cifras grandes en pantalla con su número.
- **[tendencia] Espacio gana** (2.630 vistas medias, 75 % visto): el 01 es de Espacio. 02 Ciencia (67,1 % se queda), 03 Misterio (tema pedido para el banco).
- Estructuras distintas: 01 **experimento** (68,1 % se queda: el tanque de Oxford), 02 **comparación** (gana en % visto, 72,3 %: el ajolote frente a nosotros, ×10 el ADN), 03 **misterio por pistas** (letra, dibujos, fecha, dueño, intentos, hipótesis).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de negación en el 03** («Nadie sabe leerlo.», 3 palabras). Hasta hoy «negación» va bien en vistas de TikTok (1.485, 8 vídeos) y en «se quedan» de YouTube (65,8 %, 3), pero flojo en % visto (60,2 %, 5); la hipótesis es que con 3 palabras y algo que se ve en el fotograma 0 (el libro que se abre y la lupa sobre una letra que no se entiende) aguanta igual que «dato». Tema Misterio (pocos datos: 2 vídeos), por eso la comparación se hará sobre «se quedaron viendo». Se espera > 65 %.
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | El hexágono del polo, enorme, girando, con el vórtice y las rachas corriendo por sus lados | «Saturno tiene un hexágono.» (4) | universal |
| 02 | El ajolote rosa al que le crece la pata desde el hombro, con un brillo verde | «Esta pata vuelve a crecer.» (5) | universal |
| 03 | Un libro antiguo que se abre de golpe y una lupa que recorre su letra extraña | «Nadie sabe leerlo.» (3) | universal |

## Matices de las fuentes
- 01 · tamaño: lados de ≈14.500 km (Wikipedia) y ≈13.800 km (Astronomy); Space.com da ≈12.000 km (7.500 millas). La Tierra mide ≈12.700 km → «más o menos lo que la Tierra de punta a punta». Ancho: «más de dos Tierras» (NASA JPL, NASA Science, Space.com); «casi cuatro Tierras dentro» (Astronomy y Space.com: por superficie).
- 01 · descubrimiento: Voyager, 1980–1981 (NASA Science), «principios de los ochenta» (JPL, Space.com), 1981 (Wikipedia) → «a principios de los años ochenta». Cassini llegó a Saturno en 2004 (Smithsonian) y lo vio en infrarrojo en 2006 y en luz visible en 2009 (NASA, JPL: «igual que casi 30 años antes») → «más de veinte años después llegó la sonda Cassini, y seguía ahí, igual» (primer borrador decía «casi treinta» y se corrigió).
- 01 · vientos: ≈100 m/s ≈ 360 km/h (JPL, Space.com), 320 km/h (Wikipedia), ≈500 km/h (NASA Science, Astronomy) → «más de trescientos».
- 01 · el experimento: Oxford, 2010 (Astronomy, Wikipedia; The Planetary Society describe el tanque de 60 cm con el disco interior y el exterior girando a distinta velocidad; salieron de 2 a 8 lados, a menudo 6). Ninguna fuente dice qué parte iba más rápida → «con el centro a distinta velocidad que el borde» (primer borrador decía «más rápido» y se corrigió). Astronomy avisa de que el tanque no prueba que en Saturno pase igual y Wikipedia recoge varias explicaciones → «nadie sabe del todo por qué en Saturno dura tanto».
- 01 · color: de azulado a dorado entre 2012 y 2016 (JPL PIA21049, Smithsonian) → «en solo cuatro años».
- 01 · las sondas del vídeo son dibujos genéricos (sin logos ni marcas) y la investigadora es genérica.
- 02 · regeneración: patas y cola enteras, sin cicatriz (Wikipedia, National Geographic, MBL, San Diego Zoo); partes del corazón, médula espinal y partes del cerebro (MBL, National Geographic, NIGMS, Axios). El tiempo que tarda no se dice: «pocas semanas» (San Diego Zoo) frente a «meses» (Wikipedia).
- 02 · «apagamos al crecer»: Axios (los programas que forman el cuerpo en el vientre se apagan en los humanos al crecer; el ajolote los conserva). El primer borrador decía «antes de nacer» y se corrigió. El plano enseña un bebé antes de nacer (cuando ese programa funciona) y un interruptor que se apaga.
- 02 · ADN: genoma de ≈32.000 millones de pares de bases, ≈10 veces el humano (MBL, Axios, Wikipedia).
- 02 · «nunca termina de crecer… cara de cría»: neotenia, conserva rasgos de larva y las branquias externas toda la vida (National Geographic, San Diego Zoo, Wikipedia). Es una forma sencilla de decir que no hace la metamorfosis.
- 02 · en libertad: 50–1.000 (National Geographic, Wikipedia; en peligro crítico) → «menos de mil». Vive en Xochimilco y Chalco, al sur de Ciudad de México, hoy en unos pocos canales (National Geographic, San Diego Zoo) → «solo vive en unos canales de Ciudad de México, como Xochimilco» (sin decir que solo en Xochimilco).
- 02 · el brazo y la cicatriz son de una persona genérica; la trajinera no lleva nombre ni letras.
- 03 · páginas: ≈240 (Wikipedia), 234 (Britannica) → «más de doscientas».
- 03 · la letra no se ha encontrado en ningún otro sitio (Live Science); idioma desconocido (Wikipedia, Britannica).
- 03 · plantas: «ninguna se puede identificar con claridad» (Live Science), pero Wikipedia dice que unas pocas (p. ej., el pensamiento silvestre) se han identificado con cierta confianza → «plantas que casi nadie ha sabido identificar». Mapas de estrellas y figuras en baños: Live Science, ScienceDaily, Wikipedia.
- 03 · fecha: 1404–1438 por carbono 14 de la vitela (Wikipedia, Live Science; ScienceDaily: principios del siglo XV, Universidad de Arizona). De 2026 son entre 588 y 622 años → «unos seiscientos años» (primer borrador decía «casi»).
- 03 · Voynich lo compró en 1912 cerca de Roma (Wikipedia, Britannica, ScienceDaily). El librero del vídeo es un personaje genérico (no es un retrato).
- 03 · intentos: descifradores de las dos guerras mundiales (Wikipedia; Britannica nombra a William y Elizebeth Friedman). «Idioma perdido o código» (Live Science), «broma/falsificación» (Britannica, aunque la datación y estudios del texto apuntan a que no es moderna).
- 03 · Yale: Biblioteca Beinecke desde 1969 (Wikipedia, Britannica). La vitrina y la biblioteca del vídeo son genéricas.
- 03 · **ninguna página del vídeo reproduce el manuscrito**: los signos, las plantas, el círculo de estrellas y las piscinas son dibujo propio inventado.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 96/100, 02 95/100, 03 100/100; ningún ❌ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Avisos que quedan:
- 01 · «Pocos fondos distintos» (4): es un tema de un solo sitio (el polo de Saturno); se alternan nubes de cerca, dos cielos distintos y el laboratorio, y cada plano cambia de encuadre, sujeto y acción.
- 02 · «Ritmo poco variado» (0,45, justo en el límite): depende de los tiempos provisionales; con la voz real los cortes se recolocan. Probado un micro plano más y bajaba a 0,44, así que se dejó. Si sigue con la voz, quitar un golpe o alargar un plano de explicación.
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-09-banco-d/generadores/bloques.json 1 lotes/2026-12-09-banco-d --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-d/generadores/bloques.json 2 lotes/2026-12-09-banco-d --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-d/generadores/bloques.json 3 lotes/2026-12-09-banco-d --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1209d`.
2. **Montaje con la voz** (desde `lotes/2026-12-09-banco-d/generadores/` del repo):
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
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-09-banco-d-01-hexagono-saturno_v1.mp4 --md lotes/2026-12-09-banco-d/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-09-banco-d-02-ajolote_v1.mp4 --md lotes/2026-12-09-banco-d/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-09-banco-d-03-manuscrito-voynich_v1.mp4 --md lotes/2026-12-09-banco-d/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "SATURNO TIENE UN HEXÁGONO" --clave "HEXÁGONO" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "ESTA PATA VUELVE A CRECER" --clave "CRECER" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "NADIE SABE LEERLO" --clave "NADIE" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de negación si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
