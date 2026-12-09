# Banco 2026-12-09-banco-b — estado

_Jorge (con el agente), chat https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk — tarea «20 vídeos listos para voz» (TASKS.md). Banco de vídeos para cuando haya créditos de ElevenLabs: no es un turno de las 08:00 ni de las 20:00._

## Estado: **listo para voz**

Guiones verificados, locuciones, metadatos, arte nuevo, generadores y hojas de fotogramas con **tiempos provisionales** (sin voz: `motor.denso.provisional`, 2,85 palabras/s). Falta solo: voz → volver a lanzar los generadores con la voz real → render → calidad con el MP4 → portadas → fichas → chat → correo.

| # | Tema | Palabras | Caracteres | Planos (provisional) | `motor.calidad` (provisional) | Hoja |
|---|---|---|---|---|---|---|
| 01 | Las piedras que se mueven solas (Racetrack Playa) | 140 | 783 | 40 | 100/100, sin ❌ ni ⚠ | `hojas/01-hoja-provisional.jpg` |
| 02 | Las naranjas maduras verdes de los trópicos | 142 | 812 | 39 | 95/100, sin ❌; 1 ⚠ (ritmo 0,43) | `hojas/02-hoja-provisional.jpg` |
| 03 | El Sol adelgaza 4 millones de toneladas por segundo | 143 | 766 | 35 | 100/100, sin ❌ ni ⚠ | `hojas/03-hoja-provisional.jpg` |

Total de caracteres para la voz: **2.361**. Informes completos: `calidad-NN-provisional.md`.

## Pasos
- [x] Temas: los tres del encargo se pudieron verificar con dos o más fuentes (no hubo que cambiar ninguno). Ninguno estaba en `IDEAS.md` → «Usados» (el coordinador los apunta).
- [x] Guiones (`python3 -m motor.guion`: ningún ❌) → `guiones.md`, `locuciones/NN.txt`, `metadatos.json` (con `portada`).
- [x] Arte nuevo en `generadores/ilus_1209b.py` (carga `ilus_1203t.generar` por ruta y añade solo las piezas nuevas, mismo acabado del vídeo largo).
- [x] `generadores/gen_NN.py` (método denso, planos atados a palabras, micro planos, fotograma 0 con objeto grande en acción, rótulos de dato, sonido y música) y `comun_1209b.py` (copia de `comun_1203t` con `SUELO` de los fondos nuevos).
- [x] Hojas cada 2 s revisadas e iteradas; `motor.calidad` sin ❌.
- [ ] Voz (ElevenLabs) — ver «Cuando haya voz».
- [ ] Generadores con la voz real → render → `motor.calidad --mp4` → portadas → fichas → chat → correo.

## Avisos justificados
- `motor.guion`: «140–143 palabras (objetivo 150–160)» en los tres: a propósito, [firme] «acorta los guiones hacia 130–145 palabras».
- `motor.guion` 02: «tramo de ≈14 s sin pregunta ni dato» (clorofila → pigmentos → noches frescas): es la explicación con la lupa sobre la cáscara, con un cambio visual cada 1–2 s y el dato «menos de unos quince grados» al final; se revisa con la voz real.
- `motor.guion` 02: «pocos datos concretos detectados»: es un tema de mecanismo (cotidiano), las imágenes distintas son 12 (naranja, ecuador, árbol, lupa, hojas, pigmentos, noche fresca, termómetro, noche cálida, jugo, mercado, etileno).
- `motor.calidad` 02: «ritmo poco variado (0,43; mejor ≥ 0,45)» con tiempos provisionales. Con la voz real los cortes se recolocan y la variación cambia; si sigue por debajo, subir `golpes(v, n=…)` en `gen_02.py` (con 41 planos llegaba a 0,45, pero pasaba de 40 planos).
- `motor.calidad` 01: ℹ «mismo fondo 15 s»: la playa es el escenario del misterio; cambia de luz (día → noche → amanecer) en las tres pistas.

