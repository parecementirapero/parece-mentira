"""01 · Marte tiene una grieta gigante (Valles Marineris) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-g.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import math, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209g as C  # noqa: E402
from comun_1209g import *  # noqa: E402,F401,F403
import ilus_1209g  # noqa: E402

SVG = ilus_1209g.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
CIELO_M = ["#b88a64", "#e8c49a"]
MAR = ["#0a2a5a", "#14508a"]
CIAN, MAG, LIMA, ORO, ROJO, AMBAR = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d", "#ffb060"
SV = C.SUELO["bg_valles"]


def en_pieza(pts, cx, cy, ancho, w=800, h=800):
    """Puntos de una pieza (coordenadas de su lienzo) → pantalla, con la pieza centrada en (cx, cy) y `ancho` px."""
    s = ancho / w
    return [[round(cx + (x - w / 2) * s), round(cy + (y - h / 2) * s)] for x, y in pts]


def grieta(cx, cy, ancho, t0, t1, color=AMBAR, g=10):
    """La grieta de Valles Marineris que se ilumina de punta a punta sobre el globo."""
    return flecha(en_pieza(ilus_1209g.VALLES, cx, cy, ancho), t0, t1, color, g, punta=False, z=0.6)


def espacio(p="ambar"):
    return BG(f"bg_esp_{p}")


def marte_g(x, y, ancho, keys=None, liso=False, z=0.45):
    return OB("marte_liso" if liso else "marte_valles", x, y, ancho, z=z, keys=list(keys or []))


@v.plano(0, "gancho: Marte enorme gira y la grieta se abre y se ilumina de punta a punta")
def _(d):
    t = min(0.75, d * 0.45)
    k = arranque(540, 1080, d, "abajo", 220, 30) + [{"t": 0, "rot": -6}, {"t": d, "rot": 4}]
    return P(NEGRO, [espacio(), marte_g(540, 1080, 1000, k + [{"t": 0, "op": 1}, {"t": t, "op": 0}], liso=True, z=0.44),
                     marte_g(540, 1080, 1000, k + [{"t": 0, "op": 0}, {"t": t, "op": 1}]),
                     grieta(540, 1080, 1000, 0.05, t + 0.1, AMBAR, 12), brillo(540, 1090, 420, "#ff9a5a", 0.35, 0.4)],
             cam(1.15, 1.0, (540, 1080)), vineta=0.45, sfx=[(0.0, "rumor", -14), (0.1, "zap", -16), (t, "golpe", -14)])


@v.plano(5, "mide unos cuatro mil kilómetros: el cañón visto desde arriba y una regla que lo recorre")
def _(d):
    return P(NEGRO, [espacio(), OB("valles_arriba", 540, 1080, 1040, z=0.45, keys=[{"t": 0, "escala": 1.2, "rot": -4}, {"t": 0.4, "escala": 1.0, "rot": 0, "ease": "salida"}, {"t": d, "escala": 1.04}]),
                     flecha([[40, 1260], [1040, 1260]], 0.15, max(0.6, d * 0.55), ORO, 10, z=0.6), flecha([[1040, 1260], [40, 1260]], 0.15, max(0.6, d * 0.55), ORO, 10, z=0.6)],
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 4000, max(0.6, d * 0.55), " KM", tam=130, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "trazo", -18)])


@v.plano(10, "es un cañón: desde el borde, el cañón se abre hasta perderse; la cámara baja hacia el fondo")
def _(d):
    return P(CIELO_M, [BG("bg_valles"), polvo("#ffe0c0", 30, sem=4), PZ("astronauta", 850, SV, 300, z=0.6, keys=[{"t": 0, "x": 880}, {"t": d, "x": 820}])],
             cam(1.25, 1.05, (540, 1250), (540, 1000)), "corte",
             hud=[cap(0.2, d - 0.05, "VALLES MARINERIS", "#141414", "#ffb060e6", 96, y=560)], sfx=[(0.05, "whoosh", -16), (0.3, "rumor", -20)])


@v.plano(15, "en la Tierra cruzaría Estados Unidos de costa a costa: el cañón se posa sobre el mapa y lo cruza entero")
def _(d):
    t = max(0.6, d * 0.5)
    return P(MAR, [OB("mapa_eeuu", 540, 1080, 1000, z=0.4, keys=aparece(0.0, 0.35)),
                   OB("valles_arriba", 540, 1050, 980, z=0.55, keys=[{"t": 0, "op": 0, "x": 1500}, {"t": 0.2, "op": 1}, {"t": t, "x": 540, "ease": "salida"}, {"t": d, "x": 530}]),
                   brillo(110, 1000, 60, CIAN, 0.8, 0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.1, "op": 1}]),
                   brillo(960, 960, 60, CIAN, 0.8, 0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.1, "op": 1}])],
             cam(1.0, 1.05, (540, 1060)), "corte", hud=[cap(t * 0.6, d - 0.05, "COSTA A COSTA", "#141414", "#2ff3ffe6", 104, y=600)],
             sfx=[(0.15, "whoosh", -16), (t, "ding", -18)])


@v.plano(25, "diez veces más largo que el Gran Cañón: diez Grandes Cañones en fila caben a lo largo")
def _(d):
    els = [espacio(), OB("valles_arriba", 540, 1080, 1040, z=0.45)]
    for i in range(10):
        ti = 0.1 + i * min(0.12, d / 16)
        els.append(OB("gran_canon_arriba", 85 + i * 101, 1290, 96, z=0.6, keys=[{"t": 0, "op": 0, "escala": 0.2}, {"t": ti, "op": 0, "escala": 0.2},
                                                                              {"t": ti + 0.05, "op": 1}, {"t": ti + 0.25, "escala": 1.0, "ease": "elastico"}]))
    return P(NEGRO, els, cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 1, 10, max(0.6, d * 0.6), "", contar_prefijo="×", miles=False, tam=150, color="#141414", capsula="#5dff8ae6", y=600)],
             sfx=[(0.1 + i * min(0.12, d / 16), "pop", -24) for i in range(0, 10, 2)])


@v.plano(33, "el Gran Cañón de Arizona: uno solo, de cerca, diminuto al lado del de Marte")
def _(d):
    return P(NEGRO, [espacio(), OB("valles_arriba", 540, 1080, 2600, z=0.4, keys=[{"t": 0, "x": 900}, {"t": d, "x": 860}]),
                     OB("gran_canon_arriba", 540, 1250, 300, z=0.6, keys=aparece(0.05, 0.35) + [{"t": d, "rot": 3}]), senala(540, 1250, 0.25, d - 0.05, 190, CIAN)],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "GRAN CAÑÓN", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(37, "¿y de hondo?: el cañón cortado aparece y la cámara baja por la pared")
def _(d):
    return P(CIELO_M, [polvo("#ffe0c0", 25, sem=6), OB("corte_valles", 540, 1427, 1060, z=0.45, keys=[{"t": 0, "y": 1650, "op": 0}, {"t": 0.3, "y": 1427, "op": 1, "ease": "salida"}]), flecha([[540, 800], [540, 1100]], 0.3, 0.8, CIAN, 8, disc=[18, 12], z=0.6)],
             cam(1.0, 1.08, (540, 900), (540, 1150)), "corte", hud=[cap(0.0, d - 0.05, "¿HONDO?", "#ffffff", "#ff3df2e6", 130, y=560)], sfx=[(0.1, "whoosh", -16)])


@v.plano(40, "en algunos tramos pasa de siete kilómetros: una flecha baja del borde al fondo y cuenta")
def _(d):
    return P(CIELO_M, [polvo("#ffe0c0", 25, sem=6), OB("corte_valles", 540, 1427, 1060, z=0.45),
                       flecha([[540, 790], [540, 1360]], 0.1, max(0.6, d * 0.6), CIAN, 12, z=0.6)],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 7, max(0.6, d * 0.6), " KM", contar_prefijo="+", miles=False, tam=140, color="#141414", capsula="#2ff3ffe6", y=600)],
             sfx=[(0.1, "subida", -18)])


@v.plano(47, "casi un Everest hacia abajo: el Everest, del revés, cae dentro del cañón y casi lo llena")
def _(d):
    t = min(0.55, d * 0.4)
    return P(CIELO_M, [polvo("#ffe0c0", 25, sem=6), OB("corte_valles", 540, 1427, 1060, z=0.45),
                       OB("everest", 540, 1080, 700, z=0.5, keys=[{"t": 0, "ey": -1.0, "y": 300, "op": 1}, {"t": t, "y": 1080, "ease": "bote"}, {"t": d, "y": 1090}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(t, d - 0.05, "≈ EVEREST", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.05, "whoosh", -16), (t * 0.5, "golpe", -14)])


@v.plano(52, "el Gran Cañón no llega a dos: los dos cañones cortados a la misma escala, uno al lado del otro")
def _(d):
    return P(CIELO_M, [polvo("#ffe0c0", 25, sem=6), {"tipo": "forma", "forma": "rect", "ancho": 1200, "alto": 600, "relleno": ["#a04a24", "#5a2410"], "x": 540, "y": 1780, "z": 0.4},
                       OB("corte_valles", 285, 1129, 540, z=0.45, keys=[{"t": 0, "x": 540, "escala": 1.9}, {"t": 0.35, "x": 285, "escala": 1.0, "ease": "salida"}]),
                       OB("corte_gran_canon", 815, 1129, 540, z=0.46, keys=[{"t": 0, "op": 0, "x": 1300}, {"t": 0.15, "op": 0}, {"t": 0.35, "op": 1, "x": 815, "ease": "salida"}]),
                       flecha([[815, 805], [815, 870]], 0.35, 0.6, CIAN, 8, z=0.6)],
             cam(1.0, 1.04, (540, 1000)), "corte",
             hud=[cap(0.3, d - 0.05, "+7 KM", "#141414", "#ffb060e6", 90, y=1180, x=285), cap(0.3, d - 0.05, "< 2 KM", "#141414", "#2ff3ffe6", 90, y=1180, x=800)],
             sfx=[(0.35, "pop", -18), (0.4, "pop", -18)])


@v.plano(59, "¿y quién lo excavó?: el cañón desde el borde y una interrogación")
def _(d):
    return P(CIELO_M, [BG("bg_valles"), polvo("#ffe0c0", 30, sem=8), OB("pedrusco", 700, 1180, 160, z=0.5, keys=cae(0.2, 0.7, 850, 1180))],
             cam(1.05, 1.15, (700, 1050), (500, 1050)), "corte", hud=[cap(0.1, d - 0.05, "¿QUIÉN LO HIZO?", "#ffffff", "#ff3df2e6", 104, y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(63, "no fue un río: un río azul serpentea por el corte y se tacha")
def _(d):
    return P(CIELO_M, [OB("corte_valles", 540, 1427, 1060, z=0.45),
                       flecha([[540, 700], [500, 860], [585, 1010], [520, 1170], [560, 1300], [545, 1365]], 0.05, 0.5, "#4aa8ff", 16, punta=False, z=0.55)]
             + tacha(540, 1050, 0.55, 220),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.0, d - 0.05, "NO FUE UN RÍO", "#ffffff", "#ff3d3de6", 104, y=600)],
             sfx=[(0.05, "agua", -20), (0.6, "zap", -16)])


@v.plano(67, "hace miles de millones de años: Marte joven, sin grieta, con sus volcanes encendidos")
def _(d):
    return P(NEGRO, [espacio(), marte_g(540, 1100, 960, [{"t": 0, "rot": 8, "escala": 0.9}, {"t": d, "rot": 0, "escala": 1.0, "ease": "suave"}], liso=True),
                     brillo(240, 980, 60, "#ffb050", 0.9, 0.5, pulso=[0.2, 0.6]), brillo(282, 1034, 55, "#ffb050", 0.9, 0.5, pulso=[0.2, 0.7]),
                     brillo(318, 1094, 55, "#ffb050", 0.9, 0.5, pulso=[0.2, 0.5])],
             cam(1.0, 1.06, (480, 1050)), "corte",
             hud=[cap(0.0, d - 0.05, "MILES DE MILLONES", "#141414", "#ffd23fe6", 96, y=600)], sfx=[(0.1, "tictac", -22, {"dur": 0.8})], energia=0.4)


@v.plano(73, "los volcanes de al lado hincharon el suelo: en corte, el magma empuja y la corteza se abomba")
def _(d):
    t = max(0.6, d * 0.55)
    return P(NEGRO, [OB("corteza_a", 540, 1220, 1060, z=0.45, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                     OB("corteza_b", 540, 1220, 1060, z=0.46, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}]),
                     flecha([[300, 1300], [300, 1000]], 0.1, t, AMBAR, 12, z=0.6), flecha([[160, 1300], [180, 1030]], 0.2, t, AMBAR, 10, z=0.6)],
             cam(1.0, 1.05, (480, 1060)), "corte", hud=[cap(0.15, d - 0.05, "SE HINCHA", "#141414", "#ffb060e6", 110, y=600)],
             sfx=[(0.1, "rumor", -14)], energia=0.6)


@v.plano(81, "la corteza se estiró hasta abrirse: flechas tiran a los lados y se abren dos grietas")
def _(d):
    return P(NEGRO, [OB("corteza_b", 540, 1220, 1060, z=0.45, keys=[{"t": 0, "ex": 0.97}, {"t": d, "ex": 1.03, "ease": "suave"}]),
                     flecha([[600, 870], [300, 870]], 0.1, 0.6, CIAN, 12, z=0.6), flecha([[760, 870], [1040, 870]], 0.1, 0.6, CIAN, 12, z=0.6)],
             cam(1.0, 1.06, (650, 1000), temblor=2), "corte", hud=[cap(0.15, d - 0.05, "SE ESTIRA", "#141414", "#2ff3ffe6", 110, y=600)],
             sfx=[(0.15, "zap", -18)], energia=0.7)


@v.plano(87, "y luego se hundió: el bloque del centro cae y nace el cañón")
def _(d):
    return P(NEGRO, [OB("corteza_b", 540, 1220, 1060, z=0.45, keys=[{"t": 0, "op": 1}, {"t": 0.25, "op": 0}]),
                     OB("corteza_c", 540, 1220, 1060, z=0.46, keys=[{"t": 0, "op": 0}, {"t": 0.25, "op": 1}]),
                     flecha([[680, 800], [680, 960]], 0.05, 0.35, ROJO, 12, z=0.6)],
             cam(1.05, 1.15, (680, 980), temblor=5), "corte", hud=[cap(0.1, d - 0.05, "SE HUNDE", "#ffffff", "#ff3d3de6", 110, y=600)],
             sfx=[(0.2, "golpe", -12)], energia=0.85)


@v.plano(91, "después, los derrumbes: rocas que caen por la pared del cañón")
def _(d):
    els = [BG("bg_valles")]
    for i, (x, y0, y1, a) in enumerate(((260, 820, 1180, 220), (640, 760, 1150, 160), (880, 840, 1220, 120))):
        ti = 0.05 + i * 0.15
        els.append(OB("pedrusco", x, y1, a, z=0.5 + i * 0.01, keys=cae(ti, ti + 0.5, y0, y1) + [{"t": 0, "rot": 0}, {"t": d, "rot": 90 + 40 * i}]))
    return P(CIELO_M, els + [polvo("#e8b080", 50, (0, 1000, 1080, 1300), 9)], cam(1.0, 1.06, (540, 1100), temblor=4), "corte",
             hud=[cap(0.1, d - 0.05, "DERRUMBES", "#141414", "#ffb060e6", 110, y=560)], sfx=[(0.3, "golpe", -14), (0.5, "rumor", -16)])


@v.plano(95, "y quizá el agua lo agrandaron: el agua corre por el cañón visto desde arriba")
def _(d):
    els = [espacio(), OB("valles_arriba", 540, 1080, 1300, z=0.45, keys=[{"t": 0, "x": 640}, {"t": d, "x": 440}])]
    for i, y in enumerate((1060, 1090)):
        els.append(flecha([[-60, y], [300, y - 40], [700, y + 20], [1140, y - 20]], 0.05 + i * 0.15, max(0.6, d * 0.7), "#4aa8ff", 10, z=0.6))
    return P(NEGRO, els, cam(1.1, 1.2, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "¿AGUA?", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "agua", -18)])


@v.plano(100, "lo descubrió la sonda Mariner nueve: la sonda llega a Marte, que gira abajo")
def _(d):
    return P(NEGRO, [espacio("violeta"), marte_g(540, 1500, 1100, [{"t": 0, "rot": 0}, {"t": d, "rot": -4}]),
                     OB("mariner", 540, 900, 520, z=0.6, keys=[{"t": 0, "x": -200, "y": 700, "rot": -20}, {"t": min(0.7, d * 0.5), "x": 540, "y": 900, "rot": 0, "ease": "salida"},
                                                              {"t": d, "x": 600, "rot": 4}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "MARINER 9", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.05, "whoosh", -16), (0.5, "senal", -20)])


@v.plano(106, "la primera que dio vueltas a otro planeta: la sonda traza una órbita alrededor de Marte")
def _(d):
    t = max(0.8, d * 0.8)
    orb = [[540 + 470 * math.cos(math.radians(a)), 1080 + 170 * math.sin(math.radians(a))] for a in range(200, 560, 20)]
    return P(NEGRO, [espacio("violeta"), flecha(orb, 0.05, t, CIAN, 6, disc=[22, 14], z=0.4), marte_g(540, 1080, 640, [{"t": 0, "rot": 0}, {"t": d, "rot": -6}], z=0.5),
                     OB("mariner", 540, 1080, 200, z=0.6, keys=[{"t": 0.05 + t * k / 8, "x": round(540 + 470 * math.cos(math.radians(200 + 45 * k))),
                                                                 "y": round(1080 + 170 * math.sin(math.radians(200 + 45 * k))), "ease": "lineal"} for k in range(9)])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "LA PRIMERA", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "senal", -20)])


@v.plano(114, "y por eso lleva su nombre: Marte de cerca con el cañón señalado")
def _(d):
    return P(NEGRO, [espacio(), marte_g(540, 1100, 1000, [{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}]), grieta(540, 1100, 1000, 0.05, 0.6, ORO, 10)],
             cam(1.0, 1.1, (560, 1110)), "corte", hud=[cap(0.15, d - 0.05, "MARINERIS", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "brillo", -18)])


@v.plano(120, "el cañón más grande del sistema solar: un trofeo cae sobre Marte entre los planetas")
def _(d):
    t = min(0.6, d * 0.4)
    return P(NEGRO, [espacio("violeta"), OB("jupiter", 180, 820, 220, z=0.3, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 5}]), OB("tierra_azul", 900, 840, 150, z=0.3),
                     OB("neptuno", 880, 1360, 160, z=0.3), marte_g(500, 1180, 560, [{"t": 0, "rot": 0}, {"t": d, "rot": -5}]),
                     OB("trofeo", 500, 840, 260, z=0.6, keys=cae(0.05, t, 300, 840)), brillo(500, 840, 200, "#ffe08a", 0.6, 0.55, pulso=[0.15, 0.7])],
             cam(1.0, 1.06, (520, 1050)), "corte", hud=[cap(t, d - 0.05, "EL MÁS GRANDE", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(t * 0.7, "golpe", -14), (t, "ding", -16)])


@v.plano(128, "¿te imaginas asomarte al borde?: un astronauta en el borde, la cámara se asoma al vacío")
def _(d):
    return P(CIELO_M, [BG("bg_valles"), PZ("astronauta", 760, SV, 380, z=0.6, keys=[{"t": 0, "x": 820}, {"t": d, "x": 740, "ease": "suave"}]), polvo("#ffe0c0", 30, sem=10)],
             cam(1.0, 1.15, (700, 1300), (560, 1100)), "corte", hud=[cap(0.15, d - 0.05, "¿TE ASOMAS?", "#ffffff", "#ff3df2e6", 110, y=560)], sfx=[(0.1, "whoosh", -18)], energia=0.5)


@v.plano(131, "bucle: Marte enorme con la grieta encendida, como al principio")
def _(d):
    return P(NEGRO, [espacio(), marte_g(540, 1080, 1000, [{"t": 0, "rot": 4, "escala": 0.9}, {"t": d, "rot": -6, "escala": 1.0}]), grieta(540, 1080, 1000, 0.0, 0.4, AMBAR, 12),
                     brillo(540, 1090, 420, "#ff9a5a", 0.35, 0.4)],
             cam(1.0, 1.12, (540, 1080)), "corte", sfx=[(0.1, "rumor", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(8, "micro: 4.000 km")(micro(NEGRO, lambda d: [espacio(), OB("valles_arriba", 540, 1080, 1600, z=0.45), flecha([[40, 1300], [1040, 1300]], 0.0, 0.3, ORO, 10, z=0.6)], "4.000 KM", sfx="golpe"))
v.plano(45, "micro: 7 km")(micro(CIELO_M, lambda d: [OB("corte_valles", 540, 1427, 1060, z=0.45), flecha([[540, 790], [540, 1360]], 0.0, 0.3, CIAN, 12, z=0.6)], "7 KM", cap_f="#2ff3ffe6", foco=(540, 1150)))
v.plano(113, "micro: la sonda de cerca")(micro(NEGRO, lambda d: [espacio(), OB("mariner", 540, 1080, 900, z=0.55, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}])],
                                                    "1ª", sfx="senal"))

golpes(v, n=7, deja=1.3, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-g-01-valles-marineris", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1219, "db": -13},
            claves=["Marte", "grieta", "cuatro", "kilómetros", "cañón", "Valles", "Marineris", "Unidos", "costa", "diez", "Gran", "Cañón", "hondo",
                    "siete", "Everest", "dos", "río", "volcanes", "hincharon", "abrirse", "hundió", "derrumbes", "agua", "Mariner", "primera",
                    "nombre", "grande", "borde"],
            ep_extra={"sfx_bajo_voz": True})
