"""La leyenda del Tío — parte 2 «Vengo a cobrar» (Jorge con el agente, 2026-12-19). Método denso, estilo del vídeo largo.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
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
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)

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


# ------------------------------------------------------------------ gancho
@v.plano(0, "gancho: la montaña lo soltó: las rocas de la bocamina salen rodando y Mateo sale andando al sol")
def _(d):
    rocas = [OB(nm, 540, 1150, an, z=0.62, keys=[{"t": 0, "x": 540, "y": 1150}, {"t": 0.8, "x": x1, "y": 1380, "ease": "salida"}, {"t": 0, "giro": 0}, {"t": 0.8, "giro": g}])
             for nm, an, x1, g in (("roca_a", 200, 170, -200), ("roca_b", 170, 900, 220), ("roca_c", 220, 330, -150))]
    return P(CER, cerro(*rocas, *anda(540, 640, SC + 60, 560, d, z=0.6), brillo(780, 900, 420, "#fff0c0", 0.8, 0.5)),
             cam(1.08, 1.0, (560, 1100), temblor=4), vineta=0.5, sfx=[(0.0, "impacto", -12), (0.2, "golpe", -14), (0.45, "golpe", -16)])


@v.plano(4, "esta es la segunda parte de la leyenda del Tío: la figura del Tío en su peana")
def _(d):
    return P(MIN, mina(tio_en(540, SM + 40, 880, keys=aparece(0.05, 0.35)), brillo(700, 840, 140, "#ff8a3a", 0.6, 0.6, pulso=[0.4, 1.0])),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "PARTE 2", "#ffffff", "#ff3d3de6", 130, y=560)], sfx=[(0.05, "impacto", -16)])


@v.plano(14, "si te perdiste la primera, está en el canal: los ojos del Tío en la oscuridad")
def _(d):
    return P(NEG, negro(OB("ojos_brasa", 540, 1000, 900, z=0.55, keys=late(0.3, 1, 0.04))), cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(0.2, d - 0.05, "PARTE 1 EN EL CANAL", "#141414", "#ffd23fe6", 90, y=560)], sfx=[(0.1, "rumor", -18)])


@v.plano(23, "a la mañana siguiente, los mineros encontraron a Mateo sentado en la boca de la mina: Mateo ante la bocamina, don Aurelio llega")
def _(d):
    t = dt(23, 31)
    return P(CER, cerro(PZ("mateo_pie", 540, SC + 30, 480, z=0.6, keys=aparece(t, 0.4)),
                        PZ("aurelio_pie", 200, SC + 50, 520, z=0.62, keys=[{"t": 0, "x": 60}, {"t": d * 0.8, "x": 230, "ease": "salida"}]),
                        brillo(780, 900, 420, "#fff0c0", 0.7, 0.5)),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "A LA MAÑANA", "#141414", "#ffd23fe6", 104, y=560)], sfx=[(t, "pop", -18)])


@v.plano(39, "sin un rasguño: Mateo de cerca, entero, sonriendo")
def _(d):
    return P(CER, cerro(OB("mateo_cara", 540, 1150, 900, z=0.55, keys=late(0.2, 1, 0.03))), cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(0.15, d - 0.05, "SIN UN RASGUÑO", "#141414", "#5dff8ae6", 100, y=560)], sfx=[(0.1, "brillo", -18)])


@v.plano(42, "y con una piedra en la mano: plata casi pura; la piedra brilla")
def _(d):
    return P(CER, cerro(OB("plata", 540, 1050, 700, z=0.6, keys=aparece(0.1, 0.4)), brillo(540, 1050, 420, "#ffffff", 0.7, 0.65, pulso=[0.5, 1.0])),
             cam(1.0, 1.08, (540, 1050)), "corte", hud=[cap(dt(42, 49), d - 0.05, "PLATA PURA", "#141414", "#e8eef8e6", 120, y=560)],
             sfx=[(0.1, "brillo", -16), (dt(42, 49), "ding", -18)])


@v.plano(52, "desde ese día, cada golpe de Mateo era una veta: el pico golpea y en cada golpe salta una piedra de plata")
def _(d):
    gol, ps, t, k = [], [], 0.2, 0
    while t < d - 0.3:
        gol += [{"t": t, "giro": -35}, {"t": t + 0.18, "giro": 25, "ease": "entrada"}]
        ps.append(OB("plata", 760 + (k % 2) * 80, 1150 - k * 60, 180, z=0.65, keys=aparece(t + 0.18, 0.3)))
        t += 0.6
        k += 1
    return P(MIN, mina(PZ("mateo_pie", 320, SM + 30, 700, z=0.55), OB("roca_c", 840, 1180, 420, z=0.5),
                       OB("pico", 620, 1020, 360, z=0.6, keys=[{"t": 0, "giro": -35}] + gol), *ps),
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.3, d - 0.05, "CADA GOLPE", "#141414", "#ffd23fe6", 104, y=560)],
             sfx=[(0.38 + i * 0.6, "ding", -18) for i in range(k)])


@v.plano(62, "donde los demás sacaban roca: don Aurelio con una roca cualquiera")
def _(d):
    return P(MIN, mina(PZ("aurelio_pie", 380, SM + 30, 760, z=0.55), OB("roca_a", 760, 1150, 300, z=0.6, keys=aparece(0.2, 0.3))),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "ROCA", "#ffffff", "#141414e6", 120, y=560)], sfx=[(0.2, "golpe", -18)])


@v.plano(67, "él sacaba plata: Mateo con las manos llenas de plata que brilla")
def _(d):
    return P(MIN, mina(PZ("mateo_plata", 380, SM + 30, 760, z=0.55), OB("plata", 760, 1150, 320, z=0.6, keys=aparece(0.1, 0.3)),
                       brillo(760, 1150, 260, "#ffffff", 0.6, 0.65, pulso=[0.5, 1.0])),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "PLATA", "#141414", "#e8eef8e6", 130, y=560)], sfx=[(0.1, "ding", -16)])


@v.plano(70, "en un año se compró una casa: aparece una casa en el cerro")
def _(d):
    return P(CER, cerro(OB("casa_potosi", 540, 1150, 620, z=0.55, keys=aparece(0.1, 0.4))), cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[cap(0.3, d - 0.05, "1 AÑO: UNA CASA", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.1, "pop", -16)])


@v.plano(77, "en dos, la mejor de Potosí: la casa crece y brilla")
def _(d):
    return P(CER, cerro(OB("casa_potosi", 540, 1150, 620, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": 0.5, "escala": 1.45, "ease": "elastico"}]),
                        brillo(540, 1100, 500, "#fff0c0", 0.6, 0.5)),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.4, d - 0.05, "LA MEJOR DE POTOSÍ", "#141414", "#ffd23fe6", 92, y=560)], sfx=[(0.1, "subida", -16)])


@v.plano(83, "y se casó con Rosa, la hija del panadero: Mateo y Rosa juntos, cae confeti")
def _(d):
    return P(CER, cerro(PZ("mateo_feliz", 400, SC + 40, 720, z=0.55), PZ("rosa_pie", 680, SC + 40, 690, z=0.56, keys=aparece(0.2, 0.4)), *confeti(0.4)),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(dt(83, 87), d - 0.05, "ROSA", "#ffffff", "#ff3d3de6", 130, y=560)],
             sfx=[(0.3, "pop", -16), (0.5, "brillo", -18)])


@v.plano(92, "que cada mañana le esperaba en la entrada con el almuerzo: Rosa junto a la bocamina")
def _(d):
    return P(CER, cerro(PZ("rosa_pie", 760, SC + 40, 640, z=0.56), brillo(540, 1100, 200, "#ffb070", 0.3, 0.5)), cam(1.0, 1.06, (620, 1100)), "corte",
             hud=[cap(0.2, d - 0.05, "LE ESPERABA FUERA", "#141414", "#ffd23fe6", 94, y=560)], sfx=[(0.1, "tic", -18)])


@v.plano(103, "Mateo le llevaba al Tío coca, cigarros y alcohol: las ofrendas saltan delante de la figura")
def _(d):
    t1, t2 = dt(103, 109), dt(103, 111)
    return P(MIN, mina(tio_en(540, SM + 40, 720, nombre="tio_sin_coca"), OB("coca", 250, 1300, 320, z=0.6, keys=aparece(dt(103, 108), 0.3)),
                       OB("cigarro", 560, 1350, 300, z=0.6, keys=aparece(t1, 0.3)), OB("botella", 860, 1270, 150, z=0.6, keys=aparece(t2, 0.3))),
             cam(1.0, 1.04, (540, 1050)), "corte", sfx=[(dt(103, 108), "pop", -18), (t1, "pop", -18), (t2, "pop", -18)])


@v.plano(112, "no solo los martes y los viernes, todos los días: el taco del calendario late")
def _(d):
    return P(MIN, mina(OB("calendario_taco", 540, 1050, 480, z=0.6, keys=late(0.2, 3, 0.05, 0.4))), cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[cap(dt(112, 119), d - 0.05, "TODOS LOS DÍAS", "#141414", "#ffd23fe6", 104, y=560)], sfx=[(0.2, "tic", -18), (0.6, "tic", -18), (1.0, "tic", -18)])


@v.plano(122, "por si acaso: Mateo serio, mira de reojo")
def _(d):
    return P(MIN, mina(OB("mateo_serio", 540, 1150, 880, z=0.55)), cam(1.0, 1.05, (540, 1000)), "corte", sfx=[(0.1, "roce", -20)])


@v.plano(125, "pero don Aurelio se fijó en algo: don Aurelio entorna los ojos")
def _(d):
    return P(MIN, mina(OB("aurelio_cara", 540, 1150, 880, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.08}])), cam(1.0, 1.06, (540, 1000)), "corte",
             hud=[cap(0.3, d - 0.05, "SE FIJÓ EN ALGO", "#ffffff", "#2a3a6ae6", 100, y=560)], sfx=[(0.2, "tic", -18)])


@v.plano(132, "dentro de la mina, cuando Mateo pasaba con su lámpara: Mateo cruza la galería; la luz de su casco")
def _(d):
    return P(MIN, mina(*anda(120, 860, SM + 40, 620, d, 4.0), brillo(540, 900, 300, "#ffd08a", 0.3, 0.4)), cam(1.0, 1.04, (540, 1050)), "corte",
             sfx=[(0.1, "roce", -20)])


@v.plano(142, "su sombra no le seguía: Mateo sigue andando, su sombra negra se queda quieta atrás")
def _(d):
    return P(MIN, mina(*anda(560, 980, SM + 40, 620, d, 4.0), PZ("mateo_sombra", 300, SM + 40, 620, z=0.55, keys=[{"t": 0, "op": 0.9}])),
             cam(1.0, 1.04, (600, 1050)), "corte", hud=[cap(dt(142, 143), d - 0.05, "SU SOMBRA", "#ffffff", "#141414e6", 110, y=560)],
             sfx=[(0.2, "rumor", -16)])


@v.plano(147, "se quedaba atrás, junto al Tío: la sombra de pie al lado de la figura")
def _(d):
    t = dt(147, 150)
    return P(MIN, mina(tio_en(720, SM + 20, 560), PZ("mateo_sombra", 420, SM + 30, 620, z=0.55, keys=[{"t": 0, "x": 300}, {"t": t, "x": 440, "ease": "salida"}]),
                       brillo(800, 840, 120, "#ff8a3a", 0.5, 0.6, pulso=[0.4, 1.0])),
             cam(1.0, 1.05, (580, 1050)), "corte", hud=[cap(t, d - 0.05, "JUNTO AL TÍO", "#ffffff", "#ff3d3de6", 110, y=560)] if d - t > 0.7 else [],
             sfx=[(t, "golpe", -18)])


@v.plano(153, "muchacho, le dijo una noche, ¿qué le prometiste?: don Aurelio habla de cerca")
def _(d):
    t = dt(153, 158)
    return P(MIN, mina(OB("aurelio_habla", 540, 1150, 900, z=0.55), osc=True), cam(1.0, 1.06, (540, 1000)), "corte",
             hud=[cap(t, d - 0.05, "¿QUÉ LE PROMETISTE?", "#141414", "#ffd23fe6", 90, y=560)] if d - t > 0.8 else [], sfx=[(t, "tic", -16)])


@v.plano(161, "Mateo no contestó: Mateo serio, silencio")
def _(d):
    return P(MIN, mina(OB("mateo_serio", 540, 1150, 880, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]), osc=True),
             cam(1.0, 1.06, (540, 1000)), "corte", vineta=0.8, sfx=[])


@v.plano(164, "pasaron siete años: el taco del calendario y el contador de años")
def _(d):
    return P(MIN, mina(OB("calendario_taco", 540, 1150, 460, z=0.6, keys=tiembla(540, 1150, 0.0, d * 0.8, 4, 0.06))), cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 7, max(0.6, d * 0.55), " AÑOS", miles=False, tam=110, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "tictac", -16)])


@v.plano(167, "un viernes, al entrar, los mineros se quedaron quietos: don Aurelio y Mateo parados en la galería")
def _(d):
    return P(MIN, mina(PZ("aurelio_pie", 330, SM + 30, 700, z=0.55), PZ("mateo_pie", 740, SM + 30, 720, z=0.55)), cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[cap(0.2, d - 0.05, "UN VIERNES", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "golpe", -18)])


@v.plano(176, "la figura del Tío ya no miraba hacia dentro: la figura, en silencio")
def _(d):
    return P(MIN, mina(tio_en(540, SM + 60, 1000), brillo(720, 830, 140, "#ff8a3a", 0.5, 0.6, pulso=[0.4, 1.0])), cam(1.0, 1.1, (540, 950)), "corte",
             vineta=0.7, sfx=[(0.1, "rumor", -18)])


@v.plano(185, "estaba girada, mirando a la salida: la figura gira y una flecha señala la salida")
def _(d):
    return P(MIN, mina(tio_en(540, SM + 60, 1000, keys=[{"t": 0, "giro": 0}, {"t": 0.5, "giro": -10, "ease": "salida"}, {"t": 0, "x": 540}, {"t": 0.5, "x": 600}]),
                       flecha([[460, 640], [140, 640]], 0.5, 0.9, "#ff3d3d", 14, z=0.7)),
             cam(1.0, 1.05, (540, 950)), "corte", hud=[cap(dt(185, 187), d - 0.05, "MIRA A LA SALIDA", "#ffffff", "#ff3d3de6", 96, y=1300)],
             sfx=[(0.1, "roce", -14), (0.5, "trazo", -18)])


@v.plano(191, "esa noche, en casa de Mateo, llamaron a la puerta: la calle de noche, la cámara se acerca a la puerta")
def _(d):
    return P(NOC, calle(), cam(1.0, 1.25, (540, 1200)), "corte", hud=[cap(0.3, d - 0.05, "ESA NOCHE", "#ffffff", "#2a3a6ae6", 110, y=560)],
             sfx=[(0.1, "rumor", -20)])


@v.plano(201, "tres golpes: la puerta de cerca; tres ondas, una por golpe")
def _(d):
    els = [onda(540, 1240, 0.05 + k * 0.28, r1=260, color="#ffd23f", dur=0.4, z=0.7) for k in range(3)]
    return P(NOC, calle(*els), cam(1.7, 1.75, (540, 1240), temblor=3), "corte", hud=[cap(0.1, d - 0.05, "TRES GOLPES", "#141414", "#ffd23fe6", 104, y=560)],
             sfx=[(0.05 + k * 0.28, "golpe", -10) for k in range(3)])


@v.plano(203, "al abrir, no había nadie: la puerta abierta, solo luz y la calle vacía")
def _(d):
    t = dt(203, 205)
    return P(NOC, calle(abierta=True), cam(1.5, 1.55, (540, 1250)), "corte",
             hud=[cap(t, d - 0.05, "NADIE", "#ffffff", "#141414e6", 120, y=560)] if d - t > 0.6 else [], sfx=[(0.05, "roce", -16)])


@v.plano(208, "solo un cigarro encendido en el suelo: el cigarro humea delante de la puerta")
def _(d):
    return P(NOC, calle(OB("cigarro", 540, 1440, 300, z=0.7, keys=aparece(0.1, 0.3)), brillo(610, 1420, 200, "#ff7a2a", 0.7, 0.75, pulso=[0.5, 1.0]), abierta=True),
             cam(1.4, 1.5, (540, 1380)), "corte", hud=[cap(0.3, d - 0.05, "UN CIGARRO", "#141414", "#ffd23fe6", 104, y=560)], sfx=[(0.1, "brillo", -18)])


@v.plano(215, "y una voz, desde la calle oscura: dos ojos brillan al fondo de la calle")
def _(d):
    return P(NOC, calle(OB("ojos_brasa", 830, 1180, 260, z=0.6, keys=[{"t": 0, "op": 0}, {"t": 0.6, "op": 1}])), cam(1.0, 1.06, (700, 1150)), "corte",
             sfx=[(0.1, "rumor", -12)])


@v.plano(222, "mañana vengo a cobrar, sobrino: los ojos y la brasa, muy cerca")
def _(d):
    return P(NEG, negro(OB("ojos_brasa", 540, 1000, 1100, z=0.55, keys=[{"t": 0, "escala": 0.9}, {"t": d, "escala": 1.05}])), cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(0.2, d - 0.05, "VENGO A COBRAR", "#ffffff", "#ff3d3de6", 104, y=560)], sfx=[(0.05, "impacto", -14)])


@v.plano(227, "lo primero que saques de la mina, no lo olvides: la figura del Tío a oscuras, de cerca")
def _(d):
    return P(NEG, negro(tio_en(540, SN + 900, 2700, nombre="tio_oscuro", keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}])),
             cam(1.0, 1.06, (540, 700)), "corte", hud=[cap(0.2, d - 0.05, "LO PRIMERO QUE SAQUES", "#ffffff", "#ff3d3de6", 86, y=1250)],
             sfx=[(0.2, "golpe", -16)])


@v.plano(237, "Mateo no durmió: el dormitorio de noche, una vela encendida")
def _(d):
    return P(NOC, [BG("bg_dormitorio"), *flip(["vela_a", "vela_b"], d, 6, base=lambda n: OB(n, 540, 1300, 180, z=0.6)), brillo(540, 1150, 320, "#ffb070", 0.5, 0.5)],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "NO DURMIÓ", "#ffffff", "#2a3a6ae6", 110, y=560)], sfx=[(0.1, "tictac", -20)])


@v.plano(240, "pensó en sacar una piedra a primera hora: Mateo a la luz de la vela, una piedra aparece a su lado")
def _(d):
    return P(NOC, [BG("bg_dormitorio"), OB("mateo_vela", 460, 1200, 820, z=0.55), OB("roca_a", 860, 1100, 260, z=0.6, keys=aparece(dt(240, 244), 0.3)),
                   brillo(540, 1250, 360, "#ffb070", 0.5, 0.6)],
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(dt(240, 244), d - 0.05, "UNA PIEDRA", "#141414", "#ffd23fe6", 104, y=560)], sfx=[(dt(240, 244), "pop", -18)])


@v.plano(248, "una cualquiera, así pagaría: la piedra da vueltas, Mateo respira")
def _(d):
    return P(NOC, [BG("bg_dormitorio"), OB("roca_b", 540, 1050, 420, z=0.6, keys=[{"t": 0, "giro": 0}, {"t": d, "giro": 120}]), brillo(540, 1050, 300, "#ffb070", 0.4, 0.5)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(dt(248, 250), d - 0.05, "ASÍ PAGARÍA", "#141414", "#5dff8ae6", 104, y=560)], sfx=[(0.1, "whoosh", -20)])


@v.plano(252, "pero al amanecer, Rosa ya estaba vestida: amanece; Rosa entra con su casco")
def _(d):
    return P(CER, [BG("bg_amanecer"), PZ("rosa_casco", 540, SA + 60, 760, z=0.56, keys=[{"t": 0, "x": 900}, {"t": 0.7, "x": 540, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "AL AMANECER", "#141414", "#ffd23fe6", 104, y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(259, "con un casco en la mano y una sonrisa: Rosa con el casco, sonríe")
def _(d):
    return P(CER, [BG("bg_amanecer"), OB("rosa_casco_cara", 540, 1150, 880, z=0.55, keys=late(dt(259, 266), 1, 0.03))], cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(0.2, d - 0.05, "UN CASCO", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.2, "pop", -18)])


@v.plano(268, "hoy no te espero fuera, le dijo: Rosa y Mateo ante la bocamina")
def _(d):
    return P(CER, cerro(PZ("rosa_casco", 680, SC + 40, 690, z=0.56), PZ("mateo_pie", 380, SC + 40, 720, z=0.55)), cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[cap(0.2, d - 0.05, "NO TE ESPERO FUERA", "#141414", "#ffd23fe6", 92, y=560)], sfx=[(0.1, "tic", -18)])


@v.plano(275, "hoy entro contigo: Rosa da un paso hacia la bocamina oscura")
def _(d):
    return P(CER, cerro(PZ("rosa_casco", 680, SC + 40, 690, z=0.56, keys=[{"t": 0, "x": 680}, {"t": d, "x": 560, "ease": "suave"}])),
             cam(1.0, 1.15, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "HOY ENTRO CONTIGO", "#ffffff", "#ff3d3de6", 94, y=560)], sfx=[(0.1, "rumor", -16)])


@v.plano(278, "y Mateo entendió la trampa: la cara de Mateo; detrás, los ojos del Tío se encienden; sigue en la parte 3")
def _(d):
    t = dt(278, 280)
    t2 = max(t + 0.9, d - 1.5)
    return P(NEG, negro(OB("ojos_brasa", 540, 960, 760, z=0.5, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.4, "op": 0.9}]),
                        OB("mateo_susto", 540, 1460, 700, z=0.55)),
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[cap(t, t2, "LA TRAMPA", "#ffffff", "#ff3d3de6", 130, y=560), cap(t2 + 0.05, d, "SIGUE EN LA PARTE 3", "#141414", "#ffd23fe6", 90, y=560)],
             sfx=[(t, "impacto", -12), (t + 0.3, "rumor", -14)])


golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=4, largo=2.6)
v.construir("serie-el-tio-02-vengo-a-cobrar", version=1, bucle=0.0, musica={"generar": "misterio", "semilla": 1702, "db": -14},
            claves=["montaña", "soltó", "segunda", "Tío", "Mateo", "rasguño", "plata", "pura", "veta", "roca", "casa", "Potosí", "Rosa",
                    "almuerzo", "coca", "días", "acaso", "Aurelio", "sombra", "atrás", "prometiste", "siete", "viernes", "girada", "salida",
                    "puerta", "golpes", "nadie", "cigarro", "cobrar", "primero", "durmió", "piedra", "casco", "contigo", "trampa"],
            ep_extra={"sfx_bajo_voz": True})
