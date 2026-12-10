"""03 · El óxido la protege (la Estatua de la Libertad era color cobre) — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-g.
EXPERIMENTO del lote: gancho de paradoja («El óxido la protege.»).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210g as C  # noqa: E402
from comun_1210g import *  # noqa: E402,F401,F403
import ilus_1210g  # noqa: E402

SVG = ilus_1210g.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
CIELO = ["#4a92d8", "#1a3a5a"]
LLUVIA = ["#4a5a6a", "#1a2430"]
MAR = ["#4a5a6a", "#14263a"]
OSCURO = ["#1a1410", "#0a0806"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
COBRE, VERDE = "#c8703ae6", "#3a8a6ae6"
SPU = C.SUELO["bg_puerto"]


def tonos(x, y, ancho, sec, z=0.5, keys=None, pieza="estatua"):
    """La estatua (o su cara) que cambia de color: `sec` = [(t, tono), ...]; cada cambio funde en 0,3 s."""
    out = []
    for tono in ("cobre", "oscura", "verde"):
        ks = [{"t": 0, "op": 1.0 if sec[0][1] == tono else 0.0}]
        for t, tt in sec[1:]:
            ks += [{"t": t, "op": ks[-1]["op"]}, {"t": t + 0.3, "op": 1.0 if tt == tono else 0.0, "ease": "suave"}]
        out.append(OB(f"{pieza}_{tono}", x, y, ancho, z=z + (0.002 if tono == "verde" else 0.0), keys=list(keys or []) + ks))
    return out


def libertad(x, suelo, wp, sec, z=0.45, keys=None):
    """Pedestal + estatua posados en `suelo` (ancho del pedestal `wp`)."""
    hp = wp * 900 / 800
    yp = suelo - 0.978 * hp + hp / 2
    top = yp - hp / 2 + 0.022 * hp
    ws = wp * 0.87
    hs = ws * 1600 / 700
    ys = top - 0.9875 * hs + hs / 2
    return [OB("pedestal", x, yp, wp, z=z, keys=list(keys or []))] + tonos(x - 15 / 700 * ws, ys, ws, sec, z + 0.01, keys)


def caen(pieza, n, d, x0=80, x1=1000, y1=1300, ancho=90, sem=1, z=0.6):
    import random
    r = random.Random(sem)
    out = []
    for k in range(n):
        x, t0 = r.uniform(x0, x1), r.uniform(0, max(0.2, d - 0.5))
        out.append(OB(pieza, x, y1, ancho, z=z, keys=[{"t": 0, "op": 0, "y": 650}, {"t": t0, "op": 1, "y": 650, "x": x}, {"t": t0 + 0.6, "y": y1, "x": x - 60, "ease": "entrada"},
                                                      {"t": t0 + 0.62, "op": 0}]))
    return out


@v.plano(0, "gancho: la estatua enorme sube color cobre y se vuelve verde mientras un escudo de luz la envuelve")
def _(d):
    t = min(0.5, d * 0.3)
    return P(CIELO, [BG("bg_puerto")] + tonos(540, 1230, 640, [(0, "cobre"), (t, "verde")], 0.5, keys=arranque(540, 1230, d, "abajo", 280, 30))
             + [onda(540, 1080, t, 520, LIMA, 0.8, 0.6, 10, 1.6), onda(540, 1080, t + 0.4, 520, LIMA, 0.8, 0.6, 8, 1.6),
                brillo(540, 1000, 420, "#8affc8", 0.4, 0.4, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}])],
             cam(1.15, 1.0, (540, 1000)), vineta=0.4, sfx=[(0.0, "whoosh", -14), (t, "brillo", -12), (t + 0.1, "impacto", -16)])


@v.plano(4, "esta estatua era color cobre: la cara de cobre reluce y un reflejo la recorre")
def _(d):
    return P(CIELO, [BG("bg_puerto"), OB("cara_cobre", 540, 1080, 1000, z=0.5, keys=[{"t": 0, "escala": 1.0, "rot": -2}, {"t": d, "escala": 1.05, "rot": 1}]),
                     brillo(540, 1000, 200, "#ffffff", 0.7, 0.6, keys=[{"t": 0, "x": 200, "op": 0}, {"t": 0.15, "op": 1}, {"t": min(0.9, d), "x": 900, "op": 0, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "COLOR COBRE", "#ffffff", COBRE, 120, y=600)],
             sfx=[(0.15, "brillo", -16)])


@v.plano(9, "la Estatua de la Libertad no siempre fue verde: la estatua verde de hoy, sobre su pedestal en el puerto")
def _(d):
    return P(CIELO, [BG("bg_puerto")] + libertad(540, SPU, 460, [(0, "verde")], keys=[{"t": 0, "escala": 0.97}, {"t": d, "escala": 1.0}]),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "¿SIEMPRE VERDE?", "#ffffff", VERDE, 100, y=600)],
             sfx=[(0.1, "whoosh", -18)])


@v.plano(18, "en 1886, cuando se inauguró: la estatua nueva, de cobre, con destellos de fiesta en el cielo")
def _(d):
    els = [BG("bg_puerto")] + libertad(540, SPU, 460, [(0, "cobre")])
    for k, (x, y) in enumerate(((220, 520), (860, 640), (320, 820), (800, 420))):
        t0 = 0.1 + k * 0.25
        els.append(onda(x, y, t0, 110, r"#ffd23f" if k % 2 else MAG, 0.7, 0.3, 6))
    return P(CIELO, els, cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 1800, 1886, max(0.6, d * 0.55), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.15, "pop", -20), (0.4, "pop", -22), (0.65, "pop", -20)])


@v.plano(26, "se inauguró en Nueva York: el puerto con la orilla de la ciudad y la estatua de cobre al fondo")
def _(d):
    return P(CIELO, [OB("bg_puerto", 540, 960, 1300, z=0.05, keys=[{"t": 0, "x": 600}, {"t": d, "x": 480, "ease": "lineal"}])]
             + libertad(820, SPU + 40, 300, [(0, "cobre")], keys=[{"t": 0, "x": 860}, {"t": d, "x": 800, "ease": "lineal"}]),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "NUEVA YORK", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.1, "ola", -22)])


@v.plano(30, "brillaba como una moneda nueva: una moneda de cobre gira y destella")
def _(d):
    return P(OSCURO, [BG("bg_puerto"), OB("moneda_cobre", 540, 1150, 620, z=0.5, keys=[{"t": 0, "ex": 1.0}, {"t": 0.25, "ex": 0.1}, {"t": 0.5, "ex": 1.0}, {"t": 0.75, "ex": 0.1},
                                                                                       {"t": 1.0, "ex": 1.0}, {"t": d, "rot": 8}]),
                      brillo(460, 1040, 90, "#ffffff", 0.9, 0.6, pulso=[0.4, 0.5])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "MONEDA NUEVA", "#141414", "#ffd23fe6", 110, y=600)],
             sfx=[(0.2, "ding", -18)])


@v.plano(35, "su piel es de cobre: el corte de la chapa, de cobre limpio")
def _(d):
    return P(OSCURO, [brillo(540, 1100, 700, "#c8703a", 0.25, 0.05), OB("chapa_0", 540, 1150, 1400, z=0.5, keys=[{"t": 0, "escala": 1.1}, {"t": d, "escala": 1.0}]),
                      flecha([[300, 900], [420, 1040]], 0.2, 0.5, ORO, 8, z=0.6)],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "COBRE", "#ffffff", COBRE, 130, y=600)],
             sfx=[(0.15, "golpe", -20)])


@v.plano(40, "tan fina como dos monedas juntas: dos monedas caen una sobre otra y se ve su canto")
def _(d):
    return P(OSCURO, [BG("bg_puerto"), OB("monedas_canto", 540, 1150, 900, z=0.5, keys=cae(0.1, 0.55, 600, 1150) + [{"t": 0, "op": 0}, {"t": 0.1, "op": 1}]),
                      flecha([[900, 1080], [900, 1230]], 0.5, 0.8, CIAN, 8, z=0.6), flecha([[900, 1230], [900, 1080]], 0.5, 0.8, CIAN, 8, z=0.6)],
             cam(1.0, 1.06, (600, 1150)), "corte", hud=[cap(0.3, d - 0.05, "2 MONEDAS", "#141414", "#2ff3ffe6", 120, y=600)],
             sfx=[(0.35, "golpe", -16)])


@v.plano(46, "había llegado desde Francia en barco: un velero cruza el Atlántico")
def _(d):
    s = C.SUELO["bg_mar_abierto"]
    return P(MAR, [BG("bg_mar_abierto"), PZ("bergantin", 540, s + 260, 860, z=0.5, pie=120,
                                               keys=[{"t": 0, "x": 380, "rot": -2}, {"t": d * 0.5, "rot": 2, "ease": "suave"}, {"t": d, "x": 620, "rot": -1, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "DESDE FRANCIA", "#141414", "#ffd23fe6", 104, y=600)],
             sfx=[(0.1, "ola", -18)])


@v.plano(52, "en trescientas cincuenta piezas: las cajas caen apiladas en el muelle")
def _(d):
    return P(CIELO, [BG("bg_puerto"), OB("cajas", 540, 1420, 860, z=0.5, keys=cae(0.05, 0.5, 900, 1420))],
             cam(1.0, 1.05, (540, 1300)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 350, max(0.5, d * 0.5), "", tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.3, "golpe", -14)])


@v.plano(56, "pero el aire del puerto: moléculas de oxígeno vuelan hacia la estatua de cobre")
def _(d):
    els = [BG("bg_puerto")] + libertad(700, SPU, 400, [(0, "cobre")])
    for k in range(4):
        t0 = 0.05 + k * 0.2
        els.append(OB("mol_o2", 100, 800 + k * 120, 160, z=0.6, keys=[{"t": 0, "op": 0}, {"t": t0, "op": 1, "x": 60}, {"t": t0 + 0.9, "x": 620, "y": 760 + k * 100, "op": 0.2, "ease": "suave"}]))
    return P(CIELO, els, cam(1.0, 1.04, (600, 1100)), "corte", hud=[cap(0.15, d - 0.05, "AIRE", "#141414", "#5dff8ae6", 130, y=600)],
             sfx=[(0.1, "whoosh", -20)])


@v.plano(61, "la lluvia y la sal del mar: llueve sobre la estatua y saltan cristales de sal")
def _(d):
    return P(LLUVIA, [BG("bg_puerto_lluvia")] + libertad(540, SPU, 460, [(0, "cobre")]) + caen("gota", 14, d, sem=2, ancho=50)
             + [OB("sal", 150 + k * 60, 1500, 100, z=0.6, keys=[{"t": 0, "op": 0}, {"t": 0.6 + k * 0.15, "op": 1, "x": 100 + k * 40, "y": 1650},
                                                                 {"t": 1.2 + k * 0.15, "x": 420 + k * 20, "y": 1150 + k * 40, "rot": 180, "ease": "salida"}]) for k in range(5)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "LLUVIA", "#ffffff", "#2a62d8e6", 130, y=600)],
             sfx=[(0.1, "agua", -18)])


@v.plano(68, "empezaron a atacarla: en el corte de la chapa, gotas y moléculas golpean el cobre")
def _(d):
    return P(OSCURO, [brillo(540, 1100, 700, "#4a6a8a", 0.3, 0.05), OB("chapa_0", 540, 1250, 1400, z=0.5)] + caen("gota", 8, d, 150, 950, 1170, 60, 5)
             + caen("mol_o2", 4, d, 150, 950, 1170, 110, 6),
             cam(1.0, 1.05, (540, 1200), temblor=2), "corte", hud=[cap(0.15, d - 0.05, "LA ATACAN", "#ffffff", "#ff3d3de6", 120, y=600)],
             sfx=[(0.2, "tic", -18), (0.5, "tic", -20)])


@v.plano(71, "primero se oscureció: la estatua pasa de cobre brillante a marrón oscuro")
def _(d):
    t = min(0.35, d * 0.3)
    return P(LLUVIA, [BG("bg_puerto_lluvia")] + tonos(540, 1150, 620, [(0, "cobre"), (t, "oscura")], 0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}]),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "SE OSCURECIÓ", "#ffffff", "#4a2e1ee6", 110, y=600)],
             sfx=[(t, "subida", -20)])


@v.plano(74, "luego, poco a poco, se fue volviendo verde: el marrón se cubre de verde despacio")
def _(d):
    t = max(0.6, d * 0.45)
    return P(CIELO, [BG("bg_puerto")] + tonos(540, 1150, 620, [(0, "oscura"), (0.3, "oscura"), (t, "verde")], 0.5, keys=[{"t": 0, "escala": 1.0, "rot": 0}, {"t": d, "escala": 1.03, "rot": 1}]),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "POCO A POCO", "#ffffff", VERDE, 110, y=600)],
             sfx=[(t, "brillo", -18)])


@v.plano(82, "en unos veinte o treinta años ya era verde del todo: los años corren junto a la estatua verde")
def _(d):
    return P(CIELO, [BG("bg_puerto")] + libertad(540, SPU, 460, [(0, "oscura"), (0.2, "verde")])
             + [flecha([[160, 1750], [540, 1800], [920, 1750]], 0.1, max(0.5, d * 0.6), LIMA, 8, z=0.6)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "20–30 AÑOS", "#141414", "#5dff8ae6", 120, y=600)],
             sfx=[(0.1, "tictac", -22, {"dur": 1.0})])


@v.plano(93, "¿y por qué nadie la limpió?: la cara verde de cerca, seria")
def _(d):
    return P(CIELO, [BG("bg_puerto"), OB("cara_verde", 540, 1080, 1000, z=0.5, keys=[{"t": 0, "escala": 1.04, "rot": 2}, {"t": d, "escala": 1.0, "rot": -1}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¿POR QUÉ?", "#ffffff", "#ff3df2e6", 120, y=600)],
             sfx=[(0.1, "pop", -18)])


@v.plano(99, "porque esa capa verde, la pátina: en el corte, la capa verde crece sobre el cobre")
def _(d):
    t = min(0.5, d * 0.4)
    return P(OSCURO, [brillo(540, 1100, 700, "#3a8a6a", 0.3, 0.05), OB("chapa_0", 540, 1250, 1400, z=0.5), OB("chapa_2", 540, 1250, 1400, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1, "ease": "suave"}]),
                      flecha([[250, 900], [330, 1060]], t, t + 0.3, LIMA, 8, z=0.6)],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.2, d - 0.05, "PÁTINA", "#ffffff", VERDE, 130, y=600)],
             sfx=[(t, "brillo", -18)])


@v.plano(105, "sella el cobre y lo protege del desgaste: las gotas rebotan en la capa verde, que brilla como un escudo")
def _(d):
    els = [brillo(540, 1100, 700, "#3a8a6a", 0.3, 0.05), OB("chapa_2", 540, 1250, 1400, z=0.5), brillo(540, 1130, 520, "#8affc8", 0.4, 0.45, pulso=[0.15, 0.6])]
    for k, x in enumerate((220, 420, 640, 860)):
        t0 = 0.05 + k * 0.18
        els.append(OB("gota", x, 1100, 60, z=0.6, keys=[{"t": 0, "op": 0, "y": 650}, {"t": t0, "op": 1, "y": 650}, {"t": t0 + 0.4, "y": 1100, "ease": "entrada"},
                                                       {"t": t0 + 0.7, "y": 900, "x": x + 80, "op": 0, "ease": "salida"}]))
    return P(LLUVIA, els, cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.2, d - 0.05, "LA PROTEGE", "#141414", "#5dff8ae6", 120, y=600)],
             sfx=[(0.3, "tic", -18), (0.5, "tic", -20)])


@v.plano(113, "en 1906: un periódico cae sobre la mesa")
def _(d):
    return P(OSCURO, [BG("bg_estudio_1800"), OB("periodico", 540, 1200, 760, z=0.5, keys=cae(0.05, 0.45, 700, 1200) + [{"t": d, "rot": -4}])],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 1886, 1906, max(0.5, d * 0.5), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.3, "golpe", -18)])


@v.plano(117, "se propuso pintarla: un bote de pintura color cobre con la brocha que gotea")
def _(d):
    return P(OSCURO, [BG("bg_estudio_1800"), OB("bote_pintura", 600, 1250, 620, z=0.5, keys=aparece(0.05, 0.35) + [{"t": d, "rot": 3}]),
                      OB("estatua_verde", 220, 1100, 300, z=0.45)],
             cam(1.0, 1.05, (500, 1150)), "corte", hud=[cap(0.2, d - 0.05, "PINTARLA", "#ffffff", COBRE, 120, y=600)],
             sfx=[(0.1, "pop", -18)])


@v.plano(120, "y mucha gente protestó: una multitud levanta los brazos delante del puerto")
def _(d):
    return P(CIELO, [BG("bg_puerto")] + libertad(540, SPU - 100, 300, [(0, "verde")]) + gente(10, 10, 0.1, y=1420, ancho=190),
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "¡NO!", "#ffffff", "#ff3d3de6", 150, y=600)],
             sfx=[(0.2, "rumor", -16), (0.3, "golpe", -20)], energia=0.85)


@v.plano(124, "así que el verde se quedó: la estatua verde brilla al sol sobre el puerto")
def _(d):
    return P(CIELO, [BG("bg_puerto")] + libertad(540, SPU, 460, [(0, "verde")], keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.02}])
             + [brillo(470, 360, 140, "#ffe27a", 0.7, 0.6, pulso=[0.2, 0.7])],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "SE QUEDÓ", "#ffffff", VERDE, 130, y=600)],
             sfx=[(0.2, "ding", -18)])


@v.plano(130, "¿la prefieres verde o color cobre? (bucle): la estatua enorme cambia de verde a cobre y vuelve")
def _(d):
    sec = [(0, "verde")]
    t = 0.5
    while t < d - 0.2:
        sec.append((t, "cobre" if sec[-1][1] == "verde" else "verde"))
        t += 0.7
    return P(CIELO, [BG("bg_puerto")] + tonos(540, 1150, 700, sec, 0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
             cam(1.0, 1.12, (540, 1000)), "corte", sfx=[(0.5, "brillo", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(23, "micro: la cara de cobre nueva")(micro(CIELO, lambda d: [BG("bg_puerto"), OB("cara_cobre", 540, 1080, 1000, z=0.5, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 2}])],
                                                    "1886", sfx="tic", foco=(540, 1000)))
v.plano(55, "micro: piezas")(micro(CIELO, lambda d: [BG("bg_puerto"), OB("cajas", 540, 1300, 900, z=0.5)], "PIEZAS", sfx="golpe", foco=(540, 1250)))

golpes(v, n=5, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-g-03-libertad-cobre", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1212, "db": -13},
            claves=["óxido", "protege", "cobre", "Estatua", "Libertad", "verde", "ochenta", "seis", "Nueva", "York", "moneda", "piel", "dos",
                    "monedas", "Francia", "barco", "trescientas", "cincuenta", "aire", "lluvia", "sal", "oscureció", "veinte", "treinta", "limpió",
                    "pátina", "desgaste", "novecientos", "pintarla", "protestó", "quedó"],
            ep_extra={"sfx_bajo_voz": True})
