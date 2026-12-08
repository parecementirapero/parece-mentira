# Lote 2026-12-08-tarde — estado

_Agente 20:00 (Jorge). Arranque 19:52 (Europe/Madrid). Correo de aviso id 1a25707e0b986378. Chat: https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk_

## Estado: **pendiente de voz**

ElevenLabs (API, 08-12 ≈19:55, plan starter): 39.171 de 40.000 usados → **quedan 829 caracteres** (igual que el 05, 06 y 07-12); el lote necesita ≈2.425 (01: 803, 02: 831, 03: 791). Sin voz alternativa (AGENTE §4): no se genera nada ni se gasta el resto. Renovación el 15-12.

## Pasos
- [x] Reserva (7d5caf2).
- [x] Mac de Jorge responde (carpeta local OK).
- [x] Créditos: 829 → no llega → «pendiente de voz».
- [x] Tendencias: no hay `lotes/tendencias/2026-12-08.md` (el último es del 28-11); no se hizo el análisis (lote sin voz). Ningún vídeo sale de tendencias.
- [x] 3 temas verificados (2 o más fuentes por dato; matices abajo).
- [x] Guiones (`motor.guion` sin ❌) en `guiones.md`, locuciones en `locuciones/NN.txt`, metadatos en `metadatos.json`.
- [x] Correo de aviso [AVISO] (1a25707e0b986378).
- [ ] Voz → arte (`ilus_1208t.py` sobre el estilo del vídeo largo) → `gen_NN.py` → render → `motor.calidad` → portadas → fichas → chat → correo de revisión.
- [ ] Datos de Studio (§1.8) y comentarios (§8b): sin hacer en este turno.

## Avisos de `motor.guion` (justificados)
- Los tres: 137–138 palabras (objetivo 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 02: un tramo de ≈15 s sin pregunta ni dato (secado y salida al vacío): es acción visual continua (la bolita, la bandeja abierta, la radiación); se revisa con la voz real.

## Decisiones según las estadísticas
- **[firme] primer segundo**: objeto grande en acción en el fotograma 0 (la Luna arrugándose · osito de agua flotando en el espacio · bloque de bronce que sale del agua con un engranaje girando). Primeras frases de 4–5 palabras.
- **[firme] guiones cortos**: 137–138 palabras (≈49 s).
- **[firme] Latinoamérica 75 %**: «vehículo lunar» en vez de «coche», «computadora» en vez de «ordenador».
- **[tendencia] Espacio gana**: el 01 es de Espacio y el 02 toca el espacio.
- **Experimento del lote: gancho POV en el 03** («Pov: sacas esto del mar.»). Los otros dos, gancho de dato (el más estable: 66 % «se quedaron viendo», 19 vídeos). Se espera > 65 % «se quedaron viendo» en el 03.

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | La Luna girando que se arruga y se agrieta | «La Luna está encogiendo.» (4) | universal |
| 02 | Osito de agua que mueve las patas flotando en el espacio | «Sobrevivió al espacio sin traje.» (5) | universal |
| 03 | Bloque de bronce que sale del agua con un engranaje girando | «Pov: sacas esto del mar.» (5) | universal |

## Matices de las fuentes
- 01: «más de 50 m más estrecha» (NASA, EarthSky) → «unos cincuenta metros». La NASA da «decenas de metros» de altura para los escarpes, pero el Lee-Lincoln mide ≈80 m (NASA, EarthSky). 28 terremotos son los poco profundos (EarthSky dice «miles» en total: no se usa). El sismógrafo del Apolo 11 solo funcionó tres semanas; los datos son de 1969 a 1977 → se dice «hasta mil novecientos setenta y siete».
- 02: tamaño 0,1–1,5 mm solo en ScienceDaily (detalle de fondo). «Primeros animales en sobrevivir» (NatGeo) frente a «primera vez que se prueba un animal» (ScienceDaily) → «los primeros animales en aguantar el espacio abierto». La cifra de ultravioleta no coincide (×1.000 frente a 350–700 veces un bañista) → «muchísimo más fuerte que en cualquier playa», sin número. «Diez días» solo en NatGeo: no se usa. La página de la ESA no se pudo leer.
- 03: el pecio se encontró en 1900 y el mecanismo salió en 1901 (CACM, History; Euronews: 1901) → «en mil novecientos uno». Engranajes: «decenas» (History), «más de 30» (Euronews), «más de 40» con la reconstrucción (CACM) → «decenas». Fecha: 205–50 a. C. según estudios; naufragio ≈60 a. C. → «hace unos dos mil años». Lo de 1902 (ruedas como monedas en el museo) solo en History: detalle narrativo. «Siglo catorce, más de mil años después» solo literal en CACM; History: «no antes de la Edad Media».
