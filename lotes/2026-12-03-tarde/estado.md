# Lote 2026-12-03-tarde — estado

_Agente 20:00 (Jorge). Disparo a su hora (19:52). Chat: https://claude.ai/code/session_019BG1dJsqSUXUn9kWnxFn2L · correo id 1a23d5b86dfadac3_

## Estado: **en revisión** (v1) — esperando «ok» en el chat

| # | Archivo | Duración | SHA-256 | Calidad |
|---|---|---|---|---|
| 01 | `01-llueve-vidrio_v1.mp4` | 47,6 s | 2208707682e174034d6600777f5c41acda5e4853ed2596bdf488583dffab068d | 92/100 |
| 02 | `02-fresa-no-es-baya_v1.mp4` | 48,2 s | c9cb05c67efe269f352494a462055a31c83b3b3abcaaa3288afb195d9fd8caf5 | 75/100 |
| 03 | `03-dinero-no-huele_v1.mp4` | 54,3 s | 7bb5faaeb1399c297cf12bd23b6d9c9f94f4a041037a88ae4ed4f9b1fbe16d13 | 80/100 |

En el Mac de Jorge (`Documents/Parece Mentira/lotes/2026-12-03-tarde/`): `bloques.json`, `voz.py`, locuciones y alineaciones.
**MP4, portadas, SRT y manifiestos SIN copiar al Mac** (el Mac salió del puente durante el montaje). Copiarlos al dar el «ok» con `device_commit_files`:
MP4 file_uuid 01 8cc69c49-d2a6-41d5-a1df-1ceae0d7494d · 02 3e509458-154c-4cde-a50f-7a62e3676c1e · 03 79a336fa-1949-44f3-a82a-e3b169d85a40.
Portadas (→ `NN-portadas/portada.jpg`): 01 75517a8c-67ee-420b-a29f-255e263d1728 · 02 c8562a54-e977-4a76-bdd5-e7fcedffa8cc · 03 edac5955-46c5-468d-bc2a-396b1f4926fe.
SRT y manifiestos: en `/mnt/user-data/outputs/2026-12-03-tarde/` de la sesión.

## Pasos
- [x] Reserva (f670d7b).
- [x] Créditos de ElevenLabs: **2.587** al empezar (el registro anterior decía ≈1.150; la API dio 2.587). Los guiones se ajustaron para que cupieran (2.210 caracteres: 721 + 699 + 790). **Quedan ≈377: no llega para otro lote hasta el 15-12.**
- [x] Tendencias: no hay `lotes/tendencias/2026-12-03.md`; no se hizo el análisis (se priorizó el lote con el crédito justo). Ningún vídeo sale de tendencias.
- [x] 3 temas verificados con subagentes de lectura (2 o más fuentes por dato; matices abajo).
- [x] Guiones (`motor.guion` sin ❌; solo el aviso de menos de 150 palabras, a propósito: [firme] 130–145 y créditos). Voz por API desde el Mac (`voz.py --sin-contexto`).
- [x] Arte nuevo `generadores/ilus_1203t.py` sobre `ilus_1202t` (estilo del vídeo largo): planeta azul (y su versión día/noche), Júpiter, Tierra, gotas de vidrio, granito de silicato, nube de silicato, telescopio espacial, maleta; fresa (entera y partida), aquenio, plátano y rodajas (de casa y salvaje), uvas, tomate, kiwi, berenjena, sandía, frambuesa, flor en sección (uno y muchos ovarios); moneda romana inventada, olor, ánfora, tina del lavandero, toga limpia y sucia, cuero en bastidor, amoníaco, cofre vacío, espadas, urinario de calle; Vespasiano y Tito (bustos con toga; Vespasiano con laurel), lavandero, curtidor; fondos del cielo del planeta, calle de Roma (día y tarde), taller romano y acera europea.
- [x] `gen_01..03.py`. Hojas con la voz real miradas, render, tira de fotogramas del MP4 final mirada, ffprobe (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo). `motor.calidad` sin ❌.
- [x] Portadas elegidas por el agente (hecho en la sesión: el subagente no está disponible), fichas de variables (`ficha comprobar` sin problemas), vídeos y portadas al chat, correo.
- [ ] Copiar MP4/portadas/SRT/manifiestos al Mac (Mac desconectado).
- [ ] Datos de Studio (§1.8) y comentarios (§8b): sin hacer (Mac desconectado).

