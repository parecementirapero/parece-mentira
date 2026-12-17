"""02 · Adivina cuánto pesa esto: una nube pesa como cien elefantes — método denso, estilo del vídeo largo.
Lote 2026-12-04-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]   (sin voz: tiempos provisionales, 2,85 palabras/s)"""
import os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1204t as C  # noqa: E402
from comun_1204t import *  # noqa: E402,F401,F403
import ilus_1204t  # noqa: E402

SVG = ilus_1204t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
CIELO = ["#2a6ab8", "#4a7a30"]
TARDE = ["#3a4a8a", "#4a7a30"]
OSC = ["#0a1030", "#02030a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SS = SUELO["bg_cielo_campo"]


def cielo(*els, tarde=False):
    return [BG("bg_cielo_tarde" if tarde else "bg_cielo_campo"), BANDA(), *els]


def bascula(x, y, ancho, rot, z=0.5, keys=None):
    """Báscula (plataforma + aguja que gira). `rot` = claves de giro de la aguja [(t, grados)] (0 = arriba; −135 = cero)."""
    s = ancho / 900
    k = keys or []
    return [OB("bascula_plat", x, y, ancho, z=z, keys=list(k)),
            OB("bascula_aguja", x, y - 170 * s, 600 * s, z=z + 0.01, keys=list(k) + [{"t": t, "rot": g, "ease": e} for t, g, e in rot])]


def nube(x, y, ancho, z=0.45, keys=None, gris=False):
    return OB("nube_gris" if gris else "nube_grande", x, y, ancho, z=z, keys=keys or [])


def respira(d, amp=0.03, periodo=1.6):
    ks, t, s = [], 0.0, 1
    while t <= d + 0.01:
        ks.append({"t": round(t, 3), "escala": 1 + s * amp, "ease": "suave"})
        t += periodo / 2
        s = -s
    return ks


def neon(t0, t1, txt, color=CIAN, y=700, tam=96):
    return rotulo(t0, t1, txt, tam=tam, color=color, y=y, x=540)


# ------------------------------------------------------------------ gancho
@v.plano(0, "gancho: una nube enorme baja sobre una báscula gigante y la aguja se dispara")
def _(d):
    return P(CIELO, cielo(*bascula(540, 1180, 760, [(0, -135, "lineal"), (0.25, -135, "lineal"), (0.7, 120, "rebote"), (d, 128, "suave")], z=0.5),
                          nube(540, 760, 1000, z=0.6, keys=[{"t": 0, "y": 380, "escala": 0.95}, {"t": 0.55, "y": 820, "ease": "salida"}, {"t": d, "y": 800, "escala": 1.02}])),
             cam(1.08, 1.0, (540, 1000), temblor=2), vineta=0.35, sfx=[(0.0, "whoosh", -14), (0.55, "golpe", -12), (0.6, "subida", -18)])


@v.plano(4, "una nube pesa: la nube flota sobre el campo y una persona la mira desde abajo")
def _(d):
    return P(CIELO, [BG("bg_granja"), BANDA(), nube(560, 620, 820, keys=[{"t": 0, "x": 600}, {"t": d, "x": 520, "ease": "suave"}]),
                     PZ("mira_arriba", 180, SUELO["bg_granja"] + 120, 380, z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte", sfx=[(0.1, "rumor", -22)])


@v.plano(8, "como cien elefantes: cien elefantes aparecen en filas, uno tras otro")
def _(d):
    els = [BG("bg_cielo_campo"), BANDA()]
    for i in range(100):
        f, c = divmod(i, 10)
        x = 110 + c * 96 + (f % 2) * 20
        y = 720 + f * 66
        ti = 0.05 + i * min(0.012, d * 0.5 / 100)
        els.append(OB("elefante_a", x, y, 110 + f * 4, z=0.4 + f * 0.01, keys=aparece(ti, 0.25)))
    return P(CIELO, els, cam(1.0, 1.04, (540, 1000)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 100, max(0.5, d * 0.5), " ELEFANTES", miles=False, tam=96, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.05, "pop", -20), (0.3, "pop", -22), (0.6, "pop", -22)])


@v.plano(10, "una nube normal, de esas de algodón: la nube se hincha despacio, blanda como el algodón")
def _(d):
    return P(CIELO, cielo(nube(540, 900, 1100, keys=respira(d, 0.04, 1.2)), brillo(380, 700, 220, "#ffffff", 0.35, 0.62, pulso=[0.1, 1.5])),
             cam(1.1, 1.2, (540, 900)), "corte", hud=[cap(0.4, d - 0.05, "ALGODÓN", "#141414", "#ffffffe6", 120, y=560)], sfx=[(0.3, "brillo", -20)])


@v.plano(17, "pesa unos quinientos mil kilos: la aguja de la báscula sube hasta la zona roja")
def _(d):
    return P(CIELO, cielo(*bascula(540, 1080, 860, [(0, -135, "lineal"), (min(1.0, d * 0.6), 118, "salida"), (d, 124, "suave")], z=0.5),
                          nube(540, 560, 620, z=0.4, keys=[{"t": 0, "y": 580}, {"t": d, "y": 560}])),
             cam(1.0, 1.06, (540, 950)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 500000, max(0.6, d * 0.55), " KG", tam=110, color="#ffffff", capsula="#ff3d3de6", y=1200)],
             sfx=[(0.05, "subida", -18), (min(1.0, d * 0.6), "ding", -16)])


@v.plano(22, "¿cómo se calcula?: una lupa pasa por delante de la nube")
def _(d):
    return P(CIELO, cielo(nube(540, 900, 1000), OB("lupa", 540, 900, 480, z=0.6, keys=[{"t": 0, "x": 260, "y": 1100}, {"t": d, "x": 760, "y": 820, "ease": "suave"}])),
             cam(1.0, 1.06, (540, 900)), "corte", hud=[cap(0.1, d - 0.05, "¿CÓMO?", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.1, "roce", -18)])


# ------------------------------------------------------------------ el cálculo
@v.plano(25, "una nube de un kilómetro de ancho: aparece un cubo de neón alrededor de la nube")
def _(d):
    return P(OSC, [BG("bg_cielo_tarde"), BANDA(), nube(560, 1000, 760, z=0.45), OB("cubo_km", 560, 960, 920, z=0.55, keys=aparece(0.1, 0.4)),
                   flecha([[150, 1450], [730, 1450]], 0.5, 0.9, ORO, 10, z=0.6), flecha([[730, 1450], [150, 1450]], 0.5, 0.9, ORO, 10, z=0.6)],
             cam(1.0, 1.04, (560, 1000)), "corte", hud=[cap(0.5, d - 0.05, "1 KM", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.1, "zap", -18)])


@v.plano(32, "de alto y de fondo: flechas en las otras dos aristas del cubo")
def _(d):
    return P(OSC, [BG("bg_cielo_tarde"), BANDA(), nube(560, 1000, 760, z=0.45), OB("cubo_km", 560, 960, 920, z=0.55),
                   flecha([[60, 1410], [60, 830]], 0.05, 0.4, LIMA, 10, z=0.6), flecha([[780, 1450], [960, 1260]], 0.3, 0.6, MAG, 10, z=0.6)],
             cam(1.0, 1.05, (560, 1000)), "corte",
             hud=[cap(0.05, d - 0.05, "ALTO", "#141414", "#5dff8ae6", 100, y=560, x=330), cap(0.3, d - 0.03, "FONDO", "#ffffff", "#ff3df2e6", 100, y=700, x=700)],
             sfx=[(0.05, "trazo", -18), (0.5, "trazo", -18)])


@v.plano(37, "tiene mil millones de metros cúbicos: el cubo se llena de cubitos que se encienden")
def _(d):
    els = [BG("bg_cielo_tarde"), BANDA(), OB("cubo_km", 560, 960, 920, z=0.55)]
    r = random.Random(3)
    for i in range(36):
        f, c = divmod(i, 6)
        x, y = 180 + c * 82 + f * 18, 1320 - f * 82 - c * 4
        ti = 0.05 + i * min(0.03, d * 0.6 / 36)
        els.append({"tipo": "forma", "forma": "rect", "ancho": 70, "alto": 70, "relleno": "#2ff3ff", "op_relleno": 0.25, "borde": CIAN, "grosor": 3,
                    "x": x, "y": y, "z": 0.5, "keys": [{"t": 0, "op": 0}, {"t": ti, "op": 0}, {"t": ti + 0.08, "op": 1}]})
    return P(OSC, els, cam(1.0, 1.05, (560, 1000)), "corte",
             hud=[cap(0.3, d - 0.05, "1.000.000.000 m³", "#141414", "#2ff3ffe6", 96, y=560)], sfx=[(0.05, "tictac", -22)])


@v.plano(43, "y en cada metro cúbico: un solo cubo de cristal casi vacío")
def _(d):
    return P(CIELO, cielo(OB("cubo_metro", 540, 950, 760, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": -3}, {"t": d, "rot": 3}])),
             cam(1.0, 1.06, (540, 950)), "corte", hud=[cap(0.2, d - 0.05, "1 m³", "#141414", "#ffffffe6", 130, y=560)], sfx=[(0.05, "pop", -18)])


@v.plano(48, "hay solo medio gramo de agua: una cucharilla con una gotita")
def _(d):
    return P(["#2a1e10", "#120a04"], [BG("bg_cocina"), OB("cucharilla", 540, 1000, 900, z=0.5, keys=[{"t": 0, "rot": -8}, {"t": d, "rot": -3, "ease": "suave"}]),
                                      OB("gota", 660, 600, 90, z=0.6, keys=cae(0.1, min(0.7, d * 0.5), 600, 965)), brillo(675, 990, 70, CIAN, 0.5, 0.58, pulso=[0.15, 0.6])],
             cam(1.1, 1.25, (620, 1000)), "corte",
             hud=[cap(0.2, d - 0.05, "0,5 g", "#141414", "#2ff3ffe6", 140, y=560)], sfx=[(min(0.6, d * 0.45), "agua", -16)])


@v.plano(54, "en gotitas diminutas: la nube vista al microscopio, llena de gotitas")
def _(d):
    return P(OSC, [BG("bg_cielo_tarde"), BANDA(), OB("lupa_gotitas", 540, 980, 860, z=0.5, keys=[{"t": 0, "escala": 0.85, "rot": 0}, {"t": d, "escala": 1.0, "rot": 10, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 980)), "corte", hud=[cap(0.15, d - 0.05, "DIMINUTAS", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.1, "brillo", -20)])


@v.plano(57, "medio gramo por mil millones: la multiplicación en neón")
def _(d):
    return P(OSC, [BG("bg_via_lactea"), OB("gota", 300, 1180, 130, z=0.5, keys=aparece(0.05, 0.3)), OB("cubo_km", 760, 1170, 360, z=0.5, keys=aparece(0.3, 0.3)),
                   flecha([[400, 1180], [560, 1180]], 0.3, 0.55, MAG, 10, z=0.55),
                   rotulo(0.05, d - 0.05, "0,5 g", tam=100, color=CIAN, y=600, x=540), rotulo(0.25, d - 0.05, "×", tam=110, color=MAG, y=740, x=540),
                   rotulo(0.4, d - 0.05, "1.000.000.000", tam=80, color=LIMA, y=880, x=540)],
             cam(1.0, 1.04, (540, 1000)), "corte", sfx=[(0.1, "zap", -20), (0.45, "zap", -20)])


@v.plano(62, "da quinientas toneladas: la aguja vuelve a dispararse y el contador marca quinientas")
def _(d):
    return P(OSC, [BG("bg_via_lactea"), *bascula(540, 1150, 820, [(0, -135, "lineal"), (min(0.8, d * 0.5), 125, "rebote"), (d, 128, "suave")], z=0.5)],
             cam(1.0, 1.06, (540, 1000), temblor=2), "corte",
             hud=[contador(0.05, d - 0.05, 0, 500, max(0.5, d * 0.45), " TONELADAS", miles=False, tam=100, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.05, "subida", -18), (min(0.8, d * 0.5), "golpe", -14)])


# ------------------------------------------------------------------ por qué no se cae
@v.plano(65, "¿por qué no se cae?: la nube encima de la persona y una flecha hacia abajo con interrogación")
def _(d):
    return P(CIELO, cielo(nube(540, 720, 900, keys=[{"t": 0, "y": 700}, {"t": d * 0.5, "y": 740, "ease": "suave"}, {"t": d, "y": 715, "ease": "suave"}]),
                          flecha([[540, 960], [540, 1240]], 0.2, 0.55, ROJO, 14, disc=[24, 16], z=0.6),
                          PZ("mira_arriba", 560, SS + 10, 320, z=0.6, keys=late(0.6, 1, 0.04))),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "¿NO SE CAE?", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(0.2, "tic", -20)])


@v.plano(71, "porque esas gotitas son tan pequeñas: una gota grande se encoge hasta ser un punto")
def _(d):
    return P(OSC, [BG("bg_cielo_tarde"), BANDA(), OB("gota", 540, 950, 360, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": min(1.2, d * 0.7), "escala": 0.06, "ease": "entrada"}]),
                   brillo(540, 950, 40, CIAN, 0.8, 0.55, keys=[{"t": 0, "op": 0}, {"t": min(1.2, d * 0.7), "op": 1}])],
             cam(1.0, 1.05, (540, 950)), "corte", hud=[cap(0.15, d - 0.05, "PEQUEÑÍSIMAS", "#141414", "#2ff3ffe6", 100, y=560)], sfx=[(0.1, "fugaz", -18)])


def subidas(d, n=7, y0=1500, y1=900, sem=5):
    r = random.Random(sem)
    out = []
    for i in range(n):
        x = 140 + i * 130 + r.uniform(-20, 20)
        t0 = r.uniform(0, 0.4)
        out.append(flecha([[x, y0], [x + r.uniform(-30, 30), y1]], t0, t0 + 0.6, ORO, 9, z=0.55))
    return out


@v.plano(77, "que el aire caliente que sube desde el suelo: el sol calienta el campo y suben flechas de aire caliente")
def _(d):
    return P(CIELO, cielo(*sol(150, 400, 140, z=0.3), *subidas(d), brillo(540, 1550, 500, "#ffb050", 0.4, 0.4, pulso=[0.1, 1.2]),
                          nube(540, 700, 760, z=0.45, keys=[{"t": 0, "y": 700}, {"t": d, "y": 680}])),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "AIRE CALIENTE", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.2, "rumor", -20)])


@v.plano(86, "las sostiene: dentro de la nube, las corrientes empujan las gotitas hacia arriba")
def _(d):
    r = random.Random(8)
    els = [BG("bg_cielo_campo"), BANDA(), nube(540, 900, 1300, z=0.3, keys=[{"t": 0, "op": 0.55}])]
    for i in range(14):
        x, y = r.uniform(150, 930), r.uniform(700, 1150)
        els.append(OB("gota", x, y, 40, z=0.5, keys=[{"t": 0, "y": y}, {"t": d * 0.5, "y": y - 30, "ease": "suave"}, {"t": d, "y": y - 10, "ease": "suave"}]))
    els += subidas(d, 6, 1400, 1000, 9)
    return P(CIELO, els, cam(1.05, 1.12, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "LAS SOSTIENE", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.1, "brillo", -20)])


@v.plano(88, "¿y qué más?: la nube de cerca, girando un poco")
def _(d):
    return P(TARDE, cielo(nube(540, 900, 1200, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 2}]), tarde=True), cam(1.25, 1.4, (540, 850)), "corte",
             hud=[cap(0.01, d - 0.03, "¿Y QUÉ MÁS?", "#141414", "#ff3df2e6", 110, y=560)], sfx=[(0.05, "tic", -20)])


def capas(d, t_seco=0.0, sube=0.0):
    """Sección: aire húmedo de la nube arriba (azul, con gotitas) y aire seco debajo (naranja)."""
    r = random.Random(4)
    els = [{"tipo": "forma", "forma": "rect", "ancho": 1100, "alto": 420, "relleno": ["#7ab8f0", "#3a7ad0"], "x": 540, "y": 860, "z": 0.3,
            "keys": [{"t": 0, "y": 860}, {"t": d, "y": 860 - sube, "ease": "suave"}]},
           {"tipo": "forma", "forma": "rect", "ancho": 1100, "alto": 420, "relleno": ["#f0b070", "#c8703a"], "x": 540, "y": 1290, "z": 0.3,
            "keys": [{"t": 0, "op": 0}, {"t": t_seco, "op": 0}, {"t": t_seco + 0.2, "op": 1}]}]
    for i in range(18):
        x, y = r.uniform(80, 1000), r.uniform(700, 1020)
        els.append(OB("gota", x, y, 34, z=0.4, keys=[{"t": 0, "y": y}, {"t": d, "y": y - sube - 15}]))
    return els


@v.plano(91, "el aire húmedo de la nube pesa menos: la capa de aire húmedo, con sus gotitas, en sección")
def _(d):
    return P(OSC, [BG("bg_via_lactea"), *capas(d, 99), nube(540, 640, 700, z=0.45)], cam(1.0, 1.04, (540, 1000)), "corte",
             hud=[cap(0.3, d - 0.05, "HÚMEDO", "#141414", "#2ff3ffe6", 110, y=860)], sfx=[(0.2, "agua", -22)])


@v.plano(100, "que el aire seco que tiene debajo: aparece debajo la capa de aire seco, más pesada")
def _(d):
    return P(OSC, [BG("bg_via_lactea"), *capas(d, 0.05), nube(540, 640, 700, z=0.45)], cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[cap(0.0, d - 0.05, "HÚMEDO", "#141414", "#2ff3ffe6", 110, y=860), cap(0.3, d - 0.05, "SECO", "#141414", "#ffd23fe6", 110, y=1220)],
             sfx=[(0.1, "golpe", -20)])


@v.plano(106, "flota sobre él: la capa húmeda y la nube suben y se mecen sobre el aire seco")
def _(d):
    return P(OSC, [BG("bg_via_lactea"), *capas(d, 0.0, 60), nube(540, 640, 700, z=0.45, keys=[{"t": 0, "y": 640}, {"t": d, "y": 580, "ease": "suave"}]),
                   flecha([[540, 1180], [540, 980]], 0.1, 0.5, "#ffffff", 12, z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "FLOTA", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.1, "agua", -20)])


@v.plano(109, "como el aceite sobre el agua: un vaso con agua abajo y aceite flotando encima")
def _(d):
    return P(["#2a1e10", "#120a04"], [BG("bg_cocina"), PZ("vaso_aceite", 540, SUELO["bg_cocina"], 760, z=0.5, keys=aparece(0.0, 0.3)),
                                      OB("gota", 540, 700, 70, z=0.6, keys=[{"t": 0, "y": 500, "op": 0}, {"t": 0.3, "op": 1}, {"t": min(0.9, d * 0.6), "y": 930, "ease": "entrada"}])],
             cam(1.05, 1.15, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "ACEITE", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(min(0.9, d * 0.6), "agua", -16)])


# ------------------------------------------------------------------ el avión y la lluvia
@v.plano(115, "pesa más que un avión gigante cargado: el avión cruza el cielo junto a la nube, mucho más pequeño")
def _(d):
    return P(CIELO, cielo(nube(560, 800, 1000, z=0.4), OB("avion", 540, 1150, 420, z=0.55, keys=[{"t": 0, "x": -200}, {"t": d, "x": 860, "ease": "lineal"}]),
                          *lineas_vel(300, 1150, 3, "#ffffffaa")),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "AVIÓN GIGANTE", "#141414", "#ffffffe6", 100, y=560)], sfx=[(0.1, "whoosh", -16), (0.3, "rumor", -18)])


