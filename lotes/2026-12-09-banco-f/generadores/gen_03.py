"""03 · ¿Un misterio sin misterio? (el triángulo de las Bermudas no es más peligroso) — método denso, estilo del vídeo largo.
Lote 2026-12-09-banco-f. Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209f as C  # noqa: E402
from comun_1209f import *  # noqa: E402,F401,F403
import ilus_1209f  # noqa: E402

SVG = ilus_1209f.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
MAPA = ["#0a2a52", "#082244"]
MAR = ["#2a7ac8", "#062448"]
GRIS = ["#14181e", "#05080c"]
OFI = ["#2a2e34", "#14161a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
V = ilus_1209f.VERT
TRI = [list(V["miami"]), list(V["bermuda"]), list(V["sanjuan"]), list(V["miami"])]
SM = C.SUELO["bg_mar_abierto"]


def triangulo(t0, t1, color=MAG, g=10, z=0.6, pts=None):
    """El triángulo de neón: tres lados rectos que se dibujan uno detrás de otro (una flecha de dos puntos por lado)."""
    pts = pts or TRI
    paso = max(0.003, (t1 - t0) / 3)
    return [flecha([pts[k], pts[k + 1]], t0 + k * paso, t0 + (k + 1) * paso, color, g, punta=False, z=z) for k in range(3)]


def mapa():
    return BG("bg_atlantico")


def trafico(d, n=14, sem=3, z=0.55, rojos=()):
    """Barquitos y avioncitos que cruzan el mapa por todas partes (mucho tráfico)."""
    r = random.Random(sem)
    out = []
    for k in range(n):
        avion = k % 3 == 0
        y = r.uniform(560, 1560)
        x0 = r.uniform(380, 1150)
        dx = r.uniform(220, 420) * (1.6 if avion else 1.0)
        ks = [{"t": 0, "x": x0, "y": y}, {"t": d, "x": x0 - dx, "y": y + r.uniform(-120, 120), "ease": "lineal"}]
        out.append(OB("avion" if avion else "carguero", x0, y, 110 if avion else 120, z=z, keys=ks))
        if k in rojos:
            out.append(brillo(x0 - dx * 0.5, y, 90, ROJO, 0.8, z + 0.01, keys=[{"t": 0, "op": 0}, {"t": d * 0.5, "op": 0}, {"t": d * 0.55, "op": 1}, {"t": d * 0.8, "op": 0}]))
    return out


def barra(x, y, alto, t0, t1, color, ancho=200, z=0.6):
    """Barra de gráfico que crece desde abajo (y = base)."""
    return {"tipo": "forma", "forma": "redondeado", "ancho": ancho, "alto": alto, "relleno": color, "op_relleno": 0.95, "grosor": 5, "borde": "#ffffff",
            "x": x, "y": y - alto / 2, "z": z, "keys": [{"t": 0, "ey": 0.02, "y": y}, {"t": t0, "ey": 0.02, "y": y}, {"t": t1, "ey": 1.0, "y": y - alto / 2, "ease": "rebote"}]}


@v.plano(0, "gancho: un buque enorme cruza tan tranquilo por dentro de un triángulo de neón dibujado sobre el mar")
def _(d):
    tri = [[60, 1580], [540, 860], [1020, 1580], [60, 1580]]
    return P(MAR, [BG("bg_mar_abierto")] + triangulo(0.0, max(0.6, d * 0.5), MAG, 14, 0.45, tri) + [
                   OB("carguero", 560, 1290, 1100, z=0.55, keys=arranque(560, 1290, d, "derecha", 300, 60) + [{"t": 0, "rot": -1.5}, {"t": d * 0.5, "rot": 1.5, "ease": "suave"}, {"t": d, "rot": -1}]),
                   brillo(540, 1300, 520, MAG, 0.25, 0.44, pulso=[0.12, 0.8])] + lineas_vel(900, 1300, 2, "#ffffffaa"),
             cam(1.12, 1.0, (560, 1250)), vineta=0.4, sfx=[(0.0, "whoosh", -14), (0.1, "ola", -18), (0.3, "trazo", -20)])


@v.plano(4, "el triángulo de las Bermudas: el mapa del Atlántico y el triángulo que se dibuja")
def _(d):
    return P(MAPA, [mapa()] + triangulo(0.05, max(0.6, d * 0.6)),
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.3, d - 0.05, "BERMUDAS", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "trazo", -18), (0.5, "ding", -20)])


@v.plano(9, "entre Florida, Puerto Rico y las islas Bermudas: se encienden los tres vértices a medida que se nombran")
def _(d):
    t0 = v.w(9)
    els = [mapa()] + triangulo(0.0, 0.01)
    for i, (k, col) in enumerate((("miami", CIAN), ("sanjuan", LIMA), ("bermuda", ORO))):
        t = max(0.05, v.w((14, 15, 19)[i]) - t0)
        els.append(senala(*V[k], t, d - 0.05, 70, col))
    return P(MAPA, els, cam(1.0, 1.04, (560, 1050)), "corte",
             hud=[contexto(max(0.05, v.w(14) - t0), d - 0.05, "FLORIDA · PUERTO RICO · BERMUDAS")], sfx=[(max(0.05, v.w(14) - t0), "pop", -18), (max(0.1, v.w(15) - t0), "pop", -18), (max(0.2, v.w(19) - t0), "pop", -18)])


@v.plano(21, "su fama nació en 1964: una revista de bolsillo cae girando sobre la mesa")
def _(d):
    return P(OFI, [BG("bg_estudio_1800"), OB("revista", 540, 1150, 620, z=0.55, keys=[{"t": 0, "y": 600, "rot": -40, "escala": 0.7}, {"t": min(0.5, d * 0.4), "y": 1150, "rot": -6, "escala": 1.0, "ease": "rebote"}, {"t": d, "rot": -3}])],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.2, d - 0.05, 1900, 1964, max(0.6, d * 0.5), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(min(0.5, d * 0.4), "golpe", -16)])


@v.plano(30, "con un artículo de revista: la portada de cerca, con su remolino y su triángulo")
def _(d):
    return P(OFI, [BG("bg_estudio_1800"), OB("revista", 540, 1150, 860, z=0.55, keys=[{"t": 0, "rot": -3, "escala": 1.0}, {"t": d, "rot": 0, "escala": 1.06}]),
                   brillo(540, 1150, 300, "#ffd23f", 0.25, 0.56, pulso=[0.12, 0.9])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "1 ARTÍCULO", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(36, "sobre barcos y aviones desaparecidos: un barco y un avión se desvanecen en el triángulo")
def _(d):
    t = max(0.6, d * 0.55)
    return P(MAPA, [mapa()] + triangulo(0.0, 0.01) + [brillo(640, 1080, 360, MAG, 0.25, 0.5, pulso=[0.15, 0.9]),
                    OB("carguero", 640, 1150, 300, z=0.55, keys=[{"t": 0, "x": 760, "op": 1}, {"t": t, "x": 620, "op": 0, "ease": "suave"}]),
                    OB("avion", 600, 880, 260, z=0.56, keys=[{"t": 0, "x": 760, "op": 1}, {"t": t + 0.2, "x": 560, "op": 0, "ease": "suave"}])],
             cam(1.0, 1.06, (620, 1050)), "corte", hud=[cap(0.3, d - 0.05, "DESAPARECIDOS", "#ffffff", "#ff3df2e6", 100, y=560)], sfx=[(0.3, "zap", -18), (t, "brillo", -20)])


@v.plano(40, "¿y qué dicen los datos?: una lupa enorme pasa por encima del mapa")
def _(d):
    return P(MAPA, [mapa()] + triangulo(0.0, 0.01, MAG, 8) + [OB("lupa2", 640, 1080, 520, z=0.6, keys=[{"t": 0, "x": 860, "y": 1300, "rot": 10}, {"t": d, "x": 560, "y": 980, "rot": -5, "ease": "suave"}])],
             cam(1.0, 1.06, (600, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¿Y LOS DATOS?", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(45, "la agencia del océano de Estados Unidos lo tiene claro: una investigadora revisa las cifras en una pantalla")
def _(d):
    s = C.SUELO["bg_oficina_gris"]
    return P(OFI, [BG("bg_oficina_gris"), PZ("investigadora", 330, s, 820, z=0.55, keys=[{"t": 0, "x": 300}, {"t": d, "x": 340, "ease": "suave"}]),
                   OB("pantalla_ordenador", 780, 1080, 420, z=0.5, keys=aparece(0.05, 0.3)),
                   barra(700, 1160, 140, 0.3, 0.7, CIAN, 60, 0.52), barra(780, 1160, 145, 0.4, 0.8, LIMA, 60, 0.52), barra(860, 1160, 138, 0.5, 0.9, ORO, 60, 0.52)],
             cam(1.0, 1.04, (560, 1100)), "corte", hud=[contexto(0.15, d - 0.05, "AGENCIA DEL OCÉANO · EE. UU.")], sfx=[(0.3, "senal", -20)])


@v.plano(55, "allí no desaparecen más barcos ni aviones: un buque cruza el triángulo del mapa y sale tan tranquilo")
def _(d):
    return P(MAPA, [mapa()] + triangulo(0.0, 0.01, MAG, 8) + [OB("carguero", 600, 1150, 300, z=0.55, keys=[{"t": 0, "x": 900, "y": 1300}, {"t": d, "x": 330, "y": 950, "ease": "lineal"}]),
                    OB("avion", 600, 800, 260, z=0.56, keys=[{"t": 0, "x": 200, "y": 1300}, {"t": d, "x": 950, "y": 700, "ease": "lineal"}])],
             cam(1.0, 1.05, (580, 1050)), "corte", hud=[cap(0.2, d - 0.05, "NO HAY MÁS", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(63, "que en otras zonas igual de transitadas: dos barras iguales")
def _(d):
    return P(MAPA, [mapa()] + triangulo(0.0, 0.01, MAG, 6) + [barra(300, 1500, 640, 0.2, 0.8, MAG, 240), barra(780, 1500, 640, 0.4, 1.0, CIAN, 240),
                    OB("carguero", 300, 1580, 260, z=0.62), OB("carguero", 780, 1580, 260, z=0.62)],
             cam(1.0, 1.04, (540, 1200)), "corte",
             hud=[cap(0.05, d - 0.05, "BERMUDAS", "#ffffff", "#ff3df2e6", 56, y=760, x=290), cap(0.1, d - 0.05, "OTRAS ZONAS", "#141414", "#2ff3ffe6", 56, y=760, x=790)],
             sfx=[(0.5, "pop", -18), (0.7, "pop", -18)])


@v.plano(71, "los guardacostas solo encuentran causas físicas: un guardacostas con los informes y la lupa")
def _(d):
    s = C.SUELO["bg_oficina_gris"]
    return P(OFI, [BG("bg_oficina_gris"), PZ("guardacostas", 380, s, 840, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}]),
                   OB("pantalla_ordenador", 790, 960, 440, z=0.45, keys=aparece(0.1, 0.3)), {**OB("huracan", 790, 930, 170, z=0.47, keys=aparece(0.3, 0.3)), "anim": {"girar": -120}},
                   OB("lupa2", 800, 1300, 280, z=0.6, keys=[{"t": 0, "rot": 0, "x": 860}, {"t": d, "rot": -8, "x": 760, "ease": "suave"}])],
             cam(1.0, 1.04, (560, 1100)), "corte", hud=[cap(0.3, d - 0.05, "CAUSAS FÍSICAS", "#141414", "#5dff8ae6", 96, y=560)], sfx=[(0.2, "pop", -20)])


@v.plano(77, "¿y los seguros?: una póliza cae sobre el mapa")
def _(d):
    return P(MAPA, [mapa(), OB("poliza", 540, 1150, 560, z=0.6, keys=[{"t": 0, "y": 500, "rot": 20, "escala": 0.8}, {"t": min(0.45, d * 0.5), "y": 1150, "rot": -4, "escala": 1.0, "ease": "rebote"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿SEGUROS?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(min(0.45, d * 0.5), "golpe", -18)])


@v.plano(80, "no cobran más por cruzarlo: el sello verde y dos precios iguales")
def _(d):
    return P(MAPA, [mapa(), OB("poliza", 540, 1150, 600, z=0.6, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": -2}]), senala(670, 1380, 0.3, d - 0.05, 110, LIMA)],
             cam(1.0, 1.06, (560, 1200)), "corte", hud=[cap(0.2, d - 0.05, "NO COBRAN MÁS", "#141414", "#5dff8ae6", 100, y=560)], sfx=[(0.3, "ding", -18)])


@v.plano(85, "entonces, ¿por qué hay accidentes?: el buque cabecea en un mar de tormenta")
def _(d):
    return P(GRIS, [BG("bg_mar_tormenta"), OB("carguero", 560, SM + 380, 1000, z=0.55, keys=[{"t": 0, "rot": -4, "y": SM + 360}, {"t": d * 0.5, "rot": 4, "y": SM + 400, "ease": "suave"}, {"t": d, "rot": -3, "y": SM + 370, "ease": "suave"}])],
             cam(1.0, 1.05, (560, 1200), temblor=2), "corte", hud=[cap(0.2, d - 0.05, "¿POR QUÉ?", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "ola", -16), (0.3, "rumor", -20)])


@v.plano(90, "una de las zonas con más tráfico del mundo: el mapa se llena de barcos y aviones que lo cruzan")
def _(d):
    return P(MAPA, [mapa()] + triangulo(0.0, 0.01, MAG, 6) + trafico(d, 16, 3),
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.3, d - 0.05, "MUCHO TRÁFICO", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.2, "whoosh", -18), (0.5, "senal", -22)])


@v.plano(101, "por allí pasan muchísimos barcos y aviones: buques en el mar y un avión que cruza el cielo")
def _(d):
    return P(MAR, [BG("bg_mar_abierto"), OB("carguero", 300, SM + 20, 260, z=0.4, keys=[{"t": 0, "x": 360}, {"t": d, "x": 260}]),
                   OB("carguero", 820, SM + 120, 520, z=0.45, keys=[{"t": 0, "x": 900}, {"t": d, "x": 760}]),
                   OB("carguero", 540, SM + 520, 1100, z=0.55, keys=[{"t": 0, "x": 760}, {"t": d, "x": 420, "ease": "lineal"}]),
                   OB("avion", 540, 520, 420, z=0.5, keys=[{"t": 0, "x": 1100, "y": 560}, {"t": d, "x": 140, "y": 470, "ease": "lineal"}])],
             cam(1.0, 1.04, (540, 1100)), "corte", sfx=[(0.1, "whoosh", -16), (0.3, "ola", -20)])


@v.plano(108, "la cruza una corriente muy rápida, la del Golfo: una banda de flechas sube pegada a la costa")
def _(d):
    els = [mapa()] + triangulo(0.0, 0.01, MAG, 6)
    for k, dx in enumerate((0, 40, 80)):
        els.append(flecha([[360 + dx, 1620], [330 + dx, 1300], [380 + dx, 1000], [520 + dx, 700], [760 + dx, 420]], 0.1 + k * 0.15, max(0.7, d * 0.6) + k * 0.15, CIAN, 12, z=0.6))
    return P(MAPA, els, cam(1.0, 1.05, (520, 1050)), "corte", hud=[cap(0.3, d - 0.05, "CORRIENTE", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "agua", -18)])


@v.plano(115, "la del Golfo: el agua corre a toda velocidad, vista desde arriba")
def _(d):
    return P(MAR, [BG("bg_mar_arriba")] + lineas_vel(700, 600, 11, "#2ff3ffcc") + lineas_vel(500, 900, 12, "#2ff3ffcc") + lineas_vel(800, 1150, 13, "#ffffffaa")
             + [OB("carguero", 540, 900, 420, z=0.55, keys=[{"t": 0, "x": 300, "y": 1100, "rot": -30}, {"t": d, "x": 760, "y": 700, "rot": -30, "ease": "lineal"}])],
             cam(1.0, 1.05, (540, 950)), "corte", hud=[cap(0.05, d - 0.05, "GOLFO", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.1, "agua", -18)])


@v.plano(118, "y es paso de muchas tormentas: el buque bajo la lluvia y las olas")
def _(d):
    return P(GRIS, [BG("bg_mar_tormenta"), OB("carguero", 560, SM + 300, 760, z=0.55, keys=[{"t": 0, "rot": 3, "x": 620}, {"t": d * 0.5, "rot": -4, "x": 560, "ease": "suave"}, {"t": d, "rot": 2, "x": 520, "ease": "suave"}]),
                    brillo(800, 400, 300, "#e8f0ff", 0.0, 0.3, keys=[{"t": 0, "op": 0}, {"t": d * 0.4, "op": 0}, {"t": d * 0.42, "op": 1}, {"t": d * 0.55, "op": 0}])],
             cam(1.0, 1.05, (560, 1100), temblor=2), "corte", hud=[cap(0.15, d - 0.05, "TORMENTAS", "#ffffff", "#141428e6", 120, y=560)], sfx=[(0.1, "rumor", -14), (0.4, "golpe", -16)])


@v.plano(124, "y huracanes: un huracán avanza sobre el mar visto desde arriba")
def _(d):
    return P(MAR, [BG("bg_mar_arriba"),
                   {**OB("huracan", 540, 900, 760, z=0.5, keys=[{"t": 0, "x": 760, "y": 760}, {"t": d, "x": 460, "y": 1000, "ease": "suave"}]), "anim": {"girar": -90}}]
             + lineas_vel(900, 700, 5, "#ffffffaa"),
             cam(1.0, 1.04, (540, 950)), "corte", hud=[cap(0.05, d - 0.05, "HURACANES", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.1, "rumor", -14)], energia=0.8)


@v.plano(126, "más tráfico, más accidentes: el mapa abarrotado y algún destello rojo")
def _(d):
    return P(MAPA, [mapa()] + triangulo(0.0, 0.01, MAG, 6) + trafico(d, 24, 8, rojos=(2, 9, 17)),
             cam(1.0, 1.06, (560, 1050)), "corte", hud=[cap(0.03, d - 0.05, "TRÁFICO", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.2, "whoosh", -18)])


@v.plano(130, "¿te daría miedo cruzarlo? (bucle): el buque vuelve a cruzar el triángulo de neón sobre el mar")
def _(d):
    tri = [[60, 1580], [540, 860], [1020, 1580], [60, 1580]]
    return P(MAR, [BG("bg_mar_abierto")] + triangulo(0.0, 0.3, MAG, 14, 0.45, tri) + [
                   OB("carguero", 560, 1290, 1100, z=0.55, keys=[{"t": 0, "x": 760, "rot": 1}, {"t": d, "x": 520, "rot": -1, "ease": "lineal"}]),
                   brillo(540, 1300, 520, MAG, 0.25, 0.44, pulso=[0.12, 0.8])],
             cam(1.0, 1.1, (560, 1250)), "corte", hud=[cap(0.15, d - 0.05, "¿Y TÚ?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "ola", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=560):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(128, "micro: más accidentes")(micro(GRIS, lambda d: [BG("bg_mar_tormenta"), OB("carguero", 540, SM + 400, 1200, z=0.55, keys=[{"t": 0, "rot": -5}, {"t": d, "rot": 3}])],
                                                    "MÁS ACCIDENTES", col="#ffffff", cap_f="#ff3d3de6", sfx="impacto", foco=(540, 1200)))

golpes(v, n=9, deja=1.0, maximo=0.7)
partir(v, n=3)
v.construir("2026-12-09-banco-f-03-triangulo-bermudas", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1212, "db": -13},
            claves=["misterio", "triángulo", "Bermudas", "Florida", "Puerto", "Rico", "sesenta", "revista", "desaparecidos", "datos",
                    "océano", "Estados", "Unidos", "transitadas", "guardacostas", "físicas", "seguros", "cobran", "accidentes", "tráfico",
                    "barcos", "aviones", "corriente", "Golfo", "huracanes", "miedo"],
            ep_extra={"sfx_bajo_voz": True})
