"""03 · El bosque torcido de Polonia (Gryfino: ≈400 pinos en J, plantados hacia 1930; causa desconocida) — método denso, estilo del vídeo largo.
EXPERIMENTO del lote: gancho de negación («Estos pinos no están rotos.»).
Lote 2026-12-10-banco-j. Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210j as C  # noqa: E402
from comun_1210j import *  # noqa: E402,F401,F403
import ilus_1210j  # noqa: E402

SVG = ilus_1210j.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
TARDE = ["#e8b878", "#3a2a14"]
NOCHE = ["#060a18", "#0a1018"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
S = C.SUELO["bg_bosque"]


def pino(n, x, suelo, alto, z=0.5, keys=None, **k):
    """Pino posado en el suelo (pie del lienzo a 25 px del borde)."""
    return PZ(n, x, suelo, alto, z=z, keys=keys, **k)


def mece(d, amp=1.5, periodo=2.4):
    """Balanceo suave de un árbol (rotación alrededor del centro, pequeño)."""
    ks, t, s_ = [], 0.0, 1
    while t <= d + 0.01:
        ks.append({"t": round(t, 3), "rot": s_ * amp, "ease": "suave"})
        t += periodo / 2
        s_ = -s_
    return ks


def hojas(d, sem=1, n=5):
    """Acículas y hojitas que caen cruzando el plano (detalle de fondo)."""
    return polvo("#c89a5a", 18, (0, 300, 1080, 1500), sem, "nieve")


# ------------------------------------------------------------------ gancho
@v.plano(0, "gancho: un pino enorme con la base doblada en J entra desde abajo y se mece; la curva brilla")
def _(d):
    els = [BG("bg_bosque"), hojas(d, 3)]
    p = pino("pino_j", 640, 1480, 1500, z=0.5)
    y0 = p["y"]
    p["keys"] = [{"t": 0, "y": y0 + 220, "escala": 0.95, "rot": -3}, {"t": 0.4, "y": y0, "escala": 1.0, "rot": 1, "ease": "elastico"}] + mece(d, 1.2, 1.6)[1:] + [{"t": d, "y": y0 - 20, "escala": 1.04}]
    els += [brillo(470, 1330, 260, ORO, 0.55, 0.45, pulso=[0.3, 0.6]), p]
    return P(TARDE, els, cam(1.35, 1.22, (520, 1180)), vineta=0.5, sfx=[(0.0, "whoosh", -14), (0.35, "golpe", -18), (0.5, "rumor", -22)], energia=0.7)


@v.plano(5, "crecieron así, en forma de jota: una línea traza la J sobre el tronco")
def _(d):
    return P(TARDE, [BG("bg_bosque"), hojas(d, 4), pino("pino_j", 640, 1480, 1500, z=0.5, keys=mece(d, 0.8)),
                     flecha([[340, 1460], [350, 1330], [460, 1290], [600, 1270], [650, 1180], [660, 600]], 0.15, max(0.6, d * 0.7), CIAN, 10, z=0.6)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "FORMA DE J", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.15, "trazo", -16)])


@v.plano(11, "es el Bosque Torcido: tres pinos en J en fila, la luz de tarde entre ellos")
def _(d):
    return P(TARDE, [BG("bg_bosque"), hojas(d, 5),
                     pino("pino_j2", 220, S, 980, z=0.45, keys=mece(d, 0.8, 2.8)), pino("pino_j", 560, S + 30, 1100, z=0.5, keys=mece(d, 1.0, 2.2)),
                     pino("pino_j3", 900, S, 960, z=0.46, keys=mece(d, 0.8, 2.6))],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "BOSQUE TORCIDO", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.1, "rumor", -20)])


@v.plano(15, "cerca de Gryfino, en Polonia: el pinar desde lejos, la cámara se abre")
def _(d):
    els = [BG("bg_bosque_recto"), hojas(d, 6)]
    for i, x in enumerate((140, 330, 520, 720, 920)):
        els.append(pino(("pino_j", "pino_j2", "pino_j3")[i % 3], x, S - 40 + (i % 2) * 30, 700 + (i % 2) * 80, z=0.45 + i * 0.01, keys=mece(d, 0.6, 2 + i * 0.3)))
    return P(TARDE, els, cam(1.15, 1.0, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "GRYFINO", "#141414", "#ffd23fe6", 120, y=600), contexto(0.4, d - 0.05, "POLONIA")],
             sfx=[(0.1, "whoosh", -18)])


@v.plano(20, "unos cuatrocientos pinos: filas y filas de pinos en J y el número que corre")
def _(d):
    els = [BG("bg_bosque_recto")]
    for fila in range(3):
        for k in range(7):
            x = 80 + k * 155 + (fila % 2) * 70
            alto = 420 + fila * 180
            ti = 0.05 + (fila * 7 + k) * min(0.03, d / 40)
            els.append(pino(("pino_j", "pino_j2", "pino_j3")[(k + fila) % 3], x, 1300 + fila * 110, alto, z=0.4 + fila * 0.05,
                            keys=[{"t": 0, "op": 0}, {"t": ti, "op": 0}, {"t": ti + 0.1, "op": 1}]))
    return P(TARDE, els, cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 400, max(0.5, d * 0.5), " PINOS", tam=120, color="#141414", capsula="#5dff8ae6", y=600)],
             sfx=[(0.1, "pop", -22), (0.3, "pop", -22)])


@v.plano(23, "plantados hacia mil novecientos treinta: un pino joven brota y crece")
def _(d):
    G = C.SUELO["bg_granja"]
    return P(TARDE, [BG("bg_granja"), pino("pino_joven", 480, G + 40, 560, z=0.5, keys=[{"t": 0, "escala": 0.3, "op": 0.3}, {"t": min(0.6, d * 0.5), "escala": 1.0, "op": 1, "ease": "elastico"}]),
                     PZ("granjero_a", 800, G + 60, 600, z=0.48, keys=aparece(0.1, 0.3))],
             cam(1.0, 1.05, (600, 1150)), "corte",
             hud=[contador(0.05, d - 0.05, 1900, 1930, max(0.5, d * 0.45), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "subida", -20)])


@v.plano(28, "cada tronco sale del suelo: primer plano de la base, una flecha sube desde la tierra")
def _(d):
    return P(TARDE, [BG("bg_bosque"), OB("tronco_curva", 540, 1150, 1180, z=0.5, keys=[{"t": 0, "escala": 1.05}, {"t": d, "escala": 1.0}]),
                     flecha([[200, 1560], [210, 1250]], 0.1, 0.6, CIAN, 10, z=0.6)],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "DEL SUELO", "#141414", "#2ff3ffe6", 100, y=600)], sfx=[(0.1, "trazo", -18)])


@v.plano(33, "gira casi en ángulo recto: un ángulo de noventa grados se dibuja en la curva")
def _(d):
    return P(TARDE, [BG("bg_bosque"), OB("tronco_curva", 540, 1150, 1180, z=0.5),
                     flecha([[230, 1500], [230, 1100], [640, 1100]], 0.1, 0.6, ORO, 10, punta=False, z=0.6),
                     {"tipo": "forma", "forma": "rect", "ancho": 60, "alto": 60, "relleno": "#ffffff", "op_relleno": 0, "grosor": 6, "borde": ORO,
                      "x": 262, "y": 1132, "z": 0.6, "keys": [{"t": 0, "op": 0}, {"t": 0.6, "op": 0}, {"t": 0.75, "op": 1}]}],
             cam(1.0, 1.05, (500, 1150)), "corte", hud=[cap(0.05, d - 0.05, "90°", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.6, "ding", -18)])


@v.plano(38, "avanza de lado entre uno y tres metros: una cinta horizontal mide el tramo tumbado")
def _(d):
    return P(TARDE, [BG("bg_bosque"), pino("pino_j3", 600, 1480, 1500, z=0.5, keys=mece(d, 0.5)),
                     flecha([[390, 1240], [690, 1240]], 0.1, 0.6, CIAN, 8, z=0.6), flecha([[690, 1240], [390, 1240]], 0.3, 0.8, CIAN, 8, z=0.6)],
             cam(1.0, 1.05, (520, 1200)), "corte", hud=[cap(0.05, d - 0.05, "1–3 METROS", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "trazo", -18)])


@v.plano(46, "y luego sube recto: la cámara sube por el tronco hasta la copa")
def _(d):
    return P(TARDE, [BG("bg_bosque"), hojas(d, 7), pino("pino_j", 600, 1480, 1500, z=0.5, keys=mece(d, 0.6)),
                     flecha([[860, 1300], [860, 600]], 0.1, 0.7, LIMA, 10, z=0.6)],
             cam(1.05, 1.15, (560, 1250), (600, 800)), "corte", hud=[cap(0.05, d - 0.05, "SUBE RECTO", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(50, "casi todos se tuercen hacia el norte: la brújula, la aguja gira y se para en el norte")
def _(d):
    t = max(0.6, d * 0.55)
    return P(TARDE, [BG("bg_bosque"), OB("brujula", 540, 1100, 720, z=0.5, keys=aparece(0.0, 0.3)),
                     OB("aguja_brujula", 540, 1100, 720, z=0.55, keys=[{"t": 0, "rot": 160}, {"t": t, "rot": -8, "ease": "rebote"}, {"t": d, "rot": 0}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.05, d - 0.05, "NORTE", "#ffffff", "#ff3d3de6", 130, y=600)], sfx=[(t, "tic", -16)])


@v.plano(57, "y alrededor, los demás pinos son normales: dos pinos rectos a los lados del torcido")
def _(d):
    return P(TARDE, [BG("bg_bosque_recto"), hojas(d, 8), pino("pino_recto", 180, S, 1250, z=0.48, keys=mece(d, 0.5, 2.6)),
                     pino("pino_recto2", 900, S, 1300, z=0.48, keys=mece(d, 0.5, 3.0)), pino("pino_j", 560, S + 20, 1250, z=0.5, keys=mece(d, 0.8)),
                     senala(180, 1100, 0.3, d - 0.05, 110, LIMA), senala(900, 1100, 0.45, d - 0.05, 110, LIMA)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "LOS DEMÁS, RECTOS", "#141414", "#5dff8ae6", 90, y=600)], sfx=[(0.3, "ding", -20)])


@v.plano(64, "¿qué pasó aquí?: el bosque de noche, niebla y luna; un pino en J en primer plano")
def _(d):
    return P(NOCHE, [BG("bg_bosque_noche"), pino("pino_j2", 560, S, 1350, z=0.5, keys=mece(d, 0.6)),
                     brillo(560, 1300, 260, "#9fc4ff", 0.35, 0.55)],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "¿QUÉ PASÓ?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "rumor", -18)], energia=0.4)


@v.plano(67, "nadie lo sabe seguro: niebla, interrogantes que se encienden sobre los troncos")
def _(d):
    return P(NOCHE, [BG("bg_bosque_noche"), pino("pino_j", 360, S, 1100, z=0.48, keys=mece(d, 0.5)), pino("pino_j3", 820, S, 1000, z=0.47, keys=mece(d, 0.5, 2.8)),
                     senala(360, 1350, 0.2, d - 0.05, 130, MAG), senala(820, 1380, 0.4, d - 0.05, 130, MAG)],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.05, d - 0.05, "NADIE LO SABE", "#141414", "#ff3df2e6", 110, y=600)], sfx=[(0.2, "pop", -20)])


@v.plano(71, "¿mucha nieve sobre los árboles jóvenes?: un pino joven doblado por la nieve; caen copos")
def _(d):
    t = max(0.4, d * 0.35)
    return P(["#c8d8e8", "#3a4048"], [BG("bg_bosque_nieve"), polvo("#ffffff", 50, (0, 300, 1080, 1500), 11, "nieve"),
                                      pino("pino_joven", 540, S, 760, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                                      pino("pino_joven_nieve", 540, S, 760, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}])],
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.05, d - 0.05, "¿NIEVE?", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(t, "golpe", -20)])


@v.plano(77, "entonces se habrían doblado también los vecinos: a su lado, pinos rectos con nieve; cruz sobre la idea")
def _(d):
    return P(["#c8d8e8", "#3a4048"], [BG("bg_bosque_nieve"), polvo("#ffffff", 40, (0, 300, 1080, 1500), 12, "nieve"),
                                      pino("pino_joven_nieve", 540, S, 640, z=0.5), pino("pino_joven", 180, S, 640, z=0.49), pino("pino_joven", 900, S, 640, z=0.49),
                                      senala(180, 1250, 0.2, d - 0.05, 120, LIMA), senala(900, 1250, 0.35, d - 0.05, 120, LIMA)] + tacha(540, 1300, max(0.6, d * 0.6), 120),
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.05, d - 0.05, "¿Y LOS VECINOS?", "#141414", "#ffd23fe6", 100, y=600)],
             sfx=[(max(0.6, d * 0.6), "zap", -18)])


@v.plano(84, "la idea más aceptada: el campesino aparece junto a un pino joven")
def _(d):
    return P(TARDE, [BG("bg_bosque_recto"), pino("pino_joven", 360, S, 700, z=0.5), PZ("granjero_a", 700, S + 10, 820, z=0.52, keys=aparece(0.0, 0.3))],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "LA MÁS ACEPTADA", "#141414", "#5dff8ae6", 100, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(88, "alguien los dobló a propósito: el campesino tira de la cuerda y el pino joven se tumba")
def _(d):
    t = max(0.4, d * 0.4)
    gr = flip(["granjero_a", "granjero_b"], d, 2.5, base=lambda n: PZ(n, 720, S + 10, 820, z=0.52))
    return P(TARDE, [BG("bg_bosque_recto"), pino("pino_joven", 360, S, 700, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                     pino("pino_joven_doblado", 360, S, 700, z=0.5, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}])] + gr,
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "A PROPÓSITO", "#141414", "#ffd23fe6", 110, y=600)],
             sfx=[(0.2, "trazo", -18), (t, "golpe", -20)])


@v.plano(93, "cuando tenían entre siete y diez años: el pino joven tumbado, con un rótulo de edad")
def _(d):
    return P(TARDE, [BG("bg_bosque_recto"), hojas(d, 9), pino("pino_joven_doblado", 480, S, 820, z=0.5, keys=late(0.2, 2, 0.04, 0.4)),
                     senala(500, 1430, 0.25, d - 0.05, 130, ORO)],
             cam(1.0, 1.06, (540, 1250)), "corte", hud=[cap(0.05, d - 0.05, "7–10 AÑOS", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.2, "ding", -20)])


@v.plano(100, "así sacaría madera curva: la curva del tronco brilla, ya hecha madera")
def _(d):
    return P(TARDE, [BG("bg_bosque"), OB("tronco_curva", 540, 1150, 1180, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -2}]),
                     brillo(420, 1080, 300, ORO, 0.6, 0.55, pulso=[0.3, 0.5])],
             cam(1.0, 1.06, (480, 1100)), "corte", hud=[cap(0.05, d - 0.05, "MADERA CURVA", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "brillo", -18)])


@v.plano(104, "para barcos: las cuadernas curvas de un barco de madera")
def _(d):
    return P(TARDE, [BG("bg_bosque_recto"), PZ("barco_madera", 540, S - 60, 620, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": 0}, {"t": d, "rot": -2}])],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.0, d, "BARCOS", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(0.1, "golpe", -20)])


@v.plano(106, "o muebles: una silla de madera curvada")
def _(d):
    return P(TARDE, [BG("bg_estudio_1800"), PZ("silla_curva", 540, C.SUELO["bg_estudio_1800"] + 60, 800, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": 0}, {"t": d, "rot": 2}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "MUEBLES", "#141414", "#5dff8ae6", 130, y=600)], sfx=[(0.1, "golpe", -20)])


@v.plano(108, "quizá la guerra lo interrumpió: una granja vacía bajo un cielo oscuro, con humo")
def _(d):
    return P(NOCHE, [BG("bg_bosque_noche"), PZ("casa_vacia", 540, S + 20, 680, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                     polvo("#8a8a8a", 40, (100, 500, 1000, 1200), 13, "polvo"), brillo(540, 900, 400, "#ff8a5a", 0.25, 0.3, pulso=[0.3, 0.8])],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.05, d - 0.05, "LA GUERRA", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.1, "rumor", -16)], energia=0.5)


@v.plano(113, "y nadie volvió por ellos: la puerta abierta de la granja y la hierba que crece")
def _(d):
    return P(NOCHE, [BG("bg_bosque_noche"), PZ("casa_vacia", 540, S + 220, 1100, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                     brillo(560, 1200, 200, "#9fc4ff", 0.3, 0.55)],
             cam(1.0, 1.06, (560, 1200)), "corte", hud=[cap(0.05, d - 0.05, "NADIE VOLVIÓ", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "pop", -20)])


@v.plano(118, "hoy están sanos y miden unos quince metros: la regla junto al pino y el número que corre")
def _(d):
    return P(TARDE, [BG("bg_bosque"), hojas(d, 10), pino("pino_j", 600, S, 1180, z=0.5, keys=mece(d, 0.6)),
                     OB("cinta_altura", 160, 1000, 150, z=0.55, keys=[{"t": 0, "y": 1400, "op": 0}, {"t": 0.4, "y": 1000, "op": 1, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 15, max(0.6, d * 0.45), " METROS", tam=120, color="#141414", capsula="#5dff8ae6", y=600)],
             sfx=[(0.2, "subida", -20)])


@v.plano(126, "¿tú qué crees que pasó? (bucle): el pino en J enorme se mece como al principio")
def _(d):
    return P(TARDE, [BG("bg_bosque"), hojas(d, 3), brillo(470, 1330, 260, ORO, 0.55, 0.45, pulso=[0.3, 0.6]),
                     pino("pino_j", 640, 1480, 1500, z=0.5, keys=mece(d, 1.2, 1.6))],
             cam(1.0, 1.3, (540, 1150), (520, 1180)), "corte", hud=[cap(0.05, d - 0.05, "¿TÚ QUÉ CREES?", "#141414", "#ff3df2e6", 110, y=600)], sfx=[(0.1, "ding", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(9, "micro: la curva del tronco, de cerca")(micro(TARDE, lambda d: [BG("bg_bosque"), OB("tronco_curva", 540, 1150, 1300, z=0.5)], None, sfx="tic", foco=(420, 1120)))
v.plano(53, "micro: la punta roja de la aguja")(micro(TARDE, lambda d: [BG("bg_bosque"), OB("brujula", 540, 1100, 900, z=0.5), OB("aguja_brujula", 540, 1100, 900, z=0.55, keys=[{"t": 0, "rot": 6}, {"t": d, "rot": 0}])], None, sfx="tic", foco=(540, 900)))
v.plano(74, "micro: los copos sobre las ramas")(micro(["#c8d8e8", "#3a4048"], lambda d: [BG("bg_bosque_nieve"), polvo("#ffffff", 60, (0, 300, 1080, 1500), 14, "nieve"), pino("pino_joven_nieve", 540, S, 900, z=0.5)], None, sfx="brillo", foco=(640, 1150)))

golpes(v, n=6, deja=1.0, maximo=0.7)
partir(v, n=1)
v.construir("2026-12-10-banco-j-03-bosque-torcido", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1213, "db": -13},
            claves=["pinos", "rotos", "jota", "Bosque", "Torcido", "Gryfino", "Polonia", "cuatrocientos", "treinta", "tronco", "suelo", "ángulo",
                    "recto", "metros", "norte", "normales", "pasó", "sabe", "nieve", "vecinos", "aceptada", "propósito", "siete", "diez", "madera",
                    "barcos", "muebles", "guerra", "nadie", "sanos", "quince"],
            ep_extra={"sfx_bajo_voz": True})
