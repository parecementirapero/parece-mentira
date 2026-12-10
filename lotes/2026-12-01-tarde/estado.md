# Lote 2026-12-01-tarde — estado

_Agente 20:00 (Jorge). La tarea de las 20:00 del 01-12 se disparó el 02-12 a las 13:00 (≈17 h tarde); se nombra con la fecha programada, como los lotes 2026-11-19-tarde y 2026-11-29-tarde. Chat: https://claude.ai/code/session_019BG1dKPAZKX64NJH3cp3nf · correo id 1a236cd672c78e9c_

## Estado: **en revisión** (v1) — esperando «ok» en el chat

| # | Archivo | Duración | SHA-256 | Calidad |
|---|---|---|---|---|
| 01 | `01-luna-campana_v1.mp4` | 50,0 s | 657082034197d77b66b4097343fb71dc44da0e2391120eb7174c376246dfdc50 | 76/100 |
| 02 | `02-hipo_v1.mp4` | 54,2 s | 7824322721659e39a5499580fbfc2d288ec0087166850f1fdde18760215183f7 | 82/100 |
| 03 | `03-iguazu_v1.mp4` | 51,6 s | 65174076d2546281037cf6a89431e2b94d22b41989496e89b89e8e294cb0d49b | 72/100 |

En el Mac de Jorge (`Documents/Parece Mentira/lotes/2026-12-01-tarde/`): locuciones, alineaciones, SRT, manifiestos y `NN-portadas/portada.jpg`.
**Los MP4 no se copiaron al Mac**: el Mac salió del puente justo al copiarlos. Están en el chat; copiarlos al dar el «ok» con `device_commit_files`:
file_uuid 01 4ba7e2e3-d724-49c1-8228-02ed7bb31e84 · 02 a8fae97a-ba59-4d7e-ae75-38ea04267ca2 · 03 062e5be1-f24f-47de-9944-7f37b7038a72.
Portadas en el chat: 01 e5f4ab46-8fa2-4538-b0de-5eadaa6a74c5 · 02 725105ef-f025-4132-ac18-65f5775ece92 · 03 ea6afc86-083f-4b9c-a933-febb6c7b171a.

## Pasos
- [x] Reserva (1022183). Mac de Jorge respondió hasta ≈13:50 (después, fuera del puente).
- [x] Créditos ElevenLabs: 4.463 al empezar; voz por API desde el Mac (2.303 caracteres) → quedan ≈2.160: **no llega para otro lote** (renuevan el 15-12).
- [x] Tendencias: sin archivo del 01-12 ni del 02-12. Se usa una tendencia pendiente de `IDEAS.md` (Iguazú, Argentina, 27-11).
- [x] 3 temas verificados con subagentes de lectura (2+ fuentes por dato; lo de una sola fuente o contradictorio, fuera o matizado).
- [x] Guiones (`motor.guion` sin ❌). Arte nuevo `generadores/ilus_1201t.py` encima de `ilus_1129t` (estilo del vídeo largo): módulo de ascenso, sismómetro, sismogramas, campana, corte de la Luna, S-IVB, cerdo, báscula, cortes del pecho y de la garganta, feto, renacuajo, biberón, alianzas, Charles Osborne (joven y mayor), chica con hipo, saltos de agua, vencejo, nido, mapa, fondos granja / Iguazú (normal, crecida, sequía) / Garganta del Diablo.
- [x] Generadores `gen_01..03.py` con golpes de detalle (`golpes` y `partir` en `comun_1201t.py`) para el ritmo; hojas miradas; render; ffprobe (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo); `motor.calidad` sin ❌.
- [x] Portadas (elegidas por el agente), fichas de variables (`ficha comprobar` OK), vídeos y portadas al chat, correo.
- [ ] Datos de Studio (§1.8) y comentarios (§8b): sin hacer (disparo tardío y Mac fuera del puente).

