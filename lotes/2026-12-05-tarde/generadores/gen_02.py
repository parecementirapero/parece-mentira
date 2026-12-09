"""02 · Este cuervo te recuerda (y te guarda rencor) — método denso, estilo del vídeo largo. Lote 2026-12-05-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]   (sin voz: tiempos provisionales a 2,85 palabras/s)
Las máscaras son dibujo propio (sin parecido con nadie) y el biólogo es una figura genérica, no un retrato."""
import math, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1205t as C  # noqa: E402
from comun_1205t import *  # noqa: E402,F401,F403
import ilus_1205t  # noqa: E402

SVG = ilus_1205t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
GRIS = ["#7a8a9c", "#1e3a1a"]
BAR = ["#6aa8e0", "#242428"]
NEGRO = ["#0a0c14", "#1a1c26"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SG = SUELO["bg_campus_gris"]
SB = SUELO["bg_barrio"]


def campus(*els):
    return [BG("bg_campus_gris"), BANDA(), *els]


def barrio(*els):
    return [BG("bg_barrio"), *els]


def vuela(x, y, ancho, d, keys=None, z=0.6, fps=7.0, espejo=False):
    """Cuervo en vuelo: alas que suben y bajan (dos fotogramas) y la trayectoria de `keys`."""
    k = list(keys or [])
    if espejo:
        k = [{"t": 0, "ex": -1}] + k
    return flip(["cuervo_vuela_a", "cuervo_vuela_b"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(k)))


def bandada(d, n, cx, cy, radio=330, sem=1, ancho=170, z=0.6, vel=1.0):
    """Cuervos que dan vueltas en picado alrededor de (cx, cy): persiguen a alguien."""
    r = random.Random(sem)
    els = []
    for i in range(n):
        a0 = r.uniform(0, 6.28)
        ks = []
        for j in range(9):
            t = d * j / 8
            a = a0 + vel * t * 2.4 * (1 if i % 2 else -1)
            ks.append({"t": round(t, 3), "x": cx + radio * math.cos(a), "y": cy + radio * 0.55 * math.sin(a) - 80 * math.sin(t * 5 + i), "ease": "lineal"})
        els += vuela(cx, cy, ancho * r.uniform(0.8, 1.15), d, ks, z=z + i * 0.002, fps=8 + i, espejo=(i % 2 == 0))
    return els


def picado(d, x=540, y=1100, ancho=1000, keys=None, z=0.5):
    return flip(["cuervo_picado_a", "cuervo_picado_b"], d, 8, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


@v.plano(0, "gancho: un cuervo enorme se lanza en picado hacia la cámara, graznando")
def _(d):
    return P(GRIS, campus(*picado(d, 540, 1050, 1000, keys=arranque(540, 1050, d, "arriba", 300, 40) + [{"t": 0, "escala": 0.6}, {"t": d, "escala": 1.25, "ease": "entrada"}])),
             cam(1.1, 1.0, (540, 1050)), vineta=0.4, sfx=[(0.0, "whoosh", -12), (0.4, "zap", -18)])


@v.plano(4, "y puede guardarte rencor: el cuervo, posado en una farola, te mira fijo")
def _(d):
    return P(BAR, barrio(OB("farola", 760, 1000, 300, z=0.45), OB("cuervo_posado", 700, 820, 300, z=0.5, keys=[{"t": 0, "ex": -1}, {"t": 0.5, "ex": -1}]),
                         OB("cuervo_ladea", 700, 820, 300, z=0.51, keys=[{"t": 0, "op": 0, "ex": -1}, {"t": 0.6, "op": 0}, {"t": 0.62, "op": 1}])),
             cam(1.3, 1.45, (650, 850)), "corte", hud=[cap(0.3, d - 0.05, "RENCOR", "#ffffff", "#ff3d3de6", 130, y=600)], sfx=[(0.6, "tic", -18)])


@v.plano(10, "en dos mil seis, en la Universidad de Washington, en Seattle: el campus gris y cuervos que lo cruzan")
def _(d):
    return P(GRIS, campus(*vuela(0, 700, 260, d, [{"t": 0, "x": -150, "y": 820}, {"t": d, "x": 1180, "y": 640, "ease": "lineal"}]),
                          *vuela(0, 800, 180, d, [{"t": 0, "x": -500, "y": 960}, {"t": d, "x": 800, "y": 800, "ease": "lineal"}], fps=9),
                          OB("cuervo_posado", 830, 1330, 420, z=0.6, keys=[{"t": 0, "ex": -1}] + late(0.6, 1, 0.05))),
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 1990, 2006, max(0.6, d * 0.3), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=650),
                  contexto(0.6, d - 0.05, "SEATTLE")], sfx=[(0.1, "pop", -18)])


