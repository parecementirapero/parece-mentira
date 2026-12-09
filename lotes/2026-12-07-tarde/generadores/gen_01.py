"""01 · El Everest no gana: el Chimborazo es la cumbre más lejana del centro de la Tierra — método denso, estilo del vídeo largo.
Lote 2026-12-07-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import math, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1207t as C  # noqa: E402
from comun_1207t import *  # noqa: E402,F401,F403
import ilus_1207t  # noqa: E402

SVG = ilus_1207t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
CIELO = ["#1f5aa8", "#f4ecd8"]
NIEVE = ["#3a78b8", "#e4f0fb"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SA = SUELO["bg_andes"]
SN = SUELO["bg_alpes_nieve"]
TX, TY, TA = 540, 1000, 820          # la Tierra grande: centro y ancho
TR = TA * 330 / 800                  # radio dibujado


def tierra_gira(x, y, ancho, d, abomba=(1.0, 1.0), z=0.45, t0=0.0, t1=None):
    """La Tierra de dibujo con una flecha de giro alrededor del ecuador; `abomba` = (ex final, ey final) de t0 a t1."""
    t1 = d if t1 is None else t1
    r = ancho * 330 / 800
    ks = [{"t": 0, "ex": 1.0, "ey": 1.0, "rot": -4}, {"t": t0, "ex": 1.0, "ey": 1.0}, {"t": t1, "ex": abomba[0], "ey": abomba[1], "ease": "suave"}, {"t": d, "rot": 4}]
    arco = [[x - r * 1.12 * math.cos(math.radians(a)), y + r * 0.22 * math.sin(math.radians(a))] for a in range(200, 341, 10)]
    return [brillo(x, y, r * 1.5, "#2a7ad0", 0.35, z - 0.05), OB("tierra_azul", x, y, ancho, z=z, keys=ks),
            flecha(arco, 0.05, min(0.9, d * 0.6), CIAN, 9, z=z + 0.05)]


def ecuador(x, y, r, t0, t1, color=LIMA, z=0.55):
    return flecha([[x - r * 1.25, y], [x + r * 1.25, y]], t0, t1, color, 7, disc=[26, 16], punta=False, z=z)


def andes(*els, d=1.0):
    """Páramo con el Chimborazo al fondo, una nube que cruza (dura toda la parte de Ecuador) y la banda del subtítulo."""
    return [BG("bg_andes"), BANDA(), OB("vencejo_a", 0, 700, 110, z=0.12, keys=recorrido(v.w(4), v.w(56), (-100, 760), (1180, 640), d)), *els]


def alpes(*els):
    return [BG("bg_alpes_nieve"), BANDA(), *els]


@v.plano(0, "gancho: la Tierra enorme gira y se abomba por el ecuador; el Everest arriba y el Chimborazo que sobresale en el ecuador")
def _(d):
    a, r = 640, 640 * 330 / 800
    TX = 460
    t1 = min(1.4, d * 0.8)
    return P(NEGRO, [BG("bg_via_lactea"), *tierra_gira(TX, TY, a, d, (1.18, 0.9), t0=0.1, t1=t1),
                     OB("everest", TX - 60, TY - r * 0.93 - 50, 170, z=0.44, keys=arranque(TX - 60, TY - r * 0.93 - 50, d, "arriba", 120, 10)),
                     OB("chimborazo", TX + r + 70, TY, 260, z=0.44, keys=[{"t": 0, "x": TX + r + 50, "rot": 90}, {"t": t1, "x": TX + r * 1.18 + 70, "ease": "suave"}]),
                     ecuador(TX, TY, r, 0.1, 0.6), senala(TX + r * 1.18 + 60, TY, t1 * 0.6, d - 0.05, 120, ORO)],
             cam(1.0, 1.25, (520, 1000)), vineta=0.35, sfx=[(0.0, "whoosh", -14), (0.3, "rumor", -20)])


@v.plano(2, "no gana: el Everest con su banderín y una cruz roja que lo tacha")
def _(d):
    return P(NIEVE, alpes(PZ("everest", 540, SN + 30, 760, z=0.45, pie=10, keys=[{"t": 0, "escala": 1.05}, {"t": d, "escala": 1.0}]),
                          OB("banderin", 575, 760, 110, z=0.5, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 4}])) + tacha(540, 1050, min(0.35, d * 0.4), 180),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "NO GANA", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.35, "zap", -16)])


@v.plano(4, "gana un volcán de Ecuador: el Chimborazo nevado sube en el páramo")
def _(d):
    return P(CIELO, andes(PZ("chimborazo_paramo", 540, SA + 10, 600, z=0.45, pie=10, keys=arranque(540, 1100, d, "abajo", 160, 20)), d=d),
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[contexto(0.2, d - 0.05, "ECUADOR"), cap(0.4, d - 0.05, "VOLCÁN", "#141414", "#ffd23fe6", 110, y=620)],
             sfx=[(0.1, "golpe", -16)])


@v.plano(9, "su cumbre es la más lejana del centro de la Tierra: corte de la Tierra y una flecha del centro a la cima del ecuador")
def _(d):
    t = min(0.9, d * 0.5)
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_seccion", 540, 1000, 820, z=0.45, keys=aparece(0.0, 0.35)),
                     flecha([[540, 1000], [540 + 400, 1000]], 0.3, t, ORO, 12, z=0.6),
                     OB("chimborazo", 990, 960, 120, z=0.55, keys=[{"t": 0, "rot": 90, "op": 0}, {"t": t, "op": 1}] + late(t, 2, 0.2))],
             cam(1.0, 1.05, (600, 1000)), "corte", hud=[cap(t, d - 0.05, "LA MÁS LEJANA", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.3, "zap", -18), (t, "ding", -16)])


@v.plano(20, "el Everest es la montaña más alta sobre el nivel del mar: la montaña sale de una línea de mar")
def _(d):
    return P(NIEVE, alpes(PZ("everest", 540, SN + 30, 820, z=0.45, pie=10, keys=[{"t": 0, "y": 1250}, {"t": min(0.6, d * 0.4), "y": 1060, "ease": "salida"}]),
                          {"tipo": "forma", "forma": "rect", "ancho": 1200, "alto": 120, "relleno": ["#2a7ad0", "#0a2a6a"], "x": 540, "y": 1400, "z": 0.5},
                          flecha([[-20, 1340], [1100, 1340]], 0.3, 0.8, CIAN, 7, punta=False, z=0.55)),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "NIVEL DEL MAR", "#141414", "#2ff3ffe6", 90, y=1180)], sfx=[(0.3, "agua", -18)])


@v.plano(32, "con ocho mil ochocientos cuarenta y ocho metros: la cinta sube hasta el banderín de la cima y la cifra corre")
def _(d):
    return P(NIEVE, alpes(PZ("everest", 600, SN + 30, 800, z=0.45, pie=10),
                          OB("banderin", 640, 760, 120, z=0.5, keys=aparece(0.1, 0.35) + [{"t": 0.5, "rot": -4}, {"t": d, "rot": 4}]),
                          flecha([[200, 1360], [200, 760]], 0.1, max(0.5, d * 0.6), ORO, 10, z=0.55),
                          flecha([[180, 760], [620, 760]], max(0.5, d * 0.6), max(0.6, d * 0.7), "#ffffffcc", 5, disc=[16, 12], punta=False, z=0.5)),
             cam(1.0, 1.05, (500, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 8848, max(0.6, d * 0.6), " m", tam=130, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "subida", -18)])


@v.plano(40, "pero en Ecuador está el Chimborazo: una montañera llega al pie del volcán")
def _(d):
    return P(CIELO, andes(PZ("chimborazo_paramo", 600, SA - 40, 560, z=0.4, pie=10),
                          PZ("montanero", 300, SA + 120, 520, z=0.55, keys=[{"t": 0, "x": 160}, {"t": d, "x": 300, "ease": "suave"}]), d=d),
             cam(1.0, 1.05, (500, 1150)), "corte", hud=[cap(0.2, d - 0.05, "CHIMBORAZO", "#141414", "#ffffffe6", 110, y=600)], sfx=[(0.2, "pop", -18)])


def lado_a_lado(d, hud, t_chim=0.0):
    """El Everest y el Chimborazo sobre la misma línea de mar, a la misma escala (8.848 frente a 6.270)."""
    base, esc = 1380, 0.075   # px por metro: 8848 m → 660 px
    he, hc = 8848 * esc, 6270 * esc
    els = [BG("bg_andes"), BANDA(),
           {"tipo": "forma", "forma": "rect", "ancho": 1200, "alto": 200, "relleno": ["#2a7ad0", "#0a2a6a"], "x": 540, "y": base + 100, "z": 0.5},
           OB("everest", 300, base - he / 2 + 5, he * 420 / 340, z=0.45, keys=[{"t": 0, "ey": 1.0}]),
           OB("chimborazo", 790, base - hc / 2 + 5, hc * 760 / 420, z=0.46, keys=[{"t": 0, "ey": 0.0}, {"t": t_chim, "ey": 0.0}, {"t": t_chim + 0.5, "ey": 1.0, "ease": "salida"}]),
           flecha([[60, base - he], [1020, base - he]], 0.1, 0.5, "#ffffffaa", 5, disc=[16, 12], punta=False, z=0.5)]
    return P(CIELO, els, cam(1.0, 1.04, (540, 1100)), "corte", hud=hud, sfx=[(t_chim + 0.1, "subida", -18)])


@v.plano(46, "de unos seis mil doscientos setenta metros: el Chimborazo crece al lado del Everest y se queda más bajo")
def _(d):
    return lado_a_lado(d, [contador(0.1, d - 0.05, 0, 6270, max(0.6, d * 0.6), " m", tam=120, color="#141414", capsula="#5dff8ae6", y=600, x=760)], 0.05)


@v.plano(53, "¿cómo puede ser?: los dos picos se marcan con una interrogación")
def _(d):
    p = lado_a_lado(d, [cap(0.1, d - 0.05, "¿CÓMO?", "#ffffff", "#ff3df2e6", 130, y=600)], -1)
    p["els"] += [senala(300, 1380 - 8848 * 0.075, 0.1, d - 0.05, 80, MAG), senala(790, 1380 - 6270 * 0.075, 0.3, d - 0.05, 80, MAG)]
    p["hud"] += [rotulo(0.2, d - 0.05, "8.848 m", tam=54, color="#ffffff", capsula="#141414cc", x=300, y=1380 - 8848 * 0.075 - 110),
                 rotulo(0.4, d - 0.05, "6.270 m", tam=54, color="#ffffff", capsula="#141414cc", x=790, y=1380 - 6270 * 0.075 - 110)]
    p["cam"] = cam(1.0, 1.06, (540, 1050))
    p["sfx"] = [(0.1, "senal", -18)]
    return p


@v.plano(56, "porque la Tierra no es una bola perfecta: la Tierra gira dentro de un círculo perfecto y no encaja")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), *tierra_gira(TX, TY, TA, d, (1.1, 0.93), t0=0.2, t1=min(1.2, d * 0.7)),
                     {"tipo": "forma", "forma": "circulo", "radio": TR, "relleno": "#ffffff", "op_relleno": 0, "grosor": 6, "borde": "#ffffffcc", "x": TX, "y": TY, "z": 0.6,
                      "keys": aparece(0.1, 0.3)}],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "NO ES UNA BOLA", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(64, "al girar se ensancha por el ecuador: la Tierra gira y se estira a los lados, flechas hacia fuera")
def _(d):
    t = min(1.2, d * 0.7)
    return P(NEGRO, [BG("bg_via_lactea"), *tierra_gira(TX, TY, TA, d, (1.18, 0.9), t0=0.1, t1=t), ecuador(TX, TY, TR, 0.1, 0.5),
                     flecha([[TX + TR * 0.9, TY], [TX + TR * 1.45, TY]], 0.2, t, ORO, 12, z=0.6), flecha([[TX - TR * 0.9, TY], [TX - TR * 1.45, TY]], 0.2, t, ORO, 12, z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "SE ENSANCHA", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "whoosh", -16)])


@v.plano(71, "como una pelota un poco aplastada: una pelota de playa se aplasta entre dos flechas")
def _(d):
    t = min(0.7, d * 0.5)
    return P(["#1a2a4a", "#06060e"], [BG("bg_cocina"), BANDA(), OB("balon_playa", 540, 1050, 560, z=0.5, keys=[{"t": 0, "ex": 1.0, "ey": 1.0}, {"t": t, "ex": 1.18, "ey": 0.82, "ease": "elastico"}]),
                                       flecha([[540, 660], [540, 770]], 0.0, t, MAG, 14, z=0.6), flecha([[540, 1500], [540, 1340]], 0.0, t, MAG, 14, z=0.6)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(t, d - 0.05, "APLASTADA", "#ffffff", "#ff3df2e6", 110, y=560)], sfx=[(t * 0.7, "golpe", -16)])


@v.plano(77, "el Chimborazo está casi encima del ecuador: la línea del ecuador y una chincheta que cae justo debajo")
def _(d):
    t = min(0.7, d * 0.45)
    return P(NEGRO, [BG("bg_via_lactea"), *tierra_gira(TX, TY, TA, d), ecuador(TX, TY, TR, 0.0, 0.4),
                     OB("chincheta", TX + 60, TY - 40, 140, z=0.6, keys=cae(0.2, t + 0.2, 500, TY - 40))],
             cam(1.0, 1.08, (TX + 40, TY)), "corte", hud=[cap(0.3, d - 0.05, "ECUADOR", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(t, "golpe", -18)])


@v.plano(85, "a solo un grado al sur: de cerca, la chincheta un pelín por debajo de la línea")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), *tierra_gira(TX, TY, TA, d), ecuador(TX, TY, TR, 0.0, 0.2),
                     OB("chincheta", TX + 60, TY - 22, 140, z=0.6, keys=late(0.2, 2, 0.12)),
                     flecha([[TX + 200, TY - 60], [TX + 200, TY + 30]], 0.2, 0.6, ORO, 8, z=0.62)],
             cam(1.9, 2.0, (TX + 70, TY + 10)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 1, max(0.4, d * 0.4), "° SUR", miles=False, tam=120, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.2, "tic", -18)])


@v.plano(91, "el Everest queda mucho más al norte: otra chincheta sube hacia arriba del globo")
def _(d):
    t = min(0.8, d * 0.5)
    return P(NEGRO, [BG("bg_via_lactea"), *tierra_gira(TX, TY, TA, d), ecuador(TX, TY, TR, 0.0, 0.2),
                     OB("chincheta", TX + 60, TY - 22, 110, z=0.6),
                     OB("chincheta", TX - 60, TY - TR * 0.5, 130, z=0.6, keys=[{"t": 0, "y": TY - 22}, {"t": t, "y": TY - TR * 0.5 - 30, "ease": "salida"}]),
                     flecha([[TX - 120, TY - 30], [TX - 120, TY - TR * 0.5 + 10]], 0.1, t, CIAN, 10, z=0.58)],
             cam(1.0, 1.06, (TX, TY - 80)), "corte", hud=[cap(0.2, d - 0.05, "NORTE", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "whoosh", -18)])


def dos_radios(d, t1, hud, zoom=(1.0, 1.05), foco=(540, 1000)):
    """Corte de la Tierra con dos radios: al Everest (más al norte, más corto) y al Chimborazo (en el ecuador, más largo)."""
    a = math.radians(-58)
    ev = (540 + 360 * math.cos(a), 1000 + 320 * math.sin(a))
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_seccion", 540, 1000, 820, z=0.45),
                     flecha([[540, 1000], [ev[0], ev[1]]], 0.1, t1, CIAN, 10, z=0.6), flecha([[540, 1000], [960, 1000]], 0.2, t1 + 0.1, ORO, 12, z=0.6),
                     OB("everest", ev[0] + 25, ev[1] - 30, 120, z=0.55, keys=[{"t": 0, "rot": 30}]),
                     OB("chimborazo", 990, 960, 130, z=0.55, keys=[{"t": 0, "rot": 90}] + late(t1 + 0.1, 2, 0.15))],
             cam(zoom[0], zoom[1], foco), "corte", hud=hud, sfx=[(0.1, "zap", -18), (t1 + 0.1, "ding", -16)])


@v.plano(98, "por eso la cumbre del Chimborazo está más lejos del centro: dos radios, el del ecuador más largo")
def _(d):
    t = min(1.0, d * 0.5)
    return dos_radios(d, t, [cap(t, d - 0.05, "MÁS LEJOS", "#141414", "#ffd23fe6", 120, y=560)])


@v.plano(111, "unos dos kilómetros más que la del Everest: de cerca, la punta de la flecha larga y la cifra")
def _(d):
    return dos_radios(d, 0.05, [contador(0.1, d - 0.05, 0, 2, max(0.5, d * 0.5), " KM MÁS", miles=False, contar_prefijo="+", tam=120, color="#141414", capsula="#5dff8ae6", y=600)],
                      zoom=(1.5, 1.6), foco=(860, 980))


@v.plano(119, "si quieres tocar el punto que más sobresale: la montañera en la cumbre nevada señala al cielo")
def _(d):
    return P(CIELO, andes(PZ("chimborazo_paramo", 540, 1900, 1500, z=0.4, pie=10),
                          PZ("montanero", 540, 1060, 560, z=0.55, keys=[{"t": 0, "y": 1180}, {"t": min(0.6, d * 0.4), "y": 1060 - 560 / 2 + 25 / 940 * 560, "ease": "salida"}]),
                          flecha([[620, 760], [620, 470]], 0.5, 1.0, ORO, 10, z=0.6), d=d),
             cam(1.0, 1.06, (540, 1000)), "corte", sfx=[(0.3, "brillo", -18)])


@v.plano(126, "de la Tierra que más sobresale hacia el espacio: la Tierra abombada con una flecha que sale del ecuador al espacio")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), *tierra_gira(TX - 100, TY, TA, d, (1.12, 0.92), t1=0.01),
                     OB("chimborazo", TX - 100 + TR * 1.12 + 20, TY - 30, 140, z=0.5, keys=[{"t": 0, "rot": 90}]),
                     flecha([[TX - 100 + TR * 1.12 + 70, TY - 30], [1060, TY - 30]], 0.2, 0.8, ORO, 12, z=0.6)],
             cam(1.0, 1.05, (640, 1000)), "corte", hud=[cap(0.3, d - 0.05, "ESPACIO", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.2, "senal", -18)])


@v.plano(133, "no vayas al Himalaya: el Everest se tacha")
def _(d):
    return P(NIEVE, alpes(PZ("everest", 540, SN + 30, 760, z=0.45, pie=10)) + tacha(540, 1050, 0.25, 170),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "HIMALAYA", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.25, "zap", -16)])


@v.plano(137, "ve a los Andes: el Chimborazo y la montañera que saluda desde abajo")
def _(d):
    return P(CIELO, andes(PZ("chimborazo_paramo", 560, SA - 40, 620, z=0.4, pie=10, keys=late(0.2, 1, 0.05)),
                          PZ("montanero", 820, SA + 160, 560, z=0.55, keys=aparece(0.1, 0.35)), d=d),
             cam(1.0, 1.05, (560, 1150)), "corte", hud=[cap(0.2, d - 0.05, "ANDES", "#141414", "#5dff8ae6", 130, y=600)], sfx=[(0.1, "ding", -16)])


@v.plano(141, "¿lo sabías? (bucle): la Tierra vuelve a girar y abombarse como al principio")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), *tierra_gira(TX, TY, TA, d, (1.16, 0.9), t0=0.1, t1=d),
                     OB("chimborazo", TX + TR * 1.1, TY - 40, 220, z=0.5, keys=[{"t": 0, "x": TX + TR * 0.95, "rot": 90}, {"t": d, "x": TX + TR * 1.16 + 20, "ease": "suave"}])],
             cam(1.0, 1.1, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "¿LO SABÍAS?", "#141414", "#ff3df2e6", 110, y=560)], sfx=[(0.1, "whoosh", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(25, "micro: la cima del Everest")(micro(NIEVE, lambda d: alpes(PZ("everest", 540, SN + 30, 820, pie=10), OB("banderin", 575, 740, 120, z=0.5)), "MÁS ALTA", sfx="golpe", foco=(560, 800)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v)
v.construir("2026-12-07-tarde-01-chimborazo", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1701, "db": -13},
            claves=["Everest", "gana", "volcán", "Ecuador", "cumbre", "lejana", "centro", "Tierra", "alta", "mar", "ocho", "mil", "Chimborazo",
                    "seis", "setenta", "bola", "perfecta", "girar", "ensancha", "ecuador", "pelota", "aplastada", "grado", "sur", "norte",
                    "lejos", "dos", "kilómetros", "espacio", "Himalaya", "Andes"],
            ep_extra={"sfx_bajo_voz": True})
