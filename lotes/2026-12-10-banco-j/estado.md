# Lote 2026-12-10-banco-j — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos; temas reservados en `IDEAS.md` → «Reservados para los bancos 2026-12-10-a … q», línea «j»). Hecho el 2026-12-10 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **95, 95 y 100/100, sin ❌ y sin ⚠ de lectura** (los dos ⚠ de ritmo están justificados abajo). Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | Los «mares» de la Luna son de lava (Riccioli 1651, cuencas de impacto, basalto, Apolo 11) | 138 (≈49 s) | 798 | 39 | 95/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | La medusa inmortal (Turritopsis dohrnii vuelve a pólipo; no es invencible) | 145 (≈51 s) | 801 | 40 | 95/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | El bosque torcido de Polonia (Gryfino, ≈400 pinos en J, hacia 1930) — **experimento: gancho de negación** | 131 (≈47 s) | 793 | 36 | 100/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.390 caracteres de ElevenLabs (798 + 801 + 793). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables.

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Son los reservados para este banco; ninguno está en «Usados». La Luna sale en otros vídeos con otro eje (campana, cara oculta, se aleja, encoge, basura, huellas, hielo de los polos); aquí el eje son los mares de lava y su nombre, y no se habla ni del agua helada ni de la cara oculta.
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1210j.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo; además carga por ruta `bg_luna_tierra` del banco h, `bg_abismo` del j, `bg_mar_abierto` del f, `bg_oceano` del a y `bg_laboratorio` del l del 2026-12-09, y `bg_kelp` del banco 2026-12-10-a):
  - 01: `luna_mares` (Luna llena de frente con sus mares oscuros, dibujo propio), `luna_lava` (los mares al rojo, para el gancho y el bucle), `luna_oceanos` (lo que creían: mares azules), `luna_tranquilidad` (el Mar de la Tranquilidad con borde cian), `luna_joven` (sin mares), `cuenca_vacia/sube/llena/basalto` (corte de la corteza: la cuenca de impacto, la lava que sube por las grietas, el lago de lava y el basalto ya frío, mismo lienzo), `roca_basalto` (con agujeros de gas y cristales), `mapa_luna` (pergamino del siglo XVII, cartelas sin letras), `astronomo` (busto genérico de frente con sotana y alzacuellos; no es un retrato de Riccioli), `caja_muestras` (caja de muestras genérica, sin letras ni marcas), `impacto_luna`; fondo `bg_cielo_1651` (noche, tejados antiguos y terraza).
  - 02: `medusa_a/b/c` (Turritopsis: campana abierta, cerrada y encogiéndose; misma caja), `medusa_cria`, `quiste` y `quiste_brilla` (la bolita en el fondo), `polipo` y `polipo_solo` (colonia en una roca, con y sin medusitas que brotan), `dedo_una` (escala), `tortuga_marina`, `barco_carga` (genérico, sin letras ni marcas); fondo `bg_fondo_marino`.
  - 03: `pino_j`, `pino_j2` (espejo), `pino_j3` (pinos con la base en J), `pino_recto`, `pino_recto2`, `tronco_curva` (primer plano de la curva), `pino_joven`, `pino_joven_doblado`, `pino_joven_nieve`, `granjero_a/b` (campesino genérico de frente tirando de una cuerda, `_pj` sin `largo`), `barco_madera` (cuadernas curvas), `silla_curva`, `brujula` y `aguja_brujula` (sin letras), `casa_vacia`; fondos `bg_bosque`, `bg_bosque_recto`, `bg_bosque_nieve`, `bg_bosque_noche`.
  - `comun_1210j.py` = `comun_1210a` (= `comun_1209l` con el `flip` corregido, cambio en seco sin fundido) + `SUELO` de `bg_cielo_1651` (1500), `bg_fondo_marino` (1500) y los cuatro bosques (1560).
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 36–40 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: copas de los pinos cortadas por el lienzo; tronco de los pinos que se perdía contra el fondo — troncos del fondo más claros y con más bruma —; gancho del 03 más cerca de la curva; nivel de la lava que asomaba fuera del cuenco; cuenca que dejaba una franja vacía abajo; módulo lunar y Tierra debajo de los rótulos; ciclo «sin fin» tapado por el rótulo; planos con menos de 3 elementos; fondos repetidos; micro planos que recortaban la lectura de rótulos).
- [x] `motor.calidad` provisional sin ❌ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitar la línea «j» de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 138, 145 y 131 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 02: «Pocos datos concretos detectados (9)»: el contador solo mira cifras y nombres propios; el guion tiene más de 12 imágenes distintas (uña, pólipo, medusitas, herida, hambre, agua, se hunde, bolita, uno o dos días, células, sin fin, peces y tortugas, Mediterráneo, barcos).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-10)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (la Luna enorme que entra girando con los mares al rojo · la medusa grande que late y sube · el pino enorme con la base en J que entra y se mece) y primeras frases de 5, 4 y 5 palabras.
- **[firme] guiones cortos (130–145)**: 131–145 palabras (≈47–51 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada solo de España (se cambió «a por ellos» por «por ellos»); referencias universales (la Luna, una medusa, un bosque).
- **[tendencia] Espacio gana** (2.612 vistas medias y 76,2 % visto): el 01 es de Espacio. 02 Ciencia (67,1 % se queda). 03 Misterio (tema pedido para el banco).
- Estructuras distintas: 01 **reconstrucción** (gana en % visto, 72,3 %, y en «se quedan», 68,2 %: cómo se formaron los mares paso a paso), 02 **comparación** (gana en vistas, 2.926: la uña, el ciclo normal frente al ciclo al revés), 03 **misterio por pistas** (pistas: forma, norte, vecinos rectos, edad, guerra).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de negación en el 03** («Estos pinos no están rotos.», 5 palabras). «Negación» va bien en TikTok (1.567 vistas medias, 8 vídeos, 2.º mejor) y en «se quedan» en YouTube (65,8 %, 3 vídeos), pero flojea en % visto (62,1 %) y en «siguen a los 3 s» (112,2 %). Hipótesis: con la negación pegada a lo que se ve (el tronco doblado en el fotograma 0) y la explicación en la segunda frase («Crecieron así, en forma de jota.», segundo ≈2), se mantiene el «se quedan» y sube el % visto. Lo demás como los que mejor van (gancho corto, 131 palabras, misterio con cierre en pregunta). Se espera > 65 % «se quedaron viendo» y > 65 % visto.
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | La Luna enorme que entra girando desde abajo con los mares al rojo y la lava que late | «Estos mares son de lava.» (5) | universal |
| 02 | Una medusa grande, transparente y con el estómago rojo, que late (campana abierta/cerrada) y sube | «Esta medusa puede rejuvenecer.» (4) | universal |
| 03 | Un pino enorme con la base doblada en J que entra con muelle y se mece; la curva brilla | «Estos pinos no están rotos.» (5) | universal |

## Matices de las fuentes
- 01 · nombre: OpenStax («los primeros observadores creyeron que eran mares») y Wikipedia (el término *maria* ya lo usa Kepler en 1604). Riccioli: Linda Hall (mapa de Riccioli y Grimaldi en el *Almagestum novum*, Bolonia, 1651; base de la nomenclatura actual; ahí se bautizó el Mar de la Tranquilidad; Riccioli puso los nombres y Grimaldi dibujó) y RMG (1651). Que era jesuita italiano es dato biográfico común (Linda Hall lo presenta como jesuita). La locución dice que «las bautizó en su mapa», no que inventara la palabra «mar». El busto del vídeo es genérico, no un retrato.
- 01 · formación: OpenStax, Wikipedia y el Smithsonian (lava que llenó grandes cuencas de impacto y se enfrió en llanuras oscuras de basalto). «Rica en hierro»: Wikipedia (menos reflectantes por su composición rica en hierro). Edad: OpenStax (el vulcanismo de los mares acabó hace ≈3.300 millones de años), Wikipedia (3.160–4.200 millones; la mayoría 3.000–3.500) → «hace miles de millones de años».
- 01 · «casi todas en la cara que vemos»: OpenStax y Wikipedia (sobre todo en la cara visible); Smithsonian: basalto ≈26 % de la cara visible frente a ≈2 % de la oculta. No se da el porcentaje.
- 01 · Apolo 11: Sky at Night (≈22 kg del Mar de la Tranquilidad, sobre todo basalto, prueba de que los mares oscuros eran lagos de lava) y Science Focus (22 kg). «Nunca fueron de agua» = nunca fueron mares de agua líquida; el hielo de los polos (otro vídeo del banco a) no contradice esto y no se menciona.
- 02 · tamaño: AMNH, Britannica y Discover (≈4,5 mm); «menos que una uña»: AMNH («más pequeña que la uña del meñique»).
- 02 · ciclo y vuelta atrás: Britannica, Discover, Wikipedia y AMNH. Desencadenantes (heridas, hambre, cambios bruscos de temperatura o salinidad): Britannica y Wikipedia → «si se hiere, pasa hambre o el agua cambia de golpe». La «bolita» es el quiste que se posa en el fondo (Discover, Wikipedia). «Uno o dos días» = 24–36 h (Britannica y Discover). Transdiferenciación: AMNH y Britannica → «sus células adultas se transforman en otras».
- 02 · «en teoría, sin fin» y no invencible: Wikipedia (en teoría indefinidamente, pero mueren por depredadores o enfermedad), Britannica (peces, tortugas marinas, anémonas, otras medusas; enfermedades) y Discover (peces, tortugas, babosas de mar) → «peces y tortugas, y también enferma».
- 02 · Mediterráneo y barcos: Britannica (nativa del Mediterráneo; extendida por el agua de lastre) y AMNH (hallada en el Mediterráneo; viaja en barcos de carga) → «medio mundo». No se dan fechas del descubrimiento del rejuvenecimiento (las fuentes no coinciden: años ochenta o noventa).
- 03 · lugar y cifras: Wikipedia (Nowe Czarnowo, cerca de Gryfino; 400 pinos hacia 1930; doblados al norte justo encima del suelo; 1–3 m de lado; ≈15 m), Discovery (400, hacia 1930, ≈90° al norte, 3–9 pies, hasta 50 pies), IFLScience (≈400, años treinta, 90°, casi todos al norte) y Washington Post (400, principios de los treinta, J) → «unos cuatrocientos», «hacia mil novecientos treinta», «casi en ángulo recto», «casi todos hacia el norte».
- 03 · vecinos rectos y la nieve: Discovery e IFLScience (los pinos de alrededor no se doblaron; la nieve no explica por qué solo esos).
- 03 · hipótesis más aceptada (doblados a mano a los 7–10 años para madera curva de barcos o muebles): Discovery («la más extendida y probable») e IFLScience («la más aceptada»; la guerra lo interrumpió); Wikipedia lo da como posibilidad sin confirmar; el profesor Coleman (Washington Post) no sabe si fue la mano humana o una tormenta → la locución dice «la idea más aceptada» y «quizá la guerra lo interrumpió». La granja vacía del vídeo ilustra «nadie volvió» (Gryfino quedó destruido y vacío en la guerra, Washington Post citando al NYT), sin tanques ni soldados.
- 03 · «sanos»: Discovery («en general sanos»).

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 95/100, 02 95/100, 03 100/100; ningún ❌ y ningún ⚠ de lectura (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Aviso que queda:
- 01 y 02 · «Ritmo poco variado» (variación 0,44; el umbral es 0,45): hay 9 y 8 micro planos y el tope de 40 planos impide añadir más; con los tiempos reales de la voz cambia solo. Si con la voz sigue saliendo, subir `golpes(v, n=…)` o bajar `partir(v, n=…)` en `gen_0N.py` sin pasar de 40 planos.
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla).

## Lo que no quedó del todo bien
- El campesino del 03 tira de la cuerda con una pose algo rígida (brazo izquierdo cruzado); se ve pequeño y poco tiempo.
- El estómago de la medusa es grande y de forma de escudo: se lee bien en pequeño, pero es más estilizado que el real.
- El fondo del estudio del mapa (`bg_estudio_1800`) es del siglo XIX con cortinas; vale como sala antigua genérica.

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-10-banco-j/generadores/bloques.json 1 lotes/2026-12-10-banco-j --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-j/generadores/bloques.json 2 lotes/2026-12-10-banco-j --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-j/generadores/bloques.json 3 lotes/2026-12-10-banco-j --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1210j`.
2. **Montaje con la voz** (desde `lotes/2026-12-10-banco-j/generadores/` del repo):
   ```
   python3 -B gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 -B gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 -B gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo o alargar el plano. La primera vez genera todo el arte anterior (≈500 piezas) y los fondos de los bancos que se reutilizan en `$DIR/0N/_svg_lote`; después solo las piezas nuevas.
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -B -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -B -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02 y 03).
4. **Calidad con el MP4**:
   ```
   python3 -B -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-10-banco-j-01-mares-de-lava_v1.mp4 --md lotes/2026-12-10-banco-j/calidad-01.md
   python3 -B -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-10-banco-j-02-medusa-inmortal_v1.mp4 --md lotes/2026-12-10-banco-j/calidad-02.md
   python3 -B -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-10-banco-j-03-bosque-torcido_v1.mp4 --md lotes/2026-12-10-banco-j/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -B -m motor.portadas $DIR/01/episodio.json --texto "SUS MARES SON DE LAVA" --clave "LAVA" --salida $DIR/01/portadas
   python3 -B -m motor.portadas $DIR/02/episodio.json --texto "LA MEDUSA INMORTAL" --clave "INMORTAL" --salida $DIR/02/portadas
   python3 -B -m motor.portadas $DIR/03/episodio.json --texto "NO ESTÁN ROTOS" --clave "ROTOS" --salida $DIR/03/portadas
   python3 -B -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de negación si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
