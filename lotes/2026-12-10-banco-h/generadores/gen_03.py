"""03 · El relámpago del Catatumbo (el lugar con más rayos del mundo) — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-h.
Experimento del lote: gancho de HISTORIA (empieza con una escena).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210h as C  # noqa: E402
from comun_1210h import *  # noqa: E402,F401,F403
import ilus_1210h  # noqa: E402

SVG = ilus_1210h.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NOCHE = ["#05040e", "#2a2450"]
MAPA = ["#3e5a34", "#1a2a14"]
SECO = ["#f0c88a", "#7a5430"]
ESP = ["#02030a", "#0a1030"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
AGUA = C.SUELO["bg_catatumbo"]   # línea del agua (y=1180)


def destello(tiempos, d, caida=0.28, pico=1.0):
    """Claves de opacidad para un fogonazo en cada t de `tiempos` (sube de golpe y se apaga)."""
    encendido = bool(tiempos) and tiempos[0] <= 0.02   # ya encendido en el fotograma 0 (gancho)
    ks = [{"t": 0, "op": pico if encendido else 0}]
    for t in tiempos:
        if t >= d:
            continue
        if not (encendido and t <= 0.02):
            ks.append({"t": round(max(0.0, t - 0.01), 3), "op": 0, "ease": "lineal"})
        ks += [{"t": round(t + 0.03, 3), "op": pico, "ease": "lineal"},
               {"t": round(t + 0.09, 3), "op": pico * 0.35, "ease": "lineal"}, {"t": round(t + 0.13, 3), "op": pico * 0.9, "ease": "lineal"},
               {"t": round(t + caida, 3), "op": 0, "ease": "salida"}]
    return ks


def lago(tiempos, d):
    """El lago de noche y, encima, el mismo paisaje iluminado que se enciende en cada relámpago."""
    return [BG("bg_catatumbo"), {**BG("bg_catatumbo_luz", z=0.06), "keys": destello(tiempos, d)}]


def rayo(n, x, y_top, y_bot, tiempos, d, z=0.3):
    """Rayo que cae de y_top a y_bot en x y se ve solo en los fogonazos."""
    alto = y_bot - y_top
    return [OB(n, x, (y_top + y_bot) / 2, alto * 600 / 1500, z=z, keys=destello(tiempos, d, 0.5)),
            brillo(x, y_bot, 260, "#c8a8ff", 0.6, z - 0.01, keys=destello(tiempos, d, 0.5))]


def trueno(tiempos, d, db=-14):
    return [(t, "impacto" if i % 2 == 0 else "golpe", db - 2 * i) for i, t in enumerate(tiempos) if t < d] + [(min(d * 0.6, tiempos[0] + 0.3), "rumor", -16)]


def barca(x, d, ancho=520, z=0.5, rema=True):
    """La canoa del pescador en el agua (cabecea) y el pescador de pie con la pértiga, remando."""
    s = ancho / 1000
    yc = AGUA + 20 - (200 - 120) * s
    ks = [{"t": 0, "y": yc, "rot": -2}]
    t, sg = 0.6, 1
    while t < d + 0.6:
        ks.append({"t": round(t, 3), "y": yc + 6 * sg, "rot": 2 * sg, "ease": "suave"})
        t += 0.6
        sg = -sg
    suelo_canoa = AGUA + 20 - (200 - 112) * s
    alto = ancho * 0.95
    pz = PZ("pescador", x + 30 * s, suelo_canoa + 6, alto, z=z - 0.01)
    base = pz["y"]
    pz["keys"] = [{**k, "y": base + (k["y"] - yc)} for k in ks]
    remo_k = [{"t": 0, "rot": -10}] + ([{"t": round(0.4 + 0.8 * i, 3), "rot": 10 if i % 2 == 0 else -10, "ease": "suave"} for i in range(int(d / 0.8) + 2)] if rema else [])
    return [OB("canoa", x, yc, ancho, z=z, keys=ks), pz,
            OB("remo", x + 140 * s, suelo_canoa - alto * 0.18, alto * 0.22, z=z + 0.01, keys=remo_k)]


@v.plano(0, "gancho (escena): noche cerrada en el lago; un rayo enorme cae en el agua junto a la canoa y lo ilumina todo")
def _(d):
    T = [0.0, 0.45, 1.0, 1.5]
    return P(NOCHE, lago(T, d) + rayo("rayo_a", 640, 160, AGUA + 10, T, d) + barca(330, d, 420),
             cam(1.12, 1.0, (540, 1000), temblor=2), vineta=0.4, sfx=trueno(T, d, -10), energia=0.6)


@v.plano(5, "de pronto, el cielo se enciende: la nube de tormenta se ilumina por dentro, una y otra vez")
def _(d):
    T = [0.05, 0.4, 0.9]
    return P(NOCHE, lago(T, d) + [OB("nube_tormenta", 540, 650, 1150, z=0.3, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}]),
                                  {**OB("nube_tormenta_luz", 540, 650, 1150, z=0.31, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}]), "keys": destello(T, d, 0.35)}],
             cam(1.0, 1.05, (540, 800)), "corte", hud=[cap(0.15, d - 0.05, "SE ENCIENDE", "#141414", "#c8a8ffe6", 110, y=1150)], sfx=trueno(T, d, -14))


@v.plano(11, "un pescador rema a oscuras en Venezuela: la canoa avanza despacio con el pescador de pie")
def _(d):
    T = [0.9]
    return P(NOCHE, lago(T, d) + barca(560, d, 760) + rayo("rayo_c", 900, 300, AGUA, T, d, z=0.2)
             + [flecha([[360, AGUA + 120], [200, AGUA + 150]], 0.2, 0.6, "#8a80c0aa", 5, punta=False, z=0.45)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[contexto(0.2, d - 0.05, "VENEZUELA")], sfx=[(0.2, "agua", -18)] + trueno(T, d, -20))


@v.plano(18, "un relámpago: la cara del pescador, sorprendido, se ilumina de golpe")
def _(d):
    T = [0.05]
    return P(NOCHE, lago(T, d) + [OB("pescador_cara", 540, 1150, 1000, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                                  {**fundido_blanco(destello(T, d, 0.3, 0.7), "#e8dcff")}],
             cam(1.0, 1.04, (540, 1050)), "corte", sfx=trueno(T, d, -10))


@v.plano(20, "y otro: un segundo rayo cae a la izquierda")
def _(d):
    T = [0.03]
    return P(NOCHE, lago(T, d) + rayo("rayo_b", 300, 200, AGUA, T, d) + barca(760, d, 360), cam(1.05, 1.0, (540, 1000)), "corte", sfx=trueno(T, d, -12))


@v.plano(22, "y otro más: un tercer rayo, más cerca, a la derecha")
def _(d):
    T = [0.03]
    return P(NOCHE, lago(T, d) + rayo("rayo_c", 780, 100, AGUA + 30, T, d) + barca(300, d, 360), cam(1.1, 1.0, (600, 1000), temblor=3), "corte", sfx=trueno(T, d, -10))


@v.plano(25, "¿mala suerte?: el pescador mira el cielo, con la pregunta")
def _(d):
    T = [0.5]
    return P(NOCHE, lago(T, d) + [OB("pescador_cara", 540, 1250, 900, z=0.5, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 2}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.0, d - 0.03, "¿MALA SUERTE?", "#141414", "#ff3df2e6", 96, y=600)], sfx=trueno(T, d, -18))


@v.plano(27, "no: aquí pasa casi trescientas noches al año: las hojas del calendario vuelan y corre la cifra")
def _(d):
    T = [0.3, 0.9, 1.5]
    hojas = [OB("calendario_hoja", 540, 1150, 360, z=0.55 + i * 0.01, keys=[{"t": 0, "op": 1, "rot": 0}, {"t": 0.15 + i * 0.25, "op": 1, "rot": 0, "x": 540, "y": 1150},
                                                                           {"t": 0.5 + i * 0.25, "op": 0, "rot": 40, "x": 820, "y": 900, "ease": "salida"}]) for i in range(4)]
    return P(NOCHE, lago(T, d) + rayo("rayo_a", 260, 300, AGUA, T, d, z=0.2) + [OB("calendario_taco", 540, 1150, 360, z=0.5)] + hojas,
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 300, max(0.6, d * 0.55), " NOCHES", contar_prefijo="≈", tam=110, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "roce", -18), (0.35, "roce", -20)] + trueno(T, d, -20))


@v.plano(35, "es el relámpago del Catatumbo: el lago entero con varios rayos a la vez")
def _(d):
    T1, T2, T3 = [0.05, 0.9], [0.4, 1.4], [0.7]
    return P(NOCHE, lago(sorted(T1 + T2 + T3), d) + rayo("rayo_a", 250, 250, AGUA, T1, d) + rayo("rayo_b", 600, 150, AGUA, T2, d) + rayo("rayo_c", 880, 300, AGUA, T3, d)
             + barca(560, d, 300, z=0.55),
             cam(1.0, 1.05, (540, 900)), "corte", hud=[cap(0.15, d - 0.05, "CATATUMBO", "#141414", "#c8a8ffe6", 120, y=600)], sfx=trueno(sorted(T1 + T2 + T3), d, -14), energia=0.7)


@v.plano(40, "en el lago de Maracaibo: el mapa con el lago en el centro, que se señala")
def _(d):
    return P(MAPA, [BG("bg_mapa_maracaibo"), senala(550, 930, 0.2, d - 0.05, 260, ORO),
                    {**OB("rayo_b", 380, 1180, 120, z=0.6), "keys": destello([0.5, 1.1], d)}],
             cam(1.05, 1.0, (540, 950)), "corte", hud=[cap(0.15, d - 0.05, "LAGO DE MARACAIBO", "#141414", "#ffd23fe6", 84, y=560)], sfx=[(0.2, "trazo", -18), (0.5, "zap", -22)])


@v.plano(45, "según la NASA: un satélite cruza sobre la Tierra de noche y vigila las tormentas")
def _(d):
    return P(ESP, [BG("bg_esp_violeta"), OB("tierra_noche", 540, 1500, 1300, z=0.4, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -4}]),
                   OB("satelite_obs", 540, 800, 420, z=0.55, keys=[{"t": 0, "x": 160}, {"t": d, "x": 860, "ease": "lineal"}]),
                   flecha([[540, 900], [540, 1100]], 0.3, 0.7, CIAN, 6, disc=[14, 10], z=0.5)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "NASA", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.2, "senal", -18)])


@v.plano(48, "es el lugar con más rayos del planeta: la Tierra gira y en Venezuela brillan relámpagos")
def _(d):
    return P(ESP, [BG("bg_esp_petroleo"), OB("tierra_azul", 540, 1080, 760, z=0.45, keys=[{"t": 0, "rot": -6}, {"t": d, "rot": 6}]),
                   {**brillo(400, 1020, 120, "#e8d8ff", 0.9, 0.5), "keys": destello([0.2, 0.6, 1.0, 1.4], d, 0.3)}, senala(400, 1020, 0.15, d - 0.05, 90, MAG)],
             cam(1.0, 1.05, (500, 1060)), "corte", hud=[cap(0.02, d - 0.03, "MÁS RAYOS", "#ffffff", "#ff3df2e6", 120, y=560)], sfx=[(0.2, "zap", -20), (0.6, "zap", -22)])


@v.plano(56, "más de doscientos por kilómetro cuadrado cada año: un cuadrado marcado en el lago recibe rayo tras rayo")
def _(d):
    T = [0.1, 0.5, 0.8, 1.2, 1.6, 2.0]
    return P(NOCHE, lago(T, d) + rayo("rayo_a", 450, 300, AGUA + 60, T[0::2], d) + rayo("rayo_b", 640, 260, AGUA + 60, T[1::2], d)
             + [{"tipo": "forma", "forma": "rect", "ancho": 440, "alto": 150, "relleno": "#ffffff", "op_relleno": 0, "grosor": 8, "borde": CIAN,
                 "x": 540, "y": AGUA + 90, "z": 0.6, "keys": aparece(0.05, 0.3)}],
             cam(1.0, 1.04, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 200, max(0.6, d * 0.5), " / KM²", contar_prefijo="+", tam=120, color="#141414", capsula="#2ff3ffe6", y=600)],
             sfx=trueno(T, d, -18))


@v.plano(64, "¿por qué justo aquí?: el mapa del lago y una interrogación que late")
def _(d):
    return P(MAPA, [BG("bg_mapa_maracaibo"), senala(550, 930, 0.1, d - 0.05, 230, MAG)],
             cam(1.0, 1.06, (540, 950)), "corte", hud=[cap(0.05, d - 0.03, "¿POR QUÉ AQUÍ?", "#141414", "#ff3df2e6", 104, y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(68, "el lago está casi rodeado de montañas, los Andes: una línea dorada recorre las montañas alrededor del lago")
def _(d):
    t1 = max(0.8, d * 0.6)
    return P(MAPA, [BG("bg_mapa_maracaibo"),
                    flecha([[140, 560], [130, 900], [150, 1300], [400, 1500], [700, 1500], [960, 1300], [960, 900], [940, 640]], 0.1, t1, ORO, 12, z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "LOS ANDES", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "trazo", -18)])


@v.plano(77, "por la noche, el aire frío baja de las cumbres: flechas azules bajan por las laderas nevadas")
def _(d):
    els = [BG("bg_andes_noche")]
    for i, (p0, p1) in enumerate((((430, 660), (300, 1180)), ((740, 720), (880, 1200)), ((150, 780), (80, 1200)), ((600, 900), (560, 1250)))):
        ti = 0.1 + i * 0.15
        els.append(flecha([list(p0), list(p1)], ti, ti + 0.6, "#7fd8ff", 12, z=0.6))
    els.append(polvo("#cfefff", 40, (100, 700, 980, 1250), 4))
    return P(["#020616", "#141e36"], els, cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(0.2, d - 0.05, "AIRE FRÍO", "#141414", "#7fd8ffe6", 120, y=560)], sfx=[(0.1, "whoosh", -16), (0.4, "roce", -20)])


@v.plano(87, "¿y qué encuentra?: el lago de noche, quieto, y la pregunta")
def _(d):
    return P(NOCHE, lago([], d) + barca(540, d, 340, rema=False), cam(1.05, 1.0, (540, 1050)), "corte",
             hud=[cap(0.05, d - 0.03, "¿QUÉ ENCUENTRA?", "#141414", "#ff3df2e6", 100, y=600)], sfx=[(0.1, "senal", -18)])


@v.plano(90, "aire caliente y húmedo sobre el lago: el vapor sube del agua en flechas naranjas")
def _(d):
    els = lago([], d)
    for i, x in enumerate((220, 430, 650, 860)):
        ti = 0.05 + i * 0.12
        els.append(flecha([[x, AGUA + 60], [x + 30, AGUA - 200], [x - 10, AGUA - 420]], ti, ti + 0.7, "#ff9a4a", 12, z=0.6))
    els.append(polvo("#ffd8b0", 50, (100, 700, 980, 1250), 6))
    return P(NOCHE, els, cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "AIRE CALIENTE", "#141414", "#ff9a4ae6", 110, y=560)], sfx=[(0.1, "roce", -18)])


@v.plano(97, "chocan: las flechas frías bajan, las calientes suben y chocan en el centro con un fogonazo")
def _(d):
    t = min(0.4, d * 0.5)
    return P(NOCHE, lago([t], d) + [flecha([[120, 500], [480, 840]], 0.0, t, "#7fd8ff", 14, z=0.6), flecha([[960, 500], [600, 840]], 0.0, t, "#7fd8ff", 14, z=0.6),
                                    flecha([[540, AGUA], [540, 920]], 0.0, t, "#ff9a4a", 14, z=0.6), fundido_blanco(destello([t], d, 0.3, 0.6), "#e8dcff")],
             cam(1.0, 1.08, (540, 900), temblor=3), "corte", hud=[cap(0.0, d - 0.03, "¡CHOCAN!", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(t, "impacto", -12)], energia=0.85)


@v.plano(100, "y estalla la tormenta: la nube crece de golpe, se enciende y los rayos caen sin parar")
def _(d):
    T = [0.2, 0.55, 0.9, 1.3]
    return P(NOCHE, lago(T, d) + [OB("nube_tormenta", 540, 600, 1200, z=0.25, keys=[{"t": 0, "escala": 0.5, "y": 800}, {"t": 0.5, "escala": 1.0, "y": 600, "ease": "salida"}]),
                                  {**OB("nube_tormenta_luz", 540, 600, 1200, z=0.26), "keys": [{"t": 0, "escala": 0.5, "y": 800}, {"t": 0.5, "escala": 1.0, "y": 600, "ease": "salida"}] + destello(T, d, 0.3)}]
             + rayo("rayo_a", 420, 800, AGUA, T[0::2], d, z=0.3) + rayo("rayo_c", 700, 800, AGUA, T[1::2], d, z=0.3),
             cam(1.05, 1.0, (540, 900), temblor=3), "corte", hud=[cap(0.0, d - 0.03, "¡TORMENTA!", "#ffffff", "#8a5affe6", 110, y=1100)], sfx=trueno(T, d, -10), energia=0.95)


@v.plano(103, "a veces durante nueve horas seguidas: el lago con rayos que no paran y corre la cifra")
def _(d):
    T = [0.1, 0.45, 0.8, 1.2, 1.6, 2.0, 2.4]
    return P(NOCHE, lago(T, d) + rayo("rayo_b", 300, 250, AGUA, T[0::3], d) + rayo("rayo_a", 620, 200, AGUA, T[1::3], d) + rayo("rayo_c", 880, 300, AGUA, T[2::3], d),
             cam(1.0, 1.06, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 9, max(0.6, d * 0.55), " HORAS", tam=130, color="#141414", capsula="#ffd23fe6", y=600)], sfx=trueno(T, d, -18))


@v.plano(108, "durante siglos, los marineros lo usaron para orientarse: un velero navega de noche hacia los relámpagos lejanos")
def _(d):
    T = [0.3, 1.0, 1.7]
    return P(NOCHE, lago(T, d) + rayo("rayo_b", 860, 700, AGUA, T, d, z=0.2)
             + [OB("bergantin", 380, AGUA - 220, 600, z=0.5, keys=[{"t": 0, "x": 300, "rot": -2}, {"t": d, "x": 440, "rot": 2, "ease": "suave"}]),
                {"tipo": "forma", "forma": "rect", "ancho": 1400, "alto": 800, "relleno": ["#1a1640", "#020208"], "x": 540, "y": AGUA + 50 + 400, "z": 0.55},
                flecha([[560, AGUA - 300], [800, AGUA - 380]], 0.3, 0.9, ORO, 7, disc=[18, 12], z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "PARA ORIENTARSE", "#141414", "#ffd23fe6", 96, y=560)], sfx=[(0.2, "ola", -18)] + trueno(T, d, -22))


@v.plano(116, "lo llaman el Faro de Maracaibo: los relámpagos lejanos brillan como la luz de un faro sobre el lago")
def _(d):
    T = [0.1, 0.6, 1.1, 1.6]
    return P(NOCHE, lago(T, d) + rayo("rayo_a", 540, 400, AGUA, T, d, z=0.2)
             + [{**brillo(540, 800, 500, "#e8d8ff", 0.8, 0.21), "keys": destello(T, d, 0.4)}, OB("bergantin", 200, AGUA - 130, 380, z=0.5)],
             cam(1.0, 1.06, (540, 950)), "corte", hud=[cap(0.15, d - 0.05, "FARO DE MARACAIBO", "#141414", "#ffd23fe6", 84, y=560)], sfx=trueno(T, d, -18))


@v.plano(122, "pero en dos mil diez: un fundido de calor y corre el año")
def _(d):
    return P(SECO, [BG("bg_lago_seco"), OB("sol_dibujo", 780, 520, 420, z=0.3, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 25}])],
             cam(1.05, 1.0, (540, 1000)), "corte",
             hud=[contador(0.05, d - 0.05, 2000, 2010, max(0.5, d * 0.5), "", miles=False, tam=140, color="#ffffff", capsula="#ff3d3de6", y=600)], sfx=[(0.05, "whoosh", -16)])


@v.plano(127, "una sequía lo apagó durante meses: una barca varada en el barro cuarteado bajo un sol blanco")
def _(d):
    s = C.SUELO["bg_lago_seco"]
    return P(SECO, [BG("bg_lago_seco"), OB("sol_dibujo", 780, 520, 420, z=0.3, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 20}]),
                    brillo(780, 520, 400, "#fff6d8", 0.5, 0.29, pulso=[0.08, 1.4]),
                    OB("bote", 480, s + 140, 640, z=0.5, keys=[{"t": 0, "rot": -6}, {"t": d, "rot": -8}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "SEQUÍA", "#ffffff", "#ff3d3de6", 130, y=560)], sfx=[(0.2, "roce", -18)], energia=0.35)


@v.plano(133, "luego volvió: de vuelta la noche en el lago y un rayo enorme")
def _(d):
    T = [0.05, 0.5]
    return P(NOCHE, lago(T, d) + rayo("rayo_a", 540, 150, AGUA, T, d) + barca(260, d, 360),
             cam(1.1, 1.0, (540, 1000), temblor=2), "corte", hud=[cap(0.1, d - 0.05, "VOLVIÓ", "#141414", "#c8a8ffe6", 130, y=560)], sfx=trueno(T, d, -10), energia=0.8)


@v.plano(135, "¿lo has visto alguna vez? (bucle): la canoa en el lago y el rayo que cae a su lado, como al principio")
def _(d):
    T = [0.1, 0.7]
    return P(NOCHE, lago(T, d) + rayo("rayo_a", 640, 160, AGUA + 10, T, d) + barca(330, d, 420),
             cam(1.0, 1.1, (540, 1000)), "corte", sfx=trueno(T, d, -16))


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(31, "micro: trescientas")(micro(NOCHE, lambda d: lago([0.02], d) + rayo("rayo_c", 540, 200, AGUA, [0.02], d), "≈300", sfx="zap", foco=(540, 900)))
v.plano(55, "micro: rayos")(micro(NOCHE, lambda d: lago([0.02], d) + rayo("rayo_a", 540, 200, AGUA, [0.02], d), None, sfx="zap", foco=(540, 800)))
v.plano(115, "micro: el faro")(micro(NOCHE, lambda d: lago([0.02], d) + rayo("rayo_b", 540, 300, AGUA, [0.02], d) + [OB("bergantin", 300, AGUA - 160, 460, z=0.5)], None, sfx="zap", foco=(480, 900)))
v.plano(131, "micro: meses")(micro(SECO, lambda d: [BG("bg_lago_seco"), OB("bote", 540, 1300, 900, z=0.5, keys=[{"t": 0, "rot": -6}])], "MESES", sfx="tic", foco=(540, 1250)))

golpes(v, n=5, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-h-03-relampago-catatumbo", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1212, "db": -13},
            claves=["Noche", "lago", "cielo", "enciende", "pescador", "Venezuela", "relámpago", "otro", "suerte", "trescientas", "noches",
                    "Catatumbo", "Maracaibo", "NASA", "rayos", "planeta", "doscientos", "kilómetro", "aquí", "montañas", "Andes", "frío",
                    "cumbres", "caliente", "húmedo", "Chocan", "tormenta", "nueve", "horas", "marineros", "orientarse", "Faro", "dos", "sequía",
                    "meses", "volvió"],
            ep_extra={"sfx_bajo_voz": True})
