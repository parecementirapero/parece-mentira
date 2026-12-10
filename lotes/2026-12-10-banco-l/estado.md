# Lote 2026-12-10-banco-l — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos; temas reservados en `IDEAS.md` → «Reservados para los bancos 2026-12-10-a … q», línea «l»). Hecho el 2026-12-10 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **100, 100 y 100/100, sin ❌ ni ⚠**. Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | Tus dedos no tienen músculos (los mueven tendones desde el antebrazo, como una marioneta) | 144 (≈51 s) | 834 | 36 | 100/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | Los mosquitos te eligen por tu olor (CO2, calor, ácidos de la piel; Rockefeller 2022) | 141 (≈50 s) | 800 | 36 | 100/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | La primera webcam vigilaba una cafetera (Cambridge 1991, web 1993, subasta 2001) | 134 (≈48 s) | 819 | 34 | 100/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.450 caracteres de ElevenLabs (834 + 800 + 819). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables.

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Son los reservados para este banco; ninguno está en «Usados» (en «Usados» está «Por qué se arrugan los dedos en el agua», que es otro dato).
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1210l.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo; además carga por ruta y guarda con nombre propio `bg_rayosx` del banco c del 2026-12-10, `bg_bosque_noche` del i del 2026-12-10, `bg_musculo` del e, `bg_cuerpo` del m, `bg_salon` del c (→ `bg_salon_1209c`), `bg_campo_noche` del h, `bg_jardin` del j (→ `bg_jardin_1209j`) y `bg_laboratorio` del d (→ `bg_lab_1209d`) del 2026-12-09):
  - 01: `mano_a/b/c` (mano de frente con el antebrazo; fotogramas con dedos distintos doblados, misma caja), `rx_frente` y `rx_frente_tendones|huesos|palma|antebrazo` (radiografía de mano y antebrazo: huesos, músculos del antebrazo, tendones hasta la punta de cada dedo y músculos de la palma; cada variante enciende una parte), `rx_lado_a/b/c` (de lado: dedo estirado / el flexor se contrae y el dedo se dobla / el extensor tira por encima), `tunel_carpiano` y `tunel_carpiano_uno` (la muñeca cortada de través con los nueve tendones y el nervio), `dedo_corte` (dedo cortado a lo largo: huesos, tendones, nervio y arteria, sin músculo), `marioneta_a/b` (la mano movida por una cruceta con hilos), `toca_antebrazo_a/b` (una mano toca el antebrazo mientras la otra mueve los dedos), `lapiz_a/b`.
  - 02: `mosquito_a/b` y `mosquito_lleno` (mosquito tigre de lado, alas arriba/abajo), `mosquito_pica` y `mosquito_pica_lleno` (posado en la piel, la probóscide clavada), `mol_co2`, `mol_acido` (ácido carboxílico), `bacteria`, `bacteria_b`, `iman`, `brazo_media` (antebrazo con media de nailon), `trozo_media`, `caja_a/b` (caja de prueba de dos brazos: los mosquitos en medio / casi todos a un lado), `termica` (busto en imagen térmica), `huevos`, `gota_sangre`.
  - 03: `cafetera_100|60|25|0` y `cafetera_apagada` (cafetera de goteo genérica, sin letras ni marcas), `camara_91` y `camara_91_off` (cámara de caja de 1991, piloto encendido/apagado), `monitor_lleno|vacio` (monitor de tubo beis con la imagen en grises de la cafetera), `pixeles` (la imagen de cerca con la rejilla), `mazo` (mazo de subasta), `visor` (esquinas de visor y punto rojo, sin letras), bustos de dos investigadores genéricos de frente (`inv1_feliz|triste`, `inv2_sorpresa|feliz`); fondos `bg_lab_91` (laboratorio de informática de 1991), `bg_escalera` y `bg_universidad` (universidad antigua genérica, dibujo propio, no un edificio concreto).
  - `comun_1210l.py` = `comun_1210a` (= `comun_1209l` con el `flip` corregido, cambio en seco sin fundido) + `SUELO` de los fondos nuevos y prestados.
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 34–36 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: hilos de la marioneta que se cruzaban; radiografía con los huesos del antebrazo tapando los músculos; mano del lápiz que no se entendía (quitada: solo el lápiz); mosquito posado con las patas dentro de la piel; mosquito del gancho y del cierre cortado por el borde; CO2 que no salía de la boca; cafetera del gancho cortada; rótulos sin tiempo de lectura; pocos fondos distintos en los tres; ritmo poco variado en el 01 y el 03).
- [x] `motor.calidad` provisional sin ❌ ni ⚠ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitar la línea «l» de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 144, 141 y 134 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 01 y 02: «Pocos datos concretos detectados» (ℹ): el contador solo mira cifras y nombres propios; los dos tienen 10–12 imágenes distintas (huesos, tendones, túnel, marioneta… / CO2, calor, piel, medias, caja, ácidos, bacterias…).
- Ningún otro aviso (frase larga y tramo sin dato del 01 arreglados en el guion).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-10)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (una mano enorme moviendo los dedos · un mosquito enorme que se lanza aleteando · la cafetera enorme en el visor, con el café subiendo y goteando) y primeras frases de 5, 4 y 4 palabras.
- **[firme] guiones cortos (130–145)**: 134–144 palabras (≈48–51 s).
- **[firme] Latinoamérica 75 %**: nada solo de España (sin «coger», «guay», «flipar»; «nailon», «ordenadores» se entiende en los dos lados aunque allí se diga «computadoras»: se deja porque es la voz de España; las libras se dan sin pasar a euros). Los temas son universales (la mano, los mosquitos, internet).
- **[tendencia] por tema**: 01 Cotidiano (tema pedido para el banco; el cuerpo es lo más «universal»), 02 Ciencia (67,1 % se queda, 2.325 vistas medias), 03 Histórico (pedido).
- Estructuras distintas: 01 **experimento** («Pruébalo: mueve los dedos y tócate el antebrazo»; 68,1 % se queda), 02 **misterio por pistas** (CO2 → calor → olor → ¿por qué a unos más? → la pista de los ácidos), 03 **reconstrucción** (gana en % visto, 72,3 %, y en «se quedan», 68,2 %: de 1991 a 2001).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos). El del 01 lleva un «no» («Tus dedos no tienen músculos.»), pero es un dato directo, no una negación de un mito: se etiqueta «dato».
- **Experimento del lote: gancho POV en el 03** («POV, eres una cafetera.», 4 palabras; escrito con coma para que la primera frase no se quede en «POV:» suelto). «pov» no tiene ningún vídeo en las estadísticas (es uno de los formatos que funcionan en el nicho según el análisis de Reels virales del 2026-11-16). Lo demás como los que mejor van: Histórico con reconstrucción, 134 palabras, primera imagen grande y en movimiento. Para que el POV se vea y no sea solo texto, el fotograma 0 es la cafetera vista por el visor de una cámara (esquinas y punto rojo), y la segunda frase lo cierra («Y medio mundo te mira por internet.», segundo ≈3). Se espera ≥ 65 % «se quedaron viendo»; si queda por debajo del 60 %, el POV no compensa frente al dato.
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Una mano enorme, de frente, que mueve los dedos sin parar | «Tus dedos no tienen músculos.» (5) | universal |
| 02 | Un mosquito enorme que entra lanzado aleteando | «Los mosquitos te eligen.» (4) | universal |
| 03 | Una cafetera enorme en el visor de una cámara, con el café que sube y gotea | «POV, eres una cafetera.» (4) | universal |

