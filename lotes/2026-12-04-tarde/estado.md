# Lote 2026-12-04-tarde — estado

_Agente 20:00 (Jorge). Correo de aviso id 1a246eb17a8f8ffd. La tarea de las 20:00 del 04-12 se disparó el 05-12 a las 16:51 (≈21 h tarde); se nombra con la fecha programada, como los lotes 12-01 y 12-02. Chat: 

## Estado: **listo para voz** (arte y generadores hechos; hojas con tiempos provisionales revisadas)

ElevenLabs (API, 05-12 16:55): 39.171 de 40.000 usados → **quedan 829 caracteres**; el lote necesita ≈2.400 (01: 787, 02: 805, 03: 797). Sin voz alternativa (AGENTE §4): no se genera nada ni se gasta el resto. Los créditos se renuevan el 15-12 (o antes si Nico/Jorge amplían el plan).

## Pasos
- [x] Reserva (6e4c93f).
- [x] Mac de Jorge responde (carpeta local OK).
- [x] Créditos: 829 → no llega → «pendiente de voz».
- [x] Tendencias: no hay `lotes/tendencias/2026-12-04.md` ni del 05; no se hizo el análisis. Ningún vídeo sale de tendencias.
- [x] 3 temas verificados (2 o más fuentes por dato, con subagentes de lectura; matices abajo).
- [x] Guiones (`motor.guion` sin ❌) en `guiones.md`, locuciones en `locuciones/NN.txt`, metadatos en `metadatos.json`.
- [x] Arte nuevo `generadores/ilus_1204t.py` sobre `ilus_1203t` (estilo del vídeo largo; reutiliza las 488 piezas anteriores y añade 58): tiranosaurio corriendo (2 fotogramas) y rugiendo, estegosaurio andando (2 fotogramas) y en gris, esqueleto fósil en la roca, flor primitiva (capullo y abierta), claqueta (abierta/cerrada), palomitas, mapa de Norteamérica, caballero con armadura; nube grande (blanca y de lluvia), elefante (2 fotogramas), báscula de plataforma con aguja aparte (gira), cubo de 1 km de neón, metro cúbico de cristal, cucharilla con gotita, gotitas al microscopio, vaso con aceite sobre agua, avión de cuatro motores; el cuadro (versión propia, dibujada: dama de melena oscura sobre paisaje brumoso, con barniz y marco), pared vacía con cuatro ganchos, armario (cerrado/abierto con el ladrón dentro), baúl (cerrado/abierto con doble fondo y el cuadro), puertas del museo con cadena, tren de vapor, silueta interrogada bajo la lámpara (sin parecido), el ladrón (bata blanca: andando con el bulto, de pie, bustos neutro/miedo/sorpresa), tres visitantes de 1911; fondos: Jurásico, Cretácico, sala de cine, cielo de campo (día y tarde), sala del museo (día y noche), buhardilla de París, ciudad italiana.
- [x] `generadores/gen_01..03.py` (método denso, `comun_1204t.py`, `NN-guion.txt` = copia exacta de `locuciones/NN.txt`). Montados con tiempos provisionales (2,85 palabras/s), hojas miradas y corregidas, `motor.calidad` sin ❌. Hojas: `hojas/NN-hoja-provisional.jpg`.
- [ ] Voz → volver a ejecutar `gen_NN.py` con la voz → mirar la hoja → render → `motor.calidad --mp4` → portadas → fichas → chat → correo de revisión (ver «Cuando haya voz»).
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

## Montaje con tiempos provisionales (2026-12-09)
Sin voz: `gen_NN.py DIR` monta con la alineación provisional del motor (2,85 palabras/s); con la voz real los cortes se recolocan solos en las mismas palabras.

| # | Planos | Duración prov. | `motor.calidad` (sin --mp4) | Avisos |
|---|---|---|---|---|
| 01 | 35 (28 a mano + 7 micro golpes) | 46,2 s | 95/100, sin ❌ | ⚠ ritmo poco variado (0,43; ≥ 0,45) |
| 02 | 36 (29 a mano + 7 micro golpes) | 50,4 s | 91/100, sin ❌ | ⚠ ritmo poco variado (0,39) · ⚠ 5 fondos para 50 s · ℹ «500.000 KG» y «SECO» entre y=1250 y 1300 |
| 03 | 36 (29 a mano + 7 micro golpes) | 50,4 s | 100/100, sin ❌ | ℹ «PICASSO» llega a y=1251 |

- Sin ⚠ de lectura en ninguno (`construir` limpio).
- Ritmo (01, 02): con tiempos provisionales todas las palabras duran lo mismo; con la voz real cambian las duraciones. Volver a mirarlo con la voz; si sigue < 0,45, alargar un plano de explicación o quitar un micro golpe.
- Fondos (02): la historia pasa en el cielo (campo de día y de tarde, granja), la cocina y la sección sobre fondo de estrellas; se justifica.
- Primer segundo: 01 tiranosaurio enorme entrando a la carrera (fotogramas alternos, temblor de cámara) con el estegosaurio gris desvaneciéndose · 02 la nube baja sobre la báscula y la aguja se dispara · 03 el cuadro se suelta de la pared y viene hacia la cámara.
- Bucle: el último plano repite la imagen del primero en los tres.

## Cuando haya voz
1. **Voz por API desde el Mac** (carpeta `~/Documents/Parece Mentira/`, con `claves.txt`), igual que el 12-03: `bloques.json` = lista con las 3 locuciones de `locuciones/01..03.txt` **sin tocar**, y
   `python3 voz.py bloques.json N lotes/2026-12-04-tarde --sin-contexto` para N = 1, 2, 3 (`voz.py` del vídeo largo: voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps`). Deja `0N-locucion.mp3` y `0N-alineacion.json`. Necesita ≈2.400 caracteres (01: 787, 02: 805, 03: 797).
2. Traer MP3 y alineación al contenedor y, desde la raíz del repo, por vídeo:
   `python3 lotes/2026-12-04-tarde/generadores/gen_NN.py DIR NN-locucion.mp3 NN-alineacion.json`
3. **Volver a mirar la hoja con la voz real** (los cortes cambian de sitio): `python3 -m motor.render DIR/episodio.json --hoja --cada 2` → corregir rótulos sin tiempo de lectura (⚠ de `construir`), golpes que caigan mal, etc.
4. Render: `python3 -m motor.render DIR/episodio.json --salida DIR/out`.
5. Control: `python3 -m motor.calidad DIR/episodio.json --mp4 DIR/out/<id>_v1.mp4 --md DIR/calidad.md` → ningún ❌; copiar a `lotes/2026-12-04-tarde/calidad-NN.md`. ffprobe (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo).
6. Portadas (AGENTE §6b): `python3 -m motor.portadas DIR/episodio.json --texto "<texto>" --clave <clave> --salida DIR/NN-portadas`, mirar la hoja y `--elegir`. Textos propuestos en `metadatos.json` → `portada` (01 «Nunca se vieron» / vieron · 02 «Pesa 100 elefantes» / elefantes · 03 «Nadie la miraba» / miraba).
7. Fichas de variables, vídeos y portadas al chat, correo de revisión, y esperar el «ok».
