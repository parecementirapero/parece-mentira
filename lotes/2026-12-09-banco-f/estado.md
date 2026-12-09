# Lote 2026-12-09-banco-f — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos). Hecho el 2026-12-09 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **91, 91 y 100/100, sin ❌** (⚠ justificados abajo). Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | El eclipse perfecto (Sol 400 veces más grande y 400 veces más lejos) | 136 (≈48 s) | 795 | 38 | 91/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | El corazón del colibrí (1.200 latidos por minuto; letargo nocturno) | 139 (≈49 s) | 824 | 40 | 91/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | El triángulo de las Bermudas no es más peligroso | 134 (≈48 s) | 816 | 33 | 100/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.435 caracteres de ElevenLabs (795 + 824 + 816). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables. «La Luna se aleja» (ya usado, lote 2026-11-15-tarde) sale en el 01 solo como remate breve (una frase y un plano).

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Eran los temas reservados para este banco en `IDEAS.md`; ninguno está en «Usados».
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1209f.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo; reutiliza por ruta tres piezas del banco-a: `corazon`, `huracan`, `bg_mar_arriba`): Sol de cerca con granulación, manchas y protuberancias (`sol_disco`), Luna oscura (`luna_negra`, sin grano para que sea negra de verdad; `luna_ceniza` con luz cenicienta), corona (los tres con el mismo radio: mismo `ancho` → mismo tamaño aparente), Mercurio, Venus, Fobos, Deimos, persona de perfil mirando al cielo con gafas de eclipse y sin ellas (`_pj` + `figura`, vista perfil); colibrí de perfil en vuelo (alas en 2 fotogramas), colibrí en letargo (plumas ahuecadas, pico arriba, ojo cerrado) y con escarcha, flor tubular roja, busto de una persona en reposo (`busto` de frente, `_pj` sin `largo`); buque de carga y avión genéricos (sin letras, banderas ni logotipos), revista de bolsillo de 1964 (sin texto), póliza con sello, lupa, guardacostas genérico (`p_de_pie`, uniforme sin insignias); fondos `bg_paisaje_dia`, `bg_paisaje_eclipse`, `bg_jardin`, `bg_andes_noche`, `bg_atlantico` (mapa dibujado sin letras), `bg_mar_abierto`, `bg_mar_tormenta`. `comun_1209f.py` = `comun_1209a` + `SUELO` de los fondos nuevos.
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 33–40 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: la Luna salía gris por el grano de textura, rótulos de unidad diminutos en los contadores, el triángulo salía curvo (ahora tres lados rectos), dos lunas en el cielo de los Andes, colibrí cortado en el fotograma 0, rótulos que pisaban la franja del subtítulo, etiquetas de las barras que se solapaban, zoom < 1 en un plano, más fondos distintos en el 01).
- [x] `motor.calidad` provisional sin ❌ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 136, 139 y 134 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- Ningún otro aviso (afirmación antes del segundo 4,2, tramos sin dato y frases largas arreglados en el guion).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-09)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (el Sol con la Luna que ya le entra por delante · un colibrí enorme batiendo las alas · un buque que cruza un triángulo de neón) y primeras frases de 4, 5 y 4 palabras.
- **[firme] guiones cortos (130–145)**: 134–139 palabras (≈48–49 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada de expresiones solo de España; los Andes de Perú en el 02 y Florida/Puerto Rico en el 03 son referencias cercanas para Latinoamérica; cifras grandes en pantalla con su número.
- **[tendencia] Espacio gana** (2.630 vistas medias, 75 % visto): el 01 es de Espacio. 02 Ciencia (67,1 % se queda), 03 Misterio (tema pedido para el banco).
- Estructuras distintas: 01 **comparación** (gana en % visto, 72,3 %: Sol y Luna, ×400 y ×400), 02 **reconstrucción** (gana en vistas y en «se quedan», 68,2 %: un día y una noche del colibrí, del vuelo al letargo y al amanecer), 03 **misterio por pistas** (64,5 % se queda: la fama, los datos, los seguros, el tráfico).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de paradoja en el 03** («¿Un misterio sin misterio?», 4 palabras). Hasta hoy «paradoja» tiene muy pocos vídeos (65,9 % se queda con 1 vídeo; 1.379 vistas medias con 2), así que no se sabe si funciona; los anteriores eran preguntas largas. Aquí es corta y se ve en el fotograma 0 (un buque cruza tan tranquilo el triángulo famoso). Lo demás como los que mejor van (gancho corto, 134 palabras, «misterio por pistas» con cifras y años). Se espera ≥ 65 % «se quedaron viendo»; si sale por debajo de 60 %, la paradoja no compensa frente al dato.
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | El Sol enorme, con la Luna oscura que ya le está entrando por delante; lo tapa justo y se abre la corona | «Cuatrocientas veces más grande.» (4) | universal |
| 02 | Un colibrí enorme batiendo las alas delante de una flor, con el corazón brillando y un electro lleno de picos | «Mil doscientos latidos por minuto.» (5) | universal |
| 03 | Un buque de carga enorme que cruza tan tranquilo por dentro de un triángulo de neón sobre el mar | «¿Un misterio sin misterio?» (4) | universal |

## Matices de las fuentes
- 01 · «400 y 400»: Space.com, Scientific American y EarthSky dan las dos cifras («unas cuatrocientas veces»); con valores medios son ≈400 (diámetros 1.392.000 / 3.474 km) y ≈389 (distancias 149,6 M / 384.400 km). Por eso «unas cuatrocientas»: la coincidencia no es exacta y por eso también hay eclipses anulares (Space.com: cuando la Luna está más lejos → anillo).
- 01 · «se aleja casi cuatro centímetros»: 3,8 cm al año (Sky & Telescope, Scientific American: 1,5 pulgadas) y ≈4 cm (EarthSky). Es el dato del vídeo «La Luna se aleja» (lote 2026-11-15-tarde): aquí solo una frase.
- 01 · fecha: las fuentes no coinciden. Scientific American: dentro de ≈620 millones de años solo habrá anulares. Sky & Telescope (cálculo de Meeus): hacia 620 millones de años empiezan a fallar y el último total sería dentro de ≈1.200 millones. Space.com dice «unas decenas de millones de años» (estimación suelta de un divulgador; no se usa). Por eso la locución dice «dentro de unos seiscientos millones de años, empezará a quedarse pequeña» (no «nunca más»).
- 01 · otros planetas: «ningún otro planeta rocoso» tiene las proporciones (Scientific American): Mercurio y Venus no tienen lunas y las dos de Marte (Fobos y Deimos) solo dan eclipses parciales. Se limita a «rocoso» porque en los planetas gigantes sí hay lunas que tapan el Sol. «Hemos llegado justo a tiempo» es una frase nuestra de remate (los eclipses totales han sido posibles durante mucho tiempo antes de nosotros; no se afirma lo contrario).
- 01 · «aparece la corona, que normalmente no vemos»: lo básico de cualquier eclipse total (el brillo del disco la tapa). La persona es genérica.
- 02 · latidos: ≈1.200 por minuto de día/en actividad (Science News, Smithsonian, SN Explores), 1.260 en el colibrí garganta azul (National Geographic) y 500–1.200 según la actividad, a tope en vuelo (Birds & Blooms) → «mil doscientos… cuando vuela». «Unas veinte veces cada segundo» es la cuenta (1.200 / 60). Persona en reposo: ≈72 (Birds & Blooms) → «unas setenta».
- 02 · letargo: corazón hasta 40 latidos por minuto (Science News, Smithsonian, SN Explores), 50 (Birds & Blooms) y 50–180 (National Geographic) → «hasta unos cuarenta». Energía: hasta un 95 % menos (Science News, Universidad de Toronto, Birds & Blooms). Temperatura de ≈40 °C (Science News) o 107 °F ≈ 42 °C (National Geographic) → «desde unos cuarenta grados».
- 02 · 3,26 °C: colibrí colinegro (*Metallura phoebe*) en los Andes de Perú, la temperatura más baja medida en un ave o en un mamífero que no hiberna (Science News, SN Explores; Smithsonian da 3,3 °C) → «unos tres grados: el pájaro más frío jamás medido». «Parecía muerto»: cita del investigador en SN Explores («pensarías que están muertos»). Al amanecer tiemblan y suben ≈1 °C por minuto (Science News, SN Explores) → «empieza a temblar, se calienta poco a poco».
- 02 · «se pasa el día buscando néctar»: néctar de unas 500 flores al día (SN Explores) y necesidad de comer a menudo (Birds & Blooms, National Geographic). «Podría morir de hambre mientras duerme» resume por qué hacen letargo (Universidad de Toronto, Smithsonian: sin letargo perderían hasta un 15 % del peso en una noche).
- 02 · el colibrí dibujado es genérico (garganta de rubí), no una especie concreta; el de la escarcha representa al de los Andes.
- 03 · NOAA: no hay pruebas de que las desapariciones sean más frecuentes que en cualquier otra zona grande y transitada del océano; la Marina y los guardacostas no aceptan causas sobrenaturales; la corriente del Golfo, las tormentas y la mayoría de las tormentas tropicales del Atlántico que pasan por allí explican muchas. Live Science y History.com: guardacostas, «nada que indique otra cosa que causas físicas». → «Los guardacostas solo encuentran causas físicas».
- 03 · seguros: Lloyd's de Londres no cobra primas más altas por cruzarlo (Wikipedia) y no lo considera especialmente peligroso (History.com) → «las aseguradoras no cobran más por cruzarlo», sin nombrar la empresa.
- 03 · 1964: Vincent Gaddis acuñó el nombre en un artículo de revista (Argosy, febrero de 1964) sobre el vuelo 19 y otras desapariciones (Live Science, History.com, Wikipedia). No se nombra ningún naufragio ni accidente concreto (la revista del vídeo es genérica y sin texto).
- 03 · tráfico: «una de las zonas más transitadas del mundo» (Live Science; NOAA: «zona transitada»; Kruszelnicki en Wikipedia: tráfico intenso). Límites: Florida, Puerto Rico y Bermudas (Live Science, History.com; no es un nombre oficial). «Más tráfico, más accidentes» es el remate (en proporción, igual que en otras zonas: Kusche y Kruszelnicki en Wikipedia).
- 03 · la «agencia del océano de Estados Unidos» es la NOAA (se nombra así para que se entienda a la primera); la investigadora y el guardacostas son genéricos.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 91/100, 02 91/100, 03 100/100; ningún ❌ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Avisos que quedan:
- 01 y 02 · «ritmo poco variado» (0,41 y 0,44 frente a 0,45): depende de los tiempos provisionales (todas las palabras duran lo mismo); con la voz real los cortes se recolocan y los micro planos caen donde haya pausas. Si sigue, añadir un micro plano más o quitar un golpe.
- 01 · «pocos fondos distintos» (4) y 02 (5): temas de un solo sitio (el espacio; el jardín y los Andes de noche); cada plano cambia de encuadre, sujeto y acción, y se alternan con insertos (ciudad al atardecer, campo de día y en la totalidad, dormitorio, fondo neón, amanecer).
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla).

