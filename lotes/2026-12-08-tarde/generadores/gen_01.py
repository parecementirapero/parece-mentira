"""01 · La Luna está encogiendo (y tiembla) — método denso, estilo del vídeo largo. Lote 2026-12-08-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]   (sin voz: tiempos provisionales)"""
import math, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1208t as C  # noqa: E402
from comun_1208t import *  # noqa: E402,F401,F403
import ilus_1208t  # noqa: E402

SVG = ilus_1208t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
C.SVG_DIR = os.path.join(sys.argv[1], "svg")   # biblioteca del motor + arte del lote (para medir piezas con PZ)
NEGRO = ["#02030a", "#0a1030"]
GRIS = ["#05060c", "#1a1c24"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
FONDO_ESP = "bg_esp_violeta"


def funde(t, dur=0.35):
    """Claves de opacidad: el primero se va y el segundo llega en t (para pasar de una pieza a otra en el mismo sitio)."""
    return ([{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + dur, "op": 0}], [{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + dur, "op": 1}])


def luna_gira(x, y, ancho, d, rot0=0, rot1=10, z=0.45, grietas=1.0, extra=None):
    """La Luna con escarpes girando despacio (las dos capas con las mismas claves)."""
    k = (extra or []) + [{"t": 0, "rot": rot0}, {"t": d, "rot": rot1, "ease": "lineal"}]
    return [OB("luna_oculta", x, y, ancho, z=z, keys=list(k)), OB("luna_grietas", x, y, ancho, z=z + 0.01, keys=list(k) + [{"t": 0, "op": grietas}])]


# fondo que dura: la sonda cruza el cielo durante el tramo de la LRO y las fotos
def sonda_fondo(d):
    return OB("sonda_lro", 0, 0, 260, z=0.2, keys=recorrido(v.w(59), v.w(73), (-200, 560), (1280, 470), d))


@v.plano(0, "gancho: la Luna enorme gira, se encoge y se le abren los escarpes")
def _(d):
    t = min(0.9, d * 0.5)
    base = arranque(540, 1020, d, "abajo", 300, 30)
    k = [{**x} for x in base]
    for x in k:
        x.pop("escala", None)
    esc = [{"t": 0, "escala": 1.08}, {"t": d, "escala": 0.9, "ease": "suave"}]
    return P(NEGRO, [BG(FONDO_ESP), OB("luna_oculta", 540, 1020, 1000, z=0.45, keys=k + esc + [{"t": 0, "rot": -14}, {"t": d, "rot": 6, "ease": "lineal"}]),
                     OB("luna_grietas", 540, 1020, 1000, z=0.46, keys=k + esc + [{"t": 0, "rot": -14, "op": 0.2}, {"t": t, "op": 1}, {"t": d, "rot": 6, "ease": "lineal"}]),
                     brillo(540, 1020, 620, "#9ab0ff", 0.25, 0.3)] + [flecha([[540 + 560 * math.cos(a), 1020 + 560 * math.sin(a)], [540 + 470 * math.cos(a), 1020 + 470 * math.sin(a)]], 0.2, 0.7, CIAN, 10, z=0.6)
                                                                    for a in (math.radians(30), math.radians(150), math.radians(270))],
             cam(1.12, 1.0, (540, 1020)), vineta=0.35, sfx=[(0.0, "rumor", -14), (0.3, "golpe", -18)])


@v.plano(4, "y al encogerse, tiembla: la Luna vibra y salen ondas")
def _(d):
    return P(NEGRO, [BG(FONDO_ESP)] + luna_gira(540, 1000, 820, d, 6, 12, extra=tiembla(540, 1000, 0.15, d - 0.1, 12, 0.05)) + ondas(540, 1000, 0.2, d, 0.4, r1=520, color=CIAN),
             cam(1.0, 1.05, (540, 1000), temblor=4), "corte", hud=[cap(0.3, d - 0.05, "TIEMBLA", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "rumor", -12)])


@v.plano(8, "por dentro todavía guarda calor: la Luna en corte con el núcleo que brilla")
def _(d):
    return P(NEGRO, [BG(FONDO_ESP), OB("luna_corte", 540, 1150, 980, z=0.45, keys=aparece(0.0, 0.35)),
                     brillo(540, 1400, 260, "#ff7a2a", 0.7, 0.5, pulso=[0.2, 0.6])],
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.3, d - 0.05, "CALOR", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.1, "brillo", -18)])