@v.plano(122, "pero repartida en un kilómetro: la nube se estira dentro de su cubo")
def _(d):
    return P(TARDE, cielo(nube(540, 1000, 900, z=0.45, keys=[{"t": 0, "ex": 0.8}, {"t": d, "ex": 1.1, "ease": "suave"}]), OB("cubo_km", 540, 960, 1000, z=0.55, keys=aparece(0.05, 0.3)),
                          tarde=True),
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "1 KM", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.05, "zap", -20)])


@v.plano(127, "solo cuando las gotitas se juntan: dos gotitas se acercan y se unen")
def _(d):
    t = min(0.9, d * 0.6)
    return P(OSC, [BG("bg_cielo_tarde"), BANDA(), OB("gota", 300, 1000, 140, z=0.5, keys=[{"t": 0, "x": 300, "op": 1}, {"t": t, "x": 520, "op": 1, "ease": "entrada"}, {"t": t + 0.05, "op": 0}]),
                   OB("gota", 780, 1000, 140, z=0.5, keys=[{"t": 0, "x": 780, "op": 1}, {"t": t, "x": 560, "op": 1, "ease": "entrada"}, {"t": t + 0.05, "op": 0}]),
                   OB("gota", 540, 1000, 200, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0, "escala": 0.7}, {"t": t + 0.05, "op": 1}, {"t": t + 0.35, "escala": 1.0, "ease": "elastico"}])],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "SE JUNTAN", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(t, "agua", -16)])


