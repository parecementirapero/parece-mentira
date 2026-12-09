"""03 · Parecía un monstruo. Era hielo. (el sonido Bloop) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-j.
Experimento del lote: gancho de contraste («Parecía un monstruo. Era hielo.»).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import math, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209j as C  # noqa: E402
from comun_1209j import *  # noqa: E402,F401,F403
import ilus_1209j  # noqa: E402

SVG = ilus_1209j.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
HONDO = ["#041a34", "#01060e"]
HIELO = ["#7aa8d0", "#041424"]
LAB = ["#141428", "#06060e"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SA = C.SUELO["bg_antartida"]


def abismo():
    return BG("bg_abismo")


def onda_sonido(x0, x1, y, t0, t1, amp=120, sem=1, color=LIMA, sube=True, z=0.7, g=6):
    """Traza de sonido que se dibuja: zigzag cuya amplitud crece (el Bloop sube de tono y de fuerza)."""
    r = random.Random(sem)
    pts, n = [], 70
    for k in range(n + 1):
        u = k / n
        a = amp * (0.15 + 0.85 * (u if sube else math.sin(math.pi * u)))
        pts.append([x0 + (x1 - x0) * u, y + (a * r.uniform(0.4, 1.0) * (1 if k % 2 else -1) if 0 < k < n else 0)])
    return flecha(pts, t0, t1, color, g, punta=False, z=z)


def pantalla(els, d):
    """Monitor del laboratorio con la pantalla en negro (las trazas se dibujan encima)."""
    s = C.SUELO["bg_oficina_gris"]
    return [BG("bg_oficina_gris"), OB("pantalla_ordenador", 540, 1080, 860, z=0.5),
            {"tipo": "forma", "forma": "rect", "ancho": 810, "alto": 460, "relleno": "#04121c", "x": 538, "y": 968, "z": 0.505}] + els


def bestia(x, y, ancho, d, keys=(), z=0.45, op=1.0):
    """La silueta imaginada: avanza despacio, ondula y su ojo brilla."""
    s = ancho / 1600
    return [brillo(x, y, ancho * 0.45, "#2a7ab0", 0.45 * op, z - 0.02),
            OB("sombra_bestia", x, y, ancho, z=z, keys=[{"t": 0, "op": op}] + list(keys) + [{"t": 0, "rot": -2}, {"t": d, "rot": 2}]),
            brillo(x - 500 * s, y - 20 * s, 90 * s, ORO, 0.9 * op, z + 0.01, pulso=[0.3, 0.7], keys=list(keys) and [{**k, **({"x": k["x"] - 500 * s} if "x" in k else {})} for k in keys])]


@v.plano(0, "gancho (contraste): una silueta enorme con un ojo que brilla avanza en lo hondo y lanza ondas de sonido")
def _(d):
    return P(HONDO, [abismo()] + bestia(620, 1100, 1150, d, keys=arranque(620, 1100, d, "derecha", 260, 40))
             + ondas(276, 1090, 0.05, d, 0.4, r1=520, color=CIAN, dur=1.0, z=0.6, grosor=7),
             cam(1.12, 1.0, (540, 1100)), vineta=0.6, sfx=[(0.0, "rumor", -10), (0.1, "subida", -16), (0.3, "senal", -20)])


@v.plano(3, "era hielo: en la Antártida, un iceberg enorme se parte en dos con un crujido")
def _(d):
    t = min(0.45, d * 0.4)
    return P(HIELO, [BG("bg_antartida"),
                     OB("iceberg_izq", 540, SA + 100, 900, z=0.5, keys=[{"t": 0, "x": 540, "rot": 0}, {"t": t, "x": 540}, {"t": d, "x": 440, "rot": -7, "ease": "salida"}]),
                     OB("iceberg_der", 540, SA + 100, 900, z=0.5, keys=[{"t": 0, "x": 540, "rot": 0}, {"t": t, "x": 540}, {"t": d, "x": 660, "rot": 6, "ease": "salida"}])]
             + [onda(540, SA, t, 520, "#ffffff", 0.7, 0.45, 6, 0.25)],
             cam(1.0, 1.06, (540, 1050), temblor=3), "corte", hud=[cap(0.1, d - 0.05, "HIELO", "#141414", "#2ff3ffe6", 140, y=560)], sfx=[(t, "impacto", -10), (t, "golpe", -12)])


@v.plano(5, "en mil novecientos noventa y siete: un micrófono submarino baja por el agua oscura")
def _(d):
    return P(HONDO, [abismo(), PZ("hidrofono", 540, 1500, 900, z=0.5, keys=[{"t": 0, "y": 700}, {"t": d, "y": 1060, "ease": "salida"}]),
                     brillo(540, 1000, 160, ORO, 0.4, 0.49)],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 1980, 1997, max(0.6, d * 0.45), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "burbuja", -16)])


@v.plano(11, "unos micrófonos submarinos: el hidrófono de cerca, con su luz de aviso")
def _(d):
    return P(HONDO, [abismo(), OB("hidrofono", 540, 1200, 360, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}]),
                     brillo(540, 1150, 220, LIMA, 0.5, 0.55, pulso=[0.2, 0.6])] + ondas(540, 1150, 0.2, d, 0.5, r1=300, color=LIMA, dur=0.8, z=0.4, grosor=5),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "MICRÓFONOS", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(15, "de Estados Unidos captaron: una investigadora con cascos se sorprende")
def _(d):
    return P(LAB, [BG("bg_oficina_gris"), OB("oceanografa", 540, 1250, 980, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "escala": 1.0}, {"t": d, "escala": 1.04}])]
             + ondas(540, 820, 0.25, d, 0.4, r1=320, color=CIAN, dur=0.7, z=0.6, grosor=6),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "EE. UU.", "#ffffff", "#2a6affe6", 120, y=560)], sfx=[(0.2, "senal", -16)])


@v.plano(18, "un sonido rarísimo: en la pantalla se dibuja una onda que sube y sube")
def _(d):
    return P(LAB, pantalla([onda_sonido(170, 910, 970, 0.0, max(0.7, d * 0.85), 170, 3)], d),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "RARÍSIMO", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "subida", -14)])


@v.plano(21, "en el sur del océano Pacífico: el mapa, y un punto que parpadea lejos de todo")
def _(d):
    return P(HONDO, [BG("bg_estratosfera"), OB("mapa_sur", 540, 1080, 900, z=0.45, keys=aparece(0.0, 0.3)),
                     brillo(470, 1000, 60, ROJO, 0.9, 0.5, pulso=[0.3, 0.5]), senala(470, 1000, 0.3, d - 0.05, 80, ROJO)],
             cam(1.0, 1.06, (520, 1050)), "corte", hud=[cap(0.3, d - 0.05, "PACÍFICO SUR", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.3, "ding", -18)])


@v.plano(27, "lo llamaron Bloop: el nombre estalla con ondas en el agua")
def _(d):
    return P(HONDO, [abismo(), OB("hidrofono", 540, 1250, 300, z=0.45)] + ondas(540, 1150, 0.05, d, 0.3, r1=480, color=MAG, dur=0.9, z=0.5, grosor=8),
             cam(1.0, 1.08, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "BLOOP", "#ffffff", "#ff3df2e6", 170, y=600)], sfx=[(0.15, "burbuja", -12), (0.2, "golpe", -14)])


@v.plano(30, "duró cerca de un minuto: la traza recorre la pantalla de punta a punta y el contador sube")
def _(d):
    return P(LAB, pantalla([onda_sonido(170, 910, 970, 0.0, d * 0.95, 150, 5, CIAN)], d),
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 60, max(0.8, d * 0.85), " S", miles=False, tam=130, color="#141414", capsula="#2ff3ffe6", y=560)], sfx=[(0.05, "rumor", -18)])


@v.plano(35, "y se oyó a más de cinco mil kilómetros: en el mapa, la onda llega de un micrófono a otro")
def _(d):
    return P(HONDO, [BG("bg_estratosfera"), OB("mapa_sur", 540, 1080, 900, z=0.45),
                     brillo(470, 1000, 60, ROJO, 0.9, 0.5, pulso=[0.3, 0.5]),
                     flecha([[470, 1000], [300, 760], [170, 600]], 0.1, max(0.6, d * 0.5), LIMA, 10, z=0.6),
                     flecha([[470, 1000], [760, 720], [820, 620]], 0.2, max(0.7, d * 0.55), LIMA, 10, z=0.6)]
             + ondas(470, 1000, 0.05, d, 0.45, r1=380, color=LIMA, dur=0.9, z=0.55, grosor=5),
             cam(1.0, 1.04, (520, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 5000, max(0.6, d * 0.5), " KM", contar_prefijo="+", tam=130, color="#141414", capsula="#5dff8ae6", y=560)], sfx=[(0.1, "trazo", -18)])


@v.plano(44, "mucho más lejos que el canto de una ballena azul: la ballena canta con ondas pequeñas")
def _(d):
    return P(HONDO, [abismo()] + [OB("ballena_a", 0, 0, 1100, z=0.5, keys=[{"t": 0, "x": 700, "y": 1150}, {"t": d, "x": 460, "y": 1130, "ease": "lineal"}])]
             + ondas(300, 1120, 0.1, d, 0.5, r1=160, color=CIAN, dur=0.6, z=0.55, grosor=5),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "BALLENA AZUL", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.1, "senal", -20), (0.3, "agua", -20)])


@v.plano(54, "¿qué podía sonar así?: la silueta enorme vuelve a pasar en la oscuridad")
def _(d):
    return P(HONDO, [abismo()] + bestia(540, 1150, 1500, d, keys=[{"t": 0, "x": 700}, {"t": d, "x": 460, "ease": "lineal"}], op=0.9),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "¿QUÉ ERA?", "#ffffff", "#ff3df2e6", 130, y=560)], sfx=[(0.1, "rumor", -14)])


@v.plano(58, "se habló de un calamar gigante: un calamar enorme sube desde el fondo")
def _(d):
    return P(HONDO, [abismo(), OB("calamar", 540, 1200, 560, z=0.5, keys=[{"t": 0, "y": 1600}, {"t": min(0.6, d * 0.45), "y": 1180, "ease": "salida"}, {"t": d, "y": 1120, "rot": 3}]),
                     brillo(470, 940, 70, "#fff2c0", 0.5, 0.51, keys=[{"t": 0, "y": 1360}, {"t": min(0.6, d * 0.45), "y": 940, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "¿CALAMAR?", "#ffffff", "#c8301ee6", 130, y=560)], sfx=[(0.1, "whoosh", -14), (0.3, "burbuja", -18)])


@v.plano(64, "o algo más grande que cualquier ballena: la ballena pasa delante y detrás, una sombra el triple de grande")
def _(d):
    return P(HONDO, [abismo()] + bestia(560, 1050, 2200, d, keys=[{"t": 0, "x": 720}, {"t": d, "x": 440, "ease": "lineal"}], z=0.4, op=0.85)
             + [OB("ballena_b", 0, 0, 620, z=0.55, keys=[{"t": 0, "x": 300, "y": 1350}, {"t": d, "x": 520, "y": 1340, "ease": "lineal"}])],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "¿MÁS GRANDE?", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "rumor", -12)], energia=0.8)


@v.plano(72, "pero esos micrófonos estaban ahí para escuchar volcanes submarinos: un volcán escupe burbujas junto al micrófono")
def _(d):
    return P(HONDO, [abismo(), PZ("volcan_sub", 600, 1720, 820, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                     brillo(600, 1200, 220, "#ff8a30", 0.5, 0.46, pulso=[0.2, 0.4]),
                     OB("hidrofono", 220, 1100, 220, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}])]
             + ondas(600, 1180, 0.3, d, 0.5, r1=260, color="#ffa040", dur=0.7, z=0.5, grosor=5),
             cam(1.0, 1.05, (540, 1250)), "corte", hud=[cap(0.4, d - 0.05, "VOLCANES", "#141414", "#ffa040e6", 120, y=560)], sfx=[(0.3, "burbuja", -14), (0.6, "rumor", -16)])


@v.plano(81, "no monstruos: la silueta se tacha")
def _(d):
    return P(HONDO, [abismo()] + bestia(540, 1100, 1300, d, op=0.8) + tacha(540, 1100, 0.15, 260),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.05, d - 0.05, "¡NO!", "#ffffff", "#ff3d3de6", 150, y=560)], sfx=[(0.15, "zap", -14)])


@v.plano(83, "¿y entonces?: la investigadora con cascos, pensando")
def _(d):
    return P(LAB, [BG("bg_oficina_gris"), OB("oceanografa", 540, 1250, 980, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -3}])],
             cam(1.0, 1.08, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "¿ENTONCES?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(85, "años después, los investigadores: el mapa, y los micrófonos viajan hacia la Antártida")
def _(d):
    els = [BG("bg_estratosfera"), OB("mapa_sur", 540, 1080, 900, z=0.45)]
    for i, (x0, x1) in enumerate(((360, 320), (520, 560), (680, 760))):
        els.append(OB("hidrofono", 0, 0, 60, z=0.55, keys=[{"t": 0, "x": x0, "y": 900}, {"t": 0.2 + i * 0.1, "x": x0, "y": 900}, {"t": max(0.8, d * 0.7), "x": x1, "y": 1380, "ease": "suave"}]))
    els += [senala(540, 1440, 0.6, d - 0.05, 200, CIAN)]
    return P(HONDO, els, cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "AÑOS DESPUÉS", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.2, "whoosh", -18)])


@v.plano(89, "pusieron micrófonos más cerca de la Antártida: un micrófono cae al mar helado junto al glaciar")
def _(d):
    t = min(0.6, d * 0.4)
    return P(HIELO, [BG("bg_mar_iceberg"),
                     PZ("hidrofono", 300, 1800, 760, z=0.5, keys=[{"t": 0, "y": 700}, {"t": t, "y": 1420, "ease": "entrada"}, {"t": d, "y": 1480}])]
             + [onda(300, 960, t * 0.6, 200, "#ffffff", 0.6, 0.45, 5, 0.25)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "ANTÁRTIDA", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(t * 0.7, "agua", -12)])


@v.plano(96, "¿y qué oyeron?: la investigadora escucha con los ojos muy abiertos")
def _(d):
    return P(LAB, [BG("bg_oficina_gris"), OB("oceanografa", 540, 1250, 1100, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}])]
             + ondas(540, 760, 0.1, d, 0.35, r1=300, color=CIAN, dur=0.6, z=0.6, grosor=6),
             cam(1.0, 1.08, (540, 950)), "corte", hud=[cap(0.05, d - 0.05, "¿QUÉ OYERON?", "#141414", "#ff3df2e6", 104, y=560)], sfx=[(0.1, "senal", -16)])


@v.plano(99, "sonidos iguales: dos trazas idénticas, una encima de otra")
def _(d):
    return P(LAB, pantalla([onda_sonido(170, 910, 870, 0.0, max(0.6, d * 0.6), 80, 7, LIMA, g=5),
                            onda_sonido(170, 910, 1070, 0.15, max(0.7, d * 0.7), 80, 7, CIAN, g=5)], d),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.05, d - 0.05, "= IGUALES", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.1, "ding", -18), (0.4, "ding", -18)])


@v.plano(101, "icebergs enormes que se rajan: una grieta recorre el iceberg de arriba abajo")
def _(d):
    return P(HIELO, [BG("bg_antartida"), OB("iceberg", 540, SA + 110, 1000, z=0.5, keys=tiembla(540, SA + 110, 0.2, d, 4)),
                     flecha([[545, SA - 270], [560, SA - 160], [515, SA - 60], [570, SA + 50]], 0.1, max(0.6, d * 0.7), "#1a4a7a", 12, punta=False, z=0.55)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "SE RAJAN", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.1, "roce", -12), (0.4, "golpe", -16)])


@v.plano(106, "y se parten: las dos mitades se separan y caen al mar")
def _(d):
    return P(HIELO, [BG("bg_antartida"),
                     OB("iceberg_izq", 540, SA + 110, 1000, z=0.5, keys=[{"t": 0, "x": 540, "rot": 0, "y": SA + 110}, {"t": d, "x": 380, "rot": -14, "y": SA + 180, "ease": "entrada"}]),
                     OB("iceberg_der", 540, SA + 110, 1000, z=0.5, keys=[{"t": 0, "x": 540, "rot": 0, "y": SA + 110}, {"t": d, "x": 720, "rot": 12, "y": SA + 160, "ease": "entrada"}])]
             + ondas(540, SA, 0.1, d, 0.3, r1=520, color="#ffffff", dur=0.7, z=0.45, grosor=6, ey=0.25),
             cam(1.0, 1.05, (540, 1100), temblor=3), "corte", hud=[cap(0.05, d - 0.05, "SE PARTEN", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.05, "impacto", -10), (0.3, "ola", -12)], energia=0.9)


@v.plano(109, "un terremoto de hielo: todo tiembla y la onda sale disparada bajo el agua")
def _(d):
    return P(HIELO, [BG("bg_antartida"), OB("iceberg_izq", 380, SA + 180, 1000, z=0.5, keys=tiembla(380, SA + 180, 0.0, d, 8)),
                     OB("iceberg_der", 720, SA + 160, 1000, z=0.5, keys=tiembla(720, SA + 160, 0.0, d, 8))]
             + ondas(540, 1500, 0.05, d, 0.3, r1=600, color=CIAN, dur=0.8, z=0.55, grosor=8),
             cam(1.0, 1.04, (540, 1150), temblor=6), "corte", hud=[cap(0.05, d - 0.05, "TERREMOTO", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.05, "rumor", -8)], energia=1.0)


@v.plano(113, "que viaja miles de kilómetros bajo el agua: la onda cruza el océano oscuro de lado a lado")
def _(d):
    return P(HONDO, [abismo(), OB("hidrofono", 840, 1180, 200, z=0.5), brillo(840, 1150, 120, LIMA, 0.5, 0.51, keys=[{"t": 0, "op": 0}, {"t": d * 0.7, "op": 0}, {"t": d * 0.8, "op": 1}]),
                     flecha([[60, 1100], [400, 1180], [780, 1150]], 0.05, d * 0.75, CIAN, 12, disc=[30, 18], z=0.6)]
             + ondas(60, 1100, 0.05, d, 0.4, r1=700, color=CIAN, dur=1.2, z=0.45, grosor=6),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "MILES DE KM", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.1, "whoosh", -16)])


@v.plano(121, "el monstruo del Pacífico era un pedazo de hielo rompiéndose: la silueta se deshace y aparece el iceberg partido")
def _(d):
    t = max(0.8, d * 0.4)
    return P(HONDO, [abismo()] + bestia(540, 1100, 1500, d, keys=[{"t": 0, "op": 1, "escala": 1.0}, {"t": t, "op": 0, "escala": 1.15, "ease": "suave"}])
             + [OB("iceberg_izq", 520, 1150, 800, z=0.5, keys=[{"t": 0, "op": 0}, {"t": t * 0.7, "op": 0}, {"t": t, "op": 1}, {"t": d, "x": 470, "rot": -6}]),
                OB("iceberg_der", 560, 1150, 800, z=0.5, keys=[{"t": 0, "op": 0}, {"t": t * 0.7, "op": 0}, {"t": t, "op": 1}, {"t": d, "x": 610, "rot": 6}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(t, d - 0.05, "ERA HIELO", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(t, "impacto", -12)])


@v.plano(131, "¿lo sabías? (bucle): la silueta con el ojo brillante vuelve en lo hondo")
def _(d):
    return P(HONDO, [abismo()] + bestia(620, 1100, 1150, d, keys=[{"t": 0, "x": 660}, {"t": d, "x": 600}])
             + ondas(276, 1090, 0.05, d, 0.45, r1=520, color=CIAN, dur=1.0, z=0.6, grosor=7),
             cam(1.0, 1.1, (540, 1100)), "corte", sfx=[(0.1, "rumor", -14)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1050), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(41, "micro: 5.000 km")(micro(HONDO, lambda d: [abismo()] + ondas(540, 1100, 0.0, d, 0.25, r1=600, color=LIMA, dur=0.6, z=0.5, grosor=8), "5.000 KM", cap_f="#5dff8ae6", sfx="golpe"))

golpes(v, n=6, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-j-03-sonido-bloop", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1239, "db": -13},
            claves=["monstruo", "hielo", "noventa", "siete", "micrófonos", "submarinos", "Unidos", "rarísimo", "Pacífico", "Bloop", "minuto",
                    "cinco", "kilómetros", "ballena", "azul", "calamar", "gigante", "grande", "volcanes", "monstruos", "entonces", "Antártida",
                    "oyeron", "iguales", "icebergs", "rajan", "parten", "terremoto", "miles", "rompiéndose"],
            ep_extra={"sfx_bajo_voz": True})
