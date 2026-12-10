# Lote 2026-12-10-banco-b — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos). Hecho el 2026-12-10 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **100, 100 y 100/100, sin ❌ ni ⚠**. Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | La Estación Espacial está cayendo todo el rato (caída libre y el cañón de Newton) | 141 (≈50 s) | 803 | 34 | 100/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | El perezoso baja del árbol una vez por semana | 137 (≈49 s) | 729 | 33 | 100/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | El déjà vu | 142 (≈50 s) | 792 | 40 | 100/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.330 caracteres de ElevenLabs (803 + 729 + 792). Ningún tema se cambió: los tres son los reservados para este banco en `IDEAS.md` y se pudieron verificar con dos o más fuentes fiables.

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Los tres están en `IDEAS.md` → «Reservados» (b) y ninguno en «Usados». El 01 no repite el eje del vídeo de los dieciséis amaneceres (2026-11-20-tarde): aquí el dato es la caída libre y no se mencionan los amaneceres.
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (mismas claves que el banco-a, con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1210b.py` (carga `ilus_1203t.generar` por ruta, más `hoja` del banco-j y `estomago` del banco-m también por ruta, y añade solo piezas nuevas con el acabado del vídeo largo): Estación Espacial genérica vista desde arriba (paneles ámbar, módulos, radiadores, brazo; sin banderas ni logotipos), Tierra entera con nubes y lado de noche, cañón antiguo con cureña, bala, montaña con cima plana, llama de motor; perezoso de tres dedos abrazado al tronco (2 fotogramas para trepar, normal y verde de algas), perezoso colgado de una rama (normal y verde), tronco con musgo y liana, rama de hojas duras, jaguar de perfil con rosetas, polilla (2 fotogramas de aleteo), huevecillos, pelo de cerca (limpio y con algas); estudiante genérica (`busto` de frente en tres gestos y `p_de_pie`; `_pj` sin `largo`), gafas de realidad virtual, dos salas virtuales con el mismo reparto y objetos distintos (patio y museo), escáner de resonancia; fondos `bg_interior_estacion`, `bg_selva`, `bg_selva_noche`, `bg_dosel`, `bg_suelo_selva`, `bg_virtual`. `comun_1210b.py` = `comun_1209a` con el `flip` corregido de `comun_1209l` (fotogramas en seco, sin fundirse) + `SUELO` de los fondos nuevos.
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 33–40 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: Estación tapada por los rótulos de «400 KM», «GRAVEDAD» y el cierre; persona encima de la báscula; ciudad moderna detrás del cañón de Newton → amanecer de colinas; rótulos del dibujo de Newton fuera de la franja del subtítulo; perezoso y polilla más grandes en el plano de los huevos; el perezoso sobre la báscula; cara del jaguar en el micro; brillo de la frente que no se veía; rótulos del 03 que pisaban el subtítulo; más fondos en el 02 (dosel, suelo de la selva, amanecer) y más densidad; ritmo del 03).
- [x] `motor.calidad` provisional sin ❌ ni ⚠ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres.
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitar la línea «b» de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 141, 137 y 142 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 02 · «Pocos datos concretos detectados (5 entre cifras y nombres propios)» (ℹ): el detector solo cuenta cifras y nombres; el guion tiene 11 imágenes distintas (semana, tres dedos, hojas, energía, la mitad, un mes, el tronco, una quinta parte, jaguares, la mitad de las muertes, polillas, huevos, algas).
- Ningún otro aviso (afirmación sorprendente antes del segundo 3,5 y frases largas arreglados en el guion).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-10)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (la Estación Espacial enorme que cae hacia el borde de la Tierra · un perezoso enorme que baja por el tronco · la cara de una chica y su «copia» translúcida que se le junta) y primeras frases de 4, 4 y 5 palabras.
- **[firme] guiones cortos (130–145)**: 137–142 palabras (≈49–50 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada de expresiones solo de España («ir al baño», «hacer su visita», «kilos» y «jaguares» se entienden igual a los dos lados; los jaguares son de América); cifras grandes en pantalla con su número.
- **[tendencia] Espacio gana** (2.612 vistas medias, 76,2 % visto): el 01 es de Espacio. 02 Ciencia (67,1 % se queda), 03 Cotidiano (tema pedido para el banco).
- Estructuras distintas: 01 **comparación** (gana en vistas, 2.926, y en % visto, 72,3 %: 100 % frente a 90 %, 100 kg frente a 90, la bala que cae cerca, lejos y alrededor), 02 **misterio por pistas** (¿por qué se arriesga? → la pista del pelo), 03 **experimento** (68,1 % se queda: el pueblo virtual y el escáner).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de NEGACIÓN en el 03** («No lo has vivido antes.», 5 palabras). Hasta hoy «negación» tiene pocos datos en YouTube (65,8 % se queda con 3 vídeos; 2.233 vistas con 6) y va bien en TikTok (1.567 vistas medias, 8). La hipótesis es que la negación funciona cuando contradice algo que el espectador está sintiendo (el déjà vu lo ha sentido casi todo el mundo) y va con un dibujo literal en el fotograma 0 (la cara y su «copia» que se junta). Lo demás como los que mejor van (estructura de experimento, 142 palabras). Se espera > 65 % «se quedaron viendo». Si se abre el experimento en `estadisticas/experimentos/`, el 03 lleva `experimento=<id>` en la ficha.
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | La Estación Espacial enorme cae hacia el borde azul de la Tierra, con rachas hacia arriba y una flecha roja | «Está cayendo ahora mismo.» (4) | universal |
| 02 | Un perezoso enorme baja por el tronco, brazo tras brazo | «Una vez por semana.» (4) | universal |
| 03 | La cara de una chica sorprendida y su «copia» translúcida que se le junta (lo que vive y lo que le parece recuerdo) | «No lo has vivido antes.» (5) | universal |

El 03 es el que cumple más justo la regla (una cara no es «un objeto que cae»): por eso la cara entra moviéndose con su copia desplazada que se le funde encima, la cámara empuja y hay anillos de luz; es la imagen literal del déjà vu.

## Matices de las fuentes
- 01 · gravedad: ≈90 % de la de la superficie a la altura de la Estación (NASA, JAXA). «Una persona de cien kilos pesaría noventa»: NASA lo dice en libras (100 → 90); la proporción es la misma.
- 01 · altura: «200–250 millas» (NASA) ≈ 320–400 km; la Estación vuela hoy hacia los 400–420 km (ya usado en el lote 2026-11-20-tarde) → «unos cuatrocientos kilómetros».
- 01 · velocidad: ≈17.500 mph (NASA) ≈ 28.000 km/h ≈ 7,8 km/s; órbita baja ≈7,9 km/s (UNLV) → «casi ocho kilómetros por segundo».
- 01 · Newton: el cañón en lo alto de una montaña y la caída que sigue la curva de la Tierra (Smithsonian NASM, UNLV), en los *Principia*, 1687 (los dos). En el dibujo la montaña es exagerada, como en el de Newton. El Newton del vídeo es el busto genérico de la biblioteca (no es un retrato).
- 01 · «roza el aire, pierde altura»: rozamiento con la alta atmósfera, ≈90 m al día (Smithsonian NASM) o ≈100 m al día (ESA); «unos motores la vuelven a subir»: naves de carga y el módulo Zvezda (Smithsonian NASM), Progress y Cygnus, y Dragon en pruebas (NASA). Sin cifra ni nombres en la locución.
- 01 · la Estación dibujada es genérica (sin banderas ni logotipos); los astronautas no son nadie real.
- 02 · «una vez por semana»: Live Science, National Geographic, Smithsonian's National Zoo, The Nature Conservancy y Sloth Conservation Foundation. Se dice del **perezoso de tres dedos** (el de dos dedos lo hace solo a veces: National Geographic).
- 02 · «menos de la mitad de lo normal para su tamaño»: 40–45 % de lo esperado para su peso (Smithsonian's National Zoo); «metabolismo excepcionalmente bajo» (San Diego Zoo). La cifra exacta solo la da una fuente; la locución dice «menos de la mitad», sin número.
- 02 · «hasta un mes»: una hoja puede tardar hasta 30 días (Sloth Conservation Foundation) y «más de un mes» (San Diego Zoo).
- 02 · «una quinta parte de su peso»: ≈1/5 (The Nature Conservancy) y «hasta el 30 %» (Sloth Conservation Foundation) → se dice la cifra más prudente.
- 02 · «cerca de la mitad de las muertes ocurren en ese viaje»: «más de la mitad de las muertes son por depredadores en esos viajes» (National Geographic, estudio de Pauli et al.) y «≈50 % de los que bajan» (The Nature Conservancy) → «cerca de la mitad». Jaguares: The Nature Conservancy (Live Science nombra al águila harpía); en la locución solo «los jaguares».
- 02 · polillas que ponen sus huevos en los excrementos al pie del árbol y cuyas crías vuelven volando al pelo (National Geographic, The Nature Conservancy, Live Science); más polillas ↔ más nitrógeno ↔ más algas (Pauli et al., 2014). Es una **hipótesis** (National Geographic recoge dudas: nadie ha visto al perezoso comer las algas, y Sloth Conservation Foundation dice que no aparecen en su aparato digestivo) → la locución dice «los científicos tienen una pista» y no afirma que se coma las algas. Que las algas lo camuflan: Smithsonian's National Zoo y San Diego Zoo.
- 02 · tono: «ir al baño», «hacer su visita»; en pantalla no se ve nada escatológico (la báscula y los huevecillos sobre la hojarasca).
- 03 · cuántos: «unas dos terceras partes» (Live Science; ScienceDaily: «aproximadamente dos tercios», y entre el 60 y el 80 %). Frontiers for Young Minds da un rango del 30 al 100 % según la encuesta → «unas dos de cada tres».
- 03 · edad: más frecuente entre los 15 y los 25 años y cada vez menos (Frontiers for Young Minds); menos frecuente con la edad (Live Science).
- 03 · «ya visto»: Frontiers for Young Minds.
- 03 · el pueblo virtual: Anne Cleary, Colorado State University, 2012; estudiantes universitarios con gafas de realidad virtual; escenas con los objetos en las mismas posiciones pero distintos (Scientific American, Live Science). En la locución, «una psicóloga» sin nombre. Las salas dibujadas (patio y museo) imitan el ejemplo que da Scientific American (estatua del museo en el sitio de la planta del patio).
- 03 · Escocia: Akira O'Connor, Universidad de St Andrews, 2016; resonancia magnética; se activaban zonas frontales (corteza prefrontal medial), no las de la memoria (ScienceAlert, Live Science). Estudio pequeño (21 personas) y preliminar → «quizá». «Zonas de la frente que revisan la memoria» es la explicación de los autores (comprobar los recuerdos y resolver conflictos de memoria: Live Science, ScienceAlert, Frontiers for Young Minds).
- 03 · «falsa familiaridad»: la sensación de familiaridad sin recuerdo (Scientific American, Live Science).
- 03 · la estudiante y las personas son genéricas.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 100/100, 02 100/100, 03 100/100; ningún ❌ ni ⚠ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Con la voz real los cortes se recolocan solos: hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla). Ojo con el ritmo del 03 (variación 0,47, justo por encima de 0,45): si con la voz baja, quitar un golpe o un micro plano.

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-10-banco-b/generadores/bloques.json 1 lotes/2026-12-10-banco-b --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-b/generadores/bloques.json 2 lotes/2026-12-10-banco-b --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-b/generadores/bloques.json 3 lotes/2026-12-10-banco-b --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1210b`.
2. **Montaje con la voz** (desde `lotes/2026-12-10-banco-b/generadores/` del repo):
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
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-10-banco-b-01-estacion-cayendo_v1.mp4 --md lotes/2026-12-10-banco-b/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-10-banco-b-02-perezoso-semana_v1.mp4 --md lotes/2026-12-10-banco-b/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-10-banco-b-03-deja-vu_v1.mp4 --md lotes/2026-12-10-banco-b/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "ESTÁ CAYENDO" --clave "CAYENDO" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "UNA VEZ POR SEMANA" --clave "UNA VEZ" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "NO LO HAS VIVIDO" --clave "NO" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de negación si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
