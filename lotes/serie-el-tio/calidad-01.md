# Control de calidad — v01

**Nota: 59/100**

- **ritmo**: planos=64 · cortes_min=33.7 · mediana=1.66 · min=0.45 · max=4.08 · variacion=0.46 · micro=9 · largos=26
- **rotulos**: total=39 · fuera_de_zona=0 · en_franja_dudosa=3 · sin_tiempo=0
- **gancho**: palabras_primera_frase=5 · voz_empieza=0.0 · fin_primera_frase=1.52 · palabras=289 · palabras_s=2.55 · acciones_primer_plano=1
- **imagen**: elementos_por_plano=4.8 · ilustraciones=30 · fondos_distintos=4 · mismo_fondo_max_s=45.2
- **imagen_real**: detalle_medio=6.2 · detalle_min=1.2 · planos_pobres=5 · planos_calcados=7 · rachas_mismo_encuadre=7 · primer_fotograma_detalle=8.2 · rotulos_poco_contraste=0 · movimiento_primer_segundo=5.05
- **sonido**: efectos=119 · por_minuto=63 · tipos=13 · whoosh_min=2.6 · max_en_1s=4 · musica_db=-14
- **movimiento**: quieto_pct=5.7 · movimiento_medio=3.36 · bucle_diferencia=29.9
- **mezcla**: voz_rms=-21.0 · musica_bajo_voz_db=-9.5 · sfx_pico_frente_a_voz_db=-2.2 · sfx_rms_bajo_voz_db=-8.5 · efectos_que_tapan_voz=16

- ⚠ Planos de más de 1 s con menos de 3 elementos: [54, 57].
- ⚠ Poca densidad: 4.8 elementos por plano de media (la referencia tiene 7–8).
- ⚠ Pocos fondos distintos (4) para 114 s.
- ⚠ Planos pobres (casi sin dibujo: fondo liso con un objeto pequeño): plano 45 (75.7 s, detalle 1.2), plano 46 (78.0 s, detalle 1.2), plano 47 (78.4 s, detalle 2.0), plano 49 (82.7 s, detalle 1.5), plano 58 (101.6 s, detalle 2.2). Añade contexto o un sujeto más grande.
- ⚠ Planos casi iguales que el anterior (el corte no aporta nada nuevo): planos 10→11 (14.9 s), planos 22→23 (35.4 s), planos 24→25 (39.9 s), planos 44→45 (75.7 s), planos 45→46 (78.0 s), planos 46→47 (78.4 s), planos 60→61 (106.7 s)
- ⚠ Mismo encuadre demasiado tiempo: 19.1–26.1 s (3 planos), 32.5–43.2 s (6 planos), 43.8–49.9 s (3 planos), 58.1–65.1 s (4 planos), 65.1–69.8 s (3 planos), 72.0–88.4 s (8 planos), 104.7–114.0 s (5 planos). Cambia de escala o de punto de vista.
- ℹ 3 rótulos entre y=1250 y y=1400: visibles en el feed normal, pero las guías de anuncios de las tres apps piden dejar libres ~660 px abajo (y≤1250). Si el texto es esencial, súbelo: «OJOS» (12.0 s, llega a y=1381); «LO PRIMERO QUE SAQUES» (102.2 s, llega a y=1290); «SIGUE EN LA PARTE 2» (111.8 s, llega a y=1293)
- ℹ El mismo fondo se mantiene 45 s seguidos: valora otra paleta o un inserto.
- ℹ El último fotograma no se parece al primero (diferencia 30/255): el vídeo no enlaza en bucle. Los bucles suben el % visto.
- ℹ En 16 momentos un efecto suena tan alto como la voz de ese instante (al mezclar, el motor los atenúa bajo la voz): 0.2 s, 8.5 s, 9.5 s, 23.8 s, 36.5 s, 47.5 s, 50.8 s, 55.8 s, 61.2 s, 62.5 s…