## Decisiones según las estadísticas
(`estadisticas/datos/aprendizajes.md`, 2026-12-09)
- **[firme] primer segundo**: un objeto grande ya en movimiento en el fotograma 0 en los tres (piedra que resbala dejando surco · naranja verde que entra rodando · el Sol que cae sobre una báscula). Primeras frases de 4–5 palabras y la afirmación sorprendente antes de 3,5 s.
- **[firme] guiones cortos**: 140–143 palabras (≈50 s), dentro de 130–145.
- **[firme] Latinoamérica 75 %**: «jugo» en vez de «zumo», «plátano», sin expresiones solo de España; ejemplos que se entienden en los dos lados (Valle de la Muerte, el ecuador, el Sol).
- **[tendencia] Espacio gana** (vistas, % visto y 3 s): el 03 es de Espacio.
- **[tendencia] estructuras**: «comparación» gana en % visto (02) y «experimento» en «se quedan» (03); el 01 usa «misterio por pistas» por encargo (va peor en YouTube, pero bien en TikTok: 1.148 vistas medias).
- **Experimento del lote: gancho de pregunta en el 03** («¿Cuánto adelgaza el Sol?»). La pregunta gana en % visto (76,9 %) y a los 3 s (133 %) pero con solo 1–3 vídeos y peor «se quedan» (47,7 %, 1 vídeo): se prueba con un objeto grande en acción en el fotograma 0 y respuesta inmediata (segunda frase) para separar el efecto de la pregunta del de la imagen. Los otros dos, gancho de dato (el más estable: 66 % «se quedaron viendo», 17 vídeos). Se espera > 65 % «se quedaron viendo» en el 03 y más % visto que la media de Espacio (75 %).

## Prueba del primer segundo
| # | Objeto grande en acción en el fotograma 0 | Primera frase | Alcance |
|---|---|---|---|
| 01 | Una piedra enorme resbalando sola por el barro cuarteado, con su surco detrás | «Estas piedras se mueven solas.» (5) | universal |
| 02 | Una naranja verde enorme que entra rodando y bota | «Esta naranja verde está madura.» (5) | universal |
| 03 | El Sol que cae sobre una báscula de baño y mueve la aguja | «¿Cuánto adelgaza el Sol?» (4) | universal |

## Matices de las fuentes
- **01**: peso «hasta 320 kg» (NPS, Scripps) → «algunas pesan más de trescientos kilos» (solo las más grandes). Hielo «3–6 mm» (PLOS ONE) frente a «menos de 3–5 mm» (NPS, Scripps) → rótulo «3–5 MM» y en la voz «finísima», sin cifra. Agua «no más de 7 cm» (NPS) → rótulo «HASTA 7 CM», voz «unos centímetros». La primera observación: PLOS ONE da movimientos el 4 y el 20-12-2013 (y el 9-01-2014); NPS y Scripps hablan del 21-12-2013 → «en diciembre de dos mil trece», sin día. «Unos setenta años»: estudiadas «desde los años 40» hasta 2014 (NPS, Scripps). Las piedras del experimento con GPS no eran las del lago (el parque no lo permitió: trajeron otras parecidas); la voz dice «les pusieron GPS a quince piedras», sin decir que fueran las originales. Las hipótesis descartadas (huracanes, remolinos de polvo, algas, hielo grueso) están en NPS/Scripps; el «hielo grueso» no se menciona.
- **02**: umbral de temperatura distinto según la fuente: «8–15 °C» (UF-IFAS HS1472) y «por debajo de 55 °F ≈ 13 °C» (UF-IFAS / Palm Beach) → «noches frescas, de menos de unos quince grados». Lo de volver a ponerse verdes es sobre todo de la variedad Valencia que sigue en el árbol hasta el verano (UC IPM; Mexico News Daily lo atribuye a una subida de temperatura) → «algunas naranjas maduras que siguen colgadas hasta el verano». «Por dentro tan dulce» se apoya en que la pulpa sí se colorea y el color de la cáscara no indica la calidad (IFAS, Palm Beach); en los trópicos el sabor puede ser más soso por la poca acidez (Palm Beach): la voz dice «es dulce», no «igual de buena». Que el etileno lo fabrican las propias plantas es una hormona vegetal conocida; las fuentes del vídeo solo dicen que se usa para desverdizar.
- **03**: «unos 4 millones de toneladas por segundo» (NASA Sun-Earth Day, Big Think) frente a «≈5 millones de toneladas» (Stanford; son toneladas cortas de EE. UU.: 4,3 millones de toneladas métricas ≈ 4,7 millones cortas) → «unos cuatro millones». Hidrógeno fundido: 600 millones de t/s (NASA) y ≈570 millones (deducido de Big Think) → «unos seiscientos millones». Fracción que se pierde: ≈0,7 % (Big Think) o «≈1 %» (Stanford) → «un poquito menos», sin cifra. «Lo que pesa Saturno» (≈95 Tierras) solo está en Big Think; comprobado con la cuenta (4,3 × 10⁹ kg/s × 4.500 millones de años ≈ 6 × 10²⁶ kg ≈ 100 Tierras; el Sol brillaba menos al principio) → «más o menos lo que pesa Saturno». «0,03 %» (Big Think) → «ni una milésima parte». Vida restante: «unos 5.000 millones de años» (NASA Science) frente a «7.000 millones» (NASA Sun-Earth Day, página antigua) → «unos cinco mil millones». Edad: 4.500 (NASA, intro) o 4.600 millones (NASA, formación) → «unos cuatro mil quinientos millones». Núcleo a 15 millones de °C (NASA Science).

