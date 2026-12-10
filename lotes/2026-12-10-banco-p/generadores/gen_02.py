"""02 · Por qué pica el agua con gas (no son las burbujas: el CO₂ se vuelve ácido en la lengua) — método denso, estilo del vídeo largo.
Lote 2026-12-10-banco-p. Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210p as C  # noqa: E402
from comun_1210p import *  # noqa: E402,F401,F403
import ilus_1210p  # noqa: E402

SVG = ilus_1210p.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
AZUL = ["#0e2a4a", "#040a18"]
ROSA = ["#3a0e1e", "#12040a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


def amb(fondo=AZUL):
    return [polvo("#dff6ff", 30, (0, 300, 1080, 1700), 6), brillo(540, 800, 520, "#4ab0ff" if fondo is AZUL else "#ff6a8a", 0.3, 0.06)]


def vaso(x, y, ancho, d, fps=9.0, keys=None, z=0.5):
    """El vaso de agua con gas: los tres fotogramas alternan en seco y las burbujas suben."""
    return flip(["vaso_gas_a", "vaso_gas_b", "vaso_gas_c"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


def burbujas(x0, x1, y0, y1, d, n=8, z=0.6, sem=1, tam=(50, 130)):
    """Burbujas sueltas que suben y se encogen."""
    import random
    r = random.Random(sem)
    out = []
    for i in range(n):
        x = r.uniform(x0, x1)
        t0 = r.uniform(0, d * 0.3)
        a = r.uniform(*tam)
        out.append(OB("burbuja", x, y0, a, z=z, keys=[{"t": 0, "y": y0, "op": 0}, {"t": t0, "y": y0, "op": 0.9}, {"t": d, "y": y1 + r.uniform(-100, 100), "x": x + r.uniform(-60, 60), "op": 0.7, "ease": "suave"}]))
    return out


def chispazos(pts, t0, d, z=0.7, ancho=160):
    """Rayos de dolor que se encienden uno tras otro."""
    out = []
    for i, (x, y) in enumerate(pts):
        ti = t0 + i * 0.12
        out.append(OB("chispa", x, y, ancho, z=z, keys=[{"t": 0, "op": 0, "escala": 0.4}, {"t": ti, "op": 0, "escala": 0.4}, {"t": ti + 0.12, "op": 1, "escala": 1.0, "ease": "golpe"}]
                      + late(ti + 0.15, 2, 0.12, 0.25)))
    return out


@v.plano(0, "gancho: el vaso de agua con gas enorme, las burbujas suben a chorro y saltan rayos de dolor")
def _(d):
    els = vaso(540, 1050, 760, d, keys=arranque(540, 1050, d, "abajo", 280, 30)) + burbujas(300, 780, 700, 300, d, 6)
    els += chispazos([(250, 700), (840, 620), (300, 1250), (820, 1300)], 0.35, d)
    return P(AZUL, els + amb(), cam(1.1, 1.05, (540, 950)), vineta=0.45,
             sfx=[(0.0, "whoosh", -14), (0.05, "burbuja", -12), (0.2, "burbuja", -14), (0.4, "zap", -14), (0.6, "zap", -16)], energia=0.8)


@v.plano(5, "y no por las burbujas: una burbuja enorme y una cruz roja encima")
def _(d):
    return P(AZUL, [OB("burbuja", 540, 1050, 620, z=0.5, keys=aparece(0.0, 0.3) + flota(d, 12, 1050, 1.0))] + tacha(540, 1050, 0.35, 260) + amb(),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "NO SON LAS BURBUJAS", "#ffffff", "#ff3d3de6", 86, y=600)], sfx=[(0.1, "burbuja", -14), (0.35, "zap", -16)])


@v.plano(10, "al beberla: el vaso se inclina sobre la lengua")
def _(d):
    return P(ROSA, [OB("lengua", 540, 1350, 760, z=0.4)] + vaso(560, 800, 420, d, keys=[{"t": 0, "rot": 0, "x": 640}, {"t": min(0.6, d * 0.6), "rot": -35, "x": 560, "ease": "suave"}])
             + burbujas(380, 700, 1100, 900, d, 5, 0.6, 3) + amb(ROSA),
             cam(1.0, 1.05, (540, 1100)), "corte", sfx=[(0.1, "agua", -16)])


@v.plano(12, "el dióxido de carbono: la molécula O=C=O gira grande")
def _(d):
    return P(AZUL, [OB("mol_co2", 540, 1050, 860, z=0.5, keys=[{"t": 0, "escala": 0.6, "rot": -20}, {"t": 0.3, "escala": 1.0, "rot": 0, "ease": "elastico"}, {"t": d, "rot": 25}]),
                    brillo(540, 1050, 300, CIAN, 0.4, 0.4, pulso=[0.3, 0.8])] + amb(),
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "CO2", "#141414", "#2ff3ffe6", 130, y=600)],
             sfx=[(0.1, "pop", -16)])


@v.plano(16, "llega a tu lengua: las moléculas de CO2 llueven sobre la lengua")
def _(d):
    els = [OB("lengua", 540, 1250, 860, z=0.4, keys=[{"t": 0, "escala": 1.04}, {"t": d, "escala": 1.0}])]
    for i, (x, y) in enumerate(((300, 1100), (560, 1000), (780, 1150), (420, 1350), (680, 1400))):
        ti = 0.05 + i * 0.1
        els.append(OB("mol_co2", x, y, 220, z=0.6, keys=[{"t": 0, "op": 0, "y": y - 600, "rot": 30}, {"t": ti, "op": 1, "y": y - 600}, {"t": ti + 0.45, "y": y, "rot": 0, "ease": "entrada"}]))
    return P(ROSA, els + amb(ROSA), cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[cap(0.05, d - 0.05, "TU LENGUA", "#141414", "#ff8aa8e6", 120, y=600)], sfx=[(0.3, "pop", -18), (0.5, "pop", -18)])


@v.plano(20, "ahí, una enzima: la proteína verde aparece y palpita")
def _(d):
    return P(AZUL, [OB("enzima", 540, 1080, 860, z=0.5, keys=aparece(0.0, 0.35) + late(0.4, 2, 0.06, 0.35)),
                    brillo(560, 900, 160, CIAN, 0.5, 0.6, pulso=[0.3, 0.9])] + amb(),
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "UNA ENZIMA", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.15, "brillo", -16)])


@v.plano(23, "la anhidrasa carbónica: la enzima de cerca, con su hueco activo brillando")
def _(d):
    return P(AZUL, [OB("enzima", 540, 1250, 1500, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}]), senala(565, 925, 0.15, d - 0.05, 120, CIAN)] + amb(),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.05, d - 0.05, "ANHIDRASA CARBÓNICA", "#141414", "#5dff8ae6", 84, y=600)], sfx=[(0.15, "ding", -18)])


@v.plano(26, "lo convierte en ácido carbónico: el CO2 y el agua entran en el hueco y sale el ácido")
def _(d):
    t = max(0.45, d * 0.4)
    return P(AZUL, [OB("enzima", 540, 1250, 860, z=0.5, keys=late(t, 1, 0.08, 0.3)),
                    OB("mol_co2", 540, 1000, 300, z=0.6, keys=[{"t": 0, "x": 160, "y": 700}, {"t": t, "x": 540, "y": 1060, "op": 1, "escala": 0.6, "ease": "entrada"}, {"t": t + 0.02, "op": 0}]),
                    OB("mol_agua", 540, 1000, 220, z=0.6, keys=[{"t": 0, "x": 920, "y": 720}, {"t": t, "x": 560, "y": 1060, "op": 1, "escala": 0.6, "ease": "entrada"}, {"t": t + 0.02, "op": 0}]),
                    OB("mol_h2co3", 540, 800, 420, z=0.65, keys=[{"t": 0, "op": 0, "y": 1060, "escala": 0.3}, {"t": t, "op": 0, "y": 1060, "escala": 0.3},
                                                                  {"t": t + 0.35, "op": 1, "y": 820, "escala": 1.0, "ease": "elastico"}]),
                    brillo(540, 820, 260, ORO, 0.5, 0.55, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.2, "op": 1}])] + amb(),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(t, d - 0.05, "ÁCIDO CARBÓNICO", "#141414", "#ffd23fe6", 100, y=600)],
             sfx=[(t, "pop", -14), (t + 0.1, "brillo", -18)])


@v.plano(31, "y ese ácido activa las células que notan lo agrio: caen protones en el botón gustativo y se encienden en lima")
def _(d):
    t = max(0.5, d * 0.45)
    els = [OB("boton_gustativo", 540, 1100, 1100, z=0.4), OB("boton_gustativo_on", 540, 1100, 1100, z=0.41, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.15, "op": 1}])]
    for i, x in enumerate((420, 540, 660)):
        ti = 0.05 + i * 0.15
        els.append(OB("proton", x, 560, 120, z=0.6, keys=[{"t": 0, "op": 0, "y": 300}, {"t": ti, "op": 1, "y": 300}, {"t": t, "y": 600, "x": 540, "op": 0.9, "ease": "entrada"}, {"t": t + 0.1, "op": 0}]))
    els.append(brillo(540, 1050, 300, LIMA, 0.5, 0.5, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.2, "op": 1}]))
    return P(ROSA, els + amb(ROSA), cam(1.0, 1.06, (540, 1000)), "corte",
             hud=[cap(t, d - 0.05, "LO AGRIO", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "pop", -18), (t, "zap", -16)])


@v.plano(41, "y los nervios del dolor: rayos bajan por los nervios del botón")
def _(d):
    return P(ROSA, [OB("boton_gustativo_on", 540, 900, 1500, z=0.4)] + chispazos([(400, 1350), (640, 1420), (520, 1600)], 0.05, d, ancho=150) + amb(ROSA),
             cam(1.0, 1.06, (540, 1300)), "corte", hud=[cap(0.05, d - 0.05, "DOLOR", "#ffffff", "#ff3d3de6", 130, y=600)], sfx=[(0.05, "zap", -14), (0.2, "zap", -16)])


@v.plano(46, "ese cosquilleo es un dolor suave: las papilas de cerca, con chispitas")
def _(d):
    return P(ROSA, [OB("papilas", 540, 1100, 1300, z=0.4, keys=[{"t": 0, "escala": 1.05}, {"t": d, "escala": 1.0}])]
             + chispazos([(260, 950), (760, 1000), (480, 1250), (880, 1300), (180, 1350)], 0.1, d, ancho=110) + amb(ROSA),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "UN DOLOR SUAVE", "#141414", "#ffd23fe6", 104, y=600)], sfx=[(0.15, "zap", -20), (0.4, "zap", -20)])


@v.plano(52, "en dos mil nueve, un estudio en la revista Science: la revista gira y cae")
def _(d):
    return P(AZUL, [BG("bg_lab"), OB("revista", 540, 1100, 620, z=0.5, keys=[{"t": 0, "rot": -30, "escala": 0.4, "y": 900}, {"t": 0.4, "rot": -4, "escala": 1.0, "y": 1100, "ease": "elastico"}, {"t": d, "rot": 2}])],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2009, max(0.5, d * 0.4), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600), contexto(0.3, d - 0.05, "REVISTA SCIENCE")],
             sfx=[(0.1, "whoosh", -16), (0.4, "golpe", -18)])


@v.plano(62, "lo vio en ratones: un ratón de laboratorio cruza la mesa")
def _(d):
    s = C.SUELO["bg_lab"]
    return P(AZUL, [BG("bg_lab"), PZ("raton", 540, s, 330, z=0.5, keys=[{"t": 0, "x": 900}, {"t": d, "x": 420, "ease": "suave"}] + [{"t": 0, "ex": -1}])],
             cam(1.0, 1.06, (540, 1300)), "corte", hud=[cap(0.1, d - 0.05, "RATONES", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(66, "sin esas células, casi no notaban el gas: el botón apagado y tachado, el ratón sin reacción")
def _(d):
    return P(ROSA, [OB("boton_gustativo", 540, 1050, 900, z=0.4)] + tacha(540, 1050, 0.2, 280) + [OB("raton", 820, 1480, 300, z=0.6, keys=flota(d, 4, 1480, 1.2))] + amb(ROSA),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "CASI NADA", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.2, "zap", -18)])


@v.plano(74, "¿y las burbujas?: burbujas grandes que suben")
def _(d):
    return P(AZUL, burbujas(150, 930, 1500, 500, d, 10, 0.5, 9, tam=(140, 300)) + amb(), cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[cap(0.1, d - 0.05, "¿BURBUJAS?", "#ffffff", "#ff3df2e6", 120, y=600)], sfx=[(0.05, "burbuja", -14), (0.2, "burbuja", -16), (0.4, "burbuja", -16)])


@v.plano(77, "en dos mil trece, unos voluntarios: seis voluntarios se encienden")
def _(d):
    return P(AZUL, [BG("bg_lab")] + gente(6, 6, 0.1, y=1200, ancho=190), cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2013, max(0.5, d * 0.4), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600), contexto(0.4, d - 0.05, "VOLUNTARIOS")],
             sfx=[(0.1, "pop", -20), (0.3, "pop", -20)])


@v.plano(84, "bebieron agua con gas en una cámara a presión: la cámara de acero, las escotillas brillan")
def _(d):
    return P(AZUL, [BG("bg_lab"), OB("camara_presion", 540, 1250, 1050, z=0.5, keys=aparece(0.0, 0.3)),
                    brillo(430, 1210, 110, ORO, 0.5, 0.6, pulso=[0.3, 0.8]), brillo(650, 1210, 110, ORO, 0.5, 0.6, pulso=[0.3, 0.8])],
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "CÁMARA A PRESIÓN", "#141414", "#ffd23fe6", 96, y=600)], sfx=[(0.15, "golpe", -18), (0.4, "rumor", -22)])


@v.plano(92, "donde no se forman burbujas: dentro, un vaso quieto y la burbuja tachada")
def _(d):
    return P(AZUL, [OB("vaso_frente", 420, 1100, 420, z=0.5), OB("burbuja", 800, 950, 240, z=0.55, keys=aparece(0.0, 0.3))] + tacha(800, 950, 0.3, 120) + amb(),
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.0, d - 0.03, "SIN BURBUJAS", "#ffffff", "#ff3d3de6", 110, y=600)], sfx=[(0.3, "zap", -18)])


@v.plano(97, "les picaba igual: el voluntario y los rayos de dolor")
def _(d):
    s = C.SUELO["bg_lab"]
    return P(AZUL, [BG("bg_lab"), PZ("voluntario_1", 540, s, 900, z=0.5, keys=vibra(0.05, min(d, 0.8), 540, 6))] + chispazos([(330, 700), (750, 720), (300, 1000)], 0.05, d, ancho=150),
             cam(1.0, 1.08, (540, 900)), "corte", hud=[cap(0.05, d - 0.05, "¡PICABA IGUAL!", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.05, "zap", -14), (0.2, "zap", -16)])


@v.plano(100, "las burbujas solo lo refuerzan: el vaso burbujea y los rayos crecen")
def _(d):
    els = vaso(420, 1100, 520, d) + [OB("chispa", 800, 1000, 220, z=0.6, keys=[{"t": 0, "escala": 0.6}, {"t": d * 0.7, "escala": 1.3, "ease": "elastico"}]),
                                     flecha([[800, 1350], [800, 1150]], 0.2, 0.5, LIMA, 12, z=0.7)]
    return P(AZUL, els + burbujas(260, 580, 1400, 800, d, 6, 0.6, 5) + amb(), cam(1.0, 1.05, (560, 1100)), "corte",
             hud=[cap(0.15, d - 0.05, "LO REFUERZAN", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.2, "subida", -20), (0.6, "zap", -18)])


@v.plano(105, "y hay otra pista: la montaña nevada de noche")
def _(d):
    return P(AZUL, [BG("bg_cumbre_noche"), OB("everest", 540, 1150, 900, z=0.4, keys=[{"t": 0, "y": 1200}, {"t": d, "y": 1140}])] + amb(),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "OTRA PISTA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "ding", -18)])


@v.plano(109, "algunos montañeros: el montañero en la nieve con su botella")
def _(d):
    s = C.SUELO["bg_alpes_nieve"]
    return P(AZUL, [BG("bg_alpes_nieve"), PZ("montanero", 540, s, 900, z=0.5, keys=[{"t": 0, "x": 500}, {"t": d, "x": 580}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "MONTAÑEROS", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "roce", -18)])


@v.plano(113, "toman una pastilla contra el mal de altura: la pastilla cae grande")
def _(d):
    return P(AZUL, [BG("bg_alpes_nieve"), OB("pastilla", 540, 1050, 620, z=0.5, keys=cae(0.0, 0.4, 500, 1050) + [{"t": 0.6, "rot": 0}, {"t": d, "rot": 8}])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "PASTILLA", "#141414", "#ffd23fe6", 120, y=600), contexto(0.2, d - 0.05, "MAL DE ALTURA")],
             sfx=[(0.4, "golpe", -16)])


@v.plano(119, "que frena esa misma enzima: la pastilla tapa el hueco de la enzima")
def _(d):
    return P(AZUL, [OB("enzima", 540, 1150, 900, z=0.5), OB("pastilla", 560, 900, 260, z=0.6, keys=[{"t": 0, "y": 500, "rot": -40}, {"t": 0.35, "y": 930, "rot": 0, "ease": "rebote"}])]
             + tacha(560, 1150, 0.45, 200) + amb(),
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "LA FRENA", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.35, "golpe", -16), (0.45, "zap", -18)])


@v.plano(124, "¿y qué les pasa?: el montañero mira su botella, sorprendido")
def _(d):
    s = C.SUELO["bg_alpes_nieve"]
    return P(AZUL, [BG("bg_alpes_nieve"), PZ("montanero", 540, s + 500, 1700, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}])],
             cam(1.0, 1.06, (540, 900)), "corte", hud=[cap(0.1, d - 0.05, "¿Y QUÉ PASA?", "#ffffff", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(128, "las bebidas con gas les saben sin gas: el vaso burbujea pero el rayo se apaga y se tacha")
def _(d):
    els = vaso(540, 1100, 560, d) + [OB("chispa", 840, 900, 200, z=0.6, keys=[{"t": 0, "op": 1}, {"t": d * 0.5, "op": 0.3}])] + tacha(840, 900, 0.3, 120)
    return P(AZUL, els + amb(), cam(1.0, 1.05, (600, 1050)), "corte",
             hud=[cap(0.15, d - 0.05, "¡SABE SIN GAS!", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "burbuja", -18), (0.3, "zap", -20)])


@v.plano(137, "¿tú la prefieres con gas o sin gas? (bucle): el vaso enorme otra vez, burbujas y rayos")
def _(d):
    els = vaso(540, 1050, 760, d, keys=[{"t": 0, "rot": -3, "escala": 0.97}, {"t": d, "rot": 3, "escala": 1.02}]) + burbujas(300, 780, 700, 300, d, 6, 0.6, 11)
    els += chispazos([(250, 700), (840, 620)], 0.3, d)
    return P(AZUL, els + amb(), cam(1.1, 1.15, (540, 950)), "corte", hud=[cap(0.2, d - 0.05, "¿CON O SIN?", "#141414", "#2ff3ffe6", 120, y=600)],
             sfx=[(0.2, "burbuja", -16), (0.4, "zap", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(45, "micro: un rayo de dolor, de cerca")(micro(ROSA, lambda d: [OB("chispa", 540, 1050, 420, z=0.5, keys=late(0.0, 2, 0.12, 0.2))], None, sfx="zap"))
v.plano(96, "micro: la burbuja tachada, de cerca")(micro(AZUL, lambda d: [OB("burbuja", 540, 1050, 520, z=0.5)] + tacha(540, 1050, 0.0, 220), None, sfx="tic"))
v.plano(118, "micro: la pastilla, de cerca")(micro(AZUL, lambda d: [OB("pastilla", 540, 1050, 760, z=0.5, keys=[{"t": 0, "rot": -10}, {"t": d, "rot": 0}])], None, sfx="tic"))

golpes(v, n=5, deja=1.4, maximo=0.7)
partir(v, n=1)
v.construir("2026-12-10-banco-p-02-agua-con-gas", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1252, "db": -13},
            claves=["gas", "duele", "burbujas", "dióxido", "carbono", "lengua", "enzima", "anhidrasa", "ácido", "carbónico", "agrio", "nervios",
                    "dolor", "cosquilleo", "nueve", "Science", "ratones", "trece", "voluntarios", "cámara", "presión", "igual", "refuerzan",
                    "pista", "montañeros", "pastilla", "altura", "frena", "saben"],
            ep_extra={"sfx_bajo_voz": True})
