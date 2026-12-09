"""03 · Una COMPUTADORA de hace 2.000 años en el fondo del mar (mecanismo de Anticitera) — método denso, estilo del vídeo largo.
Lote 2026-12-08-tarde (Agente 20:00 (Jorge)). El mecanismo es dibujo propio (reconstrucción esquemática), sin copiar fotos.
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]   (sin voz: tiempos provisionales)"""
import math, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1208t as C  # noqa: E402
from comun_1208t import *  # noqa: E402,F401,F403
import ilus_1208t  # noqa: E402

SVG = ilus_1208t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
C.SVG_DIR = os.path.join(sys.argv[1], "svg")   # biblioteca del motor + arte del lote (para medir piezas con PZ)
NEGRO = ["#02030a", "#0a1030"]
MAR = ["#0a3a5a", "#04182a"]
CIELO = ["#4a9ae0", "#0a2a50"]
SALA = ["#2a1a14", "#0a0604"]
RX = ["#020a1a", "#0a2a4a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


def funde(t, dur=0.35):
    return ([{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + dur, "op": 0}], [{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + dur, "op": 1}])


def bulto(x, y, ancho, keys=None, manos=False, gira=40, z=0.5, oro=True):
    """El bloque de bronce con su engranaje girando en el hueco (y, si `manos`, tus manos sujetándolo). Todo con las mismas `keys`
    (x, y, escala, op: sin `rot`, que la rueda gira sola)."""
    k = keys or []
    s = ancho / 640
    els = [OB("bloque_bronce", x, y, ancho, z=z, keys=list(k)),
           {**OB("engranaje_oro_peq" if oro else "engranaje_verde", x - 72 * s, y - 8 * s, 250 * s, z=z + 0.01, keys=list(k)), "anim": {"girar": gira}}]
    if manos:
        els.append(OB("manos_pov", x, y + 60 * s, 1000 * s, z=z + 0.02, keys=list(k)))
    return els


def gotas(x0, x1, y0, sem=1):
    return {"tipo": "particulas", "clase": "lluvia", "color": "#d8faff", "area": [x0, y0, x1, y0 + 500], "n": 18, "tam": [3, 7], "vel": [0, 300], "z": 0.7, "semilla": sem}


@v.plano(0, "gancho POV: tus manos sacan del agua el bloque verde de bronce y dentro gira una rueda dorada")
def _(d):
    return P(CIELO, [BG("bg_egeo"), brillo(540, 1150, 520, "#fff6d8", 0.25, 0.3)]
             + bulto(540, 1150, 700, keys=arranque(540, 1150, d, "abajo", 420, 40), manos=True, gira=60)
             + [gotas(250, 830, 1250, 2), {"tipo": "particulas", "clase": "burbujas", "color": "#ffffff", "area": [100, 1500, 980, 1800], "n": 20, "tam": [4, 10], "vel": [0, -60], "z": 0.8, "semilla": 3}],
             cam(1.12, 1.0, (540, 1150)), vineta=0.35, sfx=[(0.0, "agua", -12), (0.3, "tic", -20)])


@v.plano(5, "un bulto de bronce verde: el bloque de cerca, girando despacio, con la costra verde")
def _(d):
    return P(SALA, [BG("bg_galeria")] + bulto(540, 1150, 860, keys=[{"t": 0, "escala": 0.95}, {"t": d, "escala": 1.03, "ease": "suave"}], gira=20),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "BRONCE", "#ffffff", "#2a8a5ae6", 130, y=600)], sfx=[(0.1, "golpe", -20)])


@v.plano(10, "del tamaño de una caja de zapatos: el bloque y una caja de zapatos, uno junto a otro, iguales")
def _(d):
    S = SUELO["bg_estudio_1800"]
    return P(SALA, [BG("bg_estudio_1800"), PZ("caja_zapatos", 290, S, 330, z=0.5, pie=30, keys=aparece(0.3, 0.35))]
             + bulto(790, S - 170, 440, keys=aparece(0.05, 0.35), gira=20)
             + [flecha([[110, S - 400], [470, S - 400]], 0.6, 0.9, "#ffffffaa", 6, punta=False, z=0.6), flecha([[610, S - 400], [970, S - 400]], 0.7, 1.0, "#ffffffaa", 6, punta=False, z=0.6)],
             cam(1.0, 1.05, (540, S - 150)), "corte", hud=[cap(0.4, d - 0.05, "CAJA DE ZAPATOS", "#141414", "#ffd23fe6", 96, y=600)], sfx=[(0.05, "pop", -18), (0.3, "pop", -18)])


