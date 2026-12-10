"""03 · Caño Cristales, el río de cinco colores (gancho POV) — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-d.
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210d as C  # noqa: E402
from comun_1210d import *  # noqa: E402,F401,F403
import ilus_1210d  # noqa: E402

SVG = ilus_1210d.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
DIA = ["#3a8ad8", "#141010"]
ARRIBA = ["#2a2420", "#0e0c0a"]
GRIS = ["#4a5260", "#1a1614"]
NEON = ["#0b0f24", "#1b1340"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SC = C.SUELO["bg_cano"]


def mata(x, y, ancho, d, z=0.6, fps=2.5, verde=False, keys=None):
    """Mata de Macarenia peinada por la corriente (dos fotogramas, cambio seco)."""
    n = ["macarenia_verde_a", "macarenia_verde_b"] if verde else ["macarenia_a", "macarenia_b"]
    return flip(n, d, fps, base=lambda nm: OB(nm, x, y, ancho, z=z, keys=list(keys or [])))


def corriente(y0=1000, y1=1900, sem=1):
    """Destellos de la corriente que bajan hacia nosotros."""
    return {**polvo("#ffffff", 40, (250, y0, 830, y1), sem), "vel": [0, 70], "z": 0.4}


@v.plano(0, "gancho POV: llegas al río rojo; la cámara avanza y una mata roja enorme se mece en primer plano")
def _(d):
    return P(DIA, [BG("bg_cano"), corriente(1000, 1900, 2)] + mata(560, 1560, 1250, d, z=0.6, fps=3.0, keys=arranque(560, 1560, d, "abajo", 280, 30))
             + [rotulo(0.0, d - 0.05, "POV", tam=70, color="#ffffff", capsula="#c8142ee6", x=160, y=560, fijo=True, sin_pop=True)],
             cam(1.0, 1.12, (540, 1300)), vineta=0.4, sfx=[(0.05, "agua", -14), (0.2, "whoosh", -18)])


@v.plano(5, "ese rojo está vivo: las frondas rojas de cerca, moviéndose con el agua")
def _(d):
    return P(ARRIBA, [BG("bg_cano_arriba"), corriente(300, 1800, 3)] + mata(540, 1100, 1500, d, z=0.5, fps=3.5),
             cam(1.1, 1.2, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "ESTÁ VIVO", "#ffffff", "#c8142ee6", 120, y=600)], sfx=[(0.1, "brillo", -18)])


@v.plano(9, "estás en la sierra de La Macarena, en Colombia: el río entre mesetas y una viajera que saluda")
def _(d):
    return P(DIA, [BG("bg_cano"), corriente(1000, 1900, 4), PZ("turista", 870, SC + 40, 640, z=0.6, keys=aparece(0.2, 0.4))],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[cap(0.15, d - 0.05, "LA MACARENA", "#141414", "#ffd23fe6", 110, y=600),
                  rotulo(0.5, d - 0.05, "COLOMBIA", tam=64, color="#ffffff", capsula="#c8142ee6", x=540, y=720)],
             sfx=[(0.2, "pop", -18)])


@v.plano(18, "el agua corre sobre un fondo rojo, amarillo, verde, azul y negro: el río desde arriba y los cinco colores que saltan")
def _(d):
    els = [BG("bg_cano_arriba"), corriente(200, 1800, 5)]
    cols = (("#e0203a", 24), ("#e8c040", 25), ("#3aa83a", 26), ("#3a8ad8", 27), ("#141010", 28))
    for k, (c, i) in enumerate(cols):
        t = max(0.05, v.w(i) - v.w(18))
        x = 160 + k * 190
        els.append({"tipo": "forma", "forma": "circulo", "radio": 70, "relleno": c, "borde": "#ffffff", "grosor": 8, "x": x, "y": 1480, "z": 0.8,
                    "keys": aparece(min(t, d - 0.3), 0.3)})
    return P(ARRIBA, els, cam(1.0, 1.08, (540, 1000)), "corte", sfx=[(0.1, "agua", -18)])


@v.plano(30, "lo llaman el río de los cinco colores: la cámara baja por el río serpenteante")
def _(d):
    return P(ARRIBA, [BG("bg_cano_arriba", ancho=1300), corriente(200, 1800, 6)],
             cam(1.0, 1.1, (540, 800), (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "5 COLORES", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(38, "Caño Cristales: el río en perspectiva y su nombre")
def _(d):
    return P(DIA, [BG("bg_cano"), corriente(1000, 1900, 7)] + mata(200, 1700, 600, d, z=0.6) + mata(900, 1760, 560, d, z=0.61, fps=2.0),
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.1, d - 0.05, "CAÑO CRISTALES", "#ffffff", "#c8142ee6", 100, y=600)], sfx=[(0.1, "brillo", -18)])


@v.plano(40, "te agachas: la cámara baja hasta el agua, una mata roja enorme bajo la superficie")
def _(d):
    return P(DIA, [BG("bg_cano"), OB("macarenia_sola", 540, 1500, 1300, z=0.6, keys=[{"t": 0, "y": 1900}, {"t": d, "y": 1480, "ease": "salida"}])],
             cam(1.0, 1.15, (540, 1300), (540, 1500)), "corte", sfx=[(0.1, "agua", -16)])


@v.plano(42, "¿es pintura?: un bote de pintura roja que se tacha")
def _(d):
    return P(ARRIBA, [BG("bg_cano_arriba"), OB("bote_pintura", 540, 1100, 520, z=0.6, keys=aparece(0.0, 0.3))] + tacha(540, 1100, min(0.45, d * 0.55), 220),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.05, d - 0.05, "¿PINTURA?", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(min(0.45, d * 0.55), "zap", -16)])


@v.plano(44, "¿son algas?: una mata de algas verdes que se tacha")
def _(d):
    return P(ARRIBA, [BG("bg_cano_arriba"), OB("alga", 540, 1100, 540, z=0.6, keys=aparece(0.0, 0.3) + [{"t": 0, "rot": -4}, {"t": d, "rot": 4}])]
             + tacha(540, 1100, min(0.45, d * 0.55), 220),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.05, d - 0.05, "¿ALGAS?", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(min(0.45, d * 0.55), "zap", -16)])


@v.plano(46, "no: es una planta, Macarenia clavigera: la mata roja aparece enorme y se mece")
def _(d):
    return P(ARRIBA, [BG("bg_cano_arriba"), brillo(540, 1150, 500, "#ff4a5a", 0.35, 0.3, pulso=[0.1, 1.0])] + mata(540, 1150, 1100, d, z=0.6, fps=2.5, keys=aparece(0.0, 0.4)),
             cam(1.0, 1.06, (540, 1100)), "corte",
             hud=[cap(0.1, d - 0.05, "UNA PLANTA", "#141414", "#5dff8ae6", 110, y=600),
                  rotulo(0.02, d - 0.02, "Macarenia clavigera", tam=64, color="#ffffff", capsula="#141414cc", x=540, y=1240)], sfx=[(0.1, "ding", -16)])


@v.plano(52, "vive pegada a las rocas de la corriente: el agua pasa con fuerza y la planta aguanta en su roca")
def _(d):
    els = [BG("bg_cano_arriba"), corriente(200, 1800, 8)] + mata(540, 1180, 1000, d, z=0.6, fps=4.0)
    for k, y in enumerate((880, 1050, 1250)):
        els.append(flecha([[60, y], [1020, y + 40]], 0.05 + k * 0.12, 0.5 + k * 0.12, "#dff6ffcc", 7, z=0.7))
    return P(ARRIBA, els, cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "EN LA CORRIENTE", "#141414", "#2ff3ffe6", 100, y=600)], sfx=[(0.1, "agua", -14)])


@v.plano(61, "casi no existe en ningún otro lugar: el río visto desde arriba y un anillo que lo señala")
def _(d):
    return P(DIA, [BG("bg_cano"), corriente(1000, 1900, 13), brillo(540, 1450, 360, "#ff4a5a", 0.45, 0.2, pulso=[0.15, 0.6]), senala(540, 1450, 0.2, d - 0.05, 300, ORO)],
             cam(1.1, 1.0, (540, 1300)), "corte", hud=[cap(0.15, d - 0.05, "CASI SOLO AQUÍ", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.2, "pop", -16)])


@v.plano(68, "con el sol, se pone roja: un rayo de sol cae y la mata verde se vuelve roja")
def _(d):
    t = max(0.5, d * 0.45)
    return P(ARRIBA, [BG("bg_cano_arriba")] + sol(840, 480, 110, 0.3) + [
                      flecha([[800, 600], [600, 950]], 0.05, 0.4, ORO, 12, z=0.5)]
             + [{**e, "keys": e["keys"] + [{"t": t, "op": 1}, {"t": t + 0.35, "op": 0}]} for e in mata(500, 1250, 950, d, z=0.6, verde=True, fps=2.0)]
             + [{**e, "keys": [{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.35, "op": 1}] + e["keys"][1:]} for e in mata(500, 1250, 950, d, z=0.61, fps=2.0)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "CON SOL: ROJA", "#ffffff", "#c8142ee6", 100, y=600)], sfx=[(t, "brillo", -14)])


@v.plano(74, "¿y los otros colores?: el río de arriba con las orillas amarillas y verdes que laten")
def _(d):
    return P(ARRIBA, [BG("bg_cano_arriba"), corriente(200, 1800, 9)], cam(1.15, 1.25, (300, 1100)), "corte",
             hud=[cap(0.1, d - 0.05, "¿Y LOS OTROS?", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(78, "la arena, el agua y la roca oscura: tres etiquetas que señalan cada color")
def _(d):
    def t(i): return max(0.05, v.w(i) - v.w(78))
    return P(DIA, [BG("bg_cano"), corriente(1000, 1900, 10),
                   rotulo(t(79), d - 0.05, "ARENA", tam=64, color="#141414", capsula="#e8c040e6", x=210, y=1240),
                   flecha([[210, 1280], [150, 1600]], t(79), t(79) + 0.3, "#e8c040", 6, z=0.8),
                   rotulo(t(81), d - 0.05, "AGUA", tam=64, color="#141414", capsula="#7ad8f0e6", x=560, y=1180),
                   flecha([[560, 1220], [560, 1420]], t(81), t(81) + 0.3, "#7ad8f0", 6, z=0.8),
                   rotulo(t(84), d - 0.05, "ROCA", tam=64, color="#ffffff", capsula="#141010e6", x=780, y=1240),
                   flecha([[800, 1280], [960, 1560]], t(84), t(84) + 0.3, "#ffffff", 6, z=0.8)],
             cam(1.0, 1.04, (540, 1300)), "corte", sfx=[(t(79), "pop", -18), (t(81), "pop", -18), (t(84), "pop", -18)])


@v.plano(86, "¿y cuándo se ve?: los doce meses en fila, apagados")
def _(d):
    return P(NEON, [BG("bg_cerebro")] + meses(d, 99), cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[cap(0.1, d - 0.05, "¿CUÁNDO?", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "tic", -18)])


MESES = ["E", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]


def meses(d, t_on=99.0, paso=0.12):
    """Doce cuadros de meses; de junio a noviembre se encienden en rojo a partir de t_on."""
    els = []
    for k, m in enumerate(MESES):
        x = 110 + (k % 6) * 172
        y = 960 + (k // 6) * 230
        on = 5 <= k <= 10
        ti = t_on + (k - 5) * paso
        els.append({"tipo": "forma", "forma": "redondeado", "ancho": 150, "alto": 190, "esquinas": 24, "relleno": "#2a2440", "x": x, "y": y, "z": 0.5})
        if on:
            els.append({"tipo": "forma", "forma": "redondeado", "ancho": 150, "alto": 190, "esquinas": 24, "relleno": "#e0203a", "x": x, "y": y, "z": 0.51,
                        "keys": [{"t": 0, "op": 0}, {"t": ti, "op": 0}, {"t": ti + 0.1, "op": 1}] + late(ti, 1, 0.08)})
        els.append(rotulo(0.0, d + 1, m, tam=64, color="#ffffff", x=x, y=y, fijo=True, sin_pop=True, hud=False, z=0.6))
    return els


@v.plano(90, "solo unos meses, de junio a noviembre: se encienden en rojo de junio a noviembre")
def _(d):
    t0 = max(0.1, v.w(97) - v.w(90) - 0.3)
    return P(NEON, [BG("bg_cerebro")] + meses(d, t0, 0.12), cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[cap(0.1, d - 0.05, "UNOS MESES", "#ffffff", "#c8142ee6", 110, y=600)], sfx=[(t0, "brillo", -16)])


@v.plano(100, "¿por qué tan poco?: el río rojo con un reloj de arena que gira")
def _(d):
    return P(["#ffb070", "#2a1408"], [BG("bg_amanecer"), OB("reloj_arena_a", 540, 1250, 420, z=0.6, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 180, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.1, d - 0.05, "¿POR QUÉ?", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(104, "con lluvias fuertes el agua es tan honda que no le llega la luz: llueve, el agua turbia sube y tapa las matas")
def _(d):
    t = max(0.8, d * 0.6)
    return P(GRIS, [BG("bg_cano_lluvia"), OB("nube_lluvia", 300, 330, 700, z=0.3, keys=[{"t": 0, "x": 250}, {"t": d, "x": 330}]),
                    OB("nube_lluvia", 850, 420, 600, z=0.31, keys=[{"t": 0, "x": 900}, {"t": d, "x": 820}]),
                    {**polvo("#cfe0f0", 120, (0, 300, 1080, 1900), 12, "lluvia"), "vel": [-60, 900], "tam": [2, 4]}]
             + mata(540, 1600, 900, d, z=0.5, fps=4.0)
             + [{"tipo": "forma", "forma": "rect", "ancho": 1300, "alto": 1300, "relleno": ["#8a6a4a", "#3a2810"], "op_relleno": 0.9, "x": 540, "y": 0, "z": 0.55,
                 "keys": [{"t": 0, "y": 2500}, {"t": t, "y": 1950, "ease": "suave"}]},
                flecha([[960, 1700], [960, 1100]], 0.1, t, CIAN, 10, z=0.7)],
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "SIN LUZ", "#ffffff", "#141414e6", 120, y=600)], sfx=[(0.1, "agua", -14), (0.3, "rumor", -18)], energia=0.4)


@v.plano(118, "¿y en la sequía? casi no queda río: el cauce seco bajo el sol y las matas oscuras")
def _(d):
    return P(["#6aa8d8", "#141010"], [BG("bg_cano_seco")] + sol(820, 300, 90, 0.1)
             + [{**e, "keys": e["keys"] + [{"t": 0, "op": 0.0}]} for e in []]
             + [OB("macarenia_sola", 300, 1700, 500, z=0.5, keys=[{"t": 0, "op": 0.6}, {"t": d, "op": 0.35}])],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "SEQUÍA", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "rumor", -20)], energia=0.3)


@v.plano(126, "para entrar piden no llevar protector solar ni repelente: los dos se tachan junto a la viajera")
def _(d):
    t = min(0.8, d * 0.4)
    return P(DIA, [BG("bg_cano"), PZ("turista", 820, SC + 40, 640, z=0.5),
                   OB("protector", 260, 1150, 220, z=0.6, keys=aparece(0.05, 0.3)), OB("spray", 520, 1150, 220, z=0.6, keys=aparece(0.25, 0.3))]
             + tacha(260, 1150, t, 140) + tacha(520, 1150, t + 0.25, 140),
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "PROHIBIDO", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(t, "zap", -16), (t + 0.25, "zap", -16)])


@v.plano(135, "los químicos la dañan: gotas que caen sobre la mata y se apaga")
def _(d):
    els = [BG("bg_cano_arriba")] + [{**e, "keys": e["keys"] + [{"t": d * 0.4, "op": e["keys"][0]["op"]}]} for e in []]
    els += [OB("macarenia_sola", 540, 1250, 900, z=0.6, keys=[{"t": 0, "op": 1}, {"t": d, "op": 0.45, "ease": "suave"}])]
    for k, x in enumerate((420, 560, 680)):
        els.append({"tipo": "forma", "forma": "elipse", "ancho": 26, "alto": 40, "relleno": "#d8f060", "x": x, "y": 700, "z": 0.7,
                    "keys": [{"t": 0, "y": 600 + k * 40}, {"t": 0.4 + k * 0.1, "y": 1150, "ease": "entrada"}, {"t": 0.45 + k * 0.1, "op": 0}]})
    return P(ARRIBA, els, cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "LA DAÑAN", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.4, "agua", -18)])


@v.plano(139, "¿lo pondrías en tu lista? (bucle): el río rojo y la mata enorme, como al principio")
def _(d):
    return P(DIA, [BG("bg_cano"), corriente(1000, 1900, 2)] + mata(560, 1560, 1250, d, z=0.6, fps=3.0, keys=[{"t": 0, "y": 1640}, {"t": d, "y": 1560, "ease": "suave"}]),
             cam(1.0, 1.12, (540, 1300)), "corte", sfx=[(0.1, "agua", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1050), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(51, "micro: la fronda de cerca")(micro(ARRIBA, lambda d: [BG("bg_cano_arriba")] + mata(700, 1300, 2000, d, fps=4.0), sfx="brillo", foco=(600, 1000)))
v.plano(97, "micro: junio")(micro(NEON, lambda d: [BG("bg_cerebro")] + meses(d, 0.0, 0.0), "JUN – NOV", "#ffffff", "#c8142ee6", "tic", foco=(540, 1100)))
v.plano(115, "micro: sin luz, la mata a oscuras")(micro(GRIS, lambda d: [BG("bg_cano_lluvia")] + mata(540, 1100, 1300, d, fps=5.0, z=0.5)
                                                       + [{"tipo": "forma", "forma": "rect", "ancho": 1400, "alto": 2200, "relleno": "#3a2810", "op_relleno": 0.7, "x": 540, "y": 960, "z": 0.6}],
                                                       sfx="agua", foco=(540, 1100)))
v.plano(133, "micro: el repelente de cerca")(micro(DIA, lambda d: [BG("bg_cano"), OB("spray", 540, 1100, 520, z=0.6)] + tacha(540, 1100, 0.05, 230), sfx="zap", foco=(540, 1100)))

golpes(v, n=7, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-d-03-cano-cristales", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1303, "db": -13},
            claves=["río", "rojo", "vivo", "Macarena", "Colombia", "amarillo", "verde", "azul", "negro", "cinco", "colores", "Caño", "Cristales",
                    "pintura", "algas", "planta", "Macarenia", "clavigera", "rocas", "sol", "roja", "arena", "agua", "roca", "meses", "junio",
                    "noviembre", "lluvias", "luz", "sequía", "protector", "repelente", "dañan"],
            ep_extra={"sfx_bajo_voz": True})
