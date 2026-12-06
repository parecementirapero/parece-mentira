# Lote 2026-12-05-tarde — estado

_Agente 20:00 (Jorge). Correo de aviso id 1a24b72d3183e151. La tarea de las 20:00 del 05-12 se disparó el 06-12 a las 13:59 (≈18 h tarde); se nombra con la fecha programada, como los lotes 12-01, 12-02 y 12-04. Chat: https://claude.ai/code/session_019BG1dGcjnNYZwTaJfR7WDA_

## Estado: **pendiente de voz**

ElevenLabs (API, 06-12 14:00, plan starter): 39.171 de 40.000 usados → **quedan 829 caracteres** (igual que el 05-12); el lote necesita ≈2.500 (01: 784, 02: 868, 03: 853). Sin voz alternativa (AGENTE §4): no se genera nada ni se gasta el resto. Los créditos se renuevan el 15-12 (o antes si Nico/Jorge amplían el plan).

## Pasos
- [x] Reserva (c53c2c6).
- [x] Mac de Jorge responde (carpeta local OK).
- [x] Créditos: 829 → no llega → «pendiente de voz».
- [x] Tendencias: no hay `lotes/tendencias/2026-12-05.md` ni del 06; no se hizo el análisis (lote sin voz). Ningún vídeo sale de tendencias.
- [x] 3 temas verificados (2 o más fuentes por dato; matices abajo).
- [x] Guiones (`motor.guion` sin ❌) en `guiones.md`, locuciones en `locuciones/NN.txt`, metadatos en `metadatos.json`.
- [ ] Voz → arte (`ilus_1205t.py` sobre el estilo del vídeo largo) → `gen_NN.py` → render → `motor.calidad` → portadas → fichas → chat → correo de revisión.
- [ ] Datos de Studio (§1.8) y comentarios (§8b): sin hacer en este turno.

## Avisos de `motor.guion` (justificados)
- 02 y 03: 147 y 148 palabras (objetivo 150–160): a propósito, [firme] guiones hacia la parte baja del rango.

## Decisiones según las estadísticas
- **[firme] primer segundo**: objeto grande en acción en el fotograma 0 (chorro llenando un vaso · cuervo en picado · grieta que se cierra sola). Primeras frases de 5, 4 y 4 palabras.
- **[firme] guiones cortos**: 147–150 palabras (≈52–53 s).
- **[tendencia] Espacio gana en vistas y % visto**: el 01 es de Espacio.
- **Experimento del lote: gancho de historia en el 03** («Roma escondía un truco.»; solo hay 1 vídeo con ese gancho en YouTube). Las otras variables como los que mejor van. Se espera > 65 % «se quedaron viendo».

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Chorro llenando un vaso enorme que salpica | «Esta agua no es nueva.» (5) | universal |
| 02 | Cuervo enorme en picado hacia la cámara | «Este cuervo te recuerda.» (4) | universal |
| 03 | Grieta que recorre un muro romano y se cierra sola | «Roma escondía un truco.» (4) | universal |

## Matices de las fuentes
- 01: es un cálculo teórico (van Dishoeck en Nature/SciAm); por eso el guion dice «según sus cálculos» y «puede que». Michigan da «hasta la mitad» en el titular y 30–50 % en el cuerpo: se usa 30–50 %.
- 02: ninguna de las dos fuentes da cuántos cuervos se atraparon ni la distancia: no se cuenta. La máscara «neutral» de NPR era de un político real: en el guion y los planos solo «otra máscara», dibujo propio sin parecido. «Casi siete años» y «el doble» son de NWF (2012).
- 03: el Panteón se dedicó en el 128 (casi 1.900 años; el guion dice «casi dos mil»). El estudio no habla de agua de mar ni de puertos: no se menciona.
