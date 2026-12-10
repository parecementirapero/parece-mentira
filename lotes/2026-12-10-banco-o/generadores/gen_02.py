"""02 · Por qué salen canas (los melanocitos dejan de poner color; células madre que se atascan, NYU 2023; el estrés, Harvard 2020
en ratones) — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-o. Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210o as C  # noqa: E402
from comun_1210o import *  # noqa: E402,F401,F403
import ilus_1210o  # noqa: E402

SVG = ilus_1210o.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
OSCURO = ["#1a1022", "#0a0610"]
PIEL = ["#3a1a2a", "#120810"]
CEREBRO = ["#0b0f24", "#1b1340"]
LAB = ["#1a2238", "#0a1020"]
CIAN, MAG, LIMA, ORO, ROJO, BLANCO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d", "#f4f6ff"
LABS = C.SUELO["bg_laboratorio"]
FOL_Y = 960           # el folículo (1080×1700) se pone a pantalla completa con centro en y=960
BULBO = (540, 1450)   # bulbo (raíz) en pantalla
ABULT = (650, 880)    # abultamiento (donde se atascan las células madre)
PORO = 1532           # poro del cuero cabelludo (pieza a pantalla completa)



_P = P


def P(fondo, els, *a, **k):
    """Como P, con ambiente: motas de luz que flotan (densidad: siempre algo moviéndose)."""
    return _P(fondo, list(els) + [polvo("#fff4e0", 18, (0, 350, 1080, 1650), 21)], *a, **k)

def crece(x, raiz, alto, t0, t1, n="cana", f0=0.05, z=0.55):
    """Un pelo que sale de la raíz y crece hacia arriba (la raíz queda fija en `raiz`)."""
    w, h = 200, 1400
    ancho = alto * w / h
    abajo = raiz + alto * (10 / h)   # la raíz del dibujo está a 10 px del borde
    return OB(n, x, abajo - alto * f0 / 2, ancho, z=z, keys=[{"t": 0, "ey": f0, "y": abajo - alto * f0 / 2}, {"t": t0, "ey": f0, "y": abajo - alto * f0 / 2},
                                                           {"t": t1, "ey": 1.0, "y": abajo - alto / 2, "ease": "salida"}])


def foliculo(blanco=False, z=0.3, keys=None):
    return OB("foliculo_blanco" if blanco else "foliculo_color", 540, FOL_Y, 1080, z=z, keys=keys or [])


def celula(x0, y0, x1, y1, t0, d, periodo=0.9, color=LIMA, r=34, z=0.6, para=None):
    """Célula madre del color (punto verde que brilla) que va y vuelve entre dos sitios; `para`: se queda quieta arriba desde ese instante."""
    ks, t, arriba = [{"t": 0, "x": x0, "y": y0}], t0, False
    while t < d:
        if para is not None and t >= para:
            ks.append({"t": round(t, 3), "x": x1, "y": y1, "ease": "suave"})
            break
        arriba = not arriba
        ks.append({"t": round(t + periodo, 3), "x": x1 if arriba else x0, "y": y1 if arriba else y0, "ease": "suave"})
        t += periodo
    return [{"tipo": "forma", "forma": "circulo", "radio": r, "relleno": color, "x": x0, "y": y0, "z": z, "brillo": 0.8, "keys": ks},
            {**brillo(x0, y0, r * 2.4, color, 0.6, z - 0.01), "keys": [{**k} for k in ks]}]


@v.plano(0, "gancho: del cuero cabelludo sale una cana blanca enorme que crece hacia arriba entre los pelos oscuros")
def _(d):
    return P(OSCURO, [OB("cuero_cabelludo", 540, 960, 1080, z=0.2, keys=[{"t": 0, "escala": 1.06}, {"t": d, "escala": 1.0}]),
                      crece(540, PORO, 1500, 0.0, max(0.9, d * 0.7), f0=0.35),
                      brillo(540, 1100, 260, BLANCO, 0.5, 0.6, pulso=[0.25, 0.5]), polvo("#ffffff", 20, (200, 300, 880, 1500), 3)],
             cam(1.2, 1.05, (540, 1150)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.1, "subida", -16), (0.8, "brillo", -16)])


@v.plano(4, "no se vuelven blancas: un pelo castaño que no cambia de color, y la transformación tachada")
def _(d):
    return P(OSCURO, [OB("cuero_cabelludo", 540, 960, 1080, z=0.2), OB("pelo_castano", 400, 900, 170, z=0.5, keys=aparece(0.0, 0.3)),
                      flecha([[480, 900], [620, 900]], 0.25, 0.5, BLANCO, 10, z=0.6), OB("cana", 720, 900, 170, z=0.5, keys=aparece(0.3, 0.3))] +
             tacha(560, 900, 0.55, 170),
             cam(1.0, 1.05, (540, 950)), "corte", hud=[cap(0.15, d - 0.05, "NO CAMBIAN", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(0.3, "trazo", -18), (0.6, "zap", -16)])


@v.plano(8, "ya salen así de la raíz: el corte del folículo y la cana blanca que sale de la raíz")
def _(d):
    return P(PIEL, [foliculo(True, keys=[{"t": 0, "y": FOL_Y - 80}, {"t": d, "y": FOL_Y}]), senala(540, 1420, 0.3, d - 0.05, 130, CIAN)],
             cam(1.0, 1.08, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "DESDE LA RAÍZ", "#141414", "#2ff3ffe6", 100, y=600)], sfx=[(0.3, "ding", -18)])


@v.plano(14, "cada pelo crece en un folículo, bajo la piel: la cámara baja por el pelo hasta el folículo")
def _(d):
    return P(PIEL, [foliculo(False), flecha([[880, 700], [880, 1250]], 0.2, 0.7, CIAN, 8, z=0.6), brillo(540, 1440, 180, ORO, 0.4, 0.5, pulso=[0.3, 0.6])],
             cam(1.25, 1.0, (540, 500), (540, 1000)), "corte", hud=[amarillo(0.25, d - 0.03, "FOLÍCULO", y=1130, tam=100, color=CIAN)], sfx=[(0.1, "whoosh", -18), (0.5, "trazo", -20)])


@v.plano(23, "ahí, unas células, los melanocitos: el melanocito aparece y estira sus brazos")
def _(d):
    return P(PIEL, [BG("bg_cuerpo"), OB("melanocito", 540, 1050, 820, z=0.5, keys=aparece(0.0, 0.4) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": 12}]),
                    brillo(540, 1050, 300, "#c8844a", 0.4, 0.45, pulso=[0.2, 0.7])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "MELANOCITOS", "#141414", "#ffd23fe6", 96, y=600)], sfx=[(0.1, "pop", -18), (0.35, "brillo", -18)])


@v.plano(28, "le dan color con melanina: granos marrones suben del bulbo al pelo")
def _(d):
    els = [foliculo(False)]
    for i in range(6):
        ti = 0.05 + i * 0.18
        els.append({"tipo": "forma", "forma": "circulo", "radio": 16, "relleno": "#6a3a1a", "x": 540, "y": 1440, "z": 0.6,
                    "keys": [{"t": 0, "op": 0, "y": 1440}, {"t": ti, "op": 1, "y": 1440}, {"t": ti + 0.9, "y": 1000, "op": 0, "ease": "suave"}]})
    els.append(brillo(540, 1440, 200, ORO, 0.5, 0.55, pulso=[0.25, 0.6]))
    return P(PIEL, els, cam(1.35, 1.45, (540, 1320)), "corte", hud=[cap(0.15, d - 0.05, "MELANINA", "#ffffff", "#8a4a22e6", 120, y=600)], sfx=[(0.1, "brillo", -18)])


@v.plano(33, "¿y si dejan de dárselo?: el melanocito se apaga y se vuelve gris")
def _(d):
    t = max(0.4, d * 0.4)
    return P(PIEL, [BG("bg_cuerpo"), OB("melanocito", 540, 1050, 820, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0.25, "ease": "suave"}]),
                    {"tipo": "forma", "forma": "circulo", "radio": 300, "relleno": "#8a8a90", "x": 540, "y": 1050, "z": 0.45, "keys": [{"t": 0, "op": 0}, {"t": t, "op": 0.35}]}],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¿Y SI PARAN?", "#141414", "#ff3df2e6", 110, y=600)], sfx=[(0.2, "pop", -18), (t, "zap", -20)])


@v.plano(38, "el pelo sale gris o blanco: el folículo con color pasa a no tener pigmento")
def _(d):
    t = max(0.4, d * 0.35)
    return P(PIEL, [foliculo(False, keys=[{"t": 0, "op": 1}, {"t": t - 0.05, "op": 1}, {"t": t, "op": 0}]), foliculo(True, z=0.31, keys=[{"t": 0, "op": 0}, {"t": t - 0.05, "op": 0}, {"t": t, "op": 1}]),
                    brillo(540, 700, 220, BLANCO, 0.4, 0.5, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}])],
             cam(1.0, 1.05, (540, 900)), "corte", hud=[cap(0.08, d - 0.03, "GRIS O BLANCO", "#141414", "#f4f6ffe6", 100, y=600)], sfx=[(t, "brillo", -16)])


@v.plano(44, "pero ¿por qué paran?: la mujer con canas, sorprendida")
def _(d):
    return P(LAB, [BG("bg_ventana_invierno"), OB("canosa", 540, 1180, 1150, z=0.5, keys=arranque(540, 1180, d, "abajo", 120, 20))],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¿POR QUÉ?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.15, "pop", -18)])


@v.plano(48, "en dos mil veintitrés, la Universidad de Nueva York: el microscopio del laboratorio")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), PZ("microscopio", 540, LABS, 900, z=0.5, keys=aparece(0.0, 0.35)),
                   brillo(470, 900, 160, CIAN, 0.5, 0.55, pulso=[0.3, 0.6])],
             cam(1.0, 1.06, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2023, max(0.5, d * 0.45), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600),
                  contexto(0.3, d - 0.05, "UNIVERSIDAD DE NUEVA YORK")],
             sfx=[(0.2, "tic", -18), (0.6, "ding", -18)])


@v.plano(57, "lo vio en ratones: un ratón de laboratorio cruza la mesa")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), PZ("raton", 540, LABS, 360, z=0.5, keys=[{"t": 0, "x": 1000}, {"t": d, "x": 460, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "RATONES", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "roce", -20)])


@v.plano(61, "las células madre del color suben y bajan dentro del folículo: puntos verdes que van del bulbo al abultamiento")
def _(d):
    els = [foliculo(False)]
    for i, (dx, t0) in enumerate(((0, 0.1), (30, 0.4), (-20, 0.7))):
        els += celula(BULBO[0] + dx, BULBO[1] - 40, ABULT[0] - 60 + dx, ABULT[1], t0, d, 0.8)
    return P(PIEL, els, cam(1.0, 1.06, (560, 1150)), "corte", hud=[cap(0.08, d - 0.03, "CÉLULAS MADRE", "#141414", "#5dff8ae6", 96, y=600)], sfx=[(0.2, "brillo", -18), (0.9, "brillo", -20)])


@v.plano(66, "suben y bajan: flechas arriba y abajo junto a las células")
def _(d):
    els = [foliculo(False), flecha([[780, 1400], [780, 940]], 0.05, 0.4, LIMA, 9, z=0.65), flecha([[860, 940], [860, 1400]], 0.3, 0.65, LIMA, 9, z=0.65)]
    els += celula(BULBO[0], BULBO[1] - 40, ABULT[0] - 60, ABULT[1], 0.0, d, 0.5)
    return P(PIEL, els, cam(1.1, 1.18, (640, 1150)), "corte", sfx=[(0.05, "whoosh", -20)])


@v.plano(72, "con los años, se quedan atascadas arriba y no maduran: las células se paran arriba y aparece un candado")
def _(d):
    t = max(0.5, d * 0.35)
    els = [foliculo(True)]
    for dx in (0, 30, -20):
        els += celula(BULBO[0] + dx, BULBO[1] - 40, ABULT[0] - 60 + dx, ABULT[1] + dx, 0.0, d, 0.35, para=0.3)
    els.append(OB("candado", ABULT[0] + 150, ABULT[1] - 40, 200, z=0.7, keys=aparece(t, 0.35)))
    return P(PIEL, els, cam(1.1, 1.2, (600, 1000)), "corte", hud=[cap(0.15, d - 0.05, "ATASCADAS", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(t, "golpe", -16)])


@v.plano(82, "de un quince por ciento a casi la mitad: la barra de folículos con células atascadas sube del 15 al 50 %")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), PZ("raton", 540, LABS, 300, z=0.45),
                   {"tipo": "barra", "ancho": 820, "alto": 90, "color": ROJO, "fondo": "#ffffff30", "x": 540, "y": 1000, "z": 0.6,
                    "keys": [{"t": 0, "progreso": 0.0}, {"t": 0.3, "progreso": 0.15, "ease": "salida"}, {"t": max(0.9, d * 0.6), "progreso": 0.48, "ease": "salida"}]}],
             cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 15, 50, max(0.8, d * 0.6), " %", tam=140, color="#ffffff", capsula="#ff3d3de6", y=600),
                  rotulo(0.3, d - 0.05, "CASI LA MITAD", tam=60, color="#141414", capsula="#ffd23fe6", x=540, y=1180)],
             sfx=[(0.2, "subida", -16), (max(0.9, d * 0.6), "ding", -16)])


@v.plano(91, "sin células nuevas, no hay color: del folículo vacío sale un pelo blanco")
def _(d):
    return P(PIEL, [foliculo(True), brillo(540, 600, 260, BLANCO, 0.4, 0.5, pulso=[0.25, 0.6])] + tacha(540, BULBO[1] - 20, 0.35, 110),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "SIN COLOR", "#141414", "#f4f6ffe6", 120, y=600)], sfx=[(0.35, "zap", -16)])


@v.plano(97, "¿y el estrés?: la mujer joven agobiada, con un halo rojo que late")
def _(d):
    return P(LAB, [BG("bg_oficina_gris"), brillo(540, 1050, 420, ROJO, 0.45, 0.4, pulso=[0.2, 0.4])] + ondas(540, 1000, 0.1, d, 0.4, r1=460, color=ROJO, z=0.42) +
             [OB("joven", 540, 1180, 1150, z=0.5, keys=vibra(0.0, d, 540, 5, 0.06))],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¿ESTRÉS?", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.1, "pop", -18), (0.3, "rumor", -20)])


@v.plano(100, "en dos mil veinte, en Harvard: otro laboratorio, el microscopio y la fecha")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), PZ("microscopio", 700, LABS, 800, z=0.5, keys=[{"t": 0, "x": 760}, {"t": d, "x": 700}]),
                   PZ("raton_negro", 320, LABS, 260, z=0.55, keys=aparece(0.2, 0.3))],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2020, max(0.5, d * 0.45), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600),
                  contexto(0.3, d - 0.05, "HARVARD")],
             sfx=[(0.2, "tic", -18)])


@v.plano(106, "estresaron a ratones negros: el ratón negro tiembla con ondas rojas")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), PZ("raton_negro", 540, LABS, 520, z=0.5, keys=vibra(0.0, d, 540, 8, 0.05))] + ondas(560, 1250, 0.1, d, 0.35, r1=380, color=ROJO, z=0.45),
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "RATONES NEGROS", "#141414", "#ffd23fe6", 96, y=600)], sfx=[(0.1, "rumor", -18)])


@v.plano(110, "unos nervios soltaron noradrenalina: la neurona se dispara y suelta chispas magenta")
def _(d):
    els = [BG("bg_cerebro"), OB("neurona_chispa", 540, 1000, 1080, z=0.5, keys=late(0.1, 2, 0.05, 0.35))]
    for i in range(8):
        ti = 0.15 + i * 0.08
        els.append({"tipo": "forma", "forma": "circulo", "radio": 14, "relleno": MAG, "x": 980, "y": 1000, "z": 0.6, "brillo": 0.8,
                    "keys": [{"t": 0, "op": 0}, {"t": ti, "op": 1, "x": 980, "y": 1000}, {"t": ti + 0.7, "x": 980 - 60 + i * 20, "y": 1000 + (i - 4) * 70, "op": 0, "ease": "salida"}]})
    return P(CEREBRO, els, cam(1.0, 1.08, (760, 1000)), "corte", hud=[cap(0.05, d - 0.03, "NORADRENALINA", "#ffffff", "#ff3df2e6", 88, y=600)], sfx=[(0.1, "zap", -14), (0.4, "brillo", -18)])


@v.plano(115, "y en pocos días gastaron todas sus células madre del color: las células verdes se apagan una a una")
def _(d):
    els = [foliculo(True, z=0.3)]
    for i, (x, y) in enumerate(((560, 880), (620, 940), (590, 1000), (650, 860), (520, 960))):
        ti = 0.2 + i * min(0.25, d / 8)
        els.append({"tipo": "forma", "forma": "circulo", "radio": 30, "relleno": LIMA, "x": x, "y": y, "z": 0.6, "brillo": 0.8,
                    "keys": [{"t": 0, "op": 1, "escala": 1}, {"t": ti, "op": 1, "escala": 1}, {"t": ti + 0.2, "op": 0, "escala": 0.2}]})
    return P(PIEL, els, cam(1.3, 1.4, (600, 950)), "corte", hud=[cap(0.05, d - 0.03, "EN POCOS DÍAS", "#141414", "#5dff8ae6", 100, y=600)],
             sfx=[(0.3, "pop", -20), (0.55, "pop", -20), (0.8, "pop", -20)])


@v.plano(125, "les salieron canas para siempre: el ratón negro se llena de pelos blancos")
def _(d):
    t = max(0.4, d * 0.35)
    return P(LAB, [BG("bg_laboratorio"), PZ("raton_negro", 540, LABS, 520, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t - 0.05, "op": 1}, {"t": t, "op": 0}]),
                   PZ("raton_canas", 540, LABS, 520, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t - 0.05, "op": 0}, {"t": t, "op": 1}] + late(t, 1, 0.06, 0.3)),
                   brillo(540, 1250, 300, BLANCO, 0.4, 0.45, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}])],
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(t, d - 0.05, "PARA SIEMPRE", "#141414", "#f4f6ffe6", 100, y=600)], sfx=[(t, "brillo", -16)])


@v.plano(130, "suelen llegar entre los treinta y los cuarenta: la mujer con canas y los años")
def _(d):
    return P(LAB, [BG("bg_ventana_invierno"), OB("canosa", 540, 1180, 1150, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "30–40 AÑOS", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.2, "ding", -18)])


@v.plano(138, "¿cuándo te salió tu primera cana? (bucle): la cana vuelve a salir del cuero cabelludo")
def _(d):
    return P(OSCURO, [OB("cuero_cabelludo", 540, 960, 1080, z=0.2), crece(540, PORO, 1500, 0.1, max(1.0, d * 0.6), f0=0.1),
                      brillo(540, 1100, 260, BLANCO, 0.5, 0.6, pulso=[0.25, 0.5])],
             cam(1.0, 1.12, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "¿Y TÚ?", "#141414", "#ff3df2e6", 130, y=600)], sfx=[(0.1, "subida", -18), (0.8, "brillo", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(19, "micro: el folículo, de cerca")(micro(PIEL, lambda d: [foliculo(False), brillo(540, 1440, 160, ORO, 0.4, 0.5, pulso=[0.3, 0.6])], None, sfx="tic", foco=(540, 1300)))
v.plano(96, "micro: una cana, de cerca")(micro(OSCURO, lambda d: [OB("cuero_cabelludo", 540, 960, 1080, z=0.2), OB("cana", 540, 900, 180, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}])],
                                              None, sfx="brillo", foco=(540, 800)))
v.plano(121, "micro: la hoja del calendario cae")(micro(LAB, lambda d: [BG("bg_laboratorio"), OB("calendario_hoja", 540, 1000, 520, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -8, "y": 1060}])],
                                                    None, sfx="tic", foco=(540, 1000)))

golpes(v, n=7, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-o-02-por-que-salen-canas", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1261, "db": -13},
            claves=["canas", "blancas", "raíz", "pelo", "folículo", "piel", "melanocitos", "color", "melanina", "gris", "blanco", "paran",
                    "veintitrés", "Nueva", "York", "ratones", "células", "madre", "suben", "bajan", "atascadas", "quince", "mitad", "estrés",
                    "veinte", "Harvard", "negros", "nervios", "noradrenalina", "días", "siempre", "treinta", "cuarenta", "cana"],
            ep_extra={"sfx_bajo_voz": True})
