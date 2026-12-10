"""01 · Plutón tiene un corazón (de hielo de nitrógeno) — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-g.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210g as C  # noqa: E402
from comun_1210g import *  # noqa: E402,F401,F403
import ilus_1210g  # noqa: E402

SVG = ilus_1210g.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
HIELO = ["#2a2620", "#6a5e50"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


def pluton(x, y, ancho, keys=None, z=0.45, latido=None, giro=0):
    """Plutón con su corazón; `latido` = lista de instantes en que el corazón brilla y late."""
    els = [OB("pluton", x, y, ancho, z=z, keys=list(keys or []))]
    if giro:
        els[0]["anim"] = {"girar": giro}
    if latido:
        hx, hy = x + 50 * ancho / 800, y + 70 * ancho / 800
        ks = [{"t": 0, "op": 0}]
        for t in latido:
            ks += [{"t": t, "op": 0}, {"t": t + 0.1, "op": 0.9, "escala": 1.06, "ease": "salida"}, {"t": t + 0.45, "op": 0.15, "escala": 1.0, "ease": "suave"}]
        els.append(OB("pluton_latido", x, y, ancho, z=z + 0.01, keys=list(keys or []) + ks))
        els.append(brillo(hx, hy, ancho * 0.3, "#cfefff", 0.35, z - 0.01, pulso=[0.15, 0.9]))
    return els


def espacio(sem=3):
    return [{**estrellas(70, sem), "z": 0.03}, brillo(540, 1000, 700, "#2a3a8a", 0.25, 0.02)]


def mece(e, d, amp=10, periodo=1.6):
    """La pieza posada se mece arriba y abajo alrededor de su sitio."""
    e["keys"] = flota(d, amp, e["y"], periodo)
    return e


def latidos(t0, d, cada=0.9):
    out, t = [], t0
    while t < d:
        out.append(t)
        t += cada
    return out


@v.plano(0, "gancho: Plutón entra enorme girando y su corazón late y brilla")
def _(d):
    return P(NEGRO, espacio() + pluton(540, 1080, 1000, keys=arranque(540, 1080, d, "abajo", 260, 30) + [{"t": 0, "rot": -10}, {"t": d, "rot": 4}],
                                      latido=latidos(0.15, d, 0.75)),
             cam(1.12, 1.0, (560, 1120)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.2, "golpe", -14), (0.95, "golpe", -18)])


@v.plano(4, "y es de hielo: el corazón de cerca, con escarcha que brilla")
def _(d):
    els = espacio(4) + pluton(540, 1150, 1700, keys=[{"t": 0, "escala": 1.0, "rot": 0}, {"t": d, "escala": 1.06, "rot": -3}], latido=[0.3])
    for k, (x, y) in enumerate(((520, 1060), (700, 1240), (600, 1400), (760, 1050))):
        els.append(brillo(x, y, 40, "#ffffff", 0.7, 0.6, keys=[{"t": 0, "op": 0}, {"t": 0.15 + k * 0.15, "op": 1}, {"t": 0.4 + k * 0.15, "op": 0.2}]))
    return P(NEGRO, els, cam(1.0, 1.05, (620, 1200)), "corte", hud=[cap(0.2, d - 0.05, "HIELO", "#141414", "#2ff3ffe6", 130, y=600)],
             sfx=[(0.2, "brillo", -16)])


@v.plano(8, "en julio de 2015: la sonda viaja hacia Plutón, todavía un punto")
def _(d):
    return P(NEGRO, espacio(5) + pluton(820, 760, 200, keys=late(0.5, 2, 0.1)) +
             [OB("sonda_nh", 380, 1250, 520, z=0.5, keys=[{"t": 0, "x": 200, "y": 1450, "rot": -6}, {"t": d, "x": 460, "y": 1150, "rot": 2, "ease": "suave"}]),
              flecha([[300, 1350], [560, 1100], [760, 820]], 0.2, max(0.6, d * 0.6), ORO, 6, disc=[18, 12], z=0.4)],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.15, d - 0.05, 2006, 2015, max(0.6, d * 0.5), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "whoosh", -18), (0.3, "senal", -20)])


@v.plano(14, "la sonda New Horizons pasó junto a Plutón: la sonda cruza enorme delante y Plutón detrás")
def _(d):
    return P(NEGRO, espacio(6) + pluton(700, 1250, 760, keys=[{"t": 0, "escala": 0.8}, {"t": d, "escala": 1.0}], giro=3) +
             [OB("sonda_nh", 540, 900, 760, z=0.6, keys=[{"t": 0, "x": 1100, "y": 760, "rot": 8}, {"t": d, "x": 200, "y": 980, "rot": -4, "ease": "lineal"}])],
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.25, d - 0.05, "NEW HORIZONS", "#141414", "#2ff3ffe6", 100, y=600)],
             sfx=[(0.05, "whoosh", -14), (0.4, "senal", -20)])


@v.plano(22, "y vio una enorme mancha clara con forma de corazón: el corazón late y un anillo lo marca")
def _(d):
    return P(NEGRO, espacio(7) + pluton(540, 1100, 960, keys=[{"t": 0, "escala": 0.95}, {"t": d, "escala": 1.03}], latido=latidos(0.4, d, 0.8)) +
             [senala(600, 1184, 0.35, d - 0.05, 200, MAG)],
             cam(1.0, 1.05, (560, 1120)), "corte", hud=[cap(0.3, d - 0.05, "UN CORAZÓN", "#ffffff", "#ff3df2e6", 112, y=600)],
             sfx=[(0.35, "golpe", -16), (1.15, "golpe", -20)])


@v.plano(32, "su lado izquierdo es una llanura: la mitad izquierda del corazón se ilumina")
def _(d):
    els = espacio(8) + pluton(620, 1000, 1500, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}])
    els.append(brillo(560, 1110, 170, "#ffffff", 0.55, 0.5, keys=[{"t": 0, "op": 0}, {"t": 0.35, "op": 1}], pulso=[0.15, 0.8]))
    els.append(flecha([[180, 1480], [400, 1250], [500, 1160]], 0.2, 0.7, CIAN, 10, z=0.6))
    return P(NEGRO, els, cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.25, d - 0.05, "LLANURA", "#141414", "#2ff3ffe6", 120, y=600)],
             sfx=[(0.2, "brillo", -18)])


@v.plano(38, "de unos mil kilómetros: una regla la mide de lado a lado")
def _(d):
    els = espacio(9) + pluton(620, 1000, 1500)
    els += [flecha([[380, 1380], [760, 1380]], 0.1, max(0.5, d * 0.5), ORO, 10, z=0.6), flecha([[760, 1380], [380, 1380]], 0.1, max(0.5, d * 0.5), ORO, 10, z=0.6)]
    return P(NEGRO, els, cam(1.0, 1.04, (560, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 1000, max(0.6, d * 0.55), " KM", tam=120, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "trazo", -18)])


@v.plano(42, "llamada Sputnik Planitia: la llanura vista desde arriba, celdas de hielo a pantalla completa")
def _(d):
    return P(HIELO, [OB("bg_celdas", 540, 960, 1300, z=0.05, keys=[{"t": 0, "escala": 1.0, "rot": 0}, {"t": d, "escala": 1.08, "rot": 3}]),
                     brillo(300, 700, 500, "#e8f4ff", 0.35, 0.3)],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "SPUTNIK PLANITIA", "#141414", "#ffd23fe6", 84, y=600)],
             sfx=[(0.1, "whoosh", -18)])


@v.plano(45, "¿de qué está hecha?: las celdas de cerca y una lupa de luz que las recorre")
def _(d):
    return P(HIELO, [OB("bg_celdas", 540, 960, 2000, z=0.05, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -4}]),
                     senala(540, 1100, 0.1, d - 0.05, 220, MAG)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿DE QUÉ?", "#ffffff", "#ff3df2e6", 120, y=600)],
             sfx=[(0.1, "pop", -18)])


@v.plano(49, "de nitrógeno congelado: moléculas de nitrógeno caen sobre el hielo y se quedan quietas")
def _(d):
    els = [OB("bg_celdas", 540, 960, 1500, z=0.05)]
    for k, (x, y) in enumerate(((300, 900), (700, 1000), (480, 1250), (820, 1350), (220, 1400))):
        t0 = 0.05 + k * min(0.15, d / 10)
        els.append(OB("mol_n2", x, y, 240, z=0.6, keys=cae(t0, t0 + 0.5, y - 500, y) + [{"t": 0, "op": 0}, {"t": t0, "op": 1}, {"t": d, "rot": 20 * (-1) ** k}]))
    return P(HIELO, els, cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "NITRÓGENO", "#ffffff", "#2a62d8e6", 120, y=600)],
             sfx=[(0.2, "pop", -18), (0.4, "pop", -20), (0.6, "pop", -20)])


@v.plano(52, "el mismo gas que respiras: una persona respira y las moléculas entran con el aire")
def _(d):
    s = C.SUELO["bg_amanecer"]
    els = [BG("bg_amanecer"), PZ("voluntario_2", 380, s, 980, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d * 0.5, "escala": 1.02, "ease": "suave"}, {"t": d, "escala": 1.0}])]
    for k in range(4):
        t0 = 0.1 + k * 0.25
        els.append(OB("mol_n2", 900, 700 + k * 90, 150, z=0.6, keys=[{"t": 0, "op": 0}, {"t": t0, "op": 1, "x": 950, "y": 760 + k * 60},
                                                                    {"t": t0 + 0.9, "x": 420, "y": 600, "escala": 0.4, "op": 0.0, "ease": "suave"}]))
    return P(["#3a2a4a", "#e8a070"], els, cam(1.0, 1.05, (500, 900)), "corte", hud=[cap(0.25, d - 0.05, "EL AIRE", "#141414", "#5dff8ae6", 120, y=600)],
             sfx=[(0.2, "whoosh", -22)])


@v.plano(57, "convertido en hielo a unos −230 grados: el termómetro baja y se cubre de escarcha")
def _(d):
    return P(NEGRO, [BG("bg_pluton"), brillo(540, 1150, 500, "#9ad8ff", 0.4, 0.2),
                     OB("termometro_frio", 540, 1160, 380, z=0.55, keys=[{"t": 0, "ey": 1.0}, {"t": 0.3, "ey": 1.04, "ease": "elastico"}, {"t": d, "rot": -3}])],
             cam(1.0, 1.06, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, -230, max(0.6, d * 0.6), " °C", tam=120, color="#141414", capsula="#2ff3ffe6", y=600)],
             sfx=[(0.1, "subida", -20), (0.5, "zap", -20)], energia=0.6)


@v.plano(67, "y no está quieto: las celdas empiezan a moverse, con flechas que giran")
def _(d):
    els = [OB("bg_celdas", 540, 960, 1500, z=0.05, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}])]
    for x, y in ((300, 900), (760, 1150)):
        els.append(flecha([[x - 90, y + 40], [x, y - 70], [x + 90, y + 40]], 0.1, 0.6, CIAN, 9, z=0.6))
    return P(HIELO, els, cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "NO ESTÁ QUIETO", "#141414", "#5dff8ae6", 100, y=600)],
             sfx=[(0.1, "rumor", -20)])


@v.plano(71, "se mueve como una lámpara de lava: las burbujas suben y bajan en una habitación oscura")
def _(d):
    s = C.SUELO["bg_dormitorio"]
    return P(OSC, [BG("bg_dormitorio")] + flip(["lava_a", "lava_b"], d, 2.2, base=lambda n: PZ(n, 540, s, 1100, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]))
             + [brillo(540, 1000, 420, "#ff6a5a", 0.5, 0.3, pulso=[0.12, 1.1])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.25, d - 0.05, "LÁMPARA DE LAVA", "#ffffff", "#ff3d3de6", 90, y=560)],
             sfx=[(0.2, "burbuja", -20)])


@v.plano(78, "sube por el centro de las celdas: corte del hielo y flechas cálidas que suben")
def _(d):
    els = [OB("celda_corte", 540, 1120, 1300, z=0.45)]
    for k, x in enumerate((120, 540, 960)):
        t0 = 0.1 + k * 0.12
        els.append(flecha([[x, 1460], [x, 1200], [x, 1020]], t0, t0 + 0.6, ORO, 12, z=0.6))
    return P(["#0a1028", "#24345e"], [{**estrellas(30, 2), "z": 0.03}] + els, cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[cap(0.2, d - 0.05, "SUBE", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.15, "subida", -20)])


@v.plano(88, "y se hunde por los bordes: flechas frías que bajan entre celda y celda")
def _(d):
    els = [OB("celda_corte", 540, 1120, 1300, z=0.45)]
    for k, x in enumerate((120, 540, 960)):
        els.append(flecha([[x, 1460], [x, 1200], [x, 1020]], 0.0, 0.01, ORO, 12, z=0.55))
    for k, x in enumerate((319, 760)):
        t0 = 0.1 + k * 0.15
        els.append(flecha([[x, 1000], [x, 1220], [x, 1440]], t0, t0 + 0.6, CIAN, 12, z=0.6))
    return P(["#0a1028", "#24345e"], [{**estrellas(30, 2), "z": 0.03}] + els, cam(1.05, 1.0, (540, 1150)), "corte",
             hud=[cap(0.2, d - 0.05, "SE HUNDE", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.15, "whoosh", -22)])


@v.plano(94, "avanza unos centímetros al año: una celda se desliza muy despacio con un calendario de años")
def _(d):
    return P(HIELO, [OB("bg_celdas", 540, 960, 1600, z=0.05, keys=[{"t": 0, "x": 540}, {"t": d, "x": 520, "ease": "lineal"}]),
                     flecha([[380, 1150], [700, 1150]], 0.1, max(0.6, d * 0.8), LIMA, 10, z=0.6)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "CM POR AÑO", "#141414", "#5dff8ae6", 110, y=600)],
             sfx=[(0.1, "tictac", -22, {"dur": 0.8})])


@v.plano(99, "lo que crecen tus uñas: un dedo y la uña que crece un poco")
def _(d):
    return P(["#2a1e2e", "#5a3a4a"], [BG("bg_dormitorio"), OB("dedo_una", 540, 1150, 1000, z=0.5, keys=[{"t": 0, "x": 640, "rot": -4}, {"t": 0.4, "x": 540, "rot": 0, "ease": "elastico"}]),
                                      senala(820, 1120, 0.3, d - 0.05, 120, MAG)],
             cam(1.0, 1.08, (700, 1150)), "corte", hud=[cap(0.2, d - 0.05, "= TUS UÑAS", "#ffffff", "#ff3df2e6", 120, y=600)],
             sfx=[(0.3, "pop", -18)])


@v.plano(104, "por eso no tiene cráteres: un suelo lleno de cráteres se tacha")
def _(d):
    return P(NEGRO, [BG("bg_luna_superficie_estrellas")] + tacha(540, 1200, 0.3, 260),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "SIN CRÁTERES", "#ffffff", "#ff3d3de6", 110, y=600)],
             sfx=[(0.3, "golpe", -16)])


@v.plano(109, "su superficie se renueva sin parar: las celdas brillan y se rehacen una tras otra")
def _(d):
    els = [OB("bg_celdas", 540, 960, 1500, z=0.05, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 3}])]
    for k, (x, y) in enumerate(((300, 850), (720, 980), (480, 1250), (820, 1420), (250, 1500))):
        t0 = 0.1 + k * 0.22
        els.append(brillo(x, y, 160, "#ffffff", 0.7, 0.3, keys=[{"t": 0, "op": 0}, {"t": t0, "op": 0}, {"t": t0 + 0.15, "op": 1}, {"t": t0 + 0.6, "op": 0}]))
    return P(HIELO, els, cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "SE RENUEVA", "#141414", "#5dff8ae6", 120, y=600)],
             sfx=[(0.1, "brillo", -18)])


@v.plano(115, "encima flotan colinas de hielo de agua: en la superficie, un bloque enorme se mece")
def _(d):
    s = C.SUELO["bg_pluton"]
    return P(NEGRO, [BG("bg_pluton"), mece(PZ("montana_hielo", 600, s - 40, 700, z=0.5, pie=40), d, 10, 1.6)],
             cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.2, d - 0.05, "HIELO DE AGUA", "#141414", "#2ff3ffe6", 110, y=600)],
             sfx=[(0.1, "rumor", -20)])


@v.plano(122, "como icebergs: varios bloques flotan y se balancean sobre el nitrógeno")
def _(d):
    s = C.SUELO["bg_pluton"]
    return P(NEGRO, [BG("bg_pluton"), mece(PZ("montana_hielo", 260, s - 60, 360, z=0.45, pie=40), d, 8, 1.3),
                     mece(PZ("montana_hielo", 820, s - 20, 460, z=0.47, pie=40), d, 10, 1.7),
                     mece(PZ("montana_hielo", 540, s + 140, 520, z=0.5, pie=40), d, 12, 1.5)],
             cam(1.04, 1.0, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "ICEBERGS", "#141414", "#2ff3ffe6", 120, y=600)],
             sfx=[(0.1, "ola", -22)])


@v.plano(124, "¿y debajo?: Plutón se abre en cuña y una flecha baja bajo el corazón")
def _(d):
    return P(NEGRO, espacio(10) + [OB("pluton_corte", 540, 1100, 980, z=0.45, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": 0}, {"t": d, "rot": -3}]),
                                   flecha([[800, 600], [700, 820], [640, 920]], 0.25, max(0.6, d * 0.6), CIAN, 10, z=0.6)],
             cam(1.0, 1.05, (620, 1000)), "corte", hud=[cap(0.2, d - 0.05, "¿Y DEBAJO?", "#141414", "#2ff3ffe6", 120, y=600)],
             sfx=[(0.05, "whoosh", -16), (0.3, "subida", -20)])


@v.plano(128, "quizá se esconde un océano de agua líquida: la capa azul brilla dentro de Plutón")
def _(d):
    return P(NEGRO, espacio(11) + [OB("pluton_corte", 420, 1250, 1500, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                                   brillo(700, 1000, 260, "#3a9aff", 0.6, 0.5, pulso=[0.2, 0.9])],
             cam(1.0, 1.06, (650, 1050)), "corte", hud=[cap(0.3, d - 0.05, "¿UN OCÉANO?", "#ffffff", "#2a62d8e6", 110, y=600)],
             sfx=[(0.2, "agua", -18), (0.5, "impacto", -18)], energia=0.85)


@v.plano(134, "¿te imaginas un océano dentro de Plutón? (bucle): Plutón enorme con el corazón latiendo")
def _(d):
    return P(NEGRO, espacio() + pluton(540, 1080, 1000, keys=[{"t": 0, "rot": 6, "escala": 0.96}, {"t": d, "rot": -4, "escala": 1.02}], latido=latidos(0.2, d, 0.75)),
             cam(1.0, 1.12, (560, 1120)), "corte", sfx=[(0.2, "golpe", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(65, "micro: −230 °C")(micro(NEGRO, lambda d: [BG("bg_pluton"), OB("termometro_frio", 540, 1200, 300, z=0.5)], "−230 °C",
                                    cap_f="#2ff3ffe6", sfx="zap", foco=(540, 1100)))
v.plano(86, "micro: 30 km")(micro(HIELO, lambda d: [OB("bg_celdas", 540, 960, 2400, z=0.05, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 4}]),
                                                  brillo(540, 1080, 300, "#ffffff", 0.4, 0.3, pulso=[0.15, 0.5]),
                                                  flecha([[200, 1250], [880, 1250]], 0.0, 0.3, ORO, 10, z=0.6), flecha([[880, 1250], [200, 1250]], 0.0, 0.3, ORO, 10, z=0.6)],
                                  "30 KM", sfx="golpe"))

golpes(v, n=5, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-g-01-corazon-pluton", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1210, "db": -13},
            claves=["Plutón", "corazón", "hielo", "quince", "Horizons", "mancha", "clara", "izquierdo", "llanura", "mil", "Sputnik", "Planitia",
                    "nitrógeno", "respiras", "doscientos", "treinta", "quieto", "lava", "centro", "bordes", "centímetros", "uñas", "cráteres",
                    "renueva", "colinas", "agua", "icebergs", "debajo", "océano"],
            ep_extra={"sfx_bajo_voz": True})
