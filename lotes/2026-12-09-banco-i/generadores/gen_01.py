"""01 · Te cae polvo del espacio (micrometeoritos) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-i.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209i as C  # noqa: E402
from comun_1209i import *  # noqa: E402,F401,F403
import ilus_1209i  # noqa: E402

SVG = ilus_1209i.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
HIELO = ["#4a86c8", "#e8f4fc"]
LAB = ["#0c1626", "#0a1220"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SA = C.SUELO["bg_antartida"]


def chispa(x0, y0, x1, y1, t0, t1, ancho=160, z=0.5):
    """Un grano que entra ardiendo en diagonal (de arriba a la izquierda hacia abajo a la derecha)."""
    return OB("micromet_fuego", x0, y0, ancho, z=z, keys=[{"t": 0, "op": 0}, {"t": t0, "x": x0, "y": y0, "op": 1}, {"t": t1, "x": x1, "y": y1, "op": 1, "ease": "lineal"},
                                                         {"t": t1 + 0.1, "op": 0}])


def lluvia(d, n=9, sem=1, ancho=(90, 170), zona=(-200, 900), dur=(0.8, 1.4), z=0.5):
    """Muchos granos ardiendo que caen a la vez (cada uno con su estela); la mitad ya venía cayendo al empezar el plano."""
    import random
    r = random.Random(sem)
    out = []
    for k in range(n):
        x0, y0 = r.uniform(*zona), r.uniform(250, 900)
        x1, y1 = x0 + 500, y0 + 600
        du = r.uniform(*dur)
        w = r.uniform(*ancho)
        if k % 2 == 0:   # ya estaba cayendo: arranca a mitad del recorrido
            u = r.uniform(0.1, 0.7)
            out.append(chispa(x0 + 500 * u, y0 + 600 * u, x1, y1, 0.0, du * (1 - u), w, z=z + k * 0.003))
        else:
            t0 = r.uniform(0, max(0.1, d - 0.3))
            out.append(chispa(x0, y0, x1, y1, t0, t0 + du, w, z=z + k * 0.003))
    return out


def tierra_abajo(z=0.3):
    return BG("bg_estratosfera")


@v.plano(0, "gancho: un grano de polvo del espacio enorme entra ardiendo en la atmósfera, con su estela")
def _(d):
    return P(NEGRO, [tierra_abajo(),
                     OB("micromet_fuego", 500, 880, 1100, z=0.55, keys=arranque(500, 880, d, "arriba", 260, -60) + [{"t": 0, "rot": -4}, {"t": d, "rot": 3}]),
                     brillo(620, 1000, 260, "#ff9a3a", 0.5, 0.5, pulso=[0.15, 0.4])] + lluvia(d, 4, 3, (60, 110), z=0.3),
             cam(1.15, 1.0, (560, 980)), vineta=0.45, sfx=[(0.0, "meteoro", -12), (0.1, "whoosh", -14)])


@v.plano(5, "miles de toneladas cada año: una lluvia de granos ardiendo cae sobre la Tierra")
def _(d):
    return P(NEGRO, [BG("bg_espacio_polvo"), OB("tierra_azul", 540, 1500, 1100, z=0.3, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 6}])] + lluvia(d, 14, 5, (70, 150)),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "TONELADAS", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.05, "meteoro", -18), (0.5, "fugaz", -22)])


@v.plano(10, "son micrometeoritos: los granos, de cerca (uno fundido, otro sin fundir)")
def _(d):
    return P(NEGRO, [BG("bg_espacio_polvo"),
                     OB("esferula", 360, 1050, 460, z=0.5, keys=aparece(0.05, 0.4) + [{"t": 0.45, "rot": 0}, {"t": d, "rot": 25}]),
                     OB("micromet_grano", 740, 1120, 420, z=0.52, keys=aparece(0.25, 0.4) + [{"t": 0.65, "rot": 0}, {"t": d, "rot": -15}]),
                     brillo(360, 1050, 300, "#9ad0ff", 0.3, 0.4)],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "MICROMETEORITOS", "#141414", "#2ff3ffe6", 92, y=620)], sfx=[(0.05, "pop", -18), (0.3, "pop", -18)])


@v.plano(12, "granos de menos de un milímetro: una regla y, junto a la raya del milímetro, un grano diminuto")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("regla_en", 540, 1000, 1500, z=0.45, keys=[{"t": 0, "x": 640}, {"t": d, "x": 600, "ease": "suave"}]),
                   OB("esferula", 520, 1110, 40, z=0.55, keys=cae(0.1, 0.6, 800, 1110)),
                   senala(520, 1110, 0.6, d - 0.05, 70, CIAN), flecha([[470, 1200], [570, 1200]], 0.3, 0.7, ORO, 6, punta=False, z=0.6)],
             cam(1.4, 1.6, (540, 1060)), "corte", hud=[cap(0.2, d - 0.05, "MENOS DE 1 MM", "#141414", "#ffd23fe6", 104, y=620)], sfx=[(0.5, "tic", -16)])


@v.plano(18, "¿pero cómo se pesa algo tan pequeño?: un grano cae en una báscula y la aguja ni se mueve")
def _(d):
    s = C.SUELO["bg_laboratorio"]
    return P(LAB, [BG("bg_laboratorio"), PZ("bascula", 540, s, 900, z=0.45, pie=20),
                   OB("esferula", 540, 1000, 34, z=0.55, keys=cae(0.2, 0.7, 500, 1050)), senala(540, 1050, 0.7, d - 0.05, 60, MAG)],
             cam(1.0, 1.08, (540, 900)), "corte", hud=[cap(0.15, d - 0.05, "¿CÓMO SE PESA?", "#141414", "#ff3df2e6", 104, y=600)], sfx=[(0.6, "tic", -18), (0.1, "pop", -20)])


@v.plano(25, "un equipo francés fue a la Antártida: el globo gira y se enciende el continente helado")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("polo_sur", 540, 1050, 860, z=0.45, keys=[{"t": 0, "rot": -30, "escala": 0.8}, {"t": min(0.6, d * 0.4), "rot": 0, "escala": 1.0, "ease": "elastico"}, {"t": d, "rot": 8}]),
                     brillo(540, 1050, 320, "#ffffff", 0.35, 0.5, keys=[{"t": 0, "op": 0}, {"t": 0.5, "op": 1}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "ANTÁRTIDA", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.05, "whoosh", -16), (0.5, "brillo", -18)])


@v.plano(32, "a la base Concordia: dos edificios redondos sobre patas en medio del hielo; la investigadora llega")
def _(d):
    return P(HIELO, [BG("bg_antartida"), PZ("concordia", 640, SA - 20, 760, z=0.35, pie=20, keys=[{"t": 0, "escala": 1.06}, {"t": d, "escala": 1.0}]),
                     PZ("cientifica_polar", 200, SA + 200, 900, z=0.6, keys=[{"t": 0, "x": 80}, {"t": d, "x": 220, "ease": "suave"}]),
                     polvo("#ffffff", 50, (0, 600, 1080, 1400), 7)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "CONCORDIA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "rumor", -22)])


@v.plano(36, "a más de mil kilómetros de la costa: sobre el mapa, una flecha va de la costa al interior")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("polo_sur", 540, 1050, 1100, z=0.45, keys=[{"t": 0, "rot": 8}, {"t": d, "rot": 12}]),
                     flecha([[560, 1420], [560, 1260], [600, 1110]], 0.15, max(0.6, d * 0.5), ORO, 10, disc=[20, 14], z=0.6),
                     OB("concordia", 610, 1080, 150, z=0.62, keys=aparece(max(0.6, d * 0.5), 0.3))],
             cam(1.0, 1.06, (560, 1200)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 1000, max(0.6, d * 0.5), " KM", contar_prefijo="+", tam=120, color="#141414", capsula="#ffd23fe6", y=600)])


@v.plano(44, "allí casi no llega polvo de la Tierra: la meseta blanca e inmaculada; el viento solo levanta nieve")
def _(d):
    return P(HIELO, [BG("bg_antartida"), PZ("cientifica_polar", 640, SA + 80, 700, z=0.6, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                     polvo("#ffffff", 70, (0, 700, 1080, 1500), 9)] + lineas_vel(300, 1150, 3, "#ffffffaa"),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "NIEVE LIMPIA", "#141414", "#ffffffe6", 110, y=600)], sfx=[(0.1, "rumor", -18)])


@v.plano(52, "fundieron nieve de varias décadas: el bidón lleno de nieve se derrite y brilla")
def _(d):
    s = C.SUELO["bg_laboratorio"]
    return P(LAB, [BG("bg_laboratorio"), PZ("barril", 540, s, 760, z=0.45, pie=15, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}]),
                   brillo(540, 900, 260, "#ffb060", 0.0, 0.5, keys=[{"t": 0, "op": 0}, {"t": d * 0.6, "op": 0.8}]),
                   OB("gota", 470, 1280, 60, z=0.55, keys=cae(0.3, 0.8, 1000, 1290)), OB("gota", 620, 1280, 50, z=0.55, keys=cae(0.6, 1.1, 1000, 1290))],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "DÉCADAS DE NIEVE", "#141414", "#2ff3ffe6", 96, y=600)], sfx=[(0.3, "agua", -18)])


@v.plano(58, "y buscaron los granos al microscopio: la investigadora mira por el microscopio en el laboratorio")
def _(d):
    s = C.SUELO["bg_laboratorio"]
    return P(LAB, [BG("bg_laboratorio"), PZ("microscopio", 620, s, 820, z=0.45, pie=20),
                   PZ("investigadora", 300, s + 120, 900, z=0.55, keys=[{"t": 0, "x": 260}, {"t": d, "x": 300, "ease": "suave"}]),
                   brillo(640, 1090, 120, "#fff0c0", 0.6, 0.5, pulso=[0.2, 0.6])],
             cam(1.0, 1.05, (520, 1050)), "corte", hud=[cap(0.15, d - 0.05, "MICROSCOPIO", "#141414", "#ffd23fe6", 104, y=600)], sfx=[(0.2, "tic", -20)])


@v.plano(63, "resultado: cinco mil doscientas toneladas al año: la Tierra con la lluvia de polvo y la cifra que corre")
def _(d):
    t = max(0.8, d * 0.6)
    return P(NEGRO, [tierra_abajo(), OB("tierra_azul", 540, 1700, 1300, z=0.25, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 5}])] + lluvia(d, 18, 11, (80, 160)),
             cam(1.0, 1.06, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 5200, t, " T", tam=140, color="#141414", capsula="#ffd23fe6", y=600),
                  ],
             sfx=[(0.1, "subida", -16), (t, "impacto", -14), (0.3, "meteoro", -22)], energia=0.85)


@v.plano(71, "los meteoritos grandes no llegan ni a diez: un meteorito de roca cae, y una cifra pequeña")
def _(d):
    return P(NEGRO, [BG("bg_espacio_polvo"), OB("meteorito", 560, 1050, 800, z=0.5, keys=[{"t": 0, "x": 380, "y": 860, "rot": 0}, {"t": d, "x": 620, "y": 1120, "rot": 30, "ease": "lineal"}]),
                     brillo(560, 1050, 200, "#ff8a3a", 0.3, 0.45)],
             cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[cap(0.2, d - 0.05, "MENOS DE 10 T", "#ffffff", "#c8301ee6", 110, y=600)], sfx=[(0.1, "meteoro", -14)])


@v.plano(79, "la mayoría viene de cometas: un cometa cruza y suelta un rastro de polvo")
def _(d):
    return P(NEGRO, [BG("bg_espacio_polvo"),
                     OB("cometa", 700, 900, 1300, z=0.45, keys=[{"t": 0, "x": 950, "y": 820}, {"t": d, "x": 600, "y": 980, "ease": "lineal"}]),
                     polvo("#ffd8a0", 60, (0, 800, 1080, 1300), 12)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "COMETAS", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "brillo", -16), (0.4, "fugaz", -20)])


@v.plano(87, "entra a unos doce kilómetros por segundo: el grano cruza ardiendo con rayas de velocidad")
def _(d):
    return P(NEGRO, [tierra_abajo(), chispa(-100, 500, 900, 1300, 0.0, max(0.5, d * 0.85), 700, z=0.55)]
             + lineas_vel(500, 800, 3, "#ffd8a0cc") + lineas_vel(300, 1100, 5, "#ffd8a0cc"),
             cam(1.0, 1.04, (540, 1000), temblor=3), "corte",
             sfx=[(0.05, "meteoro", -12), (0.2, "whoosh", -16)], energia=0.8)


@v.plano(94, "y muchos granos se funden: el grano rugoso se pone al rojo y se vuelve una bolita")
def _(d):
    t = max(0.5, d * 0.55)
    return P(NEGRO, [tierra_abajo(),
                     OB("micromet_fuego", 400, 880, 1000, z=0.49, keys=[{"t": 0, "op": 0.9}, {"t": t, "op": 0.0}]),
                     OB("micromet_grano", 540, 1050, 560, z=0.5, keys=[{"t": 0, "op": 1, "rot": 0}, {"t": t, "op": 0, "rot": 40, "escala": 0.85}]),
                     brillo(540, 1050, 380, "#ff7a2a", 0.8, 0.52, keys=[{"t": 0, "op": 0.6}, {"t": t * 0.7, "op": 1}, {"t": d, "op": 0.5}]),
                     OB("esferula", 540, 1050, 480, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t * 0.5, "op": 0}, {"t": t, "op": 1, "escala": 1.0}, {"t": d, "rot": 20}])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "SE FUNDEN", "#ffffff", "#c8301ee6", 110, y=600)], sfx=[(0.1, "zap", -18), (t, "brillo", -16)])


@v.plano(100, "y llegan como bolitas diminutas: tres bolitas brillantes caen y botan")
def _(d):
    els = [BG("bg_laboratorio")]
    for i, (x, w) in enumerate(((330, 220), (560, 300), (790, 180))):
        ti = 0.05 + i * 0.15
        els.append(OB("esferula", x, 1150, w, z=0.5 + i * 0.01, keys=cae(ti, ti + 0.5, 700, 1150)))
    return P(LAB, els, cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "BOLITAS", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.3, "pop", -18), (0.45, "pop", -18), (0.6, "pop", -18)])


@v.plano(104, "y no solo caen en el hielo: granos que caen sobre la nieve de la Antártida")
def _(d):
    return P(HIELO, [BG("bg_antartida"), PZ("concordia", 780, SA - 60, 300, z=0.3, pie=20)] + lluvia(d, 8, 21, (150, 260), zona=(-300, 700), z=0.5),
             cam(1.0, 1.05, (540, 1100)), "corte", sfx=[(0.2, "fugaz", -20)])


@v.plano(111, "en París, Oslo y Berlín: tejados de ciudad y granos ardiendo que caen sobre ellos")
def _(d):
    return P(["#6fb6e8", "#d6eefa"], [BG("bg_paris")] + lluvia(d, 8, 23, (140, 240), zona=(-300, 700), z=0.5),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "3 CIUDADES", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "fugaz", -20)])


@v.plano(118, "los han encontrado en los canalones de los tejados: el canalón lleno de arenilla, y un imán saca granos brillantes")
def _(d):
    t = max(0.6, d * 0.45)
    return P(["#6fb6e8", "#d6eefa"], [BG("bg_paris"), OB("tejado", 540, 1060, 1300, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                                     OB("iman", 600, 900, 260, z=0.6, keys=[{"t": 0, "y": 700}, {"t": t, "y": 1010, "ease": "salida"}, {"t": d, "y": 880, "ease": "suave"}]),
                                     brillo(600, 1130, 120, "#9ad0ff", 0.0, 0.62, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0.9}])],
             cam(1.0, 1.08, (560, 1080)), "corte", hud=[cap(0.15, d - 0.05, "CANALONES", "#141414", "#ffd23fe6", 120, y=520)], sfx=[(t, "tic", -16), (t + 0.1, "brillo", -18)])


@v.plano(125, "en el tuyo también puede haber polvo de cometa: ciudad de noche, una estrella fugaz sobre los tejados")
def _(d):
    return P(NEGRO, [BG("bg_ciudad"), OB("cometa", 760, 640, 700, z=0.2, keys=[{"t": 0, "x": 820}, {"t": d, "x": 700, "ease": "lineal"}]),
                     fugaz(0.2, 900, 500, 500, 800)] + lluvia(d, 3, 31, (50, 80), zona=(-100, 600), z=0.3),
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "POLVO DE COMETA", "#141414", "#2ff3ffe6", 100, y=820)], sfx=[(0.1, "brillo", -18)])


@v.plano(134, "¿lo buscarías? (bucle): el grano enorme vuelve a entrar ardiendo")
def _(d):
    return P(NEGRO, [tierra_abajo(), OB("micromet_fuego", 520, 900, 900, z=0.55, keys=[{"t": 0, "x": 420, "y": 780, "rot": -4}, {"t": d, "x": 520, "y": 900, "rot": 0}]),
                     brillo(620, 1000, 260, "#ff9a3a", 0.5, 0.5, pulso=[0.15, 0.4])],
             cam(1.0, 1.12, (560, 980)), "corte", hud=[cap(0.1, d - 0.05, "¿LO BUSCARÍAS?", "#141414", "#ff3df2e6", 104, y=600)], sfx=[(0.1, "meteoro", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(8, "micro: los granos llegan a la Tierra, de cerca")(micro(NEGRO, lambda d: [BG("bg_espacio_polvo"), OB("tierra_azul", 540, 1500, 1100, z=0.3)] + lluvia(d, 8, 51, (120, 200)),
                                                                None, sfx="meteoro", foco=(540, 1150)))
v.plano(23, "micro: la aguja de la báscula, quieta")(micro(LAB, lambda d: [BG("bg_laboratorio"), PZ("bascula", 540, C.SUELO["bg_laboratorio"], 900, z=0.45, pie=20),
                                                                brillo(540, 640, 200, MAG, 0.3, 0.5, pulso=[0.15, 0.5]), OB("esferula", 540, 1050, 34, z=0.55)],
                                                     None, sfx="tic", foco=(540, 640)))
v.plano(61, "micro: lo que se ve por el microscopio")(micro(["#04121c", "#02080e"], lambda d: [BG("bg_espacio_polvo"),
                                                       OB("esferula", 440, 1050, 300, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 20}]),
                                                       OB("micromet_grano", 680, 1120, 260, z=0.5),
                                                       {"tipo": "forma", "forma": "circulo", "radio": 430, "relleno": "#000000", "op_relleno": 0, "grosor": 40, "borde": "#0a0a0aee", "x": 540, "y": 1080, "z": 0.9}],
                                                    None, sfx="tic"))
v.plano(69, "micro: cada año (el calendario pasa hojas)")(micro(NEGRO, lambda d: [BG("bg_espacio_polvo"), OB("calendario_taco", 540, 1050, 600, z=0.5, keys=late(0.0, 2, 0.1, 0.2))]
                                                          + lluvia(d, 5, 41, (90, 150)), "CADA AÑO", sfx="tic"))
v.plano(90, "micro: 12 km por segundo")(micro(NEGRO, lambda d: [tierra_abajo(), chispa(0, 600, 800, 1200, 0.0, max(0.3, d), 600)], "12 KM/S", cap_f="#ff9a3ae6", sfx="whoosh"))

golpes(v, n=7, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-i-01-polvo-espacial", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 12091, "db": -13},
            claves=["polvo", "espacio", "Miles", "toneladas", "micrometeoritos", "milímetro", "pesa", "pequeño", "Antártida", "Concordia",
                    "mil", "kilómetros", "costa", "Tierra", "nieve", "décadas", "microscopio", "cinco", "doscientas", "diez", "cometas",
                    "doce", "segundo", "funden", "bolitas", "hielo", "París", "Oslo", "Berlín", "canalones", "tejados", "cometa", "buscarías"],
            ep_extra={"sfx_bajo_voz": True})
