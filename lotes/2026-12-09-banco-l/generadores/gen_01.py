"""01 · Por qué explotan las palomitas — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-l.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209l as C  # noqa: E402
from comun_1209l import *  # noqa: E402,F401,F403
import ilus_1209l  # noqa: E402

SVG = ilus_1209l.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
FUEGO = ["#1a1014", "#3a1e12"]
COCINA = ["#f2e6d0", "#c8b090"]
LAB = ["#0e1426", "#0a0e1a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


def fogon():
    return BG("bg_fogon")


def revienta(x, y, ancho, t, d, z=0.5, giro=0):
    """El grano al rojo tiembla y en `t` revienta en palomita (destello, la palomita crece con muelle)."""
    return [OB("grano_rojo", x, y, ancho, z=z, keys=vibra(0.0, t, x, 10, 0.04) + [{"t": 0, "op": 1, "escala": 1.0}, {"t": t, "op": 1, "escala": 1.08}, {"t": t + 0.06, "op": 0}]),
            OB("palomita", x, y - ancho * 0.05, ancho * 1.5, z=z + 0.02, keys=[{"t": 0, "op": 0, "escala": 0.3, "rot": 0}, {"t": t, "op": 0, "escala": 0.3},
                                                                              {"t": t + 0.04, "op": 1}, {"t": t + 0.35, "escala": 1.0, "ease": "elastico"},
                                                                              {"t": d, "escala": 1.05, "rot": giro}]),
            OB("destello", x, y, ancho * 1.6, z=z + 0.05, keys=[{"t": 0, "op": 0, "escala": 0.3}, {"t": t, "op": 0}, {"t": t + 0.04, "op": 1, "escala": 1.0},
                                                                 {"t": t + 0.35, "op": 0, "escala": 1.5}]),
            brillo(x, y + ancho * 0.6, ancho * 0.9, "#ff8a3a", 0.5, z - 0.05, pulso=[0.12, 0.5])]


@v.plano(0, "gancho: un grano de maíz enorme al rojo tiembla sobre el fuego y revienta en palomita")
def _(d):
    t = min(0.85, d * 0.45)
    return P(FUEGO, [fogon(), OB("placa", 540, 1500, 1200, z=0.4)] + revienta(540, 1050, 620, t, d, giro=8),
             cam(1.12, 1.0, (540, 1100)), vineta=0.45, sfx=[(0.0, "rumor", -16), (t, "golpe", -9), (t + 0.02, "pop", -12)], energia=0.8)


@v.plano(5, "es un grano de maíz: el grano dorado gira despacio, enorme y brillante")
def _(d):
    return P(FUEGO, [fogon(), OB("grano", 540, 1080, 560, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": -6}, {"t": d, "rot": 8, "ease": "suave"}]),
                     brillo(540, 1080, 420, "#ffd25a", 0.35, 0.45, pulso=[0.1, 1.0])],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "MAÍZ", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.05, "whoosh", -18)])


@v.plano(10, "dentro guarda un poquito de agua: el grano se abre en corte y la gota azul late en el centro")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("grano_corte", 540, 1100, 620, z=0.5, keys=[{"t": 0, "ex": 0.2, "op": 0.6}, {"t": 0.3, "ex": 1.0, "op": 1, "ease": "elastico"}]),
                   senala(540, 1095, 0.45, d - 0.05, 115, CIAN)],
             cam(1.0, 1.08, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "AGUA", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(0.05, "zap", -20), (0.45, "agua", -18)])


@v.plano(16, "al calentarlo: el grano sobre la placa se va poniendo al rojo")
def _(d):
    t = max(0.6, d * 0.7)
    return P(FUEGO, [fogon(), OB("placa", 540, 1440, 1200, z=0.4), brillo(540, 1400, 600, "#ff6a2a", 0.6, 0.38, pulso=[0.15, 0.6]),
                     OB("grano", 540, 1120, 460, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0.0}]),
                     OB("grano_rojo", 540, 1120, 460, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}])]
             + [flecha([[x, 1400], [x + 20, 1300], [x, 1220]], 0.1 + i * 0.12, 0.6 + i * 0.12, "#ffb070cc", 8, punta=False, z=0.45) for i, x in enumerate((300, 780, 420, 660))],
             cam(1.0, 1.05, (540, 1150)), "corte", sfx=[(0.1, "rumor", -16)], energia=0.6)


@v.plano(18, "vapor: el agua del corte se vuelve burbujas de vapor")
def _(d):
    t = min(0.5, d * 0.4)
    return P(LAB, [BG("bg_laboratorio"), OB("grano_corte", 540, 1100, 640, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                   OB("grano_corte_vapor", 540, 1100, 640, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}] + late(t, 2, 0.05, 0.25))],
             cam(1.05, 1.12, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "VAPOR", "#141414", "#ffffffe6", 130, y=600)], sfx=[(t, "agua", -16)])


@v.plano(24, "pero la cáscara es tan dura que no lo deja salir: el vapor empuja y la cáscara aguanta")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("grano_corte_vapor", 540, 1100, 680, z=0.5, keys=tiembla(540, 1100, 0.2, d, 5, 0.06)),
                   senala(540, 1100, 0.25, d - 0.05, 360, ORO)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "CÁSCARA DURA", "#141414", "#ffd23fe6", 104, y=600)],
             sfx=[(0.2, "golpe", -20), (0.6, "golpe", -22)])


@v.plano(35, "la presión sube: la aguja del manómetro sube hacia el rojo")
def _(d):
    ag = {"tipo": "forma", "forma": "poligono", "puntos": [[-9, 0], [0, -200], [9, 0], [0, 30]], "relleno": "#d62f22", "x": 540, "y": 1100, "z": 0.62,
          "keys": [{"t": 0, "rot": -130, "ease": "lineal"}, {"t": d, "rot": 80, "ease": "entrada"}]}
    return P(LAB, [BG("bg_laboratorio"), OB("manometro", 540, 1100, 640, z=0.6, keys=tiembla(540, 1100, d * 0.6, d, 4, 0.05)), ag,
                   {"tipo": "forma", "forma": "circulo", "radio": 22, "relleno": "#2a2a2e", "x": 540, "y": 1100, "z": 0.63}],
             cam(1.0, 1.08, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "PRESIÓN", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.1, "subida", -16)])


@v.plano(38, "como en una olla a presión: la tapa de la olla tiembla y escapa vapor")
def _(d):
    s = C.SUELO["bg_fogon"]
    return P(FUEGO, [fogon(), brillo(540, s, 500, "#ff6a2a", 0.6, 0.3, pulso=[0.15, 0.5]),
                     PZ("olla", 540, s, 640, z=0.5, pie=40, keys=vibra(0.1, d, 540, 6, 0.05)),
                     OB("vapor", 680, 820, 500, z=0.55, keys=[{"t": 0, "op": 0, "escala": 0.4, "y": 900}, {"t": 0.2, "op": 0.9}, {"t": d, "op": 0.2, "escala": 1.3, "y": 620}]),
                     OB("vapor", 380, 860, 380, z=0.55, keys=[{"t": 0, "op": 0, "escala": 0.4}, {"t": 0.4, "op": 0.8}, {"t": d, "op": 0.1, "escala": 1.2, "y": 700}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "OLLA", "#141414", "#ffd23fe6", 130, y=560)],
             sfx=[(0.1, "agua", -18), (0.3, "tictac", -24, {"dur": 0.8})])


@v.plano(44, "hasta los ciento ochenta grados: el termómetro sube junto al grano al rojo")
def _(d):
    return P(FUEGO, [fogon(), OB("placa", 540, 1440, 1200, z=0.4),
                     OB("grano_rojo", 420, 1150, 420, z=0.5, keys=vibra(0.0, d, 420, 6, 0.05)),
                     OB("termometro", 820, 1050, 240, z=0.55, keys=aparece(0.0, 0.3)),
                     {"tipo": "forma", "forma": "rect", "ancho": 26, "alto": 520, "relleno": "#e8402a", "x": 820, "y": 1080, "z": 0.56,
                      "keys": [{"t": 0, "ey": 0.15, "y": 1300}, {"t": max(0.6, d * 0.7), "ey": 1.0, "y": 1080, "ease": "salida"}]}],
             cam(1.0, 1.05, (620, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 20, 180, max(0.6, d * 0.65), " °C", tam=130, color="#ffffff", capsula="#ff3d3de6", y=600)], sfx=[(0.1, "subida", -16)])


@v.plano(51, "la cáscara revienta: se abre la grieta y asoma la espuma blanca con un fogonazo")
def _(d):
    t = min(0.25, d * 0.3)
    return P(FUEGO, [fogon(), OB("grano_rojo", 540, 1100, 560, z=0.5, keys=vibra(0, t, 540, 12, 0.03) + [{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                     OB("grano_revienta", 540, 1100, 560, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1, "escala": 1.0}, {"t": t + 0.25, "escala": 1.12, "ease": "elastico"}]),
                     OB("destello", 540, 950, 900, z=0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1, "escala": 0.6}, {"t": t + 0.4, "op": 0, "escala": 1.4}])],
             cam(1.1, 1.0, (540, 1050), temblor=6), "corte", hud=[cap(t, d - 0.05, "REVIENTA", "#ffffff", "#ff3d3de6", 120, y=600)],
             sfx=[(t, "golpe", -10), (t + 0.02, "pop", -12)], energia=0.85)


@v.plano(54, "el almidón se hincha como una espuma blanca: la palomita crece desde el grano abierto")
def _(d):
    t = max(0.7, d * 0.6)
    return P(COCINA, [BG("bg_cocina"), OB("grano_revienta", 540, 1150, 360, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t * 0.4, "op": 0}]),
                      OB("palomita_b", 540, 1100, 760, z=0.51, keys=[{"t": 0, "escala": 0.35, "op": 0.6}, {"t": t, "escala": 1.0, "op": 1, "ease": "salida"}, {"t": d, "rot": -5}])],
              cam(1.0, 1.06, (540, 1100)), "corte", hud=[BANDA(), cap(0.3, d - 0.05, "ESPUMA", "#141414", "#ffffffe6", 120, y=600)], sfx=[(0.1, "subida", -18)])


@v.plano(64, "ya es una palomita: la palomita gira sobre la encimera de la cocina")
def _(d):
    return P(COCINA, [BG("bg_cocina"), OB("palomita", 540, 1150, 720, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": 0}, {"t": d, "rot": 12}])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[BANDA(), cap(0.15, d - 0.05, "PALOMITA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "pop", -16)])


@v.plano(68, "o un pochoclo: un cuenco de palomitas entra en la mesa")
def _(d):
    s = C.SUELO["bg_cocina"]
    return P(COCINA, [BG("bg_cocina"), PZ("cuenco", 540, s - 40, 620, z=0.5, pie=40, keys=[{"t": 0, "x": 1300}, {"t": 0.35, "x": 540, "ease": "elastico"}]),
                      OB("palomita_b", 320, 900, 200, z=0.55, keys=cae(0.2, 0.6, 600, 1050)), OB("palomita", 760, 880, 180, z=0.55, keys=cae(0.35, 0.75, 600, 1060))],
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[BANDA(), cap(0.2, d - 0.05, "POCHOCLO", "#ffffff", "#c0392be6", 120, y=600)], sfx=[(0.05, "whoosh", -18), (0.5, "pop", -20)])


@v.plano(71, "o una canchita según dónde vivas: el cuenco de cerca, otra palabra")
def _(d):
    s = C.SUELO["bg_cocina"]
    s = C.SUELO["bg_ciudad"]
    return P(["#0a1030", "#141428"], [BG("bg_ciudad"), PZ("cuenco", 540, s + 60, 760, z=0.5, pie=40, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}]),
                      OB("palomita", 540, 700, 220, z=0.55, keys=[{"t": 0, "y": 1150}, {"t": 0.4, "y": 820, "ease": "salida"}, {"t": d, "y": 1100, "rot": 300}])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "CANCHITA", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(77, "¿y por qué salta?: una palomita bota sobre la placa y sube con una interrogación")
def _(d):
    return P(FUEGO, [fogon(), OB("placa", 540, 1440, 1200, z=0.4),
                     OB("palomita", 540, 1200, 380, z=0.5, keys=[{"t": 0, "y": 1250, "rot": 0}, {"t": 0.35, "y": 850, "rot": 180, "ease": "salida"},
                                                                {"t": 0.7, "y": 1250, "rot": 360, "ease": "entrada"}, {"t": d, "y": 1000, "rot": 500, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿POR QUÉ SALTA?", "#141414", "#ff3df2e6", 96, y=560)], sfx=[(0.3, "pop", -18), (0.7, "golpe", -22)])


@v.plano(81, "en 2015: el laboratorio se enciende y corre el año")
def _(d):
    s = C.SUELO["bg_laboratorio"]
    return P(LAB, [BG("bg_laboratorio"), PZ("camara_tripode", 540, s, 760, z=0.5, keys=aparece(0.0, 0.3)),
                   brillo(540, 300, 500, "#9fd8ff", 0.5, 0.2, keys=[{"t": 0, "op": 0}, {"t": 0.2, "op": 1}])],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 1990, 2015, max(0.5, d * 0.5), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "zap", -18)])


@v.plano(85, "dos físicos de Francia: un físico y una investigadora junto a la cámara")
def _(d):
    s = C.SUELO["bg_laboratorio"]
    return P(LAB, [BG("bg_laboratorio"), PZ("fisico", 260, s, 820, z=0.5, keys=[{"t": 0, "x": 200}, {"t": d, "x": 260, "ease": "suave"}]),
                   PZ("investigadora", 820, s, 800, z=0.5, keys=[{"t": 0, "x": 880}, {"t": d, "x": 820, "ease": "suave"}]),
                   PZ("camara_tripode", 540, s, 600, z=0.45)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "2 FÍSICOS", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.15, "pop", -20)])


@v.plano(89, "lo grabaron a casi tres mil imágenes por segundo: la cámara dispara y el contador corre")
def _(d):
    s = C.SUELO["bg_laboratorio"]
    return P(LAB, [BG("bg_laboratorio"), PZ("camara_tripode", 420, s, 900, z=0.5), OB("placa", 820, 1300, 400, z=0.45),
                   OB("grano_rojo", 820, 1230, 120, z=0.46, keys=vibra(0, d, 820, 4, 0.04)),
                   flecha([[560, 850], [790, 1180]], 0.2, 0.6, CIAN, 6, disc=[18, 12], z=0.4),
                   brillo(330, 840, 160, "#ffffff", 0.8, 0.55, keys=[{"t": 0, "op": 0}] + [{"t": 0.2 + k * 0.12, "op": 1 if k % 2 == 0 else 0, "ease": "lineal"} for k in range(12)])],
             cam(1.0, 1.06, (560, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 2900, max(0.6, d * 0.55), " /SEG", contar_prefijo="≈", tam=110, color="#141414", capsula="#2ff3ffe6", y=600)],
             sfx=[(0.2, "tictac", -22, {"dur": 1.0})])


@v.plano(98, "primero le sale una pata de almidón: la palomita recién reventada saca una pata hacia la placa")
def _(d):
    return P(FUEGO, [fogon(), OB("placa", 540, 1460, 1200, z=0.4),
                     OB("palomita_pata", 560, 1130, 760, z=0.5, keys=[{"t": 0, "ey": 0.85, "escala": 0.9}, {"t": 0.4, "ey": 1.0, "escala": 1.0, "ease": "elastico"}]),
                     senala(395, 1395, 0.35, d - 0.05, 90, LIMA)],
             cam(1.0, 1.08, (500, 1200)), "corte", hud=[cap(0.3, d - 0.05, "PATA", "#141414", "#5dff8ae6", 130, y=600)], sfx=[(0.35, "pop", -18)])


@v.plano(105, "esa pata empuja contra el fondo caliente: la palomita se aplasta contra la placa")
def _(d):
    t = max(0.5, d * 0.6)
    return P(FUEGO, [fogon(), OB("placa", 540, 1460, 1200, z=0.4),
                     OB("palomita_pata", 560, 1130, 760, z=0.5, keys=[{"t": 0, "ey": 1.0, "y": 1130}, {"t": t, "ey": 0.82, "ex": 1.08, "y": 1190, "ease": "entrada"}]),
                     flecha([[420, 1250], [380, 1380]], 0.1, 0.5, ROJO, 12, z=0.6)],
             cam(1.05, 1.15, (480, 1300)), "corte", hud=[cap(0.15, d - 0.05, "EMPUJA", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(t, "golpe", -16)], energia=0.7)


@v.plano(112, "y la lanza por los aires: la palomita sale disparada hacia arriba con estela")
def _(d):
    return P(FUEGO, [fogon(), OB("placa", 540, 1460, 1200, z=0.4),
                     OB("palomita", 540, 1150, 500, z=0.5, keys=lanza(0.0, min(0.5, d * 0.6), (520, 1300), (560, 700)) + [{"t": 0, "rot": 0}, {"t": d, "rot": 200}]),
                     flecha([[520, 1380], [540, 1000], [560, 860]], 0.05, 0.45, ORO, 10, z=0.45)],
             cam(1.0, 1.04, (540, 1000)), "corte", sfx=[(0.05, "whoosh", -14)], energia=0.85)


@v.plano(118, "girando más que una gimnasta: la palomita da una voltereta enorme en el aire")
def _(d):
    return P(FUEGO, [fogon(), OB("palomita", 540, 1000, 560, z=0.5, keys=[{"t": 0, "rot": 0, "y": 1050}, {"t": d, "rot": 490, "y": 950, "ease": "suave"}]),
                     flecha([[860, 1000], [820, 760], [540, 660], [260, 760], [220, 1000]], 0.1, max(0.5, d * 0.7), MAG, 10, z=0.6)],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "VOLTERETA", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "whoosh", -16)])


@v.plano(123, "¿y el pop?: la palomita de cerca y una onda de sonido")
def _(d):
    return P(FUEGO, [fogon(), OB("palomita_b", 540, 1100, 700, z=0.5, keys=late(0.15, 2, 0.08, 0.3))] + ondas(540, 1100, 0.15, d, 0.4, r1=500, color=ORO, z=0.45),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "«POP»", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.15, "pop", -12)])


@v.plano(126, "no es la cáscara al romperse: la cáscara rota, tachada en rojo")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("grano_revienta", 540, 1100, 560, z=0.5, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 4}])] + tacha(540, 1100, 0.3, 260),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "NO ES LA CÁSCARA", "#ffffff", "#ff3d3de6", 92, y=600)], sfx=[(0.3, "zap", -18)])


@v.plano(132, "es el vapor que escapa de golpe: del grano abierto sale una nube de vapor que se expande")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("grano_corte_vapor", 540, 1150, 520, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": 0.3, "escala": 0.9}]),
                   OB("vapor", 540, 900, 600, z=0.6, keys=[{"t": 0, "op": 0, "escala": 0.3, "y": 1050}, {"t": 0.25, "op": 1}, {"t": d, "op": 0.3, "escala": 1.8, "y": 760, "ease": "salida"}])]
             + ondas(540, 1000, 0.2, d, 0.45, r1=460, color=CIAN, z=0.55),
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.25, d - 0.05, "VAPOR", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(0.2, "agua", -14), (0.22, "pop", -14)], energia=0.7)


@v.plano(139, "¿lo sabías? (bucle): el grano al rojo vuelve a temblar enorme sobre el fuego y revienta")
def _(d):
    t = max(0.5, d * 0.7)
    return P(FUEGO, [fogon(), OB("placa", 540, 1500, 1200, z=0.4)] + revienta(540, 1050, 620, t, d),
             cam(1.0, 1.12, (540, 1100)), "corte", sfx=[(0.05, "rumor", -18), (t, "pop", -14)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(15, "micro: la gota de agua de cerca")(micro(LAB, lambda d: [BG("bg_laboratorio"), OB("gota", 540, 1080, 420, z=0.5, keys=late(0.0, 2, 0.1, 0.2))], sfx="agua"))
v.plano(49, "micro: 180 °C")(micro(FUEGO, lambda d: [fogon(), OB("grano_rojo", 540, 1080, 700, z=0.5, keys=vibra(0, d, 540, 10, 0.03))], "180 °C", "#ffffff", "#ff3d3de6", "golpe"))
v.plano(96, "micro: el objetivo de la cámara")(micro(LAB, lambda d: [BG("bg_laboratorio"), OB("camara_tripode", 540, 1300, 1400, z=0.5),
                                                                    brillo(380, 870, 220, "#ffffff", 0.9, 0.6, keys=[{"t": 0, "op": 0}, {"t": 0.1, "op": 1}, {"t": 0.25, "op": 0}])],
                                                         "≈3.000", sfx="tic", foco=(450, 950)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-l-01-palomitas", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1291, "db": -13},
            claves=["Explota", "ciento", "ochenta", "grados", "maíz", "agua", "vapor", "cáscara", "dura", "presión", "olla", "revienta", "almidón",
                    "espuma", "palomita", "pochoclo", "canchita", "salta", "quince", "Francia", "tres", "mil", "pata", "empuja", "lanza", "gimnasta",
                    "«pop»", "golpe"],
            ep_extra={"sfx_bajo_voz": True})
