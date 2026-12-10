"""03 · Big Ben es una campana (no la torre) — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-c.
EXPERIMENTO del lote: gancho de contraste («Big Ben es una campana.»).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210c as C  # noqa: E402
from comun_1210c import *  # noqa: E402,F401,F403
import ilus_1210c  # noqa: E402

SVG = ilus_1210c.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
TORRE = ["#2a1a2a", "#1a1008"]
CAMP = ["#2a2018", "#1a120c"]
FUEGO = ["#1a0a04", "#3a1a08"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


def golpe_campana(pieza, x, y, ancho, t_hit, d, z=0.5, martillo=True, keys=None, mazo=1.0, ondas_on=True):
    """La campana (lienzo 900×900) golpeada por fuera por el martillo en `t_hit`: el martillo llega desde la derecha,
    la campana tiembla y salen ondas de sonido desde el punto del golpe."""
    s = ancho / 900
    px, py = x + 240 * s, y + 136 * s          # punto del golpe (lado derecho, a la altura del bordón)
    els = [OB(pieza, x, y, ancho, z=z, keys=(list(keys) if keys else []) + tiembla(x, y, t_hit, t_hit + 0.35, 7, 0.05))]
    if martillo:
        mw = 520 * s * mazo
        mx, my = px + (260 - 90) * s * mazo, py - 10 * s * mazo
        els.append(OB("martillo_izq", mx, my, mw, z=z + 0.05,
                      keys=[{"t": 0, "x": mx + 180 * s, "rot": -14}, {"t": max(0.01, t_hit - 0.02), "x": mx, "rot": 0, "ease": "entrada"},
                            {"t": t_hit + 0.3, "x": mx + 120 * s, "rot": -8, "ease": "salida"}, {"t": d, "x": mx + 140 * s, "rot": -10}]))
    if ondas_on:
        els += [onda(px, py, t_hit + k * 0.25, r1=380 * s / 1.1 + 200, color=ORO, dur=0.9, z=0.7) for k in range(3) if t_hit + k * 0.25 < d - 0.2]
    return els


def torre_en(pieza, x, suelo, alto, keys=None, z=0.45):
    return PZ(pieza, x, suelo, alto, z=z, pie=15, keys=keys or [])


@v.plano(0, "gancho: la gran campana enorme; el martillo la golpea por fuera y salen ondas")
def _(d):
    t = min(0.35, d * 0.25)
    return P(CAMP, [BG("bg_campanario"), brillo(540, 1000, 520, "#ffcf8a", 0.4, 0.2)]
             + golpe_campana("campana_bb", 520, 1000, 1080, t, d, keys=arranque(520, 1000, d, "abajo", 200, 20)),
             cam(1.15, 1.0, (560, 1050)), vineta=0.45, hud=[cap(t + 0.1, d - 0.05, "BIG BEN", "#141414", "#ffd23fe6", 130, y=600)],
             sfx=[(0.0, "whoosh", -14), (t, "golpe", -10), (t + 0.02, "ding", -12)])


@v.plano(5, "no es la torre: es la campana que hay dentro: la torre se tacha, se abre por el campanario y la cámara entra hasta la campana")
def _(d):
    s = C.SUELO["bg_cielo_naranja"]
    t9 = max(0.9, v.w(9) - v.w(5))
    return P(TORRE, [BG("bg_cielo_naranja"), torre_en("torre_isabel", 540, s, 1100, keys=[{"t": 0, "op": 1}, {"t": t9, "op": 1}, {"t": t9 + 0.15, "op": 0}]),
                     torre_en("torre_corte", 540, s, 1100, keys=[{"t": 0, "op": 0}, {"t": t9, "op": 0}, {"t": t9 + 0.15, "op": 1}]),
                     senala(540, 545, t9 + 0.2, d - 0.05, 110, ORO)]
             + [{**f, "keys": f["keys"] + [{"t": t9, "op": 1}, {"t": t9 + 0.1, "op": 0}]} for f in tacha(540, 1000, min(0.4, t9 * 0.4), 220)],
             cam(1.0, 2.2, (540, 900), (540, 560)), "corte",
             hud=[cap(0.02, t9 - 0.02, "LA TORRE, NO", "#ffffff", "#ff3d3de6", 110, y=1180), cap(t9 + 0.1, d - 0.05, "DENTRO", "#141414", "#ffd23fe6", 120, y=1180)],
             sfx=[(0.3, "zap", -16), (t9, "whoosh", -18), (t9 + 0.3, "ding", -20)])


@v.plano(15, "la torre se llama torre de Isabel desde dos mil doce: la torre de noche con las esferas encendidas y los años que corren")
def _(d):
    s = C.SUELO["bg_ciudad"]
    t22 = max(1.2, v.w(22) - v.w(15))
    return P(TORRE, [BG("bg_ciudad"), torre_en("torre_isabel_noche", 540, s, 1150, keys=[{"t": 0, "escala": 0.94, "x": 540}, {"t": 0.35, "escala": 1.0, "ease": "elastico"},
                                                                                  {"t": t22, "x": 540}, {"t": t22 + 0.4, "x": 720, "ease": "suave"}]),
                     brillo(540, 640, 200, "#ffd27a", 0.5, 0.3, keys=[{"t": t22, "x": 540}, {"t": t22 + 0.4, "x": 720}]),
                     OB("calendario_hoja", 280, 1000, 360, z=0.5, keys=[{"t": 0, "op": 0}, {"t": t22, "op": 0, "escala": 0.5}, {"t": t22 + 0.3, "op": 1, "escala": 1.0, "ease": "elastico"}])],
             cam(1.0, 1.05, (540, 900)), "corte",
             hud=[cap(0.02, t22 - 0.02, "TORRE DE ISABEL", "#141414", "#ffd23fe6", 100, y=1180),
                  contador(t22 + 0.05, d - 0.05, 1990, 2012, max(0.5, (d - t22) * 0.5), "", miles=False, tam=110, color="#141414", capsula="#ffd23fe6", y=1010, x=280)],
             sfx=[(0.1, "pop", -18), (t22, "tictac", -20, {"dur": 0.8})])


@v.plano(26, "por los sesenta años de reinado de Isabel segunda: una corona dorada baja y brilla")
def _(d):
    return P(CAMP, [BG("bg_campanario"), brillo(540, 1050, 380, "#ffe08a", 0.6, 0.3, pulso=[0.15, 0.6]),
                    OB("corona", 540, 1050, 640, z=0.5, keys=cae(0.0, min(0.5, d * 0.3), 700, 1050) + [{"t": d, "rot": 3}])],
             cam(1.0, 1.06, (540, 1050)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 60, max(0.6, d * 0.4), " AÑOS", tam=120, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.2, "brillo", -16)])


@v.plano(35, "Big Ben es la gran campana de las horas: el martillo da la hora y las ondas salen del campanario")
def _(d):
    t = min(0.6, d * 0.4)
    return P(CAMP, [BG("bg_campanario")] + golpe_campana("campana_bb", 540, 1050, 900, t, d),
             cam(1.0, 1.06, (560, 1050)), "corte", hud=[cap(0.15, d - 0.05, "LAS HORAS", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(t, "golpe", -12), (t + 0.02, "ding", -14)])


@v.plano(44, "y pesa casi catorce toneladas: la campana cae a plomo y el suelo tiembla")
def _(d):
    t1 = min(0.45, d * 0.3)
    return P(CAMP, [BG("bg_campanario"), OB("campana_bb", 540, 1050, 900, z=0.5, keys=cae(0.0, t1, 600, 1050))],
             cam(1.0, 1.04, (540, 1050), temblor=4), "corte",
             hud=[contador(0.1, d - 0.05, 0, 13.7, max(0.5, d * 0.45), " T", decimales=1, tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(t1 * 0.6, "golpe", -10), (t1 * 0.6, "impacto", -14)], energia=0.8)


@v.plano(49, "pero tiene una historia rara: la campana en penumbra y una luz que parpadea")
def _(d):
    return P(CAMP, [BG("bg_campanario"), OB("campana_bb", 540, 1050, 900, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}]),
                    brillo(540, 900, 500, "#ffcf8a", 0.4, 0.6, pulso=[0.2, 0.35])],
             cam(1.0, 1.08, (540, 1000)), "corte", vineta=0.75, hud=[cap(0.15, d - 0.05, "PERO…", "#ffffff", "#ff3d3de6", 130, y=600)], sfx=[(0.15, "impacto", -16)], energia=0.4)


@v.plano(54, "la primera que fundieron: el cazo vierte bronce al rojo en el molde; un fundidor mira")
def _(d):
    return P(FUEGO, [brillo(560, 900, 600, "#ff8a2a", 0.5, 0.1, pulso=[0.12, 0.4]), OB("molde", 620, 1050, 900, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                     PZ("fundidor", 200, 1470, 760, z=0.55)],
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.15, d - 0.05, "LA PRIMERA", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "rumor", -16), (0.3, "burbuja", -20)])


@v.plano(58, "se rajó en las pruebas: el martillo la golpea y una raja enorme le cruza la cara")
def _(d):
    t = min(0.35, d * 0.25)
    return P(CAMP, [BG("bg_campanario")] + golpe_campana("campana_bb", 520, 1050, 950, t, d, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.03, "op": 0}], ondas_on=False)
             + [OB("campana_rota", 520, 1050, 950, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.03, "op": 1}] + tiembla(520, 1050, t, t + 0.4, 9, 0.05))],
             cam(1.0, 1.06, (540, 1050), temblor=3), "corte", hud=[cap(t, d - 0.05, "SE RAJÓ", "#ffffff", "#ff3d3de6", 120, y=600)],
             sfx=[(t, "golpe", -10), (t + 0.05, "roce", -14)], energia=0.8)


@v.plano(63, "antes de subirla a la torre: la campana rota en el suelo, la flecha hacia el campanario se tacha")
def _(d):
    s = C.SUELO["bg_cielo_naranja"]
    return P(TORRE, [BG("bg_cielo_naranja"), torre_en("torre_isabel", 780, s, 1100), OB("campana_rota", 300, s - 160, 420, z=0.55),
                     flecha([[330, s - 360], [560, 900], [700, 600]], 0.1, max(0.5, d * 0.5), ORO, 8, disc=[18, 12], z=0.6)] + tacha(560, 900, max(0.55, d * 0.55), 90),
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "NUNCA SUBIÓ", "#ffffff", "#ff3d3de6", 110, y=1180)], sfx=[(0.6, "zap", -18)])


@v.plano(69, "fundieron otra, más ligera: otra vez el bronce al rojo y una campana nueva que brilla al salir")
def _(d):
    t = min(0.5, d * 0.35)
    return P(FUEGO, [brillo(540, 1000, 600, "#ff8a2a", 0.45, 0.1), OB("molde", 540, 1050, 900, z=0.45, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                     OB("campana_bb", 540, 1000, 820, z=0.5, keys=[{"t": 0, "op": 0, "y": 1200}, {"t": t, "op": 1, "y": 1000, "ease": "salida"}]),
                     brillo(540, 1000, 300, "#ffe08a", 0.5, 0.55, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "MÁS LIGERA", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.1, "rumor", -16), (t, "brillo", -16)])


@v.plano(73, "y en mil ochocientos cincuenta y nueve: la torre de noche con la campana ya arriba")
def _(d):
    s = C.SUELO["bg_ciudad"]
    return P(TORRE, [BG("bg_ciudad"), torre_en("torre_corte", 540, s, 1150), brillo(540, 560, 160, "#ffcf8a", 0.5, 0.5)],
             cam(1.0, 1.08, (540, 800)), "corte",
             hud=[contador(0.05, d - 0.05, 1800, 1859, max(0.5, d * 0.45), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=1180)], sfx=[(0.1, "tictac", -20, {"dur": 0.8})])


@v.plano(80, "empezó a sonar: la campana suena y las ondas salen por los arcos")
def _(d):
    t = min(0.25, d * 0.2)
    return P(CAMP, [BG("bg_campanario")] + golpe_campana("campana_bb", 540, 1050, 900, t, d),
             cam(1.0, 1.06, (560, 1050)), "corte", hud=[cap(0.15, d - 0.05, "SUENA", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(t, "golpe", -12), (t + 0.02, "ding", -12)])


@v.plano(83, "¿cuánto duró entera?: en un despacho antiguo, la campana pequeña sobre la mesa y una hoja de calendario que aparece")
def _(d):
    s = C.SUELO["bg_estudio_1800"]
    return P(CAMP, [BG("bg_estudio_1800"), PZ("campana_bb", 380, s, 620, z=0.5, pie=250), OB("calendario_hoja", 800, 1050, 360, z=0.55, keys=aparece(0.1, 0.35)),
                    brillo(380, 1150, 260, "#ffcf8a", 0.4, 0.3)],
             cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿CUÁNTO DURÓ?", "#141414", "#ff3df2e6", 104, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(86, "unos dos meses: dos hojas del calendario salen volando")
def _(d):
    t = min(0.25, d * 0.2)
    return P(CAMP, [BG("bg_campanario"), OB("calendario_taco", 540, 1150, 520, z=0.5),
                    OB("calendario_hoja", 540, 1130, 460, z=0.55, keys=[{"t": 0, "x": 540, "rot": 0, "op": 1}, {"t": t + 0.4, "x": 1000, "y": 800, "rot": 40, "op": 0, "ease": "salida"}]),
                    OB("calendario_hoja", 540, 1130, 460, z=0.54, keys=[{"t": 0, "op": 1}, {"t": t + 0.35, "x": 540, "rot": 0}, {"t": t + 0.8, "x": 60, "y": 820, "rot": -40, "op": 0, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 2, max(0.5, d * 0.5), " MESES", tam=130, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(t, "whoosh", -18), (t + 0.35, "whoosh", -18)])


@v.plano(89, "el martillo pesaba demasiado: el mazo enorme de cerca, que baja con todo su peso")
def _(d):
    return P(CAMP, [BG("bg_campanario"), OB("martillo_izq", 540, 1080, 1100, z=0.5, keys=[{"t": 0, "rot": -18, "y": 980}, {"t": min(0.5, d * 0.35), "rot": 0, "y": 1080, "ease": "entrada"},
                                                                                      {"t": d, "rot": 2, "y": 1090}])],
             cam(1.0, 1.06, (540, 1080), temblor=2), "corte", hud=[cap(0.15, d - 0.05, "DEMASIADO PESO", "#ffffff", "#ff3d3de6", 104, y=600)],
             sfx=[(min(0.5, d * 0.35), "golpe", -12)])


@v.plano(93, "y la campana se agrietó: golpe, temblor y aparece la grieta")
def _(d):
    t = min(0.3, d * 0.2)
    return P(CAMP, [BG("bg_campanario")] + golpe_campana("campana_bb", 540, 1050, 950, t, d, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.03, "op": 0}], mazo=1.2, ondas_on=False)
             + [OB("campana_bb_grieta", 540, 1050, 950, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.03, "op": 1}] + tiembla(540, 1050, t, t + 0.4, 9, 0.05))],
             cam(1.0, 1.08, (600, 1100), temblor=3), "corte", hud=[cap(0.05, d - 0.02, "GRIETA", "#ffffff", "#ff3d3de6", 120, y=600)],
             sfx=[(t, "golpe", -10), (t + 0.05, "roce", -14)], energia=0.85)


@v.plano(98, "pasó años callada; ¿y cómo la arreglaron?: la campana agrietada, quieta, en penumbra; el polvo cae y un anillo marca la grieta")
def _(d):
    t1 = max(0.9, v.w(101) - v.w(98))
    return P(CAMP, [BG("bg_campanario"), OB("campana_bb_grieta", 540, 1050, 900, z=0.5, keys=[{"t": 0, "escala": 1.03}, {"t": d, "escala": 1.0}]),
                    polvo("#ffe6c0", 30, (100, 500, 980, 1500), 7), senala(640, 1150, t1 + 0.1, d - 0.05, 120, MAG)],
             cam(1.05, 1.0, (540, 1050), (580, 1100)), "corte", vineta=0.8,
             hud=[cap(0.05, t1 - 0.02, "AÑOS CALLADA", "#ffffff", "#5a5a6ae6", 104, y=600), cap(t1 + 0.05, d - 0.05, "¿Y AHORA?", "#141414", "#ff3df2e6", 120, y=600)],
             sfx=[(0.1, "rumor", -22), (t1 + 0.1, "senal", -18)], energia=0.25)


@v.plano(105, "no la cambiaron: una campana nueva de fantasma aparece encima y se tacha")
def _(d):
    return P(CAMP, [BG("bg_campanario"), OB("campana_bb_grieta", 540, 1080, 900, z=0.5),
                    OB("campana_bb", 540, 700, 420, z=0.55, keys=[{"t": 0, "op": 0}, {"t": 0.15, "op": 0.55}])] + tacha(540, 700, min(0.4, d * 0.35), 140),
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.02, d - 0.02, "LA MISMA", "#141414", "#ffd23fe6", 120, y=1180)], sfx=[(0.4, "zap", -18)])


@v.plano(108, "la giraron un octavo de vuelta: la campana gira sobre sí misma y una flecha curva la rodea")
def _(d):
    t = max(0.6, d * 0.6)
    return P(CAMP, [BG("bg_campanario"), OB("campana_bb_grieta", 540, 1050, 950, z=0.5, keys=[{"t": 0, "ex": 1.0, "x": 540}, {"t": t * 0.5, "ex": 0.9, "x": 520, "ease": "suave"},
                                                                                       {"t": t, "ex": 1.0, "x": 500, "ease": "suave"}]),
                    flecha([[180, 1400], [540, 1480], [900, 1400]], 0.05, t, CIAN, 10, z=0.6)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "1/8 DE VUELTA", "#141414", "#2ff3ffe6", 104, y=600)], sfx=[(0.1, "roce", -16)])


@v.plano(114, "para golpear en otro punto: el martillo pega en un sitio sano, lejos de la grieta")
def _(d):
    t = min(0.4, d * 0.3)
    return P(CAMP, [BG("bg_campanario")] + golpe_campana("campana_bb_grieta", 440, 1050, 900, t, d) + [senala(440 + 240, 1050 + 136, t, d - 0.05, 70, LIMA)],
             cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.15, d - 0.05, "OTRO PUNTO", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(t, "golpe", -14), (t + 0.02, "ding", -14)])


@v.plano(119, "y le pusieron un martillo más ligero: el mazo grande se tacha y llega uno más pequeño")
def _(d):
    t = min(0.5, d * 0.35)
    return P(CAMP, [BG("bg_campanario"), OB("martillo_izq", 540, 820, 760, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t + 0.2, "op": 1}, {"t": t + 0.4, "op": 0.3}]),
                    OB("martillo_izq", 540, 1300, 460, z=0.55, keys=[{"t": 0, "x": 1300}, {"t": t + 0.3, "x": 540, "ease": "salida"}, {"t": d, "rot": -4}])] + tacha(540, 820, t, 160),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "MÁS LIGERO", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(t, "zap", -18), (t + 0.3, "whoosh", -18)])


@v.plano(126, "la grieta sigue ahí: la cámara se acerca mucho a la grieta, con su cuadrado recortado")
def _(d):
    return P(CAMP, [BG("bg_campanario"), OB("campana_bb_grieta", 540, 1050, 950, z=0.5), senala(663, 1170, 0.3, d - 0.05, 90, ROJO)],
             cam(1.0, 1.9, (540, 1050), (650, 1130)), "corte", hud=[cap(0.15, d - 0.05, "SIGUE AHÍ", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.3, "senal", -18)])


@v.plano(130, "así que cuando oyes Big Ben: la torre de noche y las ondas de la campanada sobre la ciudad")
def _(d):
    s = C.SUELO["bg_ciudad"]
    return P(TORRE, [BG("bg_ciudad"), torre_en("torre_isabel_noche", 540, s, 1150)] + ondas(540, 560, 0.1, d, 0.4, r1=380, color=ORO),
             cam(1.0, 1.05, (540, 800)), "corte", hud=[cap(0.15, d - 0.05, "BIG BEN", "#141414", "#ffd23fe6", 120, y=1180)], sfx=[(0.1, "ding", -14)])


@v.plano(136, "oyes una campana rajada: la campana agrietada suena y las ondas salen desde la grieta")
def _(d):
    t = min(0.3, d * 0.25)
    return P(CAMP, [BG("bg_campanario")] + golpe_campana("campana_bb_grieta", 520, 1050, 1000, t, d) + [senala(520 + 115, 1050 + 170, t, d - 0.05, 80, ROJO)],
             cam(1.0, 1.06, (560, 1080)), "corte", hud=[cap(0.15, d - 0.05, "RAJADA", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(t, "golpe", -12), (t + 0.02, "ding", -12)])


@v.plano(140, "¿lo sabías? (bucle): la gran campana enorme vuelve a sonar")
def _(d):
    t = min(0.3, d * 0.25)
    return P(CAMP, [BG("bg_campanario"), brillo(540, 1000, 520, "#ffcf8a", 0.4, 0.2)] + golpe_campana("campana_bb", 520, 1000, 1080, t, d),
             cam(1.0, 1.12, (560, 1050)), "corte", sfx=[(t, "golpe", -12), (t + 0.02, "ding", -12)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(48, "micro: 13,7 toneladas")(micro(CAMP, lambda d: [BG("bg_campanario"), OB("campana_bb", 540, 1100, 1000, z=0.5)], "13,7 T", sfx="golpe"))
v.plano(96, "micro: la grieta de cerca")(micro(CAMP, lambda d: [BG("bg_campanario"), OB("campana_bb_grieta", 540, 1050, 950, z=0.5)], None, sfx="roce", foco=(660, 1160)))
v.plano(33, "micro: la corona de cerca")(micro(CAMP, lambda d: [BG("bg_campanario"), brillo(540, 1050, 380, "#ffe08a", 0.6, 0.3), OB("corona", 540, 1050, 800, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 2}])],
                                                None, sfx="brillo"))
v.plano(139, "micro: la grieta que suena")(micro(CAMP, lambda d: [BG("bg_campanario"), OB("campana_bb_grieta", 540, 1050, 950, z=0.5, keys=tiembla(540, 1050, 0.0, d, 6, 0.05))]
                                                 + ondas(663, 1170, 0.0, d, 0.2, r1=200, color=ROJO), None, sfx="ding", foco=(660, 1160)))
v.plano(113, "micro: la campana girada")(micro(CAMP, lambda d: [BG("bg_campanario"), OB("campana_bb_grieta", 500, 1050, 950, z=0.5, keys=[{"t": 0, "ex": 0.95}, {"t": d, "ex": 1.0}]),
                                                                flecha([[180, 1400], [540, 1480], [900, 1400]], 0.0, 0.01, CIAN, 10, z=0.6)], None, sfx="roce", foco=(540, 1300)))
v.plano(124, "micro: el martillo ligero")(micro(CAMP, lambda d: [BG("bg_campanario"), OB("martillo_izq", 540, 1080, 700, z=0.5, keys=[{"t": 0, "rot": -6}, {"t": d, "rot": 0}])], None, sfx="tic"))

golpes(v, n=8, deja=1.0, minimo=0.3, maximo=0.5)
partir(v, n=1)
v.construir("2026-12-10-banco-c-03-big-ben-campana", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1212, "db": -13},
            claves=["Big", "Ben", "campana", "torre", "Isabel", "dos", "doce", "sesenta", "horas", "catorce", "toneladas", "rara", "fundieron", "rajó",
                    "ligera", "cincuenta", "sonar", "meses", "martillo", "agrietó", "callada", "octavo", "punto", "ligero", "grieta", "rajada"],
            ep_extra={"sfx_bajo_voz": True})