@v.plano(21, "el biólogo hizo una prueba: un biólogo con prismáticos en el camino del campus")
def _(d):
    return P(GRIS, campus(PZ("biologo", 540, SG, 760, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                          *vuela(0, 700, 120, d, [{"t": 0, "x": 1150, "y": 700}, {"t": d, "x": -100, "y": 640, "ease": "lineal"}], espejo=True)),
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "BIÓLOGO", "#141414", "#ffffffe6", 120, y=600)], sfx=[(0.2, "pop", -18)])


@v.plano(28, "unos investigadores se pusieron una máscara de cavernícola: la máscara aparece enorme y gira")
def _(d):
    return P(NEGRO, [BG("bg_campus_gris"), BANDA(), OB("mascara_cav", 540, 1100, 640, z=0.5, keys=aparece(0.05, 0.45) + [{"t": 0.5, "rot": -8}, {"t": d, "rot": 6, "ease": "suave"}]),
                     brillo(540, 1100, 380, "#ffb060", 0.4, 0.45)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "CAVERNÍCOLA", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.05, "golpe", -14)])


@v.plano(36, "y atraparon cuervos: el investigador enmascarado levanta la red y un cuervo cae dentro")
def _(d):
    t = min(0.6, d * 0.5)
    return P(GRIS, campus(PZ("inv_red", 470, SG + 40, 1050, z=0.5, keys=[{"t": 0, "rot": 2}, {"t": t, "rot": -3, "ease": "anticipa"}]),
                          *vuela(700, 700, 200, d, [{"t": 0, "x": 1100, "y": 560}, {"t": t, "x": 720, "y": 720, "ease": "entrada"}, {"t": d, "x": 710, "y": 735}], espejo=True)),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "ATRAPADO", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(t, "golpe", -16)])


@v.plano(39, "para ponerles una anilla en la pata: primer plano de la pata, la anilla se cierra")
def _(d):
    t = min(0.5, d * 0.35)
    return P(NEGRO, [BG("bg_campus_gris"), OB("pata_sin_anilla", 540, 1100, 680, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t + 0.1, "op": 1}, {"t": t + 0.12, "op": 0}]),
                     OB("anilla_pata", 540, 1100, 680, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.1, "op": 1}]),
                     brillo(540, 1012, 120, "#ff9a40", 0.7, 0.55, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.15, "op": 1}, {"t": d, "op": 0.4}])],
             cam(1.0, 1.08, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "ANILLA", "#141414", "#ff9a40e6", 130, y=560)], sfx=[(t, "tic", -12), (t + 0.05, "ding", -20)])


@v.plano(46, "luego los soltaron sin hacerles daño: el cuervo sale volando de las manos hacia el cielo")
def _(d):
    return P(GRIS, campus(PZ("paseo_cav_1", 380, SG, 760, z=0.45),
                          *vuela(500, 1000, 220, d, [{"t": 0, "x": 470, "y": 1080, "escala": 0.8}, {"t": d, "x": 1000, "y": 560, "escala": 1.1, "ease": "salida"}], fps=9)),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "SIN DAÑO", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "whoosh", -16)])


@v.plano(52, "¿qué pasó?: un cuervo posado ladea la cabeza")
def _(d):
    return P(GRIS, campus(OB("cuervo_posado", 540, 1150, 720, z=0.5, keys=[{"t": 0, "op": 1}, {"t": 0.3, "op": 1}, {"t": 0.32, "op": 0}]),
                          OB("cuervo_ladea", 540, 1150, 720, z=0.51, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 0}, {"t": 0.32, "op": 1}])),
             cam(1.0, 1.06, (560, 1050)), "corte", hud=[cap(0.05, d - 0.03, "¿Y?", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.3, "tic", -18)])