@v.plano(13, "y al enfriarse se contrae: el interior pasa de rojo a azul y unas flechas aprietan hacia dentro")
def _(d):
    t = min(0.5, d * 0.3)
    a, b = funde(t, 0.6)
    fl = [flecha([[540 + 600 * math.cos(r), 1150 + 600 * math.sin(r)], [540 + 470 * math.cos(r), 1150 + 470 * math.sin(r)]], t, t + 0.4, CIAN, 12, z=0.6)
          for r in (math.radians(-160), math.radians(-90), math.radians(-20))]
    return P(NEGRO, [BG(FONDO_ESP), OB("luna_corte", 540, 1150, 980, z=0.45, keys=a + [{"t": 0, "escala": 1.0}, {"t": d, "escala": 0.93, "ease": "suave"}]),
                     OB("luna_corte_fria", 540, 1150, 980, z=0.46, keys=b + [{"t": 0, "escala": 1.0}, {"t": d, "escala": 0.93, "ease": "suave"}])] + fl,
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(t + 0.1, d - 0.05, "SE CONTRAE", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(t, "zap", -18)])


@v.plano(18, "como una uva: la uva verde junto a la Luna, del mismo tamaño")
def _(d):
    return P(["#1a1c2a", "#06060e"], [BG("bg_cocina"), BANDA(), brillo(540, 1150, 500, "#fff1d8", 0.2, 0.1),
                                       PZ("uva_sola", 360, SUELO["bg_cocina"], 560, z=0.5, keys=aparece(0.05, 0.4)),
                                       OB("luna_oculta", 790, 1220, 380, z=0.5, keys=aparece(0.3, 0.4) + [{"t": 0.3, "rot": 0}, {"t": d, "rot": 20}])],
             cam(1.0, 1.05, (560, 1200)), "corte", hud=[cap(0.3, d - 0.05, "UVA", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.05, "pop", -18)])


