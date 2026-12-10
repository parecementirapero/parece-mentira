# Lote 2026-12-10-banco-q — estado

_Banco de vídeos para cuando haya créditos de voz (2 vídeos; temas reservados en `IDEAS.md` → «Reservados para los bancos 2026-12-10-a … q», línea «q»). Hecho el 2026-12-10 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **100 y 100/100, sin ❌ ni ⚠**. Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | Los círculos de hadas de Namibia (termitas o plantas que se ordenan solas; debate abierto) | 133 (≈47 s) | 760 | 35 | 100/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | El Salar de Uyuni, el espejo más grande del mundo (Bolivia) | 141 (≈50 s) | 760 | 35 | 100/100 | `hojas/02-hoja-provisional.jpg` |

El lote necesita ≈1.520 caracteres de ElevenLabs (760 + 760). Ningún tema se cambió: los dos se pudieron verificar con dos o más fuentes fiables.

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Son los reservados para este banco; ninguno está en «Usados».
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1210q.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo; además carga por ruta `_de_pie_sombrero` del banco e del 2026-12-09 —para el biólogo, la científica y la viajera, de frente, `_pj` sin `largo`—, `bg_andes_noche` del f del 2026-12-09, `llama` del banco a y `lupa` del banco i del 2026-12-10):
  - 01: fondos `bg_namib` (llanura de hierba con la red de círculos en perspectiva hasta las dunas rojas), `bg_namib_noche`, `bg_namib_ocaso`, `bg_namib_arriba` (vista desde el cielo en red de panal; los centros se exportan en `CIRC_ARRIBA` para los anillos y hexágonos del montaje) y `bg_corte_namib` (suelo cortado: círculo pelado en el centro y raíces de la hierba de los bordes); piezas `circulo_arriba`, `circulo_lado`, `agua_suelo`, `nido_termitas`, `termita_a/b` (fotogramas: patas y mandíbulas), `mata_raiz_verde`, `mata_raiz_seca`, `raiz_mordida`, `raiz_sana`, `hada` (lucecita con alas, sin cara: no es ningún personaje), `biologo_0/2`, `cientifica_0/2` (genéricos, no retratos).
  - 02: fondos `bg_uyuni` (sal blanca con polígonos de seis lados en perspectiva, volcán genérico), `bg_uyuni_espejo` (cielo y nubes reflejados, el horizonte casi no se ve), `bg_uyuni_lago` (el lago antiguo) y `bg_corte_salar` (costra y capas con salmuera); piezas `costra_hex`, `todoterreno` (genérico, sin letras ni marcas), `nivel` + `burbuja`, `nube_lluvia_a/b`, `bateria` (sin letras), `cristal_sal`, `viajera_0/2`.
  - `comun_1210q.py` = `comun_1210a` (con el `flip` corregido de `comun_1209l`, cambio en seco sin fundido) + `SUELO` de los fondos nuevos + `refleja` (pieza y su reflejo boca abajo con `ey=-1`, para el espejo), `hexagono` y `aro` (contornos que se dibujan).
