"""01 · Su señal tarda un día (la Voyager 1, lo más lejano que hemos construido) — método denso, estilo del vídeo largo.
Lote 2026-12-09-banco-e. Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209e as C  # noqa: E402
from comun_1209e import *  # noqa: E402,F401,F403
import ilus_1209e  # noqa: E402

SVG = ilus_1209e.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
VW, VH = 1000, 760   # lienzo de la sonda (la antena está en 520, 300)


def hondo():
    return BG("bg_espacio_hondo")


def sonda(x, y, ancho, z=0.5, keys=None, **k):
    return OB("voyager", x, y, ancho, z=z, keys=list(keys or []), **k)


def plato(x, y, ancho):
    """Centro de la antena de la sonda dibujada en (x, y) con ese ancho."""
    s = ancho / VW
    return x + (520 - VW / 2) * s, y + (300 - VH / 2) * s


def senal(x0, y0, x1, y1, t0, t1, color=CIAN, z=0.4):
    """Señal de radio: trazo discontinuo de un punto a otro."""
    return flecha([[x0, y0], [x1, y1]], t0, t1, color, 6, disc=[22, 16], z=z)


@v.plano(0, "gancho: la Voyager enorme gira despacio y de su antena salen ondas de radio hacia nosotros")
def _(d):
    px, py = plato(540, 1060, 980)
    return P(NEGRO, [hondo(), sonda(540, 1060, 980, z=0.5, keys=arranque(540, 1060, d, "arriba", 240, 30) + [{"t": 0, "rot": -10}, {"t": d, "rot": 4}])]
             + ondas(px, py + 10, 0.05, d, 0.42, r1=520, color=CIAN, dur=1.0, z=0.6, grosor=10),
             cam(1.18, 1.0, (540, 1060)), vineta=0.45, sfx=[(0.0, "senal", -12), (0.05, "whoosh", -16), (0.5, "senal", -18)])


@v.plano(5, "es la nave más lejana: la Tierra pequeña abajo y la sonda diminuta muy arriba, unidas por una línea larguísima")
def _(d):
    return P(NEGRO, [hondo(), OB("tierra_azul", 220, 1320, 220, z=0.4, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 10}]),
                     sonda(860, 660, 150, z=0.5, keys=[{"t": 0, "x": 760, "y": 780}, {"t": d, "x": 880, "y": 640, "ease": "suave"}]),
                     senal(290, 1250, 820, 700, 0.1, max(0.6, d * 0.6), LIMA)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "LA MÁS LEJANA", "#141414", "#5dff8ae6", 100, y=560)],
             sfx=[(0.05, "whoosh", -16), (0.3, "ding", -18)])


@v.plano(10, "se llama Voyager 1: la sonda de cerca, de tres cuartos, y un anillo que la señala")
def _(d):
    return P(NEGRO, [hondo(), sonda(540, 1060, 900, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": 0}, {"t": d, "rot": -5}]),
                     senala(540, 1060, 0.3, d - 0.05, 470, ORO)],
             cam(1.0, 1.06, (540, 1060)), "corte", hud=[cap(0.25, d - 0.05, "VOYAGER 1", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.05, "whoosh", -16), (0.3, "brillo", -16)])


@v.plano(15, "despegó en 1977: el cohete sube al amanecer con su llama, contador del año")
def _(d):
    s = C.SUELO["bg_amanecer"]
    return P(["#1a1030", "#f2a860"], [BG("bg_amanecer"),
                                      OB("cohete_voy", 540, 1100, 300, z=0.5, keys=[{"t": 0, "y": 1180}, {"t": d, "y": 760, "ease": "entrada"}] + [{"t": 0, "rot": 0}, {"t": d, "rot": 2}]),
                                      brillo(540, 1500, 260, "#ffb040", 0.7, 0.45, pulso=[0.2, 0.2]), polvo("#ffe0b0", 30, (300, 1300, 780, s + 120), 4)],
             cam(1.0, 1.05, (540, 1150), temblor=4), "corte",
             hud=[contador(0.1, d - 0.05, 1950, 1977, max(0.6, d * 0.55), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.05, "rumor", -12), (0.3, "whoosh", -16)], energia=0.8)


@v.plano(19, "micro: la llama del cohete de cerca")
def _(d):
    return P(["#1a1030", "#f2a860"], [BG("bg_amanecer"), OB("cohete_voy", 540, 700, 560, z=0.5, keys=[{"t": 0, "y": 760}, {"t": d, "y": 640}]),
                                      brillo(540, 1300, 300, "#ffd070", 0.8, 0.45, pulso=[0.25, 0.15])],
             cam(1.3, 1.4, (540, 1150), temblor=6), "corte", sfx=[(0.01, "rumor", -14)])


@v.plano(22, "lleva casi cincuenta años volando: la sonda cruza las estrellas y deja atrás Júpiter y Neptuno")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("jupiter", 260, 900, 300, z=0.3, keys=[{"t": 0, "x": 520}, {"t": d, "x": 120}]),
                     OB("neptuno", 900, 1300, 180, z=0.32, keys=[{"t": 0, "x": 1100}, {"t": d, "x": 760}]),
                     sonda(560, 1080, 520, z=0.5, keys=[{"t": 0, "x": 440, "rot": -6}, {"t": d, "x": 640, "rot": 2}]),
                     flecha([[160, 1130], [300, 1110]], 0.1, 0.5, CIAN, 6, punta=False, z=0.4)],
             cam(1.0, 1.05, (540, 1080)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 49, max(0.6, d * 0.55), " AÑOS", contar_prefijo="≈", tam=120, color="#141414", capsula="#2ff3ffe6", y=560)],
             sfx=[(0.1, "whoosh", -18), (0.3, "tictac", -22, {"dur": 0.8})])


@v.plano(27, "a unos sesenta y un mil km/h: la sonda pasa disparada con líneas de velocidad")
def _(d):
    return P(NEGRO, [hondo(), sonda(540, 1060, 760, z=0.5, keys=[{"t": 0, "x": 160, "escala": 0.8}, {"t": d, "x": 860, "escala": 1.0, "ease": "lineal"}])]
             + lineas_vel(420, 960, 3, "#bfe6ffcc") + lineas_vel(380, 1180, 5, "#bfe6ffcc") + lineas_vel(500, 1320, 7, "#bfe6ffcc"),
             cam(1.0, 1.04, (540, 1060), temblor=3), "corte",
             hud=[contador(0.1, d - 0.05, 0, 61000, max(0.6, d * 0.55), " KM/H", tam=110, color="#141414", capsula="#2ff3ffe6", y=560)],
             sfx=[(0.02, "whoosh", -12), (0.3, "zap", -20)], energia=0.85)


@v.plano(36, "¿y dónde está ahora?: espacio hondo; un anillo busca un puntito entre las estrellas")
def _(d):
    return P(NEGRO, [hondo(), sonda(760, 820, 90, z=0.5, keys=late(0.4, 2, 0.3, 0.3)), brillo(760, 820, 90, "#bfe6ff", 0.5, 0.45, pulso=[0.2, 0.6]),
                     senala(760, 820, 0.35, d - 0.05, 110, MAG)],
             cam(1.0, 1.15, (600, 960), (720, 860)), "corte", hud=[cap(0.1, d - 0.05, "¿DÓNDE ESTÁ?", "#141414", "#ff3df2e6", 110, y=560)],
             sfx=[(0.1, "senal", -18), (0.35, "pop", -18)])


@v.plano(40, "la luz de la Luna tarda poco más de un segundo: un rayo va de la Luna a la Tierra en un instante")
def _(d):
    return P(NEGRO, [BG("bg_espacio"), OB("tierra_azul", 300, 1180, 420, z=0.45, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 8}]),
                     OB("luna_llena", 820, 820, 240, z=0.45, keys=aparece(0.0, 0.3)),
                     flecha([[720, 880], [470, 1060]], 0.3, 0.55, ORO, 10, z=0.5)],
             cam(1.0, 1.05, (560, 1000)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 1.3, max(0.5, d * 0.4), " S", decimales=1, tam=130, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.3, "zap", -18)])


@v.plano(53, "la del Sol, unos ocho minutos: el Sol enorme a la izquierda y el rayo tarda más en llegar a la Tierra")
def _(d):
    return P(NEGRO, [BG("bg_espacio")] + sol(120, 960, 300, 0.4) + [OB("tierra_azul", 880, 1080, 200, z=0.45, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 8}]),
                                                         flecha([[420, 990], [760, 1060]], 0.1, max(0.6, d * 0.75), ORO, 10, z=0.5)],
             cam(1.0, 1.05, (520, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 8, max(0.5, d * 0.5), " MIN", tam=130, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.1, "brillo", -18), (0.3, "trazo", -20)])


@v.plano(59, "la señal de la Voyager, veinticuatro horas: de la sonda diminuta sale un trazo larguísimo hacia la Tierra")
def _(d):
    return P(NEGRO, [hondo(), sonda(900, 600, 120, z=0.5, keys=late(0.0, 2, 0.2, 0.4)),
                     OB("tierra_azul", 170, 1380, 160, z=0.45, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 8}]),
                     senal(860, 660, 230, 1320, 0.1, max(0.8, d * 0.9), CIAN)],
             cam(1.0, 1.04, (540, 980)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 24, max(0.6, d * 0.7), " HORAS", tam=130, color="#141414", capsula="#2ff3ffe6", y=560)],
             sfx=[(0.1, "senal", -16)])


@v.plano(66, "en noviembre de dos mil veintiséis: hoja de calendario que cae y una antena que escucha de noche")
def _(d):
    s = C.SUELO["bg_antena_noche"]
    return P(NEGRO, [BG("bg_antena_noche"), PZ("antena_dsn", 640, s, 820, z=0.45, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 2}]),
                     OB("calendario_hoja", 280, 980, 360, z=0.6, keys=cae(0.05, 0.6, 600, 980) + [{"t": 0, "rot": -8}, {"t": d, "rot": -4}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.3, d - 0.05, "NOV · 2026", "#ffffff", "#c0392be6", 110, y=560)],
             sfx=[(0.35, "golpe", -18), (0.1, "senal", -22)])


@v.plano(72, "llegó a un día luz: una regla de luz va de la Tierra a la sonda y se ilumina")
def _(d):
    return P(NEGRO, [hondo(), OB("tierra_azul", 160, 1180, 180, z=0.45),
                     sonda(910, 880, 160, z=0.5, keys=late(0.6, 2, 0.2, 0.3)),
                     flecha([[250, 1150], [830, 910]], 0.05, max(0.5, d * 0.5), ORO, 14, z=0.5),
                     brillo(910, 880, 130, "#ffe6a0", 0.6, 0.46, keys=[{"t": 0, "op": 0}, {"t": max(0.5, d * 0.5), "op": 1}])],
             cam(1.0, 1.06, (540, 1020)), "corte", hud=[cap(0.2, d - 0.05, "1 DÍA LUZ", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.1, "trazo", -18), (0.5, "ding", -16)])


@v.plano(77, "casi veintiséis mil millones de kilómetros: la línea se alarga y la Tierra se hace un punto")
def _(d):
    return P(NEGRO, [hondo(), OB("tierra_azul", 200, 1250, 200, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 0.35, "ease": "suave"}]),
                     sonda(860, 760, 220, z=0.5, keys=[{"t": 0, "x": 800, "y": 820}, {"t": d, "x": 900, "y": 700}]),
                     senal(240, 1210, 800, 800, 0.05, max(0.6, d * 0.7), LIMA)],
             cam(1.08, 1.0, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "26.000 MILLONES DE KM", "#141414", "#5dff8ae6", 72, y=560)],
             sfx=[(0.05, "whoosh", -18)])


@v.plano(83, "en 2012 ya había salido de la burbuja del Sol: la sonda cruza el borde brillante de la burbuja")
def _(d):
    t = max(0.6, d * 0.55)
    return P(NEGRO, [hondo(), OB("burbuja_sol", 620, 1060, 1100, z=0.4, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                     sonda(300, 1000, 120, z=0.5, keys=[{"t": 0, "x": 330, "y": 820}, {"t": t, "x": 170, "y": 760, "ease": "suave"}, {"t": d, "x": 120, "y": 740}]),
                     brillo(190, 780, 140, "#7ad8ff", 0.0, 0.45, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}, {"t": d, "op": 0.3}])],
             cam(1.0, 1.05, (500, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 1977, 2012, max(0.6, d * 0.5), "", miles=False, tam=130, color="#141414", capsula="#2ff3ffe6", y=560)],
             sfx=[(t, "zap", -16), (0.1, "rumor", -22)])


@v.plano(92, "micro: el borde de la burbuja de cerca, que destella")
def _(d):
    return P(NEGRO, [hondo(), OB("burbuja_sol", 980, 1060, 1800, z=0.4), brillo(330, 1060, 200, "#7ad8ff", 0.7, 0.45, pulso=[0.3, 0.2])],
             cam(1.25, 1.4, (380, 1060)), "corte", hud=[cap(0.0, d - 0.02, "BURBUJA DEL SOL", "#141414", "#2ff3ffe6", 90, y=560)], sfx=[(0.01, "brillo", -16)])


@v.plano(95, "fue la primera nave en llegar al espacio entre las estrellas: la sonda sola entre estrellas y nebulosas")
def _(d):
    return P(NEGRO, [hondo(), sonda(540, 1080, 620, z=0.5, keys=[{"t": 0, "rot": -4, "escala": 0.9}, {"t": d, "rot": 4, "escala": 1.0}]),
                     fugaz(0.2, 900, 500, 600, 700)],
             cam(1.0, 1.06, (540, 1060)), "corte", hud=[cap(0.15, d - 0.05, "LA PRIMERA", "#141414", "#ffd23fe6", 120, y=560)],
             sfx=[(0.15, "ding", -16)])


@v.plano(102, "micro: entre las estrellas")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), brillo(540, 1000, 160, "#bfe6ff", 0.4, 0.45, pulso=[0.2, 0.5]), sonda(540, 1000, 200, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 6}]),
                     fugaz(0.05, 900, 700, 650, 860)],
             cam(1.3, 1.45, (540, 1000)), "corte", sfx=[(0.01, "fugaz", -20)])


@v.plano(106, "lleva un disco dorado: el disco gira enorme y brilla")
def _(d):
    return P(NEGRO, [hondo(), brillo(540, 1040, 560, "#ffd070", 0.45, 0.4, pulso=[0.1, 1.2]),
                     {**OB("disco_oro", 540, 1040, 760, z=0.5, keys=aparece(0.0, 0.4)), "anim": {"girar": 25}}],
             cam(1.0, 1.06, (540, 1040)), "corte", hud=[cap(0.3, d - 0.05, "DISCO DORADO", "#141414", "#ffd23fe6", 110, y=560)],
             sfx=[(0.1, "brillo", -14), (0.3, "ding", -18)])


@v.plano(111, "con sonidos y fotos de la Tierra: del disco salen notas musicales, una cámara y la Tierra")
def _(d):
    return P(NEGRO, [hondo(), {**OB("disco_oro", 540, 1120, 560, z=0.45), "anim": {"girar": 30}},
                     OB("nota_musical_a", 300, 860, 200, z=0.6, keys=lanza(0.05, 0.45, (540, 1120), (260, 820))),
                     OB("camara_flash", 820, 860, 240, z=0.6, keys=lanza(0.2, 0.6, (540, 1120), (820, 860))),
                     OB("tierra_azul", 540, 760, 220, z=0.6, keys=lanza(0.35, 0.75, (540, 1120), (540, 760)))],
             cam(1.0, 1.05, (540, 1000)), "corte", sfx=[(0.1, "pop", -16), (0.3, "pop", -16), (0.5, "pop", -16)])


@v.plano(117, "por si alguien lo encuentra: la sonda se aleja hacia una estrella lejana y una interrogación")
def _(d):
    return P(NEGRO, [hondo(), brillo(880, 620, 120, "#ffe6c8", 0.7, 0.3, pulso=[0.2, 1.0]),
                     sonda(400, 1200, 360, z=0.5, keys=[{"t": 0, "x": 360, "y": 1260, "escala": 1.0}, {"t": d, "x": 640, "y": 960, "escala": 0.5, "ease": "suave"}]),
                     flecha([[460, 1160], [820, 680]], 0.2, max(0.6, d * 0.7), MAG, 6, disc=[18, 14], z=0.4)],
             cam(1.0, 1.05, (600, 1000)), "corte", hud=[cap(0.2, d - 0.05, "¿ALGUIEN?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.2, "senal", -20)])


@v.plano(122, "cada año pierde cuatro vatios de energía: una barra de energía baja y la sonda se apaga un poco")
def _(d):
    t = max(0.6, d * 0.7)
    return P(NEGRO, [hondo(), sonda(540, 1060, 760, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0.6}]),
                     {"tipo": "barra", "x": 540, "y": 1380, "ancho": 640, "alto": 46, "color": ORO, "fondo": "#ffffff30", "z": 0.7,
                      "keys": [{"t": 0, "progreso": 0.55}, {"t": t, "progreso": 0.25, "ease": "suave"}]}],
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 4, max(0.5, d * 0.45), " W / AÑO", contar_prefijo="−", tam=110, color="#ffffff", capsula="#ff3d3de6", y=560)],
             sfx=[(0.1, "zap", -20), (0.4, "rumor", -24)], energia=0.4)


@v.plano(129, "y algún día dejará de hablarnos: la antena escucha de noche y las ondas que llegan se apagan")
def _(d):
    s = C.SUELO["bg_antena_noche"]
    return P(NEGRO, [BG("bg_antena_noche"), PZ("antena_dsn", 560, s, 900, z=0.45)]
             + [onda(300, 600, 0.1 + i * 0.5, 260, CIAN, 0.9, 0.5, 8) for i in range(3) if 0.1 + i * 0.5 < d - 0.3]
             + [{"tipo": "forma", "forma": "rect", "ancho": 1300, "alto": 2200, "relleno": "#000000", "x": 540, "y": 960, "z": 0.8,
                 "keys": [{"t": 0, "op": 0}, {"t": d, "op": 0.45}]}],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "SILENCIO", "#ffffff", "#3a3f56e6", 110, y=560)], sfx=[(0.1, "senal", -22)], energia=0.3)


@v.plano(135, "pero su señal todavía llega: una onda cruza el cielo, la antena la recibe y se ilumina")
def _(d):
    s = C.SUELO["bg_antena_noche"]
    t = max(0.5, d * 0.5)
    return P(NEGRO, [BG("bg_antena_noche"), PZ("antena_dsn", 560, s, 900, z=0.45, keys=[{"t": t, "escala": 1.0}, {"t": t + 0.15, "escala": 1.03}, {"t": t + 0.4, "escala": 1.0}]),
                     senal(980, 300, 440, 780, 0.05, t, LIMA), brillo(440, 800, 200, "#5dff8a", 0.0, 0.5, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}, {"t": d, "op": 0.6}]),
                     onda(440, 800, t, 300, LIMA, 0.8, 0.55, 8)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.25, d - 0.05, "TODAVÍA LLEGA", "#141414", "#5dff8ae6", 100, y=560)],
             sfx=[(t, "senal", -14), (t, "ding", -18)], energia=0.7)


@v.plano(140, "¿tú qué grabarías en ese disco? (bucle): el disco dorado gira y la sonda enorme vuelve con sus ondas")
def _(d):
    px, py = plato(540, 1060, 980)
    return P(NEGRO, [hondo(), sonda(540, 1060, 980, z=0.5, keys=[{"t": 0, "rot": 4, "escala": 0.9}, {"t": d, "rot": -8, "escala": 1.0}])]
             + ondas(px, py + 10, 0.1, d, 0.45, r1=520, color=CIAN, dur=1.0, z=0.6, grosor=10),
             cam(1.0, 1.12, (540, 1060)), "corte", hud=[cap(0.1, min(d - 0.05, 2.2), "¿QUÉ GRABARÍAS?", "#141414", "#ffd23fe6", 96, y=560)],
             sfx=[(0.1, "senal", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1060), y=560, tam=130):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, tam, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(3, "micro: un día")(micro(NEGRO, lambda d: [hondo(), sonda(540, 1060, 1200, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -4}])], "1 DÍA", cap_f="#2ff3ffe6", sfx="senal"))
v.plano(126, "micro: 4 vatios")(micro(NEGRO, lambda d: [hondo(), sonda(540, 1060, 1100, z=0.5, keys=[{"t": 0, "op": 1}, {"t": d, "op": 0.7}])], "−4 W", col="#ffffff", cap_f="#ff3d3de6", sfx="zap"))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-e-01-voyager-1", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1219, "db": -13},
            claves=["señal", "día", "lejana", "Voyager", "setenta", "cincuenta", "sesenta", "kilómetros", "ahora", "Luna", "segundo", "Sol", "minutos",
                    "veinticuatro", "horas", "noviembre", "luz", "millones", "doce", "burbuja", "primera", "estrellas", "disco", "dorado", "Tierra",
                    "cuatro", "vatios", "hablarnos", "llega", "grabarías"],
            ep_extra={"sfx_bajo_voz": True})
