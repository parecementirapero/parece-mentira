"""La leyenda del Tío — parte 3 «Fuera de la mina» (Jorge con el agente, 2026-12-19). Método denso, estilo del vídeo largo.
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
C04 = os.path.join(AQUI, "..", "..", "2026-12-04-tarde", "generadores")
sys.path.insert(0, AQUI)
sys.path.insert(0, C04)
import comun_1204t as C  # noqa: E402
from comun_1204t import *  # noqa: E402,F401,F403
import ilus_tio  # noqa: E402

SVG = ilus_tio.generar(os.path.join(sys.argv[1], "_svg_lote"))
ilus_tio.generar_p2(SVG)
C.SVG_DIR = SVG
SUELO.update({"bg_mina": 1359, "bg_mina_oscura": 1359, "bg_cerro": 1420, "bg_negro_cueva": 1344, "bg_calle_noche": 1420, "bg_calle_puerta": 1420})
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)

MIN = ["#2a1a10", "#07050a"]
CER = ["#e88a5a", "#4a2e1a"]
NEG = ["#050307", "#000000"]
NOC = ["#0a1030", "#141018"]
SM, SC, SN, SD, SA = 1359, 1420, 1344, 1560, 1360


def dt(i, j):
    return max(0.0, v.w(j) - v.w(i))


def mina(*els, osc=False):
    return [BG("bg_mina_oscura" if osc else "bg_mina"), *els, polvo("#ffe2b0", 20, sem=5)]


def cerro(*els):
    return [BG("bg_cerro"), *els, polvo("#fff1c8", 16, sem=6)]


def negro(*els):
    return [BG("bg_negro_cueva"), *els]


def calle(*els, abierta=False):
    return [BG("bg_calle_puerta" if abierta else "bg_calle_noche"), *els, polvo("#c8d8ff", 12, sem=8)]


def tio_en(x, suelo, alto, nombre="tio", z=0.5, keys=None):
    return PZ(nombre, x, suelo, alto, z=z, keys=keys or [], pie=30)


def anda(x0, x1, suelo, alto, d, fps=4.0, z=0.6):
    return flip(["mateo_camina_a", "mateo_camina_b"], d, fps, base=lambda n: PZ(n, x0, suelo, alto, z=z, keys=[{"t": 0, "x": x0}, {"t": d, "x": x1, "ease": "lineal"}]))


def confeti(t0, n=40, sem=3):
    r = random.Random(sem)
    out = []
    for k in range(n):
        x = r.uniform(80, 1000)
        t = t0 + r.uniform(0, 0.6)
        col = r.choice(["#ff3d3d", "#ffd23f", "#2ff3ff", "#5dff8a", "#ff3df2"])
        out.append({"tipo": "forma", "forma": "rect", "ancho": 18, "alto": 10, "relleno": col, "x": x, "y": 300, "z": 0.8,
                    "keys": [{"t": 0, "op": 0, "y": 300}, {"t": t, "op": 1, "y": 300}, {"t": t + 2.2, "y": 1500, "ease": "lineal"},
                             {"t": 0, "giro": 0}, {"t": t + 2.2, "giro": r.uniform(-360, 360)}]})
    return out


def lleva(x0, x1, suelo, alto, d, z=0.55, extra=None):
    """Mateo con la figura del Tío en brazos, andando de x0 a x1 (se balancean juntos)."""
    ks = [{"t": 0, "x": x0}, {"t": d, "x": x1, "ease": "lineal"}] + (extra or [])
    bal = []
    t, s = 0.0, 1
    while t < d:
        bal.append({"t": round(t, 3), "giro": 3 * s, "ease": "suave"})
        t += 0.45
        s = -s
    return [PZ("mateo_pie", x0, suelo, alto, z=z, keys=list(ks)),
            OB("tio_sin_coca", x0, suelo - alto * 0.52, alto * 0.42, z=z + 0.02, keys=list(ks) + bal)]


def ofrendas(t0, y=1320):
    return [OB("coca", 260, y, 300, z=0.62, keys=aparece(t0, 0.3)), OB("cigarro", 560, y + 40, 280, z=0.62, keys=aparece(t0 + 0.25, 0.3)),
            OB("botella", 850, y - 40, 140, z=0.62, keys=aparece(t0 + 0.5, 0.3))]


# ------------------------------------------------------------------ gancho
@v.plano(0, "gancho: lo primero que saques: los ojos del Tío se vienen encima en la oscuridad")
def _(d):
    return P(NEG, negro(tio_en(540, SN + 700, 2300, nombre="tio_oscuro", keys=[{"t": 0, "escala": 0.85}, {"t": d, "escala": 1.08, "ease": "suave"}])),
             cam(1.0, 1.06, (540, 800), temblor=2), vineta=0.6, sfx=[(0.0, "rumor", -12), (0.2, "impacto", -16)])


@v.plano(4, "esta es la última parte de la leyenda del Tío: la figura en su peana")
def _(d):
    return P(MIN, mina(tio_en(540, SM + 40, 880, keys=aparece(0.05, 0.35)), brillo(700, 840, 140, "#ff8a3a", 0.6, 0.6, pulso=[0.4, 1.0])),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "ÚLTIMA PARTE", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.05, "impacto", -16)])


@v.plano(14, "Mateo tenía que elegir: Mateo serio, de cerca")
def _(d):
    return P(CER, cerro(OB("mateo_serio", 540, 1150, 880, z=0.55)), cam(1.0, 1.06, (540, 1000)), "corte",
             hud=[cap(0.3, d - 0.05, "ELEGIR", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.2, "tic", -18)])


@v.plano(18, "si Rosa entraba con él, ella sería lo primero que sacara de la mina: Rosa con el casco va hacia la bocamina")
def _(d):
    t = dt(18, 25)
    return P(CER, cerro(PZ("rosa_casco", 820, SC + 40, 640, z=0.56, keys=[{"t": 0, "x": 820}, {"t": d, "x": 600, "ease": "lineal"}]),
                        flecha([[520, 1000], [520, 1180]], t, t + 0.3, "#ff3d3d", 12, z=0.7)),
             cam(1.0, 1.08, (560, 1100)), "corte", hud=[cap(t, d - 0.05, "ELLA SERÍA LO PRIMERO", "#ffffff", "#ff3d3de6", 86, y=560)] if d - t > 0.9 else [],
             sfx=[(t, "golpe", -16)])


@v.plano(32, "y si la dejaba fuera, el Tío encontraría otra forma: los ojos en la oscuridad")
def _(d):
    return P(NEG, negro(OB("ojos_brasa", 540, 1000, 900, z=0.55, keys=[{"t": 0, "op": 0}, {"t": 0.4, "op": 1}])), cam(1.0, 1.06, (540, 1000)), "corte",
             hud=[cap(dt(32, 39), d - 0.05, "OTRA FORMA", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(0.1, "rumor", -14)])


@v.plano(42, "siempre la encontraba: la figura a oscuras, de cerca")
def _(d):
    return P(NEG, negro(tio_en(540, SN + 900, 2700, nombre="tio_oscuro", keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}])),
             cam(1.0, 1.05, (540, 700)), "corte", sfx=[(0.1, "golpe", -18)])


@v.plano(45, "así que fue a ver a don Aurelio: Mateo cruza la galería hacia don Aurelio")
def _(d):
    return P(MIN, mina(*anda(100, 520, SM + 40, 620, d, 4.0), PZ("aurelio_pie", 820, SM + 30, 640, z=0.55)), cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[cap(dt(45, 51), d - 0.05, "DON AURELIO", "#141414", "#ffd23fe6", 104, y=560)], sfx=[(0.1, "roce", -20)])


@v.plano(53, "el viejo le escuchó sin interrumpir: don Aurelio escucha, de cerca")
def _(d):
    return P(MIN, mina(OB("aurelio_cara", 540, 1150, 880, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}])), cam(1.0, 1.05, (540, 1000)), "corte",
             sfx=[(0.1, "tic", -20)])


@v.plano(59, "luego le dijo lo único que sabía seguro: don Aurelio habla")
def _(d):
    return P(MIN, mina(OB("aurelio_habla", 540, 1150, 880, z=0.55, keys=late(0.3, 1, 0.03))), cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(0.3, d - 0.05, "LO ÚNICO SEGURO", "#ffffff", "#2a3a6ae6", 96, y=560)], sfx=[(0.1, "tic", -18)])


@v.plano(67, "ahí dentro manda el Tío: la figura en la galería, la brasa encendida")
def _(d):
    return P(MIN, mina(tio_en(540, SM + 40, 900, keys=late(0.2, 1, 0.04)), brillo(700, 840, 140, "#ff8a3a", 0.6, 0.6, pulso=[0.4, 1.0])),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "DENTRO: EL TÍO", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(0.1, "rumor", -16)])


@v.plano(72, "pero fuera, a la luz del sol, no manda nada: el cerro bañado de sol")
def _(d):
    return P(CER, cerro(brillo(780, 900, 520, "#fff0c0", 0.9, 0.5, keys=[{"t": 0, "op": 0.3}, {"t": 0.6, "op": 1}])), cam(1.0, 1.08, (540, 1000)), "corte",
             hud=[cap(dt(72, 79), d - 0.05, "FUERA: NADA", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "brillo", -16)])


@v.plano(82, "fuera es solo barro: la figura al sol, sin brasa, quieta")
def _(d):
    return P(CER, cerro(tio_en(540, SC + 40, 760, nombre="tio_sin_coca"), brillo(780, 900, 420, "#fff0c0", 0.7, 0.5)), cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[cap(0.2, d - 0.05, "SOLO BARRO", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "golpe", -20)])


@v.plano(86, "Mateo se quedó callado: Mateo piensa")
def _(d):
    return P(MIN, mina(OB("mateo_serio", 540, 1150, 880, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}])), cam(1.0, 1.05, (540, 1000)), "corte",
             vineta=0.7, sfx=[])


@v.plano(90, "y sonrió por primera vez en siete años: Mateo sonríe")
def _(d):
    return P(CER, cerro(OB("mateo_cara", 540, 1150, 880, z=0.55, keys=late(0.2, 1, 0.04))), cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(0.3, d - 0.05, "SONRIÓ", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.2, "brillo", -18)])


@v.plano(98, "le pidió a Rosa que le esperara en la entrada, como siempre: Rosa junto a la bocamina")
def _(d):
    return P(CER, cerro(PZ("rosa_pie", 780, SC + 40, 640, z=0.56), PZ("mateo_pie", 420, SC + 40, 680, z=0.55)), cam(1.0, 1.04, (580, 1100)), "corte",
             hud=[cap(0.3, d - 0.05, "ESPÉRAME FUERA", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.1, "tic", -18)])


@v.plano(110, "bajó solo: Mateo se aleja por la galería, cada vez más pequeño")
def _(d):
    return P(MIN, mina(PZ("mateo_camina_a", 540, SM + 40, 700, z=0.55, keys=[{"t": 0, "escala": 1.0, "y": 1100}, {"t": d, "escala": 0.45, "y": 960, "ease": "lineal"}])),
             cam(1.0, 1.08, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "SOLO", "#ffffff", "#141414e6", 120, y=560)], sfx=[(0.1, "roce", -18)])


@v.plano(112, "pasó las galerías, los charcos, el frío: la galería a oscuras, la cámara avanza; gotas")
def _(d):
    return P(MIN, mina(polvo("#a8c8ff", 60, sem=11), osc=True), cam(1.0, 1.4, (540, 950)), "corte", sfx=[(0.3, "agua", -18), (1.2, "agua", -20), (2.0, "agua", -18)])


@v.plano(119, "llegó hasta el Tío, con su cigarro apagado y sus ojos saltones: la figura sin brasa, enorme")
def _(d):
    return P(MIN, mina(tio_en(540, SM + 200, 1300, nombre="tio_sin_coca", keys=[{"t": 0, "escala": 0.95}, {"t": d, "escala": 1.04}])), cam(1.0, 1.06, (540, 900)), "corte",
             hud=[cap(dt(119, 125), d - 0.05, "CIGARRO APAGADO", "#ffffff", "#141414e6", 96, y=560)] if d - dt(119, 125) > 0.9 else [], sfx=[(0.1, "rumor", -18)])


@v.plano(131, "le dejó la mejor coca que tenía: la coca cae a los pies del Tío")
def _(d):
    return P(MIN, mina(tio_en(540, SM + 40, 760, nombre="tio_sin_coca"), OB("coca", 540, 1300, 360, z=0.6, keys=[{"t": 0, "y": 900, "op": 0}, {"t": 0.05, "op": 1}, {"t": 0.45, "y": 1300, "ease": "rebote"}])),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.4, d - 0.05, "LA MEJOR COCA", "#141414", "#5dff8ae6", 104, y=560)], sfx=[(0.4, "pop", -18)])


@v.plano(141, "vengo a pagarte: Mateo, decidido")
def _(d):
    return P(MIN, mina(OB("mateo_serio", 540, 1150, 900, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": 0.3, "escala": 1.06, "ease": "salida"}])), cam(1.0, 1.06, (540, 1000)), "corte",
             hud=[cap(0.1, d - 0.05, "VENGO A PAGARTE", "#ffffff", "#ff3d3de6", 100, y=560)], sfx=[(0.1, "golpe", -16)])


@v.plano(144, "y lo cogió en brazos: Mateo levanta la figura")
def _(d):
    return P(MIN, mina(*lleva(540, 560, SM + 40, 820, d)), cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(0.3, d - 0.05, "EN BRAZOS", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "roce", -14), (0.3, "golpe", -18)])


@v.plano(149, "la figura pesaba como una persona: Mateo avanza despacio, se tambalea")
def _(d):
    return P(MIN, mina(*lleva(380, 640, SM + 40, 820, d)), cam(1.0, 1.05, (540, 1000), temblor=2), "corte",
             hud=[cap(0.3, d - 0.05, "PESABA COMO UNA PERSONA", "#141414", "#ffd23fe6", 80, y=560)], sfx=[(0.2, "golpe", -20), (0.8, "golpe", -20)])


@v.plano(155, "mientras subía, las lámparas se apagaban a su paso: las luces de la galería se apagan una a una")
def _(d):
    luces = [brillo(540, 700 + k * 150, 160, "#ffd08a", 0.0, 0.5, keys=[{"t": 0, "op": 1}, {"t": 0.3 + k * (d - 0.6) / 4, "op": 1}, {"t": 0.4 + k * (d - 0.6) / 4, "op": 0}]) for k in range(5)]
    return P(MIN, mina(*lleva(300, 700, SM + 40, 700, d), *luces, osc=True), cam(1.0, 1.05, (540, 1000)), "corte",
             sfx=[(0.35 + k * (d - 0.6) / 4, "tic", -16) for k in range(5)])


@v.plano(164, "la montaña crujía: tiembla todo y cae polvo")
def _(d):
    return P(MIN, mina(*lleva(500, 560, SM + 40, 700, d), polvo("#e8d8c0", 60, area=(0, 300, 1080, 1500), sem=12), osc=True),
             cam(1.0, 1.06, (540, 1000), temblor=9), "corte", hud=[cap(0.2, d - 0.05, "CRUJÍA", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(0.0, "rumor", -10), (0.4, "impacto", -14)])


@v.plano(167, "y una voz ronca le susurraba al oído: los ojos aparecen junto a la cara de Mateo")
def _(d):
    return P(NEG, negro(OB("mateo_serio", 420, 1250, 760, z=0.55), OB("ojos_brasa", 820, 900, 520, z=0.6, keys=[{"t": 0, "op": 0}, {"t": 0.5, "op": 1}])),
             cam(1.0, 1.06, (600, 1050)), "corte", sfx=[(0.1, "rumor", -14)])


@v.plano(175, "suéltame, sobrino, suéltame: la figura a oscuras grita, todo tiembla")
def _(d):
    return P(NEG, negro(tio_en(540, SN + 900, 2700, nombre="tio_oscuro", keys=tiembla(540, SN + 900, 0.0, d, 8, 0.06))), cam(1.0, 1.08, (540, 700), temblor=6), "corte",
             hud=[cap(0.2, d - 0.05, "SUÉLTAME", "#ffffff", "#ff3d3de6", 130, y=1250)], sfx=[(0.0, "impacto", -12), (0.6, "rumor", -12)])


@v.plano(178, "Mateo no lo soltó: Mateo aprieta los dientes")
def _(d):
    return P(MIN, mina(*lleva(540, 560, SM + 40, 820, d), osc=True), cam(1.15, 1.25, (540, 900)), "corte",
             hud=[cap(0.2, d - 0.05, "NO LO SOLTÓ", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(0.1, "golpe", -14)])


@v.plano(182, "salió a la luz con el Tío a cuestas: Mateo sale de la bocamina al sol con la figura")
def _(d):
    return P(CER, cerro(*lleva(540, 700, SC + 60, 560, d, extra=[{"t": 0, "escala": 0.7}, {"t": d, "escala": 1.0}]), brillo(780, 900, 520, "#fff0c0", 0.9, 0.5)),
             cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.3, d - 0.05, "A LA LUZ", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "subida", -14)])


@v.plano(191, "lo primero que sacaba de la mina ese día… era el Tío: la figura al sol, de cerca")
def _(d):
    t = dt(191, 200)
    return P(CER, cerro(tio_en(540, SC + 220, 1200, nombre="tio_sin_coca", keys=late(t, 1, 0.05)), brillo(780, 900, 420, "#fff0c0", 0.7, 0.5)),
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(0.2, t, "LO PRIMERO…", "#141414", "#ffd23fe6", 110, y=560), cap(t + 0.05, d - 0.05, "¡EL TÍO!", "#ffffff", "#ff3d3de6", 140, y=560)],
             sfx=[(t, "impacto", -12)])


@v.plano(203, "el trato estaba pagado: sello verde de pagado")
def _(d):
    return P(CER, cerro(PZ("mateo_feliz", 400, SC + 40, 720, z=0.55), tio_en(760, SC + 40, 420, nombre="tio_sin_coca")), cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[cap(0.15, d - 0.05, "PAGADO", "#141414", "#5dff8ae6", 140, y=560)], sfx=[(0.15, "ding", -14)])


@v.plano(207, "y al sol, la figura no dijo nada más, solo era barro: la figura quieta bajo el sol")
def _(d):
    return P(CER, cerro(tio_en(540, SC + 40, 800, nombre="tio_sin_coca"), brillo(780, 900, 520, "#fff0c0", 0.8, 0.5)), cam(1.0, 1.08, (540, 1050)), "corte",
             hud=[cap(dt(207, 216), d - 0.05, "SOLO BARRO", "#141414", "#ffd23fe6", 110, y=560)] if d - dt(207, 216) > 0.7 else [], sfx=[(0.1, "brillo", -20)])


@v.plano(219, "esa noche, Mateo durmió por fin: el dormitorio en calma")
def _(d):
    return P(NOC, [BG("bg_dormitorio"), OB("cama_duerme", 540, 1420, 900, z=0.55), brillo(540, 1250, 300, "#9fc4ff", 0.3, 0.5)], cam(1.0, 1.05, (540, 1250)), "corte",
             hud=[cap(0.3, d - 0.05, "DURMIÓ", "#ffffff", "#2a3a6ae6", 120, y=560)], sfx=[(0.1, "tic", -22)])


@v.plano(225, "su sombra había vuelto: Mateo al sol, la sombra vuelve a su lado")
def _(d):
    return P(CER, cerro(PZ("mateo_sombra", 760, SC + 40, 700, z=0.54, keys=[{"t": 0, "x": 1000}, {"t": 0.7, "x": 620, "ease": "salida"}, {"t": 0, "op": 0.6}]),
                        PZ("mateo_feliz", 540, SC + 40, 720, z=0.55)),
             cam(1.0, 1.04, (560, 1100)), "corte", hud=[cap(0.3, d - 0.05, "SU SOMBRA VOLVIÓ", "#141414", "#5dff8ae6", 96, y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(229, "pero al día siguiente hizo algo que nadie entendió: don Aurelio, extrañado")
def _(d):
    return P(MIN, mina(OB("aurelio_cara", 540, 1150, 880, z=0.55, keys=late(0.3, 1, 0.04))), cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(dt(229, 236), d - 0.05, "NADIE LO ENTENDIÓ", "#ffffff", "#2a3a6ae6", 94, y=560)], sfx=[(0.1, "tic", -18)])


@v.plano(238, "volvió a bajar al Tío a su sitio: Mateo entra en la galería con la figura en brazos")
def _(d):
    return P(MIN, mina(*lleva(200, 640, SM + 40, 700, d)), cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[cap(0.3, d - 0.05, "A SU SITIO", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "roce", -18)])


@v.plano(246, "con cigarros, alcohol y la mejor coca de Potosí: las ofrendas aparecen ante la figura")
def _(d):
    return P(MIN, mina(tio_en(540, SM + 20, 700, nombre="tio"), *ofrendas(0.1)), cam(1.0, 1.04, (540, 1050)), "corte",
             sfx=[(0.1, "pop", -18), (0.35, "pop", -18), (0.6, "pop", -18)])


@v.plano(255, "y nunca más se rio de él: Mateo, respetuoso, se quita el casco ante el Tío")
def _(d):
    return P(MIN, mina(tio_en(760, SM + 20, 560), PZ("mateo_pie", 380, SM + 30, 700, z=0.55)), cam(1.0, 1.04, (560, 1050)), "corte",
             hud=[cap(0.2, d - 0.05, "NUNCA MÁS", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.1, "golpe", -18)])


@v.plano(262, "porque había aprendido la regla: en la mina, el que manda es el Tío: la figura enorme, brasa viva")
def _(d):
    t = dt(262, 267)
    return P(MIN, mina(tio_en(540, SM + 200, 1300, keys=[{"t": 0, "escala": 0.95}, {"t": d, "escala": 1.04}]), brillo(800, 760, 180, "#ff8a3a", 0.7, 0.6, pulso=[0.4, 1.0])),
             cam(1.0, 1.06, (540, 900)), "corte", hud=[cap(t, d - 0.05, "EL QUE MANDA ES EL TÍO", "#ffffff", "#ff3d3de6", 82, y=1300)] if d - t > 1.0 else [],
             sfx=[(0.1, "rumor", -16)])


@v.plano(276, "dicen que desde entonces, cuando un minero se burla de él: la figura sin brasa, en silencio")
def _(d):
    return P(MIN, mina(tio_en(540, SM + 200, 1300, nombre="tio_sin_coca")), cam(1.0, 1.06, (540, 900)), "corte", vineta=0.75,
             hud=[cap(dt(276, 283), d - 0.05, "SI TE BURLAS…", "#141414", "#ffd23fe6", 104, y=560)] if d - dt(276, 283) > 0.8 else [], sfx=[(0.1, "rumor", -20)])


@v.plano(287, "su cigarro se enciende solo: la brasa se prende de golpe")
def _(d):
    t = min(0.7, dt(287, 290))
    return P(MIN, mina(tio_en(540, SM + 200, 1300, nombre="tio_sin_coca", keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.05, "op": 0}]),
                       tio_en(540, SM + 200, 1300, nombre="tio", z=0.49), brillo(800, 760, 200, "#ff8a3a", 0.0, 0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.1, "op": 1}], pulso=[0.5, 1.0])),
             cam(1.0, 1.08, (560, 850)), "corte", sfx=[(t, "zap", -12)])


@v.plano(292, "¿tú le dejarías una ofrenda?: las ofrendas delante del Tío; fin")
def _(d):
    return P(MIN, mina(tio_en(540, SM + 20, 700), *ofrendas(0.1), brillo(700, 840, 140, "#ff8a3a", 0.6, 0.6, pulso=[0.4, 1.0])), cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[cap(0.2, d, "¿Y TÚ?", "#141414", "#ffd23fe6", 140, y=560)], sfx=[(0.1, "pop", -18), (0.6, "fugaz", -16)])


golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=4, largo=2.6)
v.construir("serie-el-tio-03-fuera-de-la-mina", version=1, bucle=0.4, musica={"generar": "misterio", "semilla": 1703, "db": -14},
            claves=["primero", "última", "Tío", "elegir", "Rosa", "forma", "Aurelio", "dentro", "fuera", "sol", "barro", "sonrió", "solo",
                    "charcos", "frío", "apagado", "coca", "pagarte", "brazos", "persona", "lámparas", "crujía", "Suéltame", "soltó", "luz",
                    "pagado", "durmió", "sombra", "nadie", "sitio", "Potosí", "nunca", "regla", "manda", "enciende", "ofrenda"],
            ep_extra={"sfx_bajo_voz": True})