## Piezas nuevas de arte (`generadores/ilus_1209b.py`)
- 01: `piedra_a`, `piedra_b`, `piedra_c`, `gps_caja`, `placa_hielo`, `placa_hielo_b`, `corte_hielo`, `remolino_polvo`, `mancha_algas`, `huracan`, `cientifico_gps`, `cientifica_mira`, `cara_cient_sorpresa`; fondos `bg_racetrack`, `bg_racetrack_noche`, `bg_racetrack_alba`.
- 02: `naranja`, `naranja_verde`, `naranja_verde_sola`, `naranja_corte`, `naranja_verde_corte`, `naranjo_verde`, `naranjo_naranja`, `cascara_verde`, `cascara_naranja`, `gas_etileno`, `caja_verdes`, `caja_naranjas`, `vaso_jugo`, `puesto_mercado`, `cara_naranja_duda`, `cara_naranja_rie`; fondos `bg_naranjal`, `bg_naranjal_calida`, `bg_naranjal_fria`.
- 03: `sol_grande`, `bascula_sol` + `aguja_bascula` (báscula de baño con aguja aparte), `nucleo_h`, `nucleo_he`, `cuatro_h`, `saturno`, `plato_vacio`, `cara_sol_calor`, `cara_sol_sorpresa`; fondo `bg_nucleo_sol`.
- Personas con `ilus_personajes` de frente y sin abrigo largo (`_pj` con `prenda` camiseta/polar).

## Cuando haya voz
Créditos necesarios: **2.361 caracteres** (783 + 812 + 766). Mira antes los que quedan (AGENTE §1.7). Si no llegan, no se compra nada.

1. **Voz por API desde el Mac** (`device_bash`, carpeta local del turno, donde está `claves.txt`; `REPO` = ruta del clon del repo en ese Mac). Voz `op8soO9fvP07F3mjbJuB`, modelo `eleven_v4`, stability 0.5, similarity 0.75, `/with-timestamps` (es lo que hace `voz.py`); sin contexto entre vídeos:
   ```bash
   cd "/Users/jorgegomez/Documents/Parece Mentira"   # o la carpeta de Nico
   for n in 1 2 3; do
     python3 "$REPO/lotes/largo-cueva-500-dias/generadores/voz.py" "$REPO/lotes/2026-12-09-banco-b/generadores/bloques.json" $n lotes/2026-12-09-banco-b --sin-contexto
   done
   ```
   Deja `lotes/2026-12-09-banco-b/0N-locucion.mp3` y `0N-alineacion.json` (no sobrescribe). Escúchalos antes de seguir.
2. **Pasarlos al workspace** con `device_stage_files` (los seis archivos) y, desde la raíz del repo, para cada vídeo (`DIR` = carpeta de trabajo, p. ej. `/tmp/lote1209b/0N`):
   ```bash
   python3 lotes/2026-12-09-banco-b/generadores/gen_0N.py DIR 0N-locucion.mp3 0N-alineacion.json
   python3 -m motor.render DIR/episodio.json --hoja --cada 1          # mirar la hoja: cortes y rótulos con la voz real
   python3 -m motor.render DIR/episodio.json --salida DIR/out
   python3 -m motor.calidad DIR/episodio.json --mp4 DIR/out/<id>_v1.mp4 --md DIR/calidad.md   # ningún ❌
   python3 -m motor.portadas DIR/episodio.json --texto "<portada.texto>" --clave <portada.clave> --salida DIR/portadas
   ```
   Ids: `2026-12-09-banco-b-01-piedras-que-se-mueven`, `2026-12-09-banco-b-02-naranjas-verdes`, `2026-12-09-banco-b-03-sol-adelgaza`. Textos de portada en `metadatos.json` → `portada` («SE MUEVEN SOLAS» / SOLAS · «VERDE Y MADURA» / MADURA · «EL SOL ADELGAZA» / ADELGAZA); elegir con `--elegir DIR/portadas N --motivo "…"` (AGENTE §6b).
3. Copiar MP4, SRT y manifiesto a la carpeta local del lote con `device_commit_files`, fichas (AGENTE §6), chat y correo (AGENTE §7). Este banco no tiene turno: se entrega en el turno que lo publique, con su «ok».
