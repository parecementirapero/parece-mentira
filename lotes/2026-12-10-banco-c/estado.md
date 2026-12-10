# Lote 2026-12-10-banco-c — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos; temas reservados en `IDEAS.md` → «Reservados para los bancos 2026-12-10-a … q», letra c). Hecho el 2026-12-10 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **96, 96 y 91/100, sin ❌** (⚠ justificados abajo). Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | Por qué parpadean las estrellas y los planetas no | 144 (≈51 s) | 818 | 36 | 96/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | La jirafa tiene siete vértebras en el cuello, como tú | 135 (≈48 s) | 755 | 35 | 96/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | Big Ben es la campana, no la torre | 142 (≈50 s) | 772 | 37 | 91/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.350 caracteres de ElevenLabs (818 + 755 + 772). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables.

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Ninguno está en `IDEAS.md` → «Usados» (son los reservados para este banco).
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1210c.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo): estrella que parpadea en 3 fotogramas (`estrella_a/b/c`, el punto salta y cambia de brillo) y en colores (`estrella_roja/verde/azul`), disco de Júpiter hecho de puntos (`disco_puntos_a`, y `_b`/`_c` con los puntos temblando y el contorno quieto), capas de aire frío y caliente (`aire_capas_a/b/c`), observadora de perfil (`T25.p_mira_arriba`) y su busto (`busto` de frente, `_pj` sin `largo`); jirafa de perfil (normal, comiendo con el cuello inclinado, y a rayos X con las 7 vértebras del cuello en piezas superponibles `jirafa_v1…v7` para encenderlas una a una), vértebra de jirafa y vértebra humana a la misma escala, cabeza humana a rayos X (apagada y con las 7 vértebras encendidas), acacia, perezoso colgado (2 fotogramas), fondo `bg_rayosx`; torre del reloj neogótica genérica (de día, de noche y abierta por el campanario), la gran campana (entera, con la grieta y el cuadrado recortado, y rajada como la primera; sin badajo, porque Big Ben no tiene: la golpea un martillo por fuera), martillo (y en espejo), corona genérica, molde con el cazo vertiendo bronce, fundidor (`p_de_pie`), fondo `bg_campanario`. De los bancos del 2026-12-09, cargados por ruta: Venus (f), elefante y `bg_sabana` (l), `bg_andes_noche` (f), `bg_campo_noche` (h), `bg_espacio_hondo` (e). `comun_1210c.py` = `comun_1209l` (con el `flip` corregido: cambio seco entre fotogramas) + `SUELO` de `bg_campanario` (1450), `bg_andes_noche` (1450) y `bg_campo_noche` (1250).
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 35–37 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: campana con perfil de campana de verdad y sin badajo, cabeza de la jirafa cortada al inclinar el cuello, torre que desaparecía en un golpe de detalle, cruz que seguía encima al abrir el campanario, báscula tapada por las vértebras, rótulos fuera de los lados, zoom < 1, efectos amontonados en el gancho del 02, ritmo plano del 03 y planos largos unidos para dar sitio a entender, rótulos subidos a y ≤ 1250).
- [x] `motor.calidad` provisional sin ❌ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitar la línea «c:» de los reservados (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 144, 135 y 142 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 01 · ℹ «pocos datos concretos» (4 cifras y nombres propios): el vídeo es una explicación; las imágenes distintas están en los planos (punto, capas, zigzag, disco de puntos, horizonte, colores, Hubble), no en cifras.
- Ningún otro aviso (tramos sin pregunta ni dato arreglados en el guion del 01 con «¿Y qué le pasa a su luz?» y «¿Y cerca del horizonte?»).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-10)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (una estrella enorme que parpadea · una jirafa a rayos X cuyas vértebras se encienden contando · la gran campana golpeada por el martillo, con ondas) y primeras frases de 3, 4 y 5 palabras.
- **[firme] guiones cortos (130–145)**: 135–144 palabras (≈48–51 s).
- **[firme] Latinoamérica 75 %**: nada de expresiones solo de España; «billones» es igual a los dos lados (10¹²); cifras grandes en pantalla con su número.
- **[tendencia] Espacio gana** (2.612 vistas medias, 76,2 % visto): el 01 es de Espacio. 02 Ciencia (67,1 % se queda), 03 Histórico (tema pedido para el banco).
- Estructuras distintas: 01 **experimento** (2.676 vistas medias, 11 vídeos; el vídeo acaba en una prueba que el espectador puede hacer esta noche: buscar la luz que no tiembla), 02 **comparación** (gana en vistas, 2.926: tu cuello, el del ratón y el de la jirafa), 03 **reconstrucción** (2.888 vistas: la historia de las dos campanas).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de contraste en el 03** («Big Ben es una campana.», 5 palabras, contra lo que casi todo el mundo cree: que Big Ben es la torre). «Contraste» va flojo en «se quedan» (59,6 %, 6 vídeos) pero bien en vistas (2.739, 7); la hipótesis es que fallaba por ganchos largos y sin imagen literal. Aquí el contraste se ve en el fotograma 0 (la campana enorme sonando, no la torre). Lo demás como los que mejor van (reconstrucción, 142 palabras). Se espera > 65 % «se quedaron viendo». Nota: Histórico es el tema más flojo en «se quedan» (59,6 %), así que si sale bajo no se puede atribuir solo al gancho (lo mismo pasó con el 03 del banco a).
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Una estrella enorme que parpadea (salta y cambia de brillo) sobre la Vía Láctea | «Esta estrella parpadea.» (3) | universal |
| 02 | Una jirafa a rayos X con las vértebras del cuello encendiéndose una a una y un contador 1→7 | «Siete huesos, como tú.» (4) | universal |
| 03 | La gran campana, enorme, golpeada por el martillo, con ondas de sonido | «Big Ben es una campana.» (5) | universal |

