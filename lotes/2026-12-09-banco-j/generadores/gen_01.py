"""01 · Aquí llueve metano (Titán, la luna de Saturno) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-j.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209j as C  # noqa: E402
from comun_1209j import *  # noqa: E402,F401,F403
import ilus_1209j  # noqa: E402

SVG = ilus_1209j.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
NARANJA = ["#6a3010", "#1a0800"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SL = C.SUELO["bg_titan_lago"]


def lago():
    return BG("bg_titan_lago")


def llueve(d, z=0.7, vel=900, op=0.9):
    """Dos cortinas de lluvia de metano que caen sin parar (una más lejos y más lenta)."""
    out = []
    for k, (y0, s, zz, o) in enumerate(((-200, 1.0, z, op), (300, 0.8, z - 0.3, op * 0.6))):
        dy = vel * s * d
        for y in (y0, y0 - 1000):
            out.append(OB("lluvia_metano", 540, y, 1080, z=zz, keys=[{"t": 0, "y": y, "op": o}, {"t": d, "y": y + dy, "ease": "lineal"}]))
    for x, y0, a in ((230, 520, 110), (850, 760, 90), (620, 380, 70)):   # gotas gordas que caen despacio
        out.append(OB("gota_metano", x, y0, a, z=z - 0.1, keys=[{"t": 0, "y": y0, "op": o}, {"t": d, "y": y0 + 380 * d, "ease": "lineal"}]))
    return out


def ondas_lago(x, y, t0, d, cada=0.5, color="#ffc670"):
    return ondas(x, y, t0, d, cada, r1=180, color=color, dur=0.8, z=0.4, grosor=5, ey=0.25)


def titan_gira(x, y, ancho, d, z=0.45, keys=()):
    return [brillo(x, y, ancho * 0.6, "#ffb060", 0.35, z - 0.01), OB("titan", x, y, ancho, z=z, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 8}] + list(keys))]


@v.plano(0, "gancho: una gota enorme de metano cae y salpica en un lago negro bajo la lluvia naranja")
def _(d):
    t = min(1.0, d * 0.5)
    return P(NARANJA, [lago(), OB("nube_metano", 540, 520, 1100, z=0.3, keys=[{"t": 0, "x": 560}, {"t": d, "x": 500}])] + llueve(d)
             + [OB("gota_metano", 540, 900, 420, z=0.6, keys=[{"t": 0, "y": 860, "ey": 1.15, "ex": 0.92, "rot": -4, "op": 1}, {"t": 0.3, "ex": 0.96, "ey": 1.08}, {"t": t, "y": 1230, "rot": 3, "op": 1, "ease": "entrada"},
                                                              {"t": t + 0.02, "op": 0}]),
                OB("gota_metano", 300, 900, 140, z=0.5, keys=[{"t": 0, "y": 700}, {"t": d, "y": 1300, "ease": "lineal"}, {"t": d * 0.9, "op": 1}, {"t": d, "op": 0}]),
                OB("gota_metano", 800, 900, 120, z=0.5, keys=[{"t": 0, "y": 600}, {"t": d, "y": 1250, "ease": "lineal"}]),
                brillo(540, 1260, 260, "#ffc060", 0.6, 0.55, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.1, "op": 1}, {"t": d, "op": 0.3}])]
             + ondas_lago(540, 1300, t, d, 0.35, CIAN),
             cam(1.12, 1.0, (540, 1050)), vineta=0.45, sfx=[(0.0, "whoosh", -16), (t, "agua", -10), (0.05, "rumor", -22, {"dur": d})])


@v.plano(3, "es Titán: el globo naranja y brumoso gira en el espacio")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("saturno", 860, 560, 560, z=0.3, keys=[{"t": 0, "x": 900}, {"t": d, "x": 860}])]
             + titan_gira(500, 1120, 880, d, keys=[{"t": 0, "escala": 1.25}, {"t": 0.4, "escala": 1.0, "ease": "salida"}]),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "TITÁN", "#141414", "#ffb060e6", 130, y=600)], sfx=[(0.05, "whoosh", -16), (0.3, "brillo", -18)])


@v.plano(6, "una luna de Saturno: Saturno enorme con sus anillos y Titán pequeño que pasa por delante")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("saturno", 540, 1050, 1300, z=0.4, keys=[{"t": 0, "rot": -2, "escala": 0.95}, {"t": d, "rot": 2, "escala": 1.02}]),
                     OB("titan", 0, 0, 150, z=0.5, keys=[{"t": 0, "x": 140, "y": 1330}, {"t": d, "x": 420, "y": 1360, "ease": "lineal"}]),
                     flecha([[60, 1240], [500, 1420], [900, 1380]], 0.05, max(0.5, d * 0.7), ORO, 6, disc=[18, 14], z=0.45)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "SATURNO", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "ding", -18)])


@v.plano(9, "allí hace tanto frío: el termómetro se hunde en la orilla helada")
def _(d):
    return P(NARANJA, [lago(), OB("piedras_hielo", 540, SL + 120, 1100, z=0.4),
                       PZ("termometro", 540, SL - 40, 900, z=0.55, keys=aparece(0.0, 0.35)), brillo(540, 1300, 200, CIAN, 0.4, 0.54)] + llueve(d, op=0.5),
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.2, d - 0.05, 0, -180, max(0.8, d * 0.6), " °C", miles=False, tam=130, color="#141414", capsula="#2ff3ffe6", y=600)],
             sfx=[(0.1, "roce", -18), (0.3, "subida", -20)], energia=0.4)


@v.plano(19, "el metano: la molécula de metano aparece y gira")
def _(d):
    return P(["#0b0f24", "#1b1340"], [BG("bg_cerebro"), OB("metano_mol", 540, 1080, 620, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": 0}, {"t": d, "rot": 40}]),
                                     brillo(540, 1080, 330, CIAN, 0.35, 0.45)],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "METANO", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.05, "pop", -16)])


@v.plano(22, "que en la Tierra es un gas: el fuego azul de una cocina se enciende")
def _(d):
    s = C.SUELO["bg_cocina"]
    return P(["#141428", "#06060e"], [BG("bg_cocina"), PZ("mesa_cocina", 540, s, 760, z=0.4),
                                     OB("fogon", 540, 1000, 640, z=0.5, keys=[{"t": 0, "escala": 0.9}, {"t": 0.2, "escala": 1.0, "ease": "rebote"}]),
                                     brillo(540, 920, 260, "#4a9aff", 0.6, 0.52, pulso=[0.15, 0.25]),
                                     OB("metano_mol", 760, 760, 170, z=0.55, keys=[{"t": 0, "y": 880, "op": 0}, {"t": 0.4, "op": 1}, {"t": d, "y": 620, "rot": 60}]),
                                     OB("metano_mol", 330, 800, 140, z=0.55, keys=[{"t": 0, "y": 920, "op": 0}, {"t": 0.6, "op": 1}, {"t": d, "y": 680, "rot": -50}])],
             cam(1.0, 1.06, (540, 950)), "corte", hud=[cap(0.15, d - 0.05, "GAS", "#ffffff", "#2a6affe6", 130, y=560)],
             sfx=[(0.05, "zap", -18), (0.1, "roce", -18, {"dur": 1.2})])


@v.plano(29, "es líquido: gotas de metano caen en el lago y lo agitan")
def _(d):
    els = [lago()]
    for i, x in enumerate((300, 560, 800)):
        ti = 0.05 + i * 0.18
        els.append(OB("gota_metano", x, 0, 220, z=0.55, keys=[{"t": 0, "y": 500, "op": 0}, {"t": ti, "y": 500, "op": 1}, {"t": ti + 0.45, "y": 1280, "ease": "entrada"}, {"t": ti + 0.47, "op": 0}]))
        els += ondas_lago(x, 1320, ti + 0.45, d, 0.6)
    return P(NARANJA, els, cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "LÍQUIDO", "#141414", "#ffb060e6", 130, y=600)],
             sfx=[(0.5, "agua", -14), (0.7, "agua", -16)])


@v.plano(31, "y hace como el agua: la Tierra y Titán, uno junto al otro, con un igual")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_azul", 280, 1050, 420, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": 0}, {"t": d, "rot": 10}])]
             + titan_gira(800, 1050, 440, d, keys=aparece(0.15, 0.35))
             + [flecha([[480, 1050], [600, 1050]], 0.3, 0.6, CIAN, 12, z=0.6)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "COMO EL AGUA", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "pop", -18), (0.3, "pop", -18)])


@v.plano(38, "cae como lluvia: la nube descarga y la lluvia llena la pantalla")
def _(d):
    return P(NARANJA, [lago(), OB("nube_metano", 540, 500, 1200, z=0.6, keys=[{"t": 0, "x": 520}, {"t": d, "x": 560}])] + llueve(d, 0.7, 1100)
             + ondas_lago(300, 1300, 0.2, d, 0.45) + ondas_lago(780, 1360, 0.4, d, 0.5),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "LLUVIA", "#141414", "#ffb060e6", 120, y=1150)], sfx=[(0.05, "rumor", -16, {"dur": d})])


@v.plano(42, "y baja por ríos: Titán desde el aire, un trazo baja serpenteando por el cauce")
def _(d):
    return P(NARANJA, [BG("bg_titan_aire"), flecha([[120, -40], [300, 220], [180, 480], [420, 700], [330, 950], [560, 1150], [690, 1300]], 0.0, max(0.6, d * 0.8), CIAN, 12, z=0.6)],
             cam(1.05, 1.15, (400, 800), (560, 1150)), "corte", hud=[cap(0.15, d - 0.05, "RÍOS", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.1, "agua", -16)])


@v.plano(46, "hasta lagos y mares: el lago negro se abre hasta el horizonte")
def _(d):
    return P(NARANJA, [lago(), OB("piedras_hielo", 300, SL + 140, 900, z=0.6)] + llueve(d, op=0.4) + ondas_lago(700, 1350, 0.1, d, 0.6),
             cam(1.2, 1.0, (540, 1250)), "corte", hud=[cap(0.05, d - 0.05, "MARES", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "ola", -16)])


@v.plano(49, "¿cómo lo sabemos?: Titán gira y una nave cruza a lo lejos")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea")] + titan_gira(540, 1150, 820, d)
             + [OB("cassini", 0, 0, 220, z=0.6, keys=[{"t": 0, "x": 1000, "y": 620, "rot": -10}, {"t": d, "x": 760, "y": 680, "rot": -4, "ease": "lineal"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "¿CÓMO?", "#141414", "#ff3df2e6", 130, y=600)], sfx=[(0.1, "senal", -18)])


@v.plano(52, "en dos mil cinco, la sonda Huygens: la sonda se suelta de la nave y cae hacia Titán")
def _(d):
    t = min(0.5, d * 0.3)
    return P(NEGRO, [BG("bg_via_lactea"), OB("titan", 540, 1700, 1500, z=0.35, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 3}]),
                     OB("cassini", 360, 640, 420, z=0.5, keys=[{"t": 0, "x": 380}, {"t": d, "x": 300}]),
                     OB("huygens_posada", 0, 0, 200, z=0.55, keys=[{"t": 0, "x": 420, "y": 800, "rot": 0}, {"t": t, "x": 420, "y": 800}, {"t": d, "x": 620, "y": 1100, "rot": 25, "ease": "entrada"}]),
                     flecha([[470, 830], [600, 1020]], t, t + 0.4, ORO, 8, z=0.45)],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 1990, 2005, max(0.5, d * 0.45), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(t, "zap", -18), (t + 0.1, "whoosh", -16)])


@v.plano(59, "que viajaba con la nave Cassini: la nave con su antena enorme cruza delante de Saturno")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("saturno", 700, 1500, 900, z=0.3),
                     OB("cassini", 0, 0, 620, z=0.5, keys=[{"t": 0, "x": 760, "y": 1000, "rot": -8}, {"t": d, "x": 440, "y": 1060, "rot": -2, "ease": "lineal"}]),
                     OB("huygens_posada", 0, 0, 120, z=0.52, keys=[{"t": 0, "x": 760 + 150, "y": 1150}, {"t": d, "x": 440 + 150, "y": 1210, "ease": "lineal"}])],
             cam(1.0, 1.05, (560, 1080)), "corte", hud=[cap(0.15, d - 0.05, "CASSINI", "#ffffff", "#2a6affe6", 120, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(65, "bajó en paracaídas: el paracaídas se abre de golpe en el cielo naranja")
def _(d):
    return P(NARANJA, [lago(), OB("nube_metano", 300, 1000, 700, z=0.3, keys=[{"t": 0, "y": 1000}, {"t": d, "y": 700}]),
                       OB("huygens_paracaidas", 540, 780, 620, z=0.55, keys=[{"t": 0, "ey": 0.3, "ex": 0.6, "y": 900}, {"t": 0.35, "ey": 1.0, "ex": 1.0, "y": 760, "ease": "rebote"},
                                                                          {"t": d, "y": 880, "rot": 4, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 900)), "corte", hud=[cap(0.12, d - 0.05, "PARACAÍDAS", "#141414", "#ffffffe6", 96, y=1170)], sfx=[(0.05, "whoosh", -14), (0.3, "golpe", -18)])


@v.plano(68, "durante más de dos horas: la sonda baja balanceándose entre la bruma")
def _(d):
    return P(NARANJA, [lago(), OB("nube_metano", 800, 600, 600, z=0.6, keys=[{"t": 0, "y": 500}, {"t": d, "y": 300}]),
                       OB("huygens_paracaidas", 540, 900, 560, z=0.55, keys=[{"t": 0, "y": 820, "rot": -6}, {"t": d * 0.5, "rot": 6, "ease": "suave"}, {"t": d, "y": 980, "rot": -4, "ease": "suave"}])],
             cam(1.0, 1.04, (540, 950)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 2, max(0.5, d * 0.45), " HORAS", contar_prefijo="+", tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "roce", -18)])


@v.plano(73, "vio cauces de ríos: el terreno desde el aire, con los cauces oscuros señalados")
def _(d):
    return P(NARANJA, [BG("bg_titan_aire"), senala(330, 940, 0.2, d - 0.05, 120, CIAN), senala(820, 1060, 0.4, d - 0.05, 100, CIAN)],
             cam(1.25, 1.1, (540, 960)), "corte", hud=[cap(0.15, d - 0.05, "CAUCES", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.2, "ding", -18)])


@v.plano(77, "y en el suelo: la sonda se posa en la orilla y levanta polvo")
def _(d):
    t = min(0.6, d * 0.45)
    return P(NARANJA, [lago(), OB("huygens_posada", 540, SL - 60, 560, z=0.55, keys=cae(0.0, t, 700, SL + 40)),
                       OB("piedras_hielo", 540, SL + 160, 1100, z=0.6), brillo(540, SL + 60, 260, "#ffe0a0", 0.4, 0.5, keys=[{"t": 0, "op": 0}, {"t": t * 0.4, "op": 1}, {"t": d, "op": 0}])],
             cam(1.0, 1.05, (540, 1300)), "corte", sfx=[(t * 0.4, "golpe", -12)])


@v.plano(81, "piedras de hielo redondeadas: los guijarros de cerca, con brillo")
def _(d):
    return P(NARANJA, [lago(), OB("piedras_hielo", 540, 1150, 1500, z=0.55, keys=[{"t": 0, "escala": 1.1}, {"t": d, "escala": 1.0}]),
                       senala(470, 1130, 0.2, min(1.6, d - 0.05), 130, CIAN), brillo(420, 1080, 80, "#ffffff", 0.8, 0.6, pulso=[0.3, 0.5])]
                       + lineas_vel(300, 1300, 2, "#ffc670cc") + lineas_vel(760, 1340, 4, "#ffc670cc"),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "HIELO", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(0.2, "brillo", -16)])


@v.plano(90, "después, el radar de Cassini: la nave barre Titán con un haz de radar")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("titan", 540, 1500, 1400, z=0.35, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 4}]),
                     OB("cassini", 0, 0, 380, z=0.55, keys=[{"t": 0, "x": 280, "y": 700, "rot": 160}, {"t": d, "x": 760, "y": 680, "rot": 170, "ease": "lineal"}])]
             + ondas(540, 1000, 0.1, d, 0.4, r1=300, color=LIMA, dur=0.7, z=0.5, grosor=6, ey=0.4),
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "RADAR", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.1, "senal", -16)])


@v.plano(96, "encontró el mayor de sus mares: el mar oscuro aparece desde arriba")
def _(d):
    return P(NARANJA, [BG("bg_titan_aire"), OB("mar_kraken", 540, 1000, 900, z=0.5, keys=aparece(0.05, 0.4) + [{"t": 0.45, "rot": 0}, {"t": d, "rot": 3}]),
                       senala(540, 1000, 0.4, d - 0.05, 420, CIAN)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "EL MAYOR MAR", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.05, "golpe", -14)])


@v.plano(101, "más de cuatrocientos mil km²: el mar se mide y la cifra corre")
def _(d):
    return P(NARANJA, [BG("bg_titan_aire"), OB("mar_kraken", 540, 1050, 900, z=0.5),
                       flecha([[90, 1540], [990, 1540]], 0.1, max(0.5, d * 0.5), ORO, 10, z=0.6), flecha([[990, 1540], [90, 1540]], 0.1, max(0.5, d * 0.5), ORO, 10, z=0.6)],
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 400000, max(0.7, d * 0.55), " KM²", contar_prefijo="+", tam=110, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "trazo", -18)])


@v.plano(107, "más grande que el mar Caspio: la silueta azul del Caspio cae al lado y se queda pequeña")
def _(d):
    t = min(0.6, d * 0.35)
    return P(NARANJA, [BG("bg_titan_aire"), OB("mar_kraken", 360, 1050, 640, z=0.5, keys=[{"t": 0, "x": 540, "escala": 1.4}, {"t": t, "x": 360, "escala": 1.0, "ease": "salida"}]),
                       OB("mar_caspio", 830, 1050, 260, z=0.55, keys=cae(t * 0.5, t + 0.3, 600, 1050)), flecha([[660, 1300], [760, 1300]], t + 0.3, t + 0.6, ORO, 10, z=0.6)],
             cam(1.0, 1.04, (560, 1050)), "corte", hud=[cap(t, d - 0.05, "> MAR CASPIO", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(t + 0.2, "golpe", -14)])


@v.plano(113, "¿y qué tiene de especial?: Titán y una interrogación que late")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea")] + titan_gira(540, 1100, 900, d, keys=[{"t": 0, "escala": 0.9}, {"t": d, "escala": 1.0}]),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿ESPECIAL?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(118, "aparte de la Tierra: la Tierra brilla sola un momento")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), brillo(540, 1080, 420, CIAN, 0.4, 0.4), OB("tierra_azul", 540, 1080, 700, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": 0}, {"t": d, "rot": 12}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "LA TIERRA", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "brillo", -18)])


@v.plano(122, "es el único lugar con líquido en la superficie: los demás mundos se tachan y Titán se queda brillando")
def _(d):
    els = [BG("bg_via_lactea")]
    pl = (("marte_globo", 240, 760), ("jupiter", 840, 760), ("neptuno", 240, 1360), ("urano", 840, 1360))
    for i, (n, x, y) in enumerate(pl):
        els.append(OB(n, x, y, 260, z=0.4, keys=aparece(0.0 + i * 0.08, 0.3) + [{"t": 0.6 + i * 0.12, "op": 1}, {"t": 0.8 + i * 0.12, "op": 0.35}]))
        els += tacha(x, y, 0.6 + i * 0.12, 90)
    els += titan_gira(540, 1060, 380, d, z=0.6, keys=aparece(0.2, 0.35))
    els.append(senala(540, 1060, 0.9, d - 0.05, 220, LIMA))
    return P(NEGRO, els, cam(1.0, 1.04, (540, 1060)), "corte", hud=[cap(0.3, d - 0.05, "ÚNICO", "#141414", "#5dff8ae6", 130, y=560)],
             sfx=[(0.6, "zap", -18), (0.85, "zap", -20), (1.0, "ding", -16)])


@v.plano(132, "un mundo con lluvia, ríos y mares: el lago bajo la lluvia, con la nube encima")
def _(d):
    return P(NARANJA, [lago(), OB("nube_metano", 540, 420, 1200, z=0.4, keys=[{"t": 0, "x": 600}, {"t": d, "x": 480}])] + llueve(d, 0.7, 900, 0.8)
             + ondas_lago(300, 1280, 0.1, d, 0.5) + ondas_lago(760, 1360, 0.3, d, 0.55),
             cam(1.08, 1.0, (540, 1050)), "corte", sfx=[(0.05, "rumor", -18, {"dur": d})])


@v.plano(139, "pero de metano: la gota gigante, de cerca, temblando")
def _(d):
    return P(NARANJA, [lago(), OB("gota_metano", 540, 1050, 520, z=0.55, keys=late(0.05, 2, 0.08, 0.35)), brillo(540, 1080, 280, "#ffb060", 0.5, 0.5)] + llueve(d, op=0.5),
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "METANO", "#141414", "#ffb060e6", 130, y=560)], sfx=[(0.05, "golpe", -16)])


@v.plano(142, "¿te bañarías?: un flotador sube y baja en el lago de metano mientras llueve (bucle)")
def _(d):
    return P(NARANJA, [lago(), OB("flotador", 540, 1300, 620, z=0.55, keys=flota(d, 14, 1300, 1.1) + [{"t": 0, "rot": -4}, {"t": d, "rot": 4}])]
             + ondas_lago(540, 1320, 0.2, d, 0.7) + llueve(d, op=0.8),
             cam(1.0, 1.1, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¿TE BAÑARÍAS?", "#141414", "#ff3df2e6", 104, y=600)], sfx=[(0.1, "agua", -16), (0.1, "rumor", -22, {"dur": d})])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1050), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(71, "micro: dos horas")(micro(NARANJA, lambda d: [lago(), OB("huygens_paracaidas", 540, 900, 700, z=0.55, keys=[{"t": 0, "rot": 5}, {"t": d, "rot": -3}])], "2 HORAS", foco=(540, 900)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=1)
v.construir("2026-12-09-banco-j-01-lluvia-metano-titan", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1219, "db": -13},
            claves=["llueve", "metano", "Titán", "luna", "Saturno", "frío", "ochenta", "cero", "gas", "líquido", "agua", "nubes", "lluvia", "ríos",
                    "lagos", "mares", "cinco", "Huygens", "Cassini", "paracaídas", "dos", "horas", "cauces", "hielo", "redondeadas", "radar",
                    "cuatrocientos", "Caspio", "especial", "único", "superficie", "bañarías"],
            ep_extra={"sfx_bajo_voz": True})
