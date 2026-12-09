"""01 · El microondas nació de una chocolatina derretida (Percy Spencer, 1945) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-k.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209k as C  # noqa: E402
from comun_1209k import *  # noqa: E402,F401,F403
import ilus_1209k  # noqa: E402

SVG = ilus_1209k.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
LABF = ["#2a3832", "#2a2018"]
COCINA = ["#f2ead6", "#c8b8a0"]
OSCURO = ["#141428", "#06060e"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SL = C.SUELO["bg_lab_1945"]
MESA = 1180          # tablero del banco de trabajo en primer plano


def lab():
    return BG("bg_lab_1945")


def banco(y=MESA, z=0.4):
    """Banco de trabajo de madera en primer plano (tablero + frente)."""
    return [{"tipo": "forma", "forma": "rect", "ancho": 1200, "alto": 40, "relleno": ["#8a5e3a", "#5a3a22"], "x": 540, "y": y, "z": z},
            {"tipo": "forma", "forma": "rect", "ancho": 1200, "alto": 900, "relleno": ["#4a2e1a", "#1a0e06"], "x": 540, "y": y + 470, "z": z}]


def derrite(x, y, ancho, d, fps=2.2, z=0.5, keys=None):
    """La barra que se derrite: los tres fotogramas en orden (a → b → c) y se queda en c."""
    paso = max(0.12, min(1 / fps, d / 3))
    out = []
    for i, n in enumerate(("choco_a", "choco_b", "choco_c")):
        t0, t1 = i * paso, (i + 1) * paso
        ks = [{"t": 0, "op": 1.0 if i == 0 else 0.0}]
        if i > 0:
            ks += [{"t": round(t0, 3), "op": 0.0}, {"t": round(t0 + 0.08, 3), "op": 1.0}]
        if i < 2:
            ks += [{"t": round(t1, 3), "op": 1.0}, {"t": round(t1 + 0.08, 3), "op": 0.0}]
        out.append(OB(n, x, y, ancho, z=z + i * 0.001, keys=list(keys or []) + ks))
    return out


def gotas(x, y0, y1, t0, n=4, cada=0.32, z=0.52, color="#4a200c"):
    """Gotas de chocolate que caen de la punta."""
    out = []
    for i in range(n):
        ti = t0 + i * cada
        out.append({"tipo": "forma", "forma": "elipse", "ancho": 22, "alto": 34, "relleno": color, "x": x + (i % 2) * 26, "y": y0, "z": z,
                    "keys": [{"t": 0, "op": 0}, {"t": ti, "op": 1, "y": y0}, {"t": ti + 0.35, "y": y1, "ease": "entrada"}, {"t": ti + 0.4, "op": 0}]})
    return out


def ondas_de(x, y, t0, d, color=MAG, r1=360, cada=0.4, z=0.55, ey=1.0):
    return ondas(x, y, t0, d, cada=cada, r1=r1, color=color, z=z, grosor=7, ey=ey)


@v.plano(0, "gancho: una barra de chocolate enorme se derrite y gotea, con las ondas del radar alrededor")
def _(d):
    return P(LABF, [lab(), *banco(1380, 0.3), brillo(540, 1000, 520, "#ff7a3a", 0.35, 0.35, pulso=[0.15, 0.6])]
             + derrite(760, 1000, 1500, d, fps=max(2.0, 3 / max(d, 0.6)), keys=arranque(760, 1000, d, "abajo", 180, 30))
             + gotas(220, 1200, 1370, 0.35, 5, 0.25) + ondas_de(360, 1000, 0.0, d, MAG, 420, 0.35),
             cam(1.06, 1.0, (540, 1000)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.3, "agua", -16), (0.7, "agua", -20)])


@v.plano(5, "y así nació el microondas: un microondas de hoy aparece en la cocina, se enciende y gira el plato")
def _(d):
    sc = C.SUELO["bg_cocina"]
    return P(COCINA, [BG("bg_cocina"), PZ("mesa_cocina", 540, sc, 700, z=0.35),
                      OB("micro_hoy", 540, sc - 560, 900, z=0.5, keys=aparece(0.05, 0.4)),
                      brillo(420, sc - 580, 260, "#ffd88a", 0.7, 0.52, keys=[{"t": 0, "op": 0}, {"t": 0.45, "op": 0}, {"t": 0.6, "op": 1}], pulso=[0.15, 0.5])],
             cam(1.0, 1.06, (540, sc - 520)), "corte", hud=[cap(0.2, d - 0.05, "MICROONDAS", "#141414", "#ffd23fe6", 116, y=560)],
             sfx=[(0.1, "pop", -16), (0.45, "ding", -16), (0.6, "rumor", -22)])


@v.plano(10, "mil novecientos cuarenta y cinco: una antena de radar gira y lanza ondas")
def _(d):
    return P(OSCURO, [BG("bg_cielo_naranja"), PZ("radar", 560, C.SUELO["bg_cielo_naranja"], 900, z=0.45, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 4, "ease": "suave"}])]
             + ondas_de(470, 860, 0.1, d, CIAN, 420, 0.45),
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 1900, 1945, max(0.5, d * 0.5), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.1, "senal", -18), (0.6, "senal", -22)])


@v.plano(15, "Percy Spencer, un ingeniero: su cara, con gafas y bata, en el laboratorio")
def _(d):
    return P(LABF, [lab(), OB("spencer_cara", 540, 1050, 980, z=0.5, keys=arranque(540, 1050, d, "abajo", 160, 20))],
             cam(1.0, 1.05, (540, 900)), "corte", hud=[cap(0.15, d - 0.05, "PERCY SPENCER", "#141414", "#ffd23fe6", 104, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(20, "dejó la escuela con unos doce años: un niño sale corriendo calle abajo")
def _(d):
    sc = C.SUELO["bg_calle_1839"]
    return P(["#7ab4e0", "#6a645a"], [BG("bg_calle_1839"), PZ("nino_corre", 300, sc, 620, z=0.5, pie=25, keys=[{"t": 0, "x": 160}, {"t": d, "x": 880, "ease": "lineal"}] + late(0, int(d / 0.3) + 1, 0.03, 0.3)),
                                      polvo("#e8dcc8", 20, (0, sc - 80, 1080, sc + 20), 3)],
             cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 12, max(0.5, d * 0.45), " AÑOS", tam=120, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "whoosh", -20)])


@v.plano(27, "trabaja con radares: el plato del radar gira y las ondas salen hacia el cielo")
def _(d):
    return P(OSCURO, [BG("bg_cielo_naranja"), PZ("radar", 380, C.SUELO["bg_cielo_naranja"], 1100, z=0.45, keys=[{"t": 0, "rot": 6}, {"t": d, "rot": -6, "ease": "suave"}])]
             + ondas_de(260, 700, 0.05, d, CIAN, 520, 0.4),
             cam(1.0, 1.08, (420, 950)), "corte", hud=[cap(0.15, d - 0.05, "RADAR", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(30, "se para junto a un magnetrón: Spencer de pie en el laboratorio, junto al aparato encendido")
def _(d):
    return P(LABF, [lab(), PZ("spencer_pie", 330, SL, 980, z=0.5, keys=[{"t": 0, "x": 230}, {"t": min(0.6, d * 0.4), "x": 330, "ease": "salida"}]),
                    *banco(1200, 0.55), OB("magnetron", 760, 1010, 380, z=0.6, keys=late(0.4, 2, 0.05)),
                    brillo(760, 860, 200, "#ffe9a0", 0.6, 0.62, pulso=[0.2, 0.5])],
             cam(1.0, 1.05, (560, 1000)), "corte", hud=[cap(0.2, d - 0.05, "MAGNETRÓN", "#141414", "#ffd23fe6", 116, y=560)], sfx=[(0.1, "rumor", -20), (0.4, "zap", -20)])


@v.plano(36, "el tubo que lanza las ondas del radar: el magnetrón de cerca y las ondas que salen de su antena")
def _(d):
    return P(OSCURO, [BG("bg_cerebro"), OB("magnetron", 540, 1080, 760, z=0.5, keys=[{"t": 0, "escala": 0.96}, {"t": d, "escala": 1.03}]),
                      brillo(540, 780, 260, "#ffe9a0", 0.8, 0.52, pulso=[0.25, 0.4])] + ondas_de(540, 760, 0.05, d, MAG, 460, 0.3, ey=0.7),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "ONDAS", "#ffffff", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "zap", -18), (0.5, "senal", -20)])


@v.plano(44, "y nota algo raro: Spencer se sorprende, con la cara de golpe")
def _(d):
    return P(LABF, [lab(), OB("spencer_sorpresa", 540, 1050, 1000, z=0.5, keys=[{"t": 0, "escala": 1.12}, {"t": 0.25, "escala": 1.0, "ease": "elastico"}] + late(0.5, 1, 0.04))],
             cam(1.1, 1.2, (540, 880)), "corte", hud=[cap(0.1, d - 0.05, "¿ALGO RARO?", "#141414", "#ff3df2e6", 116, y=560)], sfx=[(0.05, "golpe", -16)])


@v.plano(48, "la barra de chocolate de su bolsillo: el bolsillo de la bata, con la barra asomando")
def _(d):
    return P(["#d8d4cc", "#8a867c"], [BG("bg_oficina_gris"), OB("bolsillo_bata", 540, 1000, 1000, z=0.5, keys=[{"t": 0, "y": 1080}, {"t": d, "y": 980, "ease": "suave"}]),
                                      senala(540, 760, 0.2, d - 0.05, 150, ORO)],
             cam(1.0, 1.05, (540, 950)), "corte", hud=[cap(0.15, d - 0.05, "BOLSILLO", "#141414", "#ffd23fe6", 116, y=560)], sfx=[(0.2, "pop", -18)])


@v.plano(55, "se ha derretido: la mancha de chocolate cala el bolsillo y gotea")
def _(d):
    t = min(0.4, d * 0.3)
    return P(["#d8d4cc", "#8a867c"], [BG("bg_oficina_gris"), OB("bolsillo_bata", 540, 1000, 1000, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                                      OB("bolsillo_bata_derretido", 540, 1000, 1000, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}] + late(t, 1, 0.03))]
             + gotas(560, 1280, 1500, t + 0.1, 4, 0.3, z=0.6),
             cam(1.05, 1.15, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¡DERRETIDA!", "#ffffff", "#8a4a26e6", 116, y=560)], sfx=[(t, "agua", -16)])


@v.plano(58, "¿qué hace un ingeniero curioso?: Spencer mira el magnetrón pensando")
def _(d):
    return P(LABF, [lab(), OB("magnetron", 820, 1180, 380, z=0.4, keys=late(0.2, 3, 0.05, 0.4)), brillo(820, 1030, 180, "#ffe9a0", 0.6, 0.42, pulso=[0.2, 0.5]),
                    OB("spencer_cara", 420, 1100, 900, z=0.5, keys=[{"t": 0, "x": 380, "rot": -2}, {"t": d, "x": 440, "rot": 2, "ease": "suave"}])],
             cam(1.0, 1.05, (560, 1000)), "corte", hud=[cap(0.15, d - 0.05, "¿Y AHORA?", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.15, "tic", -20)])


@v.plano(63, "probar con comida: una mazorca de granos de maíz cae sobre el banco")
def _(d):
    els = [lab(), *banco(MESA, 0.4)]
    for i, (x, r) in enumerate(((300, -20), (420, 30), (540, -5), (660, 40), (780, -30), (480, 10), (600, 25))):
        ti = 0.05 + i * min(0.09, d / 12)
        y = MESA - 50
        els.append(OB("maiz", x, y, 110, z=0.5, keys=cae(ti, ti + 0.35, 500, y) + [{"t": 0, "op": 0}, {"t": ti, "op": 1, "rot": r}]))
    return P(LABF, els, cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "COMIDA", "#141414", "#ffd23fe6", 120, y=560)],
             sfx=[(0.2, "tic", -18), (0.35, "tic", -20), (0.5, "tic", -18)])


@v.plano(66, "pone granos de maíz junto al magnetrón: los granos tiemblan mientras las ondas los atraviesan")
def _(d):
    els = [lab(), *banco(MESA, 0.4), OB("magnetron", 820, MESA - 190, 380, z=0.45), brillo(820, MESA - 340, 180, "#ffe9a0", 0.6, 0.46, pulso=[0.2, 0.5])]
    for i, x in enumerate((300, 400, 500, 360, 460)):
        y = MESA - 50 - (i // 3) * 40
        els.append(OB("maiz", x, y, 110, z=0.5, keys=tiembla(x, y, 0.2, d, 4, 0.05)))
    els += [flecha([[720, MESA - 220 - k * 30], [560, MESA - 120 - k * 30]], 0.1 + k * 0.1, 0.5 + k * 0.1, MAG, 6, disc=[16, 12], punta=True, z=0.55) for k in range(2)]
    return P(LABF, els, cam(1.0, 1.06, (560, 1000)), "corte", hud=[cap(0.15, d - 0.05, "MAÍZ", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.2, "zap", -20)])


@v.plano(73, "y las palomitas saltan por todo el laboratorio: revientan y salen volando hacia todos lados")
def _(d):
    els = [lab(), *banco(MESA, 0.4), OB("magnetron", 820, MESA - 190, 380, z=0.42)]
    import random as _r
    r = _r.Random(7)
    for i in range(14):
        x0, y0 = r.uniform(280, 520), MESA - 60
        x1, y1 = r.uniform(-60, 1140), r.uniform(300, 1300)
        ti = 0.03 + i * min(0.07, d / 18)
        n = "palomita" if i % 2 else "palomita_b"
        els.append(OB(n, x0, y0, r.uniform(110, 170), z=0.5 + i * 0.002,
                      keys=[{"t": 0, "op": 0, "escala": 0.3}, {"t": ti, "op": 1, "escala": 1.0, "x": x0, "y": y0, "rot": 0},
                            {"t": ti + 0.5, "x": x1, "y": y1, "rot": r.uniform(-200, 200), "ease": "salida"}]))
    return P(LABF, els, cam(1.0, 1.08, (540, 900), temblor=3), "corte", hud=[cap(0.15, d - 0.05, "¡PALOMITAS!", "#141414", "#ffffffe6", 116, y=560)],
             sfx=[(0.05, "pop", -14), (0.15, "pop", -16), (0.25, "pop", -14), (0.4, "pop", -16), (0.55, "pop", -15)])


@v.plano(81, "después prueba con un huevo dentro de una tetera: el huevo cae dentro y la tetera se queda en el banco")
def _(d):
    t = min(0.6, d * 0.35)
    return P(LABF, [lab(), *banco(MESA, 0.4), OB("tetera", 520, MESA - 240, 620, z=0.5),
                    OB("huevo", 600, 400, 170, z=0.49, keys=[{"t": 0, "y": 300}, {"t": t, "y": MESA - 330, "ease": "entrada"}, {"t": t + 0.05, "op": 0}]),
                    OB("magnetron", 900, MESA - 190, 300, z=0.45), brillo(900, MESA - 310, 150, "#ffe9a0", 0.6, 0.46, pulso=[0.2, 0.5])],
             cam(1.0, 1.05, (560, 1000)), "corte", hud=[cap(0.15, d - 0.05, "HUEVO", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(t, "golpe", -18)])


@v.plano(90, "el huevo explota: la tetera tiembla y estalla una salpicadura amarilla")
def _(d):
    t = min(0.45, d * 0.4)
    return P(LABF, [lab(), *banco(MESA, 0.4), OB("tetera", 520, MESA - 240, 620, z=0.5, keys=tiembla(520, MESA - 240, 0.0, t, 9, 0.04)),
                    OB("explota", 580, MESA - 260, 900, z=0.6, keys=[{"t": 0, "op": 0, "escala": 0.1}, {"t": t, "op": 0, "escala": 0.1}, {"t": t + 0.15, "op": 1, "escala": 1.0, "ease": "salida"}])],
             cam(1.05, 1.12, (560, 1000), temblor=4), "corte", hud=[cap(min(t, 0.15), d - 0.05, "¡PUM!", "#141414", "#ffd23fe6", 140, y=560)],
             sfx=[(0.0, "rumor", -18), (t, "golpe", -10)])


@v.plano(93, "en la cara de un compañero: el compañero de bata, y el huevo le estalla en la cara")
def _(d):
    t = min(0.4, d * 0.3)
    return P(LABF, [lab(), OB("compa_cara", 540, 1060, 980, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                    OB("compa_huevo", 540, 1060, 980, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1, "x": 540}, {"t": t + 0.06, "x": 556}, {"t": t + 0.14, "x": 530}, {"t": t + 0.22, "x": 540}]),
                    OB("explota", 540, 900, 300, z=0.55, keys=[{"t": 0, "op": 0, "escala": 0.2}, {"t": t, "op": 1, "escala": 1.4, "ease": "salida"}, {"t": t + 0.3, "op": 0}])],
             cam(1.0, 1.08, (540, 900)), "corte", hud=[cap(0.2, d - 0.05, "EN LA CARA", "#141414", "#ffd23fe6", 116, y=560)], sfx=[(t, "golpe", -12), (t + 0.1, "agua", -18)])


@v.plano(99, "ese mismo año piden la patente: la hoja con el dibujo cae en la mesa y un sello rojo la marca")
def _(d):
    t = min(0.6, d * 0.45)
    return P(["#3a2c20", "#1a120a"], [BG("bg_estudio_1800"), OB("patente", 540, 1050, 680, z=0.5, keys=cae(0.0, 0.4, 700, 1050) + [{"t": d, "rot": 2}]),
                                      senala(705, 1250, t, d - 0.05, 90, ROJO)],
             cam(1.0, 1.06, (540, 1050)), "corte",
             hud=[cap(0.15, d - 0.05, "PATENTE · 1945", "#141414", "#ffd23fe6", 92, y=560)], sfx=[(0.3, "golpe", -16), (t, "golpe", -14)])


@v.plano(105, "el primer horno de microondas medía casi dos metros: el armario sube junto a Spencer y una flecha lo mide")
def _(d):
    t = min(0.6, d * 0.4)
    alto = 1100
    return P(LABF, [lab(), PZ("micro_1947", 680, SL, alto, z=0.5, pie=20, keys=[{"t": 0, "ey": 0.1, "y": SL - alto * 0.05}, {"t": t, "ey": 1.0, "y": SL - alto / 2 + 20 / 1100 * alto, "ease": "salida"}]),
                    PZ("spencer_pie", 280, SL, 900, z=0.48),
                    flecha([[950, SL - 10], [950, SL - alto + 30]], t, t + 0.4, ORO, 10, z=0.6), flecha([[950, SL - alto + 30], [950, SL - 10]], t, t + 0.4, ORO, 10, z=0.6)],
             cam(1.0, 1.04, (560, 950)), "corte", hud=[cap(0.15, d - 0.05, "CASI 2 METROS", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.1, "subida", -18), (t, "golpe", -16)])


@v.plano(114, "pesaba unos trescientos cuarenta kilos: el armario cae sobre una báscula y la aguja se dispara")
def _(d):
    t = min(0.5, d * 0.35)
    yb = SL - 900 / 2 + 20 / 1100 * 900
    return P(LABF, [lab(), PZ("micro_1947", 540, SL, 900, z=0.5, pie=20, keys=cae(0.0, t, yb - 700, yb)),
                    polvo("#e8dcc8", 30, (150, SL - 120, 930, SL + 20), 5),
                    {"tipo": "forma", "forma": "elipse", "ancho": 700, "alto": 60, "relleno": "#d8c8a8", "op_relleno": 0.5, "x": 540, "y": SL, "z": 0.55,
                     "keys": [{"t": 0, "op": 0, "escala": 0.3}, {"t": t, "op": 0.8, "escala": 0.6}, {"t": t + 0.5, "op": 0, "escala": 1.3}]}],
             cam(1.0, 1.05, (540, 1000), temblor=2), "corte",
             hud=[contador(t, d - 0.05, 0, 340, max(0.5, d * 0.45), " KG", tam=130, color="#ffffff", capsula="#c8301ee6", y=560)], sfx=[(t, "golpe", -10)])


@v.plano(119, "y había que enfriarlo con agua: el agua corre por los tubos del armario")
def _(d):
    els = [lab(), PZ("micro_1947", 540, SL, 1250, z=0.5, pie=20)]
    for k in range(6):   # gotas que bajan por el tubo
        ti = k * 0.18
        els.append({"tipo": "forma", "forma": "elipse", "ancho": 16, "alto": 30, "relleno": "#7ad8ff", "x": 540 + 255 * 1250 / 1100 * 0 + 254, "y": 500, "z": 0.6,
                    "keys": [{"t": 0, "op": 0}, {"t": ti, "op": 1, "y": 600}, {"t": ti + 0.8, "y": SL - 40, "ease": "lineal"}, {"t": ti + 0.85, "op": 0}]})
    els.append(brillo(794, 900, 160, "#7ad8ff", 0.5, 0.58, pulso=[0.2, 0.6]))
    return P(LABF, els, cam(1.15, 1.25, (700, 900)), "corte", hud=[cap(0.15, d - 0.05, "AGUA", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.1, "agua", -16)])


@v.plano(125, "hoy cabe encima de la mesa de tu cocina: el microondas de hoy cae sobre la mesa")
def _(d):
    sc = C.SUELO["bg_cocina"]
    t = min(0.45, d * 0.35)
    return P(COCINA, [BG("bg_cocina"), PZ("mesa_cocina", 540, sc, 700, z=0.35),
                      OB("micro_hoy", 540, sc - 560, 820, z=0.5, keys=cae(0.0, t, 500, sc - 560)),
                      brillo(420, sc - 580, 240, "#ffd88a", 0.6, 0.52, keys=[{"t": 0, "op": 0}, {"t": t + 0.3, "op": 0}, {"t": t + 0.45, "op": 1}], pulso=[0.15, 0.5])],
             cam(1.0, 1.05, (540, sc - 500)), "corte", hud=[cap(0.15, d - 0.05, "HOY", "#141414", "#ffd23fe6", 140, y=560)], sfx=[(t, "golpe", -16), (t + 0.3, "ding", -18)])


@v.plano(134, "¿tú habrías probado con el huevo? (bucle): el huevo vuelve, tiembla en el banco y la barra se derrite como al principio")
def _(d):
    t = max(0.6, d * 0.5)
    return P(LABF, [lab(), *banco(1380, 0.3), OB("huevo", 860, 1230, 240, z=0.55, keys=tiembla(860, 1230, 0.1, t, 6, 0.05) + [{"t": t, "op": 1}, {"t": t + 0.2, "op": 0}])]
             + derrite(600, 880, 1000, d, fps=2.0, keys=[{"t": 0, "op": 0.0}, {"t": t * 0.5, "op": 1}])
             + gotas(170, 1000, 1370, t, 3, 0.3),
             cam(1.0, 1.12, (540, 1080)), "corte", hud=[cap(0.15, t, "¿Y TÚ?", "#141414", "#ff3df2e6", 130, y=560)], sfx=[(0.1, "rumor", -20), (t, "agua", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1050), y=560):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 140, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(12, "micro: 1945")(micro(OSCURO, lambda d: [BG("bg_cielo_naranja"), PZ("radar", 560, C.SUELO["bg_cielo_naranja"], 900, z=0.45)], "1945", sfx="golpe", foco=(500, 900)))
v.plano(25, "micro: 12 años")(micro(["#7ab4e0", "#6a645a"], lambda d: [BG("bg_calle_1839"), PZ("nino_corre", 700, C.SUELO["bg_calle_1839"], 620, z=0.5)], "12", foco=(700, 1150)))
v.plano(43, "micro: el radar de cerca")(micro(OSCURO, lambda d: [BG("bg_cielo_naranja"), PZ("radar", 380, C.SUELO["bg_cielo_naranja"], 1100, z=0.45)] + ondas_de(260, 700, 0.0, d, CIAN, 420, 0.25),
                                               None, sfx="senal", foco=(380, 800)))
v.plano(117, "micro: 340 kilos")(micro(LABF, lambda d: [lab(), PZ("micro_1947", 540, SL, 900, z=0.5, pie=20)], "340 KG",
                                        "#ffffff", "#c8301ee6", sfx="golpe", foco=(540, 1150)))

golpes(v, n=8, deja=0.9, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-k-01-microondas-chocolate", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1291, "db": -13},
            claves=["chocolate", "microondas", "cuarenta", "Percy", "Spencer", "doce", "radares", "magnetrón", "ondas", "raro", "bolsillo",
                    "derretido", "curioso", "comida", "maíz", "palomitas", "huevo", "tetera", "explota", "compañero", "patente", "dos", "metros",
                    "trescientos", "kilos", "agua", "cocina"],
            ep_extra={"sfx_bajo_voz": True})
