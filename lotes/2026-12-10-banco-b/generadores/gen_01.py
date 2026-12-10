"""01 · La Estación Espacial está cayendo ahora mismo (caída libre y el cañón de Newton) — método denso, estilo del vídeo largo.
Lote 2026-12-10-banco-b. Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import math, os, sys
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210b as C  # noqa: E402
from comun_1210b import *  # noqa: E402,F401,F403
import ilus_1210b  # noqa: E402

SVG = ilus_1210b.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
CIELO = ["#2a3a6a", "#e8a070"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
# el dibujo de Newton: la Tierra centrada en (540, 1150), radio en pantalla 329 (ancho 760), la montaña arriba
TX, TY, TR = 540, 1150, 329
BOCA = (556, 694)   # boca del cañón en lo alto de la montaña


def iss(x, y, ancho, keys=None, z=0.5, giro=None):
    e = OB("estacion", x, y, ancho, z=z, keys=keys or [])
    if giro:
        e["anim"] = {"girar": giro}
    return e


def cielo_limbo():
    return BG("bg_estratosfera")


def newton_dibujo(t_mont=0.0):
    """Tierra + montaña + cañón diminutos (el dibujo de Newton)."""
    return [OB("tierra_orbita", TX, TY, 760, z=0.4, keys=[{"t": 0, "rot": 0}, {"t": 6, "rot": 6}]),
            OB("montana", 540, 762, 170, z=0.45, keys=aparece(t_mont, 0.3) if t_mont else []),
            OB("canon", 552, 700, 70, z=0.46)]


def arco(ang_fin, n=14, r0=None):
    """Trayectoria de la bala desde la boca del cañón hasta tocar el suelo a `ang_fin` grados (desde arriba, a la derecha)."""
    r0 = r0 or (TY - BOCA[1])
    pts = []
    for k in range(n + 1):
        t = k / n
        a = math.radians(ang_fin * t)
        r = r0 + (TR - r0) * (t ** 2)
        pts.append([round(TX + r * math.sin(a), 1), round(TY - r * math.cos(a), 1)])
    return pts


def vuelta(n=36, r=None, desde=0, hasta=360):
    r = r or (TY - BOCA[1])
    return [[round(TX + r * math.sin(math.radians(desde + (hasta - desde) * k / n)), 1), round(TY - r * math.cos(math.radians(desde + (hasta - desde) * k / n)), 1)]
            for k in range(n + 1)]


def bala_por(pts, t0, t1):
    ks = [{"t": 0, "op": 0}, {"t": t0, "op": 0, "x": pts[0][0], "y": pts[0][1]}, {"t": t0 + 0.02, "op": 1}]
    for k, (x, y) in enumerate(pts):
        ks.append({"t": round(t0 + (t1 - t0) * k / (len(pts) - 1), 3), "x": x, "y": y, "ease": "lineal"})
    return OB("bala_canon", pts[0][0], pts[0][1], 34, z=0.6, keys=ks)


@v.plano(0, "gancho: la Estación Espacial enorme cae hacia la Tierra, con rachas hacia arriba")
def _(d):
    return P(NEGRO, [cielo_limbo(), iss(540, 860, 1060, keys=[{"t": 0, "y": 640, "rot": -10, "escala": 1.0}, {"t": d, "y": 1060, "rot": 4, "escala": 1.08, "ease": "suave"}]),
                     flecha([[930, 520], [930, 1100]], 0.1, 0.6, ROJO, 14, z=0.7)]
             + lineas_vel(260, 1240, 2, "#cfe8ffaa") + lineas_vel(820, 1320, 4, "#cfe8ffaa"),
             cam(1.12, 1.0, (540, 900), temblor=2), vineta=0.4, sfx=[(0.0, "whoosh", -14), (0.05, "rumor", -18), (0.6, "subida", -20)], energia=0.8)


@v.plano(4, "es la Estación Espacial Internacional: la Estación sobre la Tierra entera")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_orbita", 540, 1500, 1300, z=0.3, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 4}]),
                     iss(540, 820, 820, keys=[{"t": 0, "escala": 1.3, "x": 420}, {"t": 0.4, "escala": 1.0, "x": 540, "ease": "salida"}, {"t": d, "x": 600, "rot": 3}])],
             cam(1.0, 1.05, (540, 900)), "corte", hud=[cap(0.3, d - 0.05, "ESTACIÓN ESPACIAL", "#141414", "#2ff3ffe6", 86, y=560)], sfx=[(0.05, "whoosh", -16), (0.4, "ding", -18)])


@v.plano(9, "vuela a unos 400 km: la Estación arriba, el borde de la Tierra abajo y una regla vertical")
def _(d):
    return P(NEGRO, [cielo_limbo(), iss(540, 940, 760, keys=[{"t": 0, "x": 420}, {"t": d, "x": 660, "ease": "lineal"}]),
                     flecha([[200, 1340], [200, 960]], 0.1, max(0.5, d * 0.45), ORO, 9, z=0.6), flecha([[200, 960], [200, 1340]], 0.1, max(0.5, d * 0.45), ORO, 9, z=0.6)],
             cam(1.0, 1.04, (540, 1000)), "corte",
             hud=[contador(0.15, d - 0.05, 0, 400, max(0.6, d * 0.5), " KM", tam=120, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "trazo", -18)])


@v.plano(16, "y allí la gravedad no desaparece: flechas que tiran de la Estación hacia la Tierra")
def _(d):
    els = [BG("bg_via_lactea"), OB("tierra_orbita", 540, 1640, 1100, z=0.3), iss(540, 880, 560, keys=[{"t": 0, "y": 860}, {"t": d, "y": 900}])]
    for k, x in enumerate((430, 540, 650)):
        els.append(flecha([[x, 960], [540 + (x - 540) * 0.4, 1160]], 0.1 + k * 0.1, 0.6 + k * 0.1, MAG, 10, z=0.6))
    return P(NEGRO, els, cam(1.0, 1.05, (540, 950)), "corte", hud=[cap(0.2, d - 0.05, "GRAVEDAD", "#ffffff", "#ff3df2e6", 120, y=560)], sfx=[(0.15, "zap", -18)])


@v.plano(22, "tira con un 90 % de su fuerza: dos barras, la de la superficie y la de la Estación")
def _(d):
    t = max(0.6, d * 0.5)
    return P(NEGRO, [cielo_limbo(), iss(760, 900, 360, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 4}]),
                     {"tipo": "barra", "x": 330, "y": 1060, "ancho": 120, "alto": 520, "vertical": True, "color": "#9aa4b0", "fondo": "#ffffff22", "z": 0.6,
                      "keys": [{"t": 0, "progreso": 0}, {"t": 0.4, "progreso": 1.0, "ease": "salida"}]},
                     {"tipo": "barra", "x": 520, "y": 1060, "ancho": 120, "alto": 520, "vertical": True, "color": MAG, "fondo": "#ffffff22", "z": 0.6,
                      "keys": [{"t": 0, "progreso": 0}, {"t": t, "progreso": 0.9, "ease": "salida"}]}],
             cam(1.0, 1.04, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 90, t, " %", tam=140, color="#ffffff", capsula="#ff3df2e6", y=560)], sfx=[(0.1, "subida", -18)])


@v.plano(31, "una persona de cien kilos pesaría noventa: sube a la báscula y la aguja baja")
def _(d):
    s = C.SUELO["bg_oficina_gris"]
    return P(OSC, [BG("bg_oficina_gris"), PZ("bascula", 760, s, 640, z=0.5, keys=late(0.3, 2, 0.06, 0.3)),
                   PZ("voluntario_1", 620, s - 20, 900, z=0.55, keys=[{"t": 0, "x": 380}, {"t": 0.35, "x": 620, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.15, d - 0.05, 100, 90, max(0.6, d * 0.55), " KG", tam=130, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.3, "tic", -16), (0.6, "ding", -18)])


@v.plano(38, "entonces, ¿por qué flotan los astronautas?: dentro de la Estación, un astronauta flota y gira")
def _(d):
    return P(OSC, [BG("bg_interior_estacion"), OB("astronauta", 540, 1000, 380, z=0.55, keys=[{"t": 0, "rot": -20, "y": 1060}, {"t": d, "rot": 25, "y": 960, "ease": "suave"}]),
                   OB("botella_agua", 820, 800, 90, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 90, "x": 800}]),
                   OB("taza_cafe", 260, 1250, 120, z=0.5, keys=[{"t": 0, "rot": 10}, {"t": d, "rot": -40, "y": 1200}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "¿POR QUÉ FLOTAN?", "#141414", "#ff3df2e6", 96, y=560)], sfx=[(0.2, "pop", -18)])


@v.plano(44, "porque está en caída libre: la Estación cae, con una flecha roja hacia abajo")
def _(d):
    return P(NEGRO, [cielo_limbo(), iss(540, 900, 760, keys=[{"t": 0, "y": 800, "rot": 0}, {"t": d, "y": 1000, "rot": 6, "ease": "entrada"}]),
                     flecha([[900, 620], [900, 1160]], 0.1, 0.6, ROJO, 14, z=0.7)] + lineas_vel(220, 1200, 6, "#cfe8ffaa"),
             cam(1.0, 1.06, (540, 950), temblor=2), "corte", hud=[cap(0.2, d - 0.05, "CAÍDA LIBRE", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.1, "whoosh", -16), (0.3, "subida", -20)])


@v.plano(51, "y ellos caen con ella: el astronauta y las cosas bajan a la vez que el módulo")
def _(d):
    k = [{"t": 0, "y": 0}, {"t": d, "y": 0}]
    return P(OSC, [BG("bg_interior_estacion"), OB("astronauta", 560, 980, 360, z=0.55, keys=[{"t": 0, "rot": 30}, {"t": d, "rot": 45}]),
                   OB("botella_agua", 300, 820, 80, z=0.5, keys=[{"t": 0, "rot": 30}, {"t": d, "rot": 70}]),
                   flecha([[180, 640], [180, 1240]], 0.1, 0.7, ROJO, 10, z=0.6), flecha([[560, 700], [560, 1300]], 0.2, 0.8, ROJO, 8, disc=[18, 12], z=0.6),
                   flecha([[900, 640], [900, 1240]], 0.15, 0.75, ROJO, 10, z=0.6)],
             {"zoom": [1.05, 1.05], "foco": [[540, 900], [540, 1100]], "pan": [[0, 0], [0, 0]], "temblor": 0}, "corte",
             hud=[cap(0.2, d - 0.05, "CAEN JUNTOS", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.15, "whoosh", -18)])


@v.plano(56, "lo explicó Isaac Newton en 1687: Newton en su estudio, con el año")
def _(d):
    return P(OSC, [BG("bg_estudio_1800"), OB("newton", 540, 1080, 860, z=0.5, keys=[{"t": 0, "escala": 1.05}, {"t": d, "escala": 1.0, "ease": "suave"}]),
                   brillo(760, 700, 240, "#ffe0a8", 0.35, 0.3, pulso=[0.1, 1.4])],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.15, d - 0.05, 1600, 1687, max(0.6, d * 0.5), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.2, "brillo", -18)])


@v.plano(66, "con un cañón imaginario en lo alto de una montaña: la montaña sube y el cañón aparece en la cima")
def _(d):
    s = 1460
    return P(CIELO, [BG("bg_amanecer"), OB("montana", 540, s - 420, 1000, z=0.4, keys=[{"t": 0, "y": s - 300}, {"t": 0.45, "y": s - 420, "ease": "salida"}]),
                     OB("canon", 560, 630, 230, z=0.5, keys=aparece(0.4, 0.35)),
                     flecha([[700, 450], [600, 590]], 0.6, 0.9, ORO, 8, z=0.6)],
             cam(1.0, 1.05, (540, 900)), "corte", hud=[cap(0.3, d - 0.05, "CAÑÓN", "#141414", "#ffd23fe6", 120, y=1160)], sfx=[(0.05, "rumor", -18), (0.45, "golpe", -16)])


@v.plano(76, "si disparas más rápido, cae más lejos: en el dibujo de Newton salen dos balas, la segunda más lejos")
def _(d):
    a1, a2 = arco(28, 10), arco(68, 16)
    t1 = max(0.5, d * 0.35)
    return P(NEGRO, [BG("bg_via_lactea")] + newton_dibujo()
             + [flecha(a1, 0.05, t1, ORO, 8, z=0.55), bala_por(a1, 0.05, t1),
                flecha(a2, t1 + 0.1, min(d - 0.1, t1 * 2.4), LIMA, 8, z=0.55), bala_por(a2, t1 + 0.1, min(d - 0.1, t1 * 2.4))],
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "MÁS LEJOS", "#141414", "#5dff8ae6", 110, y=540)],
             sfx=[(0.05, "golpe", -14), (t1, "pop", -18), (t1 + 0.1, "golpe", -14)])


@v.plano(85, "si va lo bastante rápido, la Tierra se curva antes de que llegue: la trayectoria sigue la curva")
def _(d):
    a3 = vuelta(20, None, 0, 150)
    return P(NEGRO, [BG("bg_via_lactea")] + newton_dibujo()
             + [flecha(arco(28, 10), 0, 0.01, "#ffd23f66", 5, z=0.5), flecha(arco(68, 16), 0, 0.01, "#5dff8a66", 5, z=0.5),
                flecha(a3, 0.05, max(0.8, d * 0.8), CIAN, 9, z=0.55), bala_por(a3, 0.05, max(0.8, d * 0.8))],
             cam(1.0, 1.03, (540, 1080)), "corte", hud=[cap(0.3, d - 0.05, "SE CURVA", "#141414", "#2ff3ffe6", 110, y=540)],
             sfx=[(0.05, "golpe", -14), (0.3, "whoosh", -20)])


@v.plano(99, "sigue cayendo pero nunca toca el suelo: la bala da la vuelta completa al planeta")
def _(d):
    a4 = vuelta(40, None, 150, 360 + 150)
    return P(NEGRO, [BG("bg_via_lactea")] + newton_dibujo()
             + [flecha(vuelta(40), 0, 0.01, "#2ff3ff88", 6, punta=False, z=0.5), bala_por(a4, 0.0, d)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "NUNCA LLEGA", "#141414", "#ffd23fe6", 110, y=540)],
             sfx=[(0.1, "fugaz", -18)])


@v.plano(106, "la Estación va a casi 8 km por segundo: cruza la pantalla a toda velocidad")
def _(d):
    return P(NEGRO, [cielo_limbo(), iss(540, 860, 700, keys=[{"t": 0, "x": 1100}, {"t": d, "x": 0, "ease": "lineal"}])]
             + lineas_vel(760, 780, 8, "#ffffffbb") + lineas_vel(820, 940, 9, "#ffffffbb"),
             cam(1.0, 1.03, (540, 900), temblor=2), "corte",
             hud=[contador(0.1, d - 0.05, 0, 8, max(0.6, d * 0.5), " KM/S", tam=130, color="#141414", capsula="#2ff3ffe6", y=560)], sfx=[(0.05, "whoosh", -14)], energia=0.85)


@v.plano(115, "cae sin parar alrededor del planeta: la Estación da la vuelta a la Tierra")
def _(d):
    r = 470
    pts = [[TX + r * math.sin(math.radians(a)), TY - r * math.cos(math.radians(a))] for a in range(-60, 61, 10)]
    ks = [{"t": round(d * k / (len(pts) - 1), 3), "x": round(x, 1), "y": round(y, 1), "rot": -60 + 10 * k, "ease": "lineal"} for k, (x, y) in enumerate(pts)]
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_orbita", TX, TY, 760, z=0.4, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -10}]),
                     flecha(vuelta(40, r), 0, 0.01, "#2ff3ff66", 5, punta=False, z=0.45), iss(TX, TY - r, 200, keys=ks, z=0.6)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "CAE SIN PARAR", "#141414", "#2ff3ffe6", 104, y=540)], sfx=[(0.1, "senal", -18)])


@v.plano(121, "como roza el aire, pierde altura: partículas de aire chocan y la Estación baja un poco")
def _(d):
    return P(NEGRO, [cielo_limbo(), polvo("#cfe8ff", 70, (0, 500, 1080, 1300), 4), iss(540, 820, 700, keys=[{"t": 0, "y": 760}, {"t": d, "y": 900, "ease": "suave"}]),
                     flecha([[920, 680], [920, 1000]], 0.3, 0.8, ROJO, 10, z=0.7)] + lineas_vel(200, 800, 11, "#cfe8ff88"),
             cam(1.0, 1.05, (540, 900)), "corte", hud=[cap(0.2, d - 0.05, "ROZA EL AIRE", "#141414", "#ffd23fe6", 104, y=560)], sfx=[(0.1, "rumor", -18)])


@v.plano(128, "y unos motores la vuelven a subir: se enciende la llama y la Estación sube")
def _(d):
    return P(NEGRO, [cielo_limbo(), OB("llama_motor", 540, 1240, 160, z=0.45, keys=[{"t": 0, "op": 0, "ey": 0.2}, {"t": 0.15, "op": 1, "ey": 1.0}, {"t": d, "y": 1120}] ),
                     iss(540, 900, 700, keys=[{"t": 0, "y": 960}, {"t": d, "y": 820, "ease": "suave"}]),
                     flecha([[920, 1000], [920, 680]], 0.3, 0.8, LIMA, 10, z=0.7)],
             cam(1.0, 1.05, (540, 950), temblor=3), "corte", hud=[cap(0.2, d - 0.05, "MOTORES", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.1, "rumor", -14), (0.2, "zap", -18)])


@v.plano(135, "¿creías que allí no había gravedad? (bucle): la Estación cae otra vez sobre el borde de la Tierra")
def _(d):
    return P(NEGRO, [cielo_limbo(), iss(540, 980, 1000, keys=[{"t": 0, "y": 880, "rot": -6}, {"t": d, "y": 1000, "rot": -10, "ease": "suave"}])]
             + lineas_vel(260, 1240, 2, "#cfe8ffaa"),
             cam(1.0, 1.12, (540, 850)), "corte", hud=[cap(0.3, d - 0.05, "¿SIN GRAVEDAD?", "#ffffff", "#ff3d3de6", 96, y=560)], sfx=[(0.1, "whoosh", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=560):
    def fn(d):
        return P(fondo, els(d) + [polvo("#cfe8ff", 25, (0, 300, 1080, 1500), 5)], cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(36, "micro: pesaría 90")(micro(NEGRO, lambda d: [cielo_limbo(), iss(540, 900, 800, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 5}])], "90 KG", "#ffffff", "#ff3df2e6", "golpe"))
v.plano(63, "micro: 1687, Newton de cerca")(micro(OSC, lambda d: [BG("bg_estudio_1800"), OB("newton", 540, 1100, 1000, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}])], "1687", sfx="tic", foco=(540, 900)))
v.plano(75, "micro: el cañón de cerca en la cima")(micro(CIELO, lambda d: [BG("bg_amanecer"), OB("canon", 540, 1000, 900, z=0.5, keys=[{"t": 0, "x": 520}, {"t": d, "x": 560}])], None, sfx="tic"))
v.plano(111, "micro: 8 km/s")(micro(NEGRO, lambda d: [cielo_limbo(), iss(540, 900, 900, keys=[{"t": 0, "x": 700}, {"t": d, "x": 400}])] + lineas_vel(700, 900, 12, "#ffffffbb"), "8 KM/S", cap_f="#2ff3ffe6", sfx="whoosh"))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-b-01-estacion-cayendo", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1210, "db": -13},
            claves=["cayendo", "Estación", "Espacial", "cuatrocientos", "gravedad", "noventa", "cien", "flotan", "astronautas", "caída", "libre", "caen",
                    "Newton", "seiscientos", "cañón", "montaña", "rápido", "lejos", "curva", "nunca", "suelo", "ocho", "segundo", "parar", "aire",
                    "altura", "motores", "subir", "gravedad?"],
            ep_extra={"sfx_bajo_voz": True})
