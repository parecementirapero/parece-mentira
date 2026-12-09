# Lote 2026-12-09-banco-g — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos). Hecho el 2026-12-09 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **100, 100 y 100/100, sin ❌ ni ⚠**. Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | Valles Marineris, la grieta de 4.000 km de Marte | 133 (≈47 s) | 752 | 37 | 100/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | Por qué algunos estornudan al mirar al sol (reflejo fótico) | 145 (≈51 s) | 743 | 38 | 100/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | Las líneas de Nazca (y las 303 figuras halladas con IA) | 143 (≈51 s) | 870 | 37 | 100/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.370 caracteres de ElevenLabs (752 + 743 + 870). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables.

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Los tres son los «Reservados» de `IDEAS.md` para el banco g; ninguno está en «Usados» (los fosfenos del 2026-11-29-tarde 03 nombran el estornudo de pasada, con otro dato). El Olympus Mons no se nombra: los volcanes de Tharsis salen pequeños y sin nombre.
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1209g.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo): Marte con y sin Valles Marineris (mismo lienzo, para que la grieta «se abra»), el cañón visto desde arriba, el Gran Cañón a la misma escala, silueta sencilla de Estados Unidos (sin banderas), cortes a escala de los dos cañones (7 km frente a menos de 2), la corteza en tres fases (se hincha, se estira y se abre, se hunde), roca, sonda genérica de los setenta (sin marcas), fondo `bg_valles` (desde el borde del cañón); cara de una chica que entrecierra los ojos, aguanta y estornuda (`busto` de frente, `_pj` sin `largo`; la nube de gotas va encima), caballero del siglo XVII con gorguera (genérico, no un retrato de Bacon; con ojos abiertos y cerrados), la chica de pie, familia (padre, madre, hija, hijo; `p_de_pie`), nube de estornudo, cabeza en corte con ojo, nariz y cerebro (los nervios se dibujan en el montaje con `flecha`), doble hélice; cinco figuras de Nazca **dibujadas por nosotros** (colibrí, mono, araña, llama y humanoide: trazos inventados en `FIGURAS`, no calcos de fotos), el suelo de cerca con la franja despejada, piedra rojiza, avioneta de los años treinta de perfil y desde arriba (sin marcas), pantalla con la foto aérea y recuadros, dos personas nazcas y un investigador (`p_de_pie`); fondos `bg_pampa` (desde arriba, con líneas y trapecios), `bg_pampa_lisa` y `bg_pampa_suelo` (a ras de suelo). Aristóteles es el `griego` genérico de la biblioteca. `comun_1209g.py` = `comun_1209a` + `SUELO` de `bg_valles` (1480), `bg_pampa_suelo` (1520), `bg_salida_luz` (1500) y `bg_playa_verano` (1500).
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 37–38 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: fondo de la Vía Láctea con árboles cambiado por nebulosas en los planos de espacio; cortes del cañón y de la corteza alargados para que no quede un hueco abajo; río del 01 que ahora baja por el cañón; flechas «→» que la fuente no tiene, cambiadas por texto; avioneta del 03 con `recorrido` para que no reaparezca al principio en el golpe; personas de «1 de cada 3» sobre un fondo de día; rótulos de las barras y de los cortes subidos a y ≤ 1250; más fondos distintos).
- [x] `motor.calidad` provisional sin ❌ ni ⚠ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 133, 145 y 143 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 02: «pocos datos concretos detectados (9)»: el detector cuenta cifras y nombres propios; el guion da además el mecanismo (ojos cerrados, cables cruzados, sitio oscuro, herencia), que son imágenes distintas en pantalla.
- Ningún otro aviso (gancho, afirmación antes del segundo 3,5, frases largas arreglados en el guion).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-09)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (Marte que gira y la grieta que se abre · una cara enorme que estornuda hacia la cámara · un colibrí gigante que se va trazando sobre la pampa mientras la cámara baja) y primeras frases de 5, 5 y 3 palabras.
- **[firme] guiones cortos (130–145)**: 133–145 palabras (≈47–51 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada de expresiones solo de España (se quitó un «os pasa»: el cierre es «¿A alguien de tu familia le pasa?»); comparaciones que se entienden a los dos lados (Estados Unidos de costa a costa, el Everest, el Gran Cañón); Nazca es un tema muy cercano para el público de Perú y de toda Latinoamérica. Cifras grandes en pantalla con su número.
- **[tendencia] Espacio gana** (2.630 vistas medias, 75 % visto): el 01 es de Espacio. 02 Cotidiano (tema pedido), 03 Histórico.
- Estructuras distintas: 01 **comparación** (gana en % visto, 72,3 %: el Gran Cañón ×10, Estados Unidos, el Everest), 02 **experimento** (68,1 % se queda: la prueba de Bacon con los ojos cerrados), 03 **reconstrucción** (gana en vistas y en «se quedan», 68,2 %: cómo se hicieron y cómo se encontraron).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de orden en el 03** («Mira desde arriba.», 3 palabras). «Orden» lleva 3 vídeos con 68,1 % «se quedan» (y el de «orden + comparación cotidiana», 80,3 %), pero 58,6 % de media visto en 4 vídeos: aún no se sabe si funciona. Aquí la orden es literal y se cumple en el fotograma 0 (la cámara mira desde arriba y la figura se va dibujando), y lo demás va como los que mejor van (Histórico, reconstrucción, 143 palabras). Se espera > 68 % «se quedaron viendo».
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Marte enorme que gira mientras la grieta se abre y se ilumina de punta a punta | «Marte tiene una grieta gigante.» (5) | universal |
| 02 | Una cara enorme al sol que entrecierra los ojos y estornuda hacia la cámara | «Miras al sol y estornudas.» (5) | universal |
| 03 | Un colibrí gigante que se va trazando sobre la pampa, visto desde arriba mientras la cámara baja | «Mira desde arriba.» (3) | universal |

## Matices de las fuentes
- 01 · largo: ≈4.000 km (Space.com, Britannica, Science in School/ESA), «más de 4.000» (ESA), 3.870 km (NASA) → «unos cuatro mil».
- 01 · hondo: hasta 7 km (Science in School), 8 km (NASA APOD), ≈9–10 km (Britannica, ESA, Space.com) → «en algunos tramos pasa de siete kilómetros»; «casi un Everest» (8,8 km) es la comparación de NASA JPL («borde casi tan alto como el Everest»). El Gran Cañón: 1,8 km (NASA APOD) → «no llega a dos».
- 01 · «unas diez veces más largo»: ESA, Science in School y NASA JPL (10 veces); Space.com da ≈11.
- 01 · «cruzaría Estados Unidos de costa a costa»: NASA JPL y NASA Science; Space.com: de Los Ángeles al Atlántico. El mapa es una silueta sencilla, sin Alaska ni banderas.
- 01 · origen: la subida volcánica de Tharsis estiró y rajó la corteza, que se hundió en fosas (ESA, Space.com, Britannica); después derrumbes, erosión y quizá agua (ESA, Space.com) → «quizá el agua». «Hace miles de millones de años»: ≈3.500 millones (Space.com), «en los primeros mil millones de años» (ESA). «No fue un río»: a diferencia del Gran Cañón, lo abrió la tectónica (todas las fuentes); el agua solo lo retocó.
- 01 · Mariner 9: lo descubrió y le da nombre (Britannica, Space.com); «la primera que dio vueltas a otro planeta» (Space.com). Sin año en la locución (Britannica dice 1971, cuando llegó; Space.com 1972, por las fotos). La sonda dibujada es genérica.
- 02 · proporción: 18–35 % (Scientific American, Cleveland Clinic, Wikipedia), 10–35 % (PBS); «hasta un tercio» (Scientific American) → «hasta a una de cada tres personas». Las fuentes avisan de que no hay estudios grandes.
- 02 · herencia: autosómica dominante; con uno de los padres, ≈50 % (Cleveland Clinic, Scientific American) → «la mitad de probabilidades».
- 02 · Aristóteles (siglo IV a. C., «Problemas»: el calor del sol) y Bacon (principios del siglo XVII, al sol con los ojos cerrados, no estornudó): Scientific American y Wikipedia; PBS confirma Aristóteles. ≈350 a. C. → ≈1600: «casi dos mil años después». Bacon creía que la luz hacía lagrimear y eso picaba en la nariz (idea descartada): no se cuenta.
- 02 · mecanismo: no está demostrado; la teoría más aceptada es el cruce entre el nervio trigémino (sensibilidad de la nariz) y el óptico (PBS, Scientific American, Cleveland Clinic) → «Quizá, cables cruzados». Más fuerte al pasar de oscuridad a luz (Wikipedia; Scientific American: lo dispara el cambio de intensidad).
- 02 · las personas son genéricas; el caballero con gorguera no es un retrato de Bacon y el sabio griego es el `griego` genérico de la biblioteca.
- 03 · época: cultura nazca ≈200 a. C.–600 d. C. (Britannica), ≈1–700 d. C. (NatGeo), «unos 2.000 años» (Britannica, Science Japan) → «hace unos dos mil años». Algunas líneas son anteriores (Paracas, Britannica): no se dice.
- 03 · tamaños: de 46 a 285 m (Britannica), de 15 a 365 m (NatGeo) → «algunos miden cientos de metros».
- 03 · cómo: quitando la grava rojiza para dejar la tierra clara (NatGeo, los dos artículos). Conservación: casi no llueve (menos de 2,5 cm al año, NatGeo; Britannica: clima seco) → «casi nunca llueve».
- 03 · fama: estudios desde 1926; se hicieron famosas por los pilotos de los vuelos comerciales de los años treinta (NatGeo, los dos artículos). La avioneta dibujada es genérica.
- 03 · IA: 303 figuras nuevas en seis meses de campo (sept. 2022–feb. 2023), casi el doble de las 430 conocidas (PNAS, NatGeo, Science Japan); publicado en PNAS en septiembre de 2024 → «En dos mil veinticuatro, un equipo japonés publicó su hallazgo». Universidad de Yamagata con IBM: no se nombra la empresa. Son de ≈9 m de media, cerca de los senderos (43 m de media) y, según los autores, «para verlas al caminar» → «quizá».
- 03 · las figuras son dibujo propio con el estilo de las de Nazca, no copias de las reales ni de fotos.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 100/100, 02 100/100, 03 100/100; ningún ❌ ni ⚠ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla). Lo que se puede mejorar al montar con voz: el 02 tiene 6 fondos pero el de la playa se repite bastante (hasta 11 s seguidos en tramos de la familia y de Bacon al sol); el colibrí del 03 sale en 6 planos (cambia de encuadre y de acción, pero es el sujeto recurrente).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-09-banco-g/generadores/bloques.json 1 lotes/2026-12-09-banco-g --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-g/generadores/bloques.json 2 lotes/2026-12-09-banco-g --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-g/generadores/bloques.json 3 lotes/2026-12-09-banco-g --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1209g`.
2. **Montaje con la voz** (desde `lotes/2026-12-09-banco-g/generadores/` del repo):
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
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-09-banco-g-01-valles-marineris_v1.mp4 --md lotes/2026-12-09-banco-g/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-09-banco-g-02-estornudo-sol_v1.mp4 --md lotes/2026-12-09-banco-g/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-09-banco-g-03-lineas-nazca_v1.mp4 --md lotes/2026-12-09-banco-g/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "MARTE TIENE UNA GRIETA" --clave "GRIETA" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "MIRAS AL SOL Y ESTORNUDAS" --clave "ESTORNUDAS" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "SOLO SE VEN DESDE ARRIBA" --clave "DESDE ARRIBA" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de orden si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
