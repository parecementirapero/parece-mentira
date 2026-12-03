"""02 · Neptuno solo cumplió un año — método denso, estilo del vídeo largo. Lote 2026-12-02-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import math, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1202t as C  # noqa: E402
from comun_1202t import *  # noqa: E402,F401,F403
import ilus_1202t  # noqa: E402

SVG = ilus_1202t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
EST = ["#2a1e14", "#0a0604"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SE = SUELO["bg_estudio_1800"]


def orbita(cx, cy, rx, ry, color=CIAN, op=0.7, z=0.3, disc=False):
    return {"tipo": "forma", "forma": "elipse", "ancho": rx * 2, "alto": ry * 2, "relleno": "#ffffff", "op_relleno": 0, "grosor": 5, "borde": color,
            "x": cx, "y": cy, "z": z, "keys": [{"t": 0, "op": op}]}


def en_orbita(cx, cy, rx, ry, a0, a1, d, n=12):
    """Claves de posición a lo largo de una elipse (ángulos en grados, sentido antihorario en pantalla)."""
    ks = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        ks.append({"t": round(d * i / n, 3), "x": cx + rx * math.cos(a), "y": cy - ry * math.sin(a), "ease": "lineal"})
    return ks


def estela(cx, cy, rx, ry, a0, a1, t0, t1, color=CIAN, n=14):
    pts = [[cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy - ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))] for i in range(n + 1)]
    return flecha(pts, t0, t1, color, 10, punta=False, z=0.45)


@v.plano(0, "gancho: Neptuno enorme gira y recorre su órbita dejando una estela; la vuelta se cierra")
def _(d):
    ks = [{"t": 0, "x": 980, "y": 760, "rot": -30, "escala": 1.25}, {"t": 0.6, "x": 560, "y": 1080, "rot": 0, "escala": 1.0, "ease": "salida"}, {"t": d, "x": 700, "y": 1010, "rot": 20, "escala": 1.05, "ease": "suave"}]
    return P(NEGRO, [BG("bg_via_lactea"), estela(540, 1150, 620, 300, 200, 330, 0.0, d, CIAN), OB("neptuno", 540, 1100, 820, z=0.5, keys=ks),
                     brillo(540, 1100, 500, "#2a5ad0", 0.4, 0.3)], cam(1.15, 1.0, (540, 1050)), vineta=0.35, sfx=[(0.0, "whoosh", -16), (0.3, "brillo", -18)])


@v.plano(5, "uno solo desde que lo descubrimos: Neptuno con una vela de cumpleaños encima")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("neptuno", 540, 1200, 700, z=0.5, keys=[{"t": 0, "rot": -5}, {"t": d, "rot": 5}]),
                     OB("vela_a", 540, 760, 120, z=0.55, keys=aparece(0.1, 0.3)), brillo(540, 680, 90, ORO, 0.6, 0.56, pulso=[0.1, 1.0])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "1 AÑO", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.1, "ding", -16)])


@v.plano(11, "tarda unos ciento sesenta y cinco años: Neptuno avanza muy despacio alrededor del Sol")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), orbita(540, 1150, 460, 230), *sol(540, 1150, 90, z=0.4),
                     OB("neptuno", 540, 1150, 160, z=0.5, keys=en_orbita(540, 1150, 460, 230, -90, -60, d)), estela(540, 1150, 460, 230, -90, -60, 0, d, LIMA)],
             cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 165, max(0.8, d * 0.6), " AÑOS", miles=False, tam=120, color="#141414", capsula="#5dff8ae6", y=600)], sfx=[(0.2, "tictac", -20)])


@v.plano(24, "¿y cómo lo encontraron?: una lupa recorre el cielo estrellado")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("lupa", 540, 1050, 420, z=0.6, keys=[{"t": 0, "x": 260, "y": 1200}, {"t": d, "x": 800, "y": 950, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "¿CÓMO?", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.1, "roce", -18)])


@v.plano(28, "no mirando: el telescopio, tachado")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), PZ("telescopio", 540, SE + 20, 900, z=0.5)] + tacha(540, 1050, 0.2, 260),
             cam(1.0, 1.04, (540, 1050)), "corte", sfx=[(0.2, "zap", -16)])


@v.plano(30, "sino calculando: la hoja de cálculos con órbitas y una cruz donde debía estar")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), OB("mapa_cielo", 540, 1100, 960, z=0.5, keys=aparece(0.0, 0.3)), senala(540 + (620 - 400) * 1.2, 1100 + (450 - 300) * 1.2, 0.4, d - 0.05, 80, ROJO)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "CALCULANDO", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(0.1, "roce", -18), (0.4, "pop", -18)])


@v.plano(32, "Urano se movía raro: Urano avanza por su órbita con tirones")
def _(d):
    ks = en_orbita(540, 1150, 380, 200, 200, 250, d, 10)
    for i, k in enumerate(ks):
        k["y"] += (14 if i % 2 else -14)
    return P(NEGRO, [BG("bg_via_lactea"), orbita(540, 1150, 380, 200, LIMA, 0.6), *sol(540, 1150, 70, z=0.4), OB("urano", 300, 1200, 240, z=0.5, keys=ks)],
             cam(1.0, 1.05, (500, 1150)), "corte", hud=[cap(0.2, d - 0.05, "URANO", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.2, "tic", -18), (0.6, "tic", -18)])


@v.plano(36, "como si algo tirara de él: Urano grande y una flecha que tira hacia la oscuridad, donde hay una interrogación")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("urano", 330, 1100, 520, z=0.5, keys=[{"t": 0, "x": 330}, {"t": d, "x": 380, "ease": "suave"}]),
                     flecha([[560, 1100], [940, 1000]], 0.15, min(0.8, d * 0.5), MAG, 14, disc=[22, 14], z=0.6)],
             cam(1.0, 1.04, (540, 1080)), "corte", hud=[rotulo(0.4, d - 0.05, "?", tam=200, color="#ff3df2", capsula=None, x=930, y=900)], sfx=[(0.2, "senal", -18)])


@v.plano(42, "un matemático francés, Le Verrier: su cara en un estudio del siglo XIX")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), OB("lev_cara", 540, 1250, 1000, z=0.5, keys=[{"t": 0, "escala": 1.06}, {"t": d, "escala": 1.0, "ease": "suave"}])],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.4, d - 0.05, "LE VERRIER", "#141414", "#ffffffe6", 110, y=560)], sfx=[(0.3, "pop", -18)])


@v.plano(47, "calculó dónde tenía que estar ese algo: la cruz roja del cálculo se marca en la hoja")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), OB("mapa_cielo", 540, 1100, 1100, z=0.5),
                   flecha([[540 - 300, 1100 + 20], [540 + 240, 1100 + 170]], 0.1, min(0.9, d * 0.6), ORO, 8, disc=[18, 12], z=0.6)],
             cam(1.1, 1.3, (700, 1240)), "corte", sfx=[(0.1, "roce", -18), (0.8, "pop", -18)])


@v.plano(54, "y mandó una carta a Berlín: la carta cruza volando")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), OB("carta", 540, 1050, 520, z=0.6, keys=[{"t": 0, "x": 120, "y": 1200, "rot": -15}, {"t": d, "x": 940, "y": 900, "rot": 10, "ease": "suave"}])]
             + lineas_vel(560, 1050, 4, "#ffffff88"),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "BERLÍN", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.05, "whoosh", -16)])


@v.plano(60, "esa misma noche, en 1846: el observatorio bajo las estrellas y el año que corre")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("observatorio", 540, 1350, 800, z=0.5)] + (lambda f: f if isinstance(f, list) else [f])(fugaz(0.3, 900, 500, 500, 750)),
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 1800, 1846, max(0.6, d * 0.5), "", miles=False, tam=150, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "tic", -18)])


@v.plano(69, "Johann Galle apuntó el telescopio: Galle junto al telescopio, que gira hacia arriba")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), PZ("galle_pie", 300, SE + 20, 980, z=0.55),
                   PZ("telescopio", 700, SE + 20, 820, z=0.5, keys=[{"t": 0, "rot": 8}, {"t": min(1.0, d * 0.6), "rot": -4, "ease": "suave"}])],
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "GALLE", "#141414", "#ffffffe6", 120, y=560)], sfx=[(0.3, "roce", -18)])


@v.plano(74, "y allí estaba: en el círculo del ocular aparece un puntito azul")
def _(d):
    ocular = {"tipo": "forma", "forma": "elipse", "ancho": 820, "alto": 820, "relleno": "#ffffff", "op_relleno": 0, "grosor": 26, "borde": "#c8a040", "x": 540, "y": 1100, "z": 0.7}
    return P(NEGRO, [BG("bg_via_lactea"), ocular, OB("neptuno", 600, 1060, 90, z=0.5, keys=aparece(0.2, 0.3)), brillo(600, 1060, 120, CIAN, 0.6, 0.45, pulso=[0.1, 1.0]),
                     senala(600, 1060, 0.35, d - 0.05, 90, CIAN)],
             cam(1.0, 1.06, (540, 1100)), "corte", sfx=[(0.3, "ding", -14)])


@v.plano(77, "a menos de un grado: el punto azul junto a la cruz del cálculo")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), rotulo(0, d, "+", tam=220, color="#ff3d3d", capsula=None, x=520, y=1100, hud=False, z=0.5),
                     OB("neptuno", 600, 1060, 110, z=0.55), brillo(600, 1060, 120, CIAN, 0.5, 0.45)],
             cam(1.1, 1.2, (560, 1080)), "corte", hud=[cap(0.15, d - 0.05, "MENOS DE 1°", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(82, "Galileo ya lo había visto: su cara de anciano en el estudio")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), OB("galileo_cara", 540, 1250, 1000, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06, "ease": "suave"}])],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "GALILEO", "#141414", "#ffffffe6", 120, y=560)], sfx=[(0.2, "pop", -18)])


@v.plano(87, "dos siglos antes: el año baja de 1846 a 1612")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), OB("telescopio", 540, 1150, 700, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}])],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.05, d - 0.05, 1846, 1612, max(0.5, d * 0.6), "", miles=False, tam=150, color="#141414", capsula="#ff3df2e6", y=600)], sfx=[(0.05, "subida", -18)])


@v.plano(90, "y lo apuntó como una estrella: en su cuaderno, un punto entre estrellas dibujadas")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), OB("pergamino", 540, 1100, 900, z=0.5)]
             + [{"tipo": "forma", "forma": "elipse", "ancho": t, "alto": t, "relleno": "#3a2410", "op_relleno": 1, "grosor": 0, "borde": "#3a2410", "x": x, "y": y, "z": 0.55} for x, y, t in ((380, 980, 22), (660, 1060, 30), (480, 1220, 18), (720, 1250, 22))]
             + [senala(660, 1060, 0.3, d - 0.05, 80, ROJO)],
             cam(1.0, 1.08, (560, 1100)), "corte", hud=[cap(0.3, d - 0.05, "ESTRELLA", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.3, "trazo", -18)])


@v.plano(96, "en dos mil once: Neptuno corre por su órbita mientras los años pasan de 1846 a 2011")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), orbita(540, 1150, 460, 230), *sol(540, 1150, 90, z=0.4),
                     OB("neptuno", 540, 1150, 160, z=0.5, keys=en_orbita(540, 1150, 460, 230, -90, 200, d, 16)), estela(540, 1150, 460, 230, -90, 200, 0, d, LIMA)],
             cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[contador(0.05, d - 0.05, 1846, 2011, max(0.6, d * 0.8), "", miles=False, tam=150, color="#141414", capsula="#5dff8ae6", y=600)], sfx=[(0.05, "whoosh", -18)])


@v.plano(100, "Neptuno volvió al mismo punto de su órbita: llega a la marca de salida y la vuelta se cierra con ondas")
def _(d):
    t = min(1.2, d * 0.5)
    return P(NEGRO, [BG("bg_via_lactea"), orbita(540, 1150, 460, 230), *sol(540, 1150, 90, z=0.4), estela(540, 1150, 460, 230, -90, 270, 0, 0.01, LIMA),
                     OB("neptuno", 540, 1380, 160, z=0.5, keys=en_orbita(540, 1150, 460, 230, 200, 270, t, 6)), senala(540, 1380, t, d - 0.05, 110, ORO)]
             + ondas(540, 1380, t, d, 0.5, r1=200, color=ORO),
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(max(0.3, t), d - 0.05, "VUELTA COMPLETA", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(t, "ding", -14)])


@v.plano(110, "allí la luz del Sol tarda cuatro horas en llegar: un rayo sale del Sol y cruza hasta Neptuno")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), *sol(120, 1100, 150, z=0.4), OB("neptuno", 900, 1100, 260, z=0.5),
                     flecha([[260, 1100], [760, 1100]], 0.1, max(0.6, d * 0.8), ORO, 12, z=0.6)],
             cam(1.0, 1.03, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 4, max(0.6, d * 0.8), " HORAS", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "zap", -18)])


@v.plano(120, "el viento pasa de dos mil kilómetros por hora: Neptuno enorme con rachas que cruzan")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("neptuno", 540, 1150, 1100, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -12}])]
             + lineas_vel(540, 1000, 6, "#bfefffaa") + lineas_vel(540, 1300, 8, "#bfefffaa"),
             cam(1.0, 1.06, (540, 1150), temblor=3), "corte",
             hud=[contador(0.1, d - 0.05, 0, 2000, max(0.6, d * 0.7), " KM/H", tam=120, color="#141414", capsula="#2ff3ffe6", y=560)], sfx=[(0.1, "rumor", -16)])


@v.plano(130, "¿cuántos años tendrías tú en Neptuno? (bucle): Neptuno gira con su estela como al principio")
def _(d):
    ks = [{"t": 0, "x": 760, "y": 1000, "rot": 25}, {"t": d, "x": 300, "y": 1150, "rot": 0, "ease": "suave"}]
    return P(NEGRO, [BG("bg_via_lactea"), estela(540, 1150, 620, 300, 330, 200, 0.0, d, CIAN), OB("neptuno", 540, 1100, 820, z=0.5, keys=ks)],
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "¿Y TÚ?", "#141414", "#ff3df2e6", 130, y=560)], sfx=[(0.1, "whoosh", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(16, "micro: 165")(micro(NEGRO, lambda d: [BG("bg_via_lactea"), OB("neptuno", 540, 1100, 900)], "165", cap_f="#5dff8ae6", foco=(540, 1100)))
v.plano(127, "micro: rachas")(micro(NEGRO, lambda d: [BG("bg_via_lactea"), OB("neptuno", 540, 1150, 1300)] + lineas_vel(540, 1100, 9, "#bfefffaa"), "2.000 KM/H", cap_f="#2ff3ffe6", sfx="whoosh", foco=(540, 1100)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v)
v.construir("2026-12-02-tarde-02-neptuno-un-ano", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1212, "db": -13},
            claves=["Neptuno", "año", "descubrimos", "ciento", "sesenta", "cinco", "Sol", "mirando", "calculando", "Urano", "raro", "tirara",
                    "matemático", "Le", "Verrier", "carta", "Berlín", "noche", "ochocientos", "cuarenta", "seis", "Galle", "telescopio",
                    "grado", "Galileo", "siglos", "estrella", "once", "órbita", "luz", "cuatro", "horas", "viento", "kilómetros"],
            ep_extra={"sfx_bajo_voz": True})
