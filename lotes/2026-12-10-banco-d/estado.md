# Lote 2026-12-10-banco-d — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos). Hecho el 2026-12-10 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **95, 100 y 100/100, sin ❌** (el ⚠ que queda, justificado abajo). Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | Hay hielo en Mercurio, el planeta más cercano al Sol | 136 (≈48 s) | 783 | 37 | 95/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | Los delfines duermen con medio cerebro | 136 (≈48 s) | 764 | 32 | 100/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | Caño Cristales, el río de cinco colores (gancho POV) | 144 (≈51 s) | 747 | 38 | 100/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.290 caracteres de ElevenLabs (783 + 764 + 747). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables.

## Pasos
- [x] Temas (reservados para este banco en `IDEAS.md`) verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Ninguno está en «Usados».
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1210d.py` (carga `ilus_1203t.generar` por ruta y, también por ruta, piezas de los bancos del 2026-12-09: Mercurio y el Sol del banco-f, antena gigante, noche y espacio del banco-e, cometa del banco-i, mar y soplido del banco-a, mar hondo del banco-j; añade solo piezas nuevas con el acabado del vídeo largo): Mercurio con hielo en los polos, cráter polar cortado en tres versiones (solo sombra, con hielo, con hielo y capa oscura), horno encendido, sonda genérica tipo MESSENGER (parasol, cuerpo dorado, paneles), bloque de hielo, capa de hielo translúcida, asteroide; delfín mular de perfil (cola en 2 fotogramas, ojo abierto o cerrado), cerebro de delfín visto desde arriba (despierto, mitad izquierda dormida, mitad derecha dormida), tiburón, ventosa con electrodo, científico (`p_de_pie`, `_pj` sin `largo`); mata de Macarenia en rojo y en verde (2 fotogramas cada una) y suelta, bote de pintura, algas, tubo de protector solar sin marca, nube de lluvia, viajera (`p_de_pie`, brazo en alto); fondos `bg_mercurio_dia`, `bg_mercurio_polo`, `bg_cano` (temporada), `bg_cano_lluvia`, `bg_cano_seco`, `bg_cano_arriba`. `comun_1210d.py` = `comun_1209a` con el `flip` corregido de `comun_1209l` (fotogramas en seco, sin fundido) + `SUELO` de los fondos nuevos.
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 32–38 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: cubito suelto en el fotograma 0, Sol gris en el suelo de Mercurio, suelo de los cráteres que acababa en el aire, el hielo del cráter recortado, la capa de hielo que tapaba también el cielo, delfín cortado en el fotograma 0, el río que salía morado por el agua encima del rojo, rayo de sol que parecía un cometa, caja translúcida en «te agachas», rótulos de las ondas y «4 H» fuera de la zona segura o repetidos en los golpes, un fondo nuevo para «horno» y otro para «¿por qué tan poco?»).
- [x] `motor.calidad` provisional sin ❌ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitarlos de los reservados (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 136, 136 y 144 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 02 y 03: «pocos datos concretos detectados» (ℹ, 5 y 7): el detector solo cuenta cifras y nombres propios; los dos vídeos tienen 10–12 imágenes distintas (medio cerebro, ojo, respiración, electrodos, ondas, 8 horas, turnos, grupo, tiburón, crías · río rojo, cinco colores, pintura, algas, planta, corriente, sol, meses, lluvia, sequía, protector, repelente).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-10)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (Mercurio que entra girando con el hielo brillando · un delfín que pasa nadando con los «zzz» · una mata roja enorme que se mece mientras la cámara avanza por el río rojo) y primeras frases de 4, 4 y 5 palabras.
- **[firme] guiones cortos (130–145)**: 136–144 palabras (≈48–51 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada solo de España («protector solar» y «repelente» se entienden a los dos lados; el 03 es de Colombia; Washington como comparación conocida en toda América); cifras grandes en pantalla con su número.
- **[tendencia] Espacio gana** (2.612 vistas medias, 76,2 % visto): el 01 es de Espacio. 02 Ciencia (67,1 % se queda), 03 Misterio (tema pedido para el banco).
- Estructuras distintas: 01 **comparación** (gana en vistas y en «sigue a los 3 s»: el horno y el hielo, 430 °C y −170 °C), 02 **experimento** (68,1 % se queda: los electrodos y las dos ondas), 03 **misterio por pistas** (¿pintura?, ¿algas?, la planta, el sol, los meses).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho POV en el 03** («Llegas a un río rojo.», 5 palabras, en segunda persona y con la etiqueta «POV» en pantalla). El POV aún no tiene datos en «Por tipo de gancho»; aquí se prueba con imagen literal en el fotograma 0 (la cámara avanza por el río rojo, como si caminaras) y lo demás como en los vídeos que mejor van (144 palabras, rótulos de dato, cierre en bucle). Se espera > 65 % «se quedaron viendo».
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Mercurio enorme que entra girando, con las manchas de hielo del polo norte brillando | «Hay hielo en Mercurio.» (4) | universal |
| 02 | Un delfín que pasa nadando (la cola bate) con los «zzz» saliendo de la cabeza | «Duerme con medio cerebro.» (4) | universal |
| 03 | Una mata roja enorme que se mece en primer plano mientras la cámara avanza por el río rojo | «Llegas a un río rojo.» (5) | universal |

## Matices de las fuentes
- 01 · temperatura de día: hasta 430 °C (NASA Science) y ≈400 °C en el ecuador (Scientific American) → «cuatrocientos treinta grados». «Más que un horno» es una comparación nuestra (un horno de casa llega a 250–300 °C).
- 01 · dentro de los cráteres: ≈ −170 °C justo bajo la superficie (Scientific American, David Paige) y ≈102 K, unos −171 °C (NSSDC); Spaceflight Now da −350 °F (≈ −212 °C) → «unos ciento setenta grados bajo cero».
- 01 · «gira casi derecho»: eje inclinado menos de 1° (JHU Hub, APL). NASA Science dice «unos 2 grados» (son minutos de arco); por eso no se da cifra.
- 01 · 1991: el radar de Arecibo (JPL, JHU, Spaceflight Now) y, el mismo año, Goldstone/VLA (NSSDC) → «radares desde la Tierra», sin nombrar observatorios. «Veinte años después»: MESSENGER entró en órbita en marzo de 2011 y la confirmación se publicó en noviembre de 2012 (JPL, CBS/AP).
- 01 · cantidad: cubriría el área de Washington D. C. con 2 millas (JPL) o 2–2,5 millas (CBS/AP, Spaceflight Now), es decir, 3,2–4 km → «una ciudad como Washington bajo más de tres kilómetros de hielo». Total: 100.000 millones a 1 billón de toneladas (CBS/AP, Spaceflight Now; no se dice en la locución).
- 01 · capa oscura: de 10–20 cm, aislante, «probablemente» compuestos orgánicos (JPL, JHU, APL); el agua y la capa las trajeron «probablemente» cometas y asteroides (JPL, JHU, APL) → «probablemente».
- 01 · la sonda del vídeo es genérica (parasol, cuerpo dorado, paneles), sin logotipos; la antena es la genérica del banco-e.
- 02 · el ojo abierto es el que controla el hemisferio despierto (Scientific American; UTMSI: el ojo del lado contrario al hemisferio dormido se cierra). Lyamin et al. matizan que el ojo cerrado no siempre coincide (≈55–60 % del sueño) → la locución no dice qué lado.
- 02 · respirar: es voluntario (CNRS, UTMSI); si no estuviera despierta al menos una mitad podrían ahogarse (UTMSI; Lyamin et al.: con los dos hemisferios en sueño profundo por anestesia, la respiración se para) → «podría ahogarse».
- 02 · los electrodos: primeros registros de EEG en delfines mulares en 1973 (Mukhametov y Supin, Lyamin et al.; Scientific American cita los EEG de Mukhametov sin año). No se dice el año ni el país en la locución; el científico del vídeo es genérico.
- 02 · horas: ≈8 h al día (UTMSI; Lyamin et al.: 33,9 % del día de sueño lento) y ≈4 h por hemisferio (Lyamin et al.; CNRS: cada hemisferio duerme lo mismo) → «unas ocho… unas cuatro cada mitad». «Como tú» es una comparación nuestra (UTMSI: «similar a las personas»).
- 02 · los tiburones: Scientific American y Lyamin et al. hablan de vigilar a los «depredadores»; el tiburón es el ejemplo visual.
- 02 · crías: nadan sin parar las primeras semanas (CNRS) o meses (Lyamin et al.) → «sus primeras semanas casi no paran de nadar».
- 03 · nombre: la planta hoy se llama *Rhyncholacis clavigera* (Wikipedia); en Colombia se sigue diciendo *Macarenia clavigera* (El Espectador, Javeriana, Vanguardia, El Tiempo) → se usa ese.
- 03 · «casi no existe en ningún otro lugar»: endémica de la zona (El Espectador, El Tiempo; Vanguardia: también en el Guaviare; Wikipedia: también en caños cercanos como Siete Machos) → «casi».
- 03 · los colores: amarillo, verde, azul, negro y sobre todo rojo (Wikipedia, Javeriana, El Espectador). El rojo es la planta con sol y el nivel de agua justo (Atlas Obscura, Javeriana, El Tiempo); el resto, arena amarilla y verde y agua azul (Atlas Obscura) sobre roca oscura (El Espectador) → «la arena, el agua y la roca oscura» (simplificado: parte del verde son otras plantas y la propia Macarenia joven, que solo cita Wikipedia).
- 03 · temporada: junio–noviembre (El Espectador), finales de junio o julio–noviembre (Wikipedia), finales de mayo–noviembre (El Tiempo), lo mejor septiembre–noviembre (Atlas Obscura) → «más o menos de junio a noviembre».
- 03 · lluvias y sequía: Atlas Obscura (en lluvias el agua es demasiado honda y rápida y no pasa la luz; en sequía no hay agua suficiente); Javeriana: la planta sobrevive con el nivel de agua adecuado.
- 03 · protector solar y repelente: Cormacarena pide no usar bloqueador, repelente, perfume ni maquillaje porque la planta es muy sensible a los químicos (Vanguardia) → «piden no llevar…»; se dice «protector solar» porque se entiende a los dos lados.
- 03 · la viajera es genérica; el río del vídeo es una recreación dibujada (sin copiar fotos).

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 95/100, 02 100/100, 03 100/100; ningún ❌ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Avisos que quedan:
- 01 · «ritmo poco variado» (0,45 justo en el límite): depende de los tiempos provisionales; con la voz real los cortes se recolocan. Si sigue, añadir un micro plano más.
- 01 y 02 · ℹ rótulos entre y=1250 y y=1330 («RADAR», «ECO BRILLANTE», «¡CONFIRMADO!», «UNA CIUDAD ENTERA», «3 KM», «LO DECIDE», «RESPIRA»): visibles en el feed; se dejan abajo para no tapar al sujeto.
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla).

## Lo que no quedó del todo bien
- 02 · el delfín del fotograma 0 es mediano (≈960 px de ancho) para que no se corte la cabeza con el zoom que pone `construir`; se lee como «delfín», pero el «medio cerebro» no se ve hasta el segundo plano.
- 03 · el Sol del fondo `bg_cano` sale apagado (gris claro) por la bruma del fondo; donde importa se pinta encima un Sol con `sol()`.
- 03 · `bg_cano_arriba` se repite en varios planos (cambia encuadre, acción y piezas en cada uno).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-10-banco-d/generadores/bloques.json 1 lotes/2026-12-10-banco-d --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-d/generadores/bloques.json 2 lotes/2026-12-10-banco-d --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-d/generadores/bloques.json 3 lotes/2026-12-10-banco-d --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1210d`.
2. **Montaje con la voz** (desde `lotes/2026-12-10-banco-d/generadores/` del repo):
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
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-10-banco-d-01-hielo-mercurio_v1.mp4 --md lotes/2026-12-10-banco-d/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-10-banco-d-02-delfines-medio-cerebro_v1.mp4 --md lotes/2026-12-10-banco-d/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-10-banco-d-03-cano-cristales_v1.mp4 --md lotes/2026-12-10-banco-d/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "HAY HIELO EN MERCURIO" --clave "HIELO" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "DUERME CON MEDIO CEREBRO" --clave "MEDIO CEREBRO" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "EL RÍO DE 5 COLORES" --clave "5 COLORES" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho POV si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