@v.plano(17, "lo encontraron buceadores de esponjas: la barca se mece en el mar y la cuerda baja al agua")
def _(d):
    return P(CIELO, [BG("bg_egeo"), OB("barca", 540, 1000, 860, z=0.5, keys=[{"t": 0, "x": 600, "rot": -3}, {"t": d / 2, "rot": 3}, {"t": d, "x": 500, "rot": -2, "ease": "suave"}]),
                     OB("pez_a", 200, 1500, 140, z=0.4, keys=[{"t": 0, "x": -100}, {"t": d, "x": 400, "ease": "lineal"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "ESPONJAS", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "ola", -18)])


@v.plano(22, "en un naufragio: el buzo de escafandra baja hasta los restos del barco hundido")
def _(d):
    S = SUELO["bg_fondo_mar"]
    return P(MAR, [BG("bg_fondo_mar"), PZ("buzo", 540, S, 560, z=0.5, keys=[{"t": 0, "y": 700}, {"t": d, "y": S - 260, "ease": "salida"}]),
                   {"tipo": "particulas", "clase": "burbujas", "color": "#d8faff", "area": [500, 600, 620, 1200], "n": 14, "tam": [4, 10], "vel": [0, -120], "z": 0.6, "semilla": 4}],
             cam(1.0, 1.05, (540, 1250)), "corte", hud=[cap(0.02, d - 0.02, "NAUFRAGIO", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "agua", -18)])


@v.plano(25, "junto a la isla griega de Anticitera: el mapa de Grecia y un anillo en la islita entre el Peloponeso y Creta")
def _(d):
    return P(MAR, [BG("bg_fondo_mar"), OB("mapa_grecia", 540, 1100, 1000, z=0.45, keys=aparece(0.0, 0.3)), senala(385, 1340, 0.4, d - 0.05, 70, ROJO),
                   flecha([[180, 1500], [355, 1365]], 0.5, 0.9, ROJO, 10, z=0.6)],
             cam(1.0, 1.15, (540, 1150), (420, 1280)), "corte", hud=[cap(0.4, d - 0.05, "ANTICITERA", "#ffffff", "#c0392be6", 110, y=600)], sfx=[(0.4, "ding", -18)])


@v.plano(32, "en mil novecientos uno: el buzo sube el bloque desde el fondo")
def _(d):
    S = SUELO["bg_fondo_mar"]
    k = [{"t": 0, "y": 1350}, {"t": d, "y": 1050, "ease": "suave"}]
    return P(MAR, [BG("bg_fondo_mar"), PZ("buzo", 420, S, 560, z=0.5, keys=[{"t": 0, "y": S - 300}, {"t": d, "y": S - 600, "ease": "suave"}])]
             + bulto(690, 1350, 240, keys=k, gira=10, oro=False),
             cam(1.0, 1.05, (540, 1200)), "corte",
             hud=[contador(0.1, d - 0.05, 1890, 1901, max(0.5, d * 0.6), "", miles=False, tam=150, color="#141414", capsula="#ffffffe6", y=600)], sfx=[(0.1, "agua", -18)])


@v.plano(36, "el barco se hundió hace unos dos mil años: el barco griego se inclina y se hunde entre las olas")
def _(d):
    return P(CIELO, [BG("bg_egeo"), OB("barco_griego", 540, 1000, 900, z=0.5, keys=[{"t": 0, "y": 960, "rot": 0}, {"t": d, "y": 1350, "rot": 18, "ease": "entrada"}]),
                     {"tipo": "forma", "forma": "rect", "ancho": 1200, "alto": 700, "relleno": ["#1f6aa8", "#0a2a50"], "x": 540, "y": 1500, "z": 0.55, "op_relleno": 0.85},
                     {"tipo": "particulas", "clase": "burbujas", "color": "#ffffff", "area": [250, 1150, 850, 1300], "n": 26, "tam": [4, 12], "vel": [0, -50], "z": 0.6, "semilla": 6}],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 2000, max(0.6, d * 0.6), " AÑOS", contar_prefijo="HACE ", tam=110, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "ola", -16), (0.5, "golpe", -20)])


