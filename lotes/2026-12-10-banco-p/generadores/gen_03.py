"""03 · Darvaza, «la puerta del infierno»: el cráter de gas que iba a arder unas semanas — método denso, estilo del vídeo largo.
Lote 2026-12-10-banco-p. EXPERIMENTO del lote: gancho de historia («Iba a arder unas semanas.»).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210p as C  # noqa: E402
from comun_1210p import *  # noqa: E402,F401,F403
import ilus_1210p  # noqa: E402

SVG = ilus_1210p.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NOCHE = ["#0a0e24", "#05030a"]
FUEGO = ["#3a120a", "#0a0402"]
DIA = ["#7ab4e0", "#c89a62"]
CIAN, MAG, LIMA, ORO, ROJO, NAR = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d", "#ff8a3a"
SK = C.SUELO["bg_karakum_dia"]


def amb(fondo=NOCHE):
    if fondo is DIA:
        return [polvo("#fff4d8", 24, (0, 600, 1080, 1700), 7)]
    return [polvo("#ffcf8a", 34, (0, 300, 1080, 1700), 8), brillo(540, 1200, 600, NAR, 0.35, 0.06)]


def crater(x, y, ancho, d, fps=8.0, keys=None, z=0.45):
    """El cráter ardiendo: los tres fotogramas de llamas alternan en seco."""
    return flip(["crater_fuego_a", "crater_fuego_b", "crater_fuego_c"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


def resplandor(x, y, r=520, z=0.5):
    return brillo(x, y, r, NAR, 0.55, z, pulso=[0.35, 0.75])


@v.plano(0, "gancho (historia): la antorcha cae dentro del cráter y las llamas estallan en grande")
def _(d):
    t = min(0.35, d * 0.3)
    els = [BG("bg_karakum_noche")] + crater(540, 1250, 1500, d, keys=arranque(540, 1250, d, "abajo", 200, 20))
    els += [OB("antorcha", 520, 700, 200, z=0.6, keys=[{"t": 0, "x": 380, "y": 420, "rot": -60}, {"t": t, "x": 520, "y": 1150, "rot": 40, "op": 1, "ease": "entrada"}, {"t": t + 0.05, "op": 0}]),
            brillo(540, 1200, 700, NAR, 0.8, 0.6, keys=[{"t": 0, "op": 0.3}, {"t": t, "op": 0.3}, {"t": t + 0.15, "op": 1}, {"t": d, "op": 0.6}])]
    return P(FUEGO, els + amb(), cam(1.15, 1.05, (540, 1150), temblor=2), vineta=0.4,
             sfx=[(0.0, "whoosh", -14), (t, "impacto", -12), (t + 0.05, "rumor", -14)], energia=0.85)


@v.plano(5, "y ardió durante décadas: las hojas del calendario salen volando del fuego")
def _(d):
    els = [BG("bg_karakum_noche")] + crater(540, 1350, 1300, d)
    for i in range(7):
        ti = 0.05 + i * min(0.12, d / 9)
        els.append(OB("calendario_hoja", 540, 1250, 220, z=0.6 + i * 0.01,
                      keys=[{"t": 0, "op": 0}, {"t": ti, "op": 1, "x": 540, "y": 1250, "rot": 0}, {"t": ti + 0.6, "x": 150 + (i * 137) % 800, "y": 600, "rot": -80 + i * 25, "op": 0, "ease": "salida"}]))
    return P(FUEGO, els + amb(), cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "DÉCADAS", "#ffffff", "#ff3d3de6", 130, y=600)],
             sfx=[(0.1, "roce", -18), (0.4, "roce", -18)])


@v.plano(9, "es Darvaza: el cráter ardiendo en medio de las dunas de noche, plano general")
def _(d):
    return P(NOCHE, [BG("bg_karakum_noche")] + crater(540, 1400, 1000, d, keys=[{"t": 0, "escala": 1.06}, {"t": d, "escala": 1.0}]) + [resplandor(540, 1350)] + amb(),
             cam(1.0, 1.08, (540, 1250)), "corte", hud=[cap(0.02, d - 0.03, "DARVAZA", "#141414", "#ff8a3ae6", 130, y=600)], sfx=[(0.15, "rumor", -18)])


@v.plano(11, "un cráter de unos setenta metros: una flecha de lado a lado mide el cráter")
def _(d):
    return P(NOCHE, [BG("bg_karakum_noche")] + crater(540, 1300, 1150, d) + [resplandor(540, 1300),
                     flecha([[60, 1060], [1020, 1060]], 0.15, 0.55, CIAN, 10, z=0.75), flecha([[1020, 1060], [60, 1060]], 0.15, 0.55, CIAN, 10, z=0.75)] + amb(),
             cam(1.0, 1.05, (540, 1200)), "corte",
             hud=[contador(0.15, d - 0.05, 0, 70, max(0.6, d * 0.5), " M", tam=130, color="#141414", capsula="#2ff3ffe6", y=600)], sfx=[(0.15, "trazo", -18), (0.5, "tic", -18)])


@v.plano(17, "en medio del desierto de Karakum, en Turkmenistán: llano de arena con el cráter humeando a lo lejos, la cámara se aleja")
def _(d):
    return P(DIA, [BG("bg_karakum_dia"), OB("crater_fuego_a", 540, 1180, 460, z=0.3), brillo(540, 1150, 220, NAR, 0.45, 0.35, pulso=[0.3, 0.7]),
                  brillo(560, 1000, 200, "#c8c0b8", 0.3, 0.36, keys=[{"t": 0, "y": 1080}, {"t": d, "y": 900}])] + amb(DIA),
             cam(1.15, 1.0, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "KARAKUM", "#141414", "#ffd23fe6", 120, y=600), contexto(0.9, d - 0.05, "TURKMENISTÁN")], sfx=[(0.1, "whoosh", -18)])


@v.plano(25, "la historia más contada dice así: el libro se abre")
def _(d):
    return P(FUEGO, [OB("libro_abierto", 540, 1100, 820, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": -3}, {"t": d, "rot": 2}]),
                     brillo(540, 1050, 360, ORO, 0.45, 0.4, pulso=[0.3, 0.7])] + amb(),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "LA HISTORIA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.15, "roce", -16)])


@v.plano(31, "en mil novecientos setenta y uno: la torre de perforación en el desierto")
def _(d):
    return P(DIA, [BG("bg_karakum_dia"), PZ("torre_perf", 600, SK, 1100, z=0.5, keys=aparece(0.0, 0.3))] + amb(DIA),
             cam(1.0, 1.05, (560, 1000)), "corte",
             hud=[contador(0.05, d - 0.05, 1900, 1971, max(0.6, d * 0.5), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "golpe", -18), (0.4, "tic", -20)])


@v.plano(37, "unos ingenieros soviéticos: el ingeniero junto a la torre, señalándola")
def _(d):
    return P(DIA, [BG("bg_karakum_dia"), PZ("torre_perf", 760, SK, 1000, z=0.4), PZ("ingeniero", 360, SK + 60, 820, z=0.5, keys=[{"t": 0, "x": 320}, {"t": d, "x": 380}])] + amb(DIA),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "INGENIEROS", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(40, "buscaban gas: moléculas de metano suben del suelo")
def _(d):
    els = [BG("bg_karakum_dia"), PZ("torre_perf", 540, SK, 900, z=0.4)]
    for i, x in enumerate((260, 540, 820)):
        els.append(OB("metano_mol", x, 1500, 230, z=0.6, keys=[{"t": 0, "y": 1650, "op": 0}, {"t": 0.1 + i * 0.12, "op": 1}, {"t": d, "y": 1150 - i * 40, "rot": 40, "ease": "suave"}]))
    return P(DIA, els + amb(DIA), cam(1.0, 1.05, (540, 1250)), "corte", hud=[cap(0.1, d - 0.05, "GAS", "#141414", "#5dff8ae6", 130, y=600)], sfx=[(0.1, "burbuja", -18)])


@v.plano(42, "el suelo se hundió bajo su torre: el suelo en corte, la torre cae dentro del agujero")
def _(d):
    t = max(0.4, d * 0.35)
    return P(DIA, [OB("crater_corte_gas", 540, 1100, 1150, z=0.4, keys=tiembla(540, 1100, 0.0, t + 0.3, 8)),
                   OB("torre_perf", 540, 520, 300, z=0.5, keys=[{"t": 0, "y": 380, "rot": 0}, {"t": t, "y": 380, "rot": 0}, {"t": t + 0.5, "y": 700, "rot": 28, "ease": "entrada"}])] + amb(DIA),
             cam(1.0, 1.05, (540, 900), temblor=3), "corte", hud=[cap(0.1, d - 0.05, "SE HUNDIÓ", "#ffffff", "#ff3d3de6", 120, y=600)],
             sfx=[(0.05, "rumor", -14), (t + 0.3, "golpe", -12)], energia=0.8)


@v.plano(51, "y empezó a salir metano: del suelo cortado suben burbujas de gas y moléculas")
def _(d):
    els = [OB("crater_corte_gas", 540, 1150, 1150, z=0.4)]
    for i, x in enumerate((420, 540, 660)):
        els.append(OB("metano_mol", x, 900, 170, z=0.6, keys=[{"t": 0, "y": 1200, "op": 0}, {"t": 0.05 + i * 0.15, "op": 1}, {"t": d, "y": 540, "x": x + (i - 1) * 120, "rot": 60, "ease": "suave"}]))
    return P(DIA, els + amb(DIA), cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "METANO", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "burbuja", -16), (0.4, "burbuja", -18)])


@v.plano(56, "para que el gas no envenenara a nadie: una nube verdosa avanza hacia el ingeniero, que se tapa")
def _(d):
    return P(DIA, [BG("bg_karakum_dia"), PZ("ingeniero", 700, SK + 60, 820, z=0.5, keys=[{"t": 0, "x": 720}, {"t": d, "x": 760}]),
                   brillo(200, 1100, 360, "#9aff6a", 0.55, 0.6, keys=[{"t": 0, "x": 120}, {"t": d, "x": 460, "ease": "suave"}]),
                   brillo(260, 1250, 300, "#9aff6a", 0.45, 0.6, keys=[{"t": 0, "x": 60}, {"t": d, "x": 400, "ease": "suave"}])] + amb(DIA),
             cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.1, d - 0.05, "VENENOSO", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.1, "rumor", -20)])


@v.plano(64, "le prendieron fuego: la antorcha cae en el agujero y el cráter se enciende en corte")
def _(d):
    t = max(0.3, d * 0.35)
    return P(FUEGO, [OB("crater_corte_gas", 540, 1150, 1150, z=0.4, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.05, "op": 0}]),
                     OB("crater_corte_fuego", 540, 1150, 1150, z=0.41, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.05, "op": 1}]),
                     OB("antorcha", 540, 700, 140, z=0.6, keys=[{"t": 0, "x": 200, "y": 400, "rot": -80}, {"t": t, "x": 540, "y": 960, "rot": 30, "ease": "entrada"}, {"t": t + 0.03, "op": 0}]),
                     brillo(540, 1000, 420, NAR, 0.8, 0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.1, "op": 1}])] + amb(),
             cam(1.0, 1.06, (540, 1000), temblor=2), "corte", hud=[cap(t, d - 0.05, "¡FUEGO!", "#ffffff", "#ff3d3de6", 130, y=600)],
             sfx=[(0.05, "whoosh", -16), (t, "impacto", -12)], energia=0.9)


@v.plano(67, "creían que se apagaría solo: el cráter ardiendo y un reloj de arena al lado")
def _(d):
    return P(NOCHE, [BG("bg_karakum_noche")] + crater(540, 1350, 1100, d) + [resplandor(540, 1350),
                     OB("reloj_arena_a", 860, 1000, 220, z=0.6, keys=aparece(0.1, 0.3) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": 180, "ease": "suave"}])] + amb(),
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.1, d - 0.05, "SE APAGARÍA SOLO", "#141414", "#ffd23fe6", 96, y=600)], sfx=[(0.2, "tictac", -22)])


@v.plano(72, "pero ¿pasó así de verdad?: el cráter de cerca, una pregunta")
def _(d):
    return P(FUEGO, crater(540, 1250, 2000, d, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]) + amb(), cam(1.0, 1.06, (540, 1150)), "corte",
             hud=[cap(0.1, d - 0.05, "¿DE VERDAD?", "#ffffff", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "pop", -16)])


@v.plano(77, "no hay documentos: la carpeta se abre y está vacía")
def _(d):
    return P(FUEGO, [OB("carpeta", 540, 1100, 900, z=0.5, keys=[{"t": 0, "ex": 0.2}, {"t": 0.35, "ex": 1.0, "ease": "elastico"}]),
                     brillo(540, 1050, 380, ORO, 0.35, 0.4)] + amb(),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "SIN DOCUMENTOS", "#ffffff", "#ff3d3de6", 110, y=600)], sfx=[(0.1, "roce", -16)])


@v.plano(80, "geólogos de la zona dicen: el geólogo con su libreta en el desierto")
def _(d):
    return P(DIA, [BG("bg_karakum_dia"), PZ("geologo", 540, SK + 60, 900, z=0.5, keys=[{"t": 0, "x": 500}, {"t": d, "x": 570}])] + amb(DIA),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "GEÓLOGOS", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.15, "trazo", -18)])


@v.plano(86, "que se hundió en los años sesenta: el suelo en corte, sin fuego")
def _(d):
    return P(DIA, [OB("crater_corte_gas", 540, 1150, 1150, z=0.4, keys=tiembla(540, 1150, 0.05, 0.5, 6))] + amb(DIA),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[contador(0.1, d - 0.05, 1900, 1960, max(0.5, d * 0.4), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600),
                                                         contexto(0.3, d - 0.05, "SE HUNDIÓ")],
             sfx=[(0.1, "rumor", -18)])


@v.plano(93, "y que no ardió hasta los ochenta: el mismo corte se enciende")
def _(d):
    t = min(0.45, d * 0.35)
    return P(FUEGO, [OB("crater_corte_gas", 540, 1150, 1150, z=0.4, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.05, "op": 0}]),
                     OB("crater_corte_fuego", 540, 1150, 1150, z=0.41, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.05, "op": 1}])] + amb(),
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.05, d - 0.05, 1960, 1980, max(0.5, d * 0.45), "", miles=False, tam=130, color="#141414", capsula="#ff8a3ae6", y=600), contexto(0.3, d - 0.05, "ARDIÓ")],
             sfx=[(t, "impacto", -14)])


@v.plano(99, "en dos mil trece, un explorador bajó al fondo: el explorador baja por la cuerda sobre el fuego")
def _(d):
    return P(FUEGO, crater(540, 1500, 1700, d) + [OB("explorador", 540, 800, 420, z=0.6, keys=[{"t": 0, "y": 500}, {"t": d, "y": 950, "ease": "suave"}]), resplandor(540, 1500)] + amb(),
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2013, max(0.5, d * 0.45), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600), contexto(0.4, d - 0.05, "UN EXPLORADOR")],
             sfx=[(0.1, "roce", -18), (0.5, "rumor", -20)])


@v.plano(108, "con un traje contra el calor: el explorador de cerca, el traje plateado brilla")
def _(d):
    return P(FUEGO, crater(540, 1700, 2000, d) + [OB("explorador", 540, 1150, 900, z=0.6, keys=flota(d, 10, 1150, 1.2)), brillo(540, 1150, 300, "#ffffff", 0.35, 0.65, pulso=[0.2, 0.6])] + amb(),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "CONTRA EL CALOR", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.1, "brillo", -18)])


@v.plano(114, "encontró bacterias: bacterias naranjas que nadan")
def _(d):
    els = []
    for i, (x, y, a) in enumerate(((330, 950, 420), (720, 1150, 380), (420, 1400, 340))):
        els += flip(["bact_calor_a", "bact_calor_b"], d, 6, base=lambda n, x=x, y=y, a=a, i=i: OB(n, x, y, a, z=0.5 + i * 0.01, keys=[{"t": 0, "x": x - 40, "rot": -10 + i * 20}, {"t": d, "x": x + 60}]))
    return P(FUEGO, els + [brillo(540, 1150, 500, NAR, 0.35, 0.3)] + amb(), cam(1.0, 1.06, (540, 1150)), "corte",
             hud=[cap(0.1, d - 0.05, "BACTERIAS", "#141414", "#ff8a3ae6", 120, y=600)], sfx=[(0.1, "pop", -18), (0.3, "burbuja", -20)])


@v.plano(116, "que no viven fuera del cráter: la bacteria dentro del cráter; fuera, una cruz")
def _(d):
    return P(NOCHE, [BG("bg_karakum_noche")] + crater(540, 1350, 1100, d) + [OB("bact_calor_a", 540, 1330, 220, z=0.6, keys=late(0.2, 2, 0.1, 0.3)), senala(540, 1330, 0.15, d - 0.05, 160, LIMA),
                     OB("bact_calor_a", 900, 900, 160, z=0.6, keys=aparece(0.2, 0.2))] + tacha(900, 900, 0.45, 110) + amb(),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "SOLO AQUÍ", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.2, "ding", -18), (0.45, "zap", -20)])


@v.plano(122, "ahora perforan pozos para desviarle el gas: la cabeza de pozo, el gas va por la tubería")
def _(d):
    els = [BG("bg_karakum_dia"), PZ("pozo_gas", 540, SK + 80, 900, z=0.5, keys=aparece(0.0, 0.3))]
    for i in range(4):
        ti = 0.2 + i * 0.18
        els.append(OB("metano_mol", 600, 1180, 110, z=0.6, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 1, "x": 600, "y": 1180}, {"t": ti + 0.6, "x": 1050, "y": 1180, "rot": 90, "op": 0.8}]))
    return P(DIA, els + amb(DIA), cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "POZOS", "#141414", "#2ff3ffe6", 130, y=600), contexto(0.4, d - 0.05, "DESVÍAN EL GAS")],
             sfx=[(0.15, "golpe", -18), (0.4, "agua", -22)])


@v.plano(129, "y ya solo quedan llamas pequeñas: unas pocas llamitas en el suelo oscuro")
def _(d):
    els = [BG("bg_karakum_noche")] + flip(["llamita_a", "llamita_b"], d, 7, base=lambda n: OB(n, 540, 1300, 1000, z=0.5))
    return P(NOCHE, els + [brillo(540, 1250, 300, NAR, 0.35, 0.45, pulso=[0.2, 0.5])] + amb(), cam(1.0, 1.06, (540, 1200)), "corte",
             hud=[cap(0.1, d - 0.05, "LLAMAS PEQUEÑAS", "#141414", "#ff8a3ae6", 100, y=600)], sfx=[(0.1, "brillo", -20)])


@v.plano(135, "¿irías a verlo antes de que se apague? (bucle): el cráter enorme ardiendo otra vez")
def _(d):
    return P(FUEGO, [BG("bg_karakum_noche")] + crater(540, 1250, 1500, d, keys=[{"t": 0, "escala": 0.98}, {"t": d, "escala": 1.03}]) + [resplandor(540, 1200, 700)] + amb(),
             cam(1.1, 1.15, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "¿IRÍAS?", "#141414", "#ff8a3ae6", 130, y=600)], sfx=[(0.2, "rumor", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(55, "micro: una molécula de metano, de cerca")(micro(DIA, lambda d: [OB("metano_mol", 540, 1050, 620, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 30}])], None, sfx="burbuja"))
v.plano(98, "micro: las llamas, de cerca")(micro(FUEGO, lambda d: crater(540, 1300, 3200, d), None, sfx="tic", foco=(540, 1100)))
v.plano(121, "micro: una bacteria, de cerca")(micro(FUEGO, lambda d: flip(["bact_calor_a", "bact_calor_b"], d, 6, base=lambda n: OB(n, 540, 1050, 900, z=0.5)), None, sfx="tic"))

golpes(v, n=8, deja=1.3, maximo=0.6)
partir(v, n=1)
v.construir("2026-12-10-banco-p-03-darvaza", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1253, "db": -13},
            claves=["arder", "semanas", "décadas", "Darvaza", "cráter", "setenta", "metros", "Karakum", "Turkmenistán", "historia", "setenta",
                    "ingenieros", "gas", "hundió", "torre", "metano", "envenenara", "fuego", "apagaría", "verdad", "documentos", "geólogos",
                    "sesenta", "ochenta", "trece", "explorador", "traje", "calor", "bacterias", "pozos", "llamas", "apague"],
            ep_extra={"sfx_bajo_voz": True})
