# Lote 2026-12-09-banco-e — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos; temas reservados en `IDEAS.md` → «Reservados… e»). Hecho el 2026-12-09 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **96, 96 y 91/100, sin ❌** (⚠ justificados abajo). Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | La Voyager 1: su señal tarda un día (un día luz, noviembre de 2026) | 146 (≈52 s) | 786 | 37 | 96/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | El dolor muscular de días después no es ácido láctico | 135 (≈48 s) | 763 | 35 | 96/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | La guerra de los emús (Australia, 1932) | 139 (≈49 s) | 814 | 36 | 91/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.360 caracteres de ElevenLabs (786 + 763 + 814). Ningún tema se cambió: los tres se verificaron con dos o más fuentes fiables.

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Son los reservados para este banco en `IDEAS.md`; ninguno está en «Usados».
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1209e.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo): sonda Voyager de tres cuartos (antena, cuerpo dorado, brazos y antenas de látigo), disco dorado (sin dibujos ni letras copiados), antena gigante de seguimiento (genérica), burbuja del Sol, cohete genérico de los setenta; deportista (`_pj` sin `largo`, de frente: mancuerna abajo y arriba, apretándose el brazo, corriendo de perfil en 2 fotogramas, bustos de dolor y sorpresa), músculo entero y con microrroturas, fibras sanas y rotas, célula de reparación, molécula de ácido láctico, vaso sanguíneo, bolita de lactato, mancuerna; emú corriendo (2 fotogramas de zancada) y de pie, cabeza del emú, soldado australiano de 1932 con sombrero de ala levantada, comandante (busto, neutro y sorprendido, con bigote), granjero, ametralladora genérica (y atascada con humo), camión de plataforma de los años treinta, mapa simplificado de Australia, tanque antiguo, cartucho; fondos `bg_espacio_hondo`, `bg_antena_noche`, `bg_gimnasio`, `bg_cuesta`, `bg_musculo`, `bg_trigal` y `bg_trigal_tarde`. `comun_1209e.py` = `comun_1209a` + `SUELO` de los fondos nuevos + `flip_duro` (cambio seco entre fotogramas: zancadas y mancuerna, sin fundido).
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 35–37 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: sol fantasma repetido en el fondo del espacio, bordes negros por zoom < 1, personas del gimnasio demasiado pequeñas y rótulos sobre sus caras, fundido entre fotogramas que dejaba al emú y al deportista semitransparentes, emú del gancho cortado arriba, rótulos sin tiempo de lectura, más fondos distintos, rótulos dentro de y ≤ 1250).
- [x] `motor.calidad` provisional sin ❌ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitarlos de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 146, 135 y 139 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras (el 01 se pasa en una).
- 02: «pocos datos concretos detectados (5)»: es un tema del cuerpo con imágenes distintas en cada frase (molécula, sangre, calendario, fibras, células, cuesta, músculo que se estira); los datos centrales (menos de una hora, 24–72 h) van en rótulos.
- Arreglados en el guion: cifra «1» en número (01), afirmación sorprendente tarde (01 y 02), frase de más de 22 palabras (01).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-09)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (la sonda que gira y lanza ondas · la molécula que entra girando y se tacha · el emú que cruza corriendo) y primeras frases de 5, 4 y 3 palabras.
- **[firme] guiones cortos (130–145)**: 135–146 palabras (≈48–52 s; [tendencia] 40–50 s gana).
- **[firme] Latinoamérica 75 %**: «agujetas» es palabra de España (en México «agujetas» son los cordones): el gancho y el título dicen «dolor muscular» / «ese dolor» y la locución explica «al que en España llaman agujetas». Nada más solo de España («grupitos», «camión», «gimnasio» valen a los dos lados).
- **[tendencia] Espacio gana** (2.630 vistas medias, 75 % visto): el 01 es de Espacio y además de actualidad (la Voyager llegó a un día luz el 18-11-2026). 02 Cotidiano/cuerpo, 03 Histórico (temas pedidos para el banco).
- Estructuras distintas: 01 **comparación** (gana en % visto: Luna 1,3 s · Sol 8 min · Voyager 24 h), 02 **mito y realidad** (68,6 % visto, 1 vídeo), 03 **reconstrucción** (gana en vistas y en «se quedan»).
- 01 gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos); 02 gancho de **negación** («No es ácido láctico.», 65,8 % se queda, 3 vídeos; formato del nicho).
- **Experimento del lote: gancho de reto en el 03** («Adivina quién ganó.», 3 palabras). Solo hay 1 vídeo con «reto» (52,0 % se queda, 1.212 vistas), así que no se sabe si falla el formato o aquel vídeo. Lo demás como lo que mejor va (Histórico con reconstrucción, 139 palabras, emú enorme en acción en el fotograma 0 y respuesta que se hace esperar hasta el final). Se espera > 65 % «se quedaron viendo» y más comentarios (cierre «¿Tú por quién habrías apostado?»).
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | La sonda Voyager enorme que gira y lanza anillos de radio hacia la cámara | «Su señal tarda un día.» (5) | universal |
| 02 | La molécula de ácido láctico que entra girando y una X roja que la tacha | «No es ácido láctico.» (4) | universal |
| 03 | Un emú enorme que cruza corriendo el trigal levantando polvo | «Adivina quién ganó.» (3) | universal |

