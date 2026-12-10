# Lote 2026-12-10-banco-a — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos; temas reservados en `IDEAS.md` → «Reservados para los bancos 2026-12-10-a … q», línea «a»). Hecho el 2026-12-10 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **100, 100 y 96/100, sin ❌** (el único ⚠ está justificado abajo). Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | Hay hielo en la Luna (cráteres en sombra eterna; LCROSS 2009, SOFIA 2020, Artemis) | 141 (≈50 s) | 778 | 38 | 100/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | La nutria marina y su piedra en el «bolsillo» de la axila | 143 (≈51 s) | 764 | 38 | 100/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | Machu Picchu sin mortero (piedras que «bailan» con los terremotos) | 142 (≈50 s) | 815 | 36 | 96/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.360 caracteres de ElevenLabs (778 + 764 + 815). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables.

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Son los reservados para este banco; ninguno está en «Usados» (la Luna sale en otros vídeos con otro dato: campana, cara oculta, se aleja, encoge, basura, huellas; ninguno trata el hielo de los polos).
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1210a.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo; además carga por ruta `bg_luna_tierra` y `roca_lunar` del banco h, `bg_rocas_marea` y `bg_abismo` del j, `bg_andes_noche` y `bg_mar_abierto` del f, y `bg_mar_superficie` y `bg_oceano` del a del 2026-12-09):
  - 01: `luna_polos` (Luna iluminada de lado con cráteres negros en los dos polos), `crater_corte` y `crater_corte_hielo` (cráter cortado: el sol rasante solo toca el borde; el fondo en sombra y, en la segunda, con hielo que brilla), `nube_impacto` (abanico de polvo con granos de hielo), `avion_telescopio` (avión grande genérico, sin letras ni marcas, con la compuerta abierta y el telescopio), `surtidor` (surtidor del futuro, sin letras), `mol_o2`, `mol_h2`; fondo `bg_polo_luna` (sol rasante, sombras largas y un cráter negro).
  - 02: `nutria_espalda_a/b/c` (boca arriba con la piedra en el pecho: a almeja arriba, b golpe con chispas, c tranquila; misma caja), `nutria_nada`, `nutria_cabeza` (de frente asomando del agua), `nutria_bolsillo` y `nutria_bolsillo_vacio` (primer plano del pliegue), `piedra_nutria`, `almeja`, `almeja_rota`, `pelo_corte` (pelo al microscopio con el aire atrapado); fondo `bg_kelp` (bosque de algas gigantes).
  - 03: `muro_inca` y `pi_0` … `pi_10` (las 11 piedras poligonales del muro, cada una en el mismo lienzo: superpuestas rehacen el muro y se animan sueltas para que «bailen» o lleguen volando), `hoja_papel`, `martillo_piedra`, `cincel_bronce`, `rueda`, `pico_hierro`, `falla_corte` (montaña cortada con dos fallas), `muro_seccion` (muro en corte, inclinado hacia dentro), `puerta_trapecio` (fachada con puerta y ventana trapezoidales), `llama`, `cantero_a/b` (cantero inca genérico de frente con un percutor, `_pj` sin `largo`), `pachacutec` (busto genérico de frente con mascapaicha y orejeras: no es un retrato); fondos `bg_machu` y `bg_machu_tarde` (ciudad de piedra genérica en un collado, pico verde, terrazas; dibujo propio, no copia de ninguna foto).
  - `comun_1210a.py` = `comun_1209l` (con el `flip` corregido, cambio en seco sin fundido) + `SUELO` de `bg_polo_luna` (1250), `bg_luna_tierra` (1150), `bg_kelp` (1660), `bg_rocas_marea` (1420), `bg_machu` y `bg_machu_tarde` (1460), `bg_andes_noche` (1450).
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 36–38 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: fondo de Vía Láctea con árboles cambiado por nebulosas en los planos de espacio; cráter en corte que dejaba una franja vacía abajo; nutria cortada en el primer plano; vaivén de las nutrias que las sacaba de cuadro; primeros planos del pliegue y del pelo que no llenaban la pantalla; franjas de agua de las piezas con borde duro; la hoja de papel que no tocaba ninguna junta; corte de las fallas con borde negro; densidad y ritmo del 02; rótulos sin tiempo de lectura).
- [x] `motor.calidad` provisional sin ❌ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitar la línea «a» de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 141, 143 y 142 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- Ningún otro aviso (frases largas, afirmación antes del segundo 3,5 y tramos sin dato arreglados en el guion).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-10)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (la Luna enorme que entra girando con el hielo que se enciende en su polo · la nutria boca arriba golpeando la almeja contra la piedra · el muro de piedras que tiembla y cada piedra baila) y primeras frases de 5, 4 y 4 palabras.
- **[firme] guiones cortos (130–145)**: 141–143 palabras (≈50 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada solo de España («toma» y no «coge», «gasolinera», «rompecabezas» y no «puzle», «cargar combustible» en el comentario); Machu Picchu y la nutria de California son referencias del lado americano.
- **[tendencia] Espacio gana** (2.612 vistas medias y 76,2 % visto en YouTube): el 01 es de Espacio. 02 Ciencia (67,1 % se queda), 03 Histórico (tema pedido para el banco).
- Estructuras distintas: 01 **experimento** (68,1 % se queda: estrellar un cohete para ver qué hay dentro), 02 **comparación** (gana en vistas, 2.926: bolsillo, mesa, un cuarto de su peso), 03 **reconstrucción** (gana en % visto, 72,3 %, y en «se quedan», 68,2 %: cómo lo construyeron y por qué aguanta).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de pregunta en el 03** («¿Qué sujeta estas piedras?», 4 palabras). «Pregunta» es el mejor gancho en % visto (76,9 %, 3 vídeos) y en «siguen a los 3 s» (133,4 %), pero el peor en «se quedan» (47,7 %, 1 vídeo) y en vistas (1.516). Hipótesis: fallaba porque la pregunta no se veía; aquí la pregunta señala lo que se ve en el fotograma 0 (las piedras que tiemblan sin nada que las sujete) y se contesta en la segunda frase («Nada.», segundo ≈2). Lo demás como los que mejor van (Histórico con reconstrucción, 142 palabras). Se espera > 65 % «se quedaron viendo» sin perder el % visto.
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | La Luna enorme que entra girando, con un copo y un brillo cian que se encienden y laten en su polo sur | «Hay hielo en la Luna.» (5) | universal |
| 02 | La nutria boca arriba, grande, golpeando una almeja contra la piedra de su pecho (saltan chispas) | «Tiene un bolsillo secreto.» (4) | universal |
| 03 | Un muro de piedras enorme que tiembla: cada piedra salta por su cuenta y vuelve a encajar | «¿Qué sujeta estas piedras?» (4) | universal |

## Matices de las fuentes
- 01 · eje casi recto: inclinado 1,54° (Physics Today); NASA (LCROSS) explica la sombra eterna por esa poca inclinación → «casi no está inclinado».
- 01 · «miles de millones de años a oscuras»: NASA dice que el material de esos cráteres «puede no haber visto la luz directa en miles de millones de años»; no lo encontré con la misma claridad en una segunda fuente → la locución dice «Quizá».
- 01 · frío: NASA, «nunca por encima de −280 °F» (≈−173 °C); Physics Today, hasta ≈−249 °C en los más fríos → «a más de ciento setenta grados bajo cero».
- 01 · velocidad: JPL, «más de 9.000 km/h»; nota de prensa de NASA del 9-10-2009, «más de 1,5 millas por segundo» (≈8.700 km/h) → «a unos nueve mil kilómetros por hora» (rótulo «≈9.000 KM/H»). La «última etapa» es la Centaur (el cohete Atlas V no se nombra). La nave LCROSS la seguía y chocó unos cinco minutos después (nota de prensa de NASA); el dibujo es una nave genérica.
- 01 · cantidad: primer cálculo de 2009, ≈100 kg, «unos 25 galones» (Scientific American, Colaprete); el análisis de 2010 subió a ≈155 kg (Universe Today) → «unos cien litros» (100 kg de agua ≈ 100 litros; prudente).
- 01 · SOFIA: telescopio a bordo de un avión (de ahí «volante»); agua en el cráter Clavius, en zona con sol, 100–412 ppm (NASA 2020). El avión del vídeo es genérico, sin marcas.
- 01 · Artemis: NASA (nota de SOFIA) y CBS dicen que el polo sur es el objetivo por el hielo; beber, oxígeno y combustible: National Geographic (beber, cultivar, combustible por electrólisis) y CBS (oxígeno e hidrógeno para la vida y para combustible) → «podrían». No se da ninguna fecha de alunizaje (han cambiado varias veces).
- 02 · el «bolsillo»: NOAA y Aquarium of the Pacific («bajo las patas delanteras»), Departamento del Interior y Wikipedia («bajo la axila») → «bajo cada axila». La «piedra favorita»: NOAA («sus piedras preferidas») y Wikipedia (una piedra que va bien se guarda y se reutiliza); no se dice que la guarden años ni toda la vida (eso solo sale en webs flojas).
- 02 · boca arriba con la piedra en el pecho como yunque: Wikipedia y NPR («la barriga hace de mesa») → «como una mesa». Lo de las ~35 veces por mejillón (solo Wikipedia) no se usa: «una y otra vez».
- 02 · comida: «un cuarto de su peso» (Interior) y 25–30 % (Aquarium of the Pacific) → «casi un cuarto». Sin grasa: Interior; pelo: «más de un millón» (NOAA), «hasta un millón» (Aquarium of the Pacific), 600.000–1.000.000 (Interior) → «hasta un millón de pelos en cada pulgada cuadrada» (≈6,5 cm²; se deja en pulgadas para no redondear mal).
- 02 · estudio de 2024: Law et al., *Science* (UC Santa Cruz y NPR): 196 nutrias marcadas en California; las que más usan herramientas tienen menos daño dental (sobre todo hembras). El rótulo «DIENTES SANOS» resume «menos daño». La investigadora del vídeo es genérica.
- 03 · sin mortero: los muros grandes y finos no lo llevan (History, Discover, NatGeo, World History, Wikipedia); History matiza que algunas estructuras pequeñas sí llevan mortero o estuco → la locución habla de «estas piedras» (las del muro fino que se ve).
- 03 · «no cabe ni una hoja de papel»: Discover (papel); NatGeo (tarjeta de crédito) y World History (cuchilla) dicen lo mismo con otro objeto.
- 03 · altura: Britannica ≈2.350 m; la cifra habitual es 2.430 m → «a más de dos mil metros» (rótulo «+2.000 M»).
- 03 · fecha y Pachacútec: mediados del siglo XV (History, Britannica); «hacia 1450» y Pachacuti (World History); «probablemente» (History) y «el estilo sugiere» (Britannica) → «seguramente». El busto es genérico (tocado real inca), no un retrato.
- 03 · sin hierro ni rueda, piedras más duras y bronce: Discover, World History y Wikipedia.
- 03 · «bailan» con los terremotos y vuelven a su sitio: NatGeo, World History (cronistas: «danzaban») y Wikipedia. Fallas debajo: NatGeo (dos fallas) y Discover. Matiz: no son indestructibles (World History: «muy resistentes, no inmunes») → la locución no dice que no se caigan nunca.
- 03 · muros inclinados hacia dentro (≈5°, World History; Wikipedia) y vanos trapezoidales (World History, Wikipedia). «Más anchas abajo»: World History (ventanas con la base más ancha que el remate) y la forma del trapecio.
- 03 · «más de quinientos años»: Discover y World History («más de 500 años de terremotos»); History, «casi 600».

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 100/100, 02 100/100, 03 96/100; ningún ❌ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Aviso que queda:
- 03 · «Pocos fondos distintos» (5): es un tema de un solo sitio (Machu Picchu); se alterna el día, el atardecer, la cordillera de noche, el corte de la montaña y los primeros planos del muro, y cada plano cambia de encuadre, sujeto y acción.
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla). Si con la voz real sale «ritmo poco variado» en el 02, subir `golpes(v, n=…)` o `partir(v, n=…)` en `gen_02.py`.

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-10-banco-a/generadores/bloques.json 1 lotes/2026-12-10-banco-a --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-a/generadores/bloques.json 2 lotes/2026-12-10-banco-a --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-a/generadores/bloques.json 3 lotes/2026-12-10-banco-a --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1210a`.
2. **Montaje con la voz** (desde `lotes/2026-12-10-banco-a/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo o alargar el plano. La primera vez genera todo el arte anterior (≈500 piezas) y el de los bancos del 2026-12-09 que se reutiliza en `$DIR/0N/_svg_lote`; después solo las piezas nuevas.
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02 y 03).
4. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-10-banco-a-01-hielo-en-la-luna_v1.mp4 --md lotes/2026-12-10-banco-a/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-10-banco-a-02-nutria-bolsillo_v1.mp4 --md lotes/2026-12-10-banco-a/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-10-banco-a-03-machu-picchu-sin-mortero_v1.mp4 --md lotes/2026-12-10-banco-a/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "HAY HIELO EN LA LUNA" --clave "HIELO" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "SU BOLSILLO SECRETO" --clave "BOLSILLO" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "¿QUÉ LAS SUJETA? NADA" --clave "NADA" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de pregunta si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
