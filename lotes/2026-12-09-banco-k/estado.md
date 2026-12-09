# Lote 2026-12-09-banco-k — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos). Hecho el 2026-12-09 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **100, 95 y 96/100, sin ❌ y sin ⚠ de lectura** (los ⚠ que quedan, justificados abajo). Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | El microondas nació de una chocolatina derretida (Percy Spencer, 1945) | 140 (≈49 s) | 784 | 36 | 100/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | El ornitorrinco brilla con luz ultravioleta (2020; 125 mamíferos en 2023) | 145 (≈51 s) | 871 | 40 | 95/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | El primer selfie de la historia (Robert Cornelius, Filadelfia, 1839) | 141 (≈50 s) | 819 | 37 | 96/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.475 caracteres de ElevenLabs (784 + 871 + 819). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables.

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Eran los temas de `IDEAS.md` → «Reservados para los bancos… k»; ninguno estaba en «Usados» (el 03 no usa como eje «nadie sonreía en las fotos antiguas», del lote 2026-11-29-tarde 01: no sale la sonrisa).
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; solo el aviso de longitud (justificado abajo).
- [x] Arte nuevo en `generadores/ilus_1209k.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo): barra de chocolate que se derrite (3 fotogramas), magnetrón, antena de radar, bolsillo de bata (limpio y manchado), grano de maíz, 2 palomitas, tetera con agujero, huevo, estallido, primer horno de microondas (armario con tubos de agua), microondas de hoy sin marca, hoja de patente sin letras, fondo `bg_lab_1945`, Spencer genérico (`p_de_pie` + 2 `busto` con gafas, pelo gris y bata), compañero (`busto` + huevo en la cara); ornitorrinco nadando (2 fotogramas), ornitorrinco de museo visto desde arriba, ardilla voladora, linterna UV, cajón de museo, ave rapaz, koala, wombat, gato blanco, versiones «fluorescentes» de todos con un filtro común (`fluorescente()`: lo claro brilla y lo oscuro —pico, ojos— sigue oscuro; también el `murcielago_a` de la biblioteca), científica genérica (2 `busto`), fondos `bg_museo_noche` y `bg_rio_noche`; cámara de caja de 1839 (con y sin tapa) y la tapa suelta, prismáticos de teatro, estuche de daguerrotipo (vacío y con retrato en plata hecho con `plata()` sobre el busto), lámpara de aceite, Cornelius genérico (`busto` de frente ×2 con lazo negro, `_pj` sin `largo`, de pie y corriendo de perfil), fondos `bg_patio_1839` y `bg_calle_1839`. `comun_1209k.py` = `comun_1209a` + `SUELO` de los 5 fondos nuevos.
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 36–40 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: chocolatina del gancho más grande y centrada, rótulo «MAGNETRÓN» que tapaba a Spencer, la báscula (no servía para posar el armario) cambiada por la caída con polvo, microondas antiguo fantasma quitado de la cocina, huevo que se tapaba con la barra en el cierre; «se vuelve verde» en su propio plano para que el golpe de detalle no enseñe el pelaje aún marrón, rejilla de animales sin solapes, cajones bajo los ejemplares, rapaz que tapaba el rótulo, fondo de ciudad para Chicago; prismáticos redibujados (parecían pantallas de lámpara), lazo negro en vez de un cuello blanco que parecía de cura, ambiente de sol y polvo en el 03 por poca densidad).
- [x] `motor.calidad` provisional sin ❌ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitarlos de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 140, 145 y 141 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- Ningún otro aviso (gancho, afirmación antes del segundo 4,2, tramos sin dato ni pregunta y frases largas arreglados en el guion).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-09)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (la barra de chocolate que se derrite y gotea · el ornitorrinco que nada y brilla · la tapa del objetivo que sale volando de la cámara) y primeras frases de 5, 3 y 5 palabras.
- **[firme] guiones cortos (130–145)**: 140–145 palabras (≈49–51 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada de expresiones solo de España («chocolatina» solo en el título; en la locución, «barra de chocolate»; «palomitas», «prismáticos de teatro» y «tetera» se entienden en los dos lados). Cifras grandes en pantalla con su número.
- **Temas** (pedidos para el banco): 01 Cotidiano (el más flojo en % visto, 54,9 %: por eso va con la estructura de experimento y acción en cada plano), 02 Ciencia (67,1 % se queda), 03 Histórico.
- Estructuras distintas: 01 **experimento** (68,1 % se queda: chocolatina → palomitas → huevo), 02 **comparación** (gana en % visto, 72,3 %: con luz normal / con ultravioleta, y otros mamíferos), 03 **reconstrucción** (gana en vistas y en «se quedan», 68,2 %: la escena de 1839 paso a paso).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de historia en el 03** («Destapa la cámara y corre. Va a hacerse el primer selfie.»: empieza contando una escena). Hasta hoy «historia» es una pista con un solo vídeo: el mejor en TikTok (2.723 vistas medias) y el peor en % visto en YouTube (49,5 %). La hipótesis es que una escena con acción literal en el fotograma 0 (la tapa que salta) y el dato dicho antes del segundo 3,5 retiene en YouTube sin perder lo que funciona en TikTok. Lo demás como los que mejor van (reconstrucción, 141 palabras, alcance universal). Se espera > 65 % «se quedaron viendo».
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Una barra de chocolate enorme a medio desenvolver que se derrite, se dobla y gotea, con ondas alrededor | «Se le derritió el chocolate.» (5) | universal |
| 02 | Un ornitorrinco que nada de noche con el pelaje brillando verde azulado | «El ornitorrinco brilla.» (3) | universal |
| 03 | La cámara de madera de 1839, enorme, y la tapa del objetivo que sale volando | «Destapa la cámara y corre.» (5) | universal |

## Matices de las fuentes
- 01 · año: History.com da 1945; Lemelson, «tras la guerra»; APS no da año; IEEE Spectrum cita un relato de 1958 («hace una docena de años», ≈1946). La patente se presentó el 8 de octubre de 1945 (APS, Lemelson) → «mil novecientos cuarenta y cinco» y «ese mismo año piden la patente».
- 01 · la golosina: chocolate según Lemelson, History.com y APS («candy bar»); IEEE cita una «peanut bar» (barra de cacahuete). Se dice «barra de chocolate».
- 01 · escuela: dejó la escuela a los 12 años (Lemelson) o en quinto curso (APS, History.com) → «con unos doce años».
- 01 · palomitas «por todo el laboratorio» (IEEE); huevo dentro de una tetera con un agujero que estalla en la cara de un compañero (APS, IEEE; History.com: «la cáscara reventó»).
- 01 · primer horno: casi 6 pies (≈1,8 m) y ≈750 libras (≈340 kg) (APS, Lemelson, History.com); refrigerado por agua (History.com, IEEE). Año (1946/1947) y precio (3.000 o 5.000 dólares) no coinciden entre fuentes: no se dicen. Sin nombres de empresa ni de modelo (sin marcas).
- 01 · IEEE recoge que, según un investigador de la empresa, el descubrimiento fue gradual y con más gente; el vídeo cuenta la versión de las fuentes divulgativas sin decir que fuera el único.
- 01 · Spencer y su compañero son figuras genéricas (no son retratos).
- 02 · el estudio (Anich et al., *Mammalia*, 2020): tres ejemplares de museo, dos del Field Museum de Chicago y uno de la Universidad de Nebraska → «tres ejemplares de dos museos»; el hallazgo vino de alumbrar ardillas voladoras (brillan rosa) y mirar «el cajón de al lado» (EurekAlert, NatGeo).
- 02 · color: verde o cian (EurekAlert), verde azulado (NatGeo). Absorbe UV de 200–400 nm y devuelve luz visible de 500–600 nm (EurekAlert) → «absorbe esa luz… y la devuelve verde azulada».
- 02 · «otro equipo lo vio en Australia»: NatGeo cita otro trabajo con un ornitorrinco recién encontrado (muerto en una carretera) que brillaba con luz negra; no se dice cómo murió.
- 02 · para qué sirve: no se sabe (NatGeo); camuflaje ante depredadores que ven el UV (hipótesis de NatGeo/Bino) o ninguna función. NatGeo nombra aves rapaces, el bacalao de Murray y dingos: el vídeo enseña un ave rapaz nocturna genérica.
- 02 · 2023: el Western Australian Museum y la Universidad de Curtin revisaron 125 especies y todas tenían algo de fluorescencia (Smithsonian, WA Museum), sobre todo en pelo blanco o claro. Koala, wombat, murciélago (orange leaf-nosed bat) y gato aparecen en las dos fuentes. Algunos expertos creen que es un efecto secundario de las sustancias del pelo (Smithsonian): encaja con «o quizá no sirve para nada».
- 02 · los colores de koala, wombat, murciélago y gato en el vídeo son ilustrativos (las fuentes no dan el color de cada uno).
- 03 · fecha: octubre de 1839 (Library of Congress, Guinness, historyofinformation) o «finales de octubre o principios de noviembre» (blog de la Library of Congress) → «octubre».
- 03 · edad: 30 años (blog LoC; nació el 1 de marzo de 1809, Wikipedia).
- 03 · tiempo quieto: 10–15 minutos (blog LoC, Wikipedia), 3–15 según la luz (Guinness), «varios minutos» (Philadelphia Magazine); Smithsonian y My Modern Met dan alrededor de un minuto → «varios minutos» (mayoría de fuentes).
- 03 · «destapa la cámara y corre»: Smithsonian (quitó la tapa, corrió y se sentó, volvió a tapar) y My Modern Met (corrió al encuadre y luego tapó la lente). Lente de unos prismáticos de teatro («opera glass»): LoC (×2) y historyofinformation.
- 03 · «hace apenas dos meses en París»: el método de Daguerre se hizo público en agosto de 1839 (historyofinformation cita a la LoC: «semanas después del anuncio de agosto»); del 19 de agosto a finales de octubre son unos dos meses. «La primera forma práctica de hacer fotos» = el primer procedimiento fotográfico al alcance del público.
- 03 · patio de la tienda familiar de lámparas (LoC, Guinness, historyofinformation; el blog de la LoC dice «negocio de alumbrado de gas»). Placa de plata (Guinness).
- 03 · «el retrato fotográfico más antiguo que se conserva»: blog de la LoC («earliest extant photographic portrait»). En el *Boulevard du Temple* de Daguerre (1838) salen dos personas de casualidad (Wikipedia), por eso se dice «retrato».
- 03 · inscripción de detrás: «The first light Picture ever taken. 1839» (Smithsonian, Guinness, Philadelphia Magazine, My Modern Met) → «La primera imagen de luz jamás tomada».
- 03 · 187 años: de 1839 a 2026.
- 03 · Cornelius es una figura genérica: peinado corto y ordenado, de pie con los brazos abajo, chaqueta marrón y lazo negro; no copia el daguerrotipo real (despeinado, brazos cruzados, descentrado). La placa del vídeo es un dibujo propio.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 100/100, 02 95/100, 03 96/100; ningún ❌ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Avisos que quedan:
- 02 · «ritmo poco variado» (0,44 frente a 0,45): depende de los tiempos provisionales; con la voz real los cortes se recolocan. Si sigue, quitar un golpe de detalle o alargar un plano.
- 03 · «pocos fondos distintos» (5): es un tema de un solo sitio y una época (el patio de 1839); se alterna con la calle, el escenario, la sala de museo y el fondo neón, y cada plano cambia de encuadre, sujeto y acción.
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-09-banco-k/generadores/bloques.json 1 lotes/2026-12-09-banco-k --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-k/generadores/bloques.json 2 lotes/2026-12-09-banco-k --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-k/generadores/bloques.json 3 lotes/2026-12-09-banco-k --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1209k`.
2. **Montaje con la voz** (desde `lotes/2026-12-09-banco-k/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo o alargar el plano. La primera vez genera todo el arte anterior (≈500 piezas) en `$DIR/0N/_svg_lote`; después solo las piezas nuevas (para ahorrar tiempo se puede copiar ahí el `_svg_lote` de otro lote reciente).
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02 y 03).
4. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-09-banco-k-01-microondas-chocolate_v1.mp4 --md lotes/2026-12-09-banco-k/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-09-banco-k-02-ornitorrinco-brilla_v1.mp4 --md lotes/2026-12-09-banco-k/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-09-banco-k-03-primer-selfie_v1.mp4 --md lotes/2026-12-09-banco-k/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "NACIÓ DE UN CHOCOLATE" --clave "CHOCOLATE" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "EL ORNITORRINCO BRILLA" --clave "BRILLA" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "EL PRIMER SELFIE (1839)" --clave "1839" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de historia si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