@v.plano(45, "al año siguiente, en el museo de Atenas: el bloque en una vitrina del museo")
def _(d):
    S = SUELO["bg_galeria"]
    return P(SALA, [BG("bg_galeria"), PZ("vitrina", 540, S + 40, 900, z=0.45, pie=25)] + bulto(540, S - 600, 300, gira=0, oro=False, z=0.46)
             + [brillo(540, S - 700, 260, "#fff1d8", 0.35, 0.4, pulso=[0.08, 1.5])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[contexto(0.1, d - 0.05, "1902 · ATENAS")], sfx=[(0.1, "tic", -20)])


@v.plano(53, "alguien vio asomar ruedas dentadas: el bloque de cerca y la rueda verde que asoma del hueco")
def _(d):
    return P(SALA, [BG("bg_galeria")] + bulto(540, 1150, 900, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}], gira=0, oro=False)
             + [senala(540 - 101, 1139, 0.3, d - 0.05, 190, ORO)],
             cam(1.0, 1.06, (480, 1150)), "corte", hud=[cap(0.1, d - 0.02, "RUEDAS DENTADAS", "#141414", "#ffd23fe6", 96, y=600)], sfx=[(0.3, "brillo", -18)])


@v.plano(58, "del tamaño de monedas: una rueda dentada pequeña junto a dos monedas")
def _(d):
    return P(SALA, [BG("bg_galeria"), OB("engranaje_verde", 360, 1150, 340, z=0.5, keys=aparece(0.05, 0.35) + [{"t": 0, "rot": 0}, {"t": d, "rot": 20}]),
                    OB("dos_monedas", 760, 1180, 340, z=0.5, keys=aparece(0.25, 0.35))],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "= MONEDAS", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.25, "ding", -18)])


@v.plano(62, "¿qué era aquello?: el bloque solo en la oscuridad, con un foco encima")
def _(d):
    return P(NEGRO, [BG("bg_galeria"), {"tipo": "forma", "forma": "rect", "ancho": 1200, "alto": 2100, "relleno": "#000000", "op_relleno": 0.6, "x": 540, "y": 960, "z": 0.2},
                     brillo(540, 1150, 500, "#fff1d8", 0.5, 0.3)] + bulto(540, 1150, 640, keys=late(0.3, 2, 0.06, 0.5), gira=8, oro=False),
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "¿QUÉ ERA?", "#ffffff", "#ff3df2e6", 130, y=600)], sfx=[(0.1, "subida", -18)], energia=0.4)


@v.plano(65, "hoy quedan ochenta y dos fragmentos: trozos verdes que caen y se reparten por la mesa")
def _(d):
    r = random.Random(82)
    els = [BG("bg_galeria")]
    for i in range(16):
        x, y = r.uniform(140, 940), r.uniform(900, 1450)
        ti = 0.05 + i * min(0.06, d / 30)
        els.append(OB("fragmento_" + "abcd"[i % 4], x, y, r.uniform(140, 240), z=0.45 + i * 0.003,
                      keys=[{"t": 0, "op": 0}, {"t": ti, "op": 0, "y": y - 400, "rot": r.uniform(-90, 90)}, {"t": ti + 0.05, "op": 1}, {"t": ti + 0.3, "y": y, "rot": r.uniform(-30, 30), "ease": "salida"}]))
    return P(SALA, els, cam(1.0, 1.05, (540, 1180)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 82, max(0.6, d * 0.6), " TROZOS", miles=False, tam=120, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "pop", -20), (0.4, "pop", -22)])


@v.plano(71, "y con rayos X se vio: una franja de luz azul barre el bloque y deja ver las ruedas por dentro")
def _(d):
    return P(RX, [BG("bg_esp_petroleo"), {"tipo": "forma", "forma": "rect", "ancho": 1200, "alto": 2100, "relleno": "#020a1a", "op_relleno": 0.75, "x": 540, "y": 960, "z": 0.1},
                  OB("bloque_rx", 540, 1150, 900, z=0.5, keys=[{"t": 0, "op": 0.2}, {"t": max(0.4, d * 0.6), "op": 1}]),
                  {"tipo": "forma", "forma": "rect", "ancho": 1000, "alto": 14, "relleno": "#2ff3ff", "x": 540, "y": 750, "z": 0.6, "keys": [{"t": 0, "y": 750}, {"t": max(0.4, d * 0.6), "y": 1550, "ease": "lineal"}, {"t": max(0.4, d * 0.6) + 0.1, "op": 0}]}],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "RAYOS X", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(0.1, "senal", -16)])


