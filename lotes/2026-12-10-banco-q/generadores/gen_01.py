"""01 · Los círculos de hadas de Namibia (termitas o plantas que se ordenan solas: debate abierto) — método denso, estilo del vídeo largo.
Lote 2026-12-10-banco-q. Estructura: misterio por pistas. Gancho de dato.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210q as C  # noqa: E402
from comun_1210q import *  # noqa: E402,F401,F403
import ilus_1210q  # noqa: E402

SVG = ilus_1210q.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
TARDE = ["#2a66aa", "#f4d29a"]
NOCHE = ["#04061a", "#141420"]
TIERRA = ["#3a2010", "#140a04"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SN = C.SUELO["bg_namib"]
SC = C.SUELO["bg_corte_namib"]
ARR = ilus_1210q.CIRC_ARRIBA


def pajaros(i0, i1, y=520):
    """Bandada lejana que cruza el cielo del Namib (detalle de fondo que dura varios planos)."""
    d0 = v.w(i0)
    return lambda d: [IMG("vencejo_a", ancho=70, x=0, y=y, z=0.12, keys=recorrido(v.w(i0), v.w(i1), (-80, y), (1160, y - 120), d)),
                      IMG("vencejo_b", ancho=55, x=0, y=y + 40, z=0.12, keys=recorrido(v.w(i0) + 0.3, v.w(i1) + 0.3, (-120, y + 40), (1120, y - 70), d))]


PAJ = pajaros(9, 50)
PAJ2 = pajaros(75, 107, 480)


def termitas_corre(x0, y0, d, n=3, ancho=150, z=0.62, dx=140):
    """Termitas pequeñas que corretean (fotogramas a/b alternos)."""
    out = []
    for k in range(n):
        xa, ya = x0 + (k - 1) * dx, y0 + (k % 2) * 60
        out += flip(["termita_a", "termita_b"], d, 9 + k, base=lambda nm, xa=xa, ya=ya, k=k: OB(nm, xa, ya, ancho, z=z,
                    keys=[{"t": 0, "x": xa, "rot": (-1) ** k * 8}, {"t": d, "x": xa + (-1) ** k * 70, "rot": (-1) ** k * -8}]))
    return out


@v.plano(0, "gancho: un círculo de hadas enorme visto desde el cielo cae girando y una línea cian lo dibuja, como si alguien lo trazara")
def _(d):
    return P(TARDE, [BG("bg_namib_arriba"), OB("circulo_arriba", 540, 1020, 1060, z=0.45, keys=arranque(540, 1020, d, "abajo", 320) + [{"t": 0, "rot": -25}, {"t": d, "rot": 6}]),
                     aro(540, 1020, 330, 330, 0.25, min(1.3, d - 0.1), CIAN, 10, 0.6), brillo(540, 1020, 380, CIAN, 0.25, 0.55, pulso=[0.5, 0.4])],
             cam(1.15, 1.0, (540, 1020)), vineta=0.45, sfx=[(0.0, "whoosh", -12), (0.25, "trazo", -16), (0.9, "brillo", -16)], energia=0.8)


@v.plano(5, "son millones, en Namibia: la cámara sube y aparecen cientos de círculos que se encienden uno a uno")
def _(d):
    els = [BG("bg_namib_arriba")]
    for k, (x, y, r) in enumerate(ARR):
        if 380 < y < 1600:
            els.append(brillo(x, y, r * 1.3, ORO, 0.0, 0.4, keys=[{"t": 0, "intensidad": 0}, {"t": 0.05 + k * 0.02, "intensidad": 0}, {"t": 0.15 + k * 0.02, "intensidad": 0.45}]))
    return P(TARDE, els, cam(1.5, 1.0, (540, 1000)), "corte",
             hud=[cap(0.1, d - 0.05, "MILLONES", "#141414", "#ffd23fe6", 130, y=600), contexto(0.3, d - 0.05, "NAMIBIA · ÁFRICA")], sfx=[(0.1, "subida", -18), (0.3, "brillo", -20)])


@v.plano(9, "círculos sin hierba en casi dos mil kilómetros de desierto: la llanura hasta el horizonte y una flecha que la recorre")
def _(d):
    return P(TARDE, [BG("bg_namib"), flecha([[120, 1700], [540, 1150], [960, 900]], 0.2, max(0.6, d * 0.6), LIMA, 10, z=0.6), polvo("#ffe6c0", 26, (0, 800, 1080, 1800), 4)] + PAJ(d),
             cam(1.0, 1.08, (540, 1100)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 2000, max(0.6, d * 0.55), " KM", tam=130, color="#141414", capsula="#5dff8ae6", y=600)], sfx=[(0.2, "whoosh", -16)])


@v.plano(19, "miden desde dos hasta más de veinte metros: un biólogo de pie junto a un círculo, la flecha mide de lado a lado")
def _(d):
    return P(TARDE, [BG("bg_namib"), OB("circulo_lado", 540, 1330, 1300, z=0.45), PZ("biologo_0", 860, 1400, 440, z=0.5, keys=[{"t": 0, "x": 900}, {"t": d, "x": 850}]),
                     flecha([[150, 1450], [930, 1450]], 0.2, max(0.6, d * 0.5), CIAN, 8, z=0.62), flecha([[930, 1450], [150, 1450]], 0.2, max(0.6, d * 0.5), CIAN, 8, z=0.62)] + PAJ(d),
             cam(1.0, 1.06, (540, 1300)), "corte",
             hud=[contador(0.15, d - 0.05, 2, 20, max(0.6, d * 0.55), " M", contar_prefijo="+", tam=130, color="#141414", capsula="#2ff3ffe6", y=600)], sfx=[(0.2, "trazo", -18)])


@v.plano(27, "y pueden durar décadas: el sol cruza rápido sobre el círculo, día tras día, y las hojas del calendario vuelan")
def _(d):
    return P(TARDE, [BG("bg_namib"), OB("circulo_lado", 540, 1330, 1300, z=0.45),
                     OB("calendario_taco", 820, 1000, 300, z=0.55, keys=aparece(0.0, 0.3) + late(0.4, 3, 0.08, 0.3)),
                     OB("calendario_hoja", 820, 1000, 260, z=0.56, keys=[{"t": 0.3, "x": 820, "y": 1000, "rot": 0, "op": 1}, {"t": d, "x": 1150, "y": 700, "rot": 60, "op": 0}])] + PAJ(d),
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "DÉCADAS", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.3, "roce", -18), (0.6, "roce", -20)])


@v.plano(31, "los llaman círculos de hadas: de noche, una lucecita vuela en espiral sobre el círculo y deja polvo brillante")
def _(d):
    return P(NOCHE, [BG("bg_namib_noche"), OB("hada", 300, 1200, 260, z=0.6, keys=[{"t": 0, "x": 120, "y": 1350}, {"t": d * 0.5, "x": 760, "y": 1050, "ease": "suave"}, {"t": d, "x": 520, "y": 950, "ease": "suave"}]),
                     brillo(540, 1300, 300, MAG, 0.25, 0.4, pulso=[0.4, 0.5]), polvo("#ffe8ff", 50, (200, 900, 900, 1500), 5)],
             cam(1.0, 1.08, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "CÍRCULOS DE HADAS", "#141414", "#ff3df2e6", 100, y=600)], sfx=[(0.1, "brillo", -16), (0.5, "brillo", -20)], energia=0.4)


@v.plano(36, "primera pista: dentro no crece nada: la lupa entra sobre el círculo, la cámara se acerca a la arena pelada y una cruz roja")
def _(d):
    t = v.w(38) - v.w(36)
    return P(TARDE, [BG("bg_namib_arriba"), OB("circulo_arriba", 540, 1050, 1000, z=0.45, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 4}]),
                     OB("lupa", 540, 1100, 560, z=0.6, keys=[{"t": 0, "x": 1100, "y": 1500}, {"t": 0.35, "x": 640, "y": 1150, "ease": "salida"}, {"t": d, "x": 700, "y": 1200}]),
                     polvo("#ffe6c0", 20, (200, 700, 900, 1400), 9)] + tacha(500, 1000, t + 0.3, 110),
             cam(1.0, 1.0, (540, 1050), (500, 1030)) | {"zoom": [1.0, 1.5]}, "corte",
             hud=[cap(0.05, t - 0.05, "PISTA 1", "#ffffff", "#c0392be6", 130, y=600), cap(t + 0.1, d - 0.05, "DENTRO: NADA", "#ffffff", "#ff3d3de6", 110, y=600)],
             sfx=[(0.05, "whoosh", -14), (0.3, "ding", -16), (t + 0.3, "zap", -16)])


@v.plano(42, "pero alrededor sale un anillo de hierba más espesa: a ras de suelo, el anillo verde se señala con una línea lima")
def _(d):
    return P(TARDE, [BG("bg_namib"), OB("circulo_lado", 540, 1300, 1500, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                     aro(540, 1306, 560, 190, 0.2, max(0.7, d * 0.55), LIMA, 9, 0.6), polvo("#ffe6c0", 20, (0, 1000, 1080, 1700), 6)] + PAJ(d),
             cam(1.0, 1.06, (540, 1300)), "corte", hud=[cap(0.02, d - 0.02, "ANILLO", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.2, "trazo", -18), (0.6, "roce", -20)])


@v.plano(51, "segunda pista: debajo, la arena guarda agua: la cámara baja al suelo cortado y bajo el círculo aparece la humedad con gotas")
def _(d):
    t = v.w(53) - v.w(51)
    return P(TIERRA, [BG("bg_corte_namib"), OB("agua_suelo", 540, 1100, 820, z=0.4, keys=[{"t": 0, "op": 0, "escala": 0.6}, {"t": t, "op": 0, "escala": 0.6}, {"t": t + 0.6, "op": 1, "escala": 1.0, "ease": "salida"}, {"t": d, "escala": 1.04}]),
                     brillo(540, 1100, 300, CIAN, 0.35, 0.45, keys=[{"t": 0, "intensidad": 0}, {"t": t, "intensidad": 0}, {"t": t + 0.5, "intensidad": 0.4}]),
                     IMG("gota", ancho=70, x=540, y=760, z=0.55, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}] + cae(t + 0.05, t + 0.55, 730, 1000) + [{"t": t + 0.6, "op": 1}, {"t": t + 0.75, "op": 0}]),
                     polvo("#fff0d0", 20, (100, 800, 1000, 1600), 10)],
             cam(1.3, 1.0, (540, 760), (540, 1050)), "corte",
             hud=[cap(0.05, t - 0.05, "PISTA 2", "#ffffff", "#c0392be6", 130, y=560), cap(t + 0.3, d - 0.05, "AGUA GUARDADA", "#141414", "#2ff3ffe6", 110, y=600)],
             sfx=[(0.05, "whoosh", -14), (0.3, "ding", -16), (t + 0.5, "agua", -14), (t + 0.8, "brillo", -20)])


@v.plano(60, "tercera pista: de noche, la arena del círculo se mueve")
def _(d):
    return P(NOCHE, [BG("bg_namib_noche"), polvo("#e0c8b0", 30, (300, 1300, 800, 1700), 7), brillo(540, 1450, 200, ORO, 0.25, 0.4, pulso=[0.3, 0.6])],
             cam(1.1, 1.2, (540, 1400), temblor=2), "corte", hud=[cap(0.05, d - 0.03, "PISTA 3", "#ffffff", "#c0392be6", 130, y=600)], sfx=[(0.05, "whoosh", -14), (0.3, "roce", -18)], energia=0.4)


@v.plano(62, "bajo más de mil setecientos círculos: desde el cielo, los círculos se marcan uno tras otro con un anillo rojo")
def _(d):
    els = [BG("bg_namib_arriba")]
    k = 0
    for (x, y, r) in ARR:
        if 300 < y < 1700 and 0 < x < 1080:
            t = 0.1 + k * 0.035
            els.append({"tipo": "forma", "forma": "elipse", "ancho": r * 2.3, "alto": r * 2.3, "relleno": "#ffffff", "op_relleno": 0, "grosor": 6, "borde": ROJO, "x": x, "y": y, "z": 0.6,
                        "keys": [{"t": 0, "op": 0, "escala": 1.4}, {"t": t, "op": 0, "escala": 1.4}, {"t": t + 0.15, "op": 1, "escala": 1.0, "ease": "golpe"}]})
            k += 1
    return P(TARDE, els, cam(1.12, 1.0, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 1700, max(0.6, d * 0.6), "", contar_prefijo="+", tam=140, color="#ffffff", capsula="#c0392be6", y=600)], sfx=[(0.1, "subida", -18)])


@v.plano(68, "han encontrado termitas de arena: bajo el suelo cortado, las galerías y las termitas que corren")
def _(d):
    return P(TIERRA, [BG("bg_corte_namib"), OB("nido_termitas", 540, 1150, 860, z=0.4, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 1}])] + termitas_corre(540, 1130, d, 3, 150),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "TERMITAS", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "roce", -16), (0.5, "roce", -18)])


@v.plano(73, "¿son ellas?: una termita enorme, de cerca, abre y cierra las mandíbulas")
def _(d):
    return P(["#4a2a14", "#0e0604"], [polvo("#e8c8a0", 40, (0, 500, 1080, 1700), 13), brillo(540, 1150, 500, ORO, 0.3, 0.1)] + flip(["termita_a", "termita_b"], d, 6, base=lambda n: OB(n, 540, 1150, 1000, z=0.5, keys=[{"t": 0, "rot": -8}, {"t": d, "rot": 4}])),
             cam(1.05, 1.15, (640, 1150)), "corte", hud=[cap(0.0, d - 0.01, "¿SON ELLAS?", "#141414", "#ff3df2e6", 130, y=600)], sfx=[(0.05, "pop", -16), (0.25, "mordisco", -18)])


@v.plano(75, "un biólogo alemán dice que sí: el biólogo levanta el brazo junto al círculo")
def _(d):
    return P(["#241c4a", "#ffc878"], [BG("bg_namib_ocaso"), OB("circulo_lado", 540, 1360, 1200, z=0.44),
                     PZ("biologo_2", 420, SN, 760, z=0.5, keys=aparece(0.0, 0.3)), brillo(420, 1100, 260, ORO, 0.25, 0.4)] + PAJ2(d),
             cam(1.0, 1.05, (480, 1150)), "corte", hud=[cap(0.2, d - 0.05, "SÍ: TERMITAS", "#141414", "#ffd23fe6", 120, y=600), contexto(0.3, d - 0.05, "TEORÍA 1")],
             sfx=[(0.15, "ding", -16)])


@v.plano(81, "se comen las raíces: una raíz de muy cerca y dos termitas que le arrancan trozos")
def _(d):
    return P(TIERRA, [BG("bg_corte_namib"), OB("raiz_mordida", 540, 1120, 1300, z=0.45, keys=[{"t": 0, "x": 560}, {"t": d, "x": 520}])]
             + termitas_corre(560, 1260, d, 2, 260, dx=380) + [polvo("#e8d0a8", 30, (200, 1100, 900, 1400), 8)],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.1, d - 0.03, "MORDISCOS", "#ffffff", "#c0392be6", 120, y=600)],
             sfx=[(0.1, "mordisco", -14), (0.4, "mordisco", -16), (0.7, "mordisco", -16)])


@v.plano(85, "y se quedan el agua: el agua bajo el círculo brilla y unas flechas la llevan hacia las galerías")
def _(d):
    return P(TIERRA, [BG("bg_corte_namib"), OB("agua_suelo", 540, 1150, 820, z=0.4), OB("nido_termitas", 540, 1150, 860, z=0.45),
                      flecha([[300, 1100], [480, 1150]], 0.1, 0.5, CIAN, 9, z=0.6), flecha([[780, 1100], [600, 1150]], 0.1, 0.5, CIAN, 9, z=0.6),
                      brillo(540, 1150, 280, CIAN, 0.35, 0.5, pulso=[0.3, 0.6])] + termitas_corre(540, 1180, d, 2, 120, dx=200),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "SU AGUA", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(0.1, "agua", -16)])


@v.plano(90, "pero otro equipo: una científica aparece al otro lado del círculo")
def _(d):
    return P(["#241c4a", "#ffc878"], [BG("bg_namib_ocaso"), OB("circulo_lado", 540, 1360, 1200, z=0.44),
                     PZ("cientifica_0", 660, SN, 760, z=0.5, keys=[{"t": 0, "x": 760}, {"t": 0.35, "x": 660, "ease": "salida"}])] + PAJ2(d),
             cam(1.0, 1.05, (600, 1150)), "corte", hud=[contexto(0.1, d - 0.05, "TEORÍA 2")], sfx=[(0.05, "whoosh", -14)])


@v.plano(93, "vio morir la hierba de dentro en veinte días: una mata verde que se seca mientras corre el contador")
def _(d):
    t = max(0.5, d * 0.6)
    return P(TIERRA, [BG("bg_corte_namib"), PZ("mata_raiz_verde", 540, 1428, 1180, z=0.5, pie=30, keys=[{"t": 0, "op": 1}, {"t": 0.2, "op": 1}, {"t": t, "op": 0}]),
                      PZ("mata_raiz_seca", 540, 1428, 1180, z=0.49, pie=30)],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 20, t, " DÍAS", tam=130, color="#141414", capsula="#ffd23fe6", y=1140)], sfx=[(0.1, "tictac", -20), (t, "roce", -18)])


@v.plano(102, "sin mordiscos en las raíces: la lupa pasa por una raíz entera y se marca con un visto verde")
def _(d):
    return P(TIERRA, [BG("bg_corte_namib"), OB("raiz_sana", 540, 1120, 1300, z=0.45),
                      OB("lupa", 540, 1100, 620, z=0.6, keys=[{"t": 0, "x": 160}, {"t": d * 0.6, "x": 720, "ease": "suave"}, {"t": d, "x": 700}]),
                      flecha([[420, 1330], [500, 1410], [680, 1230]], max(0.3, d * 0.55), max(0.6, d * 0.75), LIMA, 16, punta=False, z=0.65)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "SIN MORDISCOS", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.1, "roce", -18), (d * 0.6, "ding", -16)])


@v.plano(107, "¿entonces?: el círculo de cerca, con una interrogación que late")
def _(d):
    return P(["#241c4a", "#ffc878"], [BG("bg_namib_ocaso"), OB("circulo_lado", 540, 1300, 1700, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]), polvo("#ffe0b0", 20, (0, 900, 1080, 1700), 11)],
             cam(1.1, 1.18, (540, 1300)), "corte", hud=[cap(0.03, d - 0.02, "¿ENTONCES?", "#141414", "#ff3df2e6", 130, y=600)], sfx=[(0.03, "pop", -16)])


@v.plano(108, "la de fuera le roba el agua: las raíces de los bordes chupan la humedad y la mancha del centro se encoge")
def _(d):
    t = max(0.6, d * 0.7)
    return P(TIERRA, [BG("bg_corte_namib"), OB("agua_suelo", 540, 1050, 820, z=0.4, keys=[{"t": 0, "escala": 1.0, "op": 1}, {"t": t, "escala": 0.35, "op": 0.4, "ease": "suave"}]),
                      flecha([[480, 1050], [200, 900]], 0.15, 0.6, CIAN, 10, z=0.6), flecha([[600, 1050], [880, 900]], 0.15, 0.6, CIAN, 10, z=0.6),
                      flecha([[500, 1150], [180, 1180]], 0.35, 0.8, CIAN, 8, z=0.6), flecha([[580, 1150], [900, 1180]], 0.35, 0.8, CIAN, 8, z=0.6),
                      brillo(180, 900, 160, CIAN, 0.3, 0.45, pulso=[0.3, 0.6]), brillo(900, 900, 160, CIAN, 0.3, 0.45, pulso=[0.3, 0.6])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.08, d - 0.05, "ROBA AGUA", "#ffffff", "#c0392be6", 120, y=600)], sfx=[(0.15, "agua", -16), (0.5, "zap", -20)])


@v.plano(115, "y las plantas se ordenan solas, como un panal: desde el cielo, se dibujan hexágonos dorados alrededor de los círculos")
def _(d):
    els = [BG("bg_namib_arriba")]
    k = 0
    for (x, y, r) in ARR:
        if 350 < y < 1650 and 60 < x < 1020:
            t0 = 0.1 + k * 0.05
            els.append(hexagono(x, y, 250 / 1.732, t0, t0 + 0.35, ORO, 6, 0.6))
            k += 1
    return P(TARDE, els, cam(1.15, 1.0, (540, 1000)), "corte", hud=[cap(max(0.3, d * 0.45), d - 0.05, "PANAL", "#141414", "#ffd23fe6", 140, y=600)],
             sfx=[(0.1, "trazo", -18), (0.5, "trazo", -20), (d * 0.45, "ding", -16)])


@v.plano(124, "¿termitas, plantas o las dos cosas?: una termita a la izquierda, una mata a la derecha y un signo + que las une")
def _(d):
    return P(TIERRA, [BG("bg_corte_namib")] + flip(["termita_a", "termita_b"], d, 6, base=lambda n: OB(n, 300, 1060, 480, z=0.5, keys=aparece(0.0, 0.3)))
             + [PZ("mata_raiz_verde", 790, 1350, 760, z=0.5, pie=30, keys=aparece(0.25, 0.3)), brillo(540, 1060, 130, MAG, 0.4, 0.55, pulso=[0.3, 0.6])],
             cam(1.0, 1.05, (540, 1060)), "corte", hud=[cap(0.3, d - 0.05, "¿O LAS DOS?", "#141414", "#ff3df2e6", 130, y=520),
                                                     rotulo(0.5, d - 0.05, "+", tam=150, color="#ffffff", capsula=None, x=545, y=1060, sin_pop=True)],
             sfx=[(0.05, "pop", -16), (0.3, "pop", -16)])


@v.plano(130, "¿tú qué crees? (bucle): el círculo enorme desde el cielo vuelve a girar y la línea cian lo dibuja otra vez")
def _(d):
    return P(TARDE, [BG("bg_namib_arriba"), OB("circulo_arriba", 540, 1020, 1060, z=0.45, keys=[{"t": 0, "rot": 6, "escala": 1.0}, {"t": d, "rot": -20, "escala": 1.06}]),
                     aro(540, 1020, 330, 330, 0.15, max(0.8, d * 0.6), CIAN, 10, 0.6), brillo(540, 1020, 380, CIAN, 0.25, 0.55, pulso=[0.5, 0.4])],
             cam(1.0, 1.1, (540, 1020)), "corte", hud=[cap(0.2, d - 0.05, "¿TÚ QUÉ CREES?", "#141414", "#ff3df2e6", 110, y=600)],
             sfx=[(0.15, "trazo", -16)], energia=0.5)


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(47, "micro: las matas del anillo, de muy cerca")(micro(TARDE, lambda d: [BG("bg_namib"), OB("circulo_lado", 540, 1300, 3000, z=0.45, keys=[{"t": 0, "x": 560}, {"t": d, "x": 520}]), polvo("#ffe6c0", 25, (0, 900, 1080, 1700), 12), brillo(540, 1150, 260, LIMA, 0.2, 0.4, pulso=[0.3, 0.5])],
                                                             None, sfx="roce", foco=(540, 1400)))
v.plano(57, "micro: una gota brilla en la arena")(micro(TIERRA, lambda d: [BG("bg_corte_namib"), OB("agua_suelo", 540, 1100, 1600, z=0.4), IMG("gota", ancho=160, x=540, y=1080, z=0.6, keys=late(0.0, 2, 0.12, 0.2))],
                                                    None, sfx="agua", foco=(540, 1100)))
v.plano(99, "micro: la hierba seca, de cerca")(micro(TIERRA, lambda d: [BG("bg_corte_namib"), PZ("mata_raiz_seca", 540, 1900, 1500, z=0.5, pie=30, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 3}])],
                                                 None, sfx="roce", foco=(540, 900)))

golpes(v, n=11, deja=0.9, maximo=0.6)
partir(v, n=3)
# los planos de pista (dos rótulos seguidos) y los planos largos de respiro no se parten
v.PLANOS[:] = [p for p in v.PLANOS if not (p[1].split(": ", 1)[0] in ("golpe", "sigue", "micro golpe") and p[1].split(": ", 1)[1].startswith(("primera pista", "segunda pista", "y las plantas", "gancho")))]
v.construir("2026-12-10-banco-q-01-circulos-de-hadas", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1401, "db": -13},
            claves=["Nadie", "dibujó", "millones", "Namibia", "hierba", "kilómetros", "desierto", "veinte", "metros", "décadas", "hadas",
                    "Primera", "nada", "anillo", "espesa", "Segunda", "agua", "Tercera", "setecientos", "termitas", "ellas", "alemán",
                    "raíces", "equipo", "morir", "días", "mordiscos", "Entonces", "roba", "solas", "panal", "Termitas", "plantas", "crees"],
            ep_extra={"sfx_bajo_voz": True})
