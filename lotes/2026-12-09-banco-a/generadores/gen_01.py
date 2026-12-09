"""01 · Aquí dentro cabe la Tierra (la Gran Mancha Roja de Júpiter) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-a.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209a as C  # noqa: E402
from comun_1209a import *  # noqa: E402,F401,F403
import ilus_1209a  # noqa: E402

SVG = ilus_1209a.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
JUP = ["#2a1408", "#6a3a1a"]
MAR = ["#06204a", "#14508a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


def gira(base, x, y, ancho, d, keys=None, fps=7.0, z=0.45):
    """La mancha girando: los tres fotogramas de la espiral alternados (y las `keys` de movimiento comunes)."""
    return flip([f"{base}_a", f"{base}_b", f"{base}_c"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


def nubes():
    return BG("bg_jupiter_nubes")


@v.plano(0, "gancho: la Gran Mancha Roja enorme gira y la Tierra cae dentro y encaja")
def _(d):
    t = min(0.9, d * 0.5)
    return P(JUP, [nubes()] + gira("mancha_redonda", 540, 1080, 1000, d, keys=arranque(540, 1080, d, "abajo", 200, 30) + [{"t": 0, "rot": -8}, {"t": d, "rot": 6}])
             + [OB("tierra_azul", 540, 1080, 640, z=0.6, keys=[{"t": 0, "y": 420, "escala": 0.55, "rot": -20}, {"t": t, "y": 1080, "escala": 1.0, "rot": 0, "ease": "bote"},
                                                                 {"t": d, "rot": 12}]),
                brillo(540, 1080, 420, "#ff9a5a", 0.4, 0.4)],
             cam(1.15, 1.0, (540, 1080)), vineta=0.4, sfx=[(0.0, "whoosh", -14), (t * 0.4, "golpe", -12), (0.2, "rumor", -20)])


@v.plano(5, "es una tormenta de Júpiter: se aleja la cámara y se ve el planeta entero con su mancha")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("jupiter_gms", 540, 1100, 980, z=0.45, keys=[{"t": 0, "escala": 1.4, "x": 400, "y": 900}, {"t": 0.45, "escala": 1.0, "x": 540, "y": 1100, "ease": "salida"}, {"t": d, "rot": 3}]),
                     senala(655, 1230, 0.4, d - 0.05, 120, ORO)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.35, d - 0.05, "JÚPITER", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.05, "whoosh", -16), (0.4, "ding", -18)])


@v.plano(10, "la Gran Mancha Roja gira sin parar: la espiral roja da vueltas, de cerca")
def _(d):
    return P(JUP, [nubes()] + gira("mancha", 540, 1080, 1080, d, keys=[{"t": 0, "escala": 1.0, "rot": 0}, {"t": d, "escala": 1.06, "rot": -10}], fps=8)
             + [flecha([[860, 860], [960, 1080], [860, 1300]], 0.2, 0.9, CIAN, 10, z=0.6), flecha([[220, 1300], [120, 1080], [220, 860]], 0.4, 1.1, CIAN, 10, z=0.6)],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.25, d - 0.05, "MANCHA ROJA", "#ffffff", "#c8301ee6", 110, y=600)], sfx=[(0.2, "rumor", -16)])


@v.plano(17, "vientos de más de cuatrocientos km/h: rachas que cruzan la mancha a toda velocidad")
def _(d):
    return P(JUP, [nubes()] + gira("mancha", 560, 1100, 1300, d, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -14}], fps=12)
             + lineas_vel(760, 950, 3, "#fff2e0cc") + lineas_vel(600, 1150, 5, "#fff2e0cc") + lineas_vel(820, 1330, 7, "#fff2e0cc"),
             cam(1.0, 1.08, (560, 1100), temblor=3), "corte",
             hud=[contador(0.1, d - 0.05, 0, 400, max(0.6, d * 0.55), " KM/H", contar_prefijo="+", tam=120, color="#141414", capsula="#2ff3ffe6", y=600)],
             sfx=[(0.05, "rumor", -13), (0.3, "whoosh", -18)], energia=0.8)


@v.plano(26, "y no es de ayer: un reloj de arena gira y la arena cae")
def _(d):
    return P(OSC, [BG("bg_estudio_1800"), OB("jupiter_gms", 800, 700, 240, z=0.3, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 6}]),
                     OB("reloj_arena_a", 480, 1120, 420, z=0.55, keys=[{"t": 0, "rot": 180}, {"t": min(0.5, d * 0.5), "rot": 0, "ease": "rebote"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", sfx=[(0.1, "whoosh", -18), (0.45, "tic", -16)])


@v.plano(31, "los astrónomos la siguen desde 1831: un astrónomo mira el cielo junto a su telescopio; Júpiter brilla arriba")
def _(d):
    s = 1450
    return P(NEGRO, [BG("bg_via_lactea"), OB("jupiter_gms", 800, 620, 170, z=0.3, keys=late(0.6, 2, 0.15)), brillo(800, 620, 160, "#ffe0a8", 0.5, 0.29, pulso=[0.1, 1.2]),
                     PZ("telescopio", 640, s, 520, z=0.5, keys=aparece(0.05, 0.35)), PZ("astronomo", 330, s, 760, z=0.55, keys=[{"t": 0, "x": 300}, {"t": d, "x": 340, "ease": "suave"}]),
                     flecha([[700, 1100], [790, 690]], 0.3, 0.8, ORO, 6, disc=[18, 12], z=0.4)],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.15, d - 0.05, 1800, 1831, max(0.6, d * 0.5), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.3, "brillo", -18)])


@v.plano(41, "lleva al menos ciento noventa años girando: el planeta gira y los años corren")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("jupiter_gms", 540, 1100, 900, z=0.45, keys=[{"t": 0, "rot": -6, "escala": 0.95}, {"t": d, "rot": 8, "escala": 1.03, "ease": "suave"}]),
                     flecha([[200, 1500], [540, 1600], [880, 1500]], 0.1, max(0.5, d * 0.6), LIMA, 8, z=0.6)],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 190, max(0.6, d * 0.55), " AÑOS", contar_prefijo="+", tam=130, color="#141414", capsula="#5dff8ae6", y=600)],
             sfx=[(0.1, "tictac", -20, {"dur": 1.0})])


@v.plano(48, "¿cómo aguanta tanto?: la mancha de cerca y una interrogación que late")
def _(d):
    return P(JUP, [nubes()] + gira("mancha", 540, 1100, 900, d, keys=[{"t": 0, "escala": 0.9}, {"t": d, "escala": 1.0}]),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿CÓMO AGUANTA?", "#141414", "#ff3df2e6", 104, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(51, "en la Tierra los huracanes se frenan al llegar a tierra firme: el huracán avanza sobre el mar y se deshace en la costa")
def _(d):
    t = d * 0.6
    return P(MAR, [BG("bg_mar_arriba"),
                   {**OB("huracan", 540, 700, 620, z=0.5, keys=[{"t": 0, "x": 620, "y": 640, "op": 1, "escala": 1.0}, {"t": t, "x": 520, "y": 1180, "ease": "suave"},
                                                                {"t": d, "x": 500, "y": 1300, "escala": 0.55, "op": 0.15, "ease": "suave"}]), "anim": {"girar": -90}},
                   ] + lineas_vel(900, 620, 4, "#ffffffaa"),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(t, d - 0.05, "TIERRA FIRME", "#141414", "#5dff8ae6", 100, y=560)],
             sfx=[(0.1, "rumor", -16), (t, "golpe", -18)])


@v.plano(63, "Júpiter no tiene suelo: el planeta se abre en cuña y una flecha baja sin encontrar nada firme")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("jupiter_corte", 540, 1100, 1000, z=0.45, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": 0}, {"t": d, "rot": -4}]),
                     flecha([[760, 700], [690, 1000], [610, 1040]], 0.3, max(0.7, d * 0.6), CIAN, 10, z=0.6)],
             cam(1.0, 1.06, (620, 1000)), "corte", hud=[cap(0.3, d - 0.05, "SIN SUELO", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.05, "whoosh", -16), (0.35, "zap", -18)])


@v.plano(67, "allí nada la frena: la mancha gira más deprisa y se tacha el freno")
def _(d):
    return P(JUP, [nubes()] + gira("mancha", 540, 1080, 1000, d, fps=14, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -20}])
             + lineas_vel(820, 900, 9, "#fff2e0cc") + lineas_vel(780, 1300, 11, "#fff2e0cc"),
             cam(1.05, 1.0, (540, 1080), temblor=2), "corte", hud=[cap(0.1, d - 0.05, "NADA LA FRENA", "#141414", "#ffd23fe6", 104, y=600)],
             sfx=[(0.05, "rumor", -14)], energia=0.85)


@v.plano(71, "pero algo está cambiando: Júpiter y la mancha que late, con un anillo rojo")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("jupiter_gms", 540, 1100, 980, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.08}]),
                     senala(655, 1230, 0.25, d - 0.05, 110, ROJO)],
             cam(1.0, 1.1, (600, 1180)), "corte", hud=[cap(0.15, d - 0.05, "PERO…", "#ffffff", "#ff3d3de6", 130, y=600)], sfx=[(0.25, "impacto", -16)], energia=0.4)


@v.plano(75, "hacia 1879: la mancha antigua, alargadísima, aparece con su año")
def _(d):
    return P(JUP, [nubes()] + gira("mancha", 540, 1080, 1000, d, keys=[{"t": 0, "ex": 1.0, "escala": 0.9}, {"t": min(0.5, d * 0.5), "ex": 1.18, "escala": 1.0, "ease": "elastico"}]),
             cam(1.0, 1.04, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "1879", "#141414", "#ffd23fe6", 140, y=600)], sfx=[(0.1, "pop", -16)])


@v.plano(81, "medía unos cuarenta mil kilómetros de largo: una regla la mide de punta a punta")
def _(d):
    return P(JUP, [nubes()] + gira("mancha", 540, 1080, 1000, d, keys=[{"t": 0, "ex": 1.18}])
             + [flecha([[60, 1440], [1020, 1440]], 0.1, max(0.5, d * 0.5), ORO, 10, z=0.6), flecha([[1020, 1440], [60, 1440]], 0.1, max(0.5, d * 0.5), ORO, 10, z=0.6)],
             cam(1.0, 1.03, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 40000, max(0.6, d * 0.55), " KM", tam=120, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "trazo", -18)])


@v.plano(88, "cabían tres Tierras: tres Tierras caen dentro de la mancha alargada, una tras otra")
def _(d):
    els = [nubes()] + gira("mancha", 540, 1080, 1000, d, keys=[{"t": 0, "ex": 1.18}])
    for i, x in enumerate((240, 540, 840)):
        ti = 0.05 + i * min(0.22, d / 6)
        els.append(OB("tierra_azul", x, 1080, 300, z=0.6, keys=cae(ti, ti + 0.45, 700, 1080) + [{"t": 0, "op": 0}, {"t": ti, "op": 1}]))
    return P(JUP, els, cam(1.0, 1.04, (540, 1080)), "corte", hud=[cap(0.4, d - 0.05, "3 TIERRAS", "#141414", "#2ff3ffe6", 120, y=600)],
             sfx=[(0.3, "pop", -16), (0.5, "pop", -16), (0.7, "pop", -16)])


@v.plano(91, "hoy mide unos catorce mil: la mancha encoge delante de nosotros")
def _(d):
    t = max(0.6, d * 0.6)
    return P(JUP, [nubes()] + gira("mancha", 540, 1080, 1000, d, keys=[{"t": 0, "ex": 1.18, "escala": 1.0}, {"t": t, "ex": 0.85, "escala": 0.78, "ease": "suave"}])
             + [OB("tierra_azul", 540, 1080, 300, z=0.6, keys=[{"t": 0, "op": 0.0}, {"t": t * 0.5, "op": 0.0}, {"t": t, "op": 0.8}])],
             cam(1.0, 1.04, (540, 1080)), "corte",
             hud=[contador(0.1, d - 0.05, 40000, 14000, t, " KM", tam=120, color="#ffffff", capsula="#ff3d3de6", y=600)], sfx=[(0.1, "subida", -18)])


@v.plano(96, "ya solo cabe una, y casi justa: la Tierra encaja apretada en la mancha redonda")
def _(d):
    return P(JUP, [nubes()] + gira("mancha_redonda", 540, 1080, 760, d)
             + [OB("tierra_azul", 540, 1080, 560, z=0.6, keys=[{"t": 0, "escala": 1.12}, {"t": min(0.5, d * 0.4), "escala": 0.96, "ex": 1.04, "ease": "elastico"}, {"t": d, "rot": 8}])],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.3, d - 0.05, "CASI JUSTA", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.3, "golpe", -18)])


@v.plano(103, "además se está volviendo más redonda: el óvalo se convierte en círculo")
def _(d):
    t = max(0.6, d * 0.55)
    return P(JUP, [nubes()]
             + [OB("mancha_a", 540, 1080, 900, z=0.45, keys=[{"t": 0, "op": 1, "rot": 0}, {"t": t, "op": 0, "rot": -20}]),
                OB("mancha_redonda_b", 540, 1080, 820, z=0.46, keys=[{"t": 0, "op": 0, "rot": 20}, {"t": t, "op": 1, "rot": 0}, {"t": d, "rot": -8}]),
                flecha([[150, 1080], [300, 1080]], 0.1, 0.5, CIAN, 10, z=0.6), flecha([[930, 1080], [780, 1080]], 0.1, 0.5, CIAN, 10, z=0.6)],
             cam(1.0, 1.04, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "MÁS REDONDA", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "brillo", -18)])


@v.plano(109, "nadie sabe todavía por qué encoge: el astrónomo mira el cielo y Júpiter tiene una interrogación")
def _(d):
    s = 1450
    return P(NEGRO, [BG("bg_via_lactea"), OB("jupiter_gms", 760, 700, 300, z=0.3, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 8}]),
                     PZ("astronomo", 380, s, 820, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}]),
                     PZ("telescopio", 680, s, 520, z=0.5)],
             cam(1.0, 1.05, (520, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¿POR QUÉ?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.15, "senal", -18)])


@v.plano(115, "ni si algún día desaparecerá: la mancha se desvanece en las nubes")
def _(d):
    return P(JUP, [nubes(), OB("mancha_redonda_a", 540, 1080, 760, z=0.45, keys=[{"t": 0, "op": 1, "escala": 1.0, "rot": 0}, {"t": d, "op": 0.15, "escala": 0.75, "rot": -40, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "¿DESAPARECERÁ?", "#ffffff", "#ff3d3de6", 100, y=600)], sfx=[(0.15, "rumor", -20)], energia=0.35)


@v.plano(120, "así que si quieres verla, mejor no esperar mucho: el telescopio gira hacia Júpiter, que brilla")
def _(d):
    s = C.SUELO["bg_ciudad"]
    return P(NEGRO, [BG("bg_ciudad"), OB("jupiter_gms", 850, 600, 160, z=0.3, keys=late(0.4, 3, 0.12, 0.4)), brillo(850, 600, 170, "#ffe0a8", 0.6, 0.29, pulso=[0.12, 0.8]),
                     PZ("telescopio", 470, s, 700, z=0.5, keys=[{"t": 0, "rot": -8}, {"t": min(0.6, d * 0.4), "rot": 0, "ease": "elastico"}]),
                     flecha([[620, 1080], [800, 670]], 0.3, 0.8, ORO, 6, disc=[18, 12], z=0.4)],
             cam(1.0, 1.06, (560, 1100)), "corte", hud=[cap(0.2, d - 0.05, "MÍRALA YA", "#141414", "#5dff8ae6", 120, y=800)], sfx=[(0.2, "ding", -18)])


@v.plano(129, "¿lo sabías? (bucle): la mancha gira enorme y la Tierra vuelve a caer dentro")
def _(d):
    return P(JUP, [nubes()] + gira("mancha_redonda", 540, 1080, 1000, d, keys=[{"t": 0, "rot": 6}, {"t": d, "rot": -6}])
             + [OB("tierra_azul", 540, 1080, 640, z=0.6, keys=[{"t": 0, "y": 1080, "escala": 1.0}, {"t": d, "y": 1060, "escala": 1.03, "rot": 10}])],
             cam(1.0, 1.12, (540, 1080)), "corte", sfx=[(0.1, "whoosh", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(23, "micro: 400 km/h")(micro(JUP, lambda d: [nubes()] + gira("mancha", 540, 1080, 1200, d, fps=16), "400 KM/H", cap_f="#2ff3ffe6", sfx="whoosh"))
v.plano(38, "micro: el telescopio de cerca")(micro(NEGRO, lambda d: [BG("bg_via_lactea"), OB("telescopio", 540, 1100, 900, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 3}])],
                                                    "1831", sfx="tic", foco=(600, 1000)))
v.plano(84, "micro: 40.000 km")(micro(JUP, lambda d: [nubes()] + gira("mancha", 540, 1080, 1000, d, keys=[{"t": 0, "ex": 1.18}]), "40.000 KM", sfx="golpe"))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-a-01-gran-mancha-roja", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1209, "db": -13},
            claves=["Tierra", "tormenta", "Júpiter", "Gran", "Mancha", "Roja", "cuatrocientos", "kilómetros", "ayer", "astrónomos", "treinta",
                    "noventa", "años", "huracanes", "firme", "suelo", "frena", "cambiando", "setenta", "cuarenta", "tres", "Tierras", "catorce",
                    "una", "justa", "redonda", "encoge", "desaparecerá", "verla"],
            ep_extra={"sfx_bajo_voz": True})