- [x] `gen_01.py` y `gen_02.py` (método denso, 35 planos cada uno atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: polígonos de sal mal enlosados; reflejo del todoterreno separado de las ruedas; todoterreno cortado en el fotograma 0; bloque de suelo de la mata que flotaba; nido de termitas apelotonado en una esquina; postura «en jarras» que salía con los brazos cruzados (descartada); contador «HACE 20.855 AÑOS» a medio correr → rótulo fijo; rótulos sin tiempo de lectura; ritmo poco variado y pocos planos largos en el 01 → pistas fusionadas en planos de respiro; pocos fondos → atardecer del Namib).
- [x] `motor.calidad` provisional sin ❌ ni ⚠ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los dos temas a `lotes/IDEAS.md` → «Usados» y quitar la línea «q» de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- 133 y 141 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- Ningún otro aviso (la afirmación antes del segundo 3,5 y el tramo de 14 s sin dato del 01 se arreglaron en el guion: «Son millones, en Namibia.» y «más de mil setecientos círculos»).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-10)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (el círculo de hadas enorme que entra girando mientras una línea lo traza · el todoterreno que cruza a toda velocidad el espejo con su reflejo) y primeras frases de 5 y 4 palabras.
- **[firme] guiones cortos (130–145)**: 133 y 141 palabras (≈47 y 50 s).
- **[firme] Latinoamérica 75 %**: nada solo de España («teléfono» y no «móvil», sin «coche» en la locución); el 02 es de Bolivia, muy cercano al público latinoamericano.
- Los dos son **Misterio** (tema pedido para el banco; Misterio tiene pocos datos: 2 vídeos). Estructuras distintas: 01 **misterio por pistas** (pedida; 64,5 % se queda), 02 **comparación** (gana en vistas, 2.926: el cielo y su reflejo, 10.000 km² frente a menos de 1 m, una persona junto a la flecha).
- 01: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos), aquí en forma de misterio («Nadie sabe quién dibujó esto.»).
- **Experimento del lote: gancho de pregunta en el 02** («¿Dónde termina el cielo?», 4 palabras). «Pregunta» es el mejor gancho en % visto (76,9 %, 3 vídeos) y en «siguen a los 3 s» (133,4 %), pero el peor en «se quedan» (47,7 %, 1 vídeo). Igual que en el banco a, la pregunta señala lo que se ve en el fotograma 0 (el todoterreno y las nubes en el suelo, sin horizonte) y se contesta en la segunda frase («Aquí no se sabe.», segundo ≈2). Lo demás como los que mejor van (comparación, 141 palabras). Se espera > 65 % «se quedaron viendo» sin perder el % visto.
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Un círculo de hadas enorme, visto desde el cielo, que entra girando mientras una línea cian lo dibuja | «Nadie sabe quién dibujó esto.» (5) | universal |
| 02 | Un todoterreno que cruza a toda velocidad el espejo de agua, con su reflejo boca abajo y nubes en el suelo | «¿Dónde termina el cielo?» (4) | universal |

