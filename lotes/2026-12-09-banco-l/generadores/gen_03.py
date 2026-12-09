"""03 · El Mary Celeste — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-l.
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209l as C  # noqa: E402
from comun_1209l import *  # noqa: E402,F401,F403
import ilus_1209l  # noqa: E402

SVG = ilus_1209l.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
MAR = ["#3a4a60", "#0a1a2a"]
BOD = ["#140c08", "#0e0806"]
CAM = ["#3a2616", "#22160c"]
PAPEL = ["#2a1e14", "#140c08"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


def mar():
    return BG("bg_mar_abierto")


def barco(x, linea, ancho, d, n="bergantin", z=0.5, balanceo=3.0, periodo=2.4, keys=None, extra=None):
    """El bergantín con su línea de flotación en `linea`, cabeceando despacio; el agua de delante tapa el casco por debajo."""
    alto = ancho * 1300 / 1400
    y = linea - (1180 / 1300 - 0.5) * alto
    ks = [{"t": 0, "x": x, "y": y, "rot": -balanceo}]
    t, s = periodo / 2, 1
    while t < d + periodo / 2:
        ks.append({"t": round(t, 3), "rot": balanceo * s, "y": y + 10 * s, "ease": "suave"})
        t += periodo / 2
        s = -s
    ks += list(keys or [])
    agua = {"tipo": "forma", "forma": "rect", "ancho": 1400, "alto": 900, "relleno": ["#24425e", "#0a1a2a"], "x": 540, "y": linea + 30 + 450, "z": z + 0.05}
    olas = [flecha([[x0, linea + 30 + k * 40], [x0 + 300, linea + 24 + k * 40]], 0.0, 0.01, "#d8e8f4aa", 4, punta=False, z=z + 0.06) for k, x0 in enumerate((-60, 420, 160, 700))]
    return [OB(n, x, y, ancho, z=z, keys=ks), agua] + olas + (extra or [])


@v.plano(0, "gancho: el bergantín enorme cabecea en mar abierto y la cámara se acerca como si subiéramos a bordo")
def _(d):
    return P(MAR, [mar()] + barco(560, 1450, 1250, d, balanceo=4, periodo=1.6, keys=[{"t": 0, "x": 640}, {"t": d, "x": 520, "ease": "suave"}])
             + [OB("vapor", 200, 900, 700, z=0.3, keys=[{"t": 0, "x": -100, "op": 0.5}, {"t": d, "x": 300, "op": 0.6}])],
             cam(1.15, 1.0, (560, 1000)), vineta=0.45, sfx=[(0.0, "ola", -14), (0.3, "rumor", -18)], energia=0.6)


@v.plano(4, "no hay nadie a bordo: la cubierta vacía, la cámara avanza entre la bruma")
def _(d):
    return P(MAR, [BG("bg_cubierta"), OB("vapor", 540, 1000, 900, z=0.6, keys=[{"t": 0, "op": 0.5, "x": 300}, {"t": d, "op": 0.2, "x": 800}])],
             cam(1.0, 1.15, (540, 1100), (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "NADIE", "#ffffff", "#ff3d3de6", 130, y=600)], sfx=[(0.1, "ola", -18), (0.5, "senal", -22)])


@v.plano(9, "es el Mary Celeste, en diciembre de 1872: el barco entero de perfil se aleja y corre el año")
def _(d):
    t = v.w(13) - v.w(9)
    return P(MAR, [mar()] + barco(540, 1300, 980, d, keys=aparece(0.0, 0.3) + [{"t": t, "escala": 1.0}, {"t": d, "escala": 0.75, "ease": "suave"}]),
             cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[cap(0.05, t - 0.05, "MARY CELESTE", "#141414", "#ffd23fe6", 104, y=560),
                  contador(t + 0.1, d - 0.05, 1800, 1872, max(0.6, (d - t) * 0.5), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "whoosh", -18), (t, "tictac", -24, {"dur": 0.8})])


@v.plano(21, "en medio del Atlántico: carta náutica con la ruta desde Nueva York")
def _(d):
    return P(PAPEL, [BG("bg_estudio_1800"), OB("mapa_atlantico", 540, 1150, 920, z=0.5, keys=aparece(0.0, 0.3)),
                     flecha([[180, 920], [420, 960], [600, 1060]], 0.2, max(0.6, d * 0.7), ROJO, 8, disc=[18, 12], z=0.6)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "ATLÁNTICO", "#ffffff", "#1e4a8ae6", 120, y=560)], sfx=[(0.1, "pop", -20)])


@v.plano(25, "las velas están puestas: las velas de cerca, hinchadas por el viento")
def _(d):
    return P(MAR, [mar()] + barco(380, 2100, 1700, d, balanceo=2) + lineas_vel(900, 700, 3, "#ffffffaa") + lineas_vel(950, 1000, 5, "#ffffffaa"),
             cam(1.0, 1.05, (600, 900)), "corte", hud=[cap(0.15, d - 0.05, "VELAS PUESTAS", "#141414", "#ffffffe6", 104, y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(29, "ni el capitán: retrato antiguo del capitán, enmarcado")
def _(d):
    return P(CAM, [BG("bg_camarote")] + retrato("capitan", 540, 1120, 640, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": -2}, {"t": d, "rot": 1}]),
             cam(1.0, 1.06, (540, 1120)), "corte", hud=[cap(0.15, d - 0.05, "CAPITÁN", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "pop", -20)])


@v.plano(32, "ni su mujer: el retrato de su mujer entra junto al del capitán")
def _(d):
    return P(CAM, [BG("bg_camarote")] + retrato("capitan", 290, 1150, 440, z=0.45) + retrato("esposa", 790, 1100, 460, keys=[{"t": 0, "x": 1300}, {"t": 0.3, "x": 790, "ease": "elastico"}]),
             cam(1.0, 1.05, (540, 1120)), "corte", hud=[cap(0.15, d - 0.05, "MUJER", "#141414", "#ff3df2e6", 130, y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(35, "ni su hija de dos años: una muñeca de trapo sola en la litera del camarote")
def _(d):
    s = C.SUELO["bg_camarote"]
    return P(CAM, [BG("bg_camarote"), PZ("muneca", 300, 1070, 360, z=0.5, pie=15, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}]),
                   brillo(760, 620, 300, "#dfe8f0", 0.3, 0.3, pulso=[0.08, 1.5])],
             cam(1.05, 1.15, (360, 1000)), "corte", hud=[cap(0.2, d - 0.05, "2 AÑOS", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.2, "brillo", -22)], energia=0.35)


MARS = ("marinero_1", "marinero_2", "marinero_3")


@v.plano(41, "ni los siete marineros: siete marineros en la cubierta se encienden uno a uno")
def _(d):
    return P(MAR, [BG("bg_cubierta")] + gente(7, 7, 0.1, y=1200, ancho=150, color=CIAN, piezas=MARS),
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "7 MARINEROS", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.15, "pop", -20)])


@v.plano(45, "diez personas, desaparecidas: diez figuras que se apagan una tras otra")
def _(d):
    els = [BG("bg_cubierta")]
    for e in gente(10, 0, 0.0, y=1200, ancho=140, piezas=MARS):
        k = len(els)
        e["keys"] = [{"t": 0, "op": 1.0}, {"t": 0.1 + k * min(0.12, d / 14), "op": 1.0}, {"t": 0.3 + k * min(0.12, d / 14), "op": 0.0}]
        els.append(e)
    return P(MAR, els, cam(1.0, 1.05, (540, 1200)), "corte",
             hud=[cap(0.15, d - 0.05, "10 PERSONAS", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(0.2, "senal", -18)], energia=0.4)


@v.plano(48, "baja a la bodega: la cámara baja entre las vigas hasta el farol")
def _(d):
    s = C.SUELO["bg_bodega"]
    return P(BOD, [BG("bg_bodega"), brillo(760, 520, 260, "#ffb15e", 0.7, 0.3, pulso=[0.1, 0.7]),
                   PZ("barril", 260, s, 360, z=0.45, pie=40), PZ("barril", 820, s, 320, z=0.45, pie=40),
                   PZ("provisiones", 540, s, 300, z=0.42, pie=10), polvo("#ffd8a0", 30, (0, 300, 1080, 1500), 3)],
             cam(1.1, 1.2, (540, 600), (540, 1300)), "corte", sfx=[(0.05, "whoosh", -16), (0.3, "golpe", -24)])


@v.plano(52, "mil setecientos barriles de alcohol: los barriles caen y se apilan")
def _(d):
    s = C.SUELO["bg_bodega"]
    els = [BG("bg_bodega")]
    pos = [(200, s), (420, s), (640, s), (860, s), (310, s - 330), (530, s - 330), (750, s - 330)]
    for i, (x, y) in enumerate(pos):
        ti = 0.05 + i * min(0.1, d / 12)
        yy = y - 160
        els.append(OB("barril", x, yy, 230, z=0.5 + i * 0.01, keys=cae(ti, ti + 0.35, yy - 700, yy)))
    return P(BOD, els, cam(1.0, 1.04, (540, 1250)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 1700, max(0.6, d * 0.55), " BARRILES", tam=96, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.2, "golpe", -16), (0.4, "golpe", -18), (0.6, "golpe", -18)])


@v.plano(57, "casi todos intactos: un barril de cerca, con un anillo verde")
def _(d):
    s = C.SUELO["bg_bodega"]
    return P(BOD, [BG("bg_bodega"), PZ("barril", 540, s, 620, z=0.5, pie=40, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 2}]), senala(540, s - 300, 0.2, d - 0.05, 260, LIMA)],
             cam(1.0, 1.06, (540, 1250)), "corte", hud=[cap(0.15, d - 0.05, "INTACTOS", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.2, "ding", -18)])


@v.plano(60, "hay comida y agua para seis meses: sacos y cajas de comida y un barril de agua")
def _(d):
    s = C.SUELO["bg_bodega"]
    return P(BOD, [BG("bg_bodega"), PZ("provisiones", 470, s, 560, z=0.5, pie=10, keys=aparece(0.0, 0.3)),
                   PZ("barril", 880, s, 380, z=0.52, pie=40, keys=aparece(0.15, 0.3))],
             cam(1.0, 1.05, (560, 1250)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 6, max(0.6, d * 0.5), " MESES", tam=120, color="#141414", capsula="#5dff8ae6", y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(67, "la ropa y las cosas de todos siguen en su sitio: el baúl abierto con la ropa doblada en el camarote")
def _(d):
    s = C.SUELO["bg_camarote"]
    return P(CAM, [BG("bg_camarote"), PZ("baul", 560, s + 20, 480, z=0.5, pie=40, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                   PZ("muneca", 250, 1070, 260, z=0.45, pie=15), OB("libro_abierto", 860, 1380, 300, z=0.55, keys=aparece(0.3, 0.3))],
             cam(1.0, 1.05, (560, 1250)), "corte", hud=[cap(0.15, d - 0.05, "TODO EN SU SITIO", "#141414", "#ffd23fe6", 96, y=600)], sfx=[(0.3, "pop", -20)])


@v.plano(78, "entonces, ¿qué falta?: la cubierta, con un hueco marcado con línea discontinua")
def _(d):
    return P(MAR, [BG("bg_cubierta"), {"tipo": "forma", "forma": "redondeado", "ancho": 520, "alto": 200, "relleno": "#ffffff", "op_relleno": 0.0, "borde": ORO,
                                       "grosor": 8, "x": 540, "y": 1300, "z": 0.6, "keys": late(0.2, 2, 0.06, 0.3)}],
             cam(1.0, 1.06, (540, 1250)), "corte", hud=[cap(0.1, d - 0.05, "¿QUÉ FALTA?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "senal", -18)])


@v.plano(81, "el bote salvavidas: el bote aparece en el hueco como un fantasma y se desvanece")
def _(d):
    return P(MAR, [BG("bg_cubierta"), OB("bote", 540, 1300, 620, z=0.55, keys=[{"t": 0, "op": 0}, {"t": 0.25, "op": 0.9}, {"t": d * 0.7, "op": 0.9}, {"t": d, "op": 0.2}]),
                   senala(540, 1300, 0.2, d - 0.05, 340, ROJO)],
             cam(1.0, 1.06, (540, 1250)), "corte", hud=[cap(0.15, d - 0.05, "EL BOTE", "#ffffff", "#ff3d3de6", 130, y=600)], sfx=[(0.2, "zap", -18)])


@v.plano(84, "el último apunte del diario es del veinticinco de noviembre: el diario abierto con una línea que se escribe")
def _(d):
    return P(CAM, [BG("bg_camarote"), OB("libro_abierto", 540, 1200, 900, z=0.5, keys=aparece(0.0, 0.3)),
                   flecha([[620, 1130], [700, 1120], [780, 1135], [850, 1125]], 0.3, max(0.8, d * 0.6), "#2a1a10", 6, punta=False, z=0.6),
                   brillo(760, 620, 300, "#dfe8f0", 0.3, 0.3)],
             cam(1.0, 1.06, (620, 1180)), "corte", hud=[cap(0.15, d - 0.05, "25 NOV", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.3, "trazo", -20)])


@v.plano(94, "cerca de las Azores: el mapa y un anillo sobre las islas")
def _(d):
    return P(PAPEL, [BG("bg_estudio_1800"), OB("mapa_atlantico", 540, 1150, 1100, z=0.5), senala(560, 1065, 0.15, d - 0.05, 110, ROJO)],
             cam(1.2, 1.35, (560, 1080)), "corte", hud=[cap(0.15, d - 0.05, "AZORES", "#ffffff", "#1e4a8ae6", 120, y=600)], sfx=[(0.15, "ding", -18)])


@v.plano(98, "¿qué pasó?: el barco vacío cabecea en la bruma")
def _(d):
    return P(MAR, [mar()] + barco(540, 1350, 1100, d, balanceo=5, periodo=1.4)
             + [OB("vapor", 540, 1000, 1200, z=0.65, keys=[{"t": 0, "op": 0.3, "x": 300}, {"t": d, "op": 0.5, "x": 700}])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¿QUÉ PASÓ?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "ola", -16)])


@v.plano(104, "en la bodega había agua y una bomba estaba desmontada: el agua sube entre los barriles y aparece la bomba con la palanca suelta")
def _(d):
    s = C.SUELO["bg_bodega"]
    t = v.w(110) - v.w(104)
    agua = {"tipo": "forma", "forma": "rect", "ancho": 1300, "alto": 900, "relleno": ["#3a6a80", "#0a1a24"], "op_relleno": 0.75, "x": 540, "y": s + 450, "z": 0.6,
            "keys": [{"t": 0, "y": s + 500}, {"t": max(0.6, t * 0.8), "y": s + 330, "ease": "salida"}, {"t": d, "y": s + 300}]}
    return P(BOD, [BG("bg_bodega"), PZ("barril", 200, s, 400, z=0.5, pie=40), PZ("barril", 880, s, 380, z=0.5, pie=40), agua,
                   flecha([[540, s + 120], [540, s - 120]], 0.2, 0.7, CIAN, 12, z=0.7, ),
                   PZ("bomba_suelta", 560, s, 760, z=0.55, pie=30, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0, "escala": 0.0}] + aparece(t, 0.35)),
                   senala(710, s - 90, t + 0.2, d - 0.05, 150, ROJO)],
             cam(1.0, 1.06, (560, 1250)), "corte",
             hud=[cap(0.15, t - 0.05, "AGUA", "#141414", "#2ff3ffe6", 130, y=600), cap(t, d - 0.05, "DESMONTADA", "#ffffff", "#ff3d3de6", 120, y=600)],
             sfx=[(0.1, "agua", -14), (t, "golpe", -18)])


@v.plano(114, "quizá el capitán creyó que se hundían: el retrato del capitán y el barco que se inclina")
def _(d):
    return P(MAR, [mar()] + barco(620, 1500, 1100, d, balanceo=7, periodo=1.2)
             + retrato("capitan", 270, 760, 380, z=0.7, keys=aparece(0.0, 0.3))
             + [flecha([[850, 1150], [850, 1450]], 0.3, 0.8, ROJO, 14, z=0.75)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "¿SE HUNDÍAN?", "#141414", "#ff3df2e6", 110, y=560)], sfx=[(0.1, "rumor", -16)])


@v.plano(121, "y mandó a todos al bote: el bote se aleja del barco remando")
def _(d):
    return P(MAR, [mar()] + barco(320, 1300, 900, d, balanceo=3)
             + [OB("bote", 600, 1330, 360, z=0.7, keys=[{"t": 0, "x": 560}, {"t": d, "x": 860, "ease": "suave"}]),
                flecha([[620, 1400], [900, 1400]], 0.1, max(0.5, d * 0.6), ORO, 8, z=0.72)],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "AL BOTE", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "agua", -18)])


@v.plano(127, "el barco siguió navegando solo: el bergantín cruza el horizonte, sin nadie")
def _(d):
    return P(MAR, [mar()] + barco(540, 1150, 640, d, balanceo=2, keys=[{"t": 0, "x": 200}, {"t": d, "x": 760, "ease": "lineal"}]),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "SOLO", "#ffffff", "#1e4a8ae6", 130, y=600)], sfx=[(0.1, "ola", -18)], energia=0.35)


@v.plano(132, "del bote, nunca se supo nada: el bote se pierde en la bruma, mar vacío")
def _(d):
    return P(MAR, [mar(), OB("bote", 540, 1060, 200, z=0.4, keys=[{"t": 0, "op": 0.9, "escala": 1.0}, {"t": d, "op": 0.0, "escala": 0.6, "ease": "suave"}]),
                   OB("vapor", 540, 1000, 1300, z=0.6, keys=[{"t": 0, "op": 0.2, "x": 200}, {"t": d, "op": 0.7, "x": 600}])],
             cam(1.0, 1.08, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "NUNCA SE SUPO", "#ffffff", "#ff3d3de6", 104, y=600)], sfx=[(0.1, "rumor", -20)], energia=0.3)


@v.plano(138, "¿tú habrías saltado? (bucle): el bergantín enorme vuelve a cabecear delante de nosotros")
def _(d):
    return P(MAR, [mar()] + barco(560, 1450, 1250, d, balanceo=4, periodo=1.6),
             cam(1.0, 1.12, (560, 1000)), "corte", sfx=[(0.1, "ola", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(126, "micro: el bote de cerca")(micro(MAR, lambda d: [mar(), OB("bote", 540, 1150, 900, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}])], sfx="agua"))
v.plano(56, "micro: un barril de cerca")(micro(BOD, lambda d: [BG("bg_bodega"), OB("barril", 540, 1100, 700, z=0.5, keys=late(0, 1, 0.06, 0.3))], "1.700", sfx="golpe"))
v.plano(92, "micro: la fecha del diario")(micro(CAM, lambda d: [BG("bg_camarote"), OB("libro_abierto", 540, 1150, 1300, z=0.5)], "25", sfx="tic", foco=(640, 1150)))

golpes(v, n=9, deja=1.0, maximo=0.7)
partir(v, n=0)
v.construir("2026-12-09-banco-l-03-mary-celeste", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1293, "db": -13},
            claves=["barco", "nadie", "Mary", "Celeste", "diciembre", "Atlántico", "velas", "capitán", "mujer", "hija", "siete", "marineros",
                    "Diez", "personas", "desaparecidas", "bodega", "setecientos", "barriles", "intactos", "seis", "meses", "ropa", "falta", "bote",
                    "salvavidas", "diario", "veinticinco", "noviembre", "Azores", "pasó", "pista", "agua", "bomba", "desmontada", "hundían", "solo", "nada"],
            ep_extra={"sfx_bajo_voz": True})
