"""03 · Sudán tiene más pirámides que Egipto (reino de Kush; hasta 255 frente a algo más de cien; 6–30 m y casi 70°; el rey enterrado
debajo; un cazatesoros destruyó más de 40 en el siglo XIX) — método denso, estilo del vídeo largo.
Lote 2026-12-10-banco-m. EXPERIMENTO del lote: gancho de reto («Adivina dónde hay más pirámides»).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210m as C  # noqa: E402
from comun_1210m import *  # noqa: E402,F401,F403
import ilus_1210m  # noqa: E402

SVG = ilus_1210m.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
CIELO = ["#3a88d0", "#f4e0c0"]
TARDE = ["#2a2050", "#ffd8a0"]
NEGRO = ["#02030a", "#0a1030"]
TIERRA = ["#5a341a", "#2a1408"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SM = C.SUELO["bg_meroe"]
SG = C.SUELO["bg_giza"]
# mapa (`mapa_nilo`, 1000×1500) a 1300 de ancho centrado en (540, 1000)
MK = 1.3


def mapa_xy(x, y):
    return 540 + (x - 500) * MK, 1000 + (y - 750) * MK


def pira(x, suelo, alto, n="piramide_nubia", keys=None, z=0.45):
    return PZ(n, x, suelo, alto, z=z, keys=keys or [], pie=40)


def giza(x, suelo, ancho, keys=None, z=0.45):
    return OB("piramide_hoy", x, suelo - ancho * 0.28, ancho, z=z, keys=keys or [])


def campo(n_tot, nombre, t0, paso, filas=4, y0=880, alto=150, x0=150, x1=930, z=0.5):
    """Rejilla de pirámides pequeñas que aparecen una tras otra (para contar)."""
    els = []
    por_fila = (n_tot + filas - 1) // filas
    for i in range(n_tot):
        f, c = divmod(i, por_fila)
        x = x0 + c * (x1 - x0) / max(1, por_fila - 1) + (f % 2) * 25
        y = y0 + f * alto * 0.95
        ti = t0 + i * paso
        if nombre == "piramide_hoy":
            els.append(OB(nombre, x, y, alto * 1.5, z=z + f * 0.01, keys=[{"t": 0, "op": 0, "escala": 0}, {"t": ti, "op": 0, "escala": 0}, {"t": ti + 0.15, "op": 1, "escala": 1.0, "ease": "elastico"}]))
        else:
            els.append(OB(nombre, x, y - alto * 0.3, alto * 0.56, z=z + f * 0.01, keys=[{"t": 0, "op": 0, "escala": 0}, {"t": ti, "op": 0, "escala": 0}, {"t": ti + 0.15, "op": 1, "escala": 1.0, "ease": "elastico"}]))
    return els


def angulo(xb, yb, xt, yt, t0, t1, color):
    """Ángulo de la cara: la base y la cara marcadas con dos trazos y un arco."""
    return [flecha([[xb - 260, yb], [xb + 40, yb]], t0, t0 + 0.25, color, 9, punta=False, z=0.7),
            flecha([[xb, yb], [xt, yt]], t0 + 0.2, t1, color, 9, punta=False, z=0.7)]


def perfil(xc, yb, hw, grados, t0, t1, color):
    """Perfil de una pirámide dibujado con trazos (base de 2·hw y caras a `grados`), con la marca del ángulo."""
    import math
    yt = yb - hw * math.tan(math.radians(grados))
    return [flecha([[xc - hw - 80, yb], [xc + hw + 80, yb]], t0, t0 + 0.2, "#ffffff", 7, punta=False, z=0.7),
            flecha([[xc + hw, yb], [xc, yt]], t0 + 0.15, t1, color, 10, punta=False, z=0.7),
            flecha([[xc, yt], [xc - hw, yb]], t0 + 0.15, t1, color, 10, punta=False, z=0.7),
            flecha([[xc + hw - 110, yb], [xc + hw - 110 + 30, yb - 70]], t1, t1 + 0.15, color, 7, punta=False, z=0.7)]


@v.plano(0, "gancho de reto: una pirámide estrecha y empinada sale de la arena, enorme, y detrás brotan más")
def _(d):
    return P(CIELO, [BG("bg_meroe"), {**pira(540, 1560, 1250, keys=arranque(540, 1560 - 1250 / 2 + 40 / 1000 * 1250, d, "abajo", 320, 30))},
                     pira(170, 1440, 520, "piramide_nubia_osc", keys=[{"t": 0, "escala": 0.0}, {"t": 0.35, "escala": 0}, {"t": 0.6, "escala": 1.0, "ease": "elastico"}], z=0.4),
                     pira(910, 1440, 600, "piramide_nubia_rota", keys=[{"t": 0, "escala": 0.0}, {"t": 0.55, "escala": 0}, {"t": 0.8, "escala": 1.0, "ease": "elastico"}], z=0.4)],
             cam(1.1, 1.0, (540, 1150)), vineta=0.45, hud=[cap(0.4, d - 0.05, "¿DÓNDE?", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.0, "whoosh", -14), (0.2, "rumor", -18), (0.45, "pop", -18), (0.65, "pop", -18)])


@v.plano(5, "no, no es Egipto: la pirámide de Guiza y una gran cruz roja encima")
def _(d):
    return P(CIELO, [BG("bg_giza"), giza(540, SG + 20, 900, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}])] + tacha(540, 1150, 0.3, 260),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "NO ES EGIPTO", "#ffffff", "#ff3d3de6", 110, y=600)],
             sfx=[(0.3, "zap", -16)])


@v.plano(9, "es Sudán, justo al sur: el mapa baja por el Nilo de Egipto a Sudán y un anillo marca Sudán")
def _(d):
    sx, sy = mapa_xy(480, 1050)
    return P(NEGRO, [OB("mapa_nilo", 540, 1000, 1300, z=0.3, keys=[{"t": 0, "y": 1010}, {"t": d * 0.7, "y": 940, "ease": "suave"}]),
                     {**senala(sx, sy - 100, d * 0.6, d - 0.05, 220, ORO)}],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[contexto(0.05, d - 0.05, "AL SUR"), cap(0.4, d - 0.05, "SUDÁN", "#141414", "#ffd23fe6", 130, y=600)],
             sfx=[(0.05, "whoosh", -16), (d * 0.6, "ding", -16)])


@v.plano(14, "egipto tiene algo más de cien: pirámides de Guiza que aparecen en filas y el contador")
def _(d):
    return P(CIELO, [BG("bg_giza")] + campo(12, "piramide_hoy", 0.1, min(0.08, d / 20), filas=3, y0=1080, alto=170),
             cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 100, max(0.6, d * 0.55), "", contar_prefijo="+", tam=130, color="#141414", capsula="#ffd23fe6", y=600), contexto(0.3, d - 0.05, "EGIPTO")],
             sfx=[(0.1, "pop", -20), (0.4, "pop", -20), (0.7, "pop", -20)])


@v.plano(20, "sudán, más de doscientas: muchas más pirámides estrechas brotan en el desierto")
def _(d):
    return P(CIELO, [BG("bg_meroe")] + campo(28, "piramide_nubia", 0.05, min(0.04, d / 40), filas=4, y0=1130, alto=140),
             cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 200, max(0.6, d * 0.55), "", contar_prefijo="+", tam=130, color="#141414", capsula="#5dff8ae6", y=600), contexto(0.3, d - 0.05, "SUDÁN")],
             sfx=[(0.1, "pop", -20), (0.3, "pop", -20), (0.5, "pop", -20), (0.7, "pop", -20)])


@v.plano(24, "hasta doscientas cincuenta y cinco: la rejilla se llena del todo y el contador sube")
def _(d):
    return P(CIELO, [BG("bg_meroe")] + campo(28, "piramide_nubia", 0.0, 0.0, filas=4, y0=1130, alto=140) + campo(10, "piramide_nubia_osc", 0.1, 0.06, filas=2, y0=1700, alto=150, x0=160, x1=920),
             cam(1.0, 1.06, (540, 1150)), "corte",
             hud=[contador(0.05, d - 0.05, 200, 255, max(0.6, d * 0.5), "", contar_prefijo="", tam=140, color="#141414", capsula="#5dff8ae6", y=600, miles=False)],
             sfx=[(0.1, "subida", -18), (0.6, "ding", -16)], energia=0.85)


@v.plano(29, "las levantó el reino de Kush: a orillas del Nilo, tres pirámides de Kush brotan una tras otra")
def _(d):
    return P(CIELO, [BG("bg_nilo"), pira(250, 965, 360, keys=aparece(0.05, 0.3), z=0.45), pira(540, 955, 280, "piramide_nubia_osc", keys=aparece(0.2, 0.3), z=0.44),
                     pira(820, 965, 320, "piramide_nubia_rota", keys=aparece(0.35, 0.3), z=0.45), brillo(250, 330, 180, "#fff4d0", 0.5, 0.3)],
             cam(1.08, 1.0, (540, 1150)), "corte", hud=[amarillo(0.05, d - 0.05, "REINO DE KUSH", tam=110, color="#ffd23f", y=1180)],
             sfx=[(0.1, "rumor", -18)])


@v.plano(35, "cuyos reyes llegaron a gobernar Egipto como faraones: el rey de Kush con su corona de dos cobras")
def _(d):
    return P(TARDE, [BG("bg_meroe_tarde"), OB("faraon_kush", 540, 1150, 980, z=0.5, keys=arranque(540, 1150, d, "abajo", 200, 20)),
                     brillo(540, 820, 160, ORO, 0.6, 0.55, pulso=[0.4, 0.5])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "FARAONES", "#141414", "#ffd23fe6", 120, y=560)],
             sfx=[(0.1, "whoosh", -18), (0.4, "brillo", -18)])


@v.plano(43, "hace unos dos mil setecientos años: en el mapa, una flecha sube de Sudán a Egipto por el Nilo")
def _(d):
    a = mapa_xy(500, 1200)
    b = mapa_xy(470, 420)
    return P(NEGRO, [OB("mapa_nilo", 540, 1000, 1300, z=0.3), flecha([list(a), [a[0] + 60, a[1] - 300], [b[0] + 40, b[1] + 300], list(b)], 0.1, d * 0.7, ORO, 14, z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 2700, max(0.6, d * 0.55), " AÑOS", contar_prefijo="≈", tam=120, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "trazo", -16)])


@v.plano(49, "la más grande es la del faraón Taharqa: una pirámide oscura y alta, señalada")
def _(d):
    return P(CIELO, [BG("bg_meroe"), pira(540, 1560, 1150, "piramide_nubia_osc", keys=[{"t": 0, "escala": 0.95}, {"t": d, "escala": 1.02}]),
                     senala(540, 1100, 0.3, d - 0.05, 300, ORO)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[contexto(0.1, d - 0.05, "TAHARQA"), cap(0.3, d - 0.05, "LA MÁS GRANDE", "#141414", "#ffd23fe6", 100, y=600)],
             sfx=[(0.3, "ding", -16)])


@v.plano(57, "¿y por qué casi nadie las conoce?: el desierto vacío; un remolino de arena pasa entre las pirámides")
def _(d):
    return P(CIELO, [BG("bg_meroe", ancho=1300, z=0.05), pira(300, 1600, 700, "piramide_nubia_rota", z=0.45), pira(800, 1620, 820, "piramide_nubia_osc", z=0.46),
                     polvo("#fff0d0", 50, (0, 1100, 1080, 1700), 7), OB("ondas_vibra", 540, 1000, 500, z=0.5, keys=late(0.1, 2, 0.1, 0.3))],
             cam(1.0, 1.1, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "¿POR QUÉ?", "#141414", "#ff3df2e6", 130, y=600)],
             sfx=[(0.1, "roce", -18)])


@v.plano(64, "porque son más pequeñas: la pirámide de Guiza enorme al lado de una de Sudán, mucho más baja")
def _(d):
    return P(CIELO, [BG("bg_meroe"), giza(330, SM + 40, 1000, keys=aparece(0.0, 0.3), z=0.4),
                     pira(860, SM + 40, 480, keys=aparece(0.2, 0.3)),
                     PZ("voluntario_1", 680, SM + 40, 110, z=0.5)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "MÁS PEQUEÑAS", "#141414", "#ffd23fe6", 110, y=600)],
             sfx=[(0.1, "pop", -18), (0.3, "pop", -18)])


@v.plano(68, "entre seis y treinta metros: la pirámide de Sudán crece de seis a treinta metros junto a una regla")
def _(d):
    return P(CIELO, [BG("bg_meroe"), pira(600, SM + 40, 900, keys=[{"t": 0, "ey": 0.25}, {"t": d * 0.7, "ey": 1.0, "ease": "suave"}]),
                     flecha([[230, SM + 30], [230, SM + 30 - 860]], 0.1, d * 0.7, CIAN, 10, z=0.6)],
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 6, 30, max(0.6, d * 0.6), " M", contar_prefijo="6 A ", tam=120, color="#141414", capsula="#2ff3ffe6", y=600, miles=False)],
             sfx=[(0.1, "subida", -18)])


@v.plano(73, "y mucho más empinadas: casi setenta grados; la cara de la pirámide se marca con un trazo")
def _(d):
    alto = 1150
    xb, yb = 540 + 260 * alto / 1000, 1560   # esquina derecha de la base; ápice a y = 1560 − 714·alto/1000
    return P(CIELO, [BG("bg_meroe"), pira(540, 1560, alto)] + angulo(xb, yb, 540, 1560 - 714 * alto / 1000, 0.15, d * 0.6, LIMA),
             cam(1.0, 1.05, (600, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 70, max(0.6, d * 0.55), "°", contar_prefijo="≈", tam=130, color="#141414", capsula="#5dff8ae6", y=600, miles=False)],
             sfx=[(0.15, "trazo", -16)])


@v.plano(80, "las de Guiza, poco más de cincuenta: la pirámide de Guiza, más tendida, con su ángulo")
def _(d):
    return P(CIELO, [BG("bg_giza"), giza(540, SG + 20, 1000, z=0.4)] + perfil(540, 1500, 330, 52, 0.15, d * 0.6, ORO),
             cam(1.0, 1.04, (600, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 52, max(0.6, d * 0.55), "°", contar_prefijo="≈", tam=130, color="#141414", capsula="#ffd23fe6", y=600, miles=False)],
             sfx=[(0.15, "trazo", -16)])


@v.plano(87, "además, el rey no está dentro: la pirámide en corte, maciza, y una cruz sobre su interior")
def _(d):
    return P(CIELO, [OB("pira_corte", 540, 1250, 1300, z=0.3)] + tacha(449, 1016, 0.3, 110),
             cam(1.0, 1.05, (500, 900)), "corte", hud=[cap(0.1, d - 0.05, "NO ESTÁ DENTRO", "#ffffff", "#ff3d3de6", 100, y=600)],
             sfx=[(0.3, "zap", -16)])


@v.plano(93, "lo enterraban debajo, en cámaras excavadas en la roca: la cámara baja hasta el ataúd dorado")
def _(d):
    cx, cy = 540 + (430 - 500) * 1.3, 1250 + (1100 - 700) * 1.3
    return P(TIERRA, [OB("pira_corte", 540, 1250, 1300, z=0.3, keys=[{"t": 0, "y": 1250}, {"t": d * 0.6, "y": 850, "ease": "suave"}]),
                      senala(cx, cy - 400, d * 0.55, d - 0.05, 220, ORO), brillo(cx, cy - 400, 200, ORO, 0.6, 0.4, keys=[{"t": 0, "op": 0}, {"t": d * 0.6, "op": 1}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "DEBAJO", "#141414", "#ffd23fe6", 130, y=600)],
             sfx=[(0.1, "whoosh", -18), (d * 0.55, "ding", -16)])


@v.plano(102, "en el siglo diecinueve, un cazatesoros italiano: el hombre llega con un pico al desierto")
def _(d):
    return P(TARDE, [BG("bg_meroe_tarde"), PZ("cazatesoros", 420, SM + 60, 900, z=0.5, keys=[{"t": 0, "x": 250}, {"t": d, "x": 420, "ease": "salida"}]),
                     OB("pico_hierro", 700, 1150, 380, z=0.55, keys=[{"t": 0, "rot": -20, "x": 520}, {"t": d, "rot": 10, "x": 720, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[contexto(0.1, d - 0.05, "SIGLO XIX"), cap(0.3, d - 0.05, "CAZATESOROS", "#141414", "#ffd23fe6", 100, y=600)],
             sfx=[(0.1, "roce", -18)])


@v.plano(106, "destruyó más de cuarenta: la punta de la pirámide salta en pedazos y queda sin punta")
def _(d):
    t = max(0.4, d * 0.35)
    alto = 1100
    els = [BG("bg_meroe_tarde"), pira(540, 1560, alto, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.05, "op": 0}]),
           pira(540, 1560, alto, "piramide_nubia_rota", keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.05, "op": 1}]),
           brillo(540, 1560 - alto + 200, 220, "#fff0c0", 0.8, 0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.05, "op": 1}, {"t": t + 0.5, "op": 0}])]
    for i, (dx, dy) in enumerate(((-260, -200), (240, -260), (-120, -380), (320, -60))):
        els.append(OB("bloque_arena", 540, 1560 - alto + 230, 90, z=0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}, {"t": t + 0.6, "x": 540 + dx, "y": 1560 - alto + 230 + dy, "rot": 90 * (1 if i % 2 else -1), "ease": "salida"}, {"t": min(d, t + 0.9), "op": 0}]))
    return P(TARDE, els, cam(1.0, 1.06, (540, 1050), temblor=2), "corte",
             hud=[contador(0.1, d - 0.05, 0, 40, max(0.6, d * 0.5), "", contar_prefijo="+", tam=130, color="#ffffff", capsula="#ff3d3de6", y=600)],
             sfx=[(t, "impacto", -12), (t + 0.1, "golpe", -14)], energia=0.85)


@v.plano(113, "buscando oro: el cofre que encuentra está casi vacío")
def _(d):
    return P(TARDE, [BG("bg_meroe_tarde"), PZ("cofre_vacio", 540, SM + 40, 480, z=0.5, keys=aparece(0.0, 0.3)),
                     OB("monedas_oro", 540, 1150, 260, z=0.55, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 1, "y": 1250}, {"t": d, "y": 1150}])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "ORO", "#141414", "#ffd23fe6", 140, y=600)],
             sfx=[(0.3, "brillo", -16)])


@v.plano(115, "por eso muchas siguen sin punta, en medio de la arena: pirámides descabezadas al atardecer, viento con arena")
def _(d):
    return P(TARDE, [BG("bg_meroe_tarde"), pira(330, SM + 80, 820, "piramide_nubia_rota", z=0.42), pira(780, SM + 100, 940, "piramide_nubia_rota", z=0.44),
                     polvo("#ffe0b0", 60, (0, 1200, 1080, 1800), 9)],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "SIN PUNTA", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.1, "roce", -18)])


@v.plano(128, "¿cuántas pirámides habías dicho tú? (bucle): la pirámide enorme vuelve a salir de la arena")
def _(d):
    return P(CIELO, [BG("bg_meroe"), {**pira(540, 1560, 1250, keys=arranque(540, 1560 - 1250 / 2 + 40 / 1000 * 1250, d, "abajo", 320, 30))},
                     pira(170, 1440, 520, "piramide_nubia_osc", z=0.4), pira(910, 1440, 600, "piramide_nubia_rota", z=0.4)],
             cam(1.0, 1.08, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "¿CUÁNTAS DIJISTE?", "#141414", "#ff3df2e6", 96, y=600)],
             sfx=[(0.05, "whoosh", -16), (0.3, "pop", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(4, "micro: la punta de la pirámide contra el cielo")(micro(CIELO, lambda d: [BG("bg_meroe"), pira(540, 1900, 1800, keys=[{"t": 0, "y": 1050}, {"t": d, "y": 1000}])],
                                                                  None, sfx="whoosh", foco=(540, 700)))
v.plano(62, "micro: la arena tapa la base de una pirámide")(micro(CIELO, lambda d: [BG("bg_meroe"), pira(540, 1700, 1400, "piramide_nubia_osc"), polvo("#fff0d0", 60, (0, 1300, 1080, 1800), 11)],
                                                                    None, sfx="roce", foco=(540, 1350)))
v.plano(98, "micro: el ataúd dorado, de cerca")(micro(TIERRA, lambda d: [OB("pira_corte", 540, 80, 2600, z=0.3, keys=[{"t": 0, "y": 90}, {"t": d, "y": 60}]),
                                                                       brillo(358, 1100, 220, ORO, 0.6, 0.4, pulso=[0.3, 0.6]),
                                                                       senala(380, 1080, 0.05, d - 0.05, 230, ORO), polvo("#ffe0a0", 30, (100, 900, 900, 1300), 13)],
                                                       None, sfx="brillo", foco=(420, 1100)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-m-03-sudan-mas-piramides", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1303, "db": -13},
            claves=["Adivina", "pirámides", "Egipto", "Sudán", "sur", "cien", "doscientas", "cincuenta", "Kush", "reyes", "faraones",
                    "setecientos", "grande", "Taharqa", "nadie", "pequeñas", "treinta", "metros", "empinadas", "setenta", "grados", "Guiza",
                    "rey", "dentro", "debajo", "roca", "diecinueve", "cazatesoros", "cuarenta", "oro", "punta", "desierto", "Cuántas"],
            ep_extra={"sfx_bajo_voz": True})
