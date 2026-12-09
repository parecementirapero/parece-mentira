"""02 · Siete años en tu estómago (el mito del chicle tragado) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-m.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209m as C  # noqa: E402
from comun_1209m import *  # noqa: E402,F401,F403
import ilus_1209m  # noqa: E402

SVG = ilus_1209m.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
ROJO_OSC = ["#2a0612", "#12020a"]
GRIS = ["#d8dde4", "#8a929c"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SO = C.SUELO["bg_oficina_gris"]
TW = 1000                       # ancho en pantalla de cuerpo_tubo (lienzo 900×1500) centrado en (540, 1000)
TS = TW / 900


def T(p):
    """Punto del lienzo de cuerpo_tubo → pantalla."""
    return (540 + (p[0] - 450) * TS, 1000 + (p[1] - 750) * TS)


TRAMO_EST = [T(p) for p in ilus_1209m.TUBO[:9]]
TRAMO_INT = [T(p) for p in ilus_1209m.TUBO[8:22]]
TRAMO_SAL = [T(p) for p in [(690, 1060), (640, 1200), (500, 1260), (450, 1330), (450, 1480)]]


def camino(pts, t0, t1):
    """Claves x, y que recorren `pts` a velocidad constante entre t0 y t1."""
    import math
    L = [0.0]
    for a, b in zip(pts, pts[1:]):
        L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    return [{"t": round(t0 + (t1 - t0) * l / L[-1], 3), "x": p[0], "y": p[1], "ease": "lineal"} for p, l in zip(pts, L)]


def cuerpo(z=0.4):
    return OB("cuerpo_tubo", 540, 1000, TW, z=z)


def chicle_en(pts, t0, t1, ancho=90, n="chicle", z=0.6):
    return OB(n, pts[0][0], pts[0][1], ancho, z=z, keys=camino(pts, t0, t1) + [{"t": 0, "rot": 0}, {"t": t1, "rot": 360}])


@v.plano(0, "gancho: un chicle rosa enorme cae dentro de un estómago gigante y rebota en el fondo")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), OB("estomago", 540, 1080, 980, z=0.4, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                        OB("chicle", 520, 1150, 380, z=0.6, keys=cae(0.0, 0.55, 600, 1150) + [{"t": 0, "rot": -20}, {"t": 0.55, "rot": 8}, {"t": d, "rot": 0}])],
             cam(1.2, 1.0, (540, 1080)), vineta=0.45, sfx=[(0.0, "whoosh", -16), (0.35, "golpe", -10)])


@v.plano(5, "eso dicen del chicle: un calendario pasa hojas a toda velocidad, siete años")
def _(d):
    return P(GRIS, [BG("bg_oficina_gris"), OB("calendario_taco", 540, 1020, 560, z=0.5, keys=tiembla(540, 1020, 0.1, d, 5)),
                    OB("chicle", 820, 1300, 200, z=0.6, keys=aparece(0.2, 0.3))]
             + [OB("calendario_hoja", 540, 1020, 500, z=0.55 + i * 0.001, keys=lanza(0.05 + i * 0.12, 0.5 + i * 0.12, (540, 1020), (1300 if i % 2 else -200, 500)) + [{"t": 0.05 + i * 0.12, "rot": 0}, {"t": 0.5 + i * 0.12, "rot": 60 if i % 2 else -60}]) for i in range(6)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[contador(0.1, d - 0.05, 0, 7, max(0.5, d * 0.5), " AÑOS", tam=130, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.1, "tictac", -18)])


@v.plano(9, "pero es un mito: el calendario se tacha en rojo")
def _(d):
    t = min(0.5, d * 0.35)
    return P(GRIS, [BG("bg_oficina_gris"), OB("calendario_taco", 540, 1020, 560, z=0.5, keys=[{"t": 0, "escala": 1.03}, {"t": d, "escala": 1.0}])] + tacha(540, 1020, t, 240),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "MITO", "#ffffff", "#ff3d3de6", 140, y=560)], sfx=[(t, "zap", -12)])


@v.plano(13, "¿qué pasa de verdad cuando te lo tragas?: el cuerpo por dentro, con el tubo digestivo entero")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), cuerpo(), OB("chicle", *T((452, 250)), 90, z=0.6, keys=late(0.3, 2, 0.15))],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "¿QUÉ PASA?", "#ffffff", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "subida", -18)])


@v.plano(21, "el chicle lleva una goma base: el chicle rosa se abre y por dentro asoma la goma gris")
def _(d):
    t = max(0.5, d * 0.4)
    return P(GRIS, [BG("bg_oficina_gris"), brillo(540, 1050, 360, "#ffffff", 0.4, 0.3),
                    OB("chicle", 540, 1050, 620, z=0.5, keys=[{"t": 0, "op": 1, "escala": 1.0}, {"t": t, "op": 0, "escala": 1.15, "ease": "suave"}]),
                    OB("chicle_base", 540, 1050, 560, z=0.52, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}] + late(t, 1, 0.06))],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "GOMA BASE", "#141414", "#ffffffe6", 120, y=560)], sfx=[(t, "pop", -14)])


@v.plano(27, "que tu cuerpo no puede digerir: dentro del estómago, burbujas de ácido rebotan contra la goma")
def _(d):
    els = [BG("bg_cuerpo"), OB("estomago", 540, 1080, 900, z=0.4), OB("chicle_base", 540, 1180, 260, z=0.55, keys=tiembla(540, 1180, 0.2, d, 4, 0.08))]
    for i, (x0, y0) in enumerate(((300, 900), (780, 950), (360, 1320), (760, 1300))):
        ti = 0.05 + i * 0.12
        els.append({"tipo": "forma", "forma": "circulo", "radio": 26, "relleno": "#b8ff7a", "op_relleno": 0.8, "x": x0, "y": y0, "z": 0.6,
                    "keys": lanza(ti, ti + 0.35, (x0, y0), (540 + (x0 - 540) * 0.35, 1180 + (y0 - 1180) * 0.35)) + [{"t": ti + 0.35, "op": 1}, {"t": ti + 0.6, "x": x0, "y": y0, "op": 0}]})
    return P(ROJO_OSC, els, cam(1.0, 1.05, (540, 1120)), "corte", hud=[cap(0.15, d - 0.05, "NO SE DIGIERE", "#141414", "#5dff8ae6", 110, y=560)],
             sfx=[(0.3, "pop", -20), (0.45, "pop", -20), (0.6, "pop", -20)])


@v.plano(33, "el azúcar y los sabores sí se digieren: del chicle rosa salen cristales de azúcar que se deshacen y queda gris")
def _(d):
    t = max(0.6, d * 0.5)
    return P(ROJO_OSC, [BG("bg_cuerpo"), OB("chicle", 540, 1080, 520, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0, "ease": "suave"}]),
                        OB("chicle_base", 540, 1080, 520, z=0.49),
                        OB("azucar", 540, 900, 600, z=0.6, keys=[{"t": 0, "y": 1080, "op": 0, "escala": 0.5}, {"t": 0.2, "op": 1}, {"t": t + 0.2, "y": 700, "op": 0, "escala": 1.4, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "AZÚCAR: SÍ", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.2, "brillo", -16)])


@v.plano(41, "pero la goma sigue entera: la goma gris, sola, late en el estómago")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), OB("estomago", 540, 1080, 900, z=0.4), OB("chicle_base", 540, 1180, 320, z=0.55, keys=late(0.2, 2, 0.1))],
             cam(1.1, 1.25, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "SIGUE ENTERA", "#141414", "#ffffffe6", 110, y=560)], sfx=[(0.2, "golpe", -18)])


@v.plano(46, "aun así no se queda pegada: la goma resbala por la pared del estómago hacia la salida")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), OB("estomago", 540, 1080, 900, z=0.4),
                        OB("chicle_base", 540, 1180, 240, z=0.55, keys=[{"t": 0, "x": 470, "y": 1200, "rot": 0}, {"t": d, "x": 760, "y": 1300, "rot": 160, "ease": "suave"}]),
                        flecha([[420, 1260], [620, 1330], [800, 1300]], 0.1, max(0.5, d * 0.6), LIMA, 9, z=0.6)],
             cam(1.0, 1.05, (560, 1150)), "corte", hud=[cap(0.15, d - 0.05, "NO SE PEGA", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.1, "roce", -18)])


@v.plano(52, "en menos de dos horas sale del estómago con la comida: en el cuerpo entero, el chicle baja al estómago y sale")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), cuerpo(), chicle_en(TRAMO_EST, 0.05, max(0.6, d * 0.8))],
             cam(1.0, 1.04, (540, 1000)), "corte",
             hud=[cap(0.05, d - 0.05, "< 2 H", "#141414", "#ffd23fe6", 120, y=1180)], sfx=[(0.1, "agua", -18)])


@v.plano(63, "recorre el intestino: el chicle va por el intestino enrollado dejando una estela")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), cuerpo(), flecha(TRAMO_INT, 0.0, d, CIAN, 8, z=0.55), chicle_en(TRAMO_INT, 0.0, d)],
             cam(1.25, 1.35, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "INTESTINO", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "agua", -20)])


@v.plano(66, "y acaba en las heces: el chicle sale por abajo del todo")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), cuerpo(), flecha(TRAMO_SAL, 0.0, max(0.4, d * 0.8), LIMA, 9, z=0.55), chicle_en(TRAMO_SAL, 0.0, max(0.4, d * 0.8))],
             cam(1.2, 1.3, (540, 1450)), "corte", hud=[cap(0.15, d - 0.05, "FUERA", "#141414", "#5dff8ae6", 130, y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(71, "tarda unos días, como mucho una semana: siete hojas de calendario se encienden en fila, una por día")
def _(d):
    els = [BG("bg_dormitorio")]
    for i in range(7):
        x, y = 150 + (i % 4) * 260, 900 + (i // 4) * 330
        ti = 0.05 + i * min(0.2, d / 9)
        els.append(OB("calendario_hoja", x, y, 230, z=0.5, keys=[{"t": 0, "op": 0.25}, {"t": ti, "op": 0.25}, {"t": ti + 0.1, "op": 1}] + late(ti, 1, 0.12)))
    return P(["#2a3050", "#101420"], els, cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 1, 7, max(0.8, d * 0.7), " DÍAS", contar_prefijo="≤ ", tam=120, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.1, "tic", -20), (0.4, "tic", -20), (0.7, "tic", -20), (1.0, "tic", -20)])


@v.plano(78, "los médicos que miran por dentro con cámaras: una cápsula con cámara avanza por dentro y su luz barre")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), {"tipo": "rayos", "x": 700, "y": 1050, "n": 1, "longitud": 700, "apertura": 30, "intensidad": 0.35, "z": 0.45,
                                        "keys": [{"t": 0, "x": 300}, {"t": d, "x": 700}]},
                        OB("capsula", 300, 1050, 420, z=0.55, keys=[{"t": 0, "x": 150, "rot": -5}, {"t": d, "x": 620, "rot": 5, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "CÁMARAS", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(86, "no encuentran chicles viejos: la luz de la cápsula barre un estómago vacío; el chicle fantasma se tacha")
def _(d):
    t = max(0.5, d * 0.5)
    return P(ROJO_OSC, [BG("bg_cuerpo"), OB("estomago", 540, 1080, 900, z=0.4),
                        brillo(540, 1150, 200, "#fffbd0", 0.6, 0.5, keys=[{"t": 0, "x": 360}, {"t": d, "x": 720, "ease": "suave"}]),
                        OB("chicle", 540, 1180, 220, z=0.55, keys=[{"t": 0, "op": 0.45}, {"t": d, "op": 0.2}])] + tacha(540, 1180, t, 120),
             cam(1.0, 1.05, (540, 1120)), "corte", hud=[cap(0.15, d - 0.05, "NI UNO", "#ffffff", "#c8301ee6", 130, y=560)], sfx=[(t, "zap", -16)])


@v.plano(90, "entonces, ¿nunca es un problema?: una médica en la consulta levanta la vista")
def _(d):
    return P(GRIS, [BG("bg_oficina_gris"), PZ("medico_1", 260, SO, 900, z=0.45), PZ("medica_2", 640, SO, 1000, z=0.5, keys=arranque(640, SO - 500 + 25 / 940 * 1000, d, "derecha", 140, 10)),
                    brillo(860, 900, 160, "#ff9ac8", 0.4, 0.55, pulso=[0.2, 0.8]), OB("chicle", 860, 900, 150, z=0.6, keys=flota(d, 18, 900, 1.2))],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "¿NUNCA?", "#ffffff", "#ff3df2e6", 130, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(95, "solo si se traga muchísimo: caen montones de chicles y se apilan")
def _(d):
    import random
    r = random.Random(5)
    els = [BG("bg_cocina"), PZ("mesa_cocina", 540, C.SUELO["bg_cocina"], 700, z=0.4)]
    for i in range(18):
        x, y = r.uniform(240, 840), C.SUELO["bg_cocina"] - 520 - (i // 6) * 90 + r.uniform(-15, 15)
        ti = 0.05 + i * min(0.06, d / 30)
        els.append(OB("chicle", x, y, 200, z=0.5 + i * 0.002, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 1}] + cae(ti, ti + 0.35, y - 900, y)))
    return P(["#e8d8b8", "#a88a5a"], els, cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "MUCHÍSIMO", "#141414", "#ffd23fe6", 120, y=560)],
             sfx=[(0.2, "pop", -20), (0.4, "pop", -20), (0.6, "pop", -20), (0.8, "pop", -20)])


@v.plano(100, "en mil novecientos noventa y ocho unos médicos contaron un caso: la médica con el informe, el año corre")
def _(d):
    return P(GRIS, [BG("bg_oficina_gris"), PZ("medico_1", 360, SO, 960, z=0.5), OB("pergamino", 760, 1100, 420, z=0.6, keys=aparece(0.3, 0.35) + [{"t": d, "rot": 4}])],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 1950, 1998, max(0.6, d * 0.4), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.3, "pop", -18)])


@v.plano(111, "un niño de cuatro años: el niño pequeño junto al médico")
def _(d):
    return P(GRIS, [BG("bg_oficina_gris"), PZ("medico_1", 340, SO, 980, z=0.5), PZ("nino4", 720, SO, 560, z=0.52, keys=late(0.3, 1, 0.04))],
             cam(1.0, 1.06, (560, 1100)), "corte", hud=[cap(0.15, d - 0.05, "4 AÑOS", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.2, "pop", -18)])


@v.plano(116, "se tragaba entre cinco y siete chicles al día: siete chicles caen uno a uno junto al niño")
def _(d):
    els = [BG("bg_oficina_gris"), PZ("nino4", 300, SO, 600, z=0.5)]
    for i in range(7):
        x, y = 540 + (i % 4) * 130, SO - 180 - (i // 4) * 130
        ti = 0.05 + i * min(0.2, d / 9)
        els.append(OB("chicle", x, y, 140, z=0.6, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 1}] + cae(ti, ti + 0.3, y - 500, y)))
    return P(GRIS, els, cam(1.0, 1.05, (560, 1150)), "corte", hud=[cap(0.15, d - 0.05, "5 A 7 AL DÍA", "#141414", "#ffd23fe6", 110, y=560)],
             sfx=[(0.3, "pop", -20), (0.6, "pop", -20), (0.9, "pop", -20)])


@v.plano(125, "se le formó una bola: dentro del intestino, los chicles se juntan en una bola que crece")
def _(d):
    t = max(0.6, d * 0.6)
    return P(ROJO_OSC, [BG("bg_cuerpo"), OB("bola_chicle", 540, 1080, 700, z=0.5, keys=[{"t": 0, "escala": 0.3}, {"t": t, "escala": 1.0, "ease": "salida"}] + late(t, 1, 0.05)),
                        brillo(540, 1080, 420, "#ff6a9a", 0.4, 0.4, pulso=[0.2, 0.7])],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "UNA BOLA", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.1, "rumor", -16)])


@v.plano(130, "que tuvieron que sacarle: la bola sale hacia arriba, fuera del cuerpo")
def _(d):
    t = max(0.5, d * 0.6)
    return P(ROJO_OSC, [BG("bg_cuerpo"), OB("bola_chicle", 540, 1080, 600, z=0.5, keys=[{"t": 0, "y": 1150}, {"t": d, "y": 780, "ease": "entrada"}]),
                        flecha([[860, 1400], [860, 700]], 0.05, t, LIMA, 12, z=0.6), flecha([[220, 1400], [220, 700]], 0.1, t, LIMA, 12, z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "LA SACARON", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(0.1, "whoosh", -14)])


@v.plano(134, "¿tú también te lo creías? (bucle): el chicle enorme vuelve a caer en el estómago")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), OB("estomago", 540, 1080, 980, z=0.4),
                        OB("chicle", 520, 1150, 380, z=0.6, keys=cae(0.2, 0.75, 600, 1150) + [{"t": 0, "rot": -20}, {"t": 0.75, "rot": 8}])],
             cam(1.0, 1.15, (540, 1080)), "corte", sfx=[(0.55, "golpe", -12)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1050), y=560):
    def fn(d):
        extra = [brillo(foco[0], foco[1], 380, "#fff0d8", 0.25, 0.3, pulso=[0.1, 0.6]), polvo("#ffffff", 16, (0, 500, 1080, 1400), 13)]
        return P(fondo, els(d) + extra, cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 120, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(19, "micro: el chicle baja por la garganta")(micro(GRIS, lambda d: [BG("bg_oficina_gris"), OB("glotis_a", 560, 1050, 900, z=0.5),
                                                       OB("chicle", 520, 900, 110, z=0.6, keys=[{"t": 0, "x": 640, "y": 860}, {"t": d, "x": 520, "y": 1260, "ease": "entrada"}])],
                                                       None, sfx="whoosh", foco=(560, 1050)))
v.plano(55, "micro: dos horas")(micro(ROJO_OSC, lambda d: [BG("bg_cuerpo"), OB("estomago", 540, 1080, 900, z=0.4),
                                                           OB("chicle_base", 760, 1300, 200, z=0.55, keys=[{"t": 0, "x": 700}, {"t": d, "x": 820}])], "2 H", sfx="tic", foco=(600, 1200)))
v.plano(88, "micro: chicles viejos")(micro(ROJO_OSC, lambda d: [BG("bg_cuerpo"), OB("capsula", 540, 1050, 600, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}])],
                                           None, sfx="senal", foco=(600, 1050)))
v.plano(93, "micro: un montón de chicles de cerca")(micro(ROJO_OSC, lambda d: [BG("bg_cuerpo"), OB("bola_chicle", 540, 1050, 760, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}])],
                                                          None, sfx="golpe", foco=(540, 1050)))
v.plano(121, "micro: siete chicles")(micro(GRIS, lambda d: [BG("bg_oficina_gris")] + [OB("chicle", 300 + (i % 4) * 160, 980 + (i // 4) * 170, 150, z=0.5) for i in range(7)],
                                           "7", sfx="golpe", foco=(540, 1050)))

golpes(v, n=9, deja=1.0, maximo=0.7)
partir(v, n=3)
v.construir("2026-12-09-banco-m-02-chicle-siete-anos", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1261, "db": -13},
            claves=["Siete", "estómago", "chicle", "mito", "verdad", "goma", "base", "digerir", "azúcar", "sabores", "entera", "pegada", "dos",
                    "horas", "intestino", "heces", "días", "semana", "cámaras", "viejos", "problema", "muchísimo", "noventa", "caso",
                    "cuatro", "cinco", "siete", "bola", "sacarle"],
            ep_extra={"sfx_bajo_voz": True})
