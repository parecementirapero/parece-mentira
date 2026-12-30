"""02 · Por qué se te duerme el pie — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-c (banco de vídeos).
Experimento del lote: gancho de orden («Cruza las piernas.»).
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import math, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209c as C  # noqa: E402
from comun_1209c import *  # noqa: E402,F401,F403
import ilus_1209c as IL  # noqa: E402

SVG = IL.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
SAL = ["#c89a70", "#e8c49a"]
OSC2 = ["#0b0f24", "#1b1340"]
ROJ = ["#7a0a18", "#2a0208"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SS = SUELO["bg_salon"]

# ------------------------------------------------------------------ geometría de la persona sentada (lienzo 900×1000 de `ilus_1209c.sentado`)
_, _, _SU, _PV, _KN, _AN, _ = IL._geo_sentado(True)
_UP = (math.sin(math.radians(176)), math.cos(math.radians(176)))
_HH = (_PV[0] - _UP[1] * -0.26 * IL.U, _PV[1] + _UP[0] * -0.26 * IL.U)   # cadera de delante
_R2 = int(2 * 3.4 * IL.U)                                               # lienzo de `pierna_cruza`


def en_sentado(x, alto, p):
    """Punto del lienzo de la persona sentada → pantalla (pieza puesta con PZ en el suelo del salón)."""
    s = alto / 1000
    yc = SS - alto / 2 + 25 / 1000 * alto
    return (x + (p[0] - 450) * s, yc + (p[1] - 500) * s)


def sentado(nombre, x, alto, z=0.5, keys=None):
    return PZ(nombre, x, SS, alto, z=z, keys=keys or [])


def cruza(x, alto, rots, z=0.52):
    """Persona sin la pierna de delante + la pierna, que gira sobre la cadera. rots = [(t, grados)] (0 = cruzada; + = baja)."""
    s = alto / 1000
    hx, hy = en_sentado(x, alto, _HH)
    return [sentado("sentado_sin_pierna", x, alto, z=z - 0.02),
            OB("pierna_cruza", hx, hy, _R2 * s, z=z, keys=[{"t": t, "rot": a, "ease": "suave"} for t, a in rots])]


def pie(x, alto):
    return en_sentado(x, alto, (_AN[0] + 40, _AN[1] + 10))


def rodilla(x, alto):
    return en_sentado(x, alto, (_KN[0] - 10, _KN[1] + 30))


def salon(*els):
    return [BG("bg_salon"), BANDA(), *els]


def zzz(x, y, t0=0.0, ancho=260):
    return OB("zzz", x, y, ancho, z=0.8, keys=aparece(t0, 0.4) + [{"t": t0 + 0.4, "y": y}, {"t": t0 + 3, "y": y - 80, "ease": "suave"}])


def chispas(x, y, r=160, n=26, color=ORO, sem=1):
    return {**polvo(color, n, (x - r, y - r, x + r, y + r), sem, "chispas"), "z": 0.85}


# ------------------------------------------------------------------ la pierna en rayos X (lienzo 700×1500), nervio y mensajes
PX, PY, PA = 540, 1000, 1000


def en_pierna(p):
    s = PA / 1500
    return (PX + (p[0] - 350) * s, PY + (p[1] - 750) * s)


def pierna_rx(nervio="pierna_nervio", vaso=True, keys_nervio=None):
    s = PA / 1500
    els = [OB("pierna_rx", PX, PY, 700 * s, z=0.4)]
    if vaso:
        els.append(OB("pierna_vaso", PX, PY, 700 * s, z=0.42))
    if nervio:
        els.append(OB(nervio, PX, PY, 700 * s, z=0.44, keys=keys_nervio or []))
    return els


def _punto(pts, f):
    largos = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    obj = f * sum(largos)
    for i, l in enumerate(largos):
        if obj <= l or i == len(largos) - 1:
            u = min(1, obj / l) if l else 0
            return (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u)
        obj -= l


def pulso(t0, dur, color=CIAN, sube=True, hasta=1.0, r=42, z=0.6):
    """Mensaje: una bolita de luz que recorre el nervio (del pie al muslo si `sube`) y se apaga al llegar a `hasta`."""
    pts = [en_pierna(p) for p in IL.NERVIO_PTS]
    if sube:
        pts = pts[::-1]
    n = 12
    ks = [{"t": 0, "op": 0}, {"t": round(max(0, t0 - 0.01), 3), "op": 0}]
    for i in range(n + 1):
        f = hasta * i / n
        x, y = _punto(pts, f)
        ks.append({"t": round(t0 + dur * i / n, 3), "x": x, "y": y, "op": 1, "ease": "lineal"})
    ks.append({"t": round(t0 + dur + 0.12, 3), "op": 0})
    x0, y0 = _punto(pts, 0)
    return [brillo(x0, y0, r * 2.2, color, 0.7, z, keys=ks),
            {"tipo": "forma", "forma": "circulo", "radio": r * 0.45, "relleno": "#ffffff", "x": x0, "y": y0, "z": z + 0.01, "keys": [dict(k) for k in ks]}]


def cerebro_arriba(t_on=None):
    els = [OB("cerebro", 830, 560, 300, z=0.5)]
    if t_on is not None:
        els.append(brillo(830, 560, 220, CIAN, 0.6, 0.49, keys=[{"t": 0, "op": 0}, {"t": t_on, "op": 0}, {"t": t_on + 0.15, "op": 1}]))
    return els


def oscuro(*els):
    return [BG("bg_cerebro"), *els]


# ================================================================== planos
@v.plano(0, "gancho: primer plano de las piernas; la de delante sube y se cruza sobre la otra")
def _(d):
    x, alto = 360, 1500
    t = min(0.55, d * 0.4)
    k = rodilla(x, alto)
    return P(SAL, salon(*cruza(x, alto, [(0, 42), (t, -3), (t + 0.2, 0), (d, 1)])),
             cam(1.3, 1.55, (k[0] + 80, k[1] + 140)), vineta=0.4, sfx=[(0.0, "whoosh", -16), (t, "golpe", -14)])


@v.plano(3, "quédate así: la persona sentada en el salón con las piernas cruzadas, el reloj de arena corre")
def _(d):
    return P(SAL, salon(sentado("sentado_cruzado", 440, 1000), OB("reloj_arena_a", 860, 1180, 150, z=0.55, keys=aparece(0.1, 0.3) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": 180, "ease": "suave"}])),
             cam(1.0, 1.05, (520, 1050)), "corte", sfx=[(0.1, "pop", -20)])


@v.plano(7, "el pie se te duerme: primer plano del pie que cuelga y unas zetas que suben")
def _(d):
    x, alto = 360, 1500
    p = pie(x, alto)
    return P(SAL, salon(*cruza(x, alto, [(0, 0), (d, 0)]), zzz(p[0] + 150, p[1] - 220, 0.1)),
             cam(1.1, 1.2, (p[0], p[1] - 100)), "corte", sfx=[(0.1, "brillo", -20)])


@v.plano(11, "¿por qué?: la cara de la persona, extrañada")
def _(d):
    return P(SAL, salon(sentado("sentado_molesto", 440, 1300)), cam(1.6, 1.7, en_sentado(440, 1300, (360, 300))), "corte",
             hud=[{**amarillo(0.0, d - 0.02, "¿POR QUÉ?", y=1180, color="#ffffff"), "capsula": "#c0392be6"}], sfx=[(0.05, "pop", -18)])


@v.plano(13, "por la pierna bajan nervios: la pierna en rayos X y el nervio amarillo que se enciende de arriba abajo")
def _(d):
    t = 0.25
    kn = [{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.5, "op": 1}]
    return P(OSC2, oscuro(*pierna_rx("pierna_nervio_on", vaso=False, keys_nervio=kn)), cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[amarillo(0.3, d - 0.05, "NERVIOS", y=1180, color=ORO, x=820)], sfx=[(t, "subida", -18)])


@v.plano(20, "llevan mensajes entre el pie y el cerebro: bolitas de luz suben por el nervio hasta el cerebro")
def _(d):
    a, b = en_pierna(IL.NERVIO_PTS[0]), (700, 560)
    els = oscuro(*pierna_rx("pierna_nervio_on", vaso=False), *cerebro_arriba(0.9), flecha([[a[0], a[1] - 10], [b[0], b[1]]], 0.5, 0.9, CIAN, 8, disc=[18, 14], punta=False))
    for i in range(3):
        els += pulso(0.05 + i * 0.45, 0.8, CIAN)
    return P(OSC2, els, cam(1.0, 1.04, (600, 950)), "corte", sfx=[(0.05, "senal", -20), (0.9, "ding", -20)])


@v.plano(28, "al cruzarlas, una pierna aprieta a la otra: primer plano de las rodillas, flechas que empujan")
def _(d):
    x, alto = 360, 1500
    k = rodilla(x, alto)
    return P(SAL, salon(*cruza(x, alto, [(0, 0), (d, 0)]),
                        flecha([[k[0] + 20, k[1] - 260], [k[0] + 20, k[1] - 60]], 0.1, 0.4, ROJO, 18),
                        senala(k[0] + 10, k[1] + 20, 0.4, d - 0.05, 120, ROJO)),
             cam(1.0, 1.08, (k[0], k[1])), "corte", hud=[cap(0.3, d - 0.05, "PRESIÓN", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.4, "golpe", -16)])


@v.plano(37, "y aplasta uno de esos cables: el nervio cortado se aplasta como un tubo")
def _(d):
    t = min(0.5, d * 0.35)
    return P(OSC2, oscuro(OB("seccion_nervio", 540, 1000, 600, z=0.5, keys=[{"t": 0, "ex": 1, "ey": 1}, {"t": t, "ex": 1.22, "ey": 0.55, "ease": "golpe"}, {"t": d, "ex": 1.24, "ey": 0.52}]),
                          flecha([[540, 520], [540, 740]], 0.0, t, ROJO, 18), flecha([[540, 1480], [540, 1260]], 0.0, t, ROJO, 18)),
             cam(1.0, 1.05, (540, 1000)), "corte", sfx=[(t, "golpe", -12)])


@v.plano(42, "la presión también estrecha los vasos: en el corte del nervio se marcan los vasitos rojos, que se achatan")
def _(d):
    t = 0.6
    return P(OSC2, oscuro(OB("seccion_nervio", 540, 1000, 600, z=0.5, keys=[{"t": 0, "ex": 1.24, "ey": 0.52}, {"t": d, "ex": 1.28, "ey": 0.48}]),
                          senala(540 - 200 * 1.24, 1000 + 70 * 0.52, 0.2, d - 0.05, 70, ROJO), senala(540 + 210 * 1.24, 1000 - 180 * 0.52, 0.35, d - 0.05, 60, ROJO),
                          senala(540 + 70 * 1.24, 1000 + 250 * 0.52, 0.5, d - 0.05, 55, ROJO)),
             cam(1.0, 1.08, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "VASOS", "#ffffff", "#ff3d3de6", 130, y=600)], sfx=[(0.2, "tic", -18), (0.35, "tic", -18), (0.5, "tic", -18)])


@v.plano(47, "que le llevan sangre al nervio: dentro del vaso, los glóbulos van cada vez más despacio y el túnel se cierra")
def _(d):
    els = [BG("bg_sangre")]
    r = random.Random(3)
    for i in range(7):
        y = r.uniform(750, 1350)
        a = r.uniform(170, 280)
        x0 = r.uniform(-200, 900)
        els.append(OB("globulo_rojo", x0, y, a, z=0.4 + a / 2000, keys=[{"t": 0, "x": x0}, {"t": d, "x": x0 + 120, "ease": "salida"}]))
    els.append({"tipo": "forma", "forma": "rect", "ancho": 1300, "alto": 2200, "relleno": "#1a0206", "x": 540, "y": 960, "z": 0.85, "keys": [{"t": 0, "op": 0}, {"t": d, "op": 0.5, "ease": "suave"}]})
    return P(ROJ, els, cam(1.0, 1.04, (540, 1000)), "corte", sfx=[(0.0, "agua", -20)])


@v.plano(54, "con poca sangre, el nervio falla: el nervio parpadea y se apaga")
def _(d):
    kn = [{"t": 0, "op": 1}, {"t": 0.2, "op": 0.2}, {"t": 0.3, "op": 1}, {"t": 0.45, "op": 0.1}, {"t": 0.55, "op": 0.8}, {"t": 0.8, "op": 0.0}]
    return P(OSC2, oscuro(*pierna_rx("pierna_nervio_on", keys_nervio=kn), *pierna_rx("pierna_nervio", vaso=False)[1:]),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[amarillo(0.5, d - 0.05, "FALLA", y=1180, color=ROJO, x=820)], sfx=[(0.2, "zap", -20), (0.45, "zap", -20)])


@v.plano(60, "los mensajes se cortan: las bolitas de luz suben y se paran en la rodilla, donde se tacha")
def _(d):
    k = en_pierna((215, 720))
    els = oscuro(*pierna_rx(), *cerebro_arriba())
    for i in range(3):
        els += pulso(0.0 + i * 0.3, 0.6, CIAN, hasta=0.45)
    els += tacha(k[0], k[1], 0.5, 90)
    return P(OSC2, els, cam(1.0, 1.06, (540, 950)), "corte", sfx=[(0.5, "zap", -14)])


@v.plano(64, "y el pie casi no siente: el pie que cuelga, quieto, con zetas")
def _(d):
    x, alto = 360, 1500
    p = pie(x, alto)
    return P(SAL, salon(*cruza(x, alto, [(0, 0), (d, 0)]), zzz(p[0] + 150, p[1] - 220, 0.05, 300),
                        {"tipo": "forma", "forma": "elipse", "ancho": 300, "alto": 220, "relleno": "#7ad0ff", "op_relleno": 0.0, "grosor": 10, "borde": "#7ad0ff",
                         "x": p[0], "y": p[1], "z": 0.7, "keys": [{"t": 0, "op": 0}, {"t": 0.3, "op": 0.8}]}),
             cam(1.25, 1.35, (p[0], p[1] - 80)), "corte", sfx=[(0.05, "brillo", -22)])


@v.plano(70, "intentas moverlo y apenas responde: la pierna tiembla un poquito y la cara se queja")
def _(d):
    x, alto = 360, 1500
    k = rodilla(x, alto)
    rots = [(0, 0)]
    t = 0.1
    while t < d:
        rots.append((round(t, 2), 2.5 if len(rots) % 2 else -0.5))
        t += 0.22
    return P(SAL, salon(*cruza(x, alto, rots)), cam(1.0, 1.05, (k[0] + 40, k[1] + 60)), "corte",
             hud=[cap(0.2, d - 0.05, "NO RESPONDE", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "tic", -20), (0.32, "tic", -20)])


@v.plano(75, "¿y el hormigueo?: chispas alrededor del pie")
def _(d):
    x, alto = 360, 1500
    p = pie(x, alto)
    return P(SAL, salon(*cruza(x, alto, [(0, 0), (d, 0)]), chispas(p[0], p[1], 180, 30, ORO, 5)),
             cam(1.2, 1.3, (p[0], p[1] - 60)), "corte", hud=[{**amarillo(0.05, d - 0.05, "¿HORMIGUEO?", y=1180, color="#ffffff"), "capsula": "#c0392be6"}], sfx=[(0.05, "brillo", -18)])


@v.plano(78, "llega cuando sueltas: la pierna se descruza y la persona apoya los dos pies")
def _(d):
    x, alto = 360, 1500
    k = rodilla(x, alto)
    t = min(0.4, d * 0.4)
    els = cruza(x, alto, [(0, 0), (t, 22)])
    for e in els:
        e["keys"] = e.get("keys", []) + [{"t": t, "op": 1}, {"t": t + 0.15, "op": 0}]
    els.append(sentado("sentado_recto", x, alto, z=0.53, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.15, "op": 1}]))
    return P(SAL, salon(*els), cam(1.0, 1.05, (k[0] + 60, k[1] + 120)), "corte", sfx=[(0.0, "whoosh", -18), (t + 0.1, "golpe", -18)])


@v.plano(81, "vuelve la sangre: los glóbulos vuelven a correr por el túnel, deprisa, hacia la cámara")
def _(d):
    els = [BG("bg_sangre")]
    r = random.Random(13)
    for i in range(9):
        x, y = 540 + r.uniform(-120, 120), 1000 + r.uniform(-120, 120)
        tx, ty = 540 + (x - 540) * 6, 1000 + (y - 1000) * 6
        t0 = r.uniform(-0.3, d * 0.5)
        els.append(OB("globulo_rojo", x, y, 360, z=0.4 + i * 0.01,
                      keys=[{"t": 0, "x": x, "y": y, "escala": 0.1, "op": 0}, {"t": max(0, t0), "x": x, "y": y, "escala": 0.1, "op": 1},
                            {"t": max(0, t0) + 0.8, "x": tx, "y": ty, "escala": 1.6, "op": 1, "ease": "entrada"}]))
    return P(ROJ, els, cam(1.0, 1.12, (540, 1000)), "corte", sfx=[(0.0, "whoosh", -16), (0.2, "agua", -18)])


@v.plano(84, "el nervio se despierta: el nervio amarillo se enciende de golpe")
def _(d):
    kn = [{"t": 0, "op": 0}, {"t": 0.15, "op": 1}] + late(0.2, 2, 0.05)
    return P(OSC2, oscuro(*pierna_rx("pierna_nervio_on", keys_nervio=kn), brillo(PX - 40, PY - 100, 420, ORO, 0.35, 0.3, pulso=[0.15, 0.5])),
             cam(1.05, 1.0, (540, 1000)), "corte", hud=[amarillo(0.2, d - 0.05, "¡DESPIERTA!", y=1180, color=ORO, x=780)], sfx=[(0.15, "zap", -14)])


@v.plano(88, "y dispara señales todas a la vez: muchas bolitas de luz suben a la vez por el nervio")
def _(d):
    els = oscuro(*pierna_rx("pierna_nervio_on", vaso=False), *cerebro_arriba(0.6))
    r = random.Random(8)
    for i in range(7):
        els += pulso(r.uniform(0, 0.5), r.uniform(0.45, 0.8), r.choice([CIAN, MAG, LIMA, ORO]), r=34)
    els.append(chispas(PX, PY + 300, 200, 30, LIMA, 9))
    return P(OSC2, els, cam(1.0, 1.06, (600, 950), temblor=3), "corte", sfx=[(0.0, "senal", -18), (0.3, "zap", -18), (0.6, "zap", -20)], energia=0.9)


@v.plano(95, "esos pinchazos como de alfileres: alfileres que caen y se clavan alrededor del pie")
def _(d):
    x, alto = 360, 1500
    p = pie(x, alto)
    els = salon(*cruza(x, alto, [(0, 0), (d, 0)]), chispas(p[0], p[1], 160, 20, ORO, 3))
    for i, (dx, dy, rot) in enumerate(((-120, -60, -25), (-20, -110, 10), (90, -70, 30), (150, 30, 50), (-160, 40, -50))):
        t0 = 0.05 + i * 0.12
        els.append(OB("alfiler", p[0] + dx, p[1] + dy, 70, z=0.7, keys=[{"t": 0, "rot": rot, "op": 0}, {"t": t0, "y": p[1] + dy - 300, "op": 1}, {"t": t0 + 0.2, "y": p[1] + dy, "ease": "entrada"}]))
    return P(SAL, els, cam(1.2, 1.3, (p[0], p[1] - 60)), "corte", sfx=[(0.25 + i * 0.12, "tic", -16) for i in range(5)])


@v.plano(100, "tienen nombre: parestesia, en grande sobre chispas")
def _(d):
    return P(OSC2, oscuro(chispas(540, 1050, 420, 60, ORO, 11), OB("alfiler", 300, 1150, 110, z=0.6, keys=[{"t": 0, "rot": -20}, {"t": d, "rot": -10}]),
                          OB("alfiler", 800, 1150, 110, z=0.6, keys=[{"t": 0, "rot": 20}, {"t": d, "rot": 10}])),
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "PARESTESIA", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.3, "ding", -14)])


@v.plano(103, "suele pasarse sola en unos minutos: el reloj de arena gira y la arena cae")
def _(d):
    return P(["#f4e8d4", "#c8b090"], [BG("bg_cocina"), BANDA(), *flip(["reloj_arena_a", "reloj_arena_b"], d, 3, base=lambda n: OB(n, 540, 1050, 380, z=0.5, keys=[{"t": 0, "rot": -180}, {"t": 0.5, "rot": 0, "ease": "salida"}]))],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.5, d - 0.05, "UNOS MINUTOS", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.0, "whoosh", -18), (0.5, "tictac", -22, {"dur": 1.2})])


@v.plano(109, "para evitarlo, cambia de postura: la persona descruza las piernas y se sienta recta")
def _(d):
    return P(SAL, salon(sentado("sentado_recto", 440, 1000, keys=aparece(0.0, 0.35)), OB("reloj_arena_a", 860, 1200, 140, z=0.55)),
             cam(1.0, 1.05, (520, 1050)), "corte", hud=[cap(0.3, d - 0.05, "CAMBIA DE POSTURA", "#141414", "#5dff8ae6", 90, y=600)], sfx=[(0.0, "pop", -18)])


@v.plano(119, "y mueve los pies: alguien pasea por la calle")
def _(d):
    return P(["#8ab8e0", "#e0eef6"], [BG("bg_ciudad"), BANDA(), PZ("adulto_camina", 540, SUELO["bg_ciudad"], 900, z=0.5, keys=[{"t": 0, "x": 200}, {"t": d, "x": 760, "ease": "lineal"}])],
             cam(1.0, 1.04, (540, 1050)), "corte", sfx=[(0.1, "tic", -24), (0.5, "tic", -24)])


@v.plano(122, "y si el hormigueo aparece sin motivo o no se va: la persona sentada, molesta, con chispas en el pie")
def _(d):
    p = en_sentado(440, 1000, (_AN[0] + 40, _AN[1] + 10))
    return P(SAL, salon(sentado("sentado_molesto", 440, 1000), chispas(p[0], p[1], 120, 24, ROJO, 15)),
             cam(1.0, 1.08, (520, 1050)), "corte", hud=[cap(0.3, d - 0.05, "¿NO SE VA?", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.3, "pop", -18)])


@v.plano(133, "consúltalo con un médico: un médico en la consulta")
def _(d):
    s = SUELO["bg_oficina_gris"]
    return P(["#8e949a", "#c8ccd0"], [BG("bg_oficina_gris"), BANDA(), PZ("medico_1", 540, s, 900, z=0.5, keys=aparece(0.0, 0.35))],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "MÉDICO", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.0, "pop", -18)])


@v.plano(137, "¿a ti cuánto te dura? (bucle): la pierna vuelve a cruzarse, como al principio")
def _(d):
    x, alto = 360, 1500
    t = min(0.55, d * 0.4)
    k = rodilla(x, alto)
    return P(SAL, salon(*cruza(x, alto, [(0, 42), (t, -3), (t + 0.2, 0), (d, 1)])),
             cam(1.0, 1.08, (k[0] + 60, k[1] + 120)), "corte", hud=[cap(0.5, d - 0.05, "¿CUÁNTO?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(t, "golpe", -14)])


# micro planos (0,3–0,8 s)
v.plano(18, "micro: un cable cortado con sus hilos de cobre")(lambda d: P(OSC2, oscuro(OB("cable_cobre", 540, 1000, 900, z=0.5, keys=lanza(0.0, 0.3, (-200, 1000), (540, 1000)))),
                                                                       cam(1.0, 1.06, (640, 1000)), "corte", sfx=[(0.0, "whoosh", -18)]))
v.plano(69, "micro: el nervio apagado", mas=0.0)(lambda d: P(OSC2, oscuro(*pierna_rx("pierna_nervio", vaso=False)), cam(1.6, 1.7, en_pierna((230, 1000))), "corte", sfx=[(0.01, "tic", -20)]))
v.plano(94, "micro: chispas", mas=0.0)(lambda d: P(OSC2, oscuro(chispas(540, 1000, 300, 50, ORO, 21)), cam(1.0, 1.1, (540, 1000)), "corte", sfx=[(0.01, "brillo", -18)]))

golpes(v, n=6, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-c-02-por-que-se-duerme-el-pie", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1902, "db": -13},
            claves=["piernas", "duerme", "nervios", "cables", "mensajes", "cerebro", "aprieta", "aplasta", "presión", "vasos", "sangre", "falla",
                    "cortan", "siente", "responde", "hormigueo", "sueltas", "despierta", "señales", "alfileres", "parestesia", "minutos",
                    "postura", "pies", "médico"],
            ep_extra={"sfx_bajo_voz": True})