## Lo que no quedó del todo bien
- El colibrí en letargo es muy esquemático (un cuerpo ovalado con el pico hacia arriba): se lee como pájaro ahuecado, pero tiene menos detalle que el colibrí en vuelo.
- El mapa del Atlántico es una carta muy simplificada (Florida y las islas son siluetas aproximadas, sin letras).
- En el 01 no hay ningún plano del fenómeno con personas de cerca; la persona sale de cuerpo entero y pequeña frente al cielo.

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-09-banco-f/generadores/bloques.json 1 lotes/2026-12-09-banco-f --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-f/generadores/bloques.json 2 lotes/2026-12-09-banco-f --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-f/generadores/bloques.json 3 lotes/2026-12-09-banco-f --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1209f`.
2. **Montaje con la voz** (desde `lotes/2026-12-09-banco-f/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo, adelantarlo (empezar en 0,05–0,1 s) o alargar el plano. La primera vez genera todo el arte anterior (≈500 piezas) en `$DIR/0N/_svg_lote`; después solo las piezas nuevas.
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02 y 03).
4. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-09-banco-f-01-eclipse-perfecto_v1.mp4 --md lotes/2026-12-09-banco-f/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-09-banco-f-02-corazon-colibri_v1.mp4 --md lotes/2026-12-09-banco-f/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-09-banco-f-03-triangulo-bermudas_v1.mp4 --md lotes/2026-12-09-banco-f/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "400 VECES MÁS GRANDE" --clave "400 VECES" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "1.200 LATIDOS POR MINUTO" --clave "1.200" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "UN MISTERIO SIN MISTERIO" --clave "SIN MISTERIO" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de paradoja si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
