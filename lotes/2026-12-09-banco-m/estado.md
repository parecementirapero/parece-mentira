# Lote 2026-12-09-banco-m — estado

_Banco de vídeos para cuando haya créditos de voz (3 vídeos). Hecho el 2026-12-09 en la sesión https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk (subagente guionista y montador; commit y push los hace el coordinador)._

## Estado: **listo para voz**

Guiones verificados, locuciones pasadas por `motor.guion`, arte nuevo y montaje denso hechos con tiempos provisionales (sin voz). `motor.calidad` provisional: **96, 91 y 96/100, sin ❌** (⚠ justificados abajo). Falta solo: voz → volver a lanzar `gen_NN.py` con la voz → hoja → render → calidad con el MP4 → portadas → ficha.

| # | Tema | Palabras | Caracteres | Planos | Calidad provisional | Hoja provisional |
|---|---|---|---|---|---|---|
| 01 | El kétchup se vendía como medicina (EE. UU., 1834–1850) | 139 (≈49 s) | 849 | 40 | 96/100 | `hojas/01-hoja-provisional.jpg` |
| 02 | El chicle no se queda siete años en el estómago | 139 (≈49 s) | 769 | 38 | 91/100 | `hojas/02-hoja-provisional.jpg` |
| 03 | La Sagrada Familia: 144 años y aún no está terminada | 138 (≈49 s) | 831 | 38 | 96/100 | `hojas/03-hoja-provisional.jpg` |

El lote necesita ≈2.450 caracteres de ElevenLabs (849 + 769 + 831). Ningún tema se cambió: los tres se pudieron verificar con dos o más fuentes fiables (el 03, con noticias de febrero–julio de 2026).

## Pasos
- [x] Temas verificados con 2 o más fuentes fiables por dato central (WebSearch + lectura de las páginas; matices abajo). Son los tres reservados para el banco m en `IDEAS.md`; ninguno está en «Usados» (el chicle solo sale de pasada en «La canción pegada», con otro dato).
- [x] Locuciones en `locuciones/NN.txt` (= `generadores/NN-guion.txt`; también en `generadores/bloques.json` para `voz.py`), `guiones.md`, `metadatos.json` (con `portada`).
- [x] `python3 -m motor.guion`: ningún ❌; el único aviso que queda es la longitud (justificado abajo).
- [x] Arte nuevo en `generadores/ilus_1209m.py` (carga `ilus_1203t.generar` por ruta y añade solo piezas nuevas con el acabado del vídeo largo): botella de kétchup antigua (etiqueta sin letras), frasco de boticario con píldoras, píldora y píldora partida (polvo gris), setas, cuenco de salsa de pescado, lupa, cartel de 1838 sin letras, médico de 1834 (genérico; de frente, `_pj` sin `largo`, 2 poses) y dos vendedores; chicle rosa y goma base gris, bola de chicles, cuerpo en sección con el tubo digestivo (y su recorrido en `TUBO`), estómago en sección, cápsula con cámara, cristales de azúcar, niño de 4 años (`p_de_pie`, pequeño); la basílica **dibujada a mano y simplificada** en cuatro fases (1926 con una torre acabada, 2026 con catorce torres y la cruz, 2026 sin cruz, completa con la fachada de la Gloria y la escalinata), torre de Jesucristo de cerca, cruz de cuatro brazos, grúa torre, plano azul de la basílica, entrada sin letras, escalinata, bloque de viviendas, arquitecto joven genérico (no es un retrato de Gaudí) y visitante mirando arriba; fondos `bg_botica`, `bg_cuerpo`, `bg_barcelona`, `bg_campo_1882`. Reutiliza además la `catedral` gótica del banco-a (cargada por ruta) para comparar alturas. `comun_1209m.py` = `comun_1209a` + `SUELO` de `bg_botica` (1480), `bg_barcelona` (1400) y `bg_campo_1882` (1400).
- [x] `gen_01.py`, `gen_02.py`, `gen_03.py` (método denso, 38–40 planos atados a palabras, micro planos, fotograma 0 con un objeto grande en acción, rótulos de dato, sonido y música). Hojas miradas e iteradas (arreglos: tiempos de lectura de «BENNETT», «DIARREA», «PÍLDORAS», «FARMACIAS», «BARCELONA», «FALTAN 4»; frascos que salían vacíos al corte; chicle tapado por el subtítulo; segundo calendario repetido cambiado por siete hojas en un dormitorio; grúa en espejo para que el mástil no tape la basílica; la cruz que no llegaba a la punta de la torre; 1926 sin rascacielos de fondo; escalinata más clara; rótulos subidos a y ≤ 1250; micro planos con más capas; vencejos que cruzan el cielo de la ciudad durante todo el 03).
- [x] `motor.calidad` provisional sin ❌ (`calidad-0N-provisional.md`).
- [ ] Voz → gen con voz → hoja → render → `motor.calidad --mp4` → portadas → ficha de variables → revisión.
- [ ] Pasar los tres temas a `lotes/IDEAS.md` → «Usados» y quitar la reserva del banco m (lo hace el coordinador).

