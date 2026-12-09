# Lote 2026-12-09-banco-i — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos). Hecho el 2026-12-09 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **100, 100 y 95/100, sin ❌** (⚠ justificados abajo). Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | Polvo del espacio: ≈5.200 t de micrometeoritos al año | 136 (≈48 s) | 761 | 37 | 100/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | Ni los gemelos idénticos tienen las mismas huellas | 139 (≈49 s) | 764 | 38 | 100/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | La piedra del altar de Stonehenge vino de Escocia | 134 (≈48 s) | 746 | 37 | 95/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.270 caracteres de ElevenLabs (761 + 764 + 746). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables (los temas son los reservados en `IDEAS.md` para el banco «i»).

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Ninguno está en `IDEAS.md` → «Usados» (las huellas de koala del lote 2026-11-17-manana no se mencionan).
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1209i.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo): grano ardiendo con estela (`micromet_fuego`), micrometeorito fundido (`esferula`) y sin fundir (`micromet_grano`), cometa, base antártica genérica sobre patas, bidón de nieve, microscopio, tejado con canalón lleno de arenilla, imán, investigadora polar con parka y gorro (`p_de_pie` + `busto`); huellas dactilares generadas como curvas de nivel de ondas que salen de tres focos (centro de la yema, borde de la uña y pliegue: el mecanismo del estudio de *Cell* de 2023) — verticilo, presilla, arco, las de dos gemelos, diez distintas y la formación en tres fases (`yema_ondas_1..3`) —, dedo de perfil, doble hélice, lupa, gemelos idénticos (`_pj` de frente sin `largo`, dos poses y busto); mapa de Gran Bretaña e Irlanda sin texto (`mapa_xy(lon, lat)` para situar puntos), losa del altar, piedra azul, Stonehenge (anillo, trilitos, piedras azules), sarsens, cristal de circón, barca de tablones con la losa, trineo sobre troncos, geóloga (`p_de_pie` + `busto`); fondos `bg_antartida`, `bg_espacio_polvo`, `bg_utero`, `bg_laboratorio`, `bg_llanura`, `bg_llanura_tarde`, `bg_costa_neo`, `bg_tierras_altas`. `comun_1209i.py` = `comun_1209a` + `SUELO` de los fondos nuevos.
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 37–38 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: huellas con costura del remolino y arco con hueco, Stonehenge apelotonado, ADN con fondo gris, rectángulo del mapa visible, lluvia de granos que no se veía en varios planos, gemelos tapados por el rótulo, signo ≠ escondido, base y persona demasiado pequeñas, rótulos sin tiempo de lectura, más fondos distintos y más micro planos en el 02).
- [x] `motor.calidad` provisional sin ❌ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitar la línea «i» de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 136, 139 y 134 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 02: «pocos datos concretos detectados (7)»: el detector cuenta cifras y nombres propios; el vídeo tiene 11 imágenes distintas (ADN, semanas, tres focos, ondas, choque, genes, postura, cordón, sangre, crecimiento, diez dedos).
- Ningún otro aviso (afirmación antes del segundo 3,5 y tramo de 18 s sin dato del 01 arreglados en el guion: «Miles de toneladas cada año.» y «doce kilómetros por segundo»).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-09)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (el grano que entra ardiendo · el dedo que baja y aprieta · la losa que cae sobre la hierba) y primeras frases de 5, 4 y 5 palabras.
- **[firme] guiones cortos (130–145)**: 134–139 palabras (≈48–49 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada de expresiones solo de España; cifras grandes en pantalla con su número. «Canalones» se entiende a los dos lados (en México también «canaletas»; el plano lo enseña).
- **[tendencia] Espacio gana** (2.630 vistas medias, 75 % visto): el 01 es de Espacio. 02 Ciencia (67,1 % se queda), 03 Histórico (tema reservado para el banco).
- Estructuras distintas: 01 **experimento** (68,1 % se queda: cómo se midió), 02 **comparación** (gana en % visto, 72,3 %: gemelo contra gemelo), 03 **misterio por pistas** (la química de los granos lleva de Gales a Escocia).
- 01: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos). 02: gancho de **negación** («Ni los gemelos coinciden.», 65,8 % se queda en 3 vídeos; no es el experimento).
- **Experimento del lote: gancho de pregunta en el 03** («¿De dónde salió esta piedra?», 5 palabras). «Pregunta» gana en % visto (76,9 %) y en «sigue a los 3 s» (133,4 %), pero solo tiene 1 dato de «se quedan» (47,7 %): se prueba si una pregunta corta con el objeto literal en pantalla (la losa que cae) también retiene en el primer segundo. Lo demás como los que mejor van (Histórico, ≈48 s, objeto grande en acción). Se espera > 65 % «se quedaron viendo».
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Un grano de polvo enorme que entra ardiendo en la atmósfera, con su estela, sobre el borde azul de la Tierra | «Te cae polvo del espacio.» (5) | universal |
| 02 | Un dedo enorme que baja y aprieta sobre una mesa de luz y deja su huella brillando | «Ni los gemelos coinciden.» (4) | universal |
| 03 | La losa del altar, enorme, que cae sobre la hierba y levanta polvo | «¿De dónde salió esta piedra?» (5) | universal |

