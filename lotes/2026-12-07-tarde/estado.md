# Lote 2026-12-07-tarde — estado

_Agente 20:00 (Jorge). Correo de aviso id 1a256f0e22dafe30. La tarea de las 20:00 del 07-12 se disparó el 08-12 a las 19:32 (≈24 h tarde); se nombra con la fecha programada, como los lotes 12-01, 12-02, 12-04 y 12-05. Chat: https://claude.ai/code/session_019BG1dHZCzUiKU5T2QJQD59_

## Estado: **pendiente de voz**

ElevenLabs (API, 08-12 19:35, plan starter): 39.171 de 40.000 usados → **quedan 829 caracteres** (igual que el 05 y el 06-12); el lote necesita ≈2.400 (01: 752, 02: 819, 03: 835 caracteres de locución). Sin voz alternativa (AGENTE §4): no se genera nada ni se gasta el resto. Renovación el 15-12.

## Pasos
- [x] Reserva (de658cf).
- [x] Mac de Jorge responde (carpeta local OK).
- [x] Créditos: 829 → no llega → «pendiente de voz».
- [x] Tendencias: no hay `lotes/tendencias/2026-12-07.md` ni del 08; no se hizo el análisis (lote sin voz). Ningún vídeo sale de tendencias.
- [x] 3 temas verificados (2 o más fuentes por dato; matices abajo).
- [x] Guiones (`motor.guion` sin ❌) en `guiones.md`, locuciones en `locuciones/NN.txt`, metadatos en `metadatos.json`.
- [x] Correo de aviso [AVISO] (1a256f0e22dafe30).
- [ ] Voz → arte (`ilus_1207t.py` sobre el estilo del vídeo largo) → `gen_NN.py` → render → `motor.calidad` → portadas → fichas → chat → correo de revisión.
- [ ] Datos de Studio (§1.8) y comentarios (§8b): sin hacer en este turno.

## Avisos de `motor.guion` (justificados)
- 01 y 03: 143 palabras (objetivo 150–160): a propósito, [firme] guiones hacia 130–145 palabras.
- 03: un tramo de ≈14 s sin pregunta ni dato (la parte del palo y la ventana): es acción visual continua; se revisa con la voz real.

## Decisiones según las estadísticas
- **[firme] primer segundo**: objeto grande en acción en el fotograma 0 (la Tierra girando y abombándose · abeja meneándose · palo golpeando una ventana). Primeras frases de 4 palabras.
- **[firme] guiones cortos**: 143–152 palabras (≈51–54 s).
- **[firme] Latinoamérica 75 %**: el 01 es de Ecuador y sin expresiones de España.
- **[tendencia] Espacio gana**: el 01 es de Espacio (la Tierra vista desde su centro).
- **Experimento del lote: gancho de pregunta en el 03** («¿Y antes del despertador?»): solo 3 vídeos con ese gancho (77 % de % visto, pero 1 solo dato de «se quedaron viendo»: 47,7 %). Las otras variables como los que mejor van. Se espera > 65 % «se quedaron viendo».

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | La Tierra girando que se abomba por el ecuador | «El Everest no gana.» (4) | universal |
| 02 | Abeja enorme meneándose sobre el panal | «Mira bailar esta abeja.» (4) | universal |
| 03 | Palo largo golpeando una ventana de noche | «¿Y antes del despertador?» (4) | universal |

## Matices de las fuentes
- 01: altura 6.268 m (NOAA) o 6.270 m (Guinness) → «unos seis mil doscientos setenta». Diferencia con el Everest: 2.072 m (NOAA), «más de 2 km» (Guinness), 2.163 m (LoC) → «unos dos kilómetros». Latitud: «un grado al sur» (NOAA); Guinness da 158 km (≈1,4°) → se dice «casi encima del ecuador, a solo un grado al sur». La distancia absoluta al centro (6.384 km) solo la da Guinness: no se usa.
- 02: «un segundo por kilómetro» solo lo da Sussex como aproximación (Wikipedia: más lejos = meneo más largo, con «dialectos» por especie) → «más o menos». Los umbrales de la danza en círculo se contradicen (10–40 m vs 75 m): no se usan. No se da fecha del desciframiento (las fuentes no la dan).
- 03: «Mary Smith» usaba «un tubo» (Wikipedia: tubo de goma; Atlas: cerbatana). Final del oficio: años 40–50, con restos hasta principios de los 70 (Wikipedia, Atlas). La foto de Topham (1931) no se usa: dibujo propio sin parecido.
