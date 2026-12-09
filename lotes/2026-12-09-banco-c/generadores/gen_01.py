"""01 · Tienes más o menos tantas bacterias como células — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-c (banco de vídeos).
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import math, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209c as C  # noqa: E402
from comun_1209c import *  # noqa: E402,F401,F403
import ilus_1209c  # noqa: E402

SVG = ilus_1209c.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
TRIPA = ["#2a0610", "#6a1a2a"]
OSC2 = ["#0b0f24", "#1b1340"]
CLARO = ["#b8c8d4", "#dfe8ee"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
BACT = ("bact_coco", "bact_espiral", "bact_vibrio_a", "bact_bacilo_a")


def nada(d):
    return []


def nadador(nombre, x, y, ancho, d, dx=-120, z=0.5, rot=0, fps=6):
    """Bacteria con fotogramas a/b (flagelo que ondula) que avanza un poco y se balancea."""
    base = nombre[:-2] if nombre.endswith(("_a", "_b")) else nombre
    if base + "_a" in ("bact_bacilo_a", "bact_vibrio_a"):
        ks = [{"t": 0, "x": x, "y": y, "rot": rot - 3}, {"t": d, "x": x + dx, "y": y + 12, "rot": rot + 3, "ease": "suave"}]
        return flip([base + "_a", base + "_b"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(ks)))
    return [OB(nombre, x, y, ancho, z=z, keys=[{"t": 0, "x": x, "y": y, "rot": rot - 4}, {"t": d, "x": x + dx, "y": y - 14, "rot": rot + 4, "ease": "suave"}])]


def enjambre(d, n=12, sem=1, area=(60, 420, 1020, 1500), escala=(110, 220), z=0.3, op=0.75):
    """Bacterias variadas repartidas por el fondo, a la deriva (profundidad: pequeñas y más transparentes)."""
    r = random.Random(sem)
    els = []
    for i in range(n):
        nm = r.choice(BACT)
        x, y = r.uniform(area[0], area[2]), r.uniform(area[1], area[3])
        a = r.uniform(*escala)
        dx = r.uniform(-90, 90)
        els.append(OB(nm, x, y, a, z=z + i * 0.002, keys=[{"t": 0, "x": x, "y": y, "rot": r.uniform(-40, 40), "op": op},
                                                          {"t": d, "x": x + dx, "y": y + r.uniform(-50, 50), "rot": r.uniform(-40, 40), "ease": "suave"}]))
    return els


def tripa(*els):
    return [BG("bg_colon"), *els]


# ------------------------------------------------------------------ balanza de platillos (pie, brazo que gira y platillos que cuelgan)
def balanza(d, angs, x=540, suelo=1380, alto=640, izq=(), der=(), z=0.5):
    """angs = [(t, grados)]: + = baja el platillo de la derecha. izq/der: [(pieza, ancho, dy)] encima de cada platillo."""
    s = alto / 820
    top = suelo - alto + 20 * s
    py = top + 50 * s
    els = [PZ("balanza_base", x, suelo, alto, z=z, pie=20)]
    bk = [{"t": t, "rot": a, "ease": "suave"} for t, a in angs]
    els.append(OB("balanza_brazo", x, py, 900 * s, z=z + 0.02, keys=bk))
    for lado, cosas in ((-1, izq), (1, der)):
        pk, ck = [], []
        for t, a in angs:
            ex = x + lado * 410 * s * math.cos(math.radians(a))
            ey = py + lado * 410 * s * math.sin(math.radians(a))
            pk.append({"t": t, "x": ex, "y": ey + 216 * s, "ease": "suave"})
        els.append(OB("balanza_plato", pk[0]["x"], pk[0]["y"], 420 * s, z=z + 0.01, keys=pk))
        for j, (nm, an, dy) in enumerate(cosas):
            kk = [{**k, "y": k["y"] + 150 * s - dy, "x": k["x"] + (j - (len(cosas) - 1) / 2) * an * 0.45} for k in pk]
            els.append(OB(nm, kk[0]["x"], kk[0]["y"], an, z=z + 0.005 + j * 0.001, keys=kk))
    return els


BICHOS = [("bact_coco", 120, 0), ("bact_bacilo_a", 130, 10), ("bact_espiral", 130, 25), ("bact_vibrio_a", 110, 35), ("bact_coco", 110, 50)]


def lab(*els):
    return [BG("bg_lab"), BANDA(), *els]


# ================================================================== planos
@v.plano(0, "gancho: una bacteria enorme cruza nadando por el intestino, con el flagelo ondulando y otras detrás")
def _(d):
    els = tripa(*enjambre(d, 10, 3, escala=(120, 220), z=0.25, op=0.6),
                *flip(["bact_bacilo_a", "bact_bacilo_b"], d, 8, base=lambda n: OB(n, 560, 1050, 980, z=0.6, keys=arranque(560, 1050, d, "derecha", 380, 90) + [{"t": 0, "rot": -8}, {"t": d, "rot": 4}])))
    return P(TRIPA, els, cam(1.12, 1.0, (560, 1050)), vineta=0.4, sfx=[(0.0, "whoosh", -14), (0.2, "agua", -20)])


@v.plano(4, "llevas: el cuerpo de cristal y, alrededor de la tripa, aparecen bacterias de colores")
def _(d):
    els = [BG("bg_cerebro"), OB("cuerpo_rx", 540, 980, 640, z=0.4, keys=aparece(0.0, 0.35))]
    r = random.Random(4)
    for i in range(14):
        a = r.uniform(0, 2 * math.pi)
        x, y = 540 + math.cos(a) * r.uniform(40, 150), 1150 + math.sin(a) * r.uniform(20, 120)
        els.append(OB(r.choice(BACT), x, y, r.uniform(60, 95), z=0.5 + i * 0.001,
                      keys=aparece(0.15 + i * 0.06, 0.3) + [{"t": 0.5, "rot": 0}, {"t": d, "rot": r.uniform(-60, 60)}]))
    els.append(brillo(540, 1150, 260, LIMA, 0.35, 0.45, pulso=[0.1, 0.8]))
    return P(OSC2, els, cam(1.0, 1.08, (540, 1050)), "corte", sfx=[(0.15, "pop", -20), (0.5, "pop", -22), (0.9, "pop", -22)])


@v.plano(9, "millones de millones: la cifra entera, con todos sus ceros, sobre una nube de bacterias")
def _(d):
    return P(OSC2, [BG("bg_cerebro"), *enjambre(d, 26, 9, area=(60, 700, 1020, 1500), escala=(80, 150), z=0.4, op=0.9)],
             cam(1.05, 1.15, (540, 1100)), "corte",
             hud=[cap(0.05, d - 0.05, "38.000.000.000.000", "#141414", "#5dff8ae6", 88, y=600)], sfx=[(0.05, "ding", -16)], energia=0.8)


@v.plano(14, "durante décadas se repitió: una balanza con muchas bacterias en un platillo y una célula en el otro")
def _(d):
    els = [BG("bg_lab"), BANDA()] + balanza(d, [(0, 0), (0.5, 18), (d, 18)], izq=[("celula", 150, 0)], der=BICHOS)
    return P(CLARO, els, cam(1.0, 1.05, (540, 1100)), "corte", sfx=[(0.45, "golpe", -16)])


@v.plano(20, "diez bacterias por cada célula: rótulo 10 A 1 mientras la balanza se hunde del lado de las bacterias")
def _(d):
    els = [BG("bg_lab"), BANDA()] + balanza(d, [(0, 18), (d, 21)], izq=[("celula", 150, 0)], der=BICHOS + [("bact_espiral", 120, 60), ("bact_coco", 100, 70)])
    return P(CLARO, els, cam(1.25, 1.3, (700, 1150)), "corte", hud=[cap(0.05, d - 0.05, "10 A 1", "#141414", "#ffd23fe6", 140, y=600)], sfx=[(0.05, "pop", -18)])


@v.plano(26, "era un error: la balanza con el 10 A 1 se tacha en rojo")
def _(d):
    els = [BG("bg_lab"), BANDA()] + balanza(d, [(0, 21), (d, 21)], izq=[("celula", 150, 0)], der=BICHOS) + tacha(540, 1100, 0.1, 300)
    return P(CLARO, els, cam(1.05, 1.0, (540, 1100), temblor=4), "corte", hud=[cap(0.0, d - 0.05, "10 A 1", "#ffffff", "#ff3d3de6", 140, y=600)],
             sfx=[(0.1, "zap", -14)])


@v.plano(29, "salía de un cálculo rápido: un científico de los setenta con su hoja de cuentas garabateada")
def _(d):
    s = SUELO["bg_oficina_gris"]
    return P(["#8e949a", "#c8ccd0"], [BG("bg_oficina_gris"), BANDA(), PZ("fisico", 330, s, 900, z=0.45),
                                       OB("hoja_calculo", 760, 1020, 420, z=0.55, keys=lanza(0.0, 0.35, (1200, 1100), (760, 1020)) + [{"t": 0, "rot": 18}, {"t": 0.35, "rot": -5}, {"t": d, "rot": -2}]),
                                       senala(760, 1180, 0.8, d - 0.05, 130, ROJO)],
             cam(1.0, 1.06, (560, 1050)), "corte", sfx=[(0.0, "whoosh", -18), (0.8, "trazo", -18)])


@v.plano(35, "mil novecientos setenta y dos: el año en grande sobre la hoja")
def _(d):
    return P(["#8e949a", "#c8ccd0"], [BG("bg_oficina_gris"), BANDA(), brillo(540, 1050, 420, "#fff0c0", 0.35, 0.3), OB("hoja_calculo", 540, 1050, 620, z=0.5, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 2}]), polvo("#fff6e0", 25, (200, 700, 880, 1400), 35)],
             cam(1.1, 1.2, (540, 1050)), "corte", hud=[contexto(0.0, d - 0.05, "1972")], sfx=[(0.0, "pop", -18)])


@v.plano(40, "en dos mil dieciséis, un equipo volvió a contar: tres investigadores en un laboratorio")
def _(d):
    s = SUELO["bg_lab"]
    return P(CLARO, lab(PZ("medico_1", 250, s, 860, z=0.45, keys=aparece(0.0, 0.3)), PZ("investigadora", 540, s, 880, z=0.46, keys=aparece(0.12, 0.3)),
                        PZ("medica_2", 830, s, 860, z=0.45, keys=aparece(0.24, 0.3))),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[contexto(0.2, d - 0.05, "2016 · ISRAEL")], sfx=[(0.0, "pop", -20), (0.12, "pop", -20), (0.24, "pop", -20)])


@v.plano(47, "del Instituto Weizmann: el microscopio sobre la mesa, con su luz")
def _(d):
    return P(CLARO, lab(OB("microscopio", 540, 1040, 520, z=0.5, keys=aparece(0.0, 0.35)), brillo(500, 1100, 120, "#fff6c0", 0.7, 0.55, pulso=[0.15, 0.6])),
             cam(1.0, 1.08, (540, 1000)), "corte", hud=[cap(0.05, d - 0.05, "WEIZMANN", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.0, "pop", -18)])


@v.plano(51, "volvió a contar: dentro del microscopio, bacterias que se marcan una a una")
def _(d):
    els = [BG("bg_cerebro")]
    pos = [(300, 800), (560, 720), (800, 860), (380, 1100), (700, 1120), (520, 1320), (260, 1340), (820, 1300)]
    for i, (x, y) in enumerate(pos):
        nm = BACT[i % 4]
        els.append(OB(nm, x, y, 200, z=0.5, keys=[{"t": 0, "rot": i * 30}, {"t": d, "rot": i * 30 + 20}]))
        els.append(senala(x, y, 0.1 + i * 0.12, d - 0.05, 90, LIMA))
    els.append({"tipo": "forma", "forma": "circulo", "radio": 560, "relleno": "#000000", "op_relleno": 0, "grosor": 140, "borde": "#000000", "x": 540, "y": 1050, "z": 0.9})
    return P(OSC2, els, cam(1.0, 1.05, (540, 1050)), "corte", sfx=[(0.1 + i * 0.12, "tic", -22) for i in range(8)])


@v.plano(54, "tu cuerpo tiene unos treinta millones de millones de células: el cuerpo de cristal se llena de células")
def _(d):
    els = [BG("bg_cerebro"), OB("cuerpo_rx", 540, 980, 640, z=0.4)]
    r = random.Random(7)
    for i in range(12):
        x, y = 540 + r.uniform(-150, 150), r.uniform(700, 1450)
        els.append(OB("celula" if i % 3 else "globulo_rojo", x, y, r.uniform(70, 110), z=0.5 + i * 0.001, keys=aparece(0.05 + i * 0.07, 0.3)))
    return P(OSC2, els, cam(1.0, 1.06, (540, 1050)), "corte",
             hud=[cap(0.5, d - 0.05, "30.000.000.000.000", "#141414", "#ff3df2e6", 88, y=600)], sfx=[(0.05 + i * 0.07, "pop", -24) for i in range(0, 12, 3)])


@v.plano(64, "la mayoría son glóbulos rojos: un río de discos rojos dentro de un vaso")
def _(d):
    els = [BG("bg_sangre")]
    r = random.Random(11)
    for i in range(9):
        y = r.uniform(700, 1450)
        a = r.uniform(180, 320)
        x0 = r.uniform(-300, 1300)
        els.append(OB("globulo_rojo", x0, y, a, z=0.4 + a / 2000, keys=[{"t": 0, "x": x0, "rot": r.uniform(-30, 30)}, {"t": d, "x": x0 + 260, "rot": r.uniform(-30, 30), "ease": "lineal"}]))
    return P(["#7a0a18", "#2a0208"], els, cam(1.0, 1.06, (540, 1050)), "corte", hud=[amarillo(0.1, d - 0.05, "GLÓBULOS ROJOS", y=1180, tam=90)], sfx=[(0.0, "agua", -20)])


@v.plano(69, "diminutos: una célula grande al lado de un glóbulo rojo pequeñito")
def _(d):
    return P(OSC2, [BG("bg_cerebro"), OB("celula", 400, 1050, 560, z=0.45, keys=aparece(0.0, 0.3)),
                    OB("globulo_rojo", 820, 1180, 130, z=0.5, keys=aparece(0.2, 0.3) + late(0.5, 2, 0.15)), senala(820, 1180, 0.3, d - 0.05, 100, ORO)],
             cam(1.0, 1.04, (600, 1100)), "corte", sfx=[(0.2, "pop", -18)])


@v.plano(70, "que viajan por la sangre: los glóbulos vienen hacia la cámara por el túnel")
def _(d):
    els = [BG("bg_sangre")]
    r = random.Random(13)
    for i in range(8):
        x, y = 540 + r.uniform(-120, 120), 900 + r.uniform(-120, 120)
        tx, ty = 540 + (x - 540) * 6, 900 + (y - 900) * 6
        t0 = r.uniform(-0.4, d * 0.6)
        els.append(OB("globulo_rojo", x, y, 360, z=0.4 + i * 0.01,
                      keys=[{"t": 0, "x": x, "y": y, "escala": 0.1, "op": 0}, {"t": max(0, t0), "x": x, "y": y, "escala": 0.1, "op": 1},
                            {"t": max(0, t0) + 1.2, "x": tx, "y": ty, "escala": 1.6, "op": 1, "ease": "entrada"}]))
    return P(["#7a0a18", "#2a0208"], els, cam(1.0, 1.12, (540, 900)), "corte", sfx=[(0.0, "whoosh", -18), (0.3, "agua", -20)])


@v.plano(75, "y las bacterias son algo más: la balanza vuelve y casi se nivela")
def _(d):
    els = [BG("bg_lab"), BANDA()] + balanza(d, [(0, -14), (0.6, 4), (d, 4)], izq=[("celula", 150, 0)], der=BICHOS[:2])
    return P(CLARO, els, cam(1.0, 1.05, (540, 1100)), "corte", sfx=[(0.3, "golpe", -18)])


@v.plano(81, "más o menos una por cada célula: rótulo 1,3 A 1 con la balanza casi plana")
def _(d):
    els = [BG("bg_lab"), BANDA()] + balanza(d, [(0, 4), (d / 2, 2), (d, 4)], izq=[("celula", 150, 0)], der=BICHOS[:2])
    return P(CLARO, els, cam(1.15, 1.2, (540, 1120)), "corte", hud=[cap(0.05, d - 0.05, "≈ 1,3 A 1", "#141414", "#5dff8ae6", 130, y=600)], sfx=[(0.05, "ding", -16)])


@v.plano(89, "¿y dónde están?: el cuerpo de cristal con una lupa que lo recorre")
def _(d):
    return P(OSC2, [BG("bg_cerebro"), OB("cuerpo_rx", 540, 1000, 640, z=0.4),
                    {"tipo": "forma", "forma": "circulo", "radio": 120, "relleno": "#ffffff", "op_relleno": 0.08, "grosor": 14, "borde": ORO, "x": 540, "y": 700, "z": 0.6,
                     "keys": [{"t": 0, "x": 420, "y": 640}, {"t": d * 0.5, "x": 660, "y": 900, "ease": "suave"}, {"t": d, "x": 540, "y": 1180, "ease": "suave"}]}],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[amarillo(0.05, d - 0.05, "¿DÓNDE?", y=1180, color=ORO)], sfx=[(0.05, "tic", -18)])


@v.plano(92, "casi todas en el colon: el intestino grueso se enciende dentro del cuerpo")
def _(d):
    return P(OSC2, [BG("bg_cerebro"), OB("cuerpo_rx", 540, 1000, 640, z=0.4), OB("colon", 540, 1000, 640, z=0.45),
                    OB("colon_brillo", 540, 1000, 640, z=0.46, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 1}] + late(0.4, 2, 0.04)),
                    senala(540, 1150, 0.35, d - 0.05, 220, ORO)],
             cam(1.0, 1.25, (540, 1080)), "corte", hud=[cap(0.3, d - 0.05, "COLON", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.3, "brillo", -16)])


@v.plano(97, "la parte final del intestino: dentro del túnel, enjambre de bacterias que avanza")
def _(d):
    els = tripa(*enjambre(d, 18, 21, escala=(110, 260), z=0.35, op=0.9))
    els += nadador("bact_vibrio_a", 700, 1150, 420, d, -160, z=0.6, rot=-10)
    return P(TRIPA, els, cam(1.0, 1.18, (540, 1000)), "corte", sfx=[(0.0, "agua", -20)])


@v.plano(102, "juntas pesan unos doscientos gramos: el montón de bacterias cae sobre la báscula de cocina")
def _(d):
    s = 1380
    return P(["#b8c8d4", "#dfe8ee"], [BG("bg_lab"), BANDA(), PZ("bascula_cocina", 540, s, 560, z=0.45, pie=20),
                                       OB("masa_bacterias", 540, 850, 460, z=0.5, keys=cae(0.0, 0.5, 450, 850))],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.5, d - 0.05, "≈ 200 g", "#141414", "#5dff8ae6", 140, y=600)], sfx=[(0.35, "golpe", -14), (0.55, "ding", -18)])


@v.plano(107, "y van tan parejas: la balanza oscila y se queda casi plana")
def _(d):
    els = [BG("bg_lab"), BANDA()] + balanza(d, [(0, 10), (d * 0.3, -6), (d * 0.6, 4), (d, 2)], izq=[("celula", 150, 0)], der=BICHOS[:2])
    return P(CLARO, els, cam(1.0, 1.05, (540, 1100)), "corte", sfx=[(0.1, "tic", -20)])


@v.plano(112, "cada vez que vas al baño: un cuarto de baño con el inodoro")
def _(d):
    s = SUELO["bg_bano"]
    return P(["#d8e8ee", "#eef6f8"], [BG("bg_bano"), BANDA(), PZ("inodoro", 540, s, 640, z=0.45, keys=aparece(0.0, 0.35)),
                                       brillo(540, 1150, 200, "#7ad0ff", 0.3, 0.46, keys=[{"t": 0, "op": 0}, {"t": 0.8, "op": 0}, {"t": 1.0, "op": 1}])],
             cam(1.0, 1.06, (540, 1150)), "corte", sfx=[(0.0, "pop", -20), (0.8, "agua", -14)])


@v.plano(118, "la cuenta se puede dar la vuelta: la balanza gira y ahora pesan más las células")
def _(d):
    els = [BG("bg_lab"), BANDA()] + balanza(d, [(0, 4), (0.5, -16), (d, -15)], izq=[("celula", 150, 0)], der=BICHOS[:1])
    return P(CLARO, els, cam(1.0, 1.05, (540, 1100)), "corte", hud=[amarillo(0.45, d - 0.05, "¡VUELTA!", y=1180, color="#c0392b")], sfx=[(0.1, "whoosh", -18), (0.5, "golpe", -14)])


@v.plano(125, "por un rato, ganan tus células: la célula con una medalla de oro")
def _(d):
    return P(OSC2, [BG("bg_cerebro"), OB("celula", 540, 1080, 560, z=0.45, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": -4}, {"t": d, "rot": 4}]),
                    OB("medalla_oro", 760, 1240, 200, z=0.5, keys=cae(0.2, 0.6, 700, 1240)), brillo(540, 1080, 380, ORO, 0.3, 0.3, pulso=[0.1, 0.7])],
             cam(1.0, 1.06, (560, 1100)), "corte", hud=[cap(0.3, d - 0.05, "GANAN LAS CÉLULAS", "#141414", "#ff3df2e6", 84, y=600)], sfx=[(0.5, "ding", -14)], energia=0.9)


@v.plano(131, "¿lo sabías? (bucle): la bacteria enorme vuelve a cruzar nadando el intestino")
def _(d):
    els = tripa(*enjambre(d, 10, 3, escala=(120, 220), z=0.25, op=0.6),
                *flip(["bact_bacilo_a", "bact_bacilo_b"], d, 8, base=lambda n: OB(n, 560, 1050, 980, z=0.6, keys=[{"t": 0, "x": 1300, "rot": -8}, {"t": 0.6, "x": 600, "rot": 0, "ease": "salida"}, {"t": d, "x": 560, "rot": 3}])))
    return P(TRIPA, els, cam(1.0, 1.08, (560, 1050)), "corte", hud=[cap(0.4, d - 0.05, "¿LO SABÍAS?", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.0, "whoosh", -16)])


# micro planos de detalle (0,3–0,8 s)
def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600, zoom=(1.2, 1.35)):
    def fn(d):
        return P(fondo, els(d), cam(zoom[0], zoom[1], foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(3, "micro: una bacteria en primer plano", mas=0.15)(micro(TRIPA, lambda d: tripa(*nadador("bact_vibrio_a", 540, 1050, 700, d, -60)), None, sfx="tic", foco=(540, 1050), zoom=(1.0, 1.1)))
v.plano(117, "micro: el agua de la cisterna", mas=0.0)(micro(["#d8e8ee", "#eef6f8"], lambda d: [BG("bg_bano"), BANDA(), PZ("inodoro", 540, SUELO["bg_bano"], 640), brillo(540, 1150, 220, "#7ad0ff", 0.5, 0.46), polvo("#bfefff", 30, (380, 1000, 700, 1250), 25, "burbujas")], None, sfx="agua", foco=(540, 1150), zoom=(1.5, 1.6)))
v.plano(63, "micro: célula", mas=0.0)(micro(OSC2, lambda d: [BG("bg_cerebro"), OB("celula", 540, 1050, 640, keys=late(0.0, 1, 0.1))], None, sfx="pop", foco=(540, 1050), zoom=(1.0, 1.05)))
v.plano(101, "micro: bacterias apiñadas", mas=0.1)(micro(TRIPA, lambda d: tripa(*enjambre(d, 14, 31, area=(200, 800, 880, 1300), escala=(160, 260), z=0.5, op=1.0)), None, sfx="tic", foco=(540, 1050), zoom=(1.0, 1.1)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v)
v.construir("2026-12-09-banco-c-01-tantas-bacterias-como-celulas", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1901, "db": -13},
            claves=["bacterias", "millones", "diez", "célula", "error", "cálculo", "Weizmann", "Israel", "contar", "células", "glóbulos", "rojos",
                    "diminutos", "sangre", "una", "colon", "intestino", "doscientos", "gramos", "parejas", "baño", "vuelta", "ganan"],
            ep_extra={"sfx_bajo_voz": True})
