# Lote 2026-12-09-banco-c — estado

_Banco de vídeos para cuando haya créditos de voz (2 vídeos). Hecho el 2026-12-09 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **100/100 los dos, sin ❌ ni ⚠**. Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | Tienes más o menos tantas bacterias como células | 133 (≈47 s) | 743 | 40 | 100/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | Por qué se te duerme el pie | 142 (≈50 s) | 782 | 40 | 100/100 | `hojas/02-hoja-provisional.jpg` |

El lote necesita ≈1.530 caracteres de ElevenLabs (743 + 782).

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Ninguno se cambió.
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1209c.py` (llama a `ilus_1203t.generar` y añade solo piezas nuevas con el acabado del vídeo largo): bacterias (bacilo y vibrión con flagelo en 2 fotogramas, cadena de cocos, espirilo), glóbulo rojo, célula, cuerpo de cristal, colon (normal y encendido), microscopio, inodoro, balanza de platillos (pie, brazo y platillo por separado), báscula de cocina, montón de bacterias, hoja de cuentas con lápiz; persona sentada en silla en tres cuartos (`_pj` de frente sin `largo`; piernas cruzadas, rectas, molesta y sin la pierna de delante) + `pierna_cruza` (lienzo centrado en la cadera para girarla), pierna en rayos X con nervio (normal y encendido) y vaso en el mismo lienzo, corte de nervio, alfiler, cable de cobre; fondos `bg_colon`, `bg_sangre`, `bg_lab`, `bg_bano`, `bg_salon`. `comun_1209c.py` = `comun_1203t` + `SUELO` de esos fondos.
- [x] `gen_01.py` y `gen_02.py` (método denso, 40 planos cada uno, micro planos, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: báscula, piernas al descruzar, túnel de sangre, rótulos bajo y=1250, fondos distintos, ritmo).
- [x] `motor.calidad` provisional sin ❌ (`calidad-01-provisional.md`, `calidad-02-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los dos temas a `lotes/IDEAS.md` → «Usados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los dos: 133 y 142 palabras (objetivo 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 01: «la afirmación sorprendente no queda dicha hasta el segundo 4,9»: es por la cifra en letra («treinta y ocho millones de millones», 6 palabras que no se pueden acortar sin usar «billones», que no se entiende igual a los dos lados). La negación del gancho («No eres solo tú.», 1 s) ya es la sorpresa, y la cifra sale en pantalla con todos sus ceros en el plano 3.
- 02: «tramo de ≈21 s sin pregunta ni dato» (de «¿Y el hormigueo?» al final): el detector no cuenta términos; ahí van «parestesia», «unos minutos», el consejo y el médico, con acción visual en cada frase (alfileres, reloj de arena, persona que cambia de postura). Se revisa con la voz real.

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-09)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (bacteria enorme nadando · pierna que se cruza) y primeras frases de 4 y 3 palabras.
- **[firme] guiones cortos (130–145)**: 133 y 142 palabras (≈47 y ≈50 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: «millones de millones» en vez de «billones» (y la cifra con sus ceros en pantalla); nada de expresiones solo de España.
- **[tendencia] temas**: 01 Ciencia (67,1 % se queda, el mejor tema etiquetado en esa medida); 02 Cotidiano (tema pedido para el banco).
- 01: gancho de **negación** (65,8 % se queda en YouTube, 3 vídeos; 1.485 vistas medias en TikTok, 8) y estructura **comparación** (gana en % visto: 72,3 %).
- **Experimento del lote: gancho de orden en el 02** («Cruza las piernas.»). «Orden» lleva 68,1 % de «se quedaron viendo» (3 vídeos, pista) y la orden con algo del propio cuerpo («Mira tus uñas.») 80,3 % (1). Aquí la orden es literal y se ve en el fotograma 0 (la pierna se cruza). Se espera > 65 % «se quedaron viendo». Estructura «experimento» (68,1 % se queda).
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Bacteria verde enorme (bacilo) que entra nadando por el túnel del intestino, con el flagelo ondulando | «No eres solo tú.» (4) | universal |
| 02 | Pierna en primer plano que sube y se cruza sobre la otra | «Cruza las piernas.» (3) | universal |

## Matices de las fuentes
- 01 · cifras: el artículo (PLOS Biology 2016) da 3,8·10¹³ bacterias con ≈25 % de error para un hombre de referencia de 70 kg; Science News redondea a «unos 40 billones (30–50)» y el Weizmann a «algo menos de 40» → «unos treinta y ocho millones de millones». Células humanas ≈3,0·10¹³ en las cuatro fuentes. Proporción 1,3:1 → «algo más: más o menos una por cada célula» (rótulo «≈ 1,3 A 1»).
- 01 · «billones»: en las fuentes en inglés es *trillion* (= billón en español). En la voz se dice «millones de millones» y en pantalla la cifra con todos los ceros, para que se entienda igual en España y Latinoamérica.
- 01 · el «diez a uno» sale de la estimación de Thomas Luckey (1972) (artículo, Scientific American, Science News). Science News añade que en 2013 se propuso ya ≈3:1: no se usa.
- 01 · «la mayoría son glóbulos rojos»: el artículo da ≈84 %; Scientific American, «la gran mayoría». «Diminutos»: el Weizmann dice que son al menos 100 veces más pequeños que las células de grasa o de músculo (no se da la cifra).
- 01 · «casi todas en el colon»: artículo («el colon es lo único que aporta de verdad») y Science News (≈39 de ≈40 billones).
- 01 · «unos doscientos gramos»: el artículo («≈0,2 kg») y BioNumbers de Harvard, que lo toma de ese mismo artículo (es una sola medida, no dos independientes). Es para el hombre de referencia de 70 kg.
- 01 · el baño: es una frase de los propios autores («cada deposición *puede* dar la vuelta a la proporción», citada por Science News y Scientific American) → «se puede dar la vuelta». En el inodoro no se enseña nada desagradable.
- 01 · personas del laboratorio: genéricas (no son Sender, Fuchs ni Milo); el científico de 1972 tampoco es Luckey.
- 02 · el mecanismo: KidsHealth dice que pesan más los nervios que la sangre; el Manual MSD y Cleveland Clinic, que la presión reduce la sangre que llega al nervio. La locución dice las dos cosas en orden (aplasta el nervio y estrecha los vasos que le llevan sangre). No se nombra el nervio (MSD: «normalmente el peroneo o el ciático»).
- 02 · cuánto dura: Cleveland Clinic «un par de minutos», NINDS «se va enseguida», KidsHealth «segundos» → «suele pasarse sola en unos minutos».
- 02 · «parestesia»: NINDS y Cleveland Clinic. Cruzar las piernas como causa: NINDS y KidsHealth. Cómo evitarlo (cambiar de postura, mover los pies): KidsHealth; Cleveland Clinic lo da a entender. Cuándo consultar (aparece sin motivo, no se va): Cleveland Clinic. Nada de consejo médico más allá de eso.
- 02 · la pierna en rayos X es un esquema: el nervio y el vaso van dibujados como una línea cada uno, no son anatomía exacta.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 100/100, 02 100/100; sin ❌ ni ⚠ (`calidad-0N-provisional.md`). Con la voz real los cortes se recolocan solos; hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-09-banco-c/generadores/bloques.json 1 lotes/2026-12-09-banco-c --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-c/generadores/bloques.json 2 lotes/2026-12-09-banco-c --sin-contexto
   ```
   → `01-locucion.mp3`, `01-alineacion.json`, `02-locucion.mp3`, `02-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1209c`.
2. **Montaje con la voz** (desde `lotes/2026-12-09-banco-c/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo o alargar el plano.
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02).
4. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-09-banco-c-01-tantas-bacterias-como-celulas_v1.mp4 --md lotes/2026-12-09-banco-c/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-09-banco-c-02-por-que-se-duerme-el-pie_v1.mp4 --md lotes/2026-12-09-banco-c/calidad-02.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "NO ERES SOLO TÚ" --clave "SOLO TÚ" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "POR QUÉ SE DUERME" --clave "DUERME" --salida $DIR/02/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
