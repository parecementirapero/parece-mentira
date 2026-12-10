# Lote 2026-12-10-banco-m — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos; temas reservados en `IDEAS.md` → «Reservados para los bancos 2026-12-10-a … q», línea «m»). Hecho el 2026-12-10 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **100, 100 y 100/100, sin ❌ ni ⚠** (queda un ℹ en el 01, explicado abajo). Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | Tu estómago no se digiere a sí mismo (moco con bicarbonato; células nuevas cada 3–6 días; Marshall 1984, Nobel 2005) | 145 (≈51 s) | 807 | 36 | 100/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | Por qué te ruge la barriga (borborigmos; complejo motor migratorio) | 135 (≈48 s) | 755 | 39 | 100/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | Sudán tiene más pirámides que Egipto (Kush; hasta 255; 6–30 m y casi 70°) | 133 (≈47 s) | 800 | 37 | 100/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.360 caracteres de ElevenLabs (807 + 755 + 800). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables. El 01 no repite «el chicle no se queda 7 años» (2026-12-09-banco-m 02): aquí el eje es la barrera del estómago (moco, bicarbonato y células que se renuevan) y la úlcera; el 03 no usa «la Gran Pirámide era blanca» (2026-12-09-banco-a 03): Guiza solo sale para comparar número, tamaño y ángulo.

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Son los reservados para este banco; ninguno está en «Usados».
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1210m.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo; además carga por ruta `estomago`, `cuerpo_tubo` y `bg_cuerpo` del 2026-12-09-banco-m, `piramide_hoy`, `bloque_arena`, `bg_giza` y `bg_nilo` del 2026-12-09-banco-a, `bg_laboratorio` del 2026-12-09-banco-l y `pico_hierro` del 2026-12-10-banco-a):
  - 01: `estomago_acido`, `estomago_moco` y `estomago_ulcera` (el `estomago` del 09-m con un charco de ácido que burbujea, con la capa de moco brillante y con una llaga roja), `pared_corte` (la pared al microscopio: ácido arriba, moco con bicarbonato, fila de 9 células y tejido), `celula` y `celula_gastada`, `gota_acido`, `limon`, `tuerca` y `tuerca_corroida`, `filete`, `bacteria` (espiral con flagelos, sin cara), `vaso_caldo`, `medico_bebe`, `medico_mal` y `medico_rie` (médico joven genérico con bata, de frente: no es un retrato de Marshall), `persona_estres` (oficinista con las manos en la barriga).
  - 02: `tubo_intestino` (tramo en corte), `apriete` (anillo de músculo que recorre el tubo), `burbuja_gas`, `escoba`, `restos`, `vaso_refresco` (sin marca), `plato_comida`, `cuerpo_ola` (el `cuerpo_tubo` del 09-m con el intestino en cian), `persona_ruge`, `cara_habla` y `cara_ruge` (la misma mujer genérica).
  - 03: `piramide_nubia`, `piramide_nubia_rota` (sin punta) y `piramide_nubia_osc` (estrecha, ≈70°, con su templo de ofrendas), `mapa_nilo` (mapa dibujado sin letras: Egipto arriba, Sudán abajo, el Nilo), `pira_corte` (la pirámide en corte con la escalera y la cámara del entierro debajo), `faraon_kush` (busto genérico con el gorro de los reyes de Kush y dos cobras: no es un retrato de Taharqa), `cazatesoros` (hombre genérico de los años 1830, de frente); fondos `bg_meroe` y `bg_meroe_tarde` (desierto con una fila de pirámides empinadas; dibujo propio, no copia de ninguna foto).
  - `comun_1210m.py` = `comun_1210a` (= `comun_1209l` con el `flip` corregido, cambio en seco sin fundido) + `SUELO` de `bg_cuerpo` (1500), `bg_meroe` y `bg_meroe_tarde` (1450).
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 36–39 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: franjas vacías arriba y abajo de la pared al microscopio; rectángulo de ácido plano cambiado por el estómago de cerca; célula nueva que no se distinguía de la vieja; medalla y rótulo «NOBEL» que tapaban la cara del médico; tubo del intestino demasiado fino; persona demasiado grande bajo el rótulo; estómago del gancho del 02 borroso por el temblor; mapa con bandas negras; rejillas de pirámides flotando en el cielo; pirámides de Kush dentro del Nilo; perfil de 52° que salía curvo; ritmo poco variado y pocos fondos; rótulos sin tiempo de lectura).
- [x] `motor.calidad` provisional sin ❌ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitar la línea «m» de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 145, 135 y 133 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 02: «Pocos datos concretos detectados (5 entre cifras y nombres propios)»: es un tema de mecanismo; los datos son imágenes (borborigmo, palabra griega, olas de músculo, gas, tubo vacío, dos horas, complejo motor migratorio, restos y bacterias, cada 90–120 minutos, comer lo para, aire y refrescos): más de 10.
- En el 01 se arregló en el guion la afirmación antes del segundo 3,5 y el tramo de 15 s sin dato (se añadió «cada tres a seis días»).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-10)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (el estómago enorme que entra mientras cae una gota de ácido y burbujea · el estómago que retumba con ondas mientras una escoba barre por dentro · una pirámide empinada que sale enorme de la arena y otras dos que brotan) y primeras frases de 4, 4 y 5 palabras.
- **[firme] guiones cortos (130–145)**: 133–145 palabras (≈47–51 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada solo de España («barriga» y no «tripa», «refrescos», «limón»); el ejemplo de la úlcera y las pirámides se entienden igual en los dos lados.
- Temas: 01 y 02 Cotidiano/cuerpo (los pedidos para el banco; Cotidiano va flojo en % visto, 54,9 %, por eso los dos llevan gancho de dato, el más estable), 03 Histórico.
- Estructuras distintas: 01 **experimento** (68,1 % se queda: el médico que se bebe las bacterias), 02 **misterio por pistas** (de dónde sale el ruido y por qué suena sin hambre), 03 **comparación** (gana en vistas, 2.926: Sudán frente a Egipto en número, tamaño y ángulo).
- 01 y 02: gancho de **dato** (66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de reto en el 03** («Adivina dónde hay más pirámides.», 5 palabras). «Reto» solo tiene un vídeo (52,0 % se queda, 1.212 vistas, 61,1 % visto): es una pista. Hipótesis: el reto falla cuando no se ve sobre qué se reta; aquí el fotograma 0 ya enseña pirámides brotando (se entiende sin leer) y la respuesta llega en el segundo ≈3,6 («Es Sudán»), tras un «No, no es Egipto» que confirma lo que casi todos piensan. Lo demás como los que mejor van (comparación, 133 palabras). Se espera > 65 % «se quedaron viendo» y más comentarios (el cierre repite el reto: «¿Cuántas pirámides habías dicho tú?»).
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | El estómago enorme que entra mientras una gota de ácido cae dentro y el ácido burbujea | «Tu estómago fabrica ácido.» (4) | universal |
| 02 | El estómago enorme que retumba con ondas de sonido mientras una escoba barre por dentro | «Tu barriga está limpiando.» (4) | universal |
| 03 | Una pirámide estrecha y empinada que sale enorme de la arena; detrás brotan dos más | «Adivina dónde hay más pirámides.» (5) | universal |

## Matices de las fuentes
- 01 · «más ácido que el limón»: Scientific American (pH 1 o menos, unas diez veces más ácido que el zumo de limón) y RSC (pH ≈1). «Ataca el metal»: Live Science («lo bastante fuerte para disolver metal») y RSC («puede comerse el metal»).
- 01 · moco con bicarbonato que neutraliza el ácido junto a la pared: Live Science, Scientific American, Britannica (neutro junto a la pared, pH 2 hacia el hueco) y Colorado State.
- 01 · «cada tres a seis días»: Leeds (células mucosas de superficie, 4–6 días), Universidad de Alaska (la superficie se renueva entera en unos tres días) y Alberts/NCBI («una semana o menos») → «cada tres a seis días» y «en menos de una semana, estrenas capa». La cifra de «medio millón de células por minuto» solo sale en una fuente: no se usa. Un estudio en ratones (PMC) da 3–5 días; no se cita porque es en ratones.
- 01 · úlcera y estrés: Wikipedia («décadas de doctrina: estrés, picante y exceso de ácido») y Penn State → «Durante años se culpó al estrés» (se simplifica: también se culpaba a la comida picante y al exceso de ácido).
- 01 · Marshall: en 1984 se bebió un caldo con *H. pylori* (Wikipedia, Lasker: julio de 1984); náuseas y mal aliento a los 2–3 días y gastritis comprobada al día 8–10 (Wikipedia, Lasker, Britannica «en una semana») → «Enfermó en pocos días». Matiz: tuvo gastritis, **no** una úlcera (Lasker); la locución dice «para demostrar que eran ellas», sin decir que le salió una úlcera. Nobel 2005 compartido con Robin Warren (Britannica, Wikipedia, Penn State); la locución solo dice «ganó el Nobel». No se le nombra ni se le retrata: el médico del vídeo es genérico. La página del Nobel (nobelprize.org) no se pudo abrir (error del sitio).
- 02 · borborigmo y su origen griego onomatopéyico: Scientific American y Wikipedia («probablemente onomatopeya»). Músculos que aprietan en olas (peristaltismo) y empujan comida, líquido y gas: Scientific American, Live Science, Wikipedia y Harvard.
- 02 · más ruido con el tubo vacío: Scientific American (nada que lo amortigüe) y Live Science («un tubo vacío es mucho más ruidoso»).
- 02 · complejo motor migratorio: unas dos horas tras vaciarse (Scientific American), cada 90–120 minutos (Colorado State) o «cada una o dos horas» (Scientific American) → «cada hora y media o dos horas»; barre restos y bacterias (Colorado State, Live Science); comer lo interrumpe (Colorado State) → «se para y el rugido baja». Harvard dice que el origen exacto de los ruidos no está claro y que la causa más aceptada es el gas movido por las contracciones: la locución no dice que el ruido sea solo del complejo motor migratorio («Por eso puede rugir aunque no tengas hambre»).
- 02 · aire al hablar y refrescos con gas: Wikipedia y Harvard (aire tragado); refrescos, Wikipedia (CO₂). Rótulo «90 A 120 MIN».
- 03 · número: Guinness (Sudán, al menos 230 y quizá 255; Egipto, 120–140), Wikipedia (≈255, más del doble), History UK (más de 200 frente a cerca de 100), IFLScience (220–255 frente a ≈118), National Geographic (más de 200 solo en Meroë) → «Egipto tiene algo más de cien. Sudán, más de doscientas: hasta doscientas cincuenta y cinco».
- 03 · reyes de Kush como faraones (dinastía XXV, 744–656 a. C. en History UK; Piye conquista Egipto hacia 730 a. C. en NatGeo; 770–656 en NatGeo) → «hace unos dos mil setecientos años» (rótulo «≈2.700 AÑOS»).
- 03 · la más grande, la de Taharqa (Nuri): Guinness y History UK. El rótulo dice «TAHARQA», sin medida (Guinness da 51,75 m de base y 40–50 m de alto con dudas).
- 03 · 6–30 m: Wikipedia y Egypt Museum. Casi 70°: Wikipedia y Egypt Museum; National Geographic «caras empinadas» y History UK «más bajas y estrechas». Guiza ≈51,5° (PBS NOVA) o ≈51,8° (cifra habitual) → «poco más de cincuenta» (rótulo «≈52°»).
- 03 · el rey debajo, no dentro: Wikipedia, History UK y National Geographic (cámaras subterráneas excavadas detrás de una escalera).
- 03 · cazatesoros: Giuseppe Ferlini (Wikipedia, History UK: más de 40; NatGeo: saqueo en 1834) → «En el siglo diecinueve, un cazatesoros italiano destruyó más de cuarenta buscando oro»; no se le nombra ni se le retrata (figura genérica). Wikipedia: los saqueos dejaron muchas pirámides sin punta → «Por eso muchas siguen sin punta». Nada sobre turismo ni sobre la situación actual de Sudán (guerra): no se menciona.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,87 palabras/s): 01 100/100, 02 100/100, 03 100/100; ningún ❌ ni ⚠ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Queda un ℹ:
- 01 · «El mismo fondo se mantiene 14 s seguidos» (`bg_cuerpo`, del moco a las células): es el tramo de la pared al microscopio; cada plano cambia de encuadre, sujeto y acción (moco, bicarbonato, gotas que se apagan, células que se gastan y se cambian) y en medio entra el calendario sobre otro fondo.
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla). Si con la voz real sale «ritmo poco variado», subir `golpes(v, n=…)` o `partir(v, n=…)` en `gen_NN.py` (sin pasar de 40 planos).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-10-banco-m/generadores/bloques.json 1 lotes/2026-12-10-banco-m --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-m/generadores/bloques.json 2 lotes/2026-12-10-banco-m --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-m/generadores/bloques.json 3 lotes/2026-12-10-banco-m --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1210m`.
2. **Montaje con la voz** (desde `lotes/2026-12-10-banco-m/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo o alargar el plano. La primera vez genera todo el arte anterior (≈500 piezas) y el de los lotes que se reutiliza en `$DIR/0N/_svg_lote` (o copia antes ahí la biblioteca ya rasterizada `svg1203` para ahorrar tiempo); después solo las piezas nuevas.
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02 y 03).
4. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-10-banco-m-01-estomago-no-se-digiere_v1.mp4 --md lotes/2026-12-10-banco-m/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-10-banco-m-02-por-que-ruge-la-barriga_v1.mp4 --md lotes/2026-12-10-banco-m/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-10-banco-m-03-sudan-mas-piramides_v1.mp4 --md lotes/2026-12-10-banco-m/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "TU ESTÓMAGO NO SE DIGIERE" --clave "NO SE DIGIERE" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "TU BARRIGA ESTÁ LIMPIANDO" --clave "LIMPIANDO" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "¿DÓNDE HAY MÁS PIRÁMIDES?" --clave "MÁS PIRÁMIDES" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de reto si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