@v.plano(22, "que se seca hasta ser una pasa: la uva se arruga y se convierte en pasa")
def _(d):
    t = min(0.6, d * 0.35)
    a, b = funde(t, 0.7)
    return P(["#1a1c2a", "#06060e"], [BG("bg_cocina"), BANDA(), *sol(160, 600, 120, z=0.3),
                                       PZ("uva_sola", 540, SUELO["bg_cocina"], 760, z=0.5, keys=a + [{"t": 0, "ex": 1, "ey": 1}, {"t": t + 0.7, "ex": 0.85, "ey": 0.8}]),
                                       PZ("pasa", 540, SUELO["bg_cocina"], 760, z=0.51, keys=b + [{"t": t, "escala": 1.15}, {"t": d, "escala": 1.0, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1250)), "corte", hud=[cap(t + 0.3, d - 0.05, "PASA", "#ffffff", "#8a4a3ae6", 130, y=600)], sfx=[(t, "trazo", -18)])


@v.plano(28, "pero la superficie es dura y frágil: la corteza en primer plano, con sus bloques de roca")
def _(d):
    return P(NEGRO, [BG(FONDO_ESP), OB("luna_corte", 540, 1300, 1700, z=0.45, keys=[{"t": 0, "x": 600}, {"t": d, "x": 480, "ease": "suave"}]),
                     senala(300, 980, 0.4, d - 0.05, 150, ORO)],
             cam(1.0, 1.06, (420, 1100)), "corte", hud=[cap(0.3, d - 0.05, "DURA Y FRÁGIL", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.4, "tic", -18)])


@v.plano(38, "en vez de arrugarse, se rompe: un plato cae y se parte en dos")
def _(d):
    t = min(0.55, d * 0.4)
    a, b = funde(t, 0.05)
    return P(["#1a1c2a", "#06060e"], [BG("bg_cocina"), BANDA(),
                                       OB("plato", 540, 1300, 760, z=0.5, keys=a + cae(0.0, t + 0.15, 700, 1300, 0.05)),
                                       OB("plato_roto", 540, 1300, 760, z=0.51, keys=b + [{"t": t, "y": 1300, "escala": 1.0}, {"t": t + 0.1, "escala": 1.04}, {"t": t + 0.25, "escala": 1.0}]),
                                       brillo(540, 1300, 200, "#ffffff", 0.6, 0.55, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.05, "op": 1}, {"t": t + 0.4, "op": 0}])],
             cam(1.0, 1.05, (540, 1250)), "corte", hud=[cap(t + 0.05, d - 0.05, "SE ROMPE", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(t, "golpe", -12), (t + 0.02, "zap", -18)])


@v.plano(44, "un trozo de suelo se monta encima del de al lado: el bloque derecho sube por la falla y monta sobre el izquierdo")
def _(d):
    t0, t1 = 0.25, min(d - 0.2, 1.6)
    return P(NEGRO, [BG("bg_luna_superficie_estrellas"), {"tipo": "forma", "forma": "rect", "ancho": 1200, "alto": 1100, "relleno": "#06060c", "x": 540, "y": 1700, "z": 0.2},
                     OB("falla_a", 540, 1250, 1060, z=0.45),
                     OB("falla_b", 540, 1250, 1060, z=0.46, keys=[{"t": 0, "x": 540, "y": 1250}, {"t": t0, "x": 540, "y": 1250}, {"t": t1, "x": 490, "y": 1130, "ease": "suave"}]),
                     flecha([[740, 1450], [640, 1190]], t0, t0 + 0.4, ORO, 12, z=0.6), flecha([[300, 1060], [420, 1060]], t0 + 0.3, t0 + 0.6, "#ffffffaa", 8, z=0.6)],
             cam(1.0, 1.05, (540, 1200), temblor=2), "corte", hud=[cap(0.15, d - 0.05, "SE MONTA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(t0, "rumor", -14), (t1 - 0.2, "golpe", -16)])


@v.plano(55, "y deja un escalón: anillo sobre el escalón nuevo")
def _(d):
    return P(NEGRO, [BG("bg_luna_superficie_estrellas"), {"tipo": "forma", "forma": "rect", "ancho": 1200, "alto": 1100, "relleno": "#06060c", "x": 540, "y": 1700, "z": 0.2},
                     OB("falla_a", 540, 1250, 1060, z=0.45), OB("falla_b", 490, 1130, 1060, z=0.46), senala(470, 1060, 0.1, d - 0.05, 120, CIAN),
                     PZ("astronauta", 300, 1140, 170, z=0.5, keys=[{"t": 0, "x": 260}, {"t": d, "x": 330, "ease": "suave"}])],
             cam(1.25, 1.35, (470, 1100)), "corte", hud=[cap(0.1, d - 0.05, "ESCALÓN", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "ding", -18)])


@v.plano(59, "la sonda LRO de la NASA: la sonda pasa por encima de la Luna llena de escarpes")
def _(d):
    return P(NEGRO, [BG(FONDO_ESP)] + luna_gira(540, 1700, 1400, d, 0, 6, z=0.35)
             + [OB("sonda_lro", 540, 900, 560, z=0.55, keys=[{"t": 0, "x": 1000, "y": 860}, {"t": d, "x": 300, "y": 960, "ease": "lineal"}, {"t": 0, "rot": -8}, {"t": d, "rot": 4}]),
                flecha([[560, 1010], [560, 1180]], 0.3, 0.6, CIAN, 6, disc=[18, 12], z=0.5)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "SONDA LRO", "#141414", "#ffffffe6", 110, y=600)], sfx=[(0.1, "senal", -18)])


@v.plano(67, "ha fotografiado más de tres mil quinientos: fotos de escarpes que caen y se apilan; el contador corre")
def _(d):
    r = random.Random(4)
    els = [BG(FONDO_ESP), sonda_fondo(d)]
    for i in range(7):
        x, y = r.uniform(300, 780), r.uniform(980, 1250)
        ti = 0.05 + i * min(0.18, d / 9)
        els.append(OB(["foto_escarpe", "foto_escarpe_2", "foto_escarpe_3"][i % 3], x, y, 380, z=0.4 + i * 0.01,
                      keys=[{"t": 0, "op": 0}, {"t": ti, "op": 0, "y": y - 500, "rot": r.uniform(-30, 30)}, {"t": ti + 0.05, "op": 1}, {"t": ti + 0.3, "y": y, "rot": r.uniform(-12, 12), "ease": "salida"}]))
    return P(NEGRO, els, cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 3500, max(0.6, d * 0.6), "", contar_prefijo="+", tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "pop", -20), (0.4, "pop", -22), (0.7, "pop", -22)])


@v.plano(73, "los astronautas del Apolo diecisiete: el módulo lunar y un astronauta que camina")
def _(d):
    S = SUELO["bg_luna_superficie_estrellas"]
    return P(NEGRO, [BG("bg_luna_superficie_estrellas"), OB("tierra_azul", 820, 420, 200, z=0.1),
                     PZ("modulo_lunar", 330, S + 60, 560, z=0.4, pie=40),
                     PZ("astronauta", 700, S + 140, 420, z=0.55, keys=[{"t": 0, "x": 820, "rot": -3}, {"t": d * 0.5, "rot": 3}, {"t": d, "x": 640, "rot": -3, "ease": "lineal"}]),
                     {"tipo": "particulas", "clase": "polvo", "color": "#d8d4ca", "area": [560, S + 100, 900, S + 160], "n": 14, "tam": [2, 5], "vel": [-20, -10], "z": 0.6, "semilla": 3}],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "APOLO 17", "#141414", "#ffffffe6", 120, y=600)], sfx=[(0.2, "senal", -20)])


