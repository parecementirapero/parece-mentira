# Lote 2026-12-10-banco-h — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos). Hecho el 2026-12-10 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **100, 100 y 100/100, sin ❌ ni ⚠**. Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | La cola de los cometas va delante (siempre en contra del Sol) | 138 (≈49 s) | 746 | 35 | 100/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | El caballito de mar macho da a luz | 142 (≈50 s) | 761 | 38 | 100/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | El relámpago del Catatumbo (el lugar con más rayos del mundo) | 140 (≈50 s) | 808 | 40 | 100/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.315 caracteres de ElevenLabs (746 + 761 + 808). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables. Ninguno está en `IDEAS.md` → «Usados» (son los tres reservados para el banco h); en el 03 no se usa el dato «un rayo es más caliente que el Sol» (ya usado el 2026-11-17-tarde).

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo).
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1210h.py` (carga `ilus_1203t.generar` por ruta, más `bergantin` y `bote` de `ilus_1209l`, `bg_andes_noche` de `ilus_1209f` y `bg_campo_noche` de `ilus_1209h`, también por ruta, y añade solo piezas nuevas con el acabado del vídeo largo): cometa con sus dos colas y por partes (`cometa_dos`, `cometa_ion`, `cometa_polvo`, `cometa_cabeza`; cabeza a la izquierda, se gira para que la cola apunte en contra del Sol), núcleo de hielo y roca con y sin chorros, viento solar; caballito de mar macho (bolsa normal, embarazado y con la bolsa abierta), hembra, versiones mirando a la izquierda, cría, nubes de crías, racimo de huevos, bolsa en corte con embriones; rayos (3 formas), cumulonimbo apagado y encendido, canoa, pértiga, pescador de pie (`p_de_pie`) y su cara (`busto` de frente, `_pj` sin `largo`); fondos `bg_pradera` (y `_alba`, `_turquesa`, `_noche`), `bg_agua_abierta`, `bg_catatumbo` y `bg_catatumbo_luz` (el mismo paisaje encendido por el relámpago), `bg_mapa_maracaibo` (mapa dibujado sin letras), `bg_lago_seco`. `comun_1210h.py` = `comun_1209l` (con el `flip` corregido) + `SUELO` de los fondos nuevos.
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 35–40 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: fondos de espacio sin suelo y con más paletas, cometas que se salían del cuadro, cola fantasma tachada, Sol y Tierra subidos fuera de la franja de botones; gancho del 02 con las crías ya fuera en el fotograma 0, colas de la pareja juntas, fondos de agua distintos; rayo del gancho del 03 encendido desde el fotograma 0 y más grande, cuadrado del km² con forma de cuadrado, nube de tormenta más suave, rótulos con tiempo de lectura).
- [x] `motor.calidad` provisional sin ❌ ni ⚠ (`calidad-0N-provisional.md`); `construir` sin ⚠ de lectura en los tres.
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 138, 142 y 140 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 02: «ℹ pocos datos concretos detectados (4)»: el detector solo cuenta cifras y nombres propios; el guion tiene 10–12 imágenes distintas (baile, colas, huevos, bolsa, fecundación, útero, oxígeno y alimento, duración, parto, nubes de crías, cientos y mil, miniatura, se van solos).
- Ningún otro aviso (gancho, afirmación antes del segundo 4,2 y tramos sin dato arreglados en el guion).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-10)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (el cometa que se aleja del Sol con la cola por delante · el caballito con la bolsa abierta y la nube de crías saliendo · el rayo que cae junto a la canoa y enciende el lago) y primeras frases de 4, 5 y 5 palabras.
- **[firme] guiones cortos (130–145)**: 138–142 palabras (≈49–50 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada de expresiones solo de España; el 03 pasa en Venezuela (referencia latinoamericana directa); cifras grandes en pantalla con su número.
- **[tendencia] Espacio gana** (2.612 vistas medias, 76,2 % visto): el 01 es de Espacio. 02 Ciencia (67,1 % se queda), 03 Misterio (tema pedido para el banco).
- Estructuras distintas: 01 **experimento** (el mecanismo paso a paso: hielo → gas → viento → colas; 68,1 % se queda), 02 **reconstrucción** (cómo nace, de principio a fin; gana en «se quedan», 68,2 %), 03 **misterio por pistas** (¿por qué justo aquí? → montañas → aire frío → aire caliente → choque).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de historia en el 03** («Noche cerrada en el lago.», una escena con un pescador antes del dato). Hasta hoy «historia» solo tiene 1 vídeo en YouTube (49,6 % visto, 1.367 vistas) pero es el mejor gancho en TikTok (2.727 vistas medias). La hipótesis es que una escena corta con imagen literal en el fotograma 0 (el rayo que cae) retiene igual que un dato y engancha más en TikTok. El dato fuerte llega pronto (segundo ≈11: «casi trescientas noches al año»). Lo demás como los que mejor van (≈50 s, rótulos de cifra, cierre con pregunta). Se espera ≥ 65 % «se quedaron viendo» en YouTube y más vistas que la mediana en TikTok.
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Un cometa enorme que se aleja del Sol a toda velocidad, con la cola brillante por delante y el viento solar pasando | «La cola va delante.» (4) | universal |
| 02 | Un caballito de mar enorme con la bolsa abierta y una nube de crías que sale disparada | «Este papá da a luz.» (5) | universal |
| 03 | Un rayo enorme que cae en el lago junto a la canoa de un pescador e ilumina el paisaje | «Noche cerrada en el lago.» (5) | universal |

## Matices de las fuentes
- 01 · dirección de la cola: «siempre apunta en contra del Sol» (ESA, Swinburne, Britannica, Wikipedia «Comet tail»); «al alejarse, la cola va delante» (NASA StarChild, Swinburne: tras el perihelio las colas van por delante). Britannica matiza que la de iones apunta «casi exactamente» en contra del Sol y que la de polvo se curva hacia la trayectoria; la «anticola» que a veces se ve hacia el Sol es un efecto de perspectiva: no se menciona.
- 01 · «una bola de hielo y polvo»: simplificación habitual (ESA: núcleo sólido de hielo y polvo). El hielo se convierte en gas al acercarse al Sol (ESA, Britannica).
- 01 · viento solar «unos cuatrocientos km/s»: Britannica (≈400 km/s) y NOAA SWPC (el viento lento, el más común en el plano de la Tierra, ≈400 km/s; el rápido llega a 800). La cola de polvo la empuja sobre todo la presión de la luz, no el viento: la locución lo deja en «el polvo forma otra cola», sin decir que lo empuje el viento.
- 01 · colores: azul de la de iones (ESA, Britannica: por el CO⁺); blanca amarillenta y curvada la de polvo (ESA, Britannica). «Recta como una flecha»: Britannica, Wikipedia (estrecha y recta).
- 01 · Hyakutake: 570 millones de km (Guinness, medido con la sonda Ulysses en 1996) y «medio billón (500 millones) de km, más de tres veces la distancia Tierra–Sol» (NASA JPL) → «más de quinientos millones de kilómetros: más de tres veces la distancia de la Tierra al Sol». Wikipedia da 3,8 UA para la cola de iones más larga observada.
- 02 · el macho se queda embarazado y da a luz (NOAA, NatGeo, Project Seahorse, The Conversation). NOAA dice que son la única especie con machos embarazados junto a los dragones de mar, pero también los peces pipa machos llevan las crías: por eso no se dice «el único animal».
- 02 · baile al amanecer con las colas entrelazadas: NatGeo (bailes diarios antes del amanecer con las colas entrelazadas), Project Seahorse (cada mañana, colas enlazadas, unos 6 minutos) y Wikipedia («predawn dance»).
- 02 · la hembra deja los huevos en la bolsa del macho y allí se fecundan: NOAA, NatGeo, Project Seahorse.
- 02 · «funciona como un útero: les da oxígeno y alimento»: The Conversation y ScienceAlert (estudio de la Universidad de Sídney: placenta, oxígeno y nutrientes), Project Seahorse (oxígeno por capilares y alimento), Wikipedia (la bolsa da oxígeno). No se dice «placenta» en la locución.
- 02 · duración: 2–4 semanas (NOAA), 10–25 días (NatGeo), 10 días a 6 semanas según especie y temperatura (Project Seahorse), 9–45 días (Wikipedia) → «entre diez días y seis semanas, según la especie».
- 02 · el parto: el padre se dobla y se sacude (The Conversation, ScienceAlert; Project Seahorse: «fuertes bombeos»). Número de crías: «cientos» (The Conversation, ScienceAlert: «muchos cientos» de golpe), hasta 1.000 (NOAA), hasta 2.000 (NatGeo), hasta 2.500 (Wikipedia), «varios miles» (Project Seahorse) → «cientos de golpe, y a veces más de mil».
- 02 · «ya formados» (NOAA: «fully formed young»; Project Seahorse); «nadie los cuida»: Project Seahorse (sin cuidado de los padres tras nacer) y Wikipedia (no crían a sus crías después de nacer). El tamaño al nacer (8–10 mm, solo Project Seahorse) no se usa.
- 03 · noches al año: 297 (NASA, vía Smithsonian), «hasta 300» (Guinness), «unas 300» (Phys.org/AFP); Atlas Obscura da 140–160 y Mental Floss 260 → «casi trescientas noches al año» (las dos fuentes con datos de satélite y el récord oficial coinciden).
- 03 · más rayos del planeta: NASA (TRMM, 16 años de datos: 232,52 por km² al año, Smithsonian) y Guinness («casi 250»); Phys.org/AFP: 233 → «más de doscientos por kilómetro cuadrado cada año». En la locución se nombra solo a la NASA (sin marca en pantalla, solo el rótulo «NASA»).
- 03 · causa: aire frío que baja de los Andes por la noche y choca con el aire cálido y húmedo del lago (Smithsonian/NASA, Phys.org/AFP, Mental Floss). Los Andes rodean el lago por tres lados (Mental Floss; en rigor, la sierra de Perijá al oeste y la cordillera de Mérida al sur y este, ambas andinas) → «casi rodeado de montañas, los Andes». La teoría antigua del metano de los pantanos (Atlas Obscura) no se usa.
- 03 · «hasta nueve horas»: Guinness; Atlas Obscura habla de unas 10 h y Mental Floss de 19:00 a 5:00 → «a veces durante nueve horas seguidas».
- 03 · faro: los marineros lo usaban como faro (Smithsonian), los barcos lo han usado para orientarse y lo llaman «Faro de Maracaibo» (Atlas Obscura, Mental Floss), guía a los pescadores (Phys.org/AFP). La leyenda de que frustró un ataque de Francis Drake es falsa (Mental Floss) y la batalla de 1823 solo la recogen fuentes divulgativas: no se usan.
- 03 · 2010: se paró de enero a abril (Guinness) por la sequía de El Niño y volvió meses después (Mental Floss) → «una sequía lo apagó durante meses. Luego volvió».
- 03 · el pescador, el velero y el mapa son dibujos genéricos (no son personas ni barcos reales; el mapa no lleva letras).

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 100/100, 02 100/100, 03 100/100; ningún ❌ ni ⚠ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Queda un ℹ en el 03 («el mismo fondo 15 s seguidos»): es el lago de Maracaibo de noche, pero cada plano cambia de encuadre, de rayo y de sujeto (canoa, cara del pescador, calendario, nube, cuadrado del km²) y el fondo se enciende en cada relámpago. Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla): ojo a que el rayo del gancho del 03 siga encendido en el fotograma 0 y a la variación del ritmo del 02 (justo en 0,45).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-10-banco-h/generadores/bloques.json 1 lotes/2026-12-10-banco-h --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-h/generadores/bloques.json 2 lotes/2026-12-10-banco-h --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-h/generadores/bloques.json 3 lotes/2026-12-10-banco-h --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1210h`.
2. **Montaje con la voz** (desde `lotes/2026-12-10-banco-h/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo, empezarlo antes o alargar el plano. La primera vez genera todo el arte anterior (≈500 piezas) en `$DIR/0N/_svg_lote`; después solo las piezas nuevas.
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02 y 03).
4. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-10-banco-h-01-cola-cometas_v1.mp4 --md lotes/2026-12-10-banco-h/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-10-banco-h-02-caballito-de-mar_v1.mp4 --md lotes/2026-12-10-banco-h/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-10-banco-h-03-relampago-catatumbo_v1.mp4 --md lotes/2026-12-10-banco-h/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "LA COLA VA DELANTE" --clave "DELANTE" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "ESTE PAPÁ DA A LUZ" --clave "PAPÁ" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "EL LUGAR CON MÁS RAYOS" --clave "RAYOS" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de historia si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
