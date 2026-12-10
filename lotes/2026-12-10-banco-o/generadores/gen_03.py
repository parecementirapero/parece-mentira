"""03 · El chocolate se bebía (y el cacao era dinero): mayas y mexicas, bebida amarga y espumosa con chile; a Europa en el siglo XVI;
la primera tableta en 1847 — método denso, estilo del vídeo largo. EXPERIMENTO del lote: gancho de paradoja («Se bebían el dinero.»).
Lote 2026-12-10-banco-o. Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210o as C  # noqa: E402
from comun_1210o import *  # noqa: E402,F401,F403
import ilus_1210o  # noqa: E402

SVG = ilus_1210o.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
DIA = ["#5aa0d8", "#c8a878"]
CALIDO = ["#3a1a0a", "#1a0a04"]
MAR = ["#5aa0d8", "#0c3a6a"]
CIAN, MAG, LIMA, ORO, ROJO, CACAO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d", "#a8622e"
TI = C.SUELO["bg_tianguis"]
FO = C.SUELO["bg_fogon"]



_P = P


def P(fondo, els, *a, **k):
    """Como P, con ambiente: motas de luz que flotan (densidad: siempre algo moviéndose)."""
    return _P(fondo, list(els) + [polvo("#fff4e0", 18, (0, 350, 1080, 1650), 21)], *a, **k)

def vaso(x, y, alto, z=0.5, keys=None):
    """Vaso de cacao posado: (x, base) y alto en pantalla."""
    return PZ("vaso_cacao", x, y, alto, z=z, keys=keys, pie=30)


def lluvia_semillas(x, y_fin, n, t0, paso, ancho=130, dx=110, z=0.6, y0=300):
    out = []
    for i in range(n):
        ti = t0 + i * paso
        xx = x + ((i % 3) - 1) * dx * 0.5
        out.append(OB("semilla_cacao", xx, y_fin, ancho, z=z + i * 0.005,
                      keys=[{"t": 0, "op": 0, "y": y0, "rot": 0}, {"t": ti, "op": 1, "y": y0, "rot": 0}, {"t": ti + 0.35, "y": y_fin, "rot": 160 + i * 30, "ease": "entrada"},
                            {"t": ti + 0.37, "op": 0}]))
    return out


@v.plano(0, "gancho: el vaso de chocolate enorme con espuma; caen semillas de cacao (las monedas) dentro y salpica")
def _(d):
    els = [BG("bg_tianguis"), brillo(540, 820, 360, ORO, 0.45, 0.4, pulso=[0.25, 0.5]),
           vaso(540, 1560, 1250, z=0.5, keys=arranque(540, 1560 - 625 + 30 * 1250 / 800, d, "abajo", 200, 20))]
    els += lluvia_semillas(540, 830, 6, 0.0, 0.2, 170, 160, y0=250)
    return P(DIA, els, cam(1.1, 1.0, (540, 1000)), vineta=0.4,
             sfx=[(0.0, "whoosh", -14), (0.35, "agua", -16), (0.55, "agua", -18), (0.75, "agua", -16), (0.95, "agua", -18)])


@v.plano(4, "sus monedas eran semillas de cacao: las monedas de oro se convierten en un montón de semillas")
def _(d):
    t = max(0.45, d * 0.35)
    els = [BG("bg_tianguis"), OB("monedas_oro", 540, 1100, 600, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t - 0.05, "op": 1}, {"t": t, "op": 0}])]
    for i, (x, y) in enumerate(((400, 1180), (540, 1200), (680, 1180), (470, 1080), (610, 1080), (540, 980))):
        els.append(OB("semilla_cacao", x, y, 220, z=0.52 + i * 0.01, keys=[{"t": 0, "op": 0}, {"t": t - 0.05, "op": 0}, {"t": t, "op": 1, "escala": 0.6}, {"t": t + 0.3, "escala": 1.0, "ease": "elastico"}]))
    els.append(brillo(540, 1100, 300, ORO, 0.5, 0.45, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}]))
    return P(DIA, els, cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "MONEDAS DE CACAO", "#141414", "#ffd23fe6", 96, y=600)], sfx=[(t, "brillo", -16)])


@v.plano(10, "hace quinientos años, en lo que hoy es México: el mercado junto al lago y los volcanes")
def _(d):
    return P(DIA, [BG("bg_xochimilco", z=0.05), polvo("#fff8e0", 20, (0, 400, 1080, 1500), 4)],
             cam(1.0, 1.1, (540, 1000), (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 500, max(0.6, d * 0.45), " AÑOS", contar_prefijo="+", tam=120, color="#141414", capsula="#ffd23fe6", y=600),
                  contexto(0.35, d - 0.05, "MÉXICO")],
             sfx=[(0.1, "whoosh", -18), (0.3, "subida", -20)])


@v.plano(19, "con treinta semillas comprabas un conejo: las semillas se cuentan en filas y el conejo salta")
def _(d):
    els = [BG("bg_tianguis")]
    for i in range(30):
        fila, col = divmod(i, 6)
        x, y = 260 + col * 112, 980 + fila * 70
        ti = 0.03 + i * min(0.03, d / 60)
        els.append(OB("semilla_cacao", x, y, 100, z=0.5 + fila * 0.01, keys=[{"t": 0, "op": 0, "escala": 0.3}, {"t": ti, "op": 0, "escala": 0.3}, {"t": ti + 0.12, "op": 1, "escala": 1.0, "ease": "elastico"}]))
    els.append(PZ("conejo", 820, TI + 40, 380, z=0.6, keys=[{"t": 0, "x": 1200}, {"t": max(0.7, d * 0.5), "x": 820, "ease": "rebote"}]))
    return P(DIA, els, cam(1.0, 1.05, (560, 1150)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 30, max(0.6, d * 0.4), " SEMILLAS", tam=110, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "tic", -20), (0.3, "tic", -20), (0.5, "tic", -20), (max(0.7, d * 0.5), "pop", -16)])


@v.plano(25, "y con esas mismas semillas preparaban el chocolate: la mazorca abierta y sus semillas")
def _(d):
    return P(CALIDO, [BG("bg_selva"), PZ("arbol_cacao", 250, C.SUELO["bg_selva"], 1000, z=0.35, pie=30),
                      OB("mazorca_abierta", 620, 1150, 760, z=0.5, keys=aparece(0.0, 0.4) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": 4}])],
             cam(1.0, 1.06, (560, 1100)), "corte", hud=[cap(0.3, d - 0.05, "CHOCOLATE", "#ffffff", "#8a4a22e6", 120, y=600)], sfx=[(0.1, "pop", -18), (0.4, "brillo", -18)])


@v.plano(33, "pero no era una tableta dulce: la tableta aparece y se tacha")
def _(d):
    return P(CALIDO, [BG("bg_fogon"), OB("tableta", 540, 1100, 760, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": 0}, {"t": d, "rot": -5}])] + tacha(540, 1100, 0.45, 260),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "¿TABLETA? NO", "#ffffff", "#ff3d3de6", 100, y=600)], sfx=[(0.45, "zap", -16)])


@v.plano(39, "era una bebida: el vaso con espuma, con un brillo")
def _(d):
    return P(DIA, [BG("bg_tianguis_tarde"), brillo(540, 900, 300, ORO, 0.5, 0.4, pulso=[0.25, 0.6]), vaso(540, 1500, 1000, keys=aparece(0.0, 0.35))],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "UNA BEBIDA", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.1, "agua", -16)])


@v.plano(42, "mayas y mexicas molían el cacao: el metate con la piedra que muele y el polvo marrón")
def _(d):
    ks, t = [{"t": 0, "x": 540}], 0.1
    while t < d:
        ks += [{"t": round(t, 3), "x": 560, "ease": "suave"}, {"t": round(t + 0.2, 3), "x": 520, "ease": "suave"}]
        t += 0.4
    return P(DIA, [BG("bg_tianguis"), PZ("metate", 540, TI, 560, z=0.5, keys=ks, pie=20), polvo("#6a3218", 24, (300, 1050, 800, 1300), 5),
                   OB("semilla_cacao", 400, 1060, 110, z=0.55), OB("semilla_cacao", 700, 1080, 110, z=0.55)],
             cam(1.1, 1.18, (540, 1200)), "corte", hud=[cap(0.05, d - 0.03, "MAYAS Y MEXICAS", "#141414", "#ffd23fe6", 96, y=600)],
             sfx=[(0.1, "roce", -16), (0.5, "roce", -16), (0.9, "roce", -16)])


@v.plano(48, "y lo mezclaban con agua, maíz y chile: el agua, la mazorca y el chile caen en el vaso")
def _(d):
    paso = max(0.25, d / 5)
    els = [BG("bg_fogon"), vaso(540, FO, 900)]
    for i, (n, w) in enumerate((("gota", 140), ("mazorca_maiz", 170), ("chile", 300))):
        ti = 0.05 + i * paso
        els.append(OB(n, 540 + (i - 1) * 60, 900, w, z=0.6, keys=[{"t": 0, "op": 0, "y": 320, "rot": 0}, {"t": ti, "op": 1, "y": 320}, {"t": ti + 0.4, "y": 820, "rot": 40, "ease": "entrada"}, {"t": ti + 0.42, "op": 0}]))
    return P(DIA, els, cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "AGUA, MAÍZ, CHILE", "#141414", "#ff8a2ae6", 92, y=600)],
             sfx=[(0.45, "agua", -18), (0.45 + paso, "agua", -18), (0.45 + 2 * paso, "agua", -18)])


@v.plano(56, "a veces con miel: el cuenco de miel que gotea")
def _(d):
    return P(DIA, [BG("bg_selva"), PZ("miel", 540, C.SUELO["bg_selva"], 480, z=0.5, keys=aparece(0.0, 0.35), pie=20), brillo(540, 1220, 220, ORO, 0.5, 0.45, pulso=[0.3, 0.6])],
             cam(1.0, 1.08, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "MIEL", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.2, "agua", -20)])


@v.plano(60, "sabía amargo: el chile late junto al vaso y el gesto de amargo")
def _(d):
    return P(CALIDO, [BG("bg_fogon"), vaso(420, FO, 850, keys=late(0.1, 2, 0.05, 0.3)), OB("chile", 780, 1000, 380, z=0.55, keys=late(0.2, 2, 0.12, 0.3) + [{"t": 0, "rot": -20}])],
             cam(1.0, 1.06, (560, 1100)), "corte", hud=[cap(0.1, d - 0.05, "AMARGO", "#ffffff", "#ff3d3de6", 130, y=600)], sfx=[(0.1, "golpe", -18)])


@v.plano(62, "¿y lo mejor? la espuma: la cámara sube a la espuma, que burbujea")
def _(d):
    return P(DIA, [BG("bg_tianguis"), vaso(540, 1900, 1500, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                   polvo("#fff4e0", 30, (300, 600, 780, 900), 7, "burbujas"), brillo(540, 760, 260, "#fff4e0", 0.5, 0.6, pulso=[0.2, 0.5])],
             cam(1.0, 1.1, (540, 900)), "corte", hud=[cap(0.15, d - 0.05, "¿LO MEJOR?", "#141414", "#ff3df2e6", 110, y=600), amarillo(0.45, d - 0.03, "ESPUMA", y=1130, tam=110, color="#fff4e0")],
             sfx=[(0.2, "agua", -18), (0.6, "brillo", -16)])


@v.plano(67, "la sacaban pasándolo de un vaso a otro: la mujer vierte el chocolate desde lo alto")
def _(d):
    return P(DIA, [BG("bg_tianguis")] + flip(["maya_vierte_a", "maya_vierte_b"], d, 6.0, base=lambda n: PZ(n, 540, TI + 60, 1100, z=0.5)),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "DE VASO A VASO", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.1, "agua", -16), (0.6, "agua", -18)])


@v.plano(75, "una y otra vez: el chorro de cerca, que cae una y otra vez")
def _(d):
    return P(DIA, [BG("bg_tianguis")] + flip(["maya_vierte_a", "maya_vierte_b"], d, 8.0, base=lambda n: PZ(n, 540, TI + 600, 2200, z=0.5)),
             cam(1.0, 1.05, (500, 900)), "corte", hud=[cap(0.1, d - 0.05, "¡OTRA VEZ!", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.1, "agua", -16), (0.4, "agua", -16)])


@v.plano(79, "los nobles lo tomaban en copas decoradas: el noble con su tocado de plumas y su copa")
def _(d):
    return P(CALIDO, [BG("bg_tianguis_tarde"), OB("noble", 470, 1150, 1100, z=0.5, keys=arranque(470, 1150, d, "izquierda", 120, 15)),
                      PZ("copa_noble", 860, 1560, 420, z=0.6, keys=aparece(0.3, 0.35), pie=20)],
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.15, d - 0.05, "NOBLES", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.3, "ding", -18)])


@v.plano(84, "copas decoradas, después de comer: la copa pintada, de cerca, que gira un poco")
def _(d):
    return P(CALIDO, [BG("bg_tianguis_tarde"), PZ("copa_noble", 540, 1500, 900, z=0.5, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 4}], pie=20),
                      brillo(540, 900, 300, ORO, 0.4, 0.45, pulso=[0.3, 0.6])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "COPAS DECORADAS", "#141414", "#ffd23fe6", 92, y=600)], sfx=[(0.2, "brillo", -18)])


@v.plano(89, "valía tanto que había falsificadores: una semilla bajo sospecha, con un anillo rojo")
def _(d):
    return P(CALIDO, [BG("bg_fogon"), OB("semilla_cacao", 540, 1100, 600, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": 0}, {"t": d, "rot": 10}]),
                      senala(540, 1100, 0.3, d - 0.05, 330, ROJO)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.05, d - 0.03, "FALSIFICADORES", "#ffffff", "#ff3d3de6", 92, y=600)], sfx=[(0.3, "zap", -16)])


@v.plano(94, "vaciaban las semillas y las rellenaban de arena: la semilla se abre y sale arena")
def _(d):
    t = max(0.4, d * 0.3)
    return P(CALIDO, [BG("bg_fogon"), OB("semilla_cacao", 540, 1100, 600, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t - 0.05, "op": 1}, {"t": t, "op": 0}]),
                      OB("semilla_hueca", 540, 1120, 760, z=0.5, keys=[{"t": 0, "op": 0}, {"t": t - 0.05, "op": 0}, {"t": t, "op": 1, "escala": 0.8}, {"t": t + 0.3, "escala": 1.0, "ease": "elastico"}]),
                      polvo("#e0c080", 40, (380, 1000, 700, 1300), 9)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(t, d - 0.05, "ARENA", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(t, "golpe", -16), (t + 0.1, "roce", -18)])


@v.plano(102, "¿y en Europa?: un barco de vela cruza el océano")
def _(d):
    return P(MAR, [BG("bg_mar_abierto"), OB("bergantin", 540, 900, 780, z=0.5, keys=[{"t": 0, "x": 760, "rot": -2}, {"t": d, "x": 460, "rot": 2, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 950)), "corte", hud=[cap(0.05, d - 0.03, "¿EUROPA?", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "ola", -16)])


@v.plano(105, "llegó con los españoles en el siglo dieciséis: el barco navega y llega con su carga de cacao")
def _(d):
    return P(MAR, [BG("bg_mar_abierto"), OB("bergantin", 540, 900, 900, z=0.5, keys=[{"t": 0, "x": 700}, {"t": d, "x": 400, "ease": "suave"}] + flota(d, 10, 900, 1.6)),
                   flecha([[980, 1300], [640, 1300], [180, 1300]], 0.2, max(0.6, d * 0.6), CIAN, 9, disc=[26, 14], z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "SIGLO XVI", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "ola", -18), (0.4, "trazo", -20)])


@v.plano(113, "y allí le echaron azúcar y canela: el azúcar y la canela caen en el vaso, en una cocina")
def _(d):
    els = [BG("bg_fogon"), vaso(540, FO, 850),
           OB("azucar", 480, 700, 300, z=0.6, keys=[{"t": 0, "op": 0, "y": 350}, {"t": 0.05, "op": 1}, {"t": 0.5, "y": 720, "ease": "entrada"}, {"t": 0.52, "op": 0}]),
           OB("canela", 640, 700, 340, z=0.6, keys=[{"t": 0, "op": 0, "y": 350, "rot": 0}, {"t": 0.3, "op": 1, "y": 350}, {"t": 0.8, "y": 760, "rot": 60, "ease": "entrada"}, {"t": 0.82, "op": 0}])]
    return P(CALIDO, els, cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "AZÚCAR Y CANELA", "#141414", "#ffd23fe6", 96, y=600)], sfx=[(0.5, "agua", -18), (0.8, "agua", -18)])


@v.plano(120, "la primera tableta no llegó hasta mil ochocientos cuarenta y siete: la tableta cae y el año cuenta")
def _(d):
    return P(CALIDO, [BG("bg_fogon"), OB("tableta", 540, 1150, 800, z=0.5, keys=cae(0.1, 0.6, 500, 1150) + [{"t": 0, "rot": -8}, {"t": d, "rot": 3}])],
             cam(1.0, 1.06, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 1500, 1847, max(0.8, d * 0.6), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600),
                  contexto(0.4, d - 0.05, "PRIMERA TABLETA")],
             sfx=[(0.4, "golpe", -16), (0.6, "tic", -18)])


@v.plano(131, "¿tú lo tomarías con chile? (bucle): el vaso enorme y un chile que cae dentro")
def _(d):
    return P(DIA, [BG("bg_tianguis"), brillo(540, 820, 360, ORO, 0.45, 0.4, pulso=[0.25, 0.5]), vaso(540, 1560, 1250),
                   OB("chile", 560, 830, 360, z=0.6, keys=[{"t": 0, "op": 1, "y": 300, "rot": -30}, {"t": 0.5, "y": 820, "rot": 40, "ease": "entrada"}, {"t": 0.52, "op": 0}])] +
             lluvia_semillas(540, 830, 3, 0.6, 0.25, 170, 160, y0=250),
             cam(1.0, 1.08, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "¿CON CHILE?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.5, "agua", -16), (0.9, "agua", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(9, "micro: una semilla de cacao, de cerca")(micro(DIA, lambda d: [BG("bg_tianguis"), OB("semilla_cacao", 540, 1100, 700, z=0.5, keys=[{"t": 0, "rot": -6}, {"t": d, "rot": 6}])], None, sfx="tic", foco=(540, 1100)))
v.plano(24, "micro: el conejo, de cerca")(micro(DIA, lambda d: [BG("bg_tianguis"), OB("conejo", 540, 1150, 800, z=0.5, keys=[{"t": 0, "y": 1170}, {"t": d, "y": 1140}])], None, sfx="pop", foco=(620, 1050)))
v.plano(66, "micro: la espuma, de cerca")(micro(DIA, lambda d: [BG("bg_tianguis"), vaso(540, 2300, 2000), polvo("#fff4e0", 30, (200, 500, 880, 900), 8, "burbujas")], None, sfx="agua", foco=(540, 800)))
v.plano(101, "micro: la arena dentro de la semilla")(micro(CALIDO, lambda d: [BG("bg_fogon"), OB("semilla_hueca", 540, 1100, 1000, z=0.5)], None, sfx="roce", foco=(540, 1200)))

golpes(v, n=7, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-o-03-el-chocolate-se-bebia", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1262, "db": -13},
            claves=["bebían", "dinero", "monedas", "semillas", "cacao", "quinientos", "México", "treinta", "conejo", "chocolate", "tableta",
                    "bebida", "Mayas", "mexicas", "agua", "maíz", "chile", "miel", "amargo", "espuma", "vaso", "nobles", "copas",
                    "falsificadores", "arena", "Europa", "españoles", "dieciséis", "azúcar", "canela", "ochocientos"],
            ep_extra={"sfx_bajo_voz": True})