@v.plano(54, "cada vez que alguien paseaba con esa máscara: una persona enmascarada avanza por el camino")
def _(d):
    return P(GRIS, campus(PZ("paseo_cav_2", 540, SG, 700, z=0.5, keys=[{"t": 0, "escala": 0.85}, {"t": d, "escala": 1.0, "ease": "lineal"}]),
                          OB("cuervo_posado", 900, 760, 170, z=0.45, keys=[{"t": 0, "ex": -1}])),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "ESA MÁSCARA", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.2, "pop", -18)])


@v.plano(62, "los cuervos lo perseguían a graznidos: cuervos en picado dan vueltas alrededor de la persona enmascarada")
def _(d):
    return P(GRIS, campus(PZ("paseo_cav_2", 540, SG, 780, z=0.5, keys=tiembla(540, SG - 390 + 25 / 960 * 780, 0.1, d, 4, 0.12)),
                          *bandada(d, 5, 540, 900, 360, sem=3), *ondas(540, 800, 0.1, d, 0.5, r1=380, color=ROJO, grosor=6)),
             cam(1.0, 1.05, (540, 1000), temblor=3), "corte", hud=[cap(0.15, d - 0.05, "¡GRAZNIDOS!", "#ffffff", "#ff3d3de6", 120, y=560)],
             sfx=[(0.05, "zap", -16), (0.5, "zap", -18), (1.0, "zap", -18)], energia=0.85)


@v.plano(68, "con otra máscara: la misma persona con una máscara lisa distinta")
def _(d):
    return P(GRIS, campus(PZ("paseo_neutra", 540, SG, 780, z=0.5, keys=aparece(0.0, 0.3)),
                          OB("cuervo_posado", 860, 760, 180, z=0.45, keys=[{"t": 0, "ex": -1}])),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "OTRA", "#141414", "#ffffffe6", 110, y=600)], sfx=[(0.05, "pop", -18)])


@v.plano(71, "nada: los cuervos siguen tranquilos en la rama")
def _(d):
    return P(GRIS, campus(PZ("paseo_neutra", 540, SG, 780, z=0.5), OB("cuervo_posado", 860, 760, 180, z=0.45, keys=[{"t": 0, "ex": -1}]),
                          OB("cuervo_posado", 200, 820, 160, z=0.45)),
             cam(1.25, 1.3, (700, 900)), "corte", hud=[cap(0.05, d - 0.05, "NADA", "#141414", "#5dff8ae6", 130, y=600)], sfx=[(0.05, "tic", -18)])


@v.plano(72, "daba igual quién la llevara: tres personas distintas con la máscara de cavernícola aparecen una tras otra")
def _(d):
    return P(GRIS, campus(PZ("paseo_cav_1", 230, SG, 620, z=0.5, keys=aparece(0.05, 0.35)), PZ("paseo_cav_3", 540, SG + 8, 640, z=0.51, keys=aparece(0.3, 0.35)),
                          PZ("paseo_cav_4", 850, SG, 620, z=0.5, keys=aparece(0.55, 0.35))),
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "DA IGUAL QUIÉN", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.05, "pop", -18), (0.3, "pop", -18), (0.55, "pop", -18)])


@v.plano(78, "o cómo fuera vestido: se marcan las ropas distintas y un cuervo grazna a los tres")
def _(d):
    return P(GRIS, campus(PZ("paseo_cav_1", 230, SG, 620, z=0.5), PZ("paseo_cav_3", 540, SG + 8, 640, z=0.51), PZ("paseo_cav_4", 850, SG, 620, z=0.5),
                          senala(230, 1100, 0.1, d - 0.05, 90, CIAN), senala(540, 1100, 0.25, d - 0.05, 90, MAG), senala(850, 1100, 0.4, d - 0.05, 90, LIMA),
                          *bandada(d, 3, 540, 760, 380, sem=7, ancho=130)),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "LA ROPA, IGUAL", "#141414", "#ffffffe6", 100, y=600)], sfx=[(0.1, "pop", -20), (0.4, "zap", -18)])


@v.plano(81, "¿y lo más raro?: el cuervo ladea la cabeza, muy cerca")
def _(d):
    return P(NEGRO, [BG("bg_campus_gris"), BANDA(), OB("cuervo_ladea", 540, 1100, 1000, z=0.5, keys=[{"t": 0, "rot": -6}, {"t": d, "rot": 6, "ease": "suave"}])],
             cam(1.2, 1.3, (640, 900)), "corte", hud=[cap(0.05, d - 0.05, "¿LO MÁS RARO?", "#141414", "#ff3df2e6", 110, y=600)], sfx=[(0.1, "subida", -18)])