## Decisiones según las estadísticas
- **[firme] primer segundo**: módulo lunar enorme que cae y choca · cara enorme que pega el respingo del hipo · panorámica de saltos con la cámara abriéndose y un vencejo cruzando. Primeras frases de 5, 4 y 4 palabras.
- **[firme] guiones cortos**: 138, 145 y 143 palabras (AGENTE pide 150–160: se sigue la conclusión firme, como en lotes anteriores).
- **[tendencia] Ciencia y Espacio**: 01 Espacio, 02 y 03 Ciencia.
- **[firme] portada «abajo»**: 02 y 03. En el 01 se eligió «dato» porque la campana enorme era la mejor imagen (criterio 1 de portadas).
- **Experimento del lote: gancho de pregunta en el 03** («¿Cuántas cataratas ves aquí?», reto de contar). Pista: «pregunta» tiene el mejor % visto (2 vídeos). Se espera más % visto que la media; vigilar «se quedaron viendo».

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Módulo lunar que cae contra la Luna y estalla en ondas | «La Luna sonó como campana.» (5) | universal |
| 02 | Cara enorme que da un respingo de hipo | «Su hipo duró décadas.» (4) | universal |
| 03 | Panorámica de cataratas que se abre, agua y vencejo cruzando | «¿Cuántas cataratas ves aquí?» (4) | universal |

## Datos con cuidado
- 01: velocidad «unos seis mil km/h» (NASA 5.512 ft/s; Latham 1,67 km/s); distancia «unos setenta km» (72–76 km según la fuente). La frase de la campana es de Maurice Ewing (30 min); la señal medida fue de ≈55 min («casi una hora»). Apolo 13: «más de tres horas» (las fuentes dan 3 h 20 min a más de 4 h). En pantalla «1970» para el Apolo 13 (15-4-1970).
- 02: «más de cuatrocientos millones» (Smithsonian ≈430 M; Guinness >420 M). «Un cerdo enorme» (≈160 kg; versiones distintas de cómo pasó). Hipo fetal «desde la semana diez» (fuentes: 9–11). Las dos explicaciones se dicen como «una idea» y «otra» (hipótesis). En pantalla «35 milésimas» (Kahrilas & Shi 1997; Straus 2003).
- 03: «la mayoría de los saltos del lado argentino» se quitó del guion (dos tercios u 80 % según la fuente). «Casi tres veces más ancho» (Britannica, NatGeo LA). Altura: 82 m frente a 57 m (no «el doble»). No se usa la frase de Eleanor Roosevelt (no documentada). Sequía de 2020: 289–340 m³/s frente a 1.500–1.800 → «menos de una quinta parte». El Niágara lleva más caudal medio: no se dice lo contrario.

## Avisos justificados (⚠ de `motor.calidad`)
Ritmo algo uniforme (variación 0,40–0,42; se añadieron golpes de detalle), densidad 4–5 elementos por plano, pocos fondos en el 01 (la historia pasa en la Luna) y algún corte que repite encuadre (golpes de detalle del mismo plano). Sin avisos de lectura ni rótulos tapados por la app.

## 2026-12-10 — de nuevo en revisión (Jorge con el agente, chat https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk)
Jorge pidió subir lo que quedara con audio. Los MP4 v1 sí estaban en el Mac (`lotes/2026-12-01-tarde/`; huella distinta por la copia, misma duración: 50,0 / 54,2 / 51,6 s). Copiados a `PARA PUBLICAR/1201t-*` con sus portadas y enviados al chat. Esperando «ok».

## Publicación (2026-12-10, «ok» de Jorge en el chat: «digo el que me acabas de mandar antes»)
YouTube por API desde el Mac de Jorge, con portada: 01 https://youtube.com/shorts/V2DYCwIkUco público ≈12:55 · 02 https://youtube.com/shorts/VtFMNpfwlh4 a las 14:00 · 03 https://youtube.com/shorts/16XQfYKBgEU a las 15:00.
TikTok desde el navegador integrado (Jorge eligió vídeos y portadas; textos comprobados con innerText): 01 7717643872024661270 público 12:59 · 02 7717644305053093142 a las 14:00 · 03 7717644588252597526 a las 15:00.
**Ojo**: la cuenta de TikTok ahora se llama «La Duda Tonta» y su enlace es @parecementiramedia (antes @parece.mentira85); es la misma cuenta (están todos los vídeos anteriores). Jorge lo confirma.
Pendiente: comentarios fijados, comprobar portadas de YouTube en Studio, `etiquetas.json`.