@v.plano(78, "tuvieron que subir uno en zigzag: el vehículo sube el escarpe en zigzag")
def _(d):
    zz = [(540, 1560), (180, 1320), (860, 1250), (260, 1160), (820, 1080)]
    n = len(zz) - 1
    ks = []
    for i, (x, y) in enumerate(zz):
        t = d * i / n
        ks.append({"t": round(t, 3), "x": x, "y": y - 50 * (1 - (1560 - y) / 600), "escala": 1 - (1560 - y) / 1400, "ease": "suave"})
    esp = [{"t": round(d * i / n, 3), "ex": (-1 if zz[min(i + 1, n)][0] > x else 1)} for i, (x, y) in enumerate(zz[:-1])]
    return P(GRIS, [BG("bg_escarpe"), OB("rover_lunar", 540, 1500, 440, z=0.55, keys=ks + esp),
                    flecha([[540, 1560], [180, 1320], [860, 1250], [260, 1160], [820, 1080]], 0.0, d * 0.95, ORO, 8, disc=[22, 14], punta=False, z=0.5)],
             cam(1.0, 1.04, (540, 1250)), "corte", hud=[cap(0.2, d - 0.05, "ZIGZAG", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "rumor", -18)])


@v.plano(84, "con su vehículo lunar: primer plano del vehículo que bota por el suelo")
def _(d):
    return P(GRIS, [BG("bg_escarpe"), OB("rover_lunar", 540, 1500, 860, z=0.55, keys=[{"t": 0, "x": 380}, {"t": d, "x": 700, "ease": "lineal"}] + flota(d, 8, 1500, 0.35)),
                    {"tipo": "particulas", "clase": "polvo", "color": "#d8d4ca", "area": [100, 1650, 600, 1760], "n": 20, "tam": [3, 7], "vel": [-60, -20], "z": 0.6, "semilla": 5}],
             cam(1.0, 1.06, (540, 1450)), "corte", hud=[cap(0.15, d - 0.05, "VEHÍCULO LUNAR", "#141414", "#ffffffe6", 96, y=600)], sfx=[(0.1, "rumor", -16)])


@v.plano(88, "medía unos ochenta metros: una regla vertical mide el escarpe y el astronauta diminuto al pie")
def _(d):
    return P(GRIS, [BG("bg_escarpe"), flecha([[950, 1400], [950, 990]], 0.1, 0.6, ORO, 12, z=0.6), flecha([[950, 990], [950, 1400]], 0.1, 0.6, ORO, 12, z=0.6),
                    PZ("astronauta", 640, 1460, 80, z=0.55, keys=[{"t": 0, "x": 600}, {"t": d, "x": 660}]), senala(640, 1430, 0.5, d - 0.05, 60, CIAN)],
             cam(1.0, 1.05, (700, 1200)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 80, max(0.5, d * 0.5), " M", tam=130, color="#141414", capsula="#ffd23fe6", y=600, contar_prefijo="≈")], sfx=[(0.1, "trazo", -18)])


@v.plano(92, "en total la Luna se ha estrechado: la Luna entre dos flechas que se cierran")
def _(d):
    return P(NEGRO, [BG(FONDO_ESP)] + luna_gira(540, 1050, 820, d, 0, 8, extra=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 0.94, "ease": "suave"}])
             + [flecha([[40, 1050], [110, 1050]], 0.1, 0.5, CIAN, 12, z=0.6), flecha([[1040, 1050], [970, 1050]], 0.1, 0.5, CIAN, 12, z=0.6),
                {"tipo": "forma", "forma": "rect", "ancho": 6, "alto": 900, "relleno": "#2ff3ff", "x": 130, "y": 1050, "z": 0.55, "keys": [{"t": 0, "x": 130}, {"t": d, "x": 170, "ease": "suave"}]},
                {"tipo": "forma", "forma": "rect", "ancho": 6, "alto": 900, "relleno": "#2ff3ff", "x": 950, "y": 1050, "z": 0.55, "keys": [{"t": 0, "x": 950}, {"t": d, "x": 910, "ease": "suave"}]}],
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "MÁS ESTRECHA", "#141414", "#2ff3ffe6", 100, y=600)], sfx=[(0.1, "trazo", -18)])