@v.plano(78, "decenas de engranajes: ruedas doradas que encajan y giran unas contra otras")
def _(d):
    rue = [(400, 1100, 560, 30), (760, 900, 300, -56), (770, 1330, 330, -52), (230, 1450, 260, -64), (560, 1500, 200, 80)]
    els = [BG("bg_esp_ambar")]
    for i, (x, y, w, g) in enumerate(rue):
        els.append({**OB("engranaje_oro" if w > 400 else "engranaje_oro_peq", x, y, w, z=0.45 + i * 0.01, keys=aparece(0.05 + i * 0.08, 0.35)), "anim": {"girar": g}})
    return P(NEGRO, els, cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.3, d - 0.05, "DECENAS", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "tictac", -20, {"dur": 1.2})])


def caja(d, giro=60, z=0.45, ancho=820, x=540, y=1150):
    """El mecanismo reconstruido (dibujo propio) con sus agujas del Sol y de la Luna girando y la manivela al lado."""
    s = ancho / 800
    cx, cy = x, y + (440 - 500) * s
    return [OB("mecanismo", x, y, ancho, z=z),
            {**OB("puntero_luna", cx, cy, 120 * s * 1.0, z=z + 0.02), "anim": {"girar": giro * 1.6}},
            {**OB("puntero_sol", cx, cy, 120 * s * 1.0, z=z + 0.03), "anim": {"girar": giro * 0.4}},
            {**OB("manivela", x + 430 * s, y + 80 * s, 300 * s, z=z + 0.04), "anim": {"girar": giro * 2}}]


@v.plano(82, "girabas una manivela: la manivela gira al lado de la caja y las agujas se mueven")
def _(d):
    return P(SALA, [BG("bg_estudio_1800")] + caja(d, 70, ancho=760, x=480) + [senala(480 + 408, 1150 + 76, 0.2, d - 0.05, 120, ORO)],
             cam(1.0, 1.08, (600, 1150)), "corte", hud=[cap(0.2, d - 0.05, "MANIVELA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "tictac", -18, {"dur": 1.5})])


@v.plano(86, "y movía el Sol, la Luna y los planetas: el dial de cerca y, alrededor, el Sol, la Luna y planetas que aparecen")
def _(d):
    S = [("sol_dibujo", 180, 760, 230), ("luna_llena", 900, 760, 190), ("marte_globo", 160, 1560, 160), ("jupiter", 920, 1560, 200), ("neptuno", 540, 1650, 140)]
    els = [BG("bg_esp_ambar")] + caja(d, 90, ancho=820, y=1180)
    for i, (n, x, y, w) in enumerate(S):
        els.append(OB(n, x, y, w, z=0.6, keys=aparece(0.15 + i * min(0.25, d / 7), 0.35)))
    return P(NEGRO, els, cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.1, d - 0.02, "SOL Y LUNA", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.15, "pop", -20), (0.5, "pop", -20), (0.9, "pop", -20)])


@v.plano(94, "avisaba de los eclipses: la Luna pasa por delante del Sol y lo tapa")
def _(d):
    return P(NEGRO, [BG("bg_esp_ambar"), *sol(540, 1150, 260, z=0.4),
                     {"tipo": "forma", "forma": "circulo", "radio": 262, "relleno": "#06060a", "x": 540, "y": 1150, "z": 0.5,
                      "keys": [{"t": 0, "x": 1150}, {"t": max(0.5, d * 0.7), "x": 540, "ease": "salida"}]},
                     brillo(540, 1150, 420, "#fff6d8", 0.6, 0.45, keys=[{"t": 0, "op": 0}, {"t": max(0.5, d * 0.7), "op": 0}, {"t": max(0.5, d * 0.7) + 0.2, "op": 1}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "ECLIPSES", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(max(0.5, d * 0.7), "brillo", -16)])


@v.plano(98, "y el calendario de los Juegos Olímpicos: el dial pequeño de los juegos gira con su aguja y la corona de laurel")
def _(d):
    return P(SALA, [BG("bg_estudio_1800"), OB("dial_juegos", 540, 1150, 760, z=0.5, keys=aparece(0.0, 0.35)),
                    {**OB("puntero_sol", 540, 1150, 130, z=0.55), "anim": {"girar": 120}}],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "JUEGOS OLÍMPICOS", "#141414", "#ffd23fe6", 96, y=600)], sfx=[(0.1, "tic", -18), (0.6, "ding", -20)])


@v.plano(106, "lo llaman la primera computadora de la historia: la caja antigua junto a una computadora de hoy")
def _(d):
    S = SUELO["bg_estudio_1800"]
    return P(SALA, [BG("bg_estudio_1800")] + caja(d, 50, ancho=430, x=300, y=1180)
             + [OB("pantalla_ordenador", 790, 1180, 440, z=0.5, keys=aparece(0.3, 0.35)), flecha([[520, 1180], [560, 1180]], 0.4, 0.7, ORO, 10, z=0.6)],
             cam(1.0, 1.05, (540, 1180)), "corte", hud=[cap(0.3, d - 0.05, "1.ª COMPUTADORA", "#141414", "#ffd23fe6", 104, y=600)], sfx=[(0.3, "senal", -18)])


@v.plano(114, "y algo tan complejo no volvió a aparecer en Europa: línea del tiempo que sale del griego y se queda vacía")
def _(d):
    return P(SALA, [BG("bg_estudio_1800"), OB("griego", 220, 1150, 380, z=0.5, keys=aparece(0.0, 0.3)),
                    flecha([[400, 1150], [1000, 1150]], 0.2, max(0.7, d * 0.8), "#ffffffcc", 10, disc=[26, 16], z=0.5),
                    OB("mecanismo", 220, 1430, 200, z=0.55)],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "NADA IGUAL", "#ffffff", "#c0392be6", 120, y=600)], sfx=[(0.1, "trazo", -18)])


