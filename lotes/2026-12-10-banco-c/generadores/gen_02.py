"""02 · Siete huesos, como tú (las vértebras del cuello de la jirafa) — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-c.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210c as C  # noqa: E402
from comun_1210c import *  # noqa: E402,F401,F403
import ilus_1210c  # noqa: E402

SVG = ilus_1210c.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
RX = ["#020818", "#06183a"]
SAB = ["#7ab4e0", "#c8803a"]
SELVA = ["#0e2a14", "#2a5a2a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
JW = 1150   # ancho del lienzo de la jirafa


def jp(x, y, ancho, cx, cy):
    """Punto (cx, cy) del lienzo de la jirafa en pantalla, con la pieza centrada en (x, y) y de ancho `ancho`."""
    s = ancho / JW
    return (x + (cx - 575) * s, y + (cy - 800) * s)


def rx(x, y, ancho, d, t0=None, paso=0.12, keys=None, z=0.45, todas=False):
    """Jirafa a rayos X y sus 7 vértebras del cuello, que se encienden una a una desde `t0` (o todas encendidas)."""
    k = list(keys or [])
    els = [OB("jirafa_rx", x, y, ancho, z=z, keys=list(k))]
    for i in range(1, 8):
        if todas:
            kk = []
        else:
            ti = (t0 if t0 is not None else 0.1) + (i - 1) * paso
            kk = [{"t": 0, "op": 0}, {"t": ti, "op": 0}, {"t": ti + 0.04, "op": 1}]
            if i == 1 or i == 7:
                pass
        els.append(OB(f"jirafa_v{i}", x, y, ancho, z=z + 0.01, keys=list(k) + kk))
    return els


def suelo_sab():
    return C.SUELO["bg_sabana"]


@v.plano(0, "gancho: una jirafa a rayos X; las siete vértebras del cuello se encienden de abajo arriba")
def _(d):
    paso = min(0.16, d * 0.08)
    return P(RX, [BG("bg_rayosx"), brillo(640, 800, 420, "#5ab8ff", 0.5, 0.3)]
             + rx(500, 1080, 950, d, 0.05, paso, keys=arranque(500, 1080, d, "abajo", 220, 30)),
             cam(1.0, 1.15, (620, 820)), vineta=0.4,
             hud=[contador(0.05, d - 0.05, 1, 7, paso * 6 + 0.05, "", tam=170, color="#141414", capsula="#2ff3ffe6", y=620, x=300)],
             sfx=[(0.0, "whoosh", -14)] + [(0.05 + i * paso, "tic", -26) for i in range(7)])


@v.plano(4, "eso tiene la jirafa en el cuello: la jirafa camina por la sabana junto a una acacia")
def _(d):
    s = suelo_sab()
    return P(SAB, [BG("bg_sabana"), PZ("acacia", 880, s + 20, 1000, z=0.3),
                   PZ("jirafa", 460, s + 40, 1250, z=0.5, pie=30, keys=[{"t": 0, "x": 380}, {"t": d, "x": 500, "ease": "lineal"}])],
             cam(1.0, 1.05, (520, 1000)), "corte", hud=[cap(0.2, d - 0.05, "JIRAFA", "#141414", "#ffd23fe6", 120, y=600, x=300)], sfx=[(0.1, "roce", -20)])


@v.plano(11, "siete vértebras: de cerca, el cuello a rayos X y las vértebras que se encienden contando")
def _(d):
    paso = min(0.14, d * 0.1)
    return P(RX, [BG("bg_rayosx")] + rx(430, 1300, 1500, d, 0.05, paso),
             cam(1.0, 1.05, jp(430, 1300, 1500, 730, 620)), "corte",
             hud=[cap(0.1, d - 0.05, "7 VÉRTEBRAS", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.05 + i * paso, "tic", -26) for i in range(7)])


@v.plano(13, "las mismas que tú: una cabeza de persona a rayos X; sus siete vértebras se encienden")
def _(d):
    t = min(0.5, d * 0.3)
    return P(RX, [BG("bg_rayosx"), OB("cuello_rx", 540, 1150, 900, z=0.45, keys=arranque(540, 1150, d, "derecha", 160, 20)),
                  OB("cuello_rx_luz", 540, 1150, 900, z=0.46, keys=arranque(540, 1150, d, "derecha", 160, 20) + [{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.1, "op": 1}])],
             cam(1.0, 1.05, (500, 1250)), "corte", hud=[cap(0.15, d - 0.05, "COMO TÚ", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(t, "ding", -18)])


@v.plano(17, "y las mismas que un ratón: un ratón entra corriendo en el negatoscopio")
def _(d):
    return P(RX, [BG("bg_rayosx"), OB("raton", 540, 1150, 600, z=0.5, keys=[{"t": 0, "x": 1100}, {"t": min(0.5, d * 0.35), "x": 540, "ease": "salida"}, {"t": d, "x": 520}]),
                  brillo(540, 1150, 320, "#5ab8ff", 0.4, 0.3)],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.12, d - 0.03, "RATÓN: 7", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.05, "whoosh", -18), (0.4, "pop", -18)])


@v.plano(23, "casi todos los mamíferos tienen siete: elefante, persona, ratón y jirafa en fila en la sabana")
def _(d):
    s = suelo_sab()
    return P(SAB, [BG("bg_sabana"), PZ("elefante_a", 260, s + 40, 520, z=0.45, keys=aparece(0.05, 0.35)),
                   PZ("voluntario_1", 520, s + 40, 420, z=0.5, keys=aparece(0.2, 0.35)),
                   OB("raton", 680, s + 10, 160, z=0.52, keys=aparece(0.35, 0.35)),
                   PZ("jirafa", 880, s + 40, 820, z=0.48, pie=30, keys=aparece(0.5, 0.35))],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "CASI TODOS: 7", "#141414", "#5dff8ae6", 104, y=560)],
             sfx=[(0.05, "pop", -18), (0.2, "pop", -18), (0.35, "pop", -18), (0.5, "pop", -18)])


@v.plano(29, "da igual lo largo que sea su cuello: el cuello de la jirafa se mide junto al del ratón")
def _(d):
    s = suelo_sab()
    return P(SAB, [BG("bg_sabana"), PZ("jirafa", 560, s + 40, 1300, z=0.48, pie=30), OB("raton", 230, s, 180, z=0.52),
                   flecha([[930, 1130], [930, 430]], 0.15, max(0.6, d * 0.5), ORO, 10, z=0.6), flecha([[150, s - 70], [310, s - 70]], 0.4, 0.8, ORO, 8, z=0.6)],
             cam(1.0, 1.05, (560, 1000)), "corte", hud=[cap(0.15, d - 0.05, "DA IGUAL", "#141414", "#ffd23fe6", 110, y=560, x=420)], sfx=[(0.15, "trazo", -18)])


@v.plano(37, "entonces, ¿cómo llega tan alto?: la cámara sube por la jirafa desde las patas hasta la cabeza")
def _(d):
    s = suelo_sab()
    return P(SAB, [BG("bg_sabana"), PZ("jirafa", 520, s + 40, 1500, z=0.5, pie=30)],
             cam(1.3, 1.3, (560, 1300), (640, 700)), "corte", hud=[cap(0.15, d - 0.05, "¿CÓMO?", "#141414", "#ff3df2e6", 130, y=1180)], sfx=[(0.1, "subida", -18)])


@v.plano(42, "no suma huesos: una vértebra de más cae hacia el cuello y se tacha")
def _(d):
    return P(RX, [BG("bg_rayosx")] + rx(420, 1250, 1350, d, todas=True)
             + [OB("vertebra_jirafa", 760, 700, 360, z=0.6, keys=cae(0.0, min(0.5, d * 0.35), 300, 700))] + tacha(760, 700, min(0.55, d * 0.4), 140),
             cam(1.0, 1.04, (600, 900)), "corte", hud=[cap(0.15, d - 0.05, "NO SUMA", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.3, "golpe", -18), (0.5, "zap", -18)])


@v.plano(45, "los estira: una vértebra corta se estira hasta hacerse larguísima")
def _(d):
    t = max(0.5, d * 0.6)
    return P(RX, [BG("bg_rayosx"), OB("vertebra_jirafa", 540, 1100, 1000, z=0.5, keys=[{"t": 0, "ex": 0.3}, {"t": t, "ex": 1.0, "ease": "elastico"}]),
                  flecha([[440, 1300], [100, 1300]], 0.1, t, CIAN, 10, z=0.6), flecha([[640, 1300], [980, 1300]], 0.1, t, CIAN, 10, z=0.6)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.03, d - 0.02, "LOS ESTIRA", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "subida", -18)])


@v.plano(47, "cada una de sus vértebras puede medir: la vértebra sola sobre una regla")
def _(d):
    return P(RX, [BG("bg_rayosx"), OB("vertebra_jirafa", 540, 1030, 1000, z=0.5, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 0, "ease": "suave"}]),
                  OB("regla_en", 540, 1300, 960, z=0.45, keys=aparece(0.1, 0.35))],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "UNA VÉRTEBRA", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(54, "más de veinticinco centímetros, más que tu mano entera: flecha de punta a punta, contador y una mano que llega y se queda corta")
def _(d):
    tm = max(0.9, v.w(58) - v.w(54))
    return P(RX, [BG("bg_rayosx"), OB("vertebra_jirafa", 540, 960, 1000, z=0.5), OB("regla_en", 540, 1150, 960, z=0.45, keys=[{"t": 0, "op": 1}, {"t": tm, "op": 1}, {"t": tm + 0.2, "op": 0}]),
                  flecha([[110, 1110], [970, 1110]], 0.05, max(0.5, tm * 0.5), ORO, 10, z=0.6), flecha([[970, 1110], [110, 1110]], 0.05, max(0.5, tm * 0.5), ORO, 10, z=0.6),
                  OB("brazo_liso", 300, 1300, 1100, z=0.55, keys=[{"t": 0, "x": -400}, {"t": tm, "x": -400}, {"t": tm + 0.45, "x": 300, "ease": "salida"}]),
                  flecha([[930, 1140], [930, 1360]], tm + 0.5, tm + 0.8, ROJO, 8, z=0.6)],
             cam(1.0, 1.06, (540, 1100)), "corte",
             hud=[contador(0.05, tm - 0.05, 0, 25, max(0.5, tm * 0.5), " CM", contar_prefijo="+", tam=130, color="#141414", capsula="#ffd23fe6", y=600),
                  cap(tm + 0.05, d - 0.05, "MÁS QUE TU MANO", "#141414", "#ff3df2e6", 96, y=600)],
             sfx=[(0.1, "trazo", -18), (tm, "whoosh", -18)])


@v.plano(63, "las tuyas, a su lado, son diminutas: la vértebra humana, minúscula, junto a la de la jirafa")
def _(d):
    return P(RX, [BG("bg_rayosx"), OB("vertebra_jirafa", 540, 1000, 1000, z=0.5), OB("vertebra_humana", 540, 1300, 1000, z=0.5, keys=aparece(0.15, 0.35)),
                  senala(540, 1300, 0.3, d - 0.05, 80, LIMA)],
             cam(1.0, 1.08, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "DIMINUTAS", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.3, "pop", -18)])


@v.plano(70, "siete piezas enormes: la jirafa a rayos X con las siete vértebras encendidas a la vez")
def _(d):
    return P(RX, [BG("bg_rayosx")] + rx(460, 1120, 1100, d, todas=True, keys=[{"t": 0, "escala": 0.95}, {"t": d, "escala": 1.03}]),
             cam(1.0, 1.05, (600, 900)), "corte", hud=[cap(0.1, d - 0.05, "7 PIEZAS", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "brillo", -16)])


@v.plano(73, "una detrás de otra: se encienden una a una siguiendo el cuello")
def _(d):
    paso = min(0.18, d * 0.12)
    a, b = jp(430, 1300, 1500, 668, 900), jp(430, 1300, 1500, 800, 300)
    return P(RX, [BG("bg_rayosx")] + rx(430, 1300, 1500, d, 0.0, paso) + [flecha([[a[0] + 90, a[1]], [b[0] + 90, b[1]]], 0.0, paso * 7, CIAN, 8, z=0.6)],
             cam(1.0, 1.06, jp(430, 1300, 1500, 730, 600)), "corte", sfx=[(i * paso, "tic", -26) for i in range(7)])


@v.plano(77, "y el cuello llega a casi dos metros: una cinta mide el cuello de la jirafa en la sabana")
def _(d):
    s = suelo_sab()
    return P(SAB, [BG("bg_sabana"), PZ("jirafa", 480, s + 40, 1300, z=0.48, pie=30), OB("cinta_altura", 920, 760, 70, z=0.55, keys=[{"t": 0, "ey": 0.0}, {"t": min(0.5, d * 0.4), "ey": 1.0, "ease": "salida"}])],
             cam(1.0, 1.04, (560, 900)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 1.8, max(0.5, d * 0.5), " M", decimales=1, contar_prefijo="≈", tam=120, color="#141414", capsula="#ffd23fe6", y=1180)], sfx=[(0.1, "trazo", -18)])


@v.plano(85, "solo el cuello pesa unos doscientos setenta kilos: las siete vértebras caen sobre una báscula")
def _(d):
    els = [BG("bg_rayosx"), OB("bascula", 540, 1150, 600, z=0.45, keys=[{"t": 0, "ey": 1.0}, {"t": 0.3, "ey": 0.96, "ease": "salida"}, {"t": 0.6, "ey": 1.0, "ease": "elastico"}])]
    for i, (x, y) in enumerate(((330, 1405), (750, 1405), (330, 1345), (750, 1345))):
        ti = 0.05 + i * min(0.1, d / 10)
        els.append(OB("vertebra_jirafa", x, y, 300, z=0.5 + i * 0.01, keys=cae(ti, ti + 0.35, 700, y)))
    return P(RX, els, cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 270, max(0.5, d * 0.5), " KG", tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.2, "golpe", -16), (0.4, "golpe", -18)])


@v.plano(93, "con él alcanza las hojas más altas de los árboles: la jirafa estira el cuello y come de la copa de la acacia")
def _(d):
    s = suelo_sab()
    return P(SAB, [BG("bg_sabana"), PZ("acacia", 820, s + 20, 1450, z=0.4),
                   PZ("jirafa_come", 380, s + 40, 1300, z=0.5, pie=30, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 1, "ease": "suave"}]),
                   senala(700, 600, 0.3, d - 0.05, 120, LIMA)],
             cam(1.0, 1.05, (560, 900)), "corte", hud=[cap(0.2, d - 0.05, "LAS MÁS ALTAS", "#141414", "#5dff8ae6", 100, y=1180)], sfx=[(0.3, "mordisco", -18)])


@v.plano(103, "donde casi nadie más llega: abajo, un elefante y una persona miran; arriba, la jirafa come")
def _(d):
    s = suelo_sab()
    return P(SAB, [BG("bg_sabana"), PZ("acacia", 820, s + 20, 1450, z=0.4), PZ("jirafa_come", 380, s + 40, 1300, z=0.5, pie=30),
                   PZ("elefante_a", 820, s + 60, 420, z=0.55, keys=[{"t": 0, "x": 900}, {"t": d, "x": 820}]),
                   flecha([[820, 1150], [820, 800]], 0.2, 0.6, ROJO, 8, z=0.6)] + tacha(820, 760, 0.6, 60),
             cam(1.0, 1.04, (560, 1000)), "corte", hud=[cap(0.15, d - 0.05, "CASI NADIE", "#141414", "#ffd23fe6", 110, y=560, x=540)], sfx=[(0.6, "zap", -18)])


@v.plano(108, "hay muy pocas excepciones a la regla del siete: tres siluetas a rayos X con un 7 cada una")
def _(d):
    return P(RX, [BG("bg_rayosx"), OB("cuello_rx_luz", 220, 1150, 420, z=0.45, keys=aparece(0.05, 0.3)),
                  OB("raton", 540, 1250, 300, z=0.45, keys=aparece(0.2, 0.3)), OB("jirafa_rx", 860, 1080, 480, z=0.45, keys=aparece(0.35, 0.3))]
             + [OB(f"jirafa_v{i}", 860, 1080, 480, z=0.46, keys=aparece(0.35, 0.3)) for i in range(1, 8)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "REGLA DEL 7", "#141414", "#2ff3ffe6", 110, y=600)],
             sfx=[(0.05, "pop", -18), (0.2, "pop", -18), (0.35, "pop", -18)])


@v.plano(117, "como algunos perezosos, que tienen más: un perezoso colgado de una rama gira la cabeza")
def _(d):
    return P(SELVA, [brillo(540, 600, 700, "#9ae07a", 0.35, 0.1)]
             + flip(["perezoso_a", "perezoso_b"], d, 2.5, base=lambda n: OB(n, 540, 900, 1100, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3, "ease": "suave"}])),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "PEREZOSO: MÁS", "#141414", "#ff3df2e6", 100, y=1180)], sfx=[(0.1, "pop", -18)])


@v.plano(123, "la jirafa, no: la jirafa mueve la cabeza en la sabana")
def _(d):
    s = suelo_sab()
    return P(SAB, [BG("bg_sabana"), PZ("jirafa", 520, s + 40, 1300, z=0.5, pie=30, keys=[{"t": 0, "rot": 0}, {"t": d * 0.3, "rot": -3}, {"t": d * 0.6, "rot": 3}, {"t": d, "rot": 0}])],
             cam(1.0, 1.05, (560, 900)), "corte", hud=[cap(0.1, d - 0.05, "JIRAFA: 7", "#141414", "#5dff8ae6", 120, y=1180)], sfx=[(0.1, "pop", -18)])


@v.plano(126, "siete huesos, como los tuyos: la cabeza humana y la jirafa a rayos X, las dos con sus siete vértebras encendidas")
def _(d):
    return P(RX, [BG("bg_rayosx"), OB("cuello_rx_luz", 280, 1200, 560, z=0.45, keys=[{"t": 0, "x": 240}, {"t": d, "x": 290}])]
             + rx(760, 1100, 700, d, todas=True, keys=[{"t": 0, "x": 800}, {"t": d, "x": 750}]),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "7 = 7", "#141414", "#2ff3ffe6", 140, y=600)], sfx=[(0.1, "ding", -18)])


@v.plano(131, "pero gigantes: la vértebra de la jirafa crece hasta llenar la pantalla")
def _(d):
    return P(RX, [BG("bg_rayosx"), OB("vertebra_jirafa", 540, 1080, 900, z=0.5, keys=[{"t": 0, "escala": 0.6}, {"t": min(0.5, d * 0.5), "escala": 1.2, "ease": "elastico"}])],
             cam(1.0, 1.08, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "GIGANTES", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "impacto", -16)], energia=0.8)


@v.plano(133, "¿lo sabías? (bucle): la jirafa a rayos X con las vértebras encendiéndose otra vez")
def _(d):
    return P(RX, [BG("bg_rayosx"), brillo(640, 800, 420, "#5ab8ff", 0.5, 0.3)] + rx(500, 1080, 950, d, 0.05, min(0.12, d * 0.08)),
             cam(1.0, 1.12, (620, 820)), "corte", sfx=[(0.1, "tic", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(83, "micro: los ojos de la jirafa desde arriba")(micro(SAB, lambda d: [BG("bg_sabana"), PZ("jirafa", 480, suelo_sab() + 40, 1300, z=0.48, pie=30)], None,
                                                              sfx="tic", foco=(700, 560)))
v.plano(22, "micro: el ratón de cerca")(micro(RX, lambda d: [BG("bg_rayosx"), brillo(540, 1150, 300, "#5ab8ff", 0.4, 0.3), OB("raton", 540, 1150, 700, z=0.5)], None, sfx="pop"))
v.plano(100, "micro: las hojas de la copa")(micro(SAB, lambda d: [BG("bg_sabana"), PZ("acacia", 820, suelo_sab() + 20, 1450, z=0.4), PZ("jirafa_come", 380, suelo_sab() + 40, 1300, z=0.5, pie=30)],
                                                  None, sfx="mordisco", foco=(700, 600)))
v.plano(121, "micro: la cara del perezoso")(micro(SELVA, lambda d: [brillo(540, 600, 700, "#9ae07a", 0.35, 0.1), OB("perezoso_a", 540, 700, 1100, z=0.5)], None, sfx="tic", foco=(560, 1030)))
v.plano(91, "micro: 270 kg")(micro(RX, lambda d: [BG("bg_rayosx"), OB("bascula", 540, 1200, 800, z=0.45)], "270 KG", sfx="golpe"))

golpes(v, n=7, deja=1.0, minimo=0.3, maximo=0.5)
partir(v, n=1)
v.construir("2026-12-10-banco-c-02-jirafa-siete-vertebras", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1211, "db": -13},
            claves=["Siete", "huesos", "jirafa", "cuello", "vértebras", "ratón", "mamíferos", "alto", "estira", "veinticinco", "centímetros", "mano",
                    "diminutas", "piezas", "dos", "metros", "doscientos", "setenta", "kilos", "hojas", "árboles", "excepciones", "perezosos", "gigantes"],
            ep_extra={"sfx_bajo_voz": True})