## Matices de las fuentes
- 01 · el porqué: EarthSky, Britannica, Scientific American y Space.com coinciden (estrellas = puntos; aire turbulento con capas de distinta temperatura y densidad que desvían la luz; planetas = discos pequeños, las desviaciones se compensan o promedian). «Muchas veces por segundo»: Scientific American. «Cada punto tiembla hacia un lado» es la explicación simplificada de EarthSky (un borde del disco se desvía hacia un lado y el otro hacia el otro).
- 01 · horizonte: más aire y más titileo (EarthSky, Britannica, Chandra); destellos de colores en estrellas brillantes bajas (Space.com, Chandra, el caso de Sirio). Los planetas también pueden titilar un poco cerca del horizonte (EarthSky, Britannica): por eso la locución dice «todo parpadea más» solo implícitamente y el cierre es una pregunta («¿Será un planeta?»), no una regla.
- 01 · distancia: Próxima Centauri, ≈4,2 años luz (EarthSky) = 40,2 billones de km (NASA Imagine the Universe) → «unos cuarenta billones de kilómetros» (billón español = 10¹²; en inglés «40 trillion»).
- 01 · el Hubble: Scientific American (sin atmósfera no hay titileo; por eso sus imágenes son nítidas); EarthSky (desde el espacio ni estrellas ni planetas titilan).
- 01 · la observadora es genérica.
- 02 · siete vértebras en jirafa y persona: San Diego Zoo, Giraffe Conservation Foundation, HowStuffWorks, Snopes. «Y las mismas que un ratón» y «casi todos los mamíferos»: Cambridge y Phys.org (Phys.org dice «todos los mamíferos» y luego da las excepciones).
- 02 · tamaño: «hasta 25 cm» (GCF, HowStuffWorks, zoo de Cleveland vía Snopes) y «más de 25,4 cm» (San Diego Zoo); un estudio de 2023 da ≈30 cm de media (Snopes) → «puede medir más de veinticinco centímetros». «Más que tu mano entera» es comparación nuestra (una mano adulta mide ≈18–20 cm). «Las tuyas son diminutas»: sin cifra (Snopes cita a BBC Earth: ≈1,3 cm de alto).
- 02 · cuello de ≈1,8 m y ≈270 kg (San Diego Zoo; HowStuffWorks da ≈270 kg para vértebras y cabeza) → «casi dos metros» y «solo el cuello pesa unos doscientos setenta kilos» (rótulos «≈1,8 M» y «270 KG»).
- 02 · perezosos: «hasta diez» en el de tres dedos (Cambridge) y 8–9 en el de tres dedos y 5–7 en el de dos dedos (Phys.org) → «algunos perezosos, que tienen más», sin cifra. Los manatíes también son excepción (Phys.org) pero no se nombran.
- 02 · «alcanza las hojas más altas»: dato básico de la jirafa (ramoneo en acacias); el porqué evolutivo del cuello largo sigue en debate y no se cuenta.
- 03 · nombres: «Big Ben» es en sentido estricto la Gran Campana (Britannica, Wikipedia, History, Cambridge); la torre se llama torre de Isabel desde 2012 por el jubileo de diamante de Isabel II, 60 años de reinado (Britannica, Wikipedia, History). Britannica dice que antes se llamaba «torre de San Esteban» y Wikipedia «torre del Reloj»: la locución no dice el nombre antiguo.
- 03 · peso: 13,7 t (Britannica, Wikipedia) y «casi 14 t» (Cambridge) → «casi catorce toneladas» (rótulo «13,7 T»).
- 03 · primera campana: se rajó en las pruebas, antes de instalarla (Wikipedia: 1856, de 16 t; History: llegó a Londres en 1856 y se rajó antes de subirla). La segunda, más ligera (History; 13,5 t largas frente a 16, Wikipedia), sonó desde el 11 de julio de 1859 y se agrietó en septiembre, «unos dos meses» (Wikipedia, History, Cambridge: 1859).
- 03 · la causa: el martillo pesaba demasiado (History, Cambridge: «un martillo demasiado pesado»; Wikipedia: el de las pruebas pesaba más del doble de lo especificado). Callada: «más de cuatro años» (History) frente a «hasta 1862», ≈3 años (Britannica) → «pasó años callada».
- 03 · arreglo: girada un octavo de vuelta y martillo más ligero (Wikipedia, History, Cambridge: 200 kg); la grieta no se reparó y sigue (Wikipedia, Cambridge). El cuadrado recortado alrededor de la grieta (Wikipedia) sale en el dibujo, no en la locución. La corona es genérica (no es ninguna corona real ni se dibuja a la reina) y la torre es un dibujo propio, sin logos ni marcas.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 96/100, 02 96/100, 03 91/100; ningún ❌ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Avisos que quedan:
- «Pocos fondos distintos» (01: 4, 02: 3, 03: 5): son temas de un solo sitio (el cielo, la sabana y el negatoscopio, el campanario); se alternan con fondos de color (rayos X, selva del perezoso, fundición) y cada plano cambia de encuadre, sujeto y acción.
- 03 · «ritmo poco variado» (0,45, en el límite): depende de los tiempos provisionales; con la voz real los cortes se recolocan. Si sigue, añadir un micro plano (p. ej. en «rajó» o «sonar») o alargar uno.
- ℹ rótulos entre y=1250 y 1268 (rozan la franja de anuncios, no la tapa la app).
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-10-banco-c/generadores/bloques.json 1 lotes/2026-12-10-banco-c --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-c/generadores/bloques.json 2 lotes/2026-12-10-banco-c --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-c/generadores/bloques.json 3 lotes/2026-12-10-banco-c --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1210c`.
2. **Montaje con la voz** (desde `lotes/2026-12-10-banco-c/generadores/` del repo):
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
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-10-banco-c-01-estrellas-parpadean_v1.mp4 --md lotes/2026-12-10-banco-c/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-10-banco-c-02-jirafa-siete-vertebras_v1.mp4 --md lotes/2026-12-10-banco-c/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-10-banco-c-03-big-ben-campana_v1.mp4 --md lotes/2026-12-10-banco-c/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "¿POR QUÉ PARPADEA?" --clave "PARPADEA" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "7 HUESOS, COMO TÚ" --clave "7 HUESOS" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "BIG BEN NO ES LA TORRE" --clave "NO ES LA TORRE" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de contraste si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
