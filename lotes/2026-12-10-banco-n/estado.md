# Lote 2026-12-10-banco-n — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos; temas reservados en `IDEAS.md` → «Reservados para los bancos 2026-12-10-a … q», línea «n»). Hecho el 2026-12-10 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **100, 100 y 100/100, sin ❌ ni ⚠**. Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | Por qué salen los ojos rojos en las fotos (el flash rebota en la coroides; pupila abierta; preflash) | 140 (≈50 s) | 728 | 37 | 100/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | El mapa de los sabores de la lengua es falso (Hänig 1901, gráfica redibujada en 1942, umami) | 132 (≈47 s) | 721 | 37 | 100/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | «Aquí hay dragones» casi no sale en los mapas antiguos (globo de cobre de hacia 1510; Carta Marina 1539) | 139 (≈49 s) | 798 | 36 | 100/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.250 caracteres de ElevenLabs (728 + 721 + 798). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables (con los matices de abajo).

## Pasos
- [x] Temas (los reservados para este banco) verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Ninguno está en «Usados».
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1210n.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo; además carga por ruta `papilas` del banco h, `lupa`, `interruptor` y `bg_biblioteca` del d, `bergantin`, `bg_mar_abierto` y `bg_cubierta` del l, `bg_atlantico` del f, `azucar` del m, `calamar` del j (2026-12-09), `sal` del g y `pluma_tintero` del e (2026-12-10)):
  - 01: `ojo_peque`, `ojo_grande`, `ojo_rojo`, `ojo_rojo_peque` (ojo de frente enorme, misma caja: pupila cerrada/abierta, negra/roja con vasos), `ojo_seccion` (ojo en corte con esclerótica, coroides llena de vasos y retina), `capas_retina` (bastones y conos, pigmento y la coroides con vasos y glóbulos rojos), `amiga_foto`/`amiga_rojos` y `amigo_foto`/`amigo_rojos` (bustos genéricos de frente, `_pj` sin `largo`, con y sin pupilas rojas); fondo `bg_fiesta` (salón de noche con guirnaldas de bombillas). Se reutilizan `camara_flash`, `destello`, `marco_foto`, `fondo_foto`.
  - 02: `lengua` (vista desde arriba con papilas), `zona_dulce/salado/acido/amargo` (las zonas del mapa falso, mismo lienzo), `lengua_todo` (puntos de todos los sabores), `grafica_hanig` (curvas casi planas) y `grafica_boring` (picos exagerados), sin letras; `boton_gustativo`, `gotero`, `caldo` (con alga), `limon`, `lamina`, `hanig` y `quimico` (bustos genéricos de 1901 y 1908: no son retratos), `alumna`; fondo `bg_aula`.
  - 03: `mapa_viejo` (mapa inventado en pergamino, con costas, rumbos, rosas de los vientos y cartela vacía: no copia ningún mapa real), `serpiente_barco`, `ballena_monstruo`, `langosta`, `leon_mapa` (monstruos de mapa dibujados por nosotros), `globo_cobre_a/b/c` (globo de cobre grabado con tierras inventadas; los tres fotogramas lo hacen girar; la inscripción real no se dibuja, solo se rotula), `cartografo` (busto genérico de 1500 con gorra); fondo `bg_mesa_mapas`.
  - `comun_1210n.py` = `comun_1209l` (con el `flip` corregido, cambio en seco sin fundido) + `SUELO` de `bg_fiesta` (1450), `bg_aula` (1460), `bg_mesa_mapas` (1450), `bg_biblioteca` (1450), `bg_atlantico` (1000).
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 36–37 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: las fotos instantáneas se movían por capas sueltas —ahora cada capa cae con su propio desplazamiento—, rótulos que pisaban la franja del subtítulo bajados a y≈580, la capa de la coroides que dejaba bandas vacías, piel del ojo con borde duro, micro planos con pocos elementos, el plano del caldo que tapaba al químico, «SALADO» y «ÁCIDO» unidos en un plano para que se lean, el cartógrafo que salía a escala 0 en el golpe, más fondos distintos en el 03 y el calamar desde la cubierta).
- [x] `motor.calidad` provisional sin ❌ ni ⚠ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitar la línea «n» de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 140, 132 y 139 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 01: «Pocos datos concretos detectados (1 entre cifras y nombres propios)»: es un tema de mecanismo sin cifras fiables que dar (la duración del flash y la reacción de la pupila cambian según el aparato); los datos son imágenes (pupila, retina, coroides, flash pegado al objetivo, preflash, luz del cuarto) y cada frase tiene su plano.
- Ningún otro aviso (afirmación antes del segundo 3,5 y tramos sin pregunta ni dato arreglados en el guion).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-10)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (el ojo enorme con la pupila roja que late y el fogonazo · la lengua enorme con las zonas que se encienden y se tachan · el mapa antiguo enorme con sus monstruos y la lupa que lo recorre) y primeras frases de 5 palabras.
- **[firme] guiones cortos (130–145)**: 132–140 palabras (≈47–50 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada solo de España («cuarto», «cámara», «colegio», «Estados Unidos»; referencias universales: fotos de fiesta, la lámina del colegio, mapas antiguos).
- Temas: 01 Cotidiano, 02 Ciencia (67,1 % se queda), 03 Histórico (temas pedidos para el banco).
- Estructuras distintas: 01 **experimento** (68,1 % se queda: el flash, la pupila y qué pasa si cambias la luz), 02 **reconstrucción** (gana en % visto, 72,3 %, y en «se quedan», 68,2 %: cómo nació el error, 1901 → 1942 → hoy), 03 **comparación** (gana en vistas, 2.926: la frase que no está frente a los dibujos que sí).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de orden en el 03** («Busca dragones en este mapa.», 5 palabras). «Orden» va bien en «se quedan» (68,1 %, 3 vídeos; «orden + comparación cotidiana», 80,3 %) y en vistas de TikTok (1.850), pero es de los peores en % visto en YouTube (58,7 %, 4 vídeos). Hipótesis: la orden funciona cuando lo que se pide se puede hacer con lo que se ve (aquí la lupa ya está buscando por el mapa en el fotograma 0) y se resuelve enseguida («Verás monstruos, pero no la frase», segundo ≈2–4). Lo demás como los que mejor van (comparación, 139 palabras). Se espera > 65 % «se quedaron viendo» y un % visto mejor que el 58,7 % de los «orden» anteriores.
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Un ojo enorme que entra con muelle, con la pupila roja que late; a los 0,45 s, fogonazo del flash | «Ese rojo es tu sangre.» (5) | universal |
| 02 | Una lengua enorme que entra con muelle; sus cuatro zonas de colores se encienden una a una y una cruz roja las tacha | «Este mapa es un error.» (5) | universal |
| 03 | Un mapa antiguo a pantalla completa con monstruos que se balancean y una lupa grande que lo recorre | «Busca dragones en este mapa.» (5) | universal |

## Matices de las fuentes
- 01 · dónde rebota: la luz atraviesa la retina y el color sale de la sangre de la **coroides**, la capa de detrás (Wikipedia, All About Vision, A Moment of Science) → «Detrás hay una capa llena de vasos sanguíneos: la coroides. Ahí rebota».
- 01 · pupila y flash: en la oscuridad la pupila se abre (All About Vision: «cuanto más oscuro, más se abren»; Wikipedia: con más luz, más cerradas) y el flash es tan repentino que no se cierra a tiempo (All About Vision; A Moment of Science). No se dan tiempos (el del flash y el de la pupila varían).
- 01 · flash pegado al objetivo: Wikipedia («la poca distancia del flash al objetivo también influye», sobre todo con flash integrado); All About Vision recomienda girar el flash externo para que la luz no vuelva recta a la cámara → «si el flash va pegado al objetivo, el reflejo vuelve recto a la cámara».
- 01 · preflash: Wikipedia y All About Vision (destellos cortos antes de la foto que cierran la pupila); lo reducen, no siempre lo quitan → «casi desaparece». «Encender la luz del cuarto»: con más luz la pupila está más cerrada (Wikipedia, All About Vision).
- 01 · No se habla del reflejo blanco en un solo ojo (posible señal médica): no es tema para un Short de curiosidades.
- 02 · Hänig 1901: midió umbrales en el borde de la lengua y las diferencias eran «más bien minúsculas» (Smithsonian, Wikipedia, Live Science).
- 02 · 1942: Edwin G. Boring, profesor de Harvard, en «Sensation and Perception in the History of Experimental Psychology» (Wikipedia: tradujo y renormalizó las gráficas; Live Science: las dibujó de forma que menos sensibilidad parecía ninguna; Smithsonian: «en los años cuarenta») → «un libro de Estados Unidos volvió a dibujar su gráfica, y otros la leyeron mal». No se habla de «traducción errónea» (Wikipedia dice que la lectura equivocada fue de otros autores).
- 02 · todas las zonas: Smithsonian («cada tipo de receptor está en todas las zonas»), Collings 1974 (Wikipedia, Live Science). Hay pequeñas diferencias de sensibilidad (no se niegan: «diferencias, pero mínimas»).
- 02 · umami: Hänig no lo probó (Smithsonian); Kikunae Ikeda, 1908 (Wikipedia; Science History Institute: empezó en 1907 con el alga kombu del caldo dashi; Live Science: «a principios del siglo XX») → «en mil novecientos ocho». Los bustos de Hänig e Ikeda son genéricos, no retratos.
- 03 · «uno solo»: Wikipedia (Here be dragons y Hunt–Lenox Globe: «el único mapa conocido con la frase»); Today I Found Out cuenta también el globo de huevo de avestruz (1504), casi idéntico, pero un equipo de investigadores lo considera una réplica moderna (Wikipedia, Ostrich Egg Globe) → «Que se sepa, está en uno solo». La frase sí sale en imitaciones modernas (Atlas Obscura) → «casi no sale».
- 03 · fecha: hacia 1505–1510 (Atlas Obscura), ≈1508 (Wikipedia), ≈1510 (Today I Found Out) → «hacia mil quinientos diez» (rótulo «≈1510»). Cobre, ≈11 cm (Wikipedia; Today I Found Out: 5 pulgadas) → «pequeño globo de cobre».
- 03 · sitio: «costa este de Asia» (Wikipedia, Today I Found Out), «zona del sudeste asiático» (Atlas Obscura) → «junto a la costa de Asia». El globo del vídeo es dibujo propio con tierras inventadas y sin letras: la frase solo va en un rótulo.
- 03 · Carta Marina: Olaus Magnus, 1539 (National Geographic, Smithsonian, Today I Found Out), mapa de Escandinavia → «un mapa del norte de Europa». Serpiente enroscada en un barco (National Geographic), ballenas que atacan barcos (National Geographic, Smithsonian), langosta gigante (Smithsonian, Today I Found Out). El mapa del vídeo es inventado, no una copia.
- 03 · avisar o adornar: Smithsonian (adorno y aviso de los peligros del mar), National Geographic (avisos), Wikipedia (decoración). «Hic sunt leones»: Wikipedia y Today I Found Out (en mapas romanos y medievales) → «a veces». Hoy la frase significa «territorio peligroso o sin explorar» (Wikipedia).

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 100/100, 02 100/100, 03 100/100; ningún ❌ ni ⚠ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla). Si con la voz real algún rótulo se queda sin tiempo de lectura, empezarlo antes o acortarlo (los más justos: «¿Y TUS FOTOS?» en el 01, «TODA LA LENGUA» en el 02 y «AQUÍ HAY LEONES» en el 03).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-10-banco-n/generadores/bloques.json 1 lotes/2026-12-10-banco-n --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-n/generadores/bloques.json 2 lotes/2026-12-10-banco-n --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-n/generadores/bloques.json 3 lotes/2026-12-10-banco-n --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1210n`.
2. **Montaje con la voz** (desde `lotes/2026-12-10-banco-n/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo o alargar el plano. La primera vez genera todo el arte anterior (≈500 piezas) y el de los bancos que se reutiliza en `$DIR/0N/_svg_lote`; después solo las piezas nuevas (para ir más rápido se puede copiar antes una biblioteca ya rasterizada del arte anterior en `$DIR/0N/_svg_lote`).
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02 y 03).
4. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-10-banco-n-01-ojos-rojos-flash_v1.mp4 --md lotes/2026-12-10-banco-n/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-10-banco-n-02-mapa-lengua-falso_v1.mp4 --md lotes/2026-12-10-banco-n/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-10-banco-n-03-aqui-hay-dragones_v1.mp4 --md lotes/2026-12-10-banco-n/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "ESE ROJO ES TU SANGRE" --clave "SANGRE" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "ESTE MAPA ES FALSO" --clave "FALSO" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "BUSCA EL DRAGÓN" --clave "DRAGÓN" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de orden si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