@v.plano(99, "unos cincuenta metros: el contador baja a menos cincuenta")
def _(d):
    return P(NEGRO, [BG(FONDO_ESP)] + luna_gira(540, 1050, 780, d, 8, 12) + [OB("regla", 540, 1500, 700, z=0.6, keys=aparece(0.05, 0.3))],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 50, max(0.4, d * 0.5), " M", contar_prefijo="−", tam=140, color="#ffffff", capsula="#ff3d3de6", y=600)], sfx=[(0.05, "pop", -18)])


@v.plano(102, "¿y sigue pasando?: la Luna sola, quieta, y una interrogación que late")
def _(d):
    return P(NEGRO, [BG(FONDO_ESP)] + luna_gira(540, 1100, 900, d, 12, 16, extra=[{"t": 0, "escala": 0.9}, {"t": d, "escala": 1.0, "ease": "suave"}])
             + [brillo(540, 1100, 560, MAG, 0.25, 0.3, pulso=[0.2, 0.6])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "¿SIGUE?", "#ffffff", "#ff3df2e6", 130, y=600)], sfx=[(0.1, "subida", -18)], energia=0.4)


@v.plano(105, "los sismógrafos del Apolo registraron: el sismómetro en el suelo de la Luna y un astronauta al lado")
def _(d):
    S = SUELO["bg_luna_superficie_estrellas"]
    return P(NEGRO, [BG("bg_luna_superficie_estrellas"), PZ("modulo_lunar", 200, S + 20, 380, z=0.35, pie=40),
                     PZ("sismometro", 600, S + 120, 360, z=0.5, keys=aparece(0.05, 0.4)),
                     PZ("astronauta", 880, S + 170, 400, z=0.55, keys=[{"t": 0, "x": 900}, {"t": d, "x": 860}]),
                     ] + ondas(600, S + 60, 0.4, d, 0.5, r1=260, color=CIAN, ey=0.3),
             cam(1.0, 1.05, (600, 1150)), "corte", hud=[cap(0.3, d - 0.05, "SISMÓGRAFO", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.3, "senal", -18)])


@v.plano(110, "veintiocho terremotos poco profundos: la línea del sismograma se dispara y el contador sube a 28")
def _(d):
    return P(GRIS, [BG(FONDO_ESP), OB("sismograma", 540, 1150, 1500, z=0.5, keys=[{"t": 0, "x": 1300}, {"t": d, "x": 260, "ease": "lineal"}]),
                    {"tipo": "forma", "forma": "rect", "ancho": 6, "alto": 420, "relleno": "#ff3d3d", "x": 540, "y": 1150, "z": 0.6}],
             cam(1.0, 1.05, (540, 1150), temblor=2), "corte",
             hud=[contador(0.1, d - 0.05, 0, 28, max(0.5, d * 0.6), " SISMOS", miles=False, tam=120, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "rumor", -14)])


@v.plano(114, "hasta mil novecientos setenta y siete: la hoja del calendario corre de 1969 a 1977")
def _(d):
    return P(["#1a1c2a", "#06060e"], [BG("bg_oficina_gris"), BANDA(), OB("calendario_hoja", 540, 1150, 520, z=0.5, keys=aparece(0.05, 0.35) + late(0.9, 2, 0.06)),
                                       OB("sismograma_corto", 540, 1500, 900, z=0.45, keys=[{"t": 0, "x": 700}, {"t": d, "x": 380}])],
             cam(1.0, 1.05, (540, 1200)), "corte",
             hud=[contador(0.1, d - 0.05, 1969, 1977, max(0.6, d * 0.6), "", miles=False, tam=150, color="#141414", capsula="#ffffffe6", y=1130)], sfx=[(0.1, "pop", -18)])


