# Lote 2026-12-10-banco-o — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos; temas reservados en `IDEAS.md` → «Reservados para los bancos 2026-12-10-a … q», línea «o»). Hecho el 2026-12-10 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **100, 100 y 100/100, sin ❌ ni ⚠**. Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | Tiritar es para calentarte (músculos en ráfagas que fabrican calor; hipotálamo-termostato; ×5; fiebre; grasa parda) | 143 (≈51 s) | 829 | 36 | 100/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | Por qué salen canas (melanocitos; células madre atascadas, NYU 2023; estrés, Harvard 2020 en ratones) | 144 (≈51 s) | 826 | 36 | 100/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | El chocolate se bebía (y el cacao era moneda; amargo, espumoso, con chile; a Europa en el siglo XVI; tableta de 1847) | 136 (≈48 s) | 787 | 36 | 100/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.440 caracteres de ElevenLabs (829 + 826 + 787). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables.

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Son los reservados para este banco; no están en «Usados» (la piel de gallina sí lo está, lote 2026-11-27-tarde 03: aquí sale solo de pasada, en una frase y un plano).
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; avisos justificados abajo.
- [x] Arte nuevo en `generadores/ilus_1210o.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo; además carga por ruta `musculo`, `fibras` y `bg_musculo` del banco e, `bg_cuerpo` y `azucar` del m, `bg_laboratorio`, `bg_fogon` y `bergantin` del l, `candado` y `bg_xochimilco` del d, `microscopio` del j, `bg_mar_abierto` del f (todos del 2026-12-09), y `neurona`/`neurona_chispa` del banco k y `bg_selva` del b del 2026-12-10):
  - 01: `tirita_a/b` (mujer de frente, `_pj` sin `largo`, envuelta en una manta de cuadros con gorro de lana; b con vaho), `dientes_a/b` (boca de cerca abierta/cerrada), `fiebre_a/b` (hombre de frente con manta y termómetro en la boca), `termostato` + `termostato_aguja` (mismo lienzo, sin cifras ni marcas), `almendra`, `cabeza_hipo` (cabeza en corte con el hipotálamo que brilla), `grasa_parda`.
  - 02: `foliculo_color` y `foliculo_blanco` (corte de la piel con el folículo, el abultamiento y el bulbo; con y sin melanina), `melanocito`, `cuero_cabelludo`, `cana` y `pelo_castano`, `raton_negro` y `raton_canas`, `joven` y `canosa` (bustos de frente; la misma mujer genérica, castaña y canosa).
  - 03: `semilla_cacao`, `semilla_hueca` (abierta y con arena), `mazorca_cacao`, `mazorca_abierta`, `arbol_cacao`, `vaso_cacao` (vaso alto de barro con bandas geométricas genéricas: no copia ningún vaso real ni códice), `copa_noble`, `jarra`, `chorro`, `conejo`, `chile`, `mazorca_maiz`, `miel`, `canela`, `tableta` (sin letras ni marca), `metate`, `maya_vierte_a/b` (mujer de frente, `_pj` sin `largo`, con huipil y falda, que pasa el chocolate de la vasija al vaso), `noble` (busto genérico con un tocado de plumas inventado: no es un retrato ni copia un penacho real); fondos `bg_tianguis` y `bg_tianguis_tarde` (mercado junto al lago con volcanes y un templo escalonado genérico, sin personas).
  - `comun_1210o.py` = `comun_1210a` (= `comun_1209l` con el `flip` corregido, cambio en seco sin fundido) + `SUELO` de `bg_tianguis`/`bg_tianguis_tarde` (1420) y `bg_selva` (1500).
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 36 planos cada uno atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: postura de brazos cruzados que salía deforme → manta; brazos de la mujer que vierte cruzados por delante de la cara; chorro demasiado fino; mechones que tapaban la cara de la canosa; pelos del cuero cabelludo demasiado finos y cana demasiado delgada; boca pequeña en los primeros planos; fundidos de opacidad que dejaban el plano del brazo vacío (piel de gallina); termostato bajo el rótulo; cuna pequeña; rótulos sin tiempo de lectura; fondos repetidos en el 03; ritmo y efectos saturados en el 01).
- [x] `motor.calidad` provisional sin ❌ ni ⚠ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitar la línea «o» de «Reservados» (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 143, 144 y 136 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 01: «pocos datos concretos detectados (7 entre cifras y nombres propios)»: es un tema de mecanismo del cuerpo; cada frase tiene su imagen (termostato, almendra, 37 °C, mandíbula, ×5, fiebre, piel de gallina, grasa parda) aunque no sean cifras.
- Ningún otro aviso (gancho tardío y tramos sin pregunta ni dato arreglados en el guion).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-10)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (la mujer envuelta en la manta, tiritando en grande con el halo de calor · una cana blanca enorme que crece desde la raíz · el vaso de chocolate enorme al que le caen semillas de cacao) y primeras frases de 3, 4 y 4 palabras.
- **[firme] guiones cortos (130–145)**: 136–144 palabras (≈48–51 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada solo de España; el 03 es muy cercano para México (cacao, mexicas, metate, tianguis, chile), el país nº 1 (29 %).
- Temas: 01 y 02 Cotidiano/cuerpo (pedidos para el banco), 03 Histórico.
- Estructuras distintas: 01 **reconstrucción** (el mecanismo paso a paso; gana en % visto, 72,3 %, y en «se quedan», 68,2 %), 02 **misterio por pistas** (¿por qué paran? → dos estudios), 03 **comparación** (entonces y ahora: dinero/bebida/amargo frente a la tableta dulce; gana en vistas, 2.926).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de paradoja en el 03** («Se bebían el dinero.», 4 palabras). «Paradoja» lleva 3 vídeos con pocas vistas (931) pero 65,9 % «se quedan» (1 vídeo) y 119,9 % a los 3 s: hay muy pocos datos. Hipótesis: la paradoja funciona si se entiende al instante con la imagen; aquí la frase y el fotograma 0 dicen lo mismo (semillas-moneda que caen en un vaso de chocolate) y la segunda frase lo resuelve («Sus monedas eran semillas de cacao.», segundo ≈2). Lo demás como los que mejor van (Histórico con comparación, 136 palabras, público de México). Se espera > 65 % «se quedaron viendo» y más vistas que la media de «paradoja».
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | La mujer envuelta en la manta, en grande, tiritando (fotogramas en seco + temblor), con un halo naranja de calor que late | «Tiritar te calienta.» (3) | universal |
| 02 | Una cana blanca enorme que crece desde la raíz entre pelos oscuros, con un brillo | «Las canas nacen blancas.» (4) | universal |
| 03 | Un vaso de chocolate espumoso enorme al que le caen semillas de cacao (las monedas) y salpica | «Se bebían el dinero.» (4) | universal |

## Matices de las fuentes
- 01 · «cada temblor es un músculo fabricando calor»: Wikipedia, Live Science y Cleveland Clinic (los músculos se tensan y relajan rápido; el calor sale como subproducto). «Gran parte se escapa en forma de calor»: Live Science («mucha se pierde como calor»); no se da un porcentaje.
- 01 · hipotálamo «del tamaño de una almendra»: Live Science y Cleveland Clinic. «Termostato»: Popular Science («termostato interno») y Wikipedia (punto de ajuste). «Treinta y siete grados»: Live Science y Cleveland Clinic (37 °C de media; normal entre 36,1 y 37,2).
- 01 · «hasta cinco veces más calor que en reposo»: National Academies Press («cuatro o cinco veces») y Eyolfson et al. 2001 (pico ≈4,9 veces). En agua muy fría se han medido valores algo mayores (NAP), por eso «hasta cinco» es prudente.
- 01 · fiebre: Wikipedia (el hipotálamo sube el punto de ajuste y la persona siente frío hasta alcanzarlo) y Popular Science. «Aunque estés a treinta y siete grados» = la temperatura normal, por debajo del nuevo punto de ajuste.
- 01 · bebés: Wikipedia y Britannica (los recién nacidos no tiritan bien y usan la grasa parda, termogénesis sin temblor) → «casi no tiritan».
- 01 · la piel de gallina ya tuvo vídeo (2026-11-27-tarde 03): aquí solo se nombra (Cleveland Clinic: va junto al castañeteo en los escalofríos).
- 02 · «nacen blancas»: AAD (el pelo sale gris o blanco cuando el folículo deja de crear melanina, que se añade en cada ciclo) y Cleveland Clinic (poca melanina = gris, casi ninguna = blanco). El gancho simplifica «gris o blanco» a «blancas»; la locución lo matiza enseguida («sale gris o blanco»).
- 02 · NYU 2023: Nature (Sun, Ito et al.), NYU Langone, NIH y NPR. Es en **ratones**. El «15 % → casi la mitad» es el porcentaje de folículos con las células madre atascadas en el abultamiento en ratones a los que se arrancó el pelo varias veces durante dos años para envejecerlo (NYU, NPR) → la locución dice «de un quince por ciento a casi la mitad» sin dar el método; en humanos es solo una posibilidad (los autores lo dicen así).
- 02 · Harvard 2020: Nature (Zhang, Hsu et al.), Harvard Gazette y HSCI. En **ratones negros** (la cepa de laboratorio habitual, negra); el estrés fue dolor, inmovilización y estrés impredecible. «En pocos días gastaron todas sus células madre del color» y «para siempre»: Gazette y HSCI («after just a few days, all … were lost», «the damage is permanent»). El pelo blanco del ratón es un dibujo genérico.
- 02 · «Suelen llegar entre los treinta y los cuarenta»: AAD («de media, entre los 30 y los 40») y Cleveland Clinic.
- 03 · cacao como moneda y «treinta semillas, un conejo»: World History Encyclopedia (30 por un conejo; 1 por un tomate) y Mental Floss (30 por un conejo pequeño; 1 por 20 tomates pequeños: por eso no se usa el tomate); History y NatGeo (moneda). «Hace quinientos años»: los precios son de los mexicas y de las primeras décadas tras la conquista (siglo XVI).
- 03 · «en lo que hoy es México»: los mexicas en el centro de México; los mayas también en Guatemala y Centroamérica → la frase habla del cacao-moneda, no de todos los mayas.
- 03 · bebida amarga y espumosa con agua, maíz y chile, a veces con miel: History, WHE, NatGeo y Wikipedia (Xocolatl). La espuma «pasándolo de un vaso a otro»: WHE (verterla entre recipientes) y Wikipedia (re-airearla); no se dice «desde lo alto».
- 03 · nobles, copas decoradas, después de comer: WHE (clases altas, después de las comidas, copas altas ricamente decoradas) y Wikipedia (bebida de guerreros y nobles; el banquete terminaba con chocolate; copas de oro y de calabaza). La copa y el tocado del noble son dibujos genéricos.
- 03 · falsificadores con arena: WHE (rellenas de arena), Mental Floss (barro o arena) y Wikipedia (tierra).
- 03 · Europa en el siglo XVI con los españoles, azúcar y canela: NatGeo (Cortés y Carlos V; en España, azúcar) y History (1544 o 1585 según la fuente; azúcar de caña y canela). Por las fechas distintas solo se dice «siglo dieciséis».
- 03 · primera tableta en 1847: Wikipedia (Fry & Sons, «a menudo considerada la primera») y Bristol Museums («la primera fabricada en serie»). No se nombra la marca; la tableta del vídeo no lleva letras.
- No se pudo leer Smithsonian (permiso no concedido a tiempo); no se usa.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 100/100, 02 100/100, 03 100/100; ningún ❌ ni ⚠ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres.
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla). Si con la voz real sale «ritmo poco variado» en el 01, probar `partir(v, n=1)` o `golpes(v, n=…)` en `gen_01.py` (con `n=0` da 0,46 en provisional).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-10-banco-o/generadores/bloques.json 1 lotes/2026-12-10-banco-o --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-o/generadores/bloques.json 2 lotes/2026-12-10-banco-o --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-10-banco-o/generadores/bloques.json 3 lotes/2026-12-10-banco-o --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1210o`.
2. **Montaje con la voz** (desde `lotes/2026-12-10-banco-o/generadores/` del repo):
   ```
   python3 gen_01.py $DIR/01 $DIR/01-locucion.mp3 $DIR/01-alineacion.json
   python3 gen_02.py $DIR/02 $DIR/02-locucion.mp3 $DIR/02-alineacion.json
   python3 gen_03.py $DIR/03 $DIR/03-locucion.mp3 $DIR/03-alineacion.json
   ```
   Sin ⚠ de lectura en la salida de `construir`; si sale alguno, acortar el rótulo o alargar el plano. La primera vez genera todo el arte anterior (≈500 piezas) y el de los bancos del 2026-12-09 y 2026-12-10 que se reutiliza en `$DIR/0N/_svg_lote`; después solo las piezas nuevas.
3. **Hoja y render** (desde la raíz del repo):
   ```
   python3 -m motor.render $DIR/01/episodio.json --hoja --cada 1      # mirarla y corregir
   python3 -m motor.render $DIR/01/episodio.json --salida $DIR/01/out
   ```
   (igual con 02 y 03).
4. **Calidad con el MP4**:
   ```
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-10-banco-o-01-tiritar-calienta_v1.mp4 --md lotes/2026-12-10-banco-o/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-10-banco-o-02-por-que-salen-canas_v1.mp4 --md lotes/2026-12-10-banco-o/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-10-banco-o-03-el-chocolate-se-bebia_v1.mp4 --md lotes/2026-12-10-banco-o/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "TIRITAR TE CALIENTA" --clave "CALIENTA" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "LAS CANAS NACEN BLANCAS" --clave "BLANCAS" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "SE BEBÍAN EL DINERO" --clave "DINERO" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de paradoja si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
