# Lote 2026-12-10-banco-k — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos; temas reservados en `IDEAS.md` → «Reservados para los bancos 2026-12-10-a … q», línea «k»). Hecho el 2026-12-10 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **100, 100 y 100/100, sin ❌ ni ⚠**. Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | Tu cerebro gasta un quinto de tu energía (≈2 % del peso, ≈20 W, casi todo en reposo; glucosa; bebés) | 140 (≈50 s) | 746 | 36 | 100/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | La rana de bosque se congela y revive (corazón parado, glucosa anticongelante, −18 °C y 218 días) | 136 (≈48 s) | 795 | 35 | 100/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | Las zanahorias eran moradas y amarillas (la naranja, Países Bajos, siglo XVII; Orange sin pruebas) | 136 (≈48 s) | 799 | 37 | 100/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.340 caracteres de ElevenLabs (746 + 795 + 799). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables. El 01 tiene otro enfoque que «El cerebro enamorado» (2026-11-22-tarde): aquí es el gasto de energía (peso, vatios, reposo frente a examen, glucosa, bebés), sin nada de amor ni dopamina.

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Son los reservados para este banco; ninguno está en «Usados».
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1210k.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo; además carga por ruta `corazon` del banco a, `globulo_rojo` y `celula` del c, `vaso_sangre` del e, `azucar` del m y `bg_mar_abierto` del f del 2026-12-09, `mapa_america` del 2026-12-04-tarde y `barco_griego` del 2026-12-08-tarde):
  - 01: `bombilla_on` / `bombilla_off` (bombilla LED sin marcas), `pila_llena` / `pila_media` / `pila_vacia` (sin letras), `neurona` y `neurona_chispa`, `tarta_5`, `tarta_4` (sin una porción) y `porcion`, `examen` (sin letras), `est_piensa`, `est_techo` y `est_desmaya` (bustos de un chico genérico de frente, `busto` de `ilus_personajes`).
  - 02: `rana` y `rana_hielo` (rana de bosque sentada, de perfil, con su antifaz; misma caja: la helada se funde encima), `rana_salta`, `higado` e `higado_glucosa`, `celulas_hielo` (tejido con hielo entre las células y glucosa dentro), `ecg_late` y `ecg_plano`, `hojarasca`; fondos `bg_bosque_invierno` y `bg_bosque_primavera`.
  - 03: `zanahoria_naranja` / `_morada` / `_amarilla` (misma caja), `manojo` y `manojo_viejo`, `caja_zanahorias`, `molino_torre` y `molino_aspas` (giran con `anim`), `corona` (genérica, sin escudos), `mol_caroteno`, `capsula_vit`, `agricultor_a` / `agricultor_b` (agricultor genérico de frente que levanta una zanahoria amarilla / naranja; `_pj` sin `largo`); fondos `bg_polder` (llanura con canales y molinos lejanos) y `bg_valle_seco` (valle de montaña genérico con terrazas).
  - `comun_1210k.py` = `comun_1210a` (que es `comun_1209l` con el `flip` corregido, cambio en seco sin fundido) + `SUELO` de `bg_bosque_invierno` y `bg_bosque_primavera` (1450), `bg_polder` (1400) y `bg_valle_seco` (1420).
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 35–37 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música; cada plano lleva además polvo de luz que deriva y una luz suave de ambiente). Hojas miradas e iteradas (arreglos: rana rehecha —parecía un sapo y el antifaz tapaba la boca— y escarcha menos opaca; sombrero y chaleco del agricultor mal colocados; la red de moléculas que salía en vez de hielo; zanahorias que flotaban sobre la mesa, ahora tumbadas; el molino tapaba la zanahoria del agricultor; el rótulo del 2 % tapaba la cabeza de la persona; franja oscura bajo el subtítulo en los fondos claros; rana del primer plano cortada; rótulos sin tiempo de lectura; ritmo poco variado y pocos fondos en el 02: mapa y «218 días / 7 meses» en un solo plano, y fondos de lago helado, ventana nevada y montañas).
- [x] `motor.calidad` provisional sin ❌ ni ⚠ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitar la línea «k» de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 140, 136 y 136 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 01: «ℹ pocos datos concretos detectados (9)»: el detector solo cuenta cifras en letra y nombres propios; el guion tiene 11 imágenes distintas (báscula, 2 %, tarta, reposo, 20 W, bombilla, neuronas/pilas, examen/techo, glucosa, 10 s, bebé).
- 02 y 03 sin otros avisos (afirmación antes del segundo 3,5, frases largas y tramos sin dato arreglados en el guion).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-10)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (un cerebro que cae sobre una báscula · una rana que salta al plano y se cubre de escarcha · una zanahoria naranja que cae girando y se vuelve morada) y primeras frases de 4, 4 y 3 palabras.
- **[firme] guiones cortos (130–145)**: 136–140 palabras (≈48–50 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada solo de España; la rana de bosque y Alaska son del lado americano; la zanahoria es universal. «Te desmayas», «examen», «mirar el techo» se entienden igual en los dos lados.
- Temas pedidos para el banco: 01 Cotidiano/cuerpo (63,1 % se queda), 02 Ciencia (67,1 % se queda, la segunda en vistas), 03 Histórico.
- Estructuras distintas: 01 **comparación** (gana en vistas, 2.926: bombilla, tarta, examen frente a techo), 02 **reconstrucción** (gana en % visto, 72,3 %, y en «se quedan», 68,2 %: congelarse y descongelarse paso a paso), 03 **mito y realidad** (68,6 % visto, 1 vídeo: lo que se cuenta de Orange frente a lo que hay).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de contraste en el 03** («Antes, era morada.», 3 palabras). «Contraste» va bien en vistas (2.739, 7 vídeos) y en «siguen a los 3 s» (117,3 %), pero flojea en «se quedan» (59,6 %, 6 vídeos). Hipótesis: el contraste fallaba cuando había que leerlo; aquí se **ve** en el primer segundo (la zanahoria naranja se vuelve morada de golpe, a ≈0,5 s) y la frase solo lo confirma. Lo demás como los que mejor van (gancho corto, 136 palabras, cierre en bucle). Se espera > 65 % «se quedaron viendo».
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Un cerebro enorme que cae girando sobre una báscula y rebota (la báscula apenas baja) | «Tu cerebro pesa poco.» (4) | universal |
| 02 | Una rana enorme que entra de un salto y se va cubriendo de escarcha mientras nieva | «Esta rana se congela.» (4) | universal |
| 03 | Una zanahoria naranja enorme que cae girando y, a ≈0,5 s, se vuelve morada con un destello | «Antes, era morada.» (3) | universal |

## Matices de las fuentes
- 01 · peso y energía: Smithsonian (≈2 % y 20–25 %), Quanta (≈2 % y ≈20 %), Physics Factbook (cinco fuentes: 2 % y 20 % en reposo) → «un quinto», «de cada cinco calorías que gastas en reposo, una». «Algo más de un kilo»: National Geographic, 1.300–1.400 g (el rótulo dice «+1 KG»).
- 01 · vatios: Scientific American y Physics Factbook, ≈20 W («como una bombilla»); National Geographic da 10–15 W según el cálculo → «unos veinte vatios». «Bombilla de bajo consumo» es una comparación de orden de magnitud (una LED doméstica gasta ≈8–15 W); no se da ninguna cifra de bombilla.
- 01 · «neuronas cargadas, como pilas»: Quanta (mantener los potenciales de membrana, al menos la mitad del gasto) y Scientific American (recargar los iones para poder disparar) → «sobre todo». La comparación con pilas es nuestra (metáfora visual).
- 01 · examen frente a techo: Quanta (una tarea exigente gasta ≈5 % más que el reposo) y Scientific American / Raichle («menos del 5 %») → «menos de un cinco por ciento más».
- 01 · glucosa: Physics Factbook (fuente principal del cerebro); desmayo: BioNumbers (8–10 s) y Wikipedia (más de 10 s) → «en unos diez segundos». No se dice que el cerebro «no tenga reservas» (no lo encontré claro en dos fuentes).
- 01 · bebés: Smithsonian (≈60 % en el recién nacido) y Quanta (cerca del 50 % en bebés) → «la mitad o más» (rótulo «≥ 50 %»).
- 02 · corazón parado, sin respirar, sangre quieta: NPS, Scientific American, National Geographic y Northwestern. «Parece muerta»: Scientific American.
- 02 · el hielo entra por la piel: National Geographic (desde la piel hacia dentro) y Northwestern (bajo la piel). Hielo fuera de las células y no dentro: NPS y Northwestern. Glucosa del hígado como anticongelante: NPS, National Geographic y Scientific American.
- 02 · −18 °C y 218 días: un solo estudio (Larson et al., *Journal of Experimental Biology* 2014), contado por la Universidad de Alaska Fairbanks y ScienceDaily → «unas ranas aguantaron». «Más de siete meses»: 218 días ≈ 7,2 meses; NPS habla de «hasta ocho meses» al año congeladas en el norte.
- 02 · orden al descongelarse: NPS (corazón primero, patas al final) y Northwestern (primero el latido, luego la respiración). El tiempo de laboratorio (≈20 min de hielo y 20–30 min hasta el latido, National Geographic) no se usa.
- 03 · origen: USDA (Afganistán, quizá también norte de Irán y Pakistán), The Economist (Irán y Afganistán), Wikipedia (Persia) → «la zona de Afganistán» (rótulo de contexto «ASIA CENTRAL»).
- 03 · colores: USDA, Live Science y Wikipedia (moradas y amarillas); las silvestres eran blancas (no se dice). «Hacia el año mil al Mediterráneo»: USDA (900–1000) y The Economist (hace ≈1.100 años). Europa y China en el siglo XIV: USDA → «siglos después».
- 03 · naranja: fechas distintas según la fuente (Live Science, finales del XVI; Wageningen, siglo XVII; The Economist, hace ≈500 años; Live Science cita documentos españoles del XIV con zanahorias naranjas y moradas) → «**se hizo popular** en los Países Bajos, en el siglo diecisiete», no «se inventó». Selección a partir de las amarillas: Wageningen y Live Science.
- 03 · Hoorn: The Economist (casi todas las europeas vienen de una variedad de Hoorn) y Wageningen (las variedades Hoorn y Long Orange están detrás de casi todas las de hoy) → «una de las más famosas salió de Hoorn, y de ahí vienen casi todas las de hoy».
- 03 · casa de Orange: Live Science («no hay pruebas documentales», Stolarczyk), The Economist («teoría sin verificar») y Wikipedia («poca prueba») → «es la historia que más se cuenta, pero no hay ningún documento que lo pruebe». No se nombra a Guillermo de Orange ni se dibuja ninguna bandera ni escudo; la corona es genérica.
- 03 · betacaroteno → vitamina A: The Economist, Wikipedia y USDA (carotenos).
- Imágenes: todo es dibujo propio; ninguna persona real (el agricultor y el chico son genéricos), sin logos, marcas ni copias de cuadros (Wageningen cita cuadros holandeses de 1618–1621, pero no se usan).

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 100/100, 02 100/100, 03 100/100; ningún ❌ ni ⚠ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Ritmo: variación 0,46 / 0,47 / 0,46; 7–10 micro planos; 6,9–7,2 elementos por plano; 7, 6 y 9 fondos distintos.
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla). Si con la voz sale «ritmo poco variado» en el 02, subir `golpes(v, n=…)` en `gen_02.py` (hoy 10) o `partir(v, n=…)` (hoy 2); si sale un rótulo sin tiempo de lectura, acortarlo o alargar su plano.

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-10-banco-k/generadores/bloques.json 1 lotes/2026-12-10-banco-k --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-k/generadores/bloques.json 2 lotes/2026-12-10-banco-k --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-k/generadores/bloques.json 3 lotes/2026-12-10-banco-k --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1210k`.
2. **Montaje con la voz** (desde `lotes/2026-12-10-banco-k/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo o alargar el plano. La primera vez genera todo el arte anterior (≈500 piezas) y el de los bancos que se reutiliza en `$DIR/0N/_svg_lote`; después solo las piezas nuevas.
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02 y 03).
4. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-10-banco-k-01-cerebro-energia_v1.mp4 --md lotes/2026-12-10-banco-k/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-10-banco-k-02-rana-congelada_v1.mp4 --md lotes/2026-12-10-banco-k/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-10-banco-k-03-zanahorias-moradas_v1.mp4 --md lotes/2026-12-10-banco-k/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "PESA POCO, GASTA MUCHO" --clave "GASTA" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "SE CONGELA Y REVIVE" --clave "REVIVE" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "ANTES ERA MORADA" --clave "MORADA" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de contraste si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