## Avisos de `motor.guion` (justificados)
- Los tres: 139, 139 y 138 palabras (objetivo del manual 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- Ningún otro aviso (afirmación antes del segundo 4,2, tramo sin dato y frases largas arreglados en el guion).

## Decisiones según las estadísticas (`estadisticas/datos/aprendizajes.md`, 2026-12-09)
- **[firme] primer segundo**: un objeto grande ya en acción en el fotograma 0 (la botella de kétchup que cae y hace saltar píldoras · el chicle enorme que cae dentro de un estómago · la basílica que sube a pantalla con la grúa balanceando un bloque) y primeras frases de 4, 5 y 4 palabras.
- **[firme] guiones cortos (130–145)**: 138–139 palabras (≈49 s; [tendencia] 40–50 s gana en vistas y % visto).
- **[firme] Latinoamérica 75 %**: nada de expresiones solo de España («kétchup», «chicle», «farmacias», «entradas» se entienden igual a los dos lados); cifras en pantalla con su número.
- Temas: los pedidos para este banco (01 Histórico/cotidiano, 02 Cotidiano/cuerpo, 03 Histórico).
- Estructuras distintas: 01 **mito y realidad** (la promesa del tomate milagroso y lo que había dentro), 02 **comparación** (gana en % visto, 72,3 %: siete años frente a unos días), 03 **reconstrucción** (gana en vistas y en «se quedan», 68,2 %).
- 01 y 02: gancho de **dato** (el más estable: 66,4 % se queda, 17 vídeos).
- **Experimento del lote: gancho de negación en el 03** («Aún no está terminada.», 4 palabras). Hasta hoy «negacion» va 65,8 % en «se quedan» (3 vídeos) y es el segundo en vistas de TikTok (1.485, 8 vídeos), pero con poca muestra en YouTube. Aquí la negación es corta y se ve literal en el fotograma 0 (una basílica famosa con la grúa todavía trabajando). Lo demás como los que mejor van (Histórico, reconstrucción, 138 palabras). Se espera > 65 % «se quedaron viendo».
- **[firme] portada «abajo»** en YouTube: texto propuesto en `metadatos.json` → `portada`; la elige el agente con `motor.portadas`.
- **[firme] separar subidas** (TikTok 1–2 h, YouTube 1 h): al publicar.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Una botella de kétchup enorme que cae sobre el mostrador y hace saltar píldoras | «El kétchup era medicina.» (4) | universal |
| 02 | Un chicle rosa enorme que cae dentro de un estómago y rebota | «Siete años en tu estómago.» (5) | universal |
| 03 | La Sagrada Familia que sube a pantalla con una grúa balanceando un bloque | «Aún no está terminada.» (4) | universal |

## Matices de las fuentes
- 01 · el nombre: las fuentes escriben «John Cook Bennett» (no «Cooke»); así va en la locución y en el rótulo («BENNETT»). El médico del vídeo es genérico.
- 01 · 1834: Atlas Obscura y Tasting Table; Mental Floss y Popular Science no dan el año (Mental Floss dice que en 1835 presidía el Willoughby Medical College) → «hacia mil ochocientos treinta y cuatro».
- 01 · qué curaba: diarrea e indigestión en todas (Atlas Obscura, Mental Floss, Popular Science, JSTOR Daily); unas añaden cólera, dispepsia, ictericia o reuma → solo «diarrea e indigestión».
- 01 · «tomarlo también en kétchup»: Popular Science («raw, cooked or in catsup»), Mental Floss (propuso hacer kétchup de tomate) y JSTOR Daily (receta de «tomato catsup»). Tasting Table dice que Bennett vendió su kétchup en píldoras; las demás atribuyen las píldoras a otros (Holcombe 1835, Miles 1837, Phelps) → la locución dice «llegaron las píldoras de tomate», sin decir quién.
- 01 · antes, sin tomate: kétchup de pescado fermentado (Popular Science, Tasting Table) o de setas (Mental Floss, Popular Science; también nueces y anchoas) → «pescado fermentado o setas».
- 01 · la pelea: Miles y Phelps en los periódicos, «quack» y «charlatan» (Atlas Obscura); JSTOR Daily cita a un médico que lo llamaba impuesto a los crédulos → «cada uno decía que el otro era un charlatán».
- 01 · sin tomate y laxantes: Atlas Obscura, Mental Floss, Popular Science, Tasting Table. «Lo contrario de lo que prometían»: prometían curar la diarrea (Mental Floss lo señala).
- 01 · el final: la «guerra de las píldoras» acaba en 1839 (Atlas Obscura) pero la moda dura hasta ≈1850 (Mental Floss, Tasting Table; Phelps vende hasta principios de los 1850) → «hacia mil ochocientos cincuenta, la moda se apagó». Que la gente ya comía tomate por gusto: Mental Floss y JSTOR Daily.
- 01 · sin marcas: la botella y el frasco llevan etiquetas sin letras, con un tomate dibujado.
- 02 · «siete años» es falso: Mayo Clinic, Scientific American, Duke Health, HowStuffWorks.
- 02 · la goma base no se digiere y los edulcorantes/sabores sí: Scientific American (edulcorantes), HowStuffWorks (sabores, edulcorantes y suavizantes), Duke (la base es insoluble) → «el azúcar y los sabores sí se digieren» (en los chicles sin azúcar son edulcorantes; se simplifica).
- 02 · «en menos de dos horas sale del estómago»: Duke (el estómago se vacía 30–120 min después de comer y el chicle va con la comida).
- 02 · «unos días, como mucho una semana»: Scientific American («una semana o menos»), HowStuffWorks («horas o días»). Mayo no da plazo.
- 02 · cámaras: colonoscopias y cápsulas con cámara sin chicle retenido (Scientific American) y endoscopias sin bolas de chicle (Duke).
- 02 · el caso de 1998 (Milov y colegas, *Pediatrics*): niño de 4 años, de 5 a 7 chicles al día, masa que hubo que sacar (HowStuffWorks); Scientific American lo resume como niños con bloqueos que hubo que retirar; Mayo: muy rara vez, mucho chicle con estreñimiento bloqueó el intestino de niños. El niño del vídeo es genérico. «Sacarle» sin decir cómo (HowStuffWorks dice «quirúrgicamente»; Scientific American, «retirada»).
- 03 · 1882 (19 de marzo, primera piedra): Wikipedia, AP, Catholic Standard. Gaudí la toma «un año después» (1883: Wikipedia, Catholic Standard; The Art Newspaper: «menos de un año después»).
- 03 · «la cambió entera»: The Art Newspaper («remade the project») y Wikipedia (cambió el proyecto de Villar).
- 03 · «más de cuarenta años»: 43 años (Catholic Standard), «más de cuatro décadas» (Euronews).
- 03 · 1926 y «una torre acabada»: AP («only one of its multiple towers was finished»); Wikipedia (15–25 % hecho) y The Art Newspaper (una cuarta parte) lo confirman de otra forma.
- 03 · financiación: donativos (Fundació Sagrada Família) y entradas (Wikipedia: las entradas cubren el presupuesto de ≈25 M€ al año) → «se paga solo con donativos y con las entradas».
- 03 · la cruz: el brazo superior se colocó el 20-02-2026 (web oficial, AP, Barcelona Vibes); 172,5 m (web oficial, AP, Euronews, Wikipedia; Catholic Standard dice «más de 564 pies»). Bendecida e inaugurada el 10-06-2026 (no se cuenta). Obras interiores en 2027–2028 (web oficial).
- 03 · «la iglesia más alta del mundo»: AP (desde octubre de 2025, al pasar a Ulm, 161,5 m), Euronews, Wikipedia. La catedral gótica del vídeo es genérica (sin nombre), dibujada a escala 161,5/172,5.
- 03 · lo que falta: 4 de las 18 torres y la fachada de la Gloria con su escalinata (The Art Newspaper, Domus, Wikipedia, Catholic Standard). Para la escalinata, derribar viviendas: The Art Newspaper (dos manzanas, ≈200 vecinos), Domus (algo más de 200 viviendas; aún sin acuerdo) → «habría que derribar edificios de viviendas» (condicional, sin cifras).
- 03 · la fecha de fin: «la próxima década» (Euronews), «al menos otra década» (The Art Newspaper), ≈2034 (Domus), 2036 (Catholic Standard) → «dentro de unos diez años». Rótulo «≈10 AÑOS».
- 03 · «ciento cuarenta y cuatro años»: 1882–2026 (titulares de Euronews, CP24 y Barcelona Vibes: «144 years»).
- 03 · dibujo: basílica propia y simplificada (no una foto ni un calco); el arquitecto es un hombre joven genérico, no un retrato de Gaudí.

## Calidad provisional (sin voz)
`motor.calidad` sobre el `episodio.json` con tiempos provisionales (≈2,85 palabras/s): 01 96/100, 02 91/100, 03 96/100; ningún ❌ (`calidad-0N-provisional.md`). `construir` sin ⚠ de lectura en los tres. Avisos que quedan:
- «Pocos fondos distintos» (01: 4, 02: 4, 03: 5): son temas de pocos sitios (una botica, el cuerpo por dentro, la ciudad); se alternan con insertos (estudio antiguo, cocina, oficina, dormitorio, campo de 1882, atardecer, cielo) y cada plano cambia de encuadre, sujeto y acción.
- 02 · «ritmo poco variado» (0,43 frente a 0,45): depende de los tiempos provisionales; con la voz real los cortes se recolocan. Si sigue, añadir un micro plano más.
Con la voz real hay que volver a mirar la hoja y pasar `--mp4` (mide el movimiento del primer segundo y la mezcla).

## Cuando haya voz
1. **Voz por API desde el Mac del turno** (en la carpeta local, donde está `claves.txt`; voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`; `voz.py` no sobrescribe):
   ```
   cp <repo>/lotes/largo-cueva-500-dias/generadores/voz.py .
   python3 voz.py <repo>/lotes/2026-12-09-banco-m/generadores/bloques.json 1 lotes/2026-12-09-banco-m --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-m/generadores/bloques.json 2 lotes/2026-12-09-banco-m --sin-contexto
   python3 voz.py <repo>/lotes/2026-12-09-banco-m/generadores/bloques.json 3 lotes/2026-12-09-banco-m --sin-contexto
   ```
   → `0N-locucion.mp3` y `0N-alineacion.json`. Pásalos al workspace (`device_stage_files`) a `DIR=<scratchpad>/lote1209m`.
2. **Montaje con la voz** (desde `lotes/2026-12-09-banco-m/generadores/` del repo):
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
   python3 -m motor.calidad $DIR/01/episodio.json --mp4 $DIR/01/out/2026-12-09-banco-m-01-ketchup-medicina_v1.mp4 --md lotes/2026-12-09-banco-m/calidad-01.md
   python3 -m motor.calidad $DIR/02/episodio.json --mp4 $DIR/02/out/2026-12-09-banco-m-02-chicle-siete-anos_v1.mp4 --md lotes/2026-12-09-banco-m/calidad-02.md
   python3 -m motor.calidad $DIR/03/episodio.json --mp4 $DIR/03/out/2026-12-09-banco-m-03-sagrada-familia_v1.mp4 --md lotes/2026-12-09-banco-m/calidad-03.md
   ```
   y `ffprobe` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
5. **Portadas** (texto de `metadatos.json` → `portada`; elegir mirando la hoja, AGENTE §6b):
   ```
   python3 -m motor.portadas $DIR/01/episodio.json --texto "EL KÉTCHUP ERA MEDICINA" --clave "MEDICINA" --salida $DIR/01/portadas
   python3 -m motor.portadas $DIR/02/episodio.json --texto "¿7 AÑOS EN TU ESTÓMAGO?" --clave "7 AÑOS" --salida $DIR/02/portadas
   python3 -m motor.portadas $DIR/03/episodio.json --texto "AÚN NO ESTÁ TERMINADA" --clave "TERMINADA" --salida $DIR/03/portadas
   python3 -m motor.portadas --elegir $DIR/0N/portadas N --motivo "…"
   ```
6. Ficha de variables (AGENTE §6; el 03 con `experimento=` el del gancho de negación si se abre en `estadisticas/experimentos/`), `estado` → «en revisión» en `metadatos.json` y aquí, MP4 y portadas a la carpeta local del lote y al chat.
7. **Antes de publicar el 03**, comprobar que no ha cambiado nada de la obra (la previsión de fin o las torres) desde el 2026-12-09.
