"""02 · Esta abeja está dando direcciones: el baile de las abejas — método denso, estilo del vídeo largo.
Lote 2026-12-07-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import math, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1207t as C  # noqa: E402
from comun_1207t import *  # noqa: E402,F401,F403
import ilus_1207t  # noqa: E402

SVG = ilus_1207t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
MIEL = ["#3a1e06", "#1a0c02"]
DIA = ["#3a8ae0", "#2a6a1a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SP = SUELO["bg_prado"]


def menea(x0, y0, ancho, d, ang=0.0, largo=0.0, t0=0.0, t1=None, amp=14, z=0.6, fps=14):
    """Abeja vista desde arriba que corre en línea recta meneando el cuerpo: alterna los fotogramas a/b, tiembla de lado
    y avanza `largo` px en la dirección `ang` (grados desde la vertical, + hacia la derecha) entre t0 y t1."""
    t1 = d if t1 is None else t1
    a = math.radians(ang)
    ux, uy = math.sin(a), -math.cos(a)
    px, py = math.cos(a), math.sin(a)
    ks, t, s = [], 0.0, 1
    while t <= d + 0.06:
        f = min(max((t - t0) / max(t1 - t0, 0.01), 0), 1)
        ks.append({"t": round(t, 3), "x": x0 + ux * largo * f + px * amp * s, "y": y0 + uy * largo * f + py * amp * s, "ease": "lineal"})
        t += 0.06
        s = -s
    ks.append({"t": 0, "rot": ang})
    return flip(["abeja_a", "abeja_b"], d, fps, base=lambda n: OB(n, x0, y0, ancho, z=z, keys=list(ks)))


def quieta(x, y, ancho, ang, d, z=0.5, sem=1):
    """Compañera que mira y se mueve un poco (giro lento y alas que alternan despacio)."""
    r = random.Random(sem)
    return flip(["abeja_a", "abeja_b"], d, 4 + r.uniform(0, 3), base=lambda n: OB(n, x, y, ancho, z=z, keys=[{"t": 0, "rot": ang}, {"t": d, "rot": ang + r.uniform(-15, 15), "ease": "suave"}]))


def vuela(p0, p1, ancho, d, t0=0.0, t1=None, z=0.6, espejo=False):
    t1 = d if t1 is None else t1
    k = [{"t": t0, "x": p0[0], "y": p0[1]}, {"t": t1, "x": p1[0], "y": p1[1], "ease": "suave"}]
    if espejo:
        k.append({"t": 0, "ex": -1})
    return flip(["abeja_vuela_a", "abeja_vuela_b"], d, 18, base=lambda n: OB(n, p0[0], p0[1], ancho, z=z, keys=list(k)))


def panal(*els):
    return [BG("bg_panal"), BANDA(), *els]


def prado(*els):
    return [BG("bg_prado"), BANDA(), *els]


def corro(d, n=6, cx=540, cy=1050, r=330, ancho=210, z=0.5):
    out = []
    for i in range(n):
        a = math.radians(i * 360 / n + 20)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a) * 1.1
        out += quieta(x, y, ancho, math.degrees(a) - 90 + 180 + 90, d, z, sem=i)
    return out


@v.plano(0, "gancho: una abeja enorme corre hacia arriba por el panal meneando el cuerpo")
def _(d):
    return P(MIEL, panal(*menea(540, 1300, 800, d, 0, 280, 0.0, d, amp=24)),
             cam(1.0, 1.05, (540, 1100)), vineta=0.45, sfx=[(0.0, "zap", -18), (0.1, "rumor", -20)])


@v.plano(4, "no está jugando: una nota musical de juego aparece y se tacha")
def _(d):
    return P(MIEL, panal(*menea(540, 1200, 460, d, 0, 120, amp=14), OB("nota_musical_a", 780, 820, 200, z=0.65, keys=aparece(0.05, 0.3))) + tacha(780, 820, min(0.45, d * 0.4), 110),
             cam(1.0, 1.05, (600, 1050)), "corte", hud=[cap(0.1, d - 0.05, "NO JUEGA", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.45, "zap", -16)])


@v.plano(7, "está dando una dirección: de la abeja sale una flecha recta")
def _(d):
    return P(MIEL, panal(*menea(540, 1350, 420, d, 0, 60, amp=12), flecha([[540, 1150], [540, 700]], 0.15, min(0.8, d * 0.6), CIAN, 14, z=0.65)),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "DIRECCIÓN", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.15, "zap", -18)])


@v.plano(11, "¿a quién?: tres abejas giran la cabeza hacia la bailarina")
def _(d):
    return P(MIEL, panal(*menea(540, 1100, 380, d, 0, 0, amp=10), *quieta(220, 800, 200, 135, d, sem=1), *quieta(860, 820, 200, -135, d, sem=2),
                         *quieta(260, 1420, 200, 45, d, sem=3)),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.05, d - 0.05, "¿A QUIÉN?", "#ffffff", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(13, "a sus compañeras: un corro de abejas alrededor de la que baila")
def _(d):
    return P(MIEL, panal(*corro(d), *menea(540, 1100, 360, d, 0, 0, amp=12, z=0.62)),
             cam(1.08, 1.0, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "COMPAÑERAS", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.2, "pop", -18)])


@v.plano(16, "cuando una abeja encuentra flores buenas: vuela sobre el prado y baja a una flor")
def _(d):
    return P(DIA, prado(PZ("flor_primavera", 700, SP + 40, 520, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}]),
                        PZ("flor_primavera", 280, SP + 120, 360, z=0.45), *vuela((80, 700), (640, 1000), 260, d, 0.0, min(1.0, d * 0.7))),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.5, d - 0.05, "FLORES", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "zumbido" if False else "whoosh", -18)])


@v.plano(22, "vuelve a la colmena: la abeja cruza el prado y entra por la piquera")
def _(d):
    return P(DIA, prado(PZ("colmena", 300, SP + 60, 700, z=0.5), PZ("flor_primavera", 900, SP + 120, 340, z=0.45),
                        *vuela((1000, 800), (330, 1280), 220, d, 0.0, max(0.6, d * 0.85), espejo=True)),
             cam(1.0, 1.05, (500, 1150)), "corte", hud=[cap(0.2, d - 0.05, "COLMENA", "#141414", "#ffffffe6", 110, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(27, "y baila sobre el panal: dentro, la abeja empieza a menearse entre las celdas")
def _(d):
    return P(MIEL, panal(*quieta(240, 820, 210, 120, d, sem=4), *quieta(850, 1450, 210, -60, d, sem=5), *menea(540, 1250, 420, d, 0, 200, amp=16)),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "BAILA", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.2, "rumor", -20)])


@v.plano(31, "que está en vertical: una flecha recorre el panal de abajo arriba")
def _(d):
    return P(MIEL, panal(*quieta(540, 1100, 300, 0, d, sem=6), flecha([[160, 1500], [160, 600]], 0.1, min(0.8, d * 0.6), LIMA, 14, z=0.6),
                         flecha([[920, 1500], [920, 600]], 0.2, min(0.9, d * 0.65), LIMA, 14, z=0.6)),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "VERTICAL", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.1, "trazo", -20)])


@v.plano(35, "corre en línea recta meneando el cuerpo: deja una estela recta detrás")
def _(d):
    return P(MIEL, panal(flecha([[540, 1500], [540, 760]], 0.0, d, CIAN, 10, disc=[26, 16], punta=False, z=0.55),
                         *menea(540, 1500, 360, d, 0, 740, 0.0, d, amp=18)),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "LÍNEA RECTA", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.1, "rumor", -18)])


def ocho(cx=540, cy=1100, h=560, rx=230, n=28):
    """Recorrido en ocho: recta central de abajo arriba y vuelta por la derecha y luego por la izquierda."""
    pts = [[cx, cy + h / 2], [cx, cy - h / 2]]
    for k in range(1, n + 1):
        a = math.pi * k / n
        pts.append([cx + rx * math.sin(a), cy - h / 2 * math.cos(a)])
    return pts


@v.plano(42, "da la vuelta y repite: la carrera dibuja un ocho y la abeja vuelve a empezar")
def _(d):
    pts = ocho()
    izq = [[1080 - x, y] for x, y in ocho()[2:]]
    return P(MIEL, panal(flecha(pts, 0.0, min(1.0, d * 0.5), ORO, 10, z=0.55), flecha(izq, min(1.0, d * 0.5), min(1.6, d * 0.8), MAG, 10, z=0.55),
                         *menea(540, 1380, 300, d, 0, 560, 0.0, min(0.9, d * 0.45), amp=10)),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "Y REPITE", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "trazo", -20)])


def angulo(cx, cy, r, a0, a1, t0, t1, color=ORO, z=0.62):
    """Arco de ángulo desde a0 hasta a1 (grados desde la vertical, + derecha)."""
    pts = [[cx + r * math.sin(math.radians(a0 + (a1 - a0) * k / 12)), cy - r * math.cos(math.radians(a0 + (a1 - a0) * k / 12))] for k in range(13)]
    return flecha(pts, t0, t1, color, 8, z=z)


@v.plano(47, "el ángulo de esa carrera dice hacia dónde ir: una línea vertical, la carrera inclinada y el arco entre las dos")
def _(d):
    a = 40
    return P(MIEL, panal(flecha([[540, 1450], [540, 750]], 0.0, 0.3, "#ffffffcc", 6, disc=[22, 14], punta=False, z=0.55),
                         flecha([[540, 1450], [540 + 700 * math.sin(math.radians(a)), 1450 - 700 * math.cos(math.radians(a))]], 0.2, 0.6, CIAN, 10, z=0.56),
                         angulo(540, 1450, 300, 0, a, 0.6, 1.0), *menea(540 + 450 * math.sin(math.radians(a)), 1450 - 450 * math.cos(math.radians(a)), 260, d, a, 0, amp=8)),
             cam(1.0, 1.05, (600, 1150)), "corte", hud=[cap(0.5, d - 0.05, "ÁNGULO", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.6, "trazo", -18)])


@v.plano(56, "si va recta hacia arriba: la abeja corre derecha hacia el borde de arriba")
def _(d):
    return P(MIEL, panal(flecha([[540, 1500], [540, 700]], 0.0, 0.5, LIMA, 12, z=0.55), *menea(540, 1400, 340, d, 0, 500, amp=16)),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "ARRIBA", "#141414", "#5dff8ae6", 130, y=560)], sfx=[(0.1, "rumor", -18)])


@v.plano(61, "las flores están en la dirección del Sol: desde la colmena, una flecha va hacia el Sol y las flores están debajo")
def _(d):
    t = min(0.9, d * 0.5)
    return P(DIA, prado(*sol(540, 560, 90, z=0.3), PZ("colmena", 540, SP + 300, 460, z=0.5),
                        flecha([[540, 1200], [540, 760]], 0.1, t, ORO, 12, z=0.55),
                        PZ("flor_primavera", 540, 1150, 220, z=0.48, keys=aparece(t, 0.35))),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(t, d - 0.05, "= SOL", "#141414", "#ffd23fe6", 130, y=1110)], sfx=[(t, "ding", -16)])


@v.plano(69, "si se tuerce setenta y cinco grados a la derecha: la carrera se inclina y el ángulo cuenta hasta 75")
def _(d):
    a = 75
    return P(MIEL, panal(flecha([[300, 1300], [300, 600]], 0.0, 0.3, "#ffffffcc", 6, disc=[22, 14], punta=False, z=0.55),
                         flecha([[300, 1300], [300 + 700 * math.sin(math.radians(a)), 1300 - 700 * math.cos(math.radians(a))]], 0.2, 0.6, MAG, 10, z=0.56),
                         angulo(300, 1300, 260, 0, a, 0.4, max(0.8, d * 0.6), ORO), *menea(300 + 380 * math.sin(math.radians(a)), 1300 - 380 * math.cos(math.radians(a)), 260, d, a, 120, amp=8)),
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 75, max(0.6, d * 0.55), "°", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.4, "trazo", -18)])


@v.plano(79, "están setenta y cinco grados a la derecha del Sol: en el prado, una flecha al Sol y otra a 75 grados hasta las flores")
def _(d):
    a = 75
    cx, cy = 260, 1300
    fl = (cx + 650 * math.sin(math.radians(a)), cy - 650 * math.cos(math.radians(a)))
    return P(DIA, prado(*sol(200, 760, 80, z=0.3), PZ("colmena", cx, cy + 260, 300, z=0.5),
                        flecha([[cx, cy], [cx, 860]], 0.0, 0.4, ORO, 10, z=0.55), angulo(cx, cy, 220, 0, a, 0.4, 0.9, MAG),
                        flecha([[cx, cy], [fl[0] - 60, fl[1] + 10]], 0.5, 1.0, MAG, 12, z=0.56),
                        OB("flor_primavera", fl[0], fl[1] - 60, 200, z=0.5, keys=aparece(1.0, 0.35))),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "75° DEL SOL", "#141414", "#ff3df2e6", 110, y=500)], sfx=[(0.5, "trazo", -18), (1.0, "pop", -16)])


@v.plano(89, "¿y lo lejos que están?: las flores se alejan por el prado y aparece una interrogación")
def _(d):
    return P(DIA, prado(PZ("colmena", 200, SP + 200, 360, z=0.5), OB("flor_primavera", 860, 1150, 200, z=0.45, keys=[{"t": 0, "escala": 1.4, "x": 760}, {"t": d, "escala": 0.8, "x": 900, "ease": "suave"}]),
                        flecha([[300, 1300], [800, 1200]], 0.1, min(0.8, d * 0.6), "#ffffffcc", 8, disc=[24, 16], z=0.55)),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¿LEJOS?", "#ffffff", "#ff3df2e6", 130, y=600)], sfx=[(0.1, "senal", -18)])


@v.plano(94, "eso va en el tiempo que se menea: la abeja se menea y un cronómetro corre a su lado")
def _(d):
    return P(MIEL, panal(*menea(380, 1250, 340, d, 0, 0, amp=18), OB("cronometro", 800, 900, 320, z=0.62, keys=aparece(0.1, 0.3)),
                         {"tipo": "forma", "forma": "poligono", "puntos": [[-4, 0], [0, -110], [4, 0], [0, 14]], "relleno": "#d62f22", "x": 800, "y": 912, "z": 0.63,
                          "keys": [{"t": 0.3, "rot": 0, "ease": "lineal"}, {"t": d, "rot": 360 * (d - 0.3) / 2}]}),
             cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.2, d - 0.05, "TIEMPO", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.2, "tictac", -20, {"dur": 1.5})])


@v.plano(102, "más o menos un segundo por cada kilómetro: por el prado, marcas de 1, 2 y 3 km que se encienden")
def _(d):
    els = [PZ("colmena", 140, SP + 160, 300, z=0.5), flecha([[240, 1250], [1000, 1250]], 0.0, min(1.2, d * 0.7), CIAN, 10, z=0.55)]
    hud = [cap(0.1, d - 0.05, "1 s ≈ 1 KM", "#141414", "#2ff3ffe6", 120, y=600)]
    for i, x in enumerate((440, 640, 840)):
        t = 0.3 + i * 0.3
        els.append({"tipo": "forma", "forma": "circulo", "radio": 26, "relleno": ORO, "x": x, "y": 1250, "z": 0.6, "keys": aparece(t, 0.3)})
        hud.append({**rotulo(t, d - 0.05, f"{i + 1} km", tam=56, color="#ffffff", capsula="#141414cc", x=x, y=1170), "sin_pop": True})
    return P(DIA, prado(*els), cam(1.0, 1.04, (540, 1150)), "corte", hud=hud, sfx=[(0.3, "pop", -18), (0.6, "pop", -18), (0.9, "pop", -18)])


@v.plano(110, "como el Sol se mueve: el Sol cruza el cielo de un lado a otro sobre el prado")
def _(d):
    els = sol(200, 700, 90, z=0.3)
    for e in els:
        e["keys"] = [{"t": 0, "x": 200, "y": 760}, {"t": d, "x": 880, "y": 620, "ease": "suave"}]
    return P(DIA, prado(*els, flecha([[220, 560], [540, 480], [860, 540]], 0.1, min(1.0, d * 0.7), ORO, 8, disc=[22, 14], z=0.35),
                        PZ("colmena", 540, SP + 200, 360, z=0.5)),
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "EL SOL SE MUEVE", "#141414", "#ffd23fe6", 100, y=1150)], sfx=[(0.1, "brillo", -18)])


@v.plano(115, "la abeja corrige el ángulo a lo largo del día: la carrera gira despacio de un ángulo a otro")
def _(d):
    k = [{"t": 0, "rot": 15}, {"t": d, "rot": 50, "ease": "suave"}]
    return P(MIEL, panal(flecha([[540, 1450], [540, 750]], 0.0, 0.3, "#ffffffcc", 6, disc=[22, 14], punta=False, z=0.55),
                         {**OB("abeja_a", 540, 1100, 320, z=0.6), "keys": [{"t": 0, "rot": 15, "x": 540 + 300 * math.sin(math.radians(15)), "y": 1450 - 300 * math.cos(math.radians(15))},
                                                                         {"t": d, "rot": 50, "x": 540 + 300 * math.sin(math.radians(50)), "y": 1450 - 300 * math.cos(math.radians(50)), "ease": "suave"}]},
                         angulo(540, 1450, 200, 0, 15, 0.0, 0.2, MAG)),
             cam(1.0, 1.05, (600, 1150)), "corte", hud=[cap(0.3, d - 0.05, "CORRIGE", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.2, "trazo", -20)])


@v.plano(125, "Karl von Frisch descifró este baile: un científico mayor (dibujo inventado) mira con una lupa")
def _(d):
    return P(["#2a2a3a", "#0a0a14"], [BG("bg_estudio_1800"), OB("cient_cara", 540, 1250, 1000, z=0.5, keys=[{"t": 0, "escala": 1.05}, {"t": d, "escala": 1.0, "ease": "suave"}]),
                                      OB("lupa", 820, 1250, 380, z=0.6, keys=[{"t": 0, "x": 900, "rot": -10}, {"t": d, "x": 800, "rot": 5, "ease": "suave"}]),
                                      *quieta(780, 1220, 110, 30, d, z=0.58, sem=8)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "KARL VON FRISCH", "#141414", "#ffffffe6", 90, y=600)], sfx=[(0.3, "pop", -18)])


@v.plano(132, "y ganó el Premio Nobel en mil novecientos setenta y tres: una medalla dorada baja y brilla")
def _(d):
    return P(["#2a2a3a", "#0a0a14"], [BG("bg_estudio_1800"), OB("cient_sonrie", 320, 1300, 700, z=0.45),
                                      OB("medalla_oro", 760, 1000, 380, z=0.6, keys=cae(0.0, min(0.6, d * 0.4), 600, 1000)), brillo(760, 1080, 200, ORO, 0.6, 0.55, pulso=[0.2, 0.8])],
             cam(1.0, 1.05, (560, 1100)), "corte",
             hud=[contador(0.2, d - 0.05, 1900, 1973, max(0.6, d * 0.5), "", miles=False, tam=150, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.3, "ding", -14)])


@v.plano(142, "un mapa entero en unos pasos de baile: un mapa se despliega bajo la abeja que baila")
def _(d):
    return P(MIEL, panal(OB("mapa_plegado", 540, 1100, 900, z=0.45, keys=[{"t": 0, "ex": 0.05}, {"t": min(0.6, d * 0.4), "ex": 1.0, "ease": "salida"}, {"t": 0, "rot": -6}]),
                         *menea(540, 1250, 300, d, 0, 220, amp=12, z=0.6)),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.4, d - 0.05, "UN MAPA", "#141414", "#5dff8ae6", 130, y=560)], sfx=[(0.1, "roce", -18)])


@v.plano(150, "¿lo sabías? (bucle): la abeja enorme vuelve a correr meneándose como al principio")
def _(d):
    return P(MIEL, panal(*menea(540, 1500, 600, d, 0, 300, amp=22)),
             cam(1.0, 1.08, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "¿LO SABÍAS?", "#141414", "#ff3df2e6", 110, y=560)], sfx=[(0.1, "rumor", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(20, "micro: la flor buena")(micro(DIA, lambda d: prado(PZ("flor_primavera", 540, SP + 40, 900)), None, sfx="brillo", foco=(540, 900)))
v.plano(100, "micro: el meneo de cerca")(micro(MIEL, lambda d: panal(*menea(540, 1100, 900, d, 0, 0, amp=30)), None, sfx="zap", foco=(540, 1200)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v)
v.construir("2026-12-07-tarde-02-baile-abejas", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1702, "db": -13},
            claves=["bailar", "abeja", "jugando", "dirección", "compañeras", "flores", "colmena", "panal", "vertical", "recta", "meneando",
                    "vuelta", "repite", "ángulo", "arriba", "Sol", "setenta", "cinco", "grados", "derecha", "lejos", "tiempo", "segundo",
                    "kilómetro", "corrige", "Frisch", "Nobel", "mapa", "baile"],
            ep_extra={"sfx_bajo_voz": True})
