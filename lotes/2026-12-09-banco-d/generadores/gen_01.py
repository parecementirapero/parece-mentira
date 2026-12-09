"""01 · Saturno tiene un hexágono (el hexágono del polo norte) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-d.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import math, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209d as C  # noqa: E402
from comun_1209d import *  # noqa: E402,F401,F403
import ilus_1209d  # noqa: E402

SVG = ilus_1209d.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
SAT = ["#2a1a08", "#6a4a1a"]
LAB = ["#cfe2e0", "#5a6a78"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
HX = [(540 + 450 * math.cos(math.radians(30 + 60 * k)), 1080 + 450 * math.sin(math.radians(30 + 60 * k))) for k in range(6)]


def hexa(x, y, ancho, d, keys=None, fps=8.0, z=0.45, base="hex_cerca"):
    """El hexágono de cerca: tres fotogramas (vórtice y rachas que corren) alternados, con las `keys` comunes."""
    return flip([f"{base}_a", f"{base}_b", f"{base}_c"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


def polo(x, y, ancho, d, keys=None, fps=7.0, z=0.45):
    return flip(["saturno_polo_a", "saturno_polo_b", "saturno_polo_c"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


def nubes():
    return BG("bg_saturno_nubes")


@v.plano(0, "gancho: el hexágono enorme gira en el polo, con el vórtice y las rachas corriendo")
def _(d):
    return P(SAT, [nubes()] + hexa(540, 1080, 1300, d, keys=arranque(540, 1080, d, "abajo", 220, 30) + [{"t": 0, "rot": -14, "escala": 1.12}, {"t": d, "rot": 10, "escala": 1.0}], fps=10)
             + [brillo(540, 1080, 300, "#9ad0ff", 0.35, 0.5, pulso=[0.1, 0.8])],
             cam(1.15, 1.0, (540, 1080)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.15, "rumor", -16), (0.5, "brillo", -18)])


@v.plano(4, "está en su polo norte: Saturno inclinado con sus anillos y una flecha al hexágono de arriba")
def _(d):
    return P(NEGRO, [BG("bg_esp_saturno"), OB("saturno_lado", 540, 1080, 1080, z=0.45, keys=[{"t": 0, "escala": 1.25, "y": 1250}, {"t": 0.45, "escala": 1.0, "y": 1080, "ease": "salida"}, {"t": d, "rot": -3}]),
                     senala(540, 892, 0.35, d - 0.05, 90, CIAN), flecha([[300, 720], [470, 860]], 0.35, 0.8, CIAN, 8, z=0.6)],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "POLO NORTE", "#141414", "#2ff3ffe6", 110, y=620)], sfx=[(0.05, "whoosh", -16), (0.4, "ding", -18)])


@v.plano(9, "seis lados casi rectos: el planeta desde arriba y una línea que recorre los seis lados")
def _(d):
    pts = [(540 + 175 * 1.08 * math.cos(math.radians(30 + 60 * k)), 1080 + 175 * 1.08 * math.sin(math.radians(30 + 60 * k))) for k in range(7)]
    return P(NEGRO, [BG("bg_esp_saturno")] + polo(540, 1080, 1080, d, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 12}])
             + [flecha([list(p) for p in pts], 0.1, max(0.7, d * 0.6), ORO, 12, punta=False, z=0.6)],
             cam(1.0, 1.12, (540, 1080)), "corte", hud=[contador(0.1, d - 0.05, 0, 6, max(0.6, d * 0.55), " LADOS", tam=120, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.1, "trazo", -18)])


@v.plano(13, "hechos de nubes y viento: de cerca, las rachas corren por el borde")
def _(d):
    return P(SAT, [nubes()] + hexa(540, 1080, 1700, d, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 8}], fps=12)
             + lineas_vel(760, 760, 3, "#ffffffcc") + lineas_vel(320, 1400, 5, "#ffffffcc"),
             cam(1.0, 1.06, (700, 900)), "corte", hud=[cap(0.2, d - 0.05, "VIENTO", "#141414", "#ffffffe6", 120, y=560)], sfx=[(0.1, "rumor", -16), (0.3, "whoosh", -20)])


@v.plano(18, "y es enorme: el planeta se acerca de golpe")
def _(d):
    return P(NEGRO, [BG("bg_esp_saturno")] + polo(540, 1080, 900, d, keys=[{"t": 0, "escala": 0.7, "rot": 0}, {"t": min(0.4, d * 0.5), "escala": 1.25, "ease": "elastico"}, {"t": d, "rot": 6}]),
             cam(1.0, 1.08, (540, 1080), temblor=2), "corte", hud=[cap(0.15, d - 0.05, "ENORME", "#ffffff", "#ff3d3de6", 130, y=560)], sfx=[(0.05, "impacto", -14)], energia=0.6)


@v.plano(21, "cada lado mide lo que la Tierra de punta a punta: una Tierra se posa sobre un lado y una regla lo mide")
def _(d):
    a, b = HX[0], HX[1]
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    return P(SAT, [nubes()] + hexa(540, 1080, 1300, d, fps=8)
             + [flecha([[a[0], a[1]], [b[0], b[1]]], 0.1, 0.6, LIMA, 14, z=0.55),
                OB("tierra_azul", mx + 70, my - 20, 440, z=0.6, keys=[{"t": 0, "x": 1300, "rot": -40}, {"t": min(0.7, d * 0.45), "x": mx + 70, "rot": 0, "ease": "salida"}, {"t": d, "rot": 10}]),
                flecha([[mx + 70 - 220, my + 260], [mx + 70 + 220, my + 260]], 0.5, 0.9, LIMA, 8, z=0.6), flecha([[mx + 70 + 220, my + 260], [mx + 70 - 220, my + 260]], 0.5, 0.9, LIMA, 8, z=0.6)],
             cam(1.0, 1.05, (640, 1150)), "corte", hud=[cap(0.4, d - 0.05, "LADO = TIERRA", "#141414", "#5dff8ae6", 96, y=560)], sfx=[(0.1, "trazo", -18), (0.6, "pop", -16)])


@v.plano(35, "dentro caben casi cuatro Tierras: cuatro Tierras caen dentro del hexágono")
def _(d):
    els = [nubes()] + hexa(540, 1080, 1300, d, fps=8)
    for i, (x, y) in enumerate(((360, 920), (720, 920), (360, 1240), (720, 1240))):
        ti = 0.05 + i * min(0.2, d / 7)
        els.append(OB("tierra_azul", x, y, 330, z=0.6, keys=cae(ti, ti + 0.4, y - 700, y) + [{"t": 0, "op": 0}, {"t": ti, "op": 1}]))
    return P(SAT, els, cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "4 TIERRAS", "#141414", "#2ff3ffe6", 120, y=560)],
             sfx=[(0.3, "pop", -16), (0.5, "pop", -16), (0.7, "pop", -16), (0.9, "pop", -16)])


@v.plano(41, "lo descubrieron las sondas Voyager: la sonda cruza delante de Saturno")
def _(d):
    return P(NEGRO, [BG("bg_esp_sondas"), OB("saturno_lado", 700, 1200, 760, z=0.3, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 0}]),
                     OB("voyager", 400, 900, 640, z=0.6, keys=[{"t": 0, "x": -300, "y": 760, "rot": -10}, {"t": d, "x": 620, "y": 980, "rot": 6, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "VOYAGER", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "whoosh", -16), (0.5, "senal", -20)])


@v.plano(47, "a principios de los años ochenta: la sonda pasa y su antena hace un destello")
def _(d):
    return P(NEGRO, [BG("bg_esp_sondas"), OB("saturno_lado", 600, 1200, 900, z=0.3),
                     OB("voyager", 700, 950, 760, z=0.6, keys=[{"t": 0, "x": 520, "rot": 0}, {"t": d, "x": 860, "rot": 6}]),
                     brillo(700, 880, 220, "#ffffff", 0.7, 0.62, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 1}, {"t": 0.6, "op": 0}])],
             cam(1.0, 1.06, (620, 1000)), "corte", hud=[cap(0.15, d - 0.05, "AÑOS 80", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.3, "brillo", -18)])


@v.plano(52, "más de veinte años después llegó la sonda Cassini: la sonda grande entra y se frena junto a Saturno")
def _(d):
    return P(NEGRO, [BG("bg_esp_sondas"), OB("saturno_lado", 640, 1300, 860, z=0.3),
                     OB("cassini", 380, 950, 420, z=0.6, keys=[{"t": 0, "y": 300, "x": 200, "rot": 20}, {"t": min(0.7, d * 0.45), "y": 950, "x": 380, "rot": -4, "ease": "salida"}, {"t": d, "rot": 2}])],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 20, max(0.6, d * 0.5), " AÑOS", contar_prefijo="+", tam=120, color="#141414", capsula="#5dff8ae6", y=560)],
             sfx=[(0.1, "whoosh", -16), (0.6, "golpe", -20)])


@v.plano(61, "y seguía ahí, igual: el hexágono visto desde arriba, señalado")
def _(d):
    return P(NEGRO, [BG("bg_esp_saturno")] + polo(540, 1080, 1080, d, keys=[{"t": 0, "rot": 20}, {"t": d, "rot": 30}])
             + [senala(540, 1080, 0.2, d - 0.05, 230, LIMA)],
             cam(1.0, 1.08, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "IGUAL", "#141414", "#5dff8ae6", 130, y=560)], sfx=[(0.2, "ding", -18)])


@v.plano(65, "¿cómo puede el viento hacer esquinas?: la cámara se va a una esquina del hexágono")
def _(d):
    a = HX[0]
    return P(SAT, [nubes()] + hexa(540, 1080, 1300, d, fps=8) + [senala(a[0], a[1], 0.3, d - 0.05, 110, MAG)],
             cam(1.0, 1.35, (540, 1080), (a[0] - 80, a[1])), "corte", hud=[cap(0.1, d - 0.05, "¿ESQUINAS?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(71, "es una corriente que da vueltas al polo: una flecha recorre el hexágono y el planeta gira")
def _(d):
    pts = [[540 + 200 * math.cos(math.radians(30 + 60 * k)), 1080 + 200 * math.sin(math.radians(30 + 60 * k))] for k in range(6)] + [[540 + 200 * math.cos(math.radians(30)), 1080 + 200 * math.sin(math.radians(30))]]
    return P(NEGRO, [BG("bg_esp_saturno")] + polo(540, 1080, 1150, d, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 40}])
             + [flecha(pts, 0.1, max(0.8, d * 0.75), CIAN, 12, z=0.6)],
             cam(1.0, 1.1, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "CORRIENTE", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "whoosh", -18), (0.3, "rumor", -20)])


@v.plano(79, "a más de trescientos km/h: el hexágono de cerca a toda velocidad")
def _(d):
    return P(SAT, [nubes()] + hexa(540, 1080, 1500, d, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -18}], fps=16)
             + lineas_vel(800, 800, 7, "#ffffffcc") + lineas_vel(300, 1300, 9, "#ffffffcc") + lineas_vel(820, 1380, 11, "#ffffffcc"),
             cam(1.0, 1.08, (540, 1080), temblor=3), "corte",
             hud=[contador(0.1, d - 0.05, 0, 300, max(0.6, d * 0.55), " KM/H", contar_prefijo="+", tam=120, color="#141414", capsula="#2ff3ffe6", y=560)],
             sfx=[(0.05, "rumor", -13), (0.3, "whoosh", -18)], energia=0.8)


@v.plano(86, "en Oxford pusieron agua a girar en un tanque: la investigadora junto al tanque del laboratorio")
def _(d):
    s = C.SUELO["bg_laboratorio"]
    return P(LAB, [BG("bg_laboratorio"), PZ("tanque_mesa", 620, s, 620, z=0.5, keys=aparece(0.0, 0.3)), PZ("investigadora", 230, s, 900, z=0.55, keys=[{"t": 0, "x": 160}, {"t": d, "x": 230, "ease": "suave"}]),
                   onda(620, 1050, 0.3, 200, CIAN, 0.8, 0.6, 6, 0.24), onda(620, 1050, 0.9, 200, CIAN, 0.8, 0.6, 6, 0.24)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[BANDA(), cap(0.2, d - 0.05, "OXFORD", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "agua", -18)])


@v.plano(95, "con el centro a distinta velocidad que el borde: el tanque desde arriba, una flecha dentro y otra fuera")
def _(d):
    return P(NEGRO, [BG("bg_laboratorio"), OB("tanque_arriba", 540, 1080, 900, z=0.45, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 25}]),
                     flecha([[540, 880], [740, 1080], [540, 1280], [340, 1080]], 0.1, 0.5, MAG, 12, z=0.6),
                     flecha([[540, 700], [920, 1080], [540, 1460]], 0.2, max(0.9, d * 0.7), CIAN, 8, z=0.6)],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "2 VELOCIDADES", "#141414", "#ff3df2e6", 92, y=560)], sfx=[(0.1, "agua", -18), (0.3, "whoosh", -20)])


@v.plano(104, "¿y qué salió?: el agua gira y el tinte empieza a dibujar algo")
def _(d):
    return P(NEGRO, [BG("bg_laboratorio"), OB("tanque_arriba", 540, 1080, 900, z=0.45, keys=[{"t": 0, "rot": 25, "op": 1}, {"t": d, "rot": 40}]),
                     onda(540, 1080, 0.1, 380, CIAN, 0.7, 0.6, 6), onda(540, 1080, 0.5, 380, CIAN, 0.7, 0.6, 6)],
             cam(1.1, 1.2, (540, 1080)), "corte", hud=[cap(0.05, d - 0.05, "¿QUÉ SALIÓ?", "#141414", "#ffffffe6", 110, y=560)], sfx=[(0.05, "subida", -18)])


@v.plano(107, "un hexágono: el tinte verde brilla con forma de hexágono")
def _(d):
    return P(NEGRO, [BG("bg_laboratorio"), OB("tanque_arriba", 540, 1080, 900, z=0.45, keys=[{"t": 0, "rot": 40, "escala": 1.0}, {"t": 0.3, "escala": 1.08, "ease": "elastico"}, {"t": d, "rot": 46}]),
                     brillo(540, 1080, 360, "#5dffb0", 0.6, 0.5, keys=[{"t": 0, "op": 0}, {"t": 0.2, "op": 1}], pulso=[0.15, 0.6])],
             cam(1.05, 1.0, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "¡HEXÁGONO!", "#141414", "#5dff8ae6", 130, y=560)], sfx=[(0.05, "impacto", -14), (0.1, "brillo", -16)], energia=0.7)


@v.plano(109, "aun así, nadie sabe del todo: la investigadora mira el tanque, pensativa")
def _(d):
    s = C.SUELO["bg_laboratorio"]
    return P(LAB, [BG("bg_laboratorio"), PZ("tanque_mesa", 700, s, 620, z=0.5), PZ("investigadora", 300, s, 1000, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}])],
             cam(1.0, 1.08, (420, 1000)), "corte", hud=[BANDA(), cap(0.15, d - 0.05, "NADIE LO SABE", "#ffffff", "#ff3d3de6", 104, y=560)], sfx=[(0.15, "senal", -20)])


@v.plano(115, "por qué en Saturno dura tanto: Saturno gira despacio con su hexágono arriba")
def _(d):
    return P(NEGRO, [BG("bg_esp_saturno"), OB("saturno_lado", 540, 1150, 1080, z=0.45, keys=[{"t": 0, "escala": 1.0, "rot": 2}, {"t": d, "escala": 1.08, "rot": -2}]),
                     senala(540, 960, 0.3, d - 0.05, 80, MAG)],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¿POR QUÉ?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.15, "rumor", -20)])


@v.plano(121, "y además cambia de color: el planeta desde arriba, el hexágono azul se vuelve dorado")
def _(d):
    t = max(0.5, d * 0.55)
    return P(NEGRO, [BG("bg_esp_saturno"), OB("saturno_polo_a", 540, 1080, 1080, z=0.45, keys=[{"t": 0, "op": 1, "rot": 0}, {"t": t, "op": 0, "rot": 8}]),
                     OB("saturno_polo_dorado", 540, 1080, 1080, z=0.46, keys=[{"t": 0, "op": 0, "rot": 0}, {"t": t, "op": 1, "rot": 8}, {"t": d, "rot": 12}])],
             cam(1.0, 1.1, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "OTRO COLOR", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "brillo", -18)])


@v.plano(126, "en solo cuatro años pasó de azul a dorado: de cerca, el color cambia y los años corren")
def _(d):
    t = max(0.7, d * 0.65)
    return P(SAT, [nubes()] + hexa(540, 1080, 1300, d, fps=8, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}])
             + [OB("hex_cerca_dorado", 540, 1080, 1300, z=0.46, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}, {"t": d, "rot": 4}])],
             cam(1.0, 1.05, (540, 1080)), "corte",
             hud=[contador(0.1, d - 0.05, 2012, 2016, t, "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "tictac", -22, {"dur": 0.8})])


@v.plano(135, "¿te imaginabas un planeta con esquinas? (bucle): el hexágono vuelve, enorme, girando")
def _(d):
    return P(SAT, [nubes()] + hexa(540, 1080, 1300, d, keys=[{"t": 0, "rot": -6, "escala": 1.0}, {"t": d, "rot": 8, "escala": 1.1}], fps=10)
             + [brillo(540, 1080, 300, "#9ad0ff", 0.35, 0.5, pulso=[0.1, 0.8])],
             cam(1.0, 1.12, (540, 1080)), "corte", sfx=[(0.1, "whoosh", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=560):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(40, "micro: 4 Tierras")(micro(SAT, lambda d: [nubes()] + hexa(540, 1080, 1300, d) + [OB("tierra_azul", 540, 1080, 420, z=0.6, keys=late(0.0, 2, 0.1, 0.25))], "4", cap_f="#2ff3ffe6", sfx="golpe"))
v.plano(84, "micro: el vórtice a toda velocidad")(micro(SAT, lambda d: [nubes()] + hexa(540, 1080, 1700, d, fps=18) + lineas_vel(700, 900, 13, "#ffffffcc"), None, sfx="whoosh", foco=(560, 1060)))
v.plano(132, "micro: el hexágono dorado de cerca")(micro(SAT, lambda d: [nubes(), OB("hex_cerca_dorado", 540, 1080, 1300, z=0.46, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 6}])], "DORADO", sfx="brillo"))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-d-01-hexagono-saturno", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1219, "db": -13},
            claves=["Saturno", "hexágono", "polo", "norte", "seis", "nubes", "viento", "enorme", "Tierra", "cuatro", "Tierras", "Voyager", "ochenta",
                    "veinte", "Cassini", "igual", "esquinas", "corriente", "trescientos", "Oxford", "tanque", "centro", "velocidad", "nadie",
                    "color", "azul", "dorado", "planeta"],
            ep_extra={"sfx_bajo_voz": True})