## Matices de las fuentes
- 01 · «no tienen músculos»: dentro del dedo no hay músculos que lo muevan; The Star matiza que solo están los diminutos erectores del pelo de la piel (no mueven nada) → la locución lo dice sin matiz porque habla de los músculos que mueven el dedo. «Solo huesos, tendones, nervios y piel»: simplificación (también hay vasos, grasa y la uña; la arteria se ve en el dibujo del corte).
- 01 · los músculos que doblan y estiran están en el antebrazo: NCBI/InformedHealth («sobre todo»), Exploratorium, The Star y Spokesman. Los de la palma hacen el movimiento fino (NCBI: interóseos y lumbricales; The Star: intrínsecos para el movimiento fino y preciso) → «gestos finos, como escribir o pellizcar».
- 01 · túnel carpiano con nueve tendones: TeachMeAnatomy (4 + 4 + 1) y Cleveland Clinic. Son los flexores (los que doblan); los extensores van por el dorso, no por el túnel → la locución dice «junto a otros ocho» del tendón que dobla, y «otro músculo tira de un tendón por encima» para estirarlo (NCBI: extensores por el dorso hasta las puntas).
- 01 · «más de treinta músculos»: NCBI (más de 30 en la mano), Spokesman y Cleveland Clinic (34); el número cambia según se cuenten o no los del antebrazo → «más de treinta». «Veintisiete huesos entre la mano y la muñeca»: NCBI (27: 8 del carpo, 5 metacarpianos y 14 falanges) y Cleveland Clinic (19 en la mano + 8 en la muñeca).
- 01 · la marioneta es la imagen del vídeo (ninguna fuente usa esa palabra); «tócate el antebrazo y notas cómo se mueve»: Exploratorium (al cerrar el puño se abultan los músculos del antebrazo y los tendones se mueven en la muñeca). «Diez dedos» = las dos manos.
- 02 · solo pican las hembras, por la sangre para los huevos: ASU Ask A Biologist y ScienceDaily (las hembras buscan sangre para reproducirse).
- 02 · CO2 «desde más de diez metros»: TIME (estudio de Current Biology, 10–50 m) y EarthSky (más de 30 m) → la cifra prudente. El calor de cerca: TIME (menos de 1 m) y ASU.
- 02 · estudio de 2022 (De Obaldia et al., *Cell*): Rockefeller, ScienceDaily y NPR. Medias de nailon «en los antebrazos» (en la locución, «en los brazos»), seis horas al día; Aedes aegypti; 64 participantes (8 + 56; no se da la cifra en la locución). «Cien veces más»: Rockefeller y ScienceDaily (la persona 33 frente a la 19). Ácidos carboxílicos del sebo que las bacterias de la piel convierten en olor: ScienceDaily; NPR los llama ácidos grasos → «grasas de la piel». Estable tres años: Rockefeller, ScienceDaily y NPR.
- 02 · no se dice nada de jabón, perfume, comida ni grupo sanguíneo (NPR: el perfume no lo cambia; ASU: ducharse reduce el olor pero no lo quita; el grupo sanguíneo y el ajo, sin pruebas claras) para no afirmar lo que no está claro. La caja del dibujo es una caja de prueba de dos brazos genérica, no el aparato del estudio.
- 03 · 1991 en el laboratorio de informática de Cambridge, para no ir hasta la cafetera y encontrarla vacía: timeline del Computer Laboratory, Wikipedia, HistoryofInformation. «Unos quince investigadores» y «a dos o tres tramos de escalera» solo los da el artículo de Stafford-Fraser en *Communications of the ACM* (fuente primaria) → «unos quince», «varios tramos». En el dibujo hay diez personas y el contador dice 15.
- 03 · 128 × 128 píxeles en grises: Wikipedia y Digital Camera World. Lo de «tres imágenes por minuto» solo sale en Digital Camera World (el artículo de ACM dice «muy lenta» sin cifra) → no se usa.
- 03 · en la web en noviembre de 1993 y «primera webcam»: timeline de Cambridge, Wikipedia, HistoryofInformation (todas la describen así). «Millones de personas»: ACM y The Register. «Medio mundo te mira» es la exageración del gancho POV (la vieron millones en todo el mundo).
- 03 · apagada el 22 de agosto de 2001 y subastada por 3.350 libras: timeline de Cambridge, Wikipedia, The Register y Digital Camera World → «más de tres mil libras». Sin marcas: no se nombra el fabricante de la cafetera, ni la web de subastas, ni el medio que la compró; la cafetera, la cámara y el monitor son dibujos genéricos sin letras.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 100/100, 02 100/100, 03 100/100; ningún ❌ ni ⚠ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres.
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla). Puntos a vigilar con la voz: en el 01, la variación de ritmo está justo en el límite (0,45): si sale «ritmo poco variado», subir `golpes(v, n=…)` en `gen_01.py`; en el 01, los planos de «huesos, tendones» y «nervios y piel» son cortos: si sale ⚠ de lectura, quitar el rótulo «HUESOS» (el subtítulo ya lo dice); en el 03, «LA PRIMERA WEBCAM» y «SENTADOS» van justos de lectura.

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-10-banco-l/generadores/bloques.json 1 lotes/2026-12-10-banco-l --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-l/generadores/bloques.json 2 lotes/2026-12-10-banco-l --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-l/generadores/bloques.json 3 lotes/2026-12-10-banco-l --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1210l`.
2. **Montaje con la voz** (desde `lotes/2026-12-10-banco-l/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo o alargar el plano. La primera vez genera todo el arte anterior (≈500 piezas) y los fondos de los bancos que se reutilizan en `$DIR/0N/_svg_lote`; después solo las piezas nuevas.
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02 y 03).
4. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-10-banco-l-01-dedos-sin-musculos_v1.mp4 --md lotes/2026-12-10-banco-l/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-10-banco-l-02-mosquitos-olor_v1.mp4 --md lotes/2026-12-10-banco-l/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-10-banco-l-03-webcam-cafetera_v1.mp4 --md lotes/2026-12-10-banco-l/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "TUS DEDOS NO TIENEN MÚSCULOS" --clave "MÚSCULOS" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "TE ELIGEN POR TU OLOR" --clave "OLOR" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "LA PRIMERA WEBCAM VIGILABA ESTO" --clave "WEBCAM" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho POV si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
