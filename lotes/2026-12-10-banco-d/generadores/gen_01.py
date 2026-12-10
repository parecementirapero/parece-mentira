"""01 · Hay hielo en Mercurio — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-d.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210d as C  # noqa: E402
from comun_1210d import *  # noqa: E402,F401,F403
import ilus_1210d  # noqa: E402

SVG = ilus_1210d.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
ESP = ["#02030a", "#0a1030"]
CALOR = ["#2a0e04", "#080202"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SD = C.SUELO["bg_mercurio_dia"]


def mercurio(x, y, ancho, z=0.5, keys=None, hielo=True, giro=3):
    """Mercurio girando (el hielo de los polos brilla y late)."""
    n = "mercurio_hielo" if hielo else "mercurio"
    els = [IMG(n, ancho=ancho, x=x, y=y, z=z, anim={"girar": giro}, keys=list(keys or []))]
    return els


def sol_grande(x, y, ancho, z=0.3, keys=None):
    return [brillo(x, y, ancho * 0.9, "#ffcf6a", 0.6, z - 0.01, pulso=[0.08, 2.0]), IMG("sol_disco", ancho=ancho, x=x, y=y, z=z, anim={"girar": 2}, keys=list(keys or []))]


def sol_blanco():
    return [brillo(540, 520, 520, "#ffe6a8", 0.7, 0.07, pulso=[0.08, 1.6]),
            {"tipo": "forma", "forma": "circulo", "radio": 190, "relleno": "#fffdf2", "x": 540, "y": 520, "z": 0.075}]


def calor(y0=1200):
    """Ondas de calor que suben del suelo."""
    return [{**polvo("#ffb070", 30, (0, y0, 1080, 1700), 7), "vel": [0, -40]}]


@v.plano(0, "gancho: Mercurio enorme entra girando y el hielo del polo norte brilla")
def _(d):
    return P(ESP, [BG("bg_espacio_hondo"), estrellas(50, 4),
                   brillo(540, 760, 260, CIAN, 0.55, 0.52, pulso=[0.25, 0.6], keys=[{"t": 0, "op": 0.3}, {"t": 0.5, "op": 1}])]
             + mercurio(540, 1080, 1100, 0.5, keys=arranque(540, 1080, d, "abajo", 300, 40), giro=8),
             cam(1.12, 1.0, (540, 1000)), vineta=0.5, sfx=[(0.05, "brillo", -14), (0.2, "whoosh", -18)])


@v.plano(4, "el más cercano al Sol: el Sol enorme a la izquierda y Mercurio pequeño pasando muy cerca")
def _(d):
    return P(ESP, [BG("bg_espacio_hondo"), estrellas(40, 5)] + sol_grande(140, 1000, 1100)
             + mercurio(0, 0, 220, 0.55, keys=[{"t": 0, "x": 760, "y": 760}, {"t": d, "x": 820, "y": 1240, "ease": "suave"}])
             + [flecha([[700, 640], [900, 1000], [760, 1380]], 0.1, max(0.6, d * 0.8), ORO, 6, disc=[18, 14], punta=False, z=0.5)],
             cam(1.0, 1.06, (540, 1000)), "desenfoque", hud=[cap(0.2, d - 0.05, "EL MÁS CERCANO", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.1, "rumor", -18)])


@v.plano(9, "de día, el suelo llega a 430 grados: suelo gris quemado, el Sol blanco y la cifra que sube")
def _(d):
    return P(CALOR, [BG("bg_mercurio_dia")] + sol_blanco() + [brillo(540, 520, 420, "#fff2c8", 0.8, 0.08, pulso=[0.1, 1.2])] + calor()
             + [PZ("termometro", 860, SD + 20, 520, z=0.55, keys=aparece(0.1, 0.4))],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 430, max(0.8, d * 0.6), " °C", miles=False, tam=140, color="#ffffff", capsula="#ff3d3de6", y=600)],
             sfx=[(0.2, "rumor", -16)], energia=0.7)


@v.plano(18, "más que un horno: un horno de cocina encendido, al rojo")
def _(d):
    s = C.SUELO["bg_cocina"]
    return P(["#2a1a10", "#0a0604"], [BG("bg_cocina"), PZ("horno", 540, s + 40, 620, z=0.55, keys=aparece(0.05, 0.35)),
                                      brillo(540, s - 200, 260, "#ff8a2a", 0.7, 0.56, pulso=[0.2, 0.5])] + calor(900),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¡UN HORNO!", "#ffffff", "#ff3d3de6", 110, y=600)], sfx=[(0.1, "zap", -18)])


@v.plano(22, "¿cómo aguanta el hielo ahí?: un bloque de hielo sobre el suelo ardiente tiembla")
def _(d):
    return P(CALOR, [BG("bg_mercurio_dia")] + sol_blanco() + [PZ("hielo_bloque", 540, SD + 120, 520, z=0.55, keys=cae(0.0, min(0.5, d * 0.3), 600, SD - 140)),
                     brillo(540, SD - 120, 260, CIAN, 0.35, 0.54, pulso=[0.2, 0.4])] + calor(),
             cam(1.0, 1.06, (540, 1050), temblor=1), "corte", hud=[cap(0.2, d - 0.05, "¿CÓMO?", "#141414", "#2ff3ffe6", 130, y=600)],
             sfx=[(min(0.5, d * 0.3) * 0.75, "golpe", -14)])


@v.plano(27, "Mercurio gira casi derecho: su eje vertical, y la Tierra al lado con el suyo inclinado")
def _(d):
    return P(ESP, [BG("bg_espacio_hondo"), estrellas(40, 6)] + mercurio(360, 1000, 520, 0.5, hielo=False, giro=12)
             + [flecha([[360, 660], [360, 1340]], 0.05, 0.5, CIAN, 8, punta=False, z=0.6),
                IMG("tierra_azul", ancho=360, x=820, y=1050, z=0.45, anim={"girar": 10}, keys=[{"t": 0, "op": 0}, {"t": 0.4, "op": 0.85}]),
                flecha([[740, 800], [900, 1300]], 0.5, 0.9, "#ffffff99", 6, punta=False, z=0.6)],
             cam(1.0, 1.04, (560, 1000)), "corte", hud=[cap(0.3, d - 0.05, "CASI DERECHO", "#141414", "#2ff3ffe6", 104, y=560)], sfx=[(0.1, "trazo", -20)])


@v.plano(33, "en los polos el Sol va rozando el horizonte: el Sol medio escondido y las sombras larguísimas")
def _(d):
    return P(ESP, [BG("bg_mercurio_polo"), brillo(80, 1140, 380, "#ffd890", 0.7, 0.1, pulso=[0.1, 1.5]),
                   {**brillo(80, 1140, 120, "#ffffff", 0.9, 0.11), "keys": [{"t": 0, "x": 40}, {"t": d, "x": 160}]},
                   flecha([[140, 1110], [1060, 1080]], 0.1, max(0.6, d * 0.7), "#fff0b8cc", 6, punta=False, z=0.3)],
             cam(1.0, 1.06, (480, 1150)), "corte", hud=[cap(0.15, d - 0.05, "LOS POLOS", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "rumor", -20)], energia=0.4)


@v.plano(45, "el fondo de algunos cráteres nunca ve la luz: el cráter cortado, la luz rasante no llega al fondo")
def _(d):
    return P(ESP, [BG("bg_espacio_hondo"), estrellas(30, 7),
                   OB("crater_sombra", 540, 1548, 1200, z=0.5, keys=[{"t": 0, "y": 1580}, {"t": d, "y": 1540, "ease": "suave"}]),
                   flecha([[0, 1180], [560, 1250]], 0.05, 0.5, ORO, 10, z=0.6)] + tacha(560, 1700, min(0.8, d * 0.5), 90),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "NUNCA VE LA LUZ", "#ffffff", "#141428e6", 96, y=600)], sfx=[(min(0.8, d * 0.5), "zap", -18)])


@v.plano(55, "ahí dentro, 170 grados bajo cero: zoom al fondo del cráter oscuro y la cifra baja")
def _(d):
    return P(ESP, [BG("bg_espacio_hondo"), OB("crater_sombra", 540, 1380, 1700, z=0.5),
                   brillo(540, 1620, 200, CIAN, 0.35, 0.55, pulso=[0.2, 0.8]), {**polvo("#dff8ff", 30, (200, 1250, 880, 1650), 9), "vel": [0, 15]}],
             cam(1.05, 1.15, (540, 1450)), "corte",
             hud=[contador(0.15, d - 0.05, 0, -170, max(0.7, d * 0.6), " °C", miles=False, tam=140, color="#141414", capsula="#2ff3ffe6", y=600)],
             sfx=[(0.15, "brillo", -18)], energia=0.35)


@v.plano(64, "en 1991: la antena gigante de noche y el año que corre")
def _(d):
    s = C.SUELO["bg_antena_noche"]
    return P(ESP, [BG("bg_antena_noche"), PZ("antena_dsn", 540, s + 30, 1000, z=0.5, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 1}]),
                   brillo(330, 560, 60, "#ffffff", 0.6, 0.2, pulso=[0.3, 1.0])],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 1900, 1991, max(0.6, d * 0.55), "", miles=False, tam=150, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "senal", -20)])


@v.plano(70, "radares desde la Tierra apuntaron a los polos: la antena dispara un haz hacia Mercurio")
def _(d):
    s = C.SUELO["bg_antena_noche"]
    return P(ESP, [BG("bg_antena_noche"), PZ("antena_dsn", 660, s + 30, 900, z=0.5)]
             + mercurio(170, 470, 160, 0.3, hielo=False, giro=6)
             + [flecha([[520, 900], [230, 520]], 0.1, max(0.5, d * 0.5), CIAN, 10, disc=[26, 16], z=0.55), brillo(170, 470, 120, CIAN, 0.4, 0.31, pulso=[0.3, 0.5])],
             cam(1.0, 1.04, (520, 900)), "corte", hud=[cap(0.2, d - 0.05, "RADAR", "#141414", "#2ff3ffe6", 120, y=1230)], sfx=[(0.1, "senal", -16)])


@v.plano(78, "el eco volvió muy brillante: anillos que salen del polo de Mercurio y el polo se enciende")
def _(d):
    return P(ESP, [BG("bg_espacio_hondo"), estrellas(40, 8)] + mercurio(540, 1100, 760, 0.5, giro=5)
             + [brillo(540, 860, 220, CIAN, 0.8, 0.52, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 1}], pulso=[0.3, 0.4])]
             + ondas(540, 860, 0.1, d, 0.4, r1=380, color=CIAN, ey=0.6),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "ECO BRILLANTE", "#141414", "#2ff3ffe6", 104, y=1230)], sfx=[(0.15, "ding", -16)])


@v.plano(83, "como cuando rebota en el hielo: un haz entra en un bloque de hielo y sale rebotado")
def _(d):
    t = max(0.4, d * 0.35)
    return P(ESP, [BG("bg_espacio_hondo"), OB("hielo_bloque", 540, 1150, 560, z=0.5, keys=late(t, 2, 0.06)),
                   flecha([[80, 700], [470, 1060]], 0.0, t, CIAN, 10, z=0.6), flecha([[560, 1060], [960, 700]], t, t + 0.4, LIMA, 10, z=0.6),
                   brillo(520, 1060, 160, "#ffffff", 0.7, 0.55, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.1, "op": 1}, {"t": t + 0.6, "op": 0.4}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "HIELO", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(t, "ding", -14)])


@v.plano(89, "veinte años después: el año salta de 1991 a 2011")
def _(d):
    return P(ESP, [BG("bg_espacio_hondo"), estrellas(60, 9)] + mercurio(540, 1250, 600, 0.4, giro=14),
             cam(1.0, 1.06, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 1991, 2011, max(0.5, d * 0.6), "", miles=False, tam=150, color="#141414", capsula="#ffd23fe6", y=650)], sfx=[(0.05, "whoosh", -18)])


@v.plano(92, "la sonda MESSENGER de la NASA: la sonda cruza el espacio con su parasol hacia el Sol")
def _(d):
    return P(ESP, [BG("bg_espacio_hondo"), estrellas(50, 10), brillo(-80, 1000, 500, "#ffcf6a", 0.5, 0.1),
                   OB("messenger", 0, 0, 820, z=0.55, keys=[{"t": 0, "x": 1000, "y": 900, "rot": 8}, {"t": d, "x": 520, "y": 1080, "rot": -4, "ease": "salida"}])]
             + lineas_vel(1300, 1000, 3, "#ffffff88"),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "MESSENGER", "#ffffff", "#2a5ad8e6", 110, y=600)], sfx=[(0.1, "whoosh", -16)])


@v.plano(98, "lo confirmó desde su órbita: la sonda da vueltas alrededor de Mercurio y el hielo se enciende")
def _(d):
    k = [{"t": 0, "x": 160, "y": 760, "escala": 0.8}, {"t": d * 0.5, "x": 540, "y": 640, "escala": 1.0, "ease": "suave"}, {"t": d, "x": 920, "y": 760, "escala": 0.8, "ease": "suave"}]
    return P(ESP, [BG("bg_espacio_hondo"), estrellas(40, 11)] + mercurio(540, 1150, 720, 0.5, giro=6)
             + [OB("messenger", 160, 760, 300, z=0.6, keys=k), brillo(540, 930, 200, CIAN, 0.8, 0.52, keys=[{"t": 0, "op": 0}, {"t": d * 0.5, "op": 1}], pulso=[0.3, 0.5]),
                flecha([[160, 800], [540, 680], [920, 800]], 0.0, d, "#ffffff66", 4, disc=[14, 12], punta=False, z=0.45)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(d * 0.45, d - 0.05, "¡CONFIRMADO!", "#141414", "#5dff8ae6", 110, y=1230)], sfx=[(d * 0.5, "ding", -14)])


@v.plano(103, "enterraría una ciudad como Washington: una capa de hielo enorme baja sobre la ciudad")
def _(d):
    s = C.SUELO["bg_ciudad"]
    t = max(0.6, d * 0.55)
    return P(["#0a1424", "#02060e"], [BG("bg_ciudad"), OB("losa_hielo", 540, 0, 1200, z=0.6, keys=[{"t": 0, "y": -700}, {"t": t, "y": 1165, "ease": "bote"}])],
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "UNA CIUDAD ENTERA", "#141414", "#2ff3ffe6", 96, y=1230)],
             sfx=[(t * 0.7, "golpe", -12), (t * 0.7, "rumor", -16)])


@v.plano(111, "bajo más de tres kilómetros de hielo: una flecha mide el hielo de abajo arriba")
def _(d):
    s = C.SUELO["bg_ciudad"]
    return P(["#0a1424", "#02060e"], [BG("bg_ciudad"), OB("losa_hielo", 540, 1165, 1200, z=0.6),
                                      flecha([[930, s - 20], [930, 640]], 0.05, max(0.5, d * 0.6), ORO, 10, z=0.7),
                                      flecha([[870, s - 20], [990, s - 20]], 0.0, 0.2, ORO, 8, punta=False, z=0.7)],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 3, max(0.6, d * 0.5), " KM", contar_prefijo="+", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=1230)],
             sfx=[(0.1, "trazo", -18)])


@v.plano(118, "lo tapa una capa oscura que lo protege: el cráter cortado con el hielo bajo una capa negra")
def _(d):
    return P(ESP, [BG("bg_espacio_hondo"), OB("crater_corte", 540, 1512, 1300, z=0.5, keys=[{"t": 0, "y": 1540}, {"t": d, "y": 1500, "ease": "suave"}]),
                   senala(540, 1690, 0.3, d - 0.1, 190, MAG)],
             cam(1.05, 1.18, (540, 1600)), "corte", hud=[cap(0.2, d - 0.05, "CAPA OSCURA", "#ffffff", "#ff3df2e6", 110, y=600)], sfx=[(0.3, "pop", -18)])


@v.plano(127, "probablemente lo trajeron cometas y asteroides: un cometa y un asteroide caen hacia Mercurio")
def _(d):
    return P(ESP, [BG("bg_espacio_hondo"), estrellas(50, 12)] + mercurio(540, 1300, 640, 0.45, giro=6)
             + [OB("cometa", 0, 0, 760, z=0.55, keys=[{"t": 0, "x": 1200, "y": 420, "rot": 25}, {"t": d, "x": 640, "y": 900, "rot": 25, "ease": "entrada"}]),
                OB("asteroide", 0, 0, 260, z=0.56, keys=[{"t": 0, "x": -100, "y": 600, "rot": 0}, {"t": d, "x": 380, "y": 1000, "rot": 90, "ease": "entrada"}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "COMETAS", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "meteoro", -16)])


@v.plano(133, "¿te lo imaginabas? (bucle): Mercurio enorme girando con el hielo brillando, como al principio")
def _(d):
    return P(ESP, [BG("bg_espacio_hondo"), estrellas(50, 4), brillo(540, 760, 260, CIAN, 0.55, 0.52, pulso=[0.25, 0.6]), fugaz(0.3, 900, 300, 600, 500)]
             + mercurio(540, 1080, 1100, 0.5, keys=[{"t": 0, "escala": 0.9}, {"t": d, "escala": 1.0, "ease": "suave"}], giro=8),
             cam(1.0, 1.1, (540, 1000)), "corte", sfx=[(0.1, "brillo", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1050), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(16, "micro: 430 °C")(micro(CALOR, lambda d: [BG("bg_mercurio_dia")] + sol_blanco() + [PZ("termometro", 540, SD + 20, 900, z=0.55), brillo(540, 900, 200, ROJO, 0.6, 0.56)],
                                    "430 °C", "#ffffff", "#ff3d3de6", "zap", foco=(540, 900)))
v.plano(60, "micro: −170 °C")(micro(ESP, lambda d: [BG("bg_espacio_hondo"), OB("hielo_bloque", 540, 1100, 700, z=0.5, keys=late(0.05, 1, 0.06))],
                                     "−170 °C", cap_f="#2ff3ffe6", sfx="brillo", foco=(540, 1100)))
v.plano(75, "micro: el haz del radar")(micro(ESP, lambda d: [BG("bg_antena_noche"), estrellas(30, 14),
                                                                flecha([[900, 1500], [200, 500]], 0.0, max(0.2, d * 0.8), CIAN, 16, z=0.6)], sfx="senal", foco=(540, 1000)))
v.plano(130, "micro: un cometa de cerca")(micro(ESP, lambda d: [BG("bg_espacio_hondo"), estrellas(40, 13), OB("cometa", 0, 0, 1400, z=0.55, keys=[{"t": 0, "x": 640, "y": 1000}, {"t": d, "x": 520, "y": 1060}])],
                                                sfx="meteoro", foco=(700, 1000)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-d-01-hielo-mercurio", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1301, "db": -13},
            claves=["hielo", "Mercurio", "Sol", "cuatrocientos", "treinta", "grados", "horno", "aguanta", "derecho", "polos", "horizonte", "cráteres",
                    "luz", "setenta", "cero", "noventa", "radares", "eco", "brillante", "Veinte", "MESSENGER", "NASA", "órbita", "Washington",
                    "tres", "kilómetros", "oscura", "cometas", "asteroides"],
            ep_extra={"sfx_bajo_voz": True})
