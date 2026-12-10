# Lote 2026-12-10-banco-p — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos; temas reservados en `IDEAS.md` → «Reservados para los bancos 2026-12-10-a … q», línea «p»). Hecho el 2026-12-10 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **100, 100 y 100/100, sin ❌ ni ⚠**. Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | Las uñas de las manos crecen más del doble de rápido que las de los pies (3,5 frente a 1,6 mm/mes; dedo medio el más rápido) | 140 (≈50 s) | 692 | 35 | 100/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | Por qué pica el agua con gas (el CO₂ se vuelve ácido carbónico; no son las burbujas) | 145 (≈51 s) | 775 | 37 | 100/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | Darvaza, «la puerta del infierno» (iba a arder unas semanas; origen sin documentos) | 143 (≈51 s) | 799 | 37 | 100/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.270 caracteres de ElevenLabs (692 + 775 + 799). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables (con matices, abajo). Lo de que las uñas crecen más **en verano** se quitó del guion: las fuentes se contradicen (ver matices).

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Son los reservados para este banco; ninguno está en «Usados» (la Luna que se aleja «como crecen tus uñas» es otro tema y esa comparación no se repite; «crujirse los nudillos» habla de gas en las articulaciones, no del agua con gas).
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; solo el aviso de longitud (justificado abajo).
- [x] Arte nuevo en `generadores/ilus_1210p.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo; además carga por ruta `papilas` del banco h, `metano_mol` del j, `revista` del f, `bacilo` (como `bact_calor_a/b`, en naranja) y `bg_lab` del c del 2026-12-09, y `bg_desierto` del banco i y `bg_cumbre_noche` del e del 2026-12-10):
  - 01: `mano_unas_a/b/c` (mano derecha por el dorso con las cinco uñas; misma caja, solo cambia lo que asoma el borde libre), `pie_unas_a/b` (pie desde arriba), `dedo_corte` (punta del dedo cortada: hueso, lecho y la raíz/matriz que brilla bajo el pliegue), `teclado` (sin letras), `martillo`, `bandera_meta`, `medico_joven` y `medico_viejo` (busto genérico de frente: no es un retrato de William Bean).
  - 02: `vaso_gas_a/b/c` (vaso con burbujas que suben, fotogramas en seco), `burbuja`, `mol_co2`, `mol_h2co3`, `proton`, `enzima` (la anhidrasa carbónica dibujada como proteína con su hueco activo), `lengua`, `boton_gustativo` y `boton_gustativo_on` (corte con las células del agrio en lima y los nervios), `chispa` (rayo de dolor), `camara_presion` (genérica), `pastilla` (sin letras), `montanero` (genérico de frente, `_pj` sin `largo`).
  - 03: `crater_fuego_a/b/c` (el cráter visto desde el borde con cientos de llamas; los fotogramas cambian la altura de las llamas), `torre_perf`, `crater_corte_gas` y `crater_corte_fuego` (suelo en corte con la bolsa de gas, grietas y el agujero), `antorcha`, `ingeniero` (casco y mono sin insignias), `geologo`, `explorador` (traje plateado colgado de la cuerda), `carpeta` (vacía), `pozo_gas`, `llamita_a/b`; fondos `bg_karakum_noche` (dunas con el resplandor del cráter) y `bg_karakum_dia`. Dibujo propio, sin copiar ninguna foto; sin banderas, mapas ni símbolos.
  - `comun_1210p.py` = `comun_1210a` (= `comun_1209l` con el `flip` corregido, cambio en seco sin fundido) + `SUELO` de `bg_desierto`, `bg_lab` (1460), `bg_cumbre_noche` (1400), `bg_alpes_nieve` (1340), `bg_karakum_noche` y `bg_karakum_dia` (1420).
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 35–37 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: micro planos que duraban 2 s colocados justo antes del corte; barras del «menos de la mitad» demasiado pequeñas; gráfica con monedas cambiada por barras que bajan con manitas; martillo pequeño; burbujas del «¿y las burbujas?» diminutas; plano vacío de Karakum con el cráter humeando a lo lejos; «1960S» → «1960»; brillo del cráter con borde duro; rótulos sin tiempo de lectura; ritmo poco variado del 03).
- [x] `motor.calidad` provisional sin ❌ ni ⚠ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitar la línea «p» de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 140, 145 y 143 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- Ningún otro aviso (un tramo de 13 s sin dato ni pregunta en el 01 se arregló con «¿Y dentro de la mano?»).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-10)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (la mano enorme que entra girando con las uñas que crecen · el vaso de agua con gas con burbujas a chorro y rayos de dolor · la antorcha que cae al cráter y las llamas que estallan) y primeras frases de 5, 5 y 5 palabras.
- **[firme] guiones cortos (130–145)**: 140–145 palabras (≈50 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada solo de España («mal de altura», «bebidas con gas», «tomar»); nada local: cuerpo, bebida y un lugar lejano.
- Temas: 01 y 02 Cotidiano (los pedidos para el banco), 03 Misterio.
- Estructuras distintas: 01 **comparación** (gana en vistas, 2.926: manos contra pies, dedo contra dedo), 02 **experimento** (68,1 % se queda: ratones, cámara a presión y la pastilla), 03 **reconstrucción** (gana en % visto, 72,3 %, y en «se quedan», 68,2 %).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos). El 01 habla de uñas en la primera frase, como el único «orden + comparación cotidiana (uñas)» (80,3 % se queda), pero sin repetir la comparación de la Luna.
- **Experimento del lote: gancho de historia en el 03** («Iba a arder unas semanas.», 5 palabras). «Historia» tiene un solo vídeo: el peor en % visto en YouTube (49,6 %) y en «siguen a los 3 s» (108,2 %), pero el mejor en vistas de TikTok (2.727). Hipótesis: funciona si la historia arranca con el giro (lo que iba a pasar contra lo que pasó) y con la imagen que lo cuenta en el fotograma 0 (la antorcha que cae y el fuego que estalla), y la segunda frase lo cierra en el segundo ≈2 («Y ardió durante décadas.»). Lo demás como los que mejor van (reconstrucción, 143 palabras). Se espera > 65 % «se quedaron viendo» en YouTube y mantener las vistas de TikTok.
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Una mano enorme por el dorso que entra girando; sus uñas crecen a golpes y la del dedo medio brilla | «Tus uñas hacen una carrera.» (5) | universal |
| 02 | Un vaso de agua con gas enorme que entra con las burbujas a chorro; saltan rayos de dolor alrededor | «El agua con gas duele.» (5) | universal |
| 03 | Una antorcha que cae dentro de un cráter y las llamas que estallan con un resplandor naranja | «Iba a arder unas semanas.» (5) | universal |

## Matices de las fuentes
- 01 · cifras: 3,47 y 1,62 mm/mes (Yaemsiri et al. 2010, 22 adultos; Healthline y Clinical Correlations las repiten); Cleveland Clinic ≈3 y ≈1,5; Northwestern ≈3,4 y ≈1,6 → «unos tres milímetros y medio» y «poco más de uno y medio», «menos de la mitad» (1,62/3,47 = 47 %). Rótulos «3,5 MM» y «1,6 MM».
- 01 · renovarse entera: mano unos seis meses (Cleveland, Northwestern, Healthline, EBSCO); pie 12–18 meses (Cleveland), «hasta 18 meses» (Northwestern) → «hasta un año y medio».
- 01 · por qué: no está del todo resuelto; Clinical Correlations da el uso y los pequeños golpes como explicación más citada → «Una explicación:». «Estimulan la raíz» es la forma sencilla de decirlo (Cleveland: la matriz bajo la piel fabrica la uña).
- 01 · mano dominante: Healthline, EBSCO y Clinical Correlations dicen que crece más; pero Yaemsiri (2010) y un estudio indio de 2024 (Indian J Plast Surg) no ven diferencia → «Algunos estudios ven que…».
- 01 · **verano**: Healthline dice que en verano crecen más; EBSCO dice lo contrario (más rápido en invierno) y el estudio de Bean citado en 2024 no vio variación por estaciones → **no se usa**.
- 01 · dedo medio, el más rápido, y meñique, el más lento: Bean (Discover y Live Science), EBSCO; el meñique más lento también en Yaemsiri y Healthline.
- 01 · «un médico midió su propia uña durante treinta y cinco años»: William B. Bean («Nail growth. Thirty-five years of observation», Arch Intern Med 1980; Discover y Live Science): 0,123 mm/día a los 32 años y 0,095 a los 67. No se le nombra; el busto es genérico.
- 02 · mecanismo: NIH/ScienceDaily (Chandrashekar et al., *Science* 2009) y Science News: la anhidrasa carbónica 4 de las células del agrio convierte el CO₂ en ácido (protones y bicarbonato); el ácido carbónico es el paso intermedio (NIH). Los nervios del dolor: NIH (sistema somatosensorial, tacto y dolor), PBS (TRPA1; Wise: «el componente principal es el dolor») y ScienceDaily 2013 («dolor leve») → «los nervios del dolor» y «un dolor suave».
- 02 · ratones: sin células del agrio no responden al CO₂ (Science News); bloquear la enzima lo reduce mucho pero no del todo (NIH, Science News) → «casi no notaban el gas».
- 02 · cámara a presión: Monell 2013 (ScienceDaily y PBS), 12 adultos, presión como a 10 m de profundidad; el picor igual sin burbujas. Que las burbujas lo aumentan: ScienceDaily 2013 → «solo lo refuerzan». El NIH (2009) ya lo comentaba.
- 02 · montañeros: Science News («champagne blues»: un fármaco común contra el mal de altura inhibe la misma enzima) y PBS (los inhibidores de la anhidrasa carbónica para el mal de altura dejan las burbujas y quitan el picor) → «algunos montañeros». No se nombra el fármaco (acetazolamida) ni se recomienda nada.
- 03 · tamaño: 60–70 m (Wikipedia), ≈70 m (Live Science, AFP), 69 m (NatGeo) → «unos setenta metros».
- 03 · origen: la versión de 1971 es la «más contada» (Live Science, Wikipedia, NatGeo); no hay registros (NatGeo, Wikipedia); geólogos turcomanos: hundimiento en los sesenta y fuego en los ochenta (NatGeo, Wikipedia); RFE/RL: «en los sesenta o los setenta». Por eso la locución lo cuenta como «la historia más contada» y luego lo pone en duda. «Iba a arder unas semanas» es el gancho de esa versión (Live Science: esperaban que el metano se quemara en unas semanas); «ardió durante décadas» vale para las dos versiones.
- 03 · motivo del fuego: que el gas no envenenara/asfixiara a nadie (Wikipedia, RFE/RL).
- 03 · explorador: George Kourounis, noviembre de 2013 (NatGeo, Wikipedia); traje reflectante contra el calor; bacterias que no estaban en el suelo de fuera (NatGeo) → «bacterias que no viven fuera del cráter» (dicho como lo encontraron, no como regla universal). El dibujo es un explorador genérico.
- 03 · hoy: pozos para desviar/captar el gas y fuego unas tres veces menor (RFE/RL, Wikipedia); «solo unos pocos focos de llamas pequeñas» (AFP/Dawn, agosto de 2025). Sin política: no se nombra a ningún presidente; «ingenieros soviéticos» es el dato histórico, sin símbolos en el dibujo.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 100/100, 02 100/100, 03 100/100; ningún ❌ ni ⚠ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres.
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla). Si con la voz real sale «ritmo poco variado» en el 03, subir `golpes(v, n=…)` o `partir(v, n=…)` en `gen_03.py`. La hoja del 02 es de justo antes de un último retoque (la molécula de CO₂ ya no arranca invisible en su plano); `calidad-02` sí es de la versión final.

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-10-banco-p/generadores/bloques.json 1 lotes/2026-12-10-banco-p --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-p/generadores/bloques.json 2 lotes/2026-12-10-banco-p --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-p/generadores/bloques.json 3 lotes/2026-12-10-banco-p --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1210p`.
2. **Montaje con la voz** (desde `lotes/2026-12-10-banco-p/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo o alargar el plano. La primera vez genera todo el arte anterior (≈500 piezas) y el de los bancos que se reutiliza en `$DIR/0N/_svg_lote`; después solo las piezas nuevas.
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02 y 03).
4. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-10-banco-p-01-unas-carrera_v1.mp4 --md lotes/2026-12-10-banco-p/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-10-banco-p-02-agua-con-gas_v1.mp4 --md lotes/2026-12-10-banco-p/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-10-banco-p-03-darvaza_v1.mp4 --md lotes/2026-12-10-banco-p/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "TUS UÑAS HACEN UNA CARRERA" --clave "CARRERA" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "EL AGUA CON GAS DUELE" --clave "DUELE" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "IBA A ARDER UNAS SEMANAS" --clave "SEMANAS" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de historia si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
