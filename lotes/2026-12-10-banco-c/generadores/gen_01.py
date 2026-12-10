"""01 · Esta estrella parpadea (y los planetas no) — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-c.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210c as C  # noqa: E402
from comun_1210c import *  # noqa: E402,F401,F403
import ilus_1210c  # noqa: E402

SVG = ilus_1210c.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
NOCHE = ["#03040e", "#24306a"]
CIAN, MAG, LIMA, ORO, ROJO, NAR = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d", "#ff9a3a"


def titila(x, y, ancho, d, fps=9.0, keys=None, z=0.5, colores=False):
    """La estrella que parpadea: fotogramas alternados en seco (y las `keys` de movimiento comunes)."""
    fr = ["estrella_roja", "estrella_a", "estrella_verde", "estrella_b", "estrella_azul", "estrella_c"] if colores else ["estrella_a", "estrella_b", "estrella_c", "estrella_b"]
    return flip(fr, d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


def puntos(x, y, ancho, d, fps=10.0, keys=None, z=0.5):
    """El disco del planeta hecho de puntos que tiemblan (el contorno no se mueve)."""
    return flip(["disco_puntos_b", "disco_puntos_c"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


def visor(x, y, r, z=0.3):
    """Lo que se ve por el ocular: círculo negro con aro dorado."""
    return {"tipo": "forma", "forma": "elipse", "ancho": r * 2, "alto": r * 2, "relleno": "#02030a", "op_relleno": 1, "grosor": 16,
            "borde": "#c89a3a", "x": x, "y": y, "z": z, "keys": aparece(0.0, 0.3)}


@v.plano(0, "gancho: una estrella enorme parpadea en el cielo negro, el brillo sube y baja")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), brillo(540, 1100, 520, "#cfe4ff", 0.45, 0.3, pulso=[0.18, 0.35])]
             + titila(540, 1100, 1000, d, 9, keys=arranque(540, 1100, d, "abajo", 220, 30) + [{"t": 0, "rot": -6}, {"t": d, "rot": 6}]),
             cam(1.15, 1.0, (540, 1100)), vineta=0.4, sfx=[(0.0, "whoosh", -14), (0.15, "brillo", -14), (0.6, "brillo", -18)])


@v.plano(3, "ese planeta, no: Júpiter brilla quieto a la derecha y la estrella parpadea pequeña a la izquierda")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("jupiter", 720, 1150, 520, z=0.45, keys=aparece(0.05, 0.35) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": 4}]),
                     brillo(720, 1150, 330, "#ffd8a0", 0.5, 0.3)] + titila(260, 900, 360, d, 9, z=0.5),
             cam(1.0, 1.06, (560, 1050)), "corte", hud=[cap(0.3, d - 0.05, "QUIETO", "#141414", "#ffd23fe6", 120, y=600, x=720)],
             sfx=[(0.05, "pop", -18), (0.3, "ding", -20)])


@v.plano(6, "¿por qué?: una mujer mira el cielo del campo; arriba, la estrella parpadea")
def _(d):
    s = C.SUELO["bg_campo_noche"]
    return P(NOCHE, [BG("bg_campo_noche"), PZ("observadora", 380, s + 60, 900, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}])]
             + titila(760, 620, 300, d, 9, z=0.3),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.02, d - 0.02, "¿POR QUÉ?", "#141414", "#ff3df2e6", 120, y=800, x=700)], sfx=[(0.1, "senal", -18)])


@v.plano(8, "las estrellas están lejísimos: la Tierra pequeña abajo y una línea de puntos que se va lejísimos hasta una estrella")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo"), OB("tierra_azul", 260, 1330, 260, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 10}]),
                     flecha([[330, 1250], [600, 950], [880, 640]], 0.1, max(0.6, d * 0.7), CIAN, 6, disc=[18, 14], z=0.4)]
             + titila(900, 600, 220, d, 9, z=0.45, keys=[{"t": 0, "escala": 1.3}, {"t": d, "escala": 0.8, "ease": "suave"}]),
             cam(1.08, 1.0, (560, 980)), "corte", hud=[cap(0.2, d - 0.05, "LEJÍSIMOS", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(15, "a unos cuarenta billones de kilómetros: la luz viaja de la estrella a la Tierra y corre el contador")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo"), OB("rayo_sol", 560, 1000, 900, z=0.4, keys=[{"t": 0, "x": 900, "op": 0}, {"t": 0.2, "op": 1}, {"t": d, "x": 360, "ease": "suave"}]),
                     OB("tierra_azul", 180, 1060, 220, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 8}])]
             + titila(960, 1000, 200, d, 9, z=0.45),
             cam(1.0, 1.04, (560, 1000)), "corte",
             hud=[contador(0.05, d - 0.02, 0, 40, max(0.5, d * 0.45), "", tam=150, color="#141414", capsula="#ffd23fe6", y=600),
                  cap(0.2, d - 0.02, "BILLONES DE KM", "#ffffff", "#c0392be6", 70, y=760)],
             sfx=[(0.1, "subida", -18)])


@v.plano(21, "hasta con telescopio se ven como un punto: un telescopio apunta al cielo en la montaña")
def _(d):
    s = C.SUELO["bg_andes_noche"]
    return P(NOCHE, [BG("bg_andes_noche"), PZ("telescopio", 480, s, 640, z=0.5, keys=[{"t": 0, "rot": -6}, {"t": min(0.5, d * 0.4), "rot": 0, "ease": "elastico"}]),
                     flecha([[620, 1000], [820, 640]], 0.3, 0.8, ORO, 6, disc=[18, 12], z=0.4)]
             + titila(850, 590, 160, d, 9, z=0.35),
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.2, d - 0.05, "TELESCOPIO", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.2, "tic", -18)])


@v.plano(26, "como un punto diminuto: por el ocular, un círculo negro con un puntito que tiembla en el centro")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo"), visor(540, 1120, 370)]
             + titila(540, 1120, 150, d, 9, z=0.5),
             cam(1.0, 1.08, (540, 1120)), "corte", hud=[cap(0.2, d - 0.05, "UN PUNTO", "#141414", "#2ff3ffe6", 110, y=520)], sfx=[(0.2, "pop", -18)])


@v.plano(30, "¿y qué le pasa a su luz?: un rayo baja desde la estrella hacia el horizonte")
def _(d):
    s = C.SUELO["bg_campo_noche"]
    return P(NOCHE, [BG("bg_campo_noche"), flecha([[700, 560], [600, 1180]], 0.1, max(0.5, d * 0.6), CIAN, 8, z=0.4),
                     PZ("observadora", 520, s + 60, 520, z=0.5)]
             + titila(700, 520, 240, d, 9, z=0.45),
             cam(1.0, 1.05, (600, 900)), "corte", hud=[cap(0.15, d - 0.05, "¿Y SU LUZ?", "#141414", "#ff3df2e6", 110, y=720, x=420)], sfx=[(0.1, "whoosh", -18)])


@v.plano(37, "cruza kilómetros de aire que nunca está quieto: la Tierra grande abajo con su capa de aire brillando y el rayo que entra")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo"), OB("tierra_azul", 540, 1800, 1500, z=0.4, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -4}]),
                     brillo(540, 1800, 900, "#5ab8ff", 0.55, 0.35, pulso=[0.15, 0.6]),
                     flecha([[540, 420], [540, 900], [520, 1050], [560, 1180]], 0.1, max(0.6, d * 0.6), ORO, 8, z=0.5)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "AIRE", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "rumor", -18)])


@v.plano(45, "capas frías y calientes que se mezclan: bandas azules y naranjas se cruzan y ondulan")
def _(d):
    return P(NOCHE, [BG("bg_via_lactea"), OB("aire_capas_a", 540, 1050, 1300, z=0.4, keys=[{"t": 0, "x": 440}, {"t": d, "x": 640, "ease": "lineal"}]),
                     OB("aire_capas_b", 540, 1100, 1300, z=0.45, keys=[{"t": 0, "x": 660}, {"t": d, "x": 440, "ease": "lineal"}])],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[cap(0.1, d - 0.05, "FRÍO", "#141414", "#2ff3ffe6", 100, y=600, x=300), cap(0.4, d - 0.05, "CALOR", "#141414", "#ff9a3ae6", 100, y=760, x=760)],
             sfx=[(0.1, "rumor", -16), (0.4, "pop", -20)])


@v.plano(52, "cada capa la desvía: el rayo zigzaguea entre las capas hasta un ojo")
def _(d):
    return P(NOCHE, [BG("bg_via_lactea"), OB("aire_capas_c", 540, 1000, 1300, z=0.35, keys=[{"t": 0, "x": 500}, {"t": d, "x": 600}]),
                     flecha([[540, 560], [600, 720], [470, 860], [620, 1020], [480, 1180], [540, 1300]], 0.0, max(0.5, d * 0.3), ORO, 9, z=0.5),
                     flecha([[540, 560], [470, 740], [610, 900], [470, 1060], [600, 1200], [540, 1300]], d * 0.4, d * 0.6, CIAN, 9, z=0.51),
                     flecha([[540, 560], [580, 700], [500, 880], [590, 1040], [500, 1190], [540, 1300]], d * 0.7, d * 0.9, MAG, 9, z=0.52),
                     OB("ojo", 540, 1480, 420, z=0.55, keys=aparece(0.1, 0.35))]
             + titila(540, 530, 160, d, 9, z=0.45),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.15, d * 0.5, "SE DESVÍA", "#141414", "#ffd23fe6", 104, y=620, x=540), cap(d * 0.5 + 0.1, d - 0.05, "SIN PARAR", "#141414", "#5dff8ae6", 104, y=620, x=540)],
             sfx=[(0.1, "zap", -18), (d * 0.4, "zap", -20), (d * 0.7, "zap", -20)])


def _muchas_veces(d):   # (sin usar: el plano 52 dura ya hasta «segundo»; así hay un plano largo para entender)
    t = d / 3
    rutas = ([[540, 420], [610, 700], [460, 980], [560, 1300]], [[540, 420], [470, 680], [620, 960], [500, 1300]], [[540, 420], [580, 650], [500, 900], [600, 1300]])
    els = [BG("bg_via_lactea"), OB("aire_capas_a", 540, 1000, 1300, z=0.35, keys=[{"t": 0, "x": 620}, {"t": d, "x": 460}])]
    for k, r in enumerate(rutas):
        f = flecha(r, k * t, k * t + t * 0.6, [ORO, CIAN, MAG][k], 8, z=0.5)
        f["keys"] += [{"t": k * t + t * 0.95, "op": 1}, {"t": k * t + t, "op": 0}] if k < 2 else []
        els.append(f)
    return P(NOCHE, els + titila(540, 400, 160, d, 12, z=0.45), cam(1.0, 1.06, (540, 900)), "corte",
             hud=[cap(0.1, d - 0.05, "SIN PARAR", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.05, "zap", -20), (t, "zap", -20), (2 * t, "zap", -20)], energia=0.75)


@v.plano(60, "el punto salta y su brillo sube y baja: la estrella brinca y una gráfica dibuja picos")
def _(d):
    xs = [100 + k * 70 for k in range(13)]
    gr = [[x, 1400 - (90 if k % 2 else 10) - (k * 37 % 50)] for k, x in enumerate(xs)]
    return P(NEGRO, [BG("bg_via_lactea"), flecha(gr, 0.1, max(0.6, d * 0.8), LIMA, 8, punta=False, z=0.55)]
             + titila(540, 950, 520, d, 11, z=0.45, keys=[{"t": 0, "x": 520, "y": 960}, {"t": d * 0.3, "x": 570, "y": 930}, {"t": d * 0.6, "x": 510, "y": 970}, {"t": d, "x": 560, "y": 940}]),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "BRILLO", "#141414", "#5dff8ae6", 104, y=600)], sfx=[(0.1, "trazo", -20), (0.4, "brillo", -20)])


@v.plano(69, "parpadea: la estrella de cerca, enorme, titilando a toda prisa")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), brillo(540, 1080, 500, "#cfe4ff", 0.5, 0.3, pulso=[0.12, 0.25])] + titila(540, 1080, 1100, d, 12, z=0.5),
             cam(1.1, 1.2, (540, 1080)), "corte", hud=[cap(0.05, d - 0.02, "PARPADEO", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.05, "brillo", -16)])


@v.plano(70, "¿y los planetas?: Venus y Júpiter aparecen uno tras otro")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("venus", 330, 1050, 420, z=0.45, keys=aparece(0.05, 0.35)), OB("jupiter", 760, 1250, 480, z=0.45, keys=aparece(0.3, 0.35))],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿PLANETAS?", "#141414", "#ff3df2e6", 110, y=600)], sfx=[(0.05, "pop", -18), (0.3, "pop", -18)])


@v.plano(73, "Venus o Júpiter están mucho más cerca: los dos planetas se acercan a cámara con sus nombres")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo"), OB("venus", 300, 1000, 420, z=0.45, keys=[{"t": 0, "escala": 0.8}, {"t": d, "escala": 1.15, "ease": "suave"}]),
                     OB("jupiter", 770, 1280, 480, z=0.45, keys=[{"t": 0, "escala": 0.8}, {"t": d, "escala": 1.15, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1100)), "corte",
             hud=[cap(0.1, d - 0.05, "VENUS", "#141414", "#ffd23fe6", 80, y=720, x=300), cap(0.3, d - 0.05, "JÚPITER", "#141414", "#ffd23fe6", 80, y=960, x=770)],
             sfx=[(0.1, "whoosh", -18)])


@v.plano(80, "y se ven como un disco pequeñito: por el ocular, Júpiter es una bolita con bandas")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo"), visor(540, 1120, 370), OB("jupiter", 540, 1120, 280, z=0.5, keys=aparece(0.05, 0.35) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": 6}])],
             cam(1.0, 1.08, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "UN DISCO", "#141414", "#ffd23fe6", 110, y=520)], sfx=[(0.1, "pop", -18)])


@v.plano(87, "hecho de muchos puntos: el disco se llena de puntitos de luz")
def _(d):
    t = max(0.4, d * 0.4)
    return P(NEGRO, [BG("bg_espacio_hondo"), OB("jupiter", 540, 1080, 760, z=0.45, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                     OB("disco_puntos_a", 540, 1080, 820, z=0.5, keys=[{"t": 0, "op": 0, "escala": 0.9}, {"t": t, "op": 1, "escala": 1.0}])],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "MUCHOS PUNTOS", "#141414", "#2ff3ffe6", 100, y=560)], sfx=[(0.1, "brillo", -18)])


@v.plano(91, "cada punto tiembla hacia un lado: de cerca, los puntos del disco tiemblan cada uno a su aire")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo")] + puntos(540, 1080, 1000, d, 10),
             cam(1.3, 1.45, (520, 1040)), "corte", hud=[cap(0.15, d - 0.05, "TIEMBLAN", "#141414", "#ff3df2e6", 110, y=560)], sfx=[(0.1, "rumor", -20)])


@v.plano(97, "y los temblores se compensan: flechas opuestas a cada lado del disco se anulan")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo")] + puntos(540, 1080, 820, d, 10)
             + [flecha([[120, 900], [300, 900]], 0.1, 0.5, CIAN, 10, z=0.6), flecha([[960, 900], [780, 900]], 0.1, 0.5, CIAN, 10, z=0.6),
                flecha([[120, 1260], [300, 1260]], 0.3, 0.7, MAG, 10, z=0.6), flecha([[960, 1260], [780, 1260]], 0.3, 0.7, MAG, 10, z=0.6)],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "SE COMPENSAN", "#141414", "#5dff8ae6", 100, y=560)], sfx=[(0.1, "pop", -18), (0.3, "pop", -18)])


@v.plano(102, "el brillo queda quieto: Júpiter brilla fijo sobre las montañas y una estrella al lado parpadea")
def _(d):
    return P(NOCHE, [BG("bg_andes_noche"), OB("jupiter", 680, 660, 200, z=0.4), brillo(680, 660, 170, "#ffe0a8", 0.6, 0.35)]
             + titila(300, 640, 150, d, 9, z=0.35) + [senala(680, 660, 0.2, d - 0.05, 130, LIMA)],
             cam(1.0, 1.06, (560, 900)), "corte", hud=[cap(0.2, d - 0.05, "BRILLO QUIETO", "#141414", "#5dff8ae6", 100, y=1080)], sfx=[(0.2, "ding", -18)])


@v.plano(106, "¿y cerca del horizonte?: la cámara baja hasta una estrella pegada a las montañas")
def _(d):
    return P(NOCHE, [BG("bg_andes_noche"), flecha([[540, 700], [760, 1000]], 0.2, 0.7, MAG, 8, z=0.5)] + titila(800, 1060, 220, d, 10, z=0.35),
             cam(1.0, 1.1, (540, 800), (700, 1000)), "corte", hud=[cap(0.1, d - 0.05, "HORIZONTE", "#141414", "#ff3df2e6", 110, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(110, "hay más aire: la luz que baja recta cruza poco aire; la que llega de lado cruza muchísimo")
def _(d):
    s = C.SUELO["bg_campo_noche"]
    return P(NOCHE, [BG("bg_campo_noche"), OB("aire_capas_a", 540, 1000, 1300, z=0.3, keys=[{"t": 0, "x": 500}, {"t": d, "x": 600}]),
                     PZ("observadora", 300, s + 60, 520, z=0.55),
                     flecha([[330, 300], [330, 900]], 0.1, 0.5, CIAN, 8, z=0.5), flecha([[1060, 1120], [420, 1000]], 0.4, 0.9, NAR, 8, z=0.5)],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.05, d - 0.02, "MÁS AIRE", "#141414", "#ff9a3ae6", 110, y=600, x=700)], sfx=[(0.1, "trazo", -20), (0.4, "trazo", -20)])


@v.plano(113, "una estrella brillante puede destellar en colores: la estrella baja cambia de rojo a verde y a azul")
def _(d):
    return P(NOCHE, [BG("bg_andes_noche"), brillo(640, 1000, 300, "#ff8af0", 0.4, 0.3, pulso=[0.15, 0.3])] + titila(640, 1000, 560, d, 8, z=0.45, colores=True),
             cam(1.0, 1.08, (620, 1000)), "corte", hud=[cap(0.3, d - 0.05, "COLORES", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "brillo", -16), (0.5, "brillo", -18)])


@v.plano(121, "en el espacio, sin aire: el telescopio espacial pasa por encima de la Tierra")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo"), OB("tierra_azul", 540, 1900, 1600, z=0.35, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -5}]),
                     OB("hubble_esp", 540, 950, 600, z=0.5, keys=[{"t": 0, "x": 300, "rot": -8}, {"t": d, "x": 700, "rot": 4, "ease": "lineal"}])],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "SIN AIRE", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(126, "el Hubble las ve sin parpadeo: de cerca, el telescopio y una estrella fija y nítida delante")
def _(d):
    return P(NEGRO, [BG("bg_espacio_hondo"), OB("hubble_esp", 360, 1250, 640, z=0.5, keys=[{"t": 0, "rot": -10}, {"t": d, "rot": -4, "ease": "suave"}]),
                     OB("estrella_a", 780, 760, 420, z=0.45, keys=aparece(0.2, 0.4)),
                     flecha([[470, 1080], [700, 850]], 0.2, 0.7, LIMA, 6, disc=[18, 12], z=0.4)],
             cam(1.0, 1.06, (560, 1000)), "corte", hud=[cap(0.3, d - 0.05, "HUBBLE", "#141414", "#5dff8ae6", 110, y=1500)], sfx=[(0.2, "ding", -18)])


@v.plano(133, "esta noche, busca la luz que no tiembla: la mujer mira el cielo; un anillo marca el planeta quieto entre estrellas que parpadean")
def _(d):
    s = C.SUELO["bg_campo_noche"]
    return P(NOCHE, [BG("bg_campo_noche"), PZ("observadora", 330, s + 60, 860, z=0.55, keys=[{"t": 0, "x": 300}, {"t": d, "x": 340, "ease": "suave"}]),
                     OB("jupiter", 780, 640, 90, z=0.35), brillo(780, 640, 110, "#ffe0a8", 0.65, 0.3), senala(780, 640, 0.4, d - 0.05, 90, LIMA)]
             + titila(560, 500, 130, d, 9, z=0.3) + titila(930, 820, 110, d, 7, z=0.3),
             cam(1.0, 1.05, (560, 1000)), "corte", hud=[cap(0.2, d - 0.05, "ESTA NOCHE", "#141414", "#ffd23fe6", 110, y=1050, x=760)], sfx=[(0.4, "ding", -20)])


@v.plano(141, "¿será un planeta? (bucle): la estrella enorme vuelve a parpadear")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), brillo(540, 1100, 520, "#cfe4ff", 0.45, 0.3, pulso=[0.18, 0.35])] + titila(540, 1100, 1000, d, 9, keys=[{"t": 0, "rot": 6}, {"t": d, "rot": -6}]),
             cam(1.0, 1.12, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿PLANETA?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "brillo", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(20, "micro: la estrella lejana de cerca")(micro(NEGRO, lambda d: [BG("bg_espacio_hondo")] + titila(540, 1080, 700, d, 12), None, sfx="golpe"))
v.plano(118, "micro: destellos de colores de cerca")(micro(NOCHE, lambda d: [BG("bg_andes_noche")] + titila(540, 1080, 900, d, 12, colores=True), None, sfx="brillo"))
v.plano(131, "micro: el Hubble de cerca")(micro(NEGRO, lambda d: [BG("bg_espacio_hondo"), brillo(540, 1080, 400, "#cfe4ff", 0.3, 0.2), OB("hubble_esp", 540, 1080, 900, z=0.5, keys=[{"t": 0, "rot": -6}, {"t": d, "rot": -3}])],
                                                None, sfx="tic"))

golpes(v, n=7, deja=1.0, minimo=0.3, maximo=0.5)
partir(v, n=1)
v.construir("2026-12-10-banco-c-01-estrellas-parpadean", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1210, "db": -13},
            claves=["estrella", "parpadea", "planeta", "lejísimos", "cuarenta", "billones", "telescopio", "punto", "luz", "aire", "frías", "calientes",
                    "desvía", "segundo", "salta", "brillo", "planetas", "Venus", "Júpiter", "disco", "puntos", "compensan", "quieto", "horizonte",
                    "colores", "espacio", "Hubble", "noche", "tiembla"],
            ep_extra={"sfx_bajo_voz": True})
