# Lote 2026-12-10-banco-f — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos; temas reservados en `IDEAS.md` → «Reservados para los bancos 2026-12-10», línea f). Hecho el 2026-12-10 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **100, 100 y 100/100, sin ❌ ni ⚠**. Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | Marte está oxidado (óxido de hierro en una capa de milímetros; cielo color caramelo) | 136 (≈48 s) | 714 | 37 | 100/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | Cuántas hormigas hay en la Tierra (PNAS 2022: veinte mil billones) | 136 (≈48 s) | 755 | 37 | 100/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | El dolor de cabeza del helado (paladar, vasos, trigémino; lengua arriba) | 138 (≈49 s) | 718 | 38 | 100/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.190 caracteres de ElevenLabs (714 + 755 + 718). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables. **Corrección del encargo**: el estudio de PNAS da ≈20 × 10¹⁵ hormigas (20 *quadrillion* en inglés), que en español de España y de Latinoamérica son **veinte mil billones**, no «veinte billones» (20 × 10¹²). La locución dice «veinte mil billones» y lo aclara con «un veinte seguido de quince ceros»; en pantalla sale la cifra entera (20.000.000.000.000.000).

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Ninguno está en `IDEAS.md` → «Usados»: Marte solo sale allí con los atardeceres azules (aquí no se mencionan) y con Olympus Mons (no se usa).
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; solo el aviso de longitud (justificado abajo).
- [x] Arte nuevo en `generadores/ilus_1210f.py` (carga `ilus_1203t.generar` por ruta y, la primera vez, el `generar` de los bancos 2026-12-09 b, c, d, e, f, g, h, i, j, k, l y m también por ruta, para reutilizar sus piezas; después añade solo las piezas nuevas con el acabado del vídeo largo): bici oxidada; robot explorador de seis ruedas genérico con mástil y taladro (2 fotogramas: broca arriba / abajo con polvo gris); roca de Marte con polvo rojo y la misma con el agujero y el montoncito gris; corte del suelo de Marte (capa roja finísima sobre roca gris); hormiga obrera de perfil (2 fotogramas de patas) en 4 colores (rojiza, negra, verde, amarilla) y vista desde arriba para enjambres; trampa de caída en corte con hormigas dentro; cabeza en corte de perfil (cerebro, cráneo, fosas, paladar marcado, lengua abajo / apretada contra el paladar: 2 fotogramas); estallido de escarcha; chica genérica en busto de frente (`_pj` sin `largo`) con tres caras (sonrisa, agobio, alivio); fondos `bg_suelo_macro` (el suelo visto a ras de tierra) y `bg_selva`. Piezas reutilizadas de los bancos: `mineral_hierro`, `pedrusco`, `marte_liso`, `bg_valles`, `remolino_polvo`, `bg_espacio_polvo`, `bg_llanura`, `bg_paisaje_dia`, `bg_lab`, `cientifica`, `investigador`, `balanza_*`, `rapaz`, `colibri_*`, `elefante_a`, `koala`, `wombat`, `bg_sabana`, `bg_biblioteca`, `revista`, `hoja_impresa`, `hoja`, `lupa_gr`, `vaso_sangre`, `bg_sangre`, `bg_cuerpo`, `hija`, `hijo`, `nino_foto`, `nino2_foto`. `comun_1210f.py` = `comun_1209l` (con el `flip` corregido: cambio seco de fotograma, sin fundido) + `SUELO` de los fondos nuevos y reutilizados.
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 37–38 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: anillos de óxido que no salían por usar `circulo` sin `radio`; capa roja tapada por el rótulo; robot cortado por el borde; roca del viento sin contraste; laboratorio oscuro cambiado por `bg_lab`; personas apagadas en «1/5 de los humanos»; tronco y hormigas sin contraste; rayos y marcas de dolor colocados sobre la frente y la boca reales del busto; flecha «→» que la fuente no tiene; más fondos distintos y un micro plano más en el 03 para el ritmo).
- [x] `motor.calidad` provisional sin ❌ ni ⚠ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitar la línea f de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 136, 136 y 138 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- Ningún otro aviso (afirmación antes del segundo 4,2, tramos sin pregunta ni dato y preguntas arreglados en el guion).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-10)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (Marte entrando y girando con una onda de óxido · una hormiga enorme andando hacia la cámara con un río de hormigas detrás · un helado enorme que cae de golpe con un estallido de escarcha) y primeras frases de 3, 5 y 4 palabras.
- **[firme] guiones cortos (130–145)**: 136–138 palabras (≈48–49 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada de expresiones solo de España; «billones» en su sentido español (el mismo en España y en Latinoamérica) y la cifra entera en pantalla; «agua tibia» (se entiende a los dos lados) en vez de «templada» en el consejo final.
- **[tendencia] Espacio gana** (2.612 vistas medias, 76,2 % visto): el 01 es de Espacio. 02 Ciencia (67,1 % se queda), 03 Cotidiano (tema pedido para el banco).
- Estructuras distintas: 01 **reconstrucción** (gana en % visto, 72,3 %, y en «se quedan», 68,2 %: cómo se oxidó Marte y qué hay debajo), 02 **comparación** (gana en vistas, 2.926: hormigas contra aves, mamíferos y humanos en la balanza), 03 **experimento** (68,1 % se queda: el estudio del helado en Canadá).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de orden en el 03** («Pon la lengua arriba.», 4 palabras). Hasta hoy «orden» va bien en «se quedan» (68,1 %, 3 vídeos) y el mejor vídeo del canal en esa métrica es un «orden + comparación cotidiana» («Mira tus uñas», 80,3 %), pero con muy pocos vídeos. Aquí la orden es algo que cualquiera puede hacer en el momento y que es la respuesta del vídeo (el truco), en un tema cotidiano; el resto como los que mejor van (experimento, 138 palabras). Se espera > 65 % «se quedaron viendo». Etiquetado en `metadatos.json` (`gancho: orden`, `experimento`).
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Marte enorme que sube girando, con una onda naranja de óxido que lo recorre y escamas de óxido volando | «Marte está oxidado.» (3) | universal |
| 02 | Una hormiga enorme que anda hacia la cámara a ras de suelo, con un río de hormigas detrás | «Veinte mil billones de hormigas.» (5) | universal |
| 03 | Un helado enorme que cae de golpe y un cristal de escarcha que estalla detrás | «Pon la lengua arriba.» (4) | universal |

## Matices de las fuentes
- 01 · por qué es rojo: el hierro de las rocas reaccionó con agua y oxígeno y se oxidó; el viento lo molió en polvo y lo repartió (ESA; NASA 2025: «los vientos reparten el polvo»; JPL: rocas con mucho hierro que se oxidan «como una bici vieja que se deja fuera»). El mineral exacto se discute (hematita frente a ferrihidrita, estudio de 2025): la locución dice solo «óxido de hierro», que vale para los dos.
- 01 · «hace miles de millones de años»: ESA («a lo largo de miles de millones de años») y NASA 2025 (la ferrihidrita se formó cuando Marte tenía agua, hace miles de millones de años). El «Marte joven con mares» del plano es una ilustración del pasado húmedo (los dos lo dicen), no un mapa.
- 01 · grosor: «del orden de milímetros» y como mucho ≈2 m en Tharsis (Wikipedia; Big Think: «unos milímetros») → «en casi todas partes, solo unos milímetros».
- 01 · Curiosity: 8-2-2013, roca «John Klein», cráter Gale, agujero de 6,4 cm (Space.com) → «seis centímetros»; polvo gris en vez de rojo (Space.com y NASA JPL). «Por dentro, Marte no es rojo» resume «la capa roja es fina y no es lo que hay debajo» (Wikipedia, Big Think, Space.com). El robot del vídeo es genérico (sin logos ni copia del real).
- 01 · el cielo: color caramelo (*butterscotch*) de día según WebExhibits (Viking y Pathfinder); JPL lo da «rosado» y Wikipedia y NBC «rojizo», siempre por el polvo de óxido suspendido. «Caramelo» es el término más citado para el cielo de día. Los atardeceres azules (ya usados en otro lote) no se mencionan.
- 02 · cifra: ≈20 × 10¹⁵ (± 5 × 10¹⁵) (PNAS; NPR y CBS: «20 quadrillion») = veinte mil billones; estimación conservadora (PNAS, CBS). «Un veinte seguido de quince ceros» es la escritura de la cifra.
- 02 · equipo: universidades de Hong Kong y de Würzburg (Alemania) (NPR; PNAS cita además Australia Occidental, CSIRO y Charles Darwin) → «científicos de Hong Kong y de Alemania» (los dos centros que encabezan el estudio).
- 02 · 489 estudios de todos los continentes (PNAS, NPR, CBS); métodos: trampas de caída en el suelo y muestras de hojarasca contadas (NPR, CBS) → «trampas en el suelo y hojas contadas a mano».
- 02 · peso: ≈12 Mt de carbono seco, más que aves y mamíferos **salvajes** juntos (PNAS, CBS; NPR omite «salvajes») y ≈20 % de la biomasa humana (PNAS, NPR, CBS) → «casi una quinta parte».
- 02 · por persona: 20 × 10¹⁵ / ≈8.000 millones ≈ 2,5 millones (NPR) → «unos dos millones y medio».
- 02 · especies: 15.700 especies y subespecies con nombre (NPR, CBS) → «más de quince mil especies».
- 02 · dónde: selvas húmedas y sabanas tropicales reúnen ≈61 % de las hormigas de suelo (PNAS; CBS: máximos en los trópicos) → «la mayoría». Poco muestreo de árboles y subsuelo (PNAS, CBS) → «la cifra se queda corta».
- 03 · mecanismo: el frío en el paladar cierra los vasos y al recalentarse se dilatan de golpe; el nervio trigémino lleva la señal y su rama llega a la frente, dolor referido (Johns Hopkins, Wikipedia). Cleveland Clinic lo explica solo como dilatación para llevar calor. «Para guardar el calor» = reflejo para proteger la temperatura (Johns Hopkins).
- 03 · duración: de unos segundos a dos minutos (Cleveland Clinic; Wikipedia: 20 s a 2 min / segundos a minutos) → «de unos segundos a dos minutos».
- 03 · el estudio: BMJ 2002, 145 estudiantes de Hamilton (Canadá) de ≈12–13 años; en menos de 5 s, 27 %; en más de 30 s, 13 % (PMC/BMJ; Wikipedia da 12 %) → «a casi tres de cada diez» y «despacio, a la mitad». Las personas del vídeo son genéricas.
- 03 · remedios: lengua o pulgar contra el paladar y bebida templada (Johns Hopkins, Cleveland Clinic, Wikipedia) → «lengua contra el paladar, o un trago de agua tibia».
- 03 · «el cerebro no se congela: se confunde»: síntesis del dolor referido (Johns Hopkins, Wikipedia); el nombre técnico (ganglioneuralgia esfenopalatina) no se usa.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 100/100, 02 100/100, 03 100/100; ningún ❌ ni ⚠ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Solo queda un ℹ en el 01: el suelo de Marte (`bg_marte`) se mantiene 16 s seguidos en la parte del robot y el cielo; cada plano cambia de encuadre, sujeto y acción (corte del suelo, robot, taladro, roca, cielo).
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-10-banco-f/generadores/bloques.json 1 lotes/2026-12-10-banco-f --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-f/generadores/bloques.json 2 lotes/2026-12-10-banco-f --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-f/generadores/bloques.json 3 lotes/2026-12-10-banco-f --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1210f`.
2. **Montaje con la voz** (desde `lotes/2026-12-10-banco-f/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo o alargar el plano. La primera vez genera todo el arte anterior (≈950 piezas: lotes hasta el 03-12 y bancos del 09-12) en `$DIR/0N/_svg_lote`; después solo las piezas nuevas.
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02 y 03).
4. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-10-banco-f-01-marte-oxidado_v1.mp4 --md lotes/2026-12-10-banco-f/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-10-banco-f-02-hormigas-tierra_v1.mp4 --md lotes/2026-12-10-banco-f/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-10-banco-f-03-dolor-helado_v1.mp4 --md lotes/2026-12-10-banco-f/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "MARTE ESTÁ OXIDADO" --clave "OXIDADO" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "20 MIL BILLONES DE HORMIGAS" --clave "HORMIGAS" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "PON LA LENGUA ARRIBA" --clave "LENGUA" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de orden si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
