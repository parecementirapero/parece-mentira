# Lote 2026-12-10-banco-g — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos). Hecho el 2026-12-10 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **95, 95 y 95/100, sin ❌** (⚠ justificados abajo). Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | El corazón de hielo de Plutón (Sputnik Planitia, nitrógeno, quizá un océano) | 141 (≈50 s) | 786 | 36 | 95/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | Los perros sí ven colores (azul y amarillo; el rojo y el verde les cuestan) | 135 (≈48 s) | 727 | 34 | 95/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | La Estatua de la Libertad era color cobre (pátina verde en 20–30 años) | 136 (≈48 s) | 753 | 35 | 95/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.270 caracteres de ElevenLabs (786 + 727 + 753). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables (estaban en `IDEAS.md` → «Reservados para los bancos 2026-12-10», línea g).

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Ninguno está en `IDEAS.md` → «Usados» (el de los perros que bostezan es otro dato).
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1210g.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo; el bergantín y el mar abierto se cargan por ruta de `2026-12-09-banco-l`): Plutón con su corazón (y el brillo del corazón aparte, para latir), Plutón abierto en cuña con el océano, sonda de dibujo propio (antena de plato, lámina dorada, generador), corte del hielo de nitrógeno con tres celdas, lámpara de lava genérica (2 fotogramas), bloque de hielo de agua, molécula de nitrógeno, dedo con la uña, termómetro frío (`termometro` con el tono girado); perro dorado genérico de perfil (de pie y corriendo en 2 fotogramas) y su cabeza de cerca, perro en gris, pelotas y huesos rojo/azul (y versiones «vista de perro» con un filtro de visión dicrómata), aparato de los tres paneles (azul-azul-amarillo y verde-verde-rojo, y este visto por el perro), galleta, retina de persona (3 conos) y de perro (2), barras de colores (persona y perro), científico genérico (`_pj` de frente, sin `largo`, con `p_de_pie`, 2 poses); la estatua en cobre, marrón oscuro y verde (mismo lienzo, para fundir) y su cara de cerca en los tres tonos, pedestal genérico, moneda de cobre sin letras, dos monedas de canto, corte de la chapa (limpia, oscurecida y con pátina), cajas, oxígeno, sal, bote de pintura; fondos `bg_pluton` (superficie con celdas en perspectiva, Caronte y colinas de hielo), `bg_celdas` (la llanura desde arriba), `bg_parque` (y `_gris`, `_perro`, `_noche` con filtros), `bg_puerto` (puerto genérico de 1886) y `bg_puerto_lluvia`. `comun_1210g.py` = `comun_1209l` (con el `flip` corregido, cambio seco de fotograma) + `SUELO` de los fondos nuevos.
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 34–36 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: colinas de hielo que salían arriba de la pantalla, suelo de Plutón que parecía baldosas → celdas en perspectiva, base blanca bajo los bloques, patas del perro al revés al correr y muy finas, cabeza del perro cortada, flechas del corte de las celdas, cortes de chapa que no se leían sobre el puerto → fondo oscuro, gotas que caían desde el subtítulo, multitud pequeña, panel duplicado con marco, demasiados planos seguidos con el mismo fondo, lectura de rótulos).
- [x] `motor.calidad` provisional sin ❌ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitar la línea g de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 141, 135 y 136 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- Ningún otro aviso (afirmación antes del segundo 4,2, tramos sin dato y frases largas arreglados en el guion).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-10)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (Plutón que entra girando con el corazón latiendo · el perro que corre tras una pelota azul mientras el parque pasa de gris a color · la estatua que sube color cobre y se vuelve verde con un escudo de luz) y primeras frases de 4, 4 y 4 palabras.
- **[firme] guiones cortos (130–145)**: 135–141 palabras (≈48–50 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada solo de España («hierba» en vez de «césped»; «moneda» en vez de un nombre de moneda de un país); cifras grandes en pantalla con su número.
- **[tendencia] Espacio gana** (2.612 vistas medias, 76,2 % visto): el 01 es de Espacio. 02 Ciencia (67,1 % se queda), 03 Histórico (tema del banco).
- Estructuras distintas: 01 **misterio por pistas** (qué es la mancha → de qué está hecha → por qué no tiene cráteres → qué hay debajo), 02 **experimento** (68,1 % se queda: la prueba de los tres paneles), 03 **reconstrucción** (72,3 % visto: cómo era y qué le pasó).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de paradoja en el 03** («El óxido la protege.», 4 palabras). La paradoja tiene pocos datos (931 vistas medias con 3 vídeos; 65,9 % se queda con 1): la hipótesis es que funciona si la contradicción se ve en el fotograma 0 (la estatua color cobre que se vuelve verde mientras un escudo de luz la envuelve) y se resuelve enseguida («Esta estatua era color cobre.» antes del segundo 3). Lo demás como los que mejor van (Histórico, reconstrucción, 136 palabras). Se espera > 65 % «se quedaron viendo».
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Plutón enorme que entra girando, con el corazón blanco latiendo y brillando | «Plutón tiene un corazón.» (4) | universal |
| 02 | Un perro que corre a pantalla grande tras una pelota azul que bota, y el parque gris que se llena de color | «Tu perro ve colores.» (4) | universal |
| 03 | La Estatua de la Libertad, enorme, que sube color cobre y se vuelve verde con un escudo de luz | «El óxido la protege.» (4) | universal |

## Matices de las fuentes
- 01 · tamaño: «más de 1.000 km» (JHU), lóbulo oeste de 1.000 km (PBS), ≈1.400 × 1.200 km (Wikipedia) → «unos mil kilómetros».
- 01 · temperatura: media de −232 °C, entre −226 y −240 °C (NASA Science) → «unos doscientos treinta grados bajo cero».
- 01 · composición: sobre todo nitrógeno, con algo de monóxido de carbono y metano (Wikipedia; NASA Science: «llanuras de nitrógeno congelado»). «El mismo gas que respiras» = el nitrógeno es la mayor parte del aire (dato básico; no se da el porcentaje).
- 01 · celdas: 16–48 km (NASA, 2016) y ≈33 km de media (Wikipedia) → «unos treinta kilómetros». Velocidad: «unos centímetros al año, lo que crecen las uñas» (NASA, 2016); Wikipedia da un modelo de ≈14 cm al año → se dice «unos centímetros», sin cifra. «Lámpara de lava»: la comparación es de la propia NASA.
- 01 · «no tiene cráteres»: NASA Science (llanuras sin cráteres) y NASA 2016 (la superficie se renueva cada ≈500.000 años; celdas de menos de un millón de años).
- 01 · lo que flota: las **colinas** de hielo de agua (de uno a varios km de ancho) flotan en el nitrógeno y se mueven como icebergs (NASA JPL, JHU). Las montañas grandes del borde (2–3,4 km de alto) no flotan: por eso la locución dice «colinas» y no da su altura. En el vídeo son bloques genéricos.
- 01 · océano: hipótesis (Nimmo y otros, Nature 2016); los propios autores dicen que no es seguro (PBS) → «quizá se esconde». Fecha: paso más cercano el 14 de julio de 2015 (NASA). La sonda del vídeo es un dibujo propio y simplificado.
- 02 · el mito: un manual de 1937 (AKC) y un libro de los años cuarenta (Scientific American) → «se creyó durante décadas», sin nombres.
- 02 · la prueba de Neitz: tres paneles de luz, dos iguales y uno distinto, premio si tocaba el distinto (Psychology Today, Stanley Coren); 1989 y resultado (Scientific American; PetMD cita Neitz, Geist y Jacobs, 1989). Scientific American lo sitúa en la Universidad de California en Santa Bárbara (AKC lo nombra ya en la de Washington): no se nombra la universidad. «Varios perros»: las fuentes no dan el número. El científico del vídeo es genérico (no es un retrato).
- 02 · colores: dos tipos de conos frente a tres (las cinco fuentes); azul y amarillo bien; rojo y verde como marrones o grises (PetMD, AKC; Psychology Today: el rojo, marrón grisáceo muy oscuro). La pelota roja en la hierba: McGill y AKC. Poca luz y movimiento: Scientific American, McGill, PetMD. Kasparson y otros (2013) confirma que los perros usan el color.
- 02 · las imágenes «como lo ve el perro» son una aproximación con un filtro de daltonismo rojo-verde (no una simulación exacta).
- 03 · grosor: 3/32 de pulgada (≈2,4 mm), «el grosor de dos monedas juntas» (NPS, Copper Development Association).
- 03 · color original: marrón rojizo brillante, como una moneda de cobre (History, Mental Floss). Inaugurada el 28 de octubre de 1886 en Nueva York.
- 03 · cuánto tardó: pátina completa hacia 1906, ≈20 años (ACS); verde a medias en 1910 y del todo hacia 1920, ≈30 años (History, Mental Floss) → «en unos veinte o treinta años». «Primero se oscureció»: ACS (cuprita y tenorita negra) y Mental Floss (marrón más oscuro).
- 03 · por qué: aire con azufre, lluvia y sal del puerto (ACS; History: aire, agua salada y contaminación). La pátina protege el cobre (ACS, History, Mental Floss, CDA: tras 100 años solo había perdido ≈5 %).
- 03 · 1906: el Congreso apartó 62.000 dólares para pintarla y se abandonó entre protestas («sacrilegio») (History, Mental Floss) → «se propuso pintarla, y mucha gente protestó». La multitud del vídeo es genérica.
- 03 · el viaje: 350 piezas en más de 200 cajas, en un barco de la marina francesa, 1885 (History, Mental Floss). El barco real era una fragata de vapor y vela; en el vídeo es el bergantín genérico de banco-l (no se nombra el barco). La estatua, el pedestal y el puerto son dibujo propio y simplificado (sin texto en la tablilla ni marcas).

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 95/100, 02 95/100, 03 95/100; ningún ❌ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Avisos que quedan:
- Los tres · «ritmo poco variado» (0,42, 0,44 y 0,45 frente a 0,45): depende de los tiempos provisionales; con la voz real los cortes se recolocan. Probado añadir un micro plano más: bajaba la variación o dejaba un rótulo sin tiempo de lectura, así que se quitó.
- 03 · «mismo fondo 13 s» (ℹ): es el puerto, con insertos (cara de cerca, moneda, cortes de la chapa, mar abierto) y cada plano cambia de encuadre, sujeto y color.
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla).

