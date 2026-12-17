"""La leyenda del Tío — parte 1 «No te rías del Tío» (Jorge con el agente, 2026-12-17). Método denso, estilo del vídeo largo.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
C04 = os.path.join(AQUI, "..", "..", "2026-12-04-tarde", "generadores")
sys.path.insert(0, AQUI)
sys.path.insert(0, C04)
import comun_1204t as C  # noqa: E402
from comun_1204t import *  # noqa: E402,F401,F403
import ilus_tio  # noqa: E402

SVG = ilus_tio.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
SUELO.update({"bg_mina": 1359, "bg_mina_oscura": 1359, "bg_cerro": 1420, "bg_negro_cueva": 1344})
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)

MIN = ["#2a1a10", "#07050a"]
CER = ["#e88a5a", "#4a2e1a"]
NEG = ["#050307", "#000000"]
ORO, ROJO, CIAN, VERDE = "#ffd23f", "#ff3d3d", "#2ff3ff", "#5dff8a"
SM, SC, SN = 1359, 1420, 1344


def dt(i, j):
    """Segundos entre la palabra i (inicio del plano) y la j."""
    return max(0.0, v.w(j) - v.w(i))


def mina(*els, osc=False):
    return [BG("bg_mina_oscura" if osc else "bg_mina"), *els, polvo("#ffe2b0", 20, sem=5)]


def cerro(*els):
    return [BG("bg_cerro"), *els, polvo("#fff1c8", 16, sem=6)]


def negro(*els):
    return [BG("bg_negro_cueva"), *els]


def tio_en(x, suelo, alto, nombre="tio", z=0.5, keys=None):
    return PZ(nombre, x, suelo, alto, z=z, keys=keys or [], pie=30)


def caen(t0, n=6, sem=1, y1=1300, dur=0.45):
    import random
    r = random.Random(sem)
    out = []
    for k in range(n):
        x = r.uniform(120, 960)
        t = t0 + k * 0.12
        nm = r.choice(["roca_a", "roca_b", "roca_c"])
        out.append(OB(nm, x, -200, r.uniform(120, 260), z=0.7,
                      keys=[{"t": 0, "y": -250}, {"t": t, "y": -250}, {"t": t + dur, "y": y1 + r.uniform(-60, 60), "ease": "entrada"},
                            {"t": 0, "giro": 0}, {"t": t + dur, "giro": r.uniform(-40, 40)}]))
    return out


# ------------------------------------------------------------------ gancho
@v.plano(0, "gancho: la figura del Tío se viene hacia la cámara en la galería; la brasa de su cigarro se aviva")
def _(d):
    return P(MIN, mina(tio_en(540, SM + 120, 1250, keys=[{"t": 0, "escala": 0.86}, {"t": d, "escala": 1.06, "ease": "suave"}]),
                       brillo(760, 690, 160, "#ff8a3a", 0.7, 0.6, pulso=[0.4, 1.0])),
             cam(1.0, 1.08, (540, 900), temblor=2), vineta=0.6, sfx=[(0.0, "rumor", -12), (0.3, "impacto", -18)])


@v.plano(5, "esto es una leyenda: el Cerro Rico al amanecer, Mateo entra andando hacia la bocamina")
def _(d):
    return P(CER, cerro(*flip(["mateo_camina_a", "mateo_camina_b"], d, 3.2, base=lambda n: PZ(n, 200, SC + 30, 300, z=0.6,
                                                                                               keys=[{"t": 0, "x": 160}, {"t": d, "x": 420, "ease": "lineal"}]))),
             cam(1.0, 1.08, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "LEYENDA", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.1, "whoosh", -18)])


@v.plano(11, "de las minas de Potosí, en Bolivia: la cámara se acerca a la bocamina")
def _(d):
    return P(CER, cerro(brillo(540, 1100, 200, "#ffb070", 0.3, 0.5)), cam(1.25, 1.6, (540, 1080)), "corte",
             hud=[cap(0.15, d - 0.05, "POTOSÍ · BOLIVIA", "#141414", "#5dff8ae6", 96, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(16, "allí, bajo tierra: la cámara entra en la galería de la mina")
def _(d):
    return P(MIN, mina(brillo(540, 760, 260, "#ffd08a", 0.5, 0.3, pulso=[0.6, 1.0])), cam(1.0, 1.35, (540, 900)), "corte",
             hud=[cap(0.3, d - 0.05, "BAJO TIERRA", "#ffffff", "#2a3a6ae6", 110, y=600)], sfx=[(0.05, "whoosh", -14), (0.4, "rumor", -18)])


@v.plano(19, "no manda Dios: en la superficie, una luz cálida se apaga")
def _(d):
    return P(CER, cerro(brillo(780, 900, 380, "#fff0c0", 0.8, 0.5, keys=[{"t": 0, "op": 1}, {"t": d * 0.7, "op": 0.1}])),
             cam(1.0, 1.05, (540, 900)), "corte", hud=[cap(0.15, d - 0.05, "NO MANDA DIOS", "#ffffff", "#141414e6", 96, y=600)],
             sfx=[(0.2, "tic", -18)])


@v.plano(22, "manda el Tío: la figura en su peana, la brasa se aviva")
def _(d):
    return P(MIN, mina(tio_en(540, SM + 40, 900, keys=aparece(0.0, 0.4) + late(0.6, 1, 0.05)), brillo(700, 840, 140, "#ff8a3a", 0.6, 0.6, pulso=[0.4, 1.0])),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.35, d - 0.05, "EL TÍO", "#ffffff", "#ff3d3de6", 130, y=560)],
             sfx=[(0.0, "impacto", -16), (0.4, "rumor", -18)])


@v.plano(25, "una figura de barro con cuernos: primer plano de la cabeza; flecha a un cuerno")
def _(d):
    t = dt(25, 30)
    return P(MIN, mina(tio_en(540, SM + 300, 1500)), cam(1.0, 1.08, (540, 800)), "corte",
             hud=[cap(0.05, d - 0.05, "BARRO", "#141414", "#ffd23fe6", 100, y=560)] + ([cap(t, d - 0.05, "CUERNOS", "#ffffff", "#ff3d3de6", 100, y=1250, x=540)] if d - t > 0.6 else []),
             sfx=[(0.05, "roce", -18), (t, "pop", -18)])


@v.plano(32, "ojos saltones: los ojos de cristal muy de cerca; las pupilas rojas laten")
def _(d):
    return P(MIN, mina(tio_en(540, SM + 900, 2600, keys=late(0.15, 2, 0.04))), cam(1.0, 1.05, (540, 700)), "corte",
             hud=[cap(0.1, d - 0.05, "OJOS", "#141414", "#ffd23fe6", 120, y=1300)], sfx=[(0.1, "brillo", -18)])


@v.plano(34, "que espera en cada galería: tres figuras del Tío a distintas profundidades de la galería")
def _(d):
    return P(MIN, mina(tio_en(540, 980, 150, z=0.3, keys=aparece(0.0, 0.3)), tio_en(300, 1120, 300, z=0.4, keys=aparece(0.2, 0.3)),
                       tio_en(800, 1360, 560, z=0.5, keys=aparece(0.4, 0.3))),
             cam(1.0, 1.05, (540, 1050)), "corte", sfx=[(0.0, "pop", -20), (0.2, "pop", -20), (0.4, "pop", -18)])


@v.plano(39, "los mineros lo saludan al entrar: don Aurelio levanta la mano ante el Tío")
def _(d):
    return P(MIN, mina(tio_en(760, SM + 20, 560), PZ("aurelio_cruz", 330, SM + 20, 620, z=0.55, keys=late(0.3, 1, 0.04))),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "LO SALUDAN", "#141414", "#5dff8ae6", 100, y=600)],
             sfx=[(0.2, "pop", -18)])


@v.plano(45, "y los martes y los viernes: delante del Tío aparece un montón de coca")
def _(d):
    return P(MIN, mina(tio_en(540, SM + 40, 760, nombre="tio_sin_coca"), OB("coca", 540, 1320, 420, z=0.6, keys=aparece(0.2, 0.35))),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "MARTES Y VIERNES", "#141414", "#ffd23fe6", 96, y=560)],
             sfx=[(0.2, "pop", -18)])


@v.plano(53, "coca, cigarros y alcohol: las tres ofrendas saltan una tras otra")
def _(d):
    t1, t2 = dt(53, 54), dt(53, 56)
    return P(MIN, mina(OB("coca", 260, 1150, 360, z=0.6, keys=aparece(0.0, 0.3)), OB("cigarro", 560, 930, 380, z=0.6, keys=aparece(t1, 0.3)),
                       OB("botella", 840, 1130, 170, z=0.6, keys=aparece(t2, 0.3)), brillo(560, 900, 120, "#ff8a3a", 0.5, 0.65)),
             cam(1.0, 1.04, (540, 1050)), "corte", sfx=[(0.0, "pop", -18), (t1, "pop", -18), (t2, "pop", -18)])


@v.plano(57, "porque el Tío te da la plata: una piedra con vetas de plata brilla")
def _(d):
    return P(MIN, mina(OB("plata", 540, 1050, 640, z=0.6, keys=aparece(0.1, 0.4)), brillo(540, 1050, 380, "#dfe8ff", 0.6, 0.65, pulso=[0.5, 1.0])),
             cam(1.0, 1.08, (540, 1050)), "corte", hud=[cap(0.4, d - 0.05, "PLATA", "#141414", "#e8eef8e6", 130, y=600)],
             sfx=[(0.1, "brillo", -16), (0.5, "ding", -20)])


@v.plano(64, "y también te la puede quitar: caen rocas sobre la plata y la tapan")
def _(d):
    return P(MIN, mina(OB("plata", 540, 1150, 520, z=0.5), *caen(0.15, 7, sem=2, y1=1150)), cam(1.0, 1.04, (540, 1050), temblor=5), "corte",
             hud=[cap(0.1, d - 0.05, "TE LA QUITA", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(0.3, "golpe", -14), (0.55, "golpe", -16), (0.8, "impacto", -14)])


# ------------------------------------------------------------------ Mateo
@v.plano(70, "Mateo tenía veinticuatro años y mucha prisa: Mateo cruza el cerro andando deprisa")
def _(d):
    return P(CER, cerro(*flip(["mateo_camina_a", "mateo_camina_b"], d, 4.5, base=lambda n: PZ(n, 200, SC + 60, 640, z=0.6,
                                                                                               keys=[{"t": 0, "x": 120}, {"t": d, "x": 760, "ease": "lineal"}]))),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.25, d - 0.05, "MATEO, 24 AÑOS", "#141414", "#ffd23fe6", 100, y=560)],
             sfx=[(0.1, "whoosh", -16)])


@v.plano(77, "el primer día, don Aurelio, el minero más viejo: don Aurelio de pie en la galería")
def _(d):
    t = dt(77, 80)
    return P(MIN, mina(PZ("aurelio_pie", 540, SM + 20, 900, z=0.55, keys=[{"t": 0, "x": 980}, {"t": 0.7, "x": 540, "ease": "salida"}] + late(t, 1, 0.04))), cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(t + 0.2, d - 0.05, "DON AURELIO", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(t, "pop", -18)])


@v.plano(86, "le explicó las reglas: don Aurelio habla; Mateo escucha a su lado")
def _(d):
    return P(MIN, mina(OB("aurelio_habla", 330, 1200, 700, z=0.55), OB("mateo_cara", 800, 1280, 560, z=0.5, keys=[{"t": 0, "x": 860}, {"t": d, "x": 800}])),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "LAS REGLAS", "#ffffff", "#2a3a6ae6", 110, y=560)], sfx=[(0.1, "tic", -18)])


@v.plano(90, "lo saludas: regla uno, el Tío pequeño y una mano que saluda")
def _(d):
    return P(MIN, mina(tio_en(540, SM, 560, keys=aparece(0.0, 0.3)), PZ("aurelio_cruz", 230, SM + 20, 520, z=0.6)), cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[cap(0.1, d - 0.05, "1 · SALÚDALO", "#141414", "#5dff8ae6", 104, y=560)], sfx=[(0.05, "pop", -18)])


@v.plano(92, "le das de lo tuyo: regla dos, la coca cae a los pies del Tío")
def _(d):
    return P(MIN, mina(tio_en(540, SM, 560, nombre="tio_sin_coca"), OB("coca", 540, 1300, 300, z=0.6, keys=[{"t": 0, "y": 900, "op": 0}, {"t": 0.05, "op": 1}, {"t": 0.4, "y": 1300, "ease": "rebote"}])),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "2 · DALE ALGO", "#141414", "#ffd23fe6", 96, y=560)], sfx=[(0.35, "pop", -18)])


@v.plano(97, "y nunca, nunca te burlas de él: don Aurelio muy serio, de cerca")
def _(d):
    return P(MIN, mina(OB("aurelio_cara", 540, 1150, 900, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}])), cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(0.1, d - 0.05, "3 · NUNCA TE BURLES", "#ffffff", "#ff3d3de6", 96, y=560)], sfx=[(0.1, "golpe", -18)])


@v.plano(104, "Mateo se rio: Mateo se ríe a carcajadas")
def _(d):
    return P(MIN, mina(OB("mateo_rie", 540, 1150, 900, z=0.55, keys=tiembla(540, 1150, 0.05, d, 5, 0.08))), cam(1.0, 1.05, (540, 1000)), "corte",
             sfx=[(0.05, "pop", -16)])


@v.plano(107, "le quitó al Tío las hojas de coca de las manos: la coca sale volando de las manos de la figura")
def _(d):
    t = min(0.5, d * 0.4)
    return P(MIN, mina(tio_en(540, SM + 40, 900, nombre="tio", keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.05, "op": 0}]),
                       tio_en(540, SM + 40, 900, nombre="tio_sin_coca", z=0.49),
                       OB("coca", 540, 1240, 280, z=0.65, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1, "x": 540, "y": 1240}, {"t": d, "x": 1000, "y": 900, "ease": "salida"}])),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "SU COCA", "#141414", "#5dff8ae6", 110, y=560)],
             sfx=[(t, "whoosh", -14)])


@v.plano(118, "y se las metió en la boca, delante de todos: Mateo mastica riendo")
def _(d):
    return P(MIN, mina(OB("mateo_rie", 540, 1150, 900, z=0.55), OB("coca", 560, 1200, 260, z=0.6, keys=[{"t": 0, "escala": 1.0}, {"t": 0.6, "escala": 0.0, "ease": "entrada"}])),
             cam(1.0, 1.06, (540, 1000)), "corte", sfx=[(0.5, "mordisco", -14)])


@v.plano(125, "delante de todos: los mineros miran a Mateo junto al Tío sin coca")
def _(d):
    return P(MIN, mina(tio_en(760, SM + 20, 560, nombre="tio_sin_coca"), PZ("mateo_rie_pie", 430, SM + 20, 640, z=0.55),
                       PZ("aurelio_pie", 140, SM + 30, 600, z=0.5, keys=[{"t": 0, "op": 0.85}])),
             cam(1.0, 1.04, (480, 1050)), "corte", sfx=[(0.1, "tic", -20)])


@v.plano(128, "es barro, viejo, solo barro: Mateo da golpecitos con la mano en la figura")
def _(d):
    return P(MIN, mina(tio_en(680, SM + 40, 820, nombre="tio_sin_coca"),
                       PZ("mateo_rie_pie", 330, SM + 30, 780, z=0.55, keys=late(0.3, 2, 0.03))),
             cam(1.0, 1.05, (520, 1000)), "corte", hud=[cap(0.2, d - 0.05, "SOLO BARRO", "#141414", "#ffd23fe6", 110, y=560)],
             sfx=[(0.35, "golpe", -20), (0.7, "golpe", -20)])


@v.plano(133, "nadie dijo nada: el Tío sin coca, quieto, la brasa apagada; silencio")
def _(d):
    return P(MIN, mina(tio_en(540, SM + 300, 1500, nombre="tio_sin_coca"), osc=False), cam(1.0, 1.12, (540, 820)), "corte", vineta=0.8,
             sfx=[(0.05, "rumor", -22)])


@v.plano(136, "pero don Aurelio se santiguó en cuanto salió a la luz: fuera, al sol, don Aurelio levanta la mano")
def _(d):
    t = dt(136, 141)
    return P(CER, cerro(PZ("aurelio_cruz", 540, SC + 40, 820, z=0.55, keys=aparece(0.05, 0.4)),
                        brillo(780, 760, 420, "#fff0c0", 0.7, 0.5, keys=[{"t": 0, "op": 0.2}, {"t": t, "op": 1.0}])),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(t, d - 0.05, "FUERA, A LA LUZ", "#141414", "#ffd23fe6", 100, y=560)] if d - t > 0.7 else [],
             sfx=[(0.1, "brillo", -18)])


# ------------------------------------------------------------------ el derrumbe
@v.plano(147, "esa misma tarde, Mateo picaba solo en la galería más honda: Mateo de pie, el pico golpea la roca una y otra vez")
def _(d):
    gol = []
    t = 0.2
    while t < d - 0.3:
        gol += [{"t": t, "giro": -35}, {"t": t + 0.18, "giro": 25, "ease": "entrada"}]
        t += 0.55
    return P(MIN, mina(PZ("mateo_pie", 340, SM + 30, 700, z=0.55), OB("roca_c", 860, 1150, 420, z=0.5),
                       OB("pico", 650, 1020, 360, z=0.6, keys=[{"t": 0, "giro": -35}] + gol)),
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.3, d - 0.05, "LA MÁS HONDA", "#ffffff", "#2a3a6ae6", 100, y=560)],
             sfx=[(0.38 + k * 0.55, "golpe", -16) for k in range(int(max(0, d - 0.5) / 0.55))])


@v.plano(158, "primero cayó polvo: polvo que cae del techo sobre Mateo")
def _(d):
    return P(MIN, mina(OB("mateo_cara", 540, 1150, 820, z=0.55), polvo("#e8d8c0", 70, area=(0, 300, 1080, 1500), sem=9)),
             cam(1.0, 1.05, (540, 1000), temblor=2), "corte", hud=[cap(0.1, d - 0.05, "POLVO", "#141414", "#e8eef8e6", 110, y=560)],
             sfx=[(0.1, "roce", -14)])


@v.plano(161, "luego, piedras: caen piedras")
def _(d):
    return P(MIN, mina(*caen(0.0, 5, sem=3)), cam(1.0, 1.04, (540, 1000), temblor=5), "corte",
             hud=[cap(0.1, d - 0.05, "PIEDRAS", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.3, "golpe", -14), (0.5, "golpe", -16)])


@v.plano(163, "y luego, la montaña entera: se viene abajo todo; la pantalla tiembla y se oscurece")
def _(d):
    return P(MIN, mina(*caen(0.0, 14, sem=4, dur=0.35), brillo(540, 900, 900, "#000000", 0.0, 0.9)), cam(1.0, 1.12, (540, 1000), temblor=12), "corte",
             hud=[cap(0.2, d - 0.05, "LA MONTAÑA", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.0, "impacto", -10), (0.3, "rumor", -10), (0.7, "impacto", -12)])


@v.plano(168, "cuando el ruido paró, estaba encerrado: galería a oscuras, un muro de rocas; Mateo con miedo")
def _(d):
    return P(NEG, mina(OB("roca_c", 260, 1180, 520, z=0.4), OB("roca_a", 760, 1150, 560, z=0.4), OB("roca_b", 520, 950, 420, z=0.39),
                       OB("mateo_miedo", 540, 1320, 640, z=0.55), osc=True),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(dt(168, 172), d - 0.05, "ENCERRADO", "#ffffff", "#ff3d3de6", 110, y=560)] if d - dt(168, 172) > 0.7 else [],
             sfx=[(0.05, "rumor", -20)])


@v.plano(174, "sin salida: el muro de rocas, de cerca")
def _(d):
    return P(NEG, mina(OB("roca_c", 300, 1050, 640, z=0.4), OB("roca_a", 780, 1080, 640, z=0.4), osc=True), cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[cap(0.05, d - 0.05, "SIN SALIDA", "#ffffff", "#141414e6", 110, y=560)], sfx=[(0.05, "golpe", -20)])


@v.plano(176, "sin luz: la lámpara del casco parpadea y se apaga")
def _(d):
    return P(NEG, negro(OB("mateo_miedo", 540, 1200, 820, z=0.55, keys=[{"t": 0, "op": 1}, {"t": 0.15, "op": 0.3}, {"t": 0.25, "op": 1}, {"t": 0.4, "op": 0.2}])),
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.05, d - 0.05, "SIN LUZ", "#ffffff", "#141414e6", 110, y=560)], sfx=[(0.15, "tic", -16), (0.4, "tic", -18)])


@v.plano(178, "con aire para unas pocas horas: un reloj de bolsillo en la oscuridad")
def _(d):
    return P(NEG, negro(OB("reloj_bolsillo", 540, 1050, 520, z=0.55, keys=late(0.3, 2, 0.05)), brillo(540, 1050, 300, "#ffb070", 0.3, 0.5)),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "POCAS HORAS", "#141414", "#ffd23fe6", 104, y=560)], sfx=[(0.0, "tictac", -16)])


@v.plano(184, "gritó hasta quedarse sin voz: Mateo grita en la oscuridad; ondas que se pierden")
def _(d):
    return P(NEG, negro(OB("mateo_grita", 540, 1200, 820, z=0.55, keys=tiembla(540, 1200, 0.0, d, 4, 0.06)), *ondas(540, 950, 0.1, d, 0.4, r1=500, color="#ff8a3a", z=0.5)),
             cam(1.0, 1.05, (540, 1000)), "corte", sfx=[(0.05, "rumor", -14)])


@v.plano(189, "nadie contestó: negro casi total, el eco se apaga")
def _(d):
    return P(NEG, negro(OB("mateo_piensa", 540, 1250, 560, z=0.55, keys=[{"t": 0, "op": 0.7}, {"t": d, "op": 0.4}])), cam(1.0, 1.08, (540, 1100)), "corte",
             vineta=0.9, hud=[cap(0.3, d - 0.05, "NADIE", "#ffffff", "#141414e6", 110, y=560)], sfx=[])


# ------------------------------------------------------------------ la brasa
@v.plano(191, "entonces, en la oscuridad, alguien encendió un cigarro: un chispazo y aparece la brasa naranja")
def _(d):
    t = dt(191, 196)
    return P(NEG, negro(OB("cigarro", 600, 1000, 460, z=0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.1, "op": 1}]),
                        brillo(690, 960, 260, "#ff7a2a", 0.0, 0.55, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.15, "op": 1}], pulso=[0.5, 1.0])),
             cam(1.0, 1.06, (600, 1000)), "corte", sfx=[(t, "zap", -14), (t + 0.1, "brillo", -18)])


@v.plano(199, "la brasa se iluminó a un palmo de su cara: la cara de Mateo iluminada de naranja, la brasa a su lado")
def _(d):
    return P(NEG, negro(OB("mateo_miedo", 480, 1200, 860, z=0.55), OB("cigarro", 900, 1050, 300, z=0.6),
                        brillo(960, 1030, 380, "#ff7a2a", 0.6, 0.6, pulso=[0.6, 1.0])),
             cam(1.0, 1.06, (600, 1050)), "corte", sfx=[(0.1, "brillo", -18)])


@v.plano(209, "y olía a coca, a su coca: hojas de coca flotan en la oscuridad, a la luz de la brasa")
def _(d):
    t = dt(209, 213)
    return P(NEG, negro(OB("coca", 540, 1050, 700, z=0.55, keys=flota(d, 12) + [{"t": 0, "op": 0}, {"t": 0.3, "op": 1}]), brillo(540, 1050, 500, "#ffb070", 0.7, 0.5)),
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(t, d - 0.05, "SU COCA", "#141414", "#5dff8ae6", 110, y=560)] if d - t > 0.6 else [],
             sfx=[(0.1, "roce", -20)])


@v.plano(216, "te saco de aquí, dijo una voz ronca: dos ojos saltones se abren en la oscuridad junto a la brasa")
def _(d):
    return P(NEG, negro(OB("ojos_brasa", 540, 1000, 1000, z=0.55, keys=[{"t": 0, "op": 0, "escala": 0.9}, {"t": 0.4, "op": 1, "escala": 1.0, "ease": "salida"}])),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "TE SACO DE AQUÍ", "#ffffff", "#ff3d3de6", 96, y=560)],
             sfx=[(0.0, "rumor", -12)])


@v.plano(224, "y te hago rico, más rico que nadie en esta montaña: piedras de plata brillan a su alrededor")
def _(d):
    return P(NEG, negro(OB("ojos_brasa", 540, 820, 700, z=0.5, keys=[{"t": 0, "op": 0.8}]),
                        OB("plata", 260, 1300, 360, z=0.6, keys=aparece(0.1, 0.35)), OB("plata", 820, 1320, 380, z=0.6, keys=aparece(0.4, 0.35)),
                        OB("plata", 540, 1450, 420, z=0.61, keys=aparece(0.7, 0.35)), brillo(540, 1350, 450, "#dfe8ff", 0.5, 0.65, pulso=[0.5, 1.0])),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "RICO", "#141414", "#e8eef8e6", 130, y=560)],
             sfx=[(0.1, "brillo", -16), (0.4, "ding", -20), (0.7, "ding", -20)])


@v.plano(235, "Mateo no veía quién hablaba: Mateo mira a un lado y a otro en la oscuridad")
def _(d):
    return P(NEG, negro(OB("mateo_miedo", 540, 1200, 860, z=0.55, keys=[{"t": 0, "x": 500}, {"t": d * 0.5, "x": 580}, {"t": d, "x": 520}])),
             cam(1.0, 1.05, (540, 1000)), "corte", sfx=[(0.1, "roce", -20)])


@v.plano(240, "solo dos ojos saltones, brillando con la brasa: los ojos muy de cerca")
def _(d):
    return P(NEG, negro(OB("ojos_brasa", 540, 1000, 1500, z=0.55, keys=late(0.2, 2, 0.04))), cam(1.0, 1.08, (540, 950)), "corte",
             hud=[cap(0.2, d - 0.05, "DOS OJOS", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(0.2, "brillo", -18)])


@v.plano(248, "¿y qué quieres a cambio?: Mateo pregunta, desconfiado")
def _(d):
    return P(NEG, negro(OB("mateo_piensa", 540, 1200, 860, z=0.55), brillo(900, 1000, 300, "#ff7a2a", 0.4, 0.5)), cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(0.15, d - 0.05, "¿A CAMBIO?", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "tic", -18)])


@v.plano(253, "poca cosa, el día que yo diga: la figura del Tío aparece entera en la oscuridad, solo los ojos y la brasa encendidos")
def _(d):
    return P(NEG, negro(tio_en(540, SN + 250, 1400, nombre="tio_oscuro", keys=[{"t": 0, "op": 0}, {"t": 0.5, "op": 1}, {"t": 0, "escala": 0.95}, {"t": d, "escala": 1.03}])),
             cam(1.0, 1.06, (540, 900)), "corte", sfx=[(0.0, "rumor", -12)])


@v.plano(260, "me darás lo primero que saques de la mina: los ojos del Tío muy de cerca; el rótulo de la condición")
def _(d):
    t = dt(260, 262)
    return P(NEG, negro(tio_en(540, SN + 900, 2700, nombre="tio_oscuro", keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}])),
             cam(1.0, 1.06, (540, 700)), "corte",
             hud=[cap(t, d - 0.05, "LO PRIMERO QUE SAQUES", "#ffffff", "#ff3d3de6", 86, y=1250)], sfx=[(t, "golpe", -16)])


@v.plano(269, "Mateo pensó en una piedra: una piedra cualquiera")
def _(d):
    return P(NEG, negro(OB("roca_a", 540, 1050, 520, z=0.55, keys=aparece(0.05, 0.35)), brillo(540, 1050, 300, "#ffb070", 0.3, 0.5)),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "¿UNA PIEDRA?", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.05, "pop", -18)])


@v.plano(274, "en un saco de plata: la piedra se vuelve plata")
def _(d):
    return P(NEG, negro(OB("plata", 540, 1050, 600, z=0.55, keys=aparece(0.05, 0.35)), brillo(540, 1050, 360, "#dfe8ff", 0.5, 0.5, pulso=[0.5, 1.0])),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "¿PLATA?", "#141414", "#e8eef8e6", 110, y=560)], sfx=[(0.05, "ding", -18)])


@v.plano(279, "en cualquier cosa: piedras y plata dan vueltas alrededor de Mateo")
def _(d):
    return P(NEG, negro(OB("mateo_piensa", 540, 1250, 640, z=0.55), OB("roca_b", 220, 900, 220, z=0.6, keys=[{"t": 0, "giro": 0}, {"t": d, "giro": 90}]),
                        OB("plata", 860, 920, 240, z=0.6, keys=[{"t": 0, "giro": 0}, {"t": d, "giro": -90}])),
             cam(1.0, 1.04, (540, 1050)), "corte", sfx=[(0.1, "whoosh", -20)])


@v.plano(282, "y dijo: trato: Mateo, decidido; golpe seco y el rótulo enorme")
def _(d):
    t = dt(282, 284)
    return P(NEG, negro(OB("mateo_piensa", 540, 1200, 900, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": t, "escala": 1.08, "ease": "salida"}]),
                        brillo(540, 1000, 500, "#ff7a2a", 0.3, 0.5)),
             cam(1.0, 1.1, (540, 1000)), "corte", hud=[cap(t, d - 0.05, "TRATO", "#ffffff", "#ff3d3de6", 150, y=560)] if d - t > 0.5 else [],
             sfx=[(t, "impacto", -12)])


@v.plano(285, "la brasa se apagó: los ojos y la brasa se apagan; negro; «continuará»")
def _(d):
    return P(NEG, negro(OB("ojos_brasa", 540, 1000, 1000, z=0.55, keys=[{"t": 0, "op": 1}, {"t": min(1.2, d * 0.6), "op": 0, "ease": "entrada"}])),
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(min(1.0, d * 0.5), d, "PARTE 2 →", "#141414", "#ffd23fe6", 110, y=1250)],
             sfx=[(0.1, "fugaz", -16)])


golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=4, largo=2.6)
v.construir("serie-el-tio-01-no-te-rias", version=1, bucle=0.0, musica={"generar": "misterio", "semilla": 1701, "db": -14},
            claves=["Tío", "leyenda", "Potosí", "Bolivia", "Dios", "barro", "cuernos", "saltones", "coca", "plata", "Mateo", "Aurelio",
                    "reglas", "nunca", "rio", "barro", "santiguó", "polvo", "piedras", "montaña", "encerrado", "luz", "cigarro", "brasa",
                    "rico", "ojos", "cambio", "primero", "Trato", "apagó"],
            ep_extra={"sfx_bajo_voz": True})
