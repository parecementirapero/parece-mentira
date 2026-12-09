# Lote 2026-12-09-banco-l — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos). Hecho el 2026-12-09 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador). Temas reservados en `IDEAS.md` → «Reservados para los bancos 2026-12-09-d … m» (l)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **96, 96 y 96/100, sin ❌** (⚠ justificados abajo). Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | Por qué explotan las palomitas (agua, vapor, ≈180 °C, la pata de almidón, el «pop») | 141 (≈50 s) | 752 | 40 | 96/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | Los elefantes no pueden saltar (siempre una pata en el suelo) | 145 (≈51 s) | 841 | 36 | 96/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | El Mary Celeste (1872, sin nadie a bordo) | 141 (≈50 s) | 778 | 35 | 96/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.370 caracteres de ElevenLabs (752 + 841 + 778). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables.

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Ninguno está en `IDEAS.md` → «Usados» (los hipopótamos salen en una sola frase de comparación, como se pidió).
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1209l.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo): grano de maíz (dorado y al rojo), grano en corte con la gota de agua y con el vapor que empuja, grano que revienta, tres palomitas (una con la «pata» de almidón), olla, placa al rojo, manómetro, cuenco de palomitas, nube de vapor; elefante africano de perfil (2 fotogramas de paso) y en radiografía con los huesos en columna, hipopótamo corriendo con las 4 patas en el aire (2 fotogramas), pata de elefante en corte (huesos de puntillas y cojín del talón), muelle, columna; bergantín de dos palos (velas puestas y medio recogidas, sin nombre ni bandera), bote salvavidas, barril, baúl con ropa, sacos y cajas de comida, muñeca de trapo, bomba de achique (entera y desmontada), carta náutica del Atlántico sin texto, bustos genéricos del capitán y su mujer (`busto` de frente, `_pj` sin `largo`), tres marineros (`p_de_pie`); fondos `bg_fogon`, `bg_laboratorio`, `bg_sabana`, `bg_cubierta`, `bg_bodega`, `bg_mar_abierto`, `bg_camarote`. `comun_1209l.py` = `comun_1209a` + `SUELO` de los fondos nuevos y **`flip` corregido** (antes fundía los fotogramas en vez de cambiarlos en seco: con fotogramas lentos, como el paso del elefante, se veían dos pares de patas a medias).
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 35–40 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: grano con forma de grano y no de huevo, patas del elefante fantasma por el `flip`, el hipopótamo «nadando» en el Nilo → al amanecer en tierra, flecha de «PESO» tapada por el rótulo, rótulos sin tiempo de lectura, contador «1872» encima de «MARY CELESTE», cuna moderna cambiada por una muñeca de trapo, latas modernas fuera, más fondos distintos).
- [x] `motor.calidad` provisional sin ❌ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres.
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitar la «l» de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 141, 145 y 141 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 02: «ℹ Pocos datos concretos (8)»: el tema es de mecanismo (columnas, tobillos, puntillas), no de cifras; cada frase tiene su imagen.
- Ningún otro aviso (afirmación antes del segundo 4,2 y tramo sin dato del 02 arreglados en el guion).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-09)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (el grano al rojo que tiembla y revienta · el elefante que avanza pisando fuerte · el barco enorme que cabecea mientras la cámara se acerca) y primeras frases de 5, 5 y 4 palabras.
- **[firme] guiones cortos (130–145)**: 141–145 palabras (≈50–51 s).
- **[firme] Latinoamérica 75 %**: «palomita» con sus variantes dichas en la locución (pochoclo, canchita) y en el comentario fijado (cotufas); «resortes» en vez de «muelles»; «ochenta personas» en vez de «coches»; nada solo de España.
- **[tendencia]** Temas: 01 Cotidiano, 02 Ciencia (67,1 % se queda), 03 Misterio (temas pedidos para el banco).
- Estructuras distintas: 01 **experimento** (68,1 % se queda: la cámara rápida de 2015), 02 **comparación** (gana en % visto, 72,3 %: elefante frente al hipopótamo y a un muelle), 03 **misterio por pistas** (lo que hay, lo que falta, la pista).
- 01 gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos); 02 gancho de **negación** («Un elefante no puede saltar.»: 65,8 % se queda, 1.485 vistas en TikTok).
- **Experimento del lote: gancho de orden en el 03** («Sube a este barco.», 4 palabras, segunda persona). «Orden» va bien en «se quedan» (68,1 %, 3 vídeos) y en TikTok (1.833 vistas, 3) pero flojo en % visto (58,6 %). Hipótesis: con una orden literal que se ve en el fotograma 0 (la cámara se acerca al barco como si subiéramos) y un misterio por pistas que va «guiando» al espectador («Baja a la bodega», «¿qué falta?»), se mantiene el «se quedan» y sube el % visto. Lo demás como en los que mejor van (≈141 palabras, alcance universal). Se espera > 65 % «se quedaron viendo» y > 60 % visto.
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Un grano de maíz enorme, al rojo, que tiembla sobre el fuego y revienta en palomita con un fogonazo | «Explota a ciento ochenta grados.» (5) | universal |
| 02 | Un elefante enorme que avanza pisando fuerte, levanta polvo y no despega ninguna pata de la línea roja del suelo | «Un elefante no puede saltar.» (5) | universal |
| 03 | Un bergantín enorme que cabecea en mar abierto mientras la cámara se le acerca | «Sube a este barco.» (4) | universal |

