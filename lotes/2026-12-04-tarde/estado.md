# Lote 2026-12-04-tarde — estado

_Agente 20:00 (Jorge). Correo de aviso id 1a246eb17a8f8ffd. La tarea de las 20:00 del 04-12 se disparó el 05-12 a las 16:51 (≈21 h tarde); se nombra con la fecha programada, como los lotes 12-01 y 12-02. Chat: 

## Estado: **pendiente de voz**

ElevenLabs (API, 05-12 16:55): 39.171 de 40.000 usados → **quedan 829 caracteres**; el lote necesita ≈2.400 (01: 787, 02: 805, 03: 797). Sin voz alternativa (AGENTE §4): no se genera nada ni se gasta el resto. Los créditos se renuevan el 15-12 (o antes si Nico/Jorge amplían el plan).

## Pasos
- [x] Reserva (6e4c93f).
- [x] Mac de Jorge responde (carpeta local OK).
- [x] Créditos: 829 → no llega → «pendiente de voz».
- [x] Tendencias: no hay `lotes/tendencias/2026-12-04.md` ni del 05; no se hizo el análisis. Ningún vídeo sale de tendencias.
- [x] 3 temas verificados (2 o más fuentes por dato, con subagentes de lectura; matices abajo).
- [x] Guiones (`motor.guion` sin ❌) en `guiones.md`, locuciones en `locuciones/NN.txt`, metadatos en `metadatos.json`.
- [ ] Voz → arte (`ilus_1204t.py` sobre el estilo del vídeo largo) → `gen_NN.py` → render → `motor.calidad` → portadas → fichas → chat → correo de revisión.
- [ ] Datos de Studio (§1.8) y comentarios (§8b): sin hacer en este turno (lote sin vídeos; se priorizó dejar los guiones listos).

## Avisos de `motor.guion` (justificados)
- Menos de 150 palabras (130, 142, 142): a propósito, [firme] cuanto más cortos, más % visto.
- 02 y 03: un tramo de 15–17 s sin pregunta ni cifra (explicación del cálculo y del robo); se cubre con planos de acción en el montaje.

## Decisiones según las estadísticas
- **[firme] primer segundo**: objeto grande en acción en el fotograma 0 (tiranosaurio corriendo · nube bajando sobre una báscula · el cuadro saliendo de la pared). Primeras frases de 3, 4 y 4 palabras.
- **[firme] guiones cortos**: 130–142 palabras (≈46–50 s).
- **[firme] 96 % de las vistas llegan por el feed**: los tres temas son de alcance universal.
- **Experimento del lote: gancho de reto en el 02** («Adivina cuánto pesa esto.»). Las otras dos variables (tema Ciencia, estructura de experimento/cálculo) como los que mejor van. Se espera > 65 % «se quedaron viendo».

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Tiranosaurio enorme entrando a la carrera | «Nunca se vieron.» (3) | universal |
| 02 | Nube enorme bajando sobre una báscula que se dispara | «Adivina cuánto pesa esto.» (4) | universal |
| 03 | El cuadro saliendo de la pared hacia la cámara | «Nadie miraba este cuadro.» (4) | universal |

## Matices de las fuentes
- 01: USGS da ≈80 millones de años entre los dos; Smithsonian deja ≈83 (150 − 67). El guion dice «unos ochenta». No se nombra el asteroide.
- 02: EarthDate tiene una errata en el cuerpo (5 g/cm³); se usa 0,5 g/m³ de USGS y la Biblioteca del Congreso.
- 03: NPR habla de tres ladrones y History de uno; el guion habla del hombre que la sacó (Peruggia), sin decir que fue solo. Fecha: entró el domingo 20 y la sacó el lunes 21 de agosto (el guion dice «un lunes de agosto»). La condena (8 meses o un año y quince días) no se cuenta.