@v.plano(124, "hasta los relojes astronómicos del siglo catorce: la torre medieval con su reloj astronómico, la aguja del sol gira")
def _(d):
    return P(["#2a3a5a", "#0a0a14"], [BG("bg_calle_roma_tarde"), OB("reloj_astro", 540, 1150, 600, z=0.5, keys=[{"t": 0, "y": 1250}, {"t": d, "y": 1150, "ease": "suave"}]),
                                     {**OB("puntero_sol", 540, 1150 - 0.5 * (600 / 720 * (700 - 640)), 110, z=0.55, keys=[{"t": 0, "y": 1243}, {"t": d, "y": 1143, "ease": "suave"}]), "anim": {"girar": 60}}],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "SIGLO XIV", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "ding", -16)])


@v.plano(131, "más de mil años después: la línea del tiempo va del griego a la torre y el contador corre")
def _(d):
    return P(SALA, [BG("bg_estudio_1800"), OB("griego", 200, 1200, 300, z=0.5), OB("reloj_astro", 880, 1150, 280, z=0.5),
                    flecha([[340, 1250], [760, 1250]], 0.05, max(0.6, d * 0.7), ORO, 12, z=0.55)],
             cam(1.0, 1.04, (540, 1200)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 1000, max(0.5, d * 0.6), " AÑOS", contar_prefijo="+", tam=120, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.05, "whoosh", -18)])


@v.plano(136, "¿lo sabías? (bucle): tus manos sujetan otra vez el bloque sobre el mar y la rueda dorada gira")
def _(d):
    return P(CIELO, [BG("bg_egeo"), brillo(540, 1150, 520, "#fff6d8", 0.25, 0.3)]
             + bulto(540, 1150, 700, keys=[{"t": 0, "y": 1150, "escala": 1.05}, {"t": d, "y": 1180, "escala": 1.0, "ease": "suave"}], manos=True, gira=60) + [gotas(250, 830, 1250, 5)],
             cam(1.0, 1.06, (540, 1150)), "corte", sfx=[(0.1, "agua", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600, tam=130):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, tam, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(42, "micro: 2.000 años")(micro(CIELO, lambda d: [BG("bg_egeo"), OB("barco_griego", 540, 1300, 900, z=0.5, keys=[{"t": 0, "rot": 18, "y": 1350}, {"t": d, "rot": 22, "y": 1420}])],
                                       "≈2.000 AÑOS", foco=(540, 1250), tam=110))
v.plano(120, "micro: ¿algo igual?")(micro(SALA, lambda d: [BG("bg_estudio_1800"), OB("griego", 540, 1150, 700, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}])], "?", "#ffffff", "#c0392be6", sfx="tic", foco=(540, 1100)))

golpes(v, n=8, deja=1.3, maximo=0.7)
partir(v, n=2, largo=2.6)
v.construir("2026-12-08-tarde-03-mecanismo-de-anticitera", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1283, "db": -13},
            claves=["mar", "bronce", "verde", "caja", "zapatos", "buceadores", "esponjas", "naufragio", "Anticitera", "novecientos", "uno",
                    "dos", "mil", "años", "museo", "Atenas", "ruedas", "dentadas", "monedas", "ochenta", "fragmentos", "rayos", "X", "engranajes",
                    "manivela", "Sol", "Luna", "planetas", "eclipses", "Juegos", "Olímpicos", "computadora", "catorce", "después"],
            ep_extra={"sfx_bajo_voz": True})