## Lo que no quedó del todo bien
- El perro es correcto pero algo rígido (patas en tubo, muslos marcados); se lee bien como perro dorado genérico.
- La estatua es una silueta sencilla y estrecha (de lejos se reconoce; de cerca la cara es esquemática).
- Plutón se ve plano de cerca (el corazón es una forma lisa con poco relieve).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-10-banco-g/generadores/bloques.json 1 lotes/2026-12-10-banco-g --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-g/generadores/bloques.json 2 lotes/2026-12-10-banco-g --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-g/generadores/bloques.json 3 lotes/2026-12-10-banco-g --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1210g`.
2. **Montaje con la voz** (desde `lotes/2026-12-10-banco-g/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo o alargar el plano. La primera vez genera todo el arte anterior (≈500 piezas) en `$DIR/0N/_svg_lote` (y el bergantín de banco-l); después solo las piezas nuevas.
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02 y 03).
4. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-10-banco-g-01-corazon-pluton_v1.mp4 --md lotes/2026-12-10-banco-g/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-10-banco-g-02-perros-ven-colores_v1.mp4 --md lotes/2026-12-10-banco-g/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-10-banco-g-03-libertad-cobre_v1.mp4 --md lotes/2026-12-10-banco-g/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "PLUTÓN TIENE CORAZÓN" --clave "CORAZÓN" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "TU PERRO VE COLORES" --clave "COLORES" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "ERA COLOR COBRE" --clave "COBRE" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de paradoja si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