## Matices de las fuentes
- 01 · «millones»: EurekAlert (Gotinga) y Cosmos. «Casi dos mil kilómetros»: NatGeo (≈2.000 km de Angola a Sudáfrica), Smithsonian (≈1.200 millas ≈ 1.930 km), Eos («más de 1.600 km»), CNN (1.100 millas) → «casi dos mil». La locución dice «en Namibia», donde está la mayoría (la franja llega a Angola y Sudáfrica).
- 01 · tamaño: Princeton (2–35 m), CNN (10–65 pies ≈ 3–20 m), NatGeo («más de 20 m») → «desde dos hasta más de veinte metros». Duración: NatGeo 2013 (30–60 años) y NatGeo («décadas»); el modelo de Princeton, de pocos años a más de 200 → «pueden durar décadas».
- 01 · «círculos de hadas»: el nombre viene de una creencia popular sobrenatural (NatGeo, Princeton); la lucecita del vídeo es un dibujo propio, sin cara, no un personaje.
- 01 · anillo de hierba más espesa: NatGeo (anillo de hierba perenne), Eos (borde muy vegetado), EurekAlert (la hierba del borde sigue verde).
- 01 · agua bajo el círculo: Hamburgo 2023 (medidas a 4 profundidades: el subsuelo guarda agua mucho tiempo) y NatGeo 2013 (suelo muy húmedo). No se dice «meses» (no lo encontré igual en dos fuentes) → «mucho tiempo».
- 01 · termitas: «más de 1.700 círculos» con termitas de arena (Hamburgo 2023); Juergens (Hamburgo, alemán) dice que se comen las raíces y se aprovechan del agua (NatGeo 2013, Hamburgo 2023: «ventaja por el agua guardada»).
- 01 · el otro equipo: Getzin et al. 2022 (Gotinga, también alemán: la locución solo dice «otro equipo»): la hierba de dentro muere a los ≈10–20 días de la lluvia, sin daño de termitas en las raíces (el daño llega a los 50–60 días, ya muerta); la de alrededor se lleva el agua (EurekAlert, Cosmos).
- 01 · «como un panal»: Eos (patrón de panal) y Princeton (mosaico hexagonal). «¿O las dos cosas?»: Princeton 2017 (termitas y plantas a la vez). El debate sigue abierto (Cosmos, CNN, Eos, Smithsonian, Hamburgo 2023 rebate a Getzin): el vídeo no da un ganador.
- 02 · tamaño: Wikipedia (≈10.582 km²), Discovery (10.583 km²), ESA, NASA y Space.com («más de 10.000 km²») → «más de diez mil kilómetros cuadrados»; «el desierto de sal más grande del mundo»: «salt flat/pan» más grande (ESA, NASA, Wikipedia).
- 02 · altura: Wikipedia 3.656 m (3.663 en la ficha), Discovery 3.658 m, NatGeo «casi 12.000 pies» → «más de tres mil seiscientos metros».
- 02 · lago: NASA EO («hace unos 40.000 años un gran lago cubría el suroeste de Bolivia»; al secarse dejó la costra de sal) y Wikipedia (lago Minchin, ≈30.000–42.000 años; después Tauca y Coipasa) → «hace unos cuarenta mil años».
- 02 · espejo: NatGeo y Discovery (lluvias de diciembre a abril; capa fina de agua que refleja el cielo; Discovery: hasta ≈50 cm), Wikipedia («el espejo más grande del mundo»), NASA EO.
- 02 · plano: Wikipedia, ESA y Space.com (la altura varía menos de 1 m en todo el salar); NASA lo matiza («la pendiente justa» en algunas zonas) → «casi perfectamente plano».
- 02 · satélites: ESA (altímetros de radar de CryoSat y Sentinel-3), NASA EO (altímetros e imágenes), Wikipedia (ICESat-2, Landsat-5, Sentinel-1A/3B) → «los científicos lo usan para calibrar satélites». El satélite dibujado es genérico.
- 02 · litio: ESA y Space.com («uno de los depósitos más ricos del mundo», ≈9 millones de t), NASA EO (segundo mayor depósito), Wikipedia (Bolivia ≈22 % de los recursos conocidos) → «una de las mayores reservas de litio del mundo». Baterías: ESA, NASA EO, NatGeo (portátiles, teléfonos y coches eléctricos).
- 02 · la llama, la viajera y el todoterreno son genéricos (dibujo propio, sin marcas); el volcán del fondo no copia ninguna foto.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 100/100, 02 100/100; ningún ❌ ni ⚠ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los dos. Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla). Si con la voz real salen rótulos sin tiempo en el 01 (planos de pista con dos rótulos), acortar el segundo rótulo; si sale «ritmo poco variado», subir `golpes(v, n=…)` en `gen_0N.py`.

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-10-banco-q/generadores/bloques.json 1 lotes/2026-12-10-banco-q --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-q/generadores/bloques.json 2 lotes/2026-12-10-banco-q --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1210q`.
2. **Montaje con la voz** (desde `lotes/2026-12-10-banco-q/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo o alargar el plano. La primera vez genera todo el arte anterior (≈500 piezas) y el de los bancos que se reutiliza en `$DIR/0N/_svg_lote`; después solo las piezas nuevas.
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02).
4. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-10-banco-q-01-circulos-de-hadas_v1.mp4 --md lotes/2026-12-10-banco-q/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-10-banco-q-02-salar-de-uyuni_v1.mp4 --md lotes/2026-12-10-banco-q/calidad-02.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "¿QUIÉN HIZO ESTOS CÍRCULOS?" --clave "CÍRCULOS" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "EL ESPEJO MÁS GRANDE" --clave "ESPEJO" --salida $DIR/02/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 02 con `experimento=` el del gancho de pregunta si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
