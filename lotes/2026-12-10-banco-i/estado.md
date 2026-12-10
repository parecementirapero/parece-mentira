# Lote 2026-12-10-banco-i — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos). Hecho el 2026-12-10 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **100, 100 y 100/100, sin ❌ ni ⚠**. Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | Más estrellas que granos de arena (probablemente) | 134 (≈48 s) | 801 | 34 | 100/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | El búho no puede mover los ojos (gira la cabeza ≈270°) | 144 (≈51 s) | 796 | 33 | 100/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | El tenedor fue un escándalo en Europa | 144 (≈51 s) | 789 | 36 | 100/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.390 caracteres de ElevenLabs (801 + 796 + 789). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables (el 01 con la prudencia que pide: ver matices).

## Pasos
- [x] Temas (reservados para este banco en `IDEAS.md`) verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Ninguno está en «Usados» («Los árboles y las estrellas», del sistema antiguo, era otro dato: este va de la arena).
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1210i.py` (carga `ilus_1203t.generar` por ruta, más `bg_laboratorio` del banco 2026-12-09-l, y añade solo piezas nuevas con el acabado del vídeo largo): chorro de arena (2 fotogramas), montón de arena, grano de arena, lupa, galaxia espiral (2 colores), galaxias elípticas (2); búho (cuerpo de frente y de espaldas; cabeza de frente, con ojos cerrados y de nuca, para el giro), rama, ojo de búho en corte con su anillo de hueso (mismo dibujo que `corte_ojo`), rayos X de la cabeza, corte del hueso del cuello con la arteria (búho con túnel enorme y burbujas de aire; humano justo), columnas del cuello de 14 y 7 vértebras, arteria con depósito, jeringa, escáner; tenedor de oro de dos dientes, tenedor moderno, cuchillo medieval, muslo asado, mesa de banquete, mesa puesta de hoy, mano abierta (`mano_plana`), bustos de una noble bizantina con corona y perlas (2 expresiones), un religioso con cruz (2), un viajero de 1600 con gorguera y sombrero, dos vecinos riéndose y una persona girando el cuello (`busto`, de frente, `_pj` sin `largo`); fondos `bg_campo_profundo`, `bg_desierto`, `bg_playa_noche`, `bg_bosque_noche`, `bg_venecia`, `bg_salon`, `bg_comedor`. Todas las personas son genéricas (ningún retrato de nadie real); sin logos, letras ni copias de cuadros o fotos.
- [x] `comun_1210i.py` = `comun_1209l` (con el `flip` corregido: cambio seco, sin fundido) + `SUELO` de los fondos nuevos.
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 33–36 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: unidad «TRILLONES» con rótulo aparte, caras y nucas del búho que se fundían al girar, líneas rojas del cuello que caían en la cara, etiquetas «TÚ/BÚHO» fuera de la zona segura y bajadas a y ≤ 1250, más fondos distintos en 02 y 03, polvo y luces para la densidad del 03, tenedores visibles en el plano de Italia, rótulos con tiempo de lectura).
- [x] `motor.calidad` provisional sin ❌ ni ⚠ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitar la línea «i:» de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 134, 144 y 144 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- Ningún otro aviso (afirmación antes del segundo 4,2 y tramos sin dato arreglados en el guion).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-10)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (un chorro de arena que cae sobre un montón · la cabeza del búho enorme que se balancea y parpadea · un tenedor de oro que se clava en un muslo asado) y primeras frases de 4, 5 y 4 palabras.
- **[firme] guiones cortos (130–145)**: 134–144 palabras (≈48–51 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada solo de España («gobernante de Venecia» en vez de «dux»; «trillones» y «billones» son la escala larga en los dos lados); cifras grandes también en pantalla.
- **[tendencia] Espacio gana** (2.612 vistas medias, 76,2 % visto): el 01 es de Espacio. 02 Ciencia (67,1 % se queda), 03 Histórico (pedido para el banco).
- Estructuras distintas: 01 **comparación** (gana en vistas, 2.926), 02 **experimento** (68,1 % se queda: el estudio de Johns Hopkins), 03 **reconstrucción** (gana en % visto y en «se quedan», 72,3 % / 68,2 %).
- Ganchos de los dos primeros, tipos ya probados que van bien: 01 **orden** («Cuenta toda la arena.»: 68,1 % se queda, 3 vídeos) y 02 **negación** («No puede mover los ojos.»: 65,8 %, 3 vídeos). No son el experimento.
- **Experimento del lote: gancho de pregunta en el 03** («¿Escándalo por un tenedor?», 4 palabras). Hasta hoy «pregunta» es el mejor en % visto (76,9 %, 3) y a los 3 s (133,4 %), pero el peor en «se quedan» (47,7 %, 1 vídeo) y flojo en vistas (1.516). La hipótesis: fallaba por preguntas largas sin imagen literal; aquí es corta y se ve en el fotograma 0 (el tenedor de oro clavándose). Lo demás como los que mejor van (Histórico, reconstrucción, 144 palabras). Se espera > 65 % «se quedaron viendo».
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Un chorro de arena enorme cae sobre un montón que crece, con granos que saltan | «Cuenta toda la arena.» (4) | universal |
| 02 | La cabeza de un búho que llena la pantalla, se balancea y parpadea con los ojos fijos | «No puede mover los ojos.» (5) | universal |
| 03 | Un tenedor de oro que baja y se clava en un muslo asado, con un destello | «¿Escándalo por un tenedor?» (4) | universal |

## Matices de las fuentes
- 01 · es una **estimación** y así se cuenta («probablemente», «lo más probable», «son cálculos aproximados», «algunos equipos cuentan menos estrellas», «si sumas los desiertos, la arena podría ganar»).
- 01 · arena de las playas: Universe Today ≈5×10²¹ granos (de 2,5 a 10 ×10²¹, «a ojo») → «los cálculos más generosos dan unos cinco mil trillones»; Scientific American da ≈4×10²⁰ y la Universidad de Hawái (vía NPR) ≈7,5×10¹⁸ con desiertos incluidos: por eso «más generosos».
- 01 · estrellas: ESA 10²²–10²⁴; Universe Today 10–200 mil trillones (10²²–2×10²³); Astronomy 2×10²²–2×10²³ → «al menos diez mil trillones (un uno seguido de veintidós ceros), y quizá cien veces más» (el 10²⁴ de la ESA). Escala larga (trillón = 10¹⁸), la de España y Latinoamérica.
- 01 · «algunos equipos cuentan menos estrellas»: Scientific American (≈2×10¹⁹, contando solo galaxias con más de un millón de masas solares) y Chandra (≈3×10²⁰). Desiertos: Astronomy (con desiertos y fondo del mar gana la arena) y Scientific American (el Sáhara, cientos de veces más arena que las playas).
- 01 · Vía Láctea: «unos cien mil millones» (ESA) y 100–400 mil millones (Universe Today) → «más de cien mil millones». Galaxias: 200 mil millones a 2 billones (Astronomy), más de 100 mil millones (Universe Today) → «cientos de miles de millones».
- 01 · a simple vista: ≈2.000 a la vez (EarthSky, Caltech IPAC), «varios miles» (NPR) → «unos pocos miles». Las personas del vídeo son genéricas.
- 02 · 270°: Live Science, Smithsonian (a cada lado), National Geographic (máximo), NPR, Illinois; «tres cuartos de vuelta»: American Bird Conservancy. No se dice 360°.
- 02 · ojos en tubo, fijos, sujetos por anillos de hueso (anillos escleróticos): Live Science, Illinois («tube or cylinder shaped»), American Bird Conservancy.
- 02 · «A ti, un giro así te podría dañar las arterias del cuello»: Live Science (desgarros del revestimiento de las arterias, coágulos, posible ictus) y National Geographic. Se dice «podría dañar», no «romper».
- 02 · estudio: Johns Hopkins (Fabian de Kok-Mercado y Philippe Gailloud), presentado en febrero de 2013 (JHU, Smithsonian, NPR); 12 búhos muertos por causas naturales (Smithsonian; NatGeo: 12 aves de centros educativos); tinte y escáner (NPR, Live Science, NatGeo). Las personas del laboratorio son genéricas.
- 02 · 14 vértebras, el doble que los humanos (7): Smithsonian y Live Science (superb owl facts); Countryfile: aves 11–25, mamíferos 7.
- 02 · agujeros ≈10 veces más anchos que la arteria: Live Science y Smithsonian (con bolsas de aire que amortiguan: Live Science, Countryfile). En el dibujo el túnel del búho es ≈3 veces el radio de la arteria (≈10 veces el área).
- 02 · depósitos de sangre bajo la cabeza: Smithsonian (bajo la mandíbula), NPR (base de la cabeza), Live Science, Illinois.
- 03 · la noble: Maria Argyropoulina (Wikipedia; NatGeo «Maria Argyropoula»; Smithsonian «sobrina del emperador bizantino»), casada en **1004** con Giovanni Orseolo, hijo del dux de Venecia. La boda fue en Constantinopla (Wikipedia; Smithsonian la sitúa en Venecia) → la locución dice «se casó con el hijo del gobernante de Venecia. Y allí comía…», sin situar la boda. No se nombra: el relato se atribuyó durante siglos por error a Teodora Ducas (Wikipedia).
- 03 · tenedor de oro de dos dientes: NatGeo, History.com, Wikipedia (Pedro Damián: «instrumento de oro de dos dientes»).
- 03 · «Dios ya nos había dado tenedores: los dedos»: frase atribuida a un religioso veneciano (Smithsonian, NatGeo); la locución dice «uno llegó a decir», sin nombre.
- 03 · murió de peste en 1006 o 1007 (Wikipedia; Smithsonian «pocos años después») y Pedro Damián, santo, lo escribió ≈50 años después como castigo (Wikipedia, Smithsonian; History.com cuenta que la versión del castigo se fue adornando). La locución: «un santo lo contó como un castigo por sus caprichos».
- 03 · Inglaterra 1608: Thomas Coryate (Smithsonian, History.com), del que se burlaron → «un viajero»; no se nombra. Hacia 1700 la mayoría de europeos lo usaba (History.com) y se extendió a finales del XVII y en el XVIII (NatGeo) → «no se volvió normal en casi toda Europa hasta el siglo dieciocho».
- 03 · todas las personas (noble, religioso, viajero, vecinos) son genéricas; la corona es una reconstrucción libre, sin copiar mosaicos ni cuadros.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 100/100, 02 100/100, 03 100/100; ningún ❌ ni ⚠ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla).
Lo que podría mejorarse: el giro de cabeza del búho es un truco 2D (la cara se aplasta y aparece la nuca); el contador pone la unidad pequeña, por eso «DE GRANOS» / «DE ESTRELLAS» van en un rótulo aparte; en el plano de la boda no sale el novio (solo la noble y una flecha a Venecia).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-10-banco-i/generadores/bloques.json 1 lotes/2026-12-10-banco-i --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-i/generadores/bloques.json 2 lotes/2026-12-10-banco-i --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-i/generadores/bloques.json 3 lotes/2026-12-10-banco-i --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1210i`.
2. **Montaje con la voz** (desde `lotes/2026-12-10-banco-i/generadores/` del repo):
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
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-10-banco-i-01-estrellas-arena_v1.mp4 --md lotes/2026-12-10-banco-i/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-10-banco-i-02-buho-ojos_v1.mp4 --md lotes/2026-12-10-banco-i/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-10-banco-i-03-tenedor-escandalo_v1.mp4 --md lotes/2026-12-10-banco-i/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "¿MÁS ESTRELLAS QUE ARENA?" --clave "ESTRELLAS" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "NO PUEDE MOVER LOS OJOS" --clave "OJOS" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "¿ESCÁNDALO POR UN TENEDOR?" --clave "TENEDOR" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de pregunta si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