## Matices de las fuentes
- 01 · un día luz el 18-11-2026 a las 10:16 UTC: NASA, NASA Science, EarthSky, Sky at Night, Al Jazeera. Distancia: 25.902 millones de km (NASA Science), ≈25.900 (NASA, EarthSky, Sky at Night), ≈26.000 (Al Jazeera) → «casi veintiséis mil millones de kilómetros».
- 01 · «lleva casi cincuenta años volando»: lanzada el 5-9-1977 (NASA Science, EarthSky) → 49 años y 3 meses; el rótulo dice «≈49 AÑOS». Velocidad: 61.155 km/h (NASA), ≈61.000 km/h (NASA Science, Sky at Night; una foto de NASA Science dice 56.000) → «unos sesenta y un mil».
- 01 · Luna ≈1,3 s y Sol ≈8 min 20 s (NASA Science, página del día luz) → «poco más de un segundo» y «unos ocho minutos»; la señal de la Voyager, ≈24 h (NASA, NASA Science, Al Jazeera).
- 01 · «burbuja del Sol» = heliosfera; salió en agosto de 2012 (NASA Science, el 25-8 según Sky at Night) y es la primera nave en el espacio interestelar (NASA, EarthSky).
- 01 · el disco: «disco de cobre dorado con imágenes y sonidos de la Tierra» para quien lo encuentre (NASA, EarthSky, Al Jazeera). El dibujo es un disco dorado genérico (sin los grabados de la tapa).
- 01 · «pierde cuatro vatios al año»: NASA (2026), JPL y Space.com. «Algún día dejará de hablarnos»: NASA («un día ya no podrá comunicarse»); Sky at Night lo sitúa hacia 2036.
- 01 · **OJO al publicar**: desde el 14-11-2026 la sonda no manda datos científicos ni técnicos, aunque sí llega su señal portadora (NASA, IFLScience, Neoteo; sin resolver a principios de diciembre). Por eso la locución dice «su señal todavía llega» (cierto: llega la portadora) y no habla de datos. Antes de generar la voz, mira el estado de la misión: si la NASA da la sonda por perdida, cambia las dos frases del final.
- 01 · la antena gigante es genérica (no es ninguna estación real); el cohete, uno genérico de los setenta.
- 02 · el lactato se elimina «en una hora más o menos» (Houston Methodist) o «en 15–20 minutos» (UC Health) → «en menos de una hora». Scientific American: poca relación entre el lactato tras el ejercicio y el dolor de días después.
- 02 · el dolor aparece a las 24–72 h (Houston Methodist, Scientific American); 24–48 h con pico hacia las 72 h (UC Health); 24–48 h y baja tras 72 h (ACE) → «entre veinticuatro y setenta y dos horas después».
- 02 · causa: microrroturas en el músculo y el tejido que lo rodea + inflamación de la reparación (Houston Methodist, UC Health, ACE); Scientific American dice que la causa exacta aún no se conoce del todo, pero la mayoría de estudios apuntan a eso. «Manda células a repararlas»: macrófagos y neutrófilos (UC Health).
- 02 · cuesta abajo / al frenar: las contracciones excéntricas (el músculo se alarga mientras hace fuerza) dañan más; correr cuesta abajo da el peor dolor (Scientific American, ACE: bajar la pesa, cuesta abajo).
- 02 · «la próxima vez dolerá menos»: adaptación rápida (ACE: a esa intensidad no vuelve a doler; UC Health: el entrenamiento regular mejora la recuperación).
- 02 · «agujetas»: en México se dice también de los cordones; por eso el gancho no la usa y la locución la presenta como palabra de España.
- 03 · ≈20.000 emús (Wikipedia, Britannica, NatGeo, Scientific American); «del oeste del país»: Australia Occidental, distrito de Campion (Wikipedia, Britannica).
- 03 · «muchos de ellos antiguos soldados»: granjeros excombatientes de la Primera Guerra Mundial (Wikipedia, Scientific American).
- 03 · «un comandante, dos soldados y dos ametralladoras»: el comandante Meredith con el sargento McMurray y el artillero O'Halloran, y dos ametralladoras Lewis (Wikipedia, Britannica; NatGeo: «tres soldados y dos ametralladoras»).
- 03 · emús a 50 km/h: NSW National Parks (hasta 50 km/h) y San Diego Zoo (≈48 km/h) → «casi cincuenta». NatGeo da 55 mph y no se usa (no cuadra con las otras).
- 03 · «una ametralladora en un camión… no los alcanzaba»: Wikipedia (montarla en un camión también falló) y Britannica (los emús dejaban atrás a los camiones en terreno abrupto). «Y una se atascó»: el 4-11 (Wikipedia, Scientific American); no consta si fue la misma del camión, por eso «una».
- 03 · «a la semana… se retiró»: empezó el 2-11 y se retiró el 8-11 tras la mala prensa (Wikipedia, Britannica: burla nacional e internacional); volvió el 12–13-11 (Wikipedia, Britannica) y el comandante se retiró del todo el 10-12.
- 03 · «unas diez balas por cada emú»: informe de Meredith (986 con 9.860 balas, Wikipedia; ≈10 por emú, Scientific American). Las cifras están discutidas; no se dice cuántos emús murieron (sin regodearse en la violencia: no se ve ningún disparo ni ningún animal herido).
- 03 · «como si fueran tanques»: cita de Meredith, «la invulnerabilidad de los tanques» (Wikipedia, Britannica, NatGeo).
- 03 · «los emús se quedaron»: los emús, «vencedores» (Britannica, NatGeo); después llegaron recompensas por emú y vallas (no se cuenta).
- 03 · las personas son genéricas (no son retratos de Meredith ni de nadie real); el mapa de Australia es un contorno simplificado.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 96/100, 02 96/100, 03 91/100; ningún ❌ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Avisos que quedan:
- «Pocos fondos distintos» (5 en cada uno): son temas de un solo sitio (el espacio, el gimnasio/cuerpo, el trigal); se alternan con insertos (amanecer del despegue, antena de noche, dormitorio, cuesta, granja, despacho antiguo) y cada plano cambia de encuadre, sujeto y acción.
- 03 · «ritmo poco variado» (0,44 frente a 0,45): depende de los tiempos provisionales; con la voz real los cortes se recolocan. Si sigue, añadir un micro plano más o quitar un golpe.
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla).