@v.plano(120, "algunos de magnitud cinco: la Luna da una sacudida fuerte y la aguja llega al 5")
def _(d):
    return P(NEGRO, [BG(FONDO_ESP)] + luna_gira(540, 1150, 760, d, 16, 20, extra=tiembla(540, 1150, 0.1, d - 0.1, 20, 0.04)) + ondas(540, 1150, 0.1, d, 0.3, r1=560, color=ROJO, grosor=10),
             cam(1.0, 1.08, (540, 1150), temblor=8), "corte",
             hud=[contador(0.1, d - 0.05, 0, 5, max(0.4, d * 0.5), "", miles=False, contar_prefijo="MAGNITUD ", tam=110, color="#ffffff", capsula="#ff3d3de6", y=600)],
             sfx=[(0.05, "impacto", -12), (0.1, "rumor", -12)], energia=0.9)


@v.plano(124, "y ocho estaban cerca de esos escalones: en la Luna se encienden ocho puntos junto a los escarpes")
def _(d):
    r = random.Random(8)
    pts = [(380, 900), (640, 860), (720, 1080), (450, 1150), (560, 1320), (300, 1250), (800, 1300), (620, 1000)]
    els = [BG(FONDO_ESP)] + luna_gira(540, 1100, 900, d, 0, 4)
    for i, (x, y) in enumerate(pts):
        ti = 0.1 + i * min(0.12, d / 14)
        els.append(brillo(x, y, 60, ROJO, 0.9, 0.6, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 0}, {"t": ti + 0.1, "op": 1}], pulso=[0.2, 0.5]))
        els.append({"tipo": "forma", "forma": "circulo", "radio": 14, "relleno": "#ff3d3d", "x": x, "y": y, "z": 0.61, "keys": aparece(ti, 0.25)})
    return P(NEGRO, els, cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 8, max(0.4, d * 0.5), " CERCA", miles=False, tam=120, color="#ffffff", capsula="#ff3d3de6", y=600)], sfx=[(0.1, "pop", -20), (0.5, "pop", -20)])


@v.plano(131, "la Luna sigue encogiendo hoy (bucle): la Luna enorme gira, se encoge y tiembla un poco")
def _(d):
    esc = [{"t": 0, "escala": 1.0}, {"t": d, "escala": 0.86, "ease": "suave"}]
    return P(NEGRO, [BG(FONDO_ESP)] + luna_gira(540, 1020, 1000, d, -20, -6, extra=esc + tiembla(540, 1020, d * 0.5, d * 0.5 + 0.5, 8, 0.05))
             + [flecha([[540 + 580 * math.cos(a), 1020 + 580 * math.sin(a)], [540 + 470 * math.cos(a), 1020 + 470 * math.sin(a)]], 0.3, 0.8, CIAN, 10, z=0.6)
                for a in (math.radians(30), math.radians(150), math.radians(270))],
             cam(1.0, 1.08, (540, 1020)), "corte", hud=[cap(0.3, min(d - 0.05, 2.0), "HOY", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(0.2, "rumor", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600, tam=130):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, tam, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(43, "micro: se rompe (trozos)")(micro(["#1a1c2a", "#06060e"], lambda d: [BG("bg_cocina"), BANDA(), OB("plato_roto", 540, 1300, 900, z=0.5, keys=tiembla(540, 1300, 0, d, 6, 0.04))], None, sfx="zap", foco=(540, 1300)))
v.plano(70, "micro: 3.500")(micro(NEGRO, lambda d: [BG(FONDO_ESP), OB("foto_escarpe_2", 540, 1100, 520, z=0.5, keys=[{"t": 0, "rot": -6}, {"t": d, "rot": 4}])], "+3.500", foco=(540, 1100)))
v.plano(117, "micro: 1977")(micro(["#1a1c2a", "#06060e"], lambda d: [BG("bg_oficina_gris"), BANDA(), OB("sismograma_corto", 540, 1150, 1000, z=0.5, keys=[{"t": 0, "x": 600}, {"t": d, "x": 480}])], "1977", "#141414", "#ffffffe6", foco=(540, 1150)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2, largo=2.6)
v.construir("2026-12-08-tarde-01-la-luna-encoge", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1208, "db": -13},
            claves=["Luna", "encogiendo", "tiembla", "calor", "contrae", "uva", "pasa", "dura", "frágil", "rompe", "escalón", "LRO", "NASA",
                    "tres", "mil", "quinientos", "Apolo", "diecisiete", "zigzag", "vehículo", "ochenta", "cincuenta", "metros", "sismógrafos",
                    "veintiocho", "terremotos", "setenta", "siete", "cinco", "ocho", "escalones", "hoy"],
            ep_extra={"sfx_bajo_voz": True})