@v.plano(85, "cuervos que nunca habían sido atrapados: en el cable, varios cuervos sin anilla")
def _(d):
    els = barrio()
    for i, x in enumerate((240, 420, 600, 780)):
        els.append(OB("cuervo_posado", x, 470 + (x - 540) ** 2 / 9000, 170, z=0.5, keys=aparece(0.05 + i * 0.12, 0.3) + ([{"t": 0, "ex": -1}] if i % 2 else [])))
    return P(BAR, els, cam(1.35, 1.45, (540, 600)), "corte", hud=[cap(0.3, d - 0.05, "SIN ANILLA", "#141414", "#ffffffe6", 110, y=880)], sfx=[(0.05, "pop", -20)])


@v.plano(91, "y hasta crías nacidas después: un nido con dos crías que abren el pico")
def _(d):
    return P(BAR, barrio(OB("cria_nido", 540, 1100, 900, z=0.5, keys=aparece(0.0, 0.3) + late(0.5, 2, 0.05))),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "CRÍAS", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "pop", -18), (0.5, "tic", -18)])


@v.plano(96, "también empezaron a gritarle: las crías chillan hacia la persona enmascarada que pasa abajo")
def _(d):
    return P(BAR, barrio(PZ("paseo_cav_1", 300, SB, 520, z=0.45, keys=[{"t": 0, "x": 200}, {"t": d, "x": 420, "ease": "lineal"}]),
                         OB("cria_nido", 740, 930, 520, z=0.5, keys=late(0.1, 3, 0.06, 0.35)),
                         *ondas(700, 900, 0.1, d, 0.45, r1=300, color=ROJO, grosor=6)),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "¡LE GRITAN!", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.1, "zap", -18), (0.6, "zap", -20)])


@v.plano(100, "lo aprendieron unos de otros: un cuervo grazna, una flecha va al otro y el otro grazna también")
def _(d):
    t = min(0.8, d * 0.45)
    return P(GRIS, campus(OB("cuervo_grazna", 310, 1100, 400, z=0.5, keys=late(0.1, 1, 0.06)),
                          OB("cuervo_posado", 770, 1100, 400, z=0.5, keys=[{"t": 0, "ex": -1, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.02, "op": 0}]),
                          OB("cuervo_grazna", 770, 1100, 400, z=0.51, keys=[{"t": 0, "ex": -1, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.02, "op": 1}]),
                          flecha([[450, 960], [540, 900], [630, 960]], 0.15, t, ORO, 10, z=0.6)),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "LO APRENDEN", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "zap", -18), (t, "zap", -18)])


@v.plano(105, "casi siete años después seguían haciéndolo: los años corren y el cuervo sigue graznando")
def _(d):
    return P(BAR, barrio(OB("calendario_taco", 280, 1050, 340, z=0.5, keys=late(0.2, 4, 0.05, 0.25)),
                         OB("cuervo_grazna", 760, 1150, 440, z=0.5, keys=[{"t": 0, "ex": -1}] + late(0.6, 2, 0.06))),
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 7, max(0.6, d * 0.5), " AÑOS", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600, contar_prefijo="≈")],
             sfx=[(0.1, "tictac", -22, {"dur": 1.0})])


@v.plano(111, "y los que se unían a la bronca eran el doble: una fila de cuervos y debajo otra que la dobla")
def _(d):
    els = barrio()
    for fila, n in ((0, 3), (1, 6)):
        for i in range(n):
            x = 540 + (i - (n - 1) / 2) * 150
            y = 820 + fila * 300
            ti = 0.05 + fila * 0.5 + i * 0.06
            els.append(OB("cuervo_grazna" if (i + fila) % 2 else "cuervo_posado", x, y, 175, z=0.5 + fila * 0.01, keys=aparece(ti, 0.3) + ([{"t": 0, "ex": -1}] if i % 2 else [])))
    return P(BAR, els, cam(1.12, 1.18, (540, 980)), "corte",
             hud=[rotulo(0.1, d - 0.05, "3", tam=90, color="#141414", capsula="#ffffffe6", x=140, y=760), rotulo(0.55, d - 0.05, "×2", tam=110, color="#141414", capsula="#ffd23fe6", x=540, y=600)],
             sfx=[(0.05, "pop", -20), (0.55, "golpe", -16)])