## Matices de las fuentes
- 01 · cifra: ≈5.200 t al año (CNRS, Scientific American, estudio de Rojas et al. 2021 en *Earth & Planetary Science Letters*), con un rango de 4.000–6.700 t (Scientific American) → «unas cinco mil doscientas toneladas».
- 01 · tamaño: 30–200 µm (CNRS; «de unas décimas a centésimas de milímetro») y 12–700 µm (Scientific American) → «granos de menos de un milímetro». La regla del vídeo es una ilustración (el grano no está a escala exacta).
- 01 · lugar y método: Dome C, junto a la estación franco-italiana Concordia, ≈1.100 km tierra adentro (CNRS, Scientific American) → «a más de mil kilómetros de la costa»; nieve en capas anuales anteriores a 1995, fundida y tamizada en sala limpia y analizada al microscopio electrónico (Scientific American) → «fundieron nieve de varias décadas y buscaron los granos al microscopio». El equipo lo dirigía el CNRS (Jean Duprat) con la Université Paris-Saclay y el Museo de Historia Natural; hay coautores de otros países → «un equipo francés». La base del vídeo es genérica (no es un retrato de Concordia) y la investigadora, inventada.
- 01 · meteoritos grandes: «menos de diez toneladas al año» (CNRS); Scientific American solo lo dice en general → una fuente directa para la comparación; se dice tal cual.
- 01 · origen: ≈80 % de cometas (CNRS) y más del 60 % de cometas de la familia de Júpiter + ≈20 % del cinturón de asteroides (Scientific American) → «la mayoría viene de cometas».
- 01 · «doce kilómetros por segundo» y «se funden en bolitas»: la velocidad de ≈12 km/s es la estimada para los micrometeoritos de los tejados (Imperial College, Smithsonian; Genge et al., *Geology*, 2016); la forma esférica por fusión al entrar, Scientific American e Imperial. El estudio antártico también cuenta granos sin fundir → «muchos granos se funden».
- 01 · tejados: 500 partículas en ≈300 kg de sedimento de canalones de París, Oslo y Berlín (Imperial, Smithsonian) → «los han encontrado en los canalones de los tejados». «En el tuyo también puede haber polvo de cometa» es una consecuencia (cae en todas partes), dicha con «puede». El imán es el método del estudio (Imperial). Nota: Smithsonian advierte de que «redondo y magnético» no basta para saber que un grano es cósmico (por eso el cierre es una pregunta, no una receta).
- 02 · semanas 13–19 (Live Science, BBC Science Focus, Healthline con el Washington State Twin Registry).
- 02 · «casi el mismo ADN»: Live Science y Healthline (mutaciones en el útero: no es idéntico al 100 %); Science Focus dice «la misma secuencia» → «casi el mismo».
- 02 · tres puntos de inicio y ondas: Science News sobre Glover et al., *Cell*, 2023 (centro de la yema, bajo la uña y el pliegue más cercano a la punta; el dibujo depende de cuándo, dónde y con qué ángulo arranca cada uno); la Universidad de Edimburgo habla de «sitios concretos» y de ondas → «tres puntos… avanzan como ondas… hasta que chocan». Las huellas del vídeo se generan con ese mismo modelo (dibujo propio, no son huellas reales).
- 02 · factores del útero: postura, nutrientes y largo del cordón (Live Science); cordón, postura, presión sanguínea, nutrición y ritmo de crecimiento del dedo (Science Focus, Healthline) → «la postura en el útero, el largo del cordón, la sangre que llega y lo rápido que crece cada dedo». **No se usa el líquido amniótico** (venía en el encargo, pero ninguna de las fuentes leídas lo nombra).
- 02 · «Dos gemelos nunca están en el mismo sitio, así que sus ondas chocan en lugares distintos»: es la unión, simplificada, de las dos ideas anteriores (el dibujo depende de dónde y cuándo arrancan las ondas, y eso lo cambian las condiciones de cada feto); ninguna fuente lo dice con esas palabras.
- 02 · «un experto puede distinguirlos»: Science Focus (expertos y programas) y Live Science (lo bastante distintas para identificar a cada gemelo). Cada dedo, una huella distinta: Live Science. No se dan probabilidades («1 entre 64.000 millones» es una estimación citada sin estudio detrás).
- 02 · las personas son genéricas; no se nombra a ningún experto. Las huellas de koala no se mencionan.
- 03 · peso: ≈6 t (Aberystwyth, Eos; «más de 6 t», National Geographic).
- 03 · «durante un siglo se creyó que venía de Gales»: Aberystwyth.
- 03 · piedras azules: colinas Preseli, en el suroeste de Gales, a ≈140 millas ≈225 km (National Geographic), ≈220 km (Eos), «más de 150 millas (250 km)» (English Heritage) → «a más de doscientos kilómetros».
- 03 · distancia de la losa: «al menos 700 km» (Aberystwyth) y ≈750 km (National Geographic, Eos) → «a más de setecientos kilómetros» (no los ≈700 «justos» del encargo). Cuenca Orcadiana, noreste de Escocia (Aberystwyth, Eos); el punto exacto de la cantera no se conoce (National Geographic): el punto del mapa es orientativo.
- 03 · método: edad y química de granos minerales (Aberystwyth); datación uranio-plomo de circón, apatito y rutilo (Eos) → «analizó granos minúsculos de esta piedra y les midió la edad. Su química no encajaba con Gales». Estudio: Clarke et al., *Nature*, 14-08-2024.
- 03 · «el viaje más largo que se conoce de una piedra para un monumento de esa época»: Aberystwyth («the longest recorded journey for any stone used in a monument at that period»).
- 03 · fecha: transporte hacia 2600 a. C. (Eos); colocación quizá entre 2620 y 2480 a. C., llegada sin fecha clara (Aberystwyth) → «hace más de cuatro mil quinientos años».
- 03 · transporte: no se sabe; por tierra, montañas y bosque espeso (National Geographic), terreno montañoso, pantanoso y boscoso (Eos); los autores creen más probable el mar, siguiendo la costa (National Geographic, Eos) → «quizá la llevaron en barco, bordeando la costa». La barca, el trineo y la ruta del mapa son reconstrucciones ilustrativas. Hoy la losa está rota y medio tapada por piedras caídas: el vídeo la enseña entera, como era.
- 03 · la geóloga del vídeo es genérica (no es ninguno de los autores).

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 100/100, 02 100/100, 03 95/100; ningún ❌ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Avisos que quedan:
- 03 · «ritmo poco variado» (0,45 redondeado, justo por debajo del umbral): depende de los tiempos provisionales; con la voz real los cortes se recolocan. Si sigue, añadir un micro plano más (p. ej. en «bosques» o en «costa»).
- 02 · ℹ «el mismo fondo 14 s seguidos»: el laboratorio de los primeros planos y del final se alterna con el vientre, el fondo neón, el mar, la calle y el espacio; cada plano cambia de encuadre, sujeto y acción.
- Las huellas del 02 hacen el render algo más lento (≈130 KB de curvas por huella; rasterizan en menos de 1 s cada una).
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-09-banco-i/generadores/bloques.json 1 lotes/2026-12-09-banco-i --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-i/generadores/bloques.json 2 lotes/2026-12-09-banco-i --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-i/generadores/bloques.json 3 lotes/2026-12-09-banco-i --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1209i`.
2. **Montaje con la voz** (desde `lotes/2026-12-09-banco-i/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo o alargar el plano. La primera vez genera todo el arte anterior (≈500 piezas) en `$DIR/0N/_svg_lote`; después solo las piezas nuevas. Necesita `numpy` y `contourpy` (las huellas del 02 son curvas de nivel; vienen con matplotlib).
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02 y 03; el 02 tarda algo más porque las huellas tienen muchas curvas).
4. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-09-banco-i-01-polvo-espacial_v1.mp4 --md lotes/2026-12-09-banco-i/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-09-banco-i-02-huellas-gemelos_v1.mp4 --md lotes/2026-12-09-banco-i/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-09-banco-i-03-piedra-altar-stonehenge_v1.mp4 --md lotes/2026-12-09-banco-i/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "TE CAE POLVO DEL ESPACIO" --clave "POLVO" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "HUELLAS DISTINTAS" --clave "DISTINTAS" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "¿DE DÓNDE SALIÓ?" --clave "SALIÓ" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de pregunta si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
