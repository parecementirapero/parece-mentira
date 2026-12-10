"""01 · Marte está oxidado (su rojo es óxido de hierro; el cielo de día es color caramelo) — método denso, estilo del vídeo largo.
Lote 2026-12-10-banco-f. Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210f as C  # noqa: E402
from comun_1210f import *  # noqa: E402,F401,F403
import ilus_1210f  # noqa: E402

SVG = ilus_1210f.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
OXI = ["#2a1006", "#6a2a12"]
CARA = ["#c89a6a", "#7a4a2a"]
GRIS = ["#1a1a1e", "#3a3a40"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
OXIDO = "#e0702ee6"


def marte(x, y, ancho, d, keys=None, z=0.45, giro=-4):
    return {**OB("marte_liso", x, y, ancho, z=z, keys=list(keys or [])), "anim": {"girar": giro}}


def polvo_rojo(n=50, area=(0, 500, 1080, 1500), sem=1, color="#f0a070"):
    p = polvo(color, n, area, sem)
    p["vel"] = [40, -6]
    p["tam"] = [3, 8]
    return p


S_MARTE = C.SUELO["bg_marte"]


@v.plano(0, "gancho: Marte enorme gira y una ola de óxido naranja lo recorre mientras vuelan escamas de óxido")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo"), brillo(540, 1080, 620, "#ff8a3a", 0.45, 0.3, pulso=[0.15, 0.9]),
                     marte(540, 1080, 960, d, keys=arranque(540, 1080, d, "abajo", 240, 30), giro=-8),
                     {"tipo": "forma", "forma": "elipse", "ancho": 980, "alto": 980, "relleno": "#ff7a2a", "op_relleno": 0.0, "grosor": 26, "borde": "#ffb060",
                      "x": 540, "y": 1080, "z": 0.5, "keys": [{"t": 0, "escala": 0.6, "op": 0.9}, {"t": min(0.8, d * 0.5), "escala": 1.12, "op": 0, "ease": "salida"}]},
                     polvo_rojo(60, (60, 600, 1020, 1560), 3, "#ff9a4a")],
             cam(1.12, 1.0, (540, 1080)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.25, "golpe", -13), (0.1, "rumor", -20)])


@v.plano(3, "su rojo es óxido de hierro: una roca con hierro, de cerca, se cubre de manchas de óxido")
def _(d):
    return P(OXI, [BG("bg_marte"), OB("mineral_hierro", 540, 1100, 860, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": -3}, {"t": d, "rot": 3}]),
                   brillo(540, 1080, 380, "#ff8a3a", 0.5, 0.55, keys=[{"t": 0, "op": 0}, {"t": d * 0.5, "op": 1}]),
                   polvo_rojo(30, (200, 800, 880, 1300), 5)],
             cam(1.0, 1.08, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "ÓXIDO DE HIERRO", "#141414", OXIDO, 96, y=600)],
             sfx=[(0.05, "whoosh", -16), (0.35, "golpe", -18)])


@v.plano(9, "como el de una bici vieja que se queda fuera: la bici oxidada rueda despacio y se para en el jardín")
def _(d):
    s = 1400   # suelo de bg_paisaje_dia (banco 2026-12-09-f)
    return P(["#6fb6e8", "#3a6a2a"], [BG("bg_paisaje_dia"), PZ("bici_oxidada", 540, s + 140, 520, z=0.5, pie=30,
                                                         keys=[{"t": 0, "x": 260}, {"t": min(0.9, d * 0.6), "x": 540, "ease": "salida"}, {"t": d, "rot": 1.5}]),
                                      polvo("#ffe6c0", 20, (200, 1200, 900, 1500), 7)],
             cam(1.0, 1.05, (540, 1250)), "corte", hud=[cap(0.1, d - 0.05, "COMO UNA BICI VIEJA", "#141414", "#ffd23fe6", 86, y=600)],
             sfx=[(0.1, "whoosh", -18), (0.7, "tic", -18)])


@v.plano(19, "sus rocas tienen mucho hierro: piedras en el suelo de Marte; destellos metálicos en ellas")
def _(d):
    s = S_MARTE + 260
    return P(CARA, [BG("bg_marte"), PZ("pedrusco", 300, s, 300, z=0.45, keys=aparece(0.05, 0.3)), PZ("roca_marte", 700, s + 60, 380, z=0.5, keys=aparece(0.15, 0.3)),
                    PZ("mineral_hierro", 520, s + 200, 360, z=0.55, keys=aparece(0.25, 0.3))]
             + [brillo(x, y, 60, "#e8f0ff", 0.8, 0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}, {"t": t + 0.25, "op": 0}]) for x, y, t in ((300, s - 160, 0.5), (700, s - 120, 0.8), (520, s + 40, 1.1))],
             cam(1.0, 1.05, (540, s - 60)), "corte", hud=[cap(0.3, d - 0.05, "HIERRO", "#141414", "#c8d0dce6", 120, y=600)], sfx=[(0.5, "brillo", -18), (0.8, "brillo", -20)])


@v.plano(24, "hace miles de millones de años: Marte joven, con mares azules, girando")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo"), marte(540, 1100, 880, d, keys=[{"t": 0, "escala": 0.92}, {"t": d, "escala": 1.0}], giro=-6),
                     {"tipo": "forma", "forma": "elipse", "ancho": 520, "alto": 300, "relleno": "#2a7ad0", "op_relleno": 0.65, "x": 470, "y": 1180, "z": 0.5, "desenfoque": 18,
                      "keys": [{"t": 0, "op": 0, "escala": 0.6}, {"t": 0.4, "op": 1, "escala": 1.0, "ease": "salida"}]},
                     {"tipo": "forma", "forma": "elipse", "ancho": 300, "alto": 160, "relleno": "#3a8ae0", "op_relleno": 0.6, "x": 690, "y": 920, "z": 0.5, "desenfoque": 14,
                      "keys": [{"t": 0, "op": 0}, {"t": 0.6, "op": 1}]}],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "MARTE JOVEN", "#141414", "#2ff3ffe6", 110, y=600)],
             sfx=[(0.1, "whoosh", -18), (0.4, "agua", -20)])


@v.plano(30, "con agua y oxígeno: una gota y dos bolas de oxígeno vuelan hacia una bola gris de hierro")
def _(d):
    t = min(0.8, d * 0.6)
    fe = {"tipo": "esfera", "radio": 150, "color": "#9aa0a8", "color2": "#4a4e54", "textura": "lisa", "x": 540, "y": 1100, "z": 0.5, "keys": aparece(0.0, 0.3)}
    o1 = {"tipo": "esfera", "radio": 80, "color": "#ff5a4a", "color2": "#a01a1a", "textura": "lisa", "z": 0.55, "keys": lanza(0.1, t, (120, 700), (390, 990))}
    o2 = {"tipo": "esfera", "radio": 80, "color": "#ff5a4a", "color2": "#a01a1a", "textura": "lisa", "z": 0.55, "keys": lanza(0.2, t, (960, 700), (690, 990))}
    return P(OXI, [BG("bg_espacio_polvo"), fe, o1, o2, OB("mol_agua", 540, 1480, 300, z=0.55, keys=lanza(0.05, t, (540, 1800), (540, 1330)))],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "AGUA + OXÍGENO", "#141414", "#2ff3ffe6", 100, y=600)],
             sfx=[(0.1, "whoosh", -18), (t, "pop", -16)])


@v.plano(34, "ese hierro se oxidó: la bola gris se vuelve naranja óxido y la roca se tiñe de rojo")
def _(d):
    t = min(0.35, d * 0.3)
    return P(OXI, [BG("bg_marte"),
                   OB("pedrusco", 540, 1120, 760, z=0.45, keys=[{"t": 0, "op": 1}, {"t": t * 0.5, "op": 0}]),
                   OB("mineral_hierro", 540, 1120, 800, z=0.46, keys=[{"t": 0, "op": 0, "escala": 0.95}, {"t": t, "op": 1, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                   brillo(540, 1100, 420, "#ff7a2a", 0.6, 0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}, {"t": d, "op": 0.4}]),
                   polvo_rojo(40, (150, 800, 930, 1400), 9)],
             cam(1.0, 1.06, (540, 1120)), "corte", hud=[cap(0.25, d - 0.05, "SE OXIDÓ", "#141414", OXIDO, 120, y=600)], sfx=[(0.1, "zap", -18), (t, "brillo", -16)])


@v.plano(38, "el viento lo fue moliendo hasta hacerlo polvo: rachas que arrancan polvo de la roca, que se hace pequeña")
def _(d):
    s = C.SUELO["bg_valles"]
    return P(CARA, [BG("bg_valles"), PZ("mineral_hierro", 560, s + 80, 560, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 0.82, "ease": "suave"}]),
                    polvo_rojo(70, (300, s - 400, 1080, s), 11, "#f0a070")]
             + lineas_vel(260, s - 300, 3, "#fff2e0cc") + lineas_vel(380, s - 120, 4, "#fff2e0cc") + lineas_vel(200, s - 500, 5, "#fff2e0cc"),
             cam(1.0, 1.06, (540, s - 200), temblor=2), "corte", hud=[cap(0.2, d - 0.05, "VIENTO", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.05, "rumor", -14), (0.4, "whoosh", -18)], energia=0.7)


@v.plano(47, "y lo repartió por todo el planeta: Marte gira y una neblina naranja lo envuelve; flechas alrededor")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo"), marte(540, 1100, 840, d, giro=-12),
                     brillo(540, 1100, 520, "#ff8a3a", 0.55, 0.5, keys=[{"t": 0, "op": 0}, {"t": d * 0.6, "op": 1}]),
                     flecha([[160, 1100], [300, 700], [700, 640], [930, 900]], 0.1, max(0.6, d * 0.6), ORO, 10, z=0.6),
                     flecha([[930, 1250], [760, 1540], [340, 1560], [150, 1300]], 0.3, max(0.8, d * 0.7), ORO, 10, z=0.6)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "TODO EL PLANETA", "#141414", OXIDO, 100, y=600)], sfx=[(0.1, "whoosh", -16)])


@v.plano(54, "¿y cuánto mide esa capa roja?: el suelo de Marte en corte, con la capa roja arriba que late")
def _(d):
    return P(GRIS, [BG("bg_marte"), OB("corte_suelo_marte", 540, 1250, 1200, z=0.45, keys=aparece(0.0, 0.35)),
                    senala(540, 840, 0.3, d - 0.05, 110, MAG)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¿CUÁNTO MIDE?", "#141414", "#ff3df2e6", 110, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(60, "en casi todas partes, solo unos milímetros: la capa roja de cerca, una regla al lado; casi no se ve")
def _(d):
    return P(GRIS, [BG("bg_marte"), OB("corte_suelo_marte", 540, 1800, 2600, z=0.45),
                    OB("regla_en", 760, 1000, 640, z=0.6, keys=[{"t": 0, "rot": 90, "x": 900, "op": 0}, {"t": 0.35, "x": 760, "op": 1, "ease": "salida"}]),
                    flecha([[300, 700], [300, 860]], 0.4, 0.8, CIAN, 10, z=0.7), flecha([[300, 1120], [300, 950]], 0.4, 0.8, CIAN, 10, z=0.7)],
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "UNOS MILÍMETROS", "#141414", "#2ff3ffe6", 96, y=600)], sfx=[(0.3, "trazo", -18)])


@v.plano(67, "en 2013: el robot entra rodando por el suelo de Marte")
def _(d):
    s = S_MARTE + 330
    return P(CARA, [BG("bg_marte"), PZ("rover_marte_a", 540, s, 620, z=0.5, pie=45, keys=[{"t": 0, "x": 120}, {"t": d, "x": 560, "ease": "suave"}]),
                    polvo_rojo(30, (0, s - 120, 600, s), 13)],
             cam(1.0, 1.05, (540, s - 200)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2013, max(0.6, d * 0.5), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "rumor", -20)])


@v.plano(71, "el robot Curiosity: el robot de cerca, gira el mástil de cámaras")
def _(d):
    s = S_MARTE + 420
    return P(CARA, [BG("bg_marte"), PZ("rover_marte_a", 500, s, 880, z=0.5, pie=45, keys=[{"t": 0, "x": 480}, {"t": d, "x": 510}]),
                    brillo(330, s - 790, 50, "#9ad0ff", 0.8, 0.55, pulso=[0.3, 0.6])],
             cam(1.0, 1.05, (540, s - 400)), "corte", hud=[cap(0.2, d - 0.05, "CURIOSITY", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.2, "senal", -18)])


@v.plano(74, "hizo un agujero de seis centímetros en una roca: el taladro vibra y salta polvo")
def _(d):
    s = S_MARTE + 330
    rx = 760
    base = lambda n: PZ(n, 440, s - 40, 620, z=0.5, pie=45, keys=vibra(0.2, d, 440, 3, 0.04))
    return P(CARA, [BG("bg_marte"), PZ("roca_marte", rx, s + 40, 360, z=0.45)] + flip(["rover_marte_a", "rover_marte_b"], d, 12, base=base)
             + [polvo("#a8a6a2", 18, (680, s - 140, 860, s - 60), 15)],
             cam(1.0, 1.06, (620, s - 160), temblor=2), "corte",
             hud=[contador(0.1, d - 0.05, 0, 6, max(0.5, d * 0.5), " CM", tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "zap", -16), (0.3, "rumor", -16)])


@v.plano(83, "y el polvo que salió era gris: la roca con el agujero de cerca y el montoncito gris")
def _(d):
    return P(GRIS, [BG("bg_marte"), OB("roca_agujero", 540, 1150, 1100, z=0.5, keys=[{"t": 0, "escala": 1.05}, {"t": d, "escala": 1.12}]),
                    senala(570, 1000, 0.3, d - 0.05, 150, CIAN), polvo("#c8c6c2", 20, (400, 900, 740, 1020), 17)],
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.2, d - 0.05, "GRIS", "#141414", "#c8c8c8e6", 140, y=600)], sfx=[(0.2, "golpe", -16)])


@v.plano(90, "por dentro, Marte no es rojo: el corte del suelo, una flecha atraviesa la capa roja y entra en la roca gris")
def _(d):
    return P(GRIS, [BG("bg_marte"), OB("corte_suelo_marte", 540, 1250, 1200, z=0.45),
                    flecha([[540, 820], [540, 1050], [540, 1450]], 0.1, max(0.6, d * 0.6), CIAN, 12, z=0.7)]
             + tacha(800, 1080, min(1.0, d * 0.7), 70),
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.2, d - 0.05, "NO ES ROJO", "#141414", "#c8c8c8e6", 120, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(96, "¿y su cielo?: la cámara sube por el paisaje de Marte hasta el cielo")
def _(d):
    return P(CARA, [BG("bg_marte"), polvo_rojo(40, (0, 300, 1080, 1500), 31, "#ffe0b0"), brillo(540, 600, 400, "#ffd0a0", 0.4, 0.2, pulso=[0.1, 1.0])], {"zoom": [1.35, 1.35], "foco": [[540, 1300], [540, 700]], "pan": [[0, 0], [0, 0]], "temblor": 0}, "corte",
             hud=[cap(0.02, d - 0.03, "¿Y EL CIELO?", "#141414", "#ff3df2e6", 110, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(99, "ese polvo oxidado también flota en el aire: remolinos de polvo naranja suben y flotan")
def _(d):
    s = C.SUELO["bg_valles"]
    return P(CARA, [BG("bg_valles"), PZ("remolino_polvo", 760, s, 700, z=0.45, keys=[{"t": 0, "x": 860, "op": 0}, {"t": 0.3, "op": 0.9}, {"t": d, "x": 700}]),
                    polvo_rojo(80, (0, 500, 1080, 1400), 19, "#f0b080"), polvo_rojo(40, (0, 600, 1080, 1300), 21, "#ffd0a0")],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.25, d - 0.05, "FLOTA EN EL AIRE", "#141414", OXIDO, 96, y=600)], sfx=[(0.1, "rumor", -18)])


@v.plano(107, "por eso, de día, el cielo de Marte no es azul: un cielo azul de la Tierra se tacha")
def _(d):
    return P(["#6fb6e8", "#3a6a2a"], [BG("bg_llanura")] + sol(800, 560, 120, 0.3) + tacha(540, 900, min(0.9, d * 0.55), 220),
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "NO ES AZUL", "#ffffff", "#2a6ad0e6", 120, y=600)], sfx=[(min(0.9, d * 0.55), "golpe", -16)])


@v.plano(117, "es de color caramelo: el cielo de Marte se enciende, color caramelo, con el Sol pequeño")
def _(d):
    return P(CARA, [BG("bg_marte"), brillo(540, 700, 520, "#ffc890", 0.5, 0.2, pulso=[0.1, 1.2]), polvo_rojo(40, (0, 400, 1080, 1100), 23, "#ffe0b0")],
             cam(1.08, 1.0, (540, 900)), "corte", hud=[cap(0.15, d - 0.05, "CARAMELO", "#ffffff", "#a8642ae6", 130, y=600)], sfx=[(0.15, "brillo", -16)])


@v.plano(122, "un planeta entero pintado por una capa de óxido de unos milímetros: Marte con su piel roja finísima marcada")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo"), marte(540, 1100, 900, d, giro=-6),
                     {"tipo": "forma", "forma": "elipse", "ancho": 900, "alto": 900, "relleno": "#ffffff", "op_relleno": 0, "grosor": 10, "borde": "#ffb060",
                      "x": 540, "y": 1100, "z": 0.6, "keys": [{"t": 0, "op": 0}, {"t": 0.4, "op": 1}], "anim": {"pulso": [0.02, 0.6]}}],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "SOLO POR FUERA", "#141414", OXIDO, 100, y=600)], sfx=[(0.3, "brillo", -18)], energia=0.5)


@v.plano(134, "¿lo sabías? (bucle): Marte enorme gira y vuelve la ola de óxido")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo"), brillo(540, 1080, 620, "#ff8a3a", 0.45, 0.3, pulso=[0.15, 0.9]), marte(540, 1080, 960, d, giro=-8,
                     keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]), polvo_rojo(50, (60, 600, 1020, 1560), 3, "#ff9a4a")],
             cam(1.0, 1.1, (540, 1080)), "corte", sfx=[(0.1, "whoosh", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(18, "micro: el óxido de la bici de cerca")(micro(["#6fb6e8", "#3a6a2a"], lambda d: [BG("bg_paisaje_dia"), OB("bici_oxidada", 540, 1100, 1400, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 2}]),
                                                                              polvo("#c8602a", 20, (300, 900, 800, 1300), 25)], sfx="tic", foco=(500, 1050)))
v.plano(46, "micro: polvo rojo de cerca")(micro(OXI, lambda d: [BG("bg_marte"), polvo_rojo(120, (0, 600, 1080, 1500), 27, "#f0a070"), polvo_rojo(60, (0, 700, 1080, 1400), 29, "#ffc090")],
                                                sfx="whoosh"))
v.plano(81, "micro: la broca de cerca")(micro(CARA, lambda d: [BG("bg_marte")] + flip(["rover_marte_a", "rover_marte_b"], d, 14, base=lambda n: OB(n, 300, 1000, 1500, z=0.5)),
                                              "6 CM", sfx="zap", foco=(700, 1150)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-f-01-marte-oxidado", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1210, "db": -13},
            claves=["Marte", "oxidado", "rojo", "óxido", "hierro", "bici", "rocas", "millones", "agua", "oxígeno", "oxidó", "viento", "polvo",
                    "planeta", "capa", "milímetros", "trece", "Curiosity", "agujero", "seis", "gris", "dentro", "cielo", "aire", "azul", "caramelo"],
            ep_extra={"sfx_bajo_voz": True})