## Decisiones según las estadísticas
- **[firme] primer segundo**: planeta azul enorme entrando con gotas de vidrio cruzando · fresa enorme cayendo y botando · moneda romana enorme que sube girando. Primeras frases de 5, 5 y 3 palabras.
- **[firme] guiones cortos (130–145)**: 148, 131 y 144 palabras (47–54 s).
- **[tendencia] Espacio y Ciencia**: 01 Espacio, 02 Ciencia, 03 Histórico (para mezclar).
- **[firme] separar las subidas en YouTube**: se aplicará al publicar (1 h entre vídeos).
- **[firme] portada «abajo»**: en el 03; en el 01 y el 02 ganó «arriba» por sujeto más reconocible (criterio 1).
- **Experimento del lote: gancho de orden en imperativo en el 03** («Huele esta moneda.»). Histórico es el tema que menos se queda (59,6 %); el gancho de orden, de los que más (68,1 %, 3 vídeos). Se espera > 65 % «se quedaron viendo».

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Planeta azul enorme que entra girando, con gotas de vidrio cruzando de lado | «Aquí llueve vidrio de lado.» (5) | universal |
| 02 | Fresa enorme que cae y bota sobre la mesa | «Esto no es una baya.» (5) | universal |
| 03 | Moneda romana enorme que sube y gira | «Huele esta moneda.» (3) | universal |

## Datos con cuidado
- 01: viento: NASA dice 4.500 mph (≈7.200 km/h) y Space.com 5.400 mph (8.700 km/h) → «más de siete mil». Día «a casi 2.000 °F» (≈1.090 °C) → «pasa de mil grados». Órbita 2,2 días → «poco más de dos días». El color se midió con el Hubble en 2013 (STIS, durante el tránsito). La lluvia «de lado» la dice NASA con «posiblemente»; en el vídeo se cuenta como el resultado del viento.
- 02: la definición de baya con «una flor, un ovario» es de Live Science y Science Notes; no se dice el número mínimo de semillas (las fuentes no coinciden). La sandía es una baya modificada (pepónide). No se da un número de aquenios por fresa (ninguna fuente lo da). «Fresa, o frutilla» para Argentina/Chile.
- 03: la anécdota de Tito viene de Suetonio (Vespasiano 23); «non olet» es la frase atribuida. «Hace casi dos mil años» = hacia el 70 d. C. No se dice que se usara para los dientes (sin fuente sólida). Los urinarios: «vespasiano» (Italia) y «vespasienne» (Francia). La moneda y los bustos son dibujos propios, no copia de monedas reales.

## Avisos justificados (⚠ de `motor.calidad`)
- Pocos fondos distintos (3, 2 y 4): cada historia pasa en uno o dos sitios (el espacio y el planeta; la cocina y el campo; Roma, el taller y la acera de hoy).
- 02: planos «casi iguales» de 5,8 a 9 s: es la fila de frutas que se va llenando (uva, tomate, kiwi, berenjena), un plano por fruta nombrada.
- 02/03: «mismo encuadre» en tramos donde cambia el objeto pero no la escala (plátano → rodaja → rodaja salvaje; taller).
- Efectos que suenan como la voz en 5–7 momentos: el motor los atenúa bajo la voz al mezclar.

## Publicación (2026-12-08, «ok» de Jorge)
- YouTube (subido desde otro chat, comprobado en Studio desde https://claude.ai/code/session_019BG1dHZCzUiKU5T2QJQD59): 01 público `Hg4UnU3XHqw`; 02 programado a las 20:15 `elPWIuYfE4o`; 03 programado a las 21:15 `QSqn7IgnkH4`. Portadas de YouTube sin comprobar en Studio (AGENTE §8.3: reenviar con `--solo-portada` si sale un fotograma).
- TikTok (navegador integrado del Mac de Jorge, Jorge eligió los archivos de `PARA PUBLICAR/1203t-*`; texto de `metadatos.json` y portada subida): 01 publicado a las 19:41 (7717005271880437014); 02 programado a las 20:15 (7717005613397593347); 03 programado a las 21:15 (7717006027303963926).
- Pendiente: comentarios fijados (YouTube y TikTok) y portadas de YouTube en Studio.