## Matices de las fuentes
- 01 · 180 °C: el estudio (Virot y Ponomarenko, J. R. Soc. Interface 2015) da 34 % de granos reventados a 170 °C y 96 % a 180 °C (PMC, IFLScience, Physics Today) → «hacia los ciento ochenta grados».
- 01 · «un poquito de agua»: ≈20 mg por grano (PMC); que hierve dentro y la cáscara aguanta «como una olla a presión»: IFLScience (la presión crítica, ≈10 bar, solo la da el artículo: no se dice la cifra).
- 01 · la cámara: 2.900 imágenes por segundo (PMC, IFLScience) → «casi tres mil». «Dos físicos de Francia»: los autores trabajaban en la École Polytechnique y la Universidad de Grenoble; las personas del vídeo son genéricas.
- 01 · el giro: ≈490° frente a ≈300° del salto mortal de un gimnasta (IFLScience) → «girando más que una gimnasta», sin cifra. El «pop» es el vapor que escapa y hace resonar el grano, no la cáscara al romperse (PMC, IFLScience, Physics Today; el artículo lo presenta como su explicación, apoyada por sus medidas).
- 01 · nombres: palomitas (España, México), pochoclo (Argentina), canchita (Perú); cotufas (Venezuela) solo en el comentario fijado.
- 02 · «siempre al menos una pata en el suelo»: Live Science (Hutchinson, RVC), Nature News 2007 y Futura-Sciences. Velocidad: ≈24 km/h (Live Science, Nature: los más atléticos de un estudio tailandés; Futura ≈25 km/h).
- 02 · peso: Britannica 4.500–6.100 kg (sabana), Futura 2,5–6 t, Smithsonian hasta ≈7 t → «puede pesar seis toneladas». «Como ochenta personas juntas» es una comparación nuestra (≈75 kg por persona).
- 02 · «los huesos bajan rectos»: Smithsonian («all the bones are pointed straight down»); «patas como pilares/columnas»: Futura y Smithsonian. Tobillos poco flexibles y músculos débiles en la parte baja de la pata: Live Science (Hutchinson) y Futura.
- 02 · «de puntillas, sobre un cojín que hace de tacón»: Science News (2016) e IFLScience (almohadilla gruesa bajo el talón, «tacones de serie»); Smithsonian también dice «casi de puntillas».
- 02 · «al caer podría romperse una pata»: Live Science y Futura (una mala caída podría lisiarlo). Futura añade que no hay un estudio que pruebe del todo por qué no saltan: por eso se cuenta como lo que lo explica, sin «los científicos han demostrado».
- 02 · hipopótamo: Futura (hipopótamos, rinocerontes y caballos tienen fase en el aire) y el estudio del RVC de 2024 ya usado en el lote 2026-11-20-manana; aquí solo una frase de comparación.
- 03 · fecha del hallazgo: 4 de diciembre (RMG, fecha de a bordo) o 5 de diciembre de 1872 (Smithsonian, Britannica, HISTORY) → «en diciembre de mil ochocientos setenta y dos», sin día.
- 03 · personas: diez (Smithsonian, Britannica, RMG: el capitán, su mujer, su hija de dos años y siete tripulantes); HISTORY dice once → se usa diez.
- 03 · barriles: «≈1.700» (RMG, Britannica, HISTORY) y 1.701 (Smithsonian), casi intactos (nueve vacíos, de roble rojo poroso: Smithsonian) → «mil setecientos barriles de alcohol, casi todos intactos». Comida y agua para seis meses: Smithsonian y HISTORY. Pertenencias en su sitio: RMG, Smithsonian, Britannica.
- 03 · el bote: faltaba (todas las fuentes). Último apunte: 25 de noviembre, a la vista de la isla de Santa María, Azores (Smithsonian, HISTORY, Britannica, RMG).
- 03 · la pista: agua en la bodega (≈1 m: Smithsonian; «más de 3 pies»: Britannica) y una bomba desmontada (RMG, Smithsonian). La hipótesis de que el capitán creyó que se hundían y ordenó abandonar el barco es la «más probable» para Britannica y la que propone el estudio citado por Smithsonian → «Quizá…». Nada de motín, piratas ni violencia (las fuentes los descartan y no se mencionan).
- 03 · «nunca se supo nada» del bote: nadie lo encontró (Britannica habla de un posible accidente en el bote, sin pruebas). El barco «siguió navegando solo»: se encontró a ≈400 millas al este de las Azores, unas 500 millas más allá del último apunte (HISTORY, Smithsonian). Los retratos, los marineros y la muñeca son genéricos (no son retratos de las personas reales); el barco del vídeo no lleva nombre ni bandera.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 96/100, 02 96/100, 03 96/100; ningún ❌ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Aviso que queda:
- «Pocos fondos distintos» (01: 4, 02: 5, 03: 5): son temas de un solo sitio (la cocina, la sabana, el barco); se alternan con insertos (laboratorio, ciudad de noche, estadio, amanecer, playa, estudio antiguo) y cada plano cambia de encuadre, sujeto y acción.
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla). En la hoja, los cortes con `"entrada": "corte"` a veces se ven a medio fundir justo en el límite entre planos: es el fotograma de la transición, no una pieza transparente.

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-09-banco-l/generadores/bloques.json 1 lotes/2026-12-09-banco-l --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-l/generadores/bloques.json 2 lotes/2026-12-09-banco-l --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-l/generadores/bloques.json 3 lotes/2026-12-09-banco-l --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1209l`.
2. **Montaje con la voz** (desde `lotes/2026-12-09-banco-l/generadores/` del repo):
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
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-09-banco-l-01-palomitas_v1.mp4 --md lotes/2026-12-09-banco-l/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-09-banco-l-02-elefantes-no-saltan_v1.mp4 --md lotes/2026-12-09-banco-l/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-09-banco-l-03-mary-celeste_v1.mp4 --md lotes/2026-12-09-banco-l/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "POR QUÉ EXPLOTAN" --clave "EXPLOTAN" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "NO PUEDE SALTAR" --clave "SALTAR" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "NO HAY NADIE" --clave "NADIE" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de orden si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