@v.plano(122, "con la máscara del revés: la persona lleva la máscara boca abajo")
def _(d):
    return P(GRIS, campus(PZ("paseo_reves", 540, SG, 800, z=0.5, keys=aparece(0.0, 0.3)),
                          OB("cuervo_posado", 880, 760, 180, z=0.45, keys=[{"t": 0, "ex": -1}])),
             cam(1.0, 1.1, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "DEL REVÉS", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.05, "pop", -18)])


@v.plano(127, "giraban la cabeza para reconocerla: el cuervo tuerce la cabeza delante de la máscara boca abajo")
def _(d):
    return P(GRIS, campus(OB("mascara_cav", 300, 1050, 340, z=0.5, keys=[{"t": 0, "rot": 180}]),
                          OB("cuervo_posado", 780, 1150, 480, z=0.5, keys=[{"t": 0, "ex": -1, "op": 1}, {"t": 0.4, "op": 1}, {"t": 0.42, "op": 0}]),
                          OB("cuervo_ladea", 780, 1150, 480, z=0.51, keys=[{"t": 0, "ex": -1, "op": 0}, {"t": 0.4, "op": 0}, {"t": 0.42, "op": 1, "rot": 0}, {"t": d, "rot": -25, "ease": "suave"}]),
                          flecha([[640, 820], [560, 760], [500, 860]], 0.4, 0.9, CIAN, 8, z=0.6)),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "GIRA LA CABEZA", "#141414", "#2ff3ffe6", 100, y=600)], sfx=[(0.4, "roce", -16)])


@v.plano(132, "así que cuidado con los cuervos de tu barrio: la calle, con cuervos en los cables y uno en la farola")
def _(d):
    els = barrio(OB("farola", 900, 1000, 300, z=0.45), OB("cuervo_posado", 860, 330 + 470, 220, z=0.5, keys=[{"t": 0, "ex": -1}]))
    for i, x in enumerate((260, 400, 560)):
        els.append(OB("cuervo_posado", x, 480 + (x - 540) ** 2 / 9000, 150, z=0.5, keys=([{"t": 0, "ex": -1}] if i % 2 else [])))
    els += vuela(0, 650, 140, d, [{"t": 0, "x": -100, "y": 700}, {"t": d, "x": 700, "y": 520, "ease": "lineal"}])
    return P(BAR, els, cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "TU BARRIO", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(141, "¿alguna vez te ha seguido uno? (bucle): el cuervo vuelve a lanzarse en picado hacia la cámara en tu calle")
def _(d):
    return P(BAR, barrio(*picado(d, 540, 1000, 900, keys=[{"t": 0, "escala": 0.35, "y": 800}, {"t": d, "escala": 1.0, "y": 1050, "ease": "entrada"}])),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "¿TE HA SEGUIDO?", "#ffffff", "#ff3d3de6", 100, y=560)], sfx=[(0.1, "whoosh", -14)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(8, "micro: durante años")(micro(BAR, lambda d: barrio(OB("calendario_taco", 540, 1100, 520, z=0.5, keys=late(0.0, 1, 0.06))), "AÑOS", sfx="tic", foco=(540, 1100)))
v.plano(67, "micro: graznido")(micro(GRIS, lambda d: campus(OB("cuervo_grazna", 540, 1100, 900, z=0.5, keys=late(0.0, 1, 0.05))), None, sfx="zap", foco=(700, 900)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v)
v.construir("2026-12-05-tarde-02-cuervo-recuerda-tu-cara", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1352, "db": -13},
            claves=["cuervo", "recuerda", "rencor", "años", "seis", "Seattle", "biólogo", "prueba", "máscara", "cavernícola", "atraparon", "anilla",
                    "pata", "daño", "perseguían", "graznidos", "otra", "nada", "igual", "raro", "nunca", "crías", "gritarle", "aprendieron",
                    "siete", "doble", "revés", "cabeza", "barrio", "seguido"],
            ep_extra={"sfx_bajo_voz": True})
