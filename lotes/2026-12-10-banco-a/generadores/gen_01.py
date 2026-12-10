"""01 · Hay hielo en la Luna (cráteres de sombra eterna; LCROSS 2009, SOFIA 2020, Artemis) — método denso, estilo del vídeo largo.
Lote 2026-12-10-banco-a. Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210a as C  # noqa: E402
from comun_1210a import *  # noqa: E402,F401,F403
import ilus_1210a  # noqa: E402

SVG = ilus_1210a.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
POLO = C.SUELO["bg_polo_luna"]


def cielo(k=0):
    """Espacio sin suelo (nebulosas que se alternan de un plano al siguiente)."""
    return [BG(("bg_esp_violeta", "bg_esp_petroleo", "bg_espacio")[k % 3]), estrellas(40, 7)]


def hielo_brilla(x, y, r, t0=0.0, z=0.5):
    return brillo(x, y, r, CIAN, 0.7, z, pulso=[0.2, 0.9], keys=[{"t": 0, "op": 0}, {"t": t0, "op": 0}, {"t": t0 + 0.2, "op": 1}])


@v.plano(0, "gancho: la Luna enorme entra girando y en su polo sur se enciende el hielo, que late en cian")
def _(d):
    return P(NEGRO, cielo(1) + [{**OB("luna_polos", 540, 1080, 980, z=0.45, keys=arranque(540, 1080, d, "abajo", 240, 30) + [{"t": 0, "rot": -10}, {"t": d, "rot": 8}])},
                               brillo(540, 1395, 160, CIAN, 0.9, 0.5, pulso=[0.35, 0.7], keys=arranque(540, 1395, d, "abajo", 240, 30)),
                               OB("copo_nieve", 540, 1400, 150, z=0.55, keys=arranque(540, 1400, d, "abajo", 240, 30) + [{"t": 0, "rot": 0}, {"t": d, "rot": 90}])],
             cam(1.12, 1.0, (540, 1150)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.35, "brillo", -14), (0.2, "rumor", -20)])


@v.plano(5, "y lo encontramos estrellando un cohete: la etapa cae en el cráter y estalla una nube")
def _(d):
    t = max(0.5, d * 0.4)
    return P(NEGRO, [BG("bg_polo_luna"),
                     OB("cohete_s4b", 900, 300, 150, z=0.5, keys=[{"t": 0, "x": 950, "y": 250, "rot": -150, "op": 1}, {"t": t, "x": 560, "y": 1380, "rot": -155, "ease": "entrada"}, {"t": t + 0.02, "op": 0}]),
                     OB("nube_impacto", 540, 1180, 900, z=0.55, keys=[{"t": 0, "escala": 0.0, "op": 0}, {"t": t, "escala": 0.1, "op": 0}, {"t": t + 0.05, "op": 1}, {"t": d, "escala": 1.0, "ease": "salida"}]),
                     brillo(540, 1400, 260, "#fff4d8", 0.9, 0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.05, "op": 1}, {"t": t + 0.6, "op": 0}])],
             cam(1.0, 1.05, (540, 1150), temblor=2), "corte", hud=[cap(t + 0.1, d - 0.05, "¡PUM!", "#141414", "#ffd23fe6", 120, y=560)],
             sfx=[(0.05, "whoosh", -14), (t, "impacto", -9), (t + 0.05, "golpe", -12)], energia=0.85)


@v.plano(11, "el eje de la Luna casi no está inclinado: una línea casi vertical la atraviesa mientras gira")
def _(d):
    return P(NEGRO, cielo(2) + [OB("luna_polos", 540, 1080, 860, z=0.45, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": 0}, {"t": d, "rot": -12}]),
                               flecha([[548, 520], [532, 1640]], 0.15, 0.7, CIAN, 8, disc=[26, 14], punta=False, z=0.6),
                               flecha([[700, 600], [760, 640], [700, 690]], 0.5, 0.9, ORO, 7, z=0.6)],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.3, d - 0.05, "CASI RECTO", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.15, "trazo", -18)])


@v.plano(20, "por eso, en sus polos hay cráteres: la cámara baja al polo sur y un anillo los señala")
def _(d):
    return P(NEGRO, cielo(3) + [OB("luna_polos", 540, 900, 1500, z=0.45, keys=[{"t": 0, "y": 900}, {"t": d, "y": 860, "rot": 3}]),
                               senala(540, 1408, 0.3, d - 0.05, 170, CIAN)],
             cam(1.0, 1.08, (540, 1300)), "corte", hud=[cap(0.2, d - 0.05, "POLOS", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.3, "ding", -18)])


@v.plano(26, "donde el sol nunca llega al fondo: el sol rasante solo toca el borde; el fondo, negro")
def _(d):
    return P(NEGRO, cielo(4) + sol(110, 1080, 70, 0.3) + [OB("crater_corte", 540, 1400, 1560, z=0.45, keys=[{"t": 0, "escala": 1.05}, {"t": d, "escala": 1.0}]),
                                                         flecha([[180, 1090], [1000, 1360]], 0.15, max(0.6, d * 0.45), "#ffe9a8", 8, disc=[24, 12], z=0.6),
                                                         flecha([[540, 1200], [540, 1560]], max(0.6, d * 0.5), max(0.9, d * 0.75), ROJO, 8, z=0.6)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "SIN SOL", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.2, "trazo", -18)])


@v.plano(34, "quizá llevan miles de millones de años a oscuras: el reloj de arena gira sobre el cráter negro")
def _(d):
    return P(NEGRO, cielo(5) + [OB("crater_corte", 540, 1420, 1560, z=0.4),
                               OB("reloj_arena_a", 540, 900, 380, z=0.55, keys=[{"t": 0, "rot": 180}, {"t": min(0.5, d * 0.4), "rot": 0, "ease": "rebote"}, {"t": d, "rot": 0}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "A OSCURAS", "#141414", "#5dff8ae6", 120, y=600), contexto(0.45, d - 0.05, "MILES DE MILLONES DE AÑOS")],
             sfx=[(0.1, "whoosh", -18), (0.4, "tic", -16)], energia=0.4)


@v.plano(43, "a más de ciento setenta grados bajo cero: el termómetro baja y la escarcha cubre el borde")
def _(d):
    return P(NEGRO, [BG("bg_polo_luna"), OB("termometro", 540, 1050, 330, z=0.55, keys=aparece(0.0, 0.3)),
                     OB("copo_nieve", 300, 800, 220, z=0.5, keys=[{"t": 0, "rot": 0, "op": 0}, {"t": 0.3, "op": 1}, {"t": d, "rot": 60}]),
                     OB("copo_nieve", 800, 1250, 160, z=0.5, keys=[{"t": 0, "rot": 0, "op": 0}, {"t": 0.5, "op": 1}, {"t": d, "rot": -60}]),
                     brillo(540, 1300, 300, CIAN, 0.5, 0.3)],
             cam(1.0, 1.06, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, -170, max(0.6, d * 0.55), " °C", contar_prefijo="", tam=120, color="#141414", capsula="#2ff3ffe6", y=600)],
             sfx=[(0.1, "subida", -20), (0.4, "brillo", -20)])


@v.plano(51, "en dos mil nueve, la NASA lanzó contra el cráter: la etapa viaja hacia el polo sur de la Luna")
def _(d):
    return P(NEGRO, cielo(6) + [OB("luna_polos", 700, 1250, 900, z=0.4, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 4}]),
                               OB("cohete_s4b", 220, 500, 130, z=0.55, keys=lanza(0.05, d, (180, 460), (560, 1300)) + [{"t": 0, "rot": -140}]),
                               flecha([[180, 470], [520, 1240]], 0.1, d * 0.9, ORO, 6, disc=[20, 12], z=0.5)],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 1990, 2009, max(0.5, d * 0.5), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "whoosh", -16)])


@v.plano(60, "el cráter Cabeus: desde el borde, el cráter negro y un anillo")
def _(d):
    return P(NEGRO, [BG("bg_polo_luna"), senala(540, 1420, 0.2, d - 0.05, 260, CIAN)],
             cam(1.0, 1.06, (540, 1300)), "corte", hud=[cap(0.15, d - 0.05, "CABEUS", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.2, "ding", -18)])


@v.plano(63, "la última etapa de un cohete: la etapa vacía da vueltas en el espacio")
def _(d):
    return P(NEGRO, cielo(7) + [OB("cohete_s4b", 540, 1100, 260, z=0.5, keys=[{"t": 0, "rot": -60, "escala": 0.9}, {"t": d, "rot": 60, "escala": 1.05}])]
             + lineas_vel(820, 900, 2, "#ffffffaa") + lineas_vel(780, 1300, 4, "#ffffffaa"),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "ÚLTIMA ETAPA", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "whoosh", -16)])


@v.plano(68, "iba a unos nueve mil km/h: cae en picado con rayas de velocidad")
def _(d):
    return P(NEGRO, [BG("bg_polo_luna"), OB("cohete_s4b", 700, 500, 170, z=0.5, keys=[{"t": 0, "x": 820, "y": 300, "rot": -152}, {"t": d, "x": 600, "y": 1100, "rot": -152}])]
             + lineas_vel(900, 380, 6, "#fff2e0cc") + lineas_vel(800, 700, 8, "#fff2e0cc"),
             cam(1.05, 1.0, (600, 800), temblor=3), "corte",
             hud=[contador(0.1, d - 0.05, 0, 9000, max(0.6, d * 0.55), " KM/H", contar_prefijo="≈", tam=120, color="#141414", capsula="#ff3df2e6", y=600)],
             sfx=[(0.05, "whoosh", -12), (0.3, "rumor", -16)], energia=0.85)


@v.plano(76, "detrás iba una nave para analizar la nube: la nave cruza y escanea la nube de polvo")
def _(d):
    return P(NEGRO, [BG("bg_polo_luna"), OB("nube_impacto", 540, 1100, 1000, z=0.45, keys=[{"t": 0, "escala": 0.85}, {"t": d, "escala": 1.0}]),
                     OB("satelite_obs", 540, 420, 360, z=0.55, keys=[{"t": 0, "x": 1000, "y": 380}, {"t": d, "x": 160, "y": 470}]),
                     flecha([[700, 470], [620, 900]], 0.3, 0.7, LIMA, 6, disc=[18, 10], punta=False, z=0.5),
                     flecha([[460, 470], [460, 900]], 0.6, 1.0, LIMA, 6, disc=[18, 10], punta=False, z=0.5)],
             cam(1.0, 1.04, (540, 900)), "corte", hud=[cap(0.3, d - 0.05, "ANALIZA LA NUBE", "#141414", "#5dff8ae6", 90, y=600)], sfx=[(0.2, "senal", -18)])


@v.plano(84, "¿y qué había dentro?: la nube de cerca, con granos que brillan")
def _(d):
    return P(NEGRO, [BG("bg_polo_luna"), OB("nube_impacto", 540, 1000, 1500, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.08}]),
                     hielo_brilla(540, 900, 300, 0.2)],
             cam(1.0, 1.06, (540, 900)), "corte", hud=[], sfx=[(0.1, "pop", -18)])


@v.plano(88, "agua helada: la molécula de agua aparece y un cubito cae a su lado")
def _(d):
    return P(NEGRO, cielo(8) + [OB("mol_agua", 420, 1050, 520, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": 0}, {"t": d, "rot": 20}]),
                               OB("cubito", 760, 1200, 300, z=0.55, keys=cae(0.1, 0.6, 700, 1200)), hielo_brilla(760, 1200, 220, 0.5)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "AGUA HELADA", "#141414", "#2ff3ffe6", 110, y=600)],
             sfx=[(0.1, "brillo", -16), (0.45, "golpe", -20)])


@v.plano(91, "unos cien litros: caen garrafas de agua, una tras otra")
def _(d):
    els = [BG("bg_polo_luna")]
    for i, x in enumerate((180, 360, 540, 720, 900)):
        ti = 0.05 + i * min(0.12, d / 10)
        els.append(OB("garrafa_agua", x, 1200, 190, z=0.5 + i * 0.01, keys=cae(ti, ti + 0.4, 600, 1200) + [{"t": 0, "op": 0}, {"t": ti, "op": 1}]))
    return P(NEGRO, els, cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 100, max(0.6, d * 0.55), " LITROS", tam=120, color="#141414", capsula="#2ff3ffe6", y=600)],
             sfx=[(0.2, "golpe", -20), (0.4, "golpe", -20), (0.6, "agua", -18)])


@v.plano(93, "en dos mil veinte, el telescopio volante SOFIA: el avión cruza de noche sobre las nubes")
def _(d):
    return P(NEGRO, [BG("bg_estratosfera"), OB("avion_telescopio", 540, 1100, 1000, z=0.5, keys=[{"t": 0, "x": 900, "y": 1120}, {"t": d, "x": 380, "y": 1060, "rot": -2}]),
                     OB("luna_polos", 860, 640, 200, z=0.3), brillo(860, 640, 200, "#e8f0ff", 0.4, 0.29)],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 2009, 2020, max(0.5, d * 0.45), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.05, "rumor", -18), (0.3, "whoosh", -18)])


@v.plano(101, "encontró agua incluso en zonas con sol: la cara iluminada de la Luna y puntitos de agua que brillan")
def _(d):
    els = cielo(9) + sol(110, 700, 80, 0.3) + [OB("luna_polos", 600, 1100, 1000, z=0.45, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -5}])]
    for i, (x, y) in enumerate(((420, 950), (520, 1180), (380, 1250), (600, 900))):
        els.append(brillo(x, y, 70, CIAN, 0.9, 0.5, keys=[{"t": 0, "op": 0}, {"t": 0.2 + i * 0.12, "op": 0}, {"t": 0.3 + i * 0.12, "op": 1}]))
    return P(NEGRO, els, cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.2, d - 0.05, "AGUA AL SOL", "#141414", "#ffd23fe6", 110, y=600)],
             sfx=[(0.2, "brillo", -18), (0.5, "brillo", -20)])


@v.plano(108, "¿por qué importa tanto?: la Luna gira y su polo sur late")
def _(d):
    return P(NEGRO, cielo(10) + [OB("luna_polos", 540, 1080, 880, z=0.45, keys=[{"t": 0, "rot": 10, "escala": 0.95}, {"t": d, "rot": -6, "escala": 1.02}]),
                               hielo_brilla(540, 1370, 140, 0.1)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿POR QUÉ IMPORTA?", "#141414", "#ff3df2e6", 96, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(112, "la NASA quiere llevar astronautas al polo sur: módulo posado y un astronauta que camina hacia el cráter")
def _(d):
    return P(NEGRO, [BG("bg_polo_luna"), PZ("aterrizador", 820, 1230, 300, z=0.45, keys=cae(0.0, 0.5, 900, 1110)),
                     PZ("astronauta", 300, 1260, 300, z=0.55, keys=[{"t": 0, "x": 220}, {"t": d, "x": 420, "ease": "lineal"}] + late(0.1, 3, 0.03, 0.4))],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "POLO SUR", "#141414", "#ffd23fe6", 120, y=600), contexto(0.5, d - 0.05, "MISIONES ARTEMIS")],
             sfx=[(0.3, "golpe", -20), (0.6, "senal", -20)])


@v.plano(124, "con ese hielo podrían beber: el cubito se convierte en una botella de agua")
def _(d):
    t = max(0.5, d * 0.45)
    return P(NEGRO, [BG("bg_luna_tierra"), OB("cubito", 540, 1050, 360, z=0.5, keys=[{"t": 0, "op": 1, "escala": 1.0}, {"t": t, "op": 0, "escala": 0.6}]),
                     OB("botella_agua", 540, 1050, 200, z=0.5, keys=[{"t": 0, "op": 0}, {"t": t * 0.8, "op": 0, "escala": 0.5}, {"t": t, "op": 1, "escala": 1.0, "ease": "elastico"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "BEBER", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.2, "agua", -18)])


@v.plano(129, "sacar oxígeno: la molécula de agua se parte en oxígeno e hidrógeno")
def _(d):
    t = max(0.4, d * 0.35)
    return P(NEGRO, cielo(11) + [OB("mol_agua", 540, 1100, 460, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0, "escala": 1.2}]),
                               OB("mol_o2", 540, 1100, 420, z=0.5, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1, "x": 540}, {"t": d, "x": 380, "y": 950, "ease": "salida"}]),
                               OB("mol_h2", 540, 1100, 340, z=0.5, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1, "x": 540}, {"t": d, "x": 760, "y": 1300, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "OXÍGENO", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(t, "zap", -16)])


@v.plano(132, "y fabricar combustible: hidrógeno y oxígeno entran en el cohete, que se enciende")
def _(d):
    return P(NEGRO, [BG("bg_luna_tierra"), PZ("cohete_s4b", 540, 1150, 820, z=0.45, keys=[{"t": 0, "y": 760}, {"t": d, "y": 720}]),
                     OB("mol_o2", 220, 800, 320, z=0.55, keys=[{"t": 0, "x": 160}, {"t": d * 0.8, "x": 470, "y": 900, "op": 0.2}]),
                     OB("mol_h2", 880, 900, 280, z=0.55, keys=[{"t": 0, "x": 940}, {"t": d * 0.8, "x": 610, "y": 950, "op": 0.2}]),
                     brillo(540, 1160, 200, "#ffb02e", 0.9, 0.4, pulso=[0.3, 0.3], keys=[{"t": 0, "op": 0}, {"t": d * 0.6, "op": 1}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "COMBUSTIBLE", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(d * 0.6, "rumor", -14)], energia=0.8)


@v.plano(134, "¿te imaginas una gasolinera en la Luna? (bucle): un surtidor en la Luna, la Tierra arriba y el hielo que brilla")
def _(d):
    return P(NEGRO, [BG("bg_luna_tierra"), PZ("surtidor", 400, 1200, 520, z=0.5, keys=aparece(0.0, 0.4)),
                     PZ("astronauta", 720, 1230, 360, z=0.55, keys=[{"t": 0, "x": 860}, {"t": d * 0.6, "x": 720, "ease": "suave"}]),
                     hielo_brilla(400, 960, 90, 0.4, 0.6)],
             cam(1.0, 1.08, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "¿GASOLINERA?", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.2, "ding", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(30, "micro: el fondo negro del cráter")(micro(NEGRO, lambda d: cielo(12) + [OB("crater_corte", 540, 1350, 1700, z=0.45)], None, sfx="tic", foco=(540, 1200)))
v.plano(74, "micro: la etapa en picado, de cerca")(micro(NEGRO, lambda d: [BG("bg_polo_luna"), OB("cohete_s4b", 560, 1000, 200, z=0.5, keys=[{"t": 0, "rot": -152, "y": 900}, {"t": d, "rot": -152, "y": 1100}])] + lineas_vel(760, 900, 9, "#fff2e0cc"),
                                     None, sfx="whoosh", foco=(560, 1000)))
v.plano(98, "micro: el telescopio asoma por la compuerta")(micro(NEGRO, lambda d: [BG("bg_estratosfera"), OB("avion_telescopio", 540, 1100, 1700, z=0.5, keys=[{"t": 0, "x": 520}, {"t": d, "x": 480}])],
                                                              "SOFIA", foco=(480, 1000)))
v.plano(87, "micro: el hielo del fondo del cráter brilla")(micro(NEGRO, lambda d: cielo(13) + [OB("crater_corte_hielo", 540, 1100, 1400, z=0.45), hielo_brilla(540, 1240, 200, 0.0)],
                                                                None, sfx="brillo", foco=(540, 1200)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-a-01-hielo-en-la-luna", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1210, "db": -13},
            claves=["hielo", "Luna", "cohete", "eje", "inclinado", "polos", "cráteres", "sol", "fondo", "millones", "oscuras", "setenta", "cero",
                    "nueve", "NASA", "Cabeus", "etapa", "kilómetros", "nave", "nube", "dentro", "Agua", "helada", "cien", "litros", "veinte",
                    "SOFIA", "importa", "astronautas", "polo", "sur", "Artemis", "beber", "oxígeno", "combustible", "gasolinera"],
            ep_extra={"sfx_bajo_voz": True})