## Cuando haya voz
1. **Antes**: comprobar el estado de la Voyager 1 (ver «OJO al publicar» arriba).
2. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-09-banco-e/generadores/bloques.json 1 lotes/2026-12-09-banco-e --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-e/generadores/bloques.json 2 lotes/2026-12-09-banco-e --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-e/generadores/bloques.json 3 lotes/2026-12-09-banco-e --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1209e`.
3. **Montaje con la voz** (desde `lotes/2026-12-09-banco-e/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo o alargar el plano. La primera vez genera todo el arte anterior (≈500 piezas) en `$DIR/0N/_svg_lote`; después solo las piezas nuevas.
4. **Hoja y render** (desde la raíz del repo, de uno en uno):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02 y 03).
5. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-09-banco-e-01-voyager-1_v1.mp4 --md lotes/2026-12-09-banco-e/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-09-banco-e-02-no-es-acido-lactico_v1.mp4 --md lotes/2026-12-09-banco-e/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-09-banco-e-03-guerra-de-los-emus_v1.mp4 --md lotes/2026-12-09-banco-e/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
6. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "SU SEÑAL TARDA UN DÍA" --clave "UN DÍA" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "NO ES ÁCIDO LÁCTICO" --clave "NO" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "ADIVINA QUIÉN GANÓ" --clave "GANÓ" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
7. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de reto si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