@v.plano(133, "y engordan: la gota crece y crece")
def _(d):
    return P(OSC, [BG("bg_cielo_tarde"), BANDA(), OB("gota", 540, 1000, 200, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 2.3, "ease": "suave"}])],
             cam(1.0, 1.04, (540, 1000)), "corte", sfx=[(0.1, "subida", -20)])


@v.plano(135, "caen, es la lluvia: la nube se vuelve gris y llueve sobre el campo")
def _(d):
    return P(["#4a5a6a", "#2a3a20"], [BG("bg_cielo_campo"), BANDA(), {"tipo": "forma", "forma": "rect", "ancho": 1200, "alto": 2000, "relleno": "#2a3444", "op_relleno": 0.45, "x": 540, "y": 960, "z": 0.1},
                                      nube(540, 700, 1100, z=0.45, gris=True), polvo("#cfe4ff", 140, (0, 820, 1080, 1700), 5, "lluvia")],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.4, d - 0.05, "LLUVIA", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.1, "agua", -14), (0.5, "agua", -18)])


@v.plano(139, "¿lo habrías adivinado? (bucle): la nube vuelve a bajar sobre la báscula y la aguja salta")
def _(d):
    return P(CIELO, cielo(*bascula(540, 1180, 760, [(0, -135, "lineal"), (0.6, 120, "rebote"), (d, 126, "suave")], z=0.5),
                          nube(540, 760, 1000, z=0.6, keys=[{"t": 0, "y": 450}, {"t": 0.5, "y": 810, "ease": "salida"}, {"t": d, "y": 790}])),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "¿LO SABÍAS?", "#141414", "#ff3df2e6", 110, y=560)],
             sfx=[(0.5, "golpe", -14)])


golpes(v, n=7, deja=1.0, maximo=0.7)
# Sin golpe dentro de la multiplicación: repetía sus rótulos y les quitaba tiempo de lectura (motor.calidad con la voz real, 17-12)
v.PLANOS[:] = [pl for pl in v.PLANOS if not pl[1].startswith("micro golpe: medio gramo")]
v.construir("2026-12-04-tarde-02-nube-cien-elefantes", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1402, "db": -13},
            claves=["Adivina", "pesa", "nube", "cien", "elefantes", "algodón", "quinientos", "mil", "kilos", "calcula", "kilómetro",
                    "millones", "metros", "cúbicos", "medio", "gramo", "gotitas", "quinientas", "toneladas", "cae", "pequeñas", "caliente",
                    "sostiene", "húmedo", "seco", "flota", "aceite", "avión", "juntan", "engordan", "lluvia", "adivinado"],
            ep_extra={"sfx_bajo_voz": True})
