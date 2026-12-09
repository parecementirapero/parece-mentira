"""03 · Adivina quién ganó (la guerra de los emús, Australia, 1932) — método denso, estilo del vídeo largo.
EXPERIMENTO del lote: gancho de reto. Lote 2026-12-09-banco-e. Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209e as C  # noqa: E402
from comun_1209e import *  # noqa: E402,F401,F403
import ilus_1209e  # noqa: E402

SVG = ilus_1209e.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
CIELO = ["#2a6ab0", "#8a6420"]
TARDE = ["#2a2a5a", "#6a3a18"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
ST = C.SUELO["bg_trigal"]


def campo(tarde=False):
    return BG("bg_trigal_tarde" if tarde else "bg_trigal")


def emu_corre(x0, x1, suelo, alto, d, fps=7.0, z=0.5, ex=1, y_bote=10):
    """Emú corriendo de x0 a x1 (dos fotogramas de zancada alternados)."""
    w, h = C.dim("emu_a")
    y = suelo - alto / 2 + 25 / h * alto
    ks = [{"t": 0, "x": x0, "y": y, "ex": ex}, {"t": d, "x": x1, "y": y, "ex": ex, "ease": "lineal"}]
    return flip_duro(["emu_a", "emu_b"], d, fps, base=lambda n: IMG(n, ancho=alto * w / h, x=x0, y=y, z=z, keys=list(ks)))


def bandada(d, n=7, suelo=1250, alto=260, sem=1, dx=520, z=0.35, x0=None):
    import random
    r = random.Random(sem)
    out = []
    for i in range(n):
        xa = (x0 if x0 is not None else -200) + r.uniform(0, 1300)
        s = suelo + r.uniform(-60, 60)
        a = alto * (0.75 + 0.5 * (s - suelo + 60) / 120)
        out += emu_corre(xa, xa + dx * r.uniform(0.7, 1.2), s, a, d, fps=6 + r.uniform(0, 3), z=z + (s - suelo) / 1000)
    return out


def polvareda(x, y, n=20, sem=2):
    return polvo("#f2dcb0", n, (x - 260, y - 120, x + 260, y + 40), sem)


@v.plano(0, "gancho: un emú enorme cruza corriendo el trigal hacia nosotros, levantando polvo")
def _(d):
    return P(CIELO, [campo()] + emu_corre(360, 680, 1520, 1020, d, fps=7, z=0.55) + [polvareda(420, 1480, 30, 1)],
             cam(1.1, 1.0, (560, 1080), temblor=3), vineta=0.4, sfx=[(0.0, "whoosh", -14), (0.1, "golpe", -18), (0.35, "golpe", -20), (0.6, "golpe", -20)])


@v.plano(3, "Australia, 1932: el mapa de Australia con el oeste marcado y el año")
def _(d):
    return P(["#0e3a70", "#06204a"], [BG("bg_via_lactea"), OB("mapa_australia", 540, 1060, 940, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": 0}, {"t": d, "rot": 2}]),
                                      senala(330, 1060, 0.4, d - 0.05, 160, ROJO)],
             cam(1.0, 1.06, (540, 1060)), "corte",
             hud=[contador(0.1, d - 0.05, 1900, 1932, max(0.6, d * 0.5), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.05, "whoosh", -16), (0.4, "pop", -18)])


@v.plano(9, "unos veinte mil emús invaden los campos de trigo del oeste: muchos emús cruzan el trigal")
def _(d):
    return P(CIELO, [campo()] + bandada(d, 9, 1250, 230, 3, 380) + emu_corre(80, 520, 1500, 560, d, fps=7, z=0.6),
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 20000, max(0.6, d * 0.55), " EMÚS", tam=120, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.05, "golpe", -24), (0.3, "golpe", -24), (0.55, "golpe", -24), (0.2, "rumor", -20)])


@v.plano(22, "los granjeros, muchos antiguos soldados, piden ayuda: un granjero preocupado en su campo y los emús detrás")
def _(d):
    return P(CIELO, [BG("bg_granja")] + bandada(d, 5, 1230, 200, 5, 260) + [PZ("granjero", 560, 1560, 1150, z=0.6, keys=aparece(0.0, 0.3))],
             cam(1.0, 1.06, (560, 1000)), "corte", hud=[cap(0.3, d - 0.05, "PIDEN AYUDA", "#ffffff", "#ff3d3de6", 110, y=1150)], sfx=[(0.1, "whoosh", -18)])


@v.plano(31, "y el gobierno manda: un camión del ejército llega por el camino levantando polvo")
def _(d):
    return P(CIELO, [campo(), OB("camion", 540, 1300, 900, z=0.55, keys=[{"t": 0, "x": -300}, {"t": min(0.7, d * 0.6), "x": 540, "ease": "salida"}, {"t": d, "x": 580}]),
                     polvareda(300, 1400, 30, 4)],
             cam(1.0, 1.05, (540, 1200), temblor=2), "corte", hud=[cap(0.15, d - 0.05, "EJÉRCITO", "#141414", "#ffd23fe6", 110, y=560)],
             sfx=[(0.05, "rumor", -16), (0.5, "golpe", -20)])


@v.plano(35, "a un comandante: busto del comandante con su sombrero de ala")
def _(d):
    return P(CIELO, [campo(), OB("comandante", 540, 1150, 1000, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": 0}, {"t": d, "rot": 2}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.05, d - 0.05, "COMANDANTE", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.2, "ding", -18)])


@v.plano(38, "dos soldados y dos ametralladoras: dos soldados de pie y dos ametralladoras delante")
def _(d):
    return P(CIELO, [campo(), PZ("soldado_aus", 330, 1500, 1000, z=0.5, keys=aparece(0.0, 0.3)), PZ("soldado_aus", 750, 1500, 1000, z=0.5, keys=aparece(0.12, 0.3)),
                     OB("ametralladora", 330, 1480, 520, z=0.6, keys=aparece(0.3, 0.3)), OB("ametralladora", 750, 1480, 520, z=0.6, keys=aparece(0.42, 0.3))],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "2 + 2", "#141414", "#ffd23fe6", 140, y=560)],
             sfx=[(0.05, "pop", -20), (0.35, "golpe", -20)])


@v.plano(43, "empieza la guerra de los emús: al atardecer, los soldados a un lado y una fila de emús enfrente")
def _(d):
    return P(TARDE, [campo(True), PZ("soldado_aus", 170, 1500, 760, z=0.55), OB("ametralladora", 250, 1470, 380, z=0.6)]
             + [PZ("emu_pie", 520 + i * 150, 1330 + (i % 2) * 40, 420, z=0.45 + i * 0.01, keys=aparece(0.05 + i * 0.1, 0.3)) for i in range(4)],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "LA GUERRA DE LOS EMÚS", "#ffffff", "#c0392be6", 84, y=560)],
             sfx=[(0.1, "impacto", -16), (0.3, "pop", -22), (0.5, "pop", -22)], energia=0.8)


@v.plano(49, "¿qué podía salir mal?: el comandante, muy seguro, de cerca")
def _(d):
    return P(CIELO, [campo(), OB("comandante", 540, 1150, 1100, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}])],
             cam(1.0, 1.08, (540, 900)), "corte", hud=[cap(0.1, d - 0.05, "¿SALIR MAL?", "#141414", "#ff3df2e6", 110, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(53, "pues todo: los emús salen corriendo en todas direcciones")
def _(d):
    els = [campo()]
    for i, (x0, x1, s, a, ex) in enumerate(((540, 1100, 1400, 500, 1), (540, -60, 1300, 380, -1), (540, 900, 1200, 260, 1), (540, 160, 1180, 240, -1))):
        els += emu_corre(x0, x1, s, a, d, fps=8, z=0.5 + i * 0.01, ex=ex)
    return P(CIELO, els + [polvareda(540, 1380, 30, 6)], cam(1.05, 1.0, (540, 1150), temblor=3), "corte",
             hud=[cap(0.1, d - 0.05, "TODO", "#ffffff", "#ff3d3de6", 150, y=560)], sfx=[(0.05, "whoosh", -14), (0.2, "golpe", -18)])


@v.plano(55, "los emús se separaban en grupitos: tres grupos de emús se alejan unos de otros, con flechas")
def _(d):
    els = [campo()]
    for k, (gx, dx) in enumerate(((200, -260), (540, 0), (880, 260))):
        for j in range(3):
            els += emu_corre(gx + (j - 1) * 70, gx + (j - 1) * 70 + dx, 1250 + j * 50, 260, d, fps=7, z=0.45 + j * 0.01)
    els += [flecha([[420, 1040], [180, 960]], 0.1, 0.6, CIAN, 8, z=0.6), flecha([[660, 1040], [900, 960]], 0.1, 0.6, CIAN, 8, z=0.6)]
    return P(CIELO, els, cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "GRUPITOS", "#141414", "#2ff3ffe6", 120, y=560)],
             sfx=[(0.1, "whoosh", -20)])


@v.plano(61, "y corrían a casi cincuenta km/h: un emú pasa disparado con líneas de velocidad")
def _(d):
    return P(CIELO, [campo()] + emu_corre(150, 820, 1520, 1000, d, fps=10, z=0.55) + lineas_vel(320, 1000, 3, "#ffffffcc") + lineas_vel(260, 1250, 5, "#ffffffcc")
             + [polvareda(300, 1480, 30, 7)],
             cam(1.0, 1.04, (540, 1100), temblor=3), "corte",
             hud=[contador(0.1, d - 0.05, 0, 50, max(0.6, d * 0.55), " KM/H", contar_prefijo="≈", tam=130, color="#141414", capsula="#2ff3ffe6", y=560)],
             sfx=[(0.05, "whoosh", -12), (0.3, "golpe", -22)], energia=0.85)


@v.plano(69, "montaron una ametralladora en un camión: el camión da botes por el campo")
def _(d):
    ks = [{"t": 0, "x": 240, "rot": 0}]
    t = 0.0
    while t < d:
        ks += [{"t": round(t + 0.12, 3), "y": 1250, "rot": -2}, {"t": round(t + 0.25, 3), "y": 1290, "rot": 1}]
        t += 0.25
    ks += [{"t": d, "x": 700}]
    return P(CIELO, [campo(), OB("camion", 240, 1290, 880, z=0.55, keys=ks), polvareda(150, 1420, 30, 8)],
             cam(1.0, 1.05, (540, 1200), temblor=3), "corte", hud=[cap(0.2, d - 0.05, "EN UN CAMIÓN", "#141414", "#ffd23fe6", 110, y=560)],
             sfx=[(0.05, "rumor", -14), (0.3, "golpe", -20), (0.55, "golpe", -20)])


@v.plano(75, "pero no los alcanzaba: los emús corren delante y el camión se queda atrás")
def _(d):
    return P(CIELO, [campo(), OB("camion", 200, 1300, 640, z=0.5, keys=[{"t": 0, "x": 160}, {"t": d, "x": 260}]), polvareda(100, 1400, 20, 9)]
             + emu_corre(560, 1100, 1420, 420, d, fps=9, z=0.55) + emu_corre(700, 1200, 1340, 360, d, fps=8, z=0.54)
             + [flecha([[480, 1150], [700, 1150]], 0.2, 0.7, ROJO, 8, disc=[16, 12], z=0.6)],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "NO LOS ALCANZA", "#ffffff", "#ff3d3de6", 100, y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(79, "y una se atascó: la ametralladora suelta humo y no hace nada")
def _(d):
    t = max(0.3, d * 0.35)
    return P(CIELO, [campo(), OB("ametralladora", 540, 1150, 980, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.05, "op": 0}]),
                     OB("ametralladora_humo", 540, 1150, 980, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.05, "op": 1}] + tiembla(540, 1150, t, t + 0.3, 6))],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "ATASCADA", "#ffffff", "#ff3d3de6", 120, y=560)],
             sfx=[(t, "golpe", -16), (t + 0.1, "zap", -22)])


@v.plano(83, "a la semana, la prensa se reía de ellos: un periódico cae girando sobre el campo")
def _(d):
    return P(OSC, [BG("bg_estudio_1800"), OB("periodico", 540, 1060, 760, z=0.55, keys=[{"t": 0, "rot": -200, "escala": 0.2}, {"t": min(0.5, d * 0.4), "rot": -6, "escala": 1.0, "ease": "salida"}, {"t": d, "rot": -3}]),
                     OB("emu_cara", 860, 1350, 360, z=0.6, keys=aparece(0.5, 0.3))],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.3, d - 0.05, "LA PRENSA SE RÍE", "#141414", "#ffd23fe6", 100, y=560)],
             sfx=[(0.05, "whoosh", -16), (0.45, "golpe", -18)])


@v.plano(92, "y el ejército se retiró: el camión se va por el camino al atardecer")
def _(d):
    return P(TARDE, [campo(True), OB("camion", 700, 1300, 700, z=0.5, keys=[{"t": 0, "x": 700, "ex": -1, "escala": 1.0}, {"t": d, "x": 180, "ex": -1, "escala": 0.7, "ease": "entrada"}]),
                     polvareda(800, 1400, 20, 10)],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "RETIRADA", "#ffffff", "#c0392be6", 120, y=560)], sfx=[(0.1, "rumor", -18)], energia=0.4)


@v.plano(97, "volvieron, y tampoco: el camión vuelve a entrar y los emús se le escapan otra vez; se tacha la ametralladora")
def _(d):
    t = max(0.5, d * 0.45)
    return P(CIELO, [campo(), OB("camion", 300, 1320, 760, z=0.5, keys=[{"t": 0, "x": -360}, {"t": t, "x": 300, "ease": "salida"}, {"t": d, "x": 340}]),
                     polvareda(200, 1420, 25, 11)] + bandada(d, 5, 1260, 240, 12, 520, x0=300) + tacha(300, 1250, t, 150),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "Y TAMPOCO", "#ffffff", "#ff3d3de6", 120, y=560)],
             sfx=[(0.05, "rumor", -16), (t, "zap", -18)])


@v.plano(100, "según su propio informe: un informe de papel con su sello")
def _(d):
    return P(OSC, [BG("bg_estudio_1800"), OB("pergamino", 540, 1080, 760, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": -3}, {"t": d, "rot": 2}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "SU INFORME", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "trazo", -18)])


@v.plano(104, "gastaron unas diez balas por cada emú: diez cartuchos aparecen en fila junto a un emú")
def _(d):
    els = [campo(), PZ("emu_pie", 840, 1500, 640, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 2}])]
    for i in range(10):
        ti = 0.05 + i * min(0.09, d / 14)
        x = 110 + (i % 5) * 110
        y = 1000 + (i // 5) * 300
        els.append(OB("bala", x, y, 70, z=0.6, keys=aparece(ti, 0.25)))
    return P(CIELO, els, cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 10, max(0.5, d * 0.5), " BALAS / EMÚ", tam=100, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.05 + i * 0.18, "tic", -27) for i in range(5)])


@v.plano(111, "el comandante dijo que se enfrentaban a las ametralladoras: el comandante, sorprendido, de cerca")
def _(d):
    return P(CIELO, [campo(), OB("comandante_sorpresa", 540, 1150, 1100, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "escala": 1.0}, {"t": d, "escala": 1.04}])],
             cam(1.0, 1.06, (540, 950)), "corte", hud=[cap(0.15, d - 0.05, "EL COMANDANTE", "#141414", "#ffd23fe6", 104, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(120, "como si fueran tanques: detrás del emú aparece la silueta de un tanque")
def _(d):
    return P(TARDE, [campo(True), {**OB("tanque", 560, 1180, 980, z=0.4, keys=[{"t": 0, "op": 0, "escala": 0.8}, {"t": min(0.4, d * 0.4), "op": 0.75, "escala": 1.0, "ease": "salida"}])},
                     PZ("emu_pie", 560, 1500, 860, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}])],
             cam(1.0, 1.06, (560, 1150)), "corte", hud=[cap(0.25, d - 0.05, "COMO TANQUES", "#141414", "#ffd23fe6", 110, y=560)],
             sfx=[(0.2, "impacto", -16)])


@v.plano(124, "al final, los soldados se fueron: el soldado se da la vuelta y se hace pequeño en el atardecer")
def _(d):
    return P(TARDE, [campo(True), PZ("soldado_aus", 540, 1500, 900, z=0.5, keys=[{"t": 0, "escala": 1.0, "op": 1, "x": 540}, {"t": d, "escala": 0.55, "op": 0.6, "x": 380, "ease": "suave"}])],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "SE FUERON", "#ffffff", "#c0392be6", 120, y=560)], sfx=[(0.1, "whoosh", -20)], energia=0.4)


@v.plano(130, "los emús se quedaron: un emú tranquilo en el trigal al atardecer, junto a un trofeo")
def _(d):
    return P(TARDE, [campo(True), PZ("emu_pie", 520, 1520, 1000, z=0.5, keys=aparece(0.0, 0.35)),
                     OB("trofeo", 860, 1300, 300, z=0.55, keys=aparece(0.35, 0.35)), brillo(860, 1250, 200, "#ffd23f", 0.6, 0.54, pulso=[0.2, 0.8])],
             cam(1.0, 1.05, (600, 1150)), "corte", hud=[cap(0.3, d - 0.05, "GANAN LOS EMÚS", "#141414", "#5dff8ae6", 104, y=560)],
             sfx=[(0.35, "ding", -14), (0.4, "brillo", -18)], energia=0.9)


@v.plano(134, "¿tú por quién habrías apostado? (bucle): el emú enorme vuelve a cruzar corriendo el trigal")
def _(d):
    return P(CIELO, [campo()] + emu_corre(300, 620, 1520, 1020, d, fps=7, z=0.55) + [polvareda(360, 1480, 30, 13)],
             cam(1.0, 1.12, (560, 1080), temblor=2), "corte", hud=[cap(0.1, min(d - 0.05, 1.6), "¿TU APUESTA?", "#141414", "#ff3df2e6", 110, y=560)],
             sfx=[(0.1, "golpe", -20), (0.4, "golpe", -20)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1100), y=560, tam=130):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, tam, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(65, "micro: 50 km/h")(micro(CIELO, lambda d: [campo()] + emu_corre(300, 760, 1700, 1500, d, fps=12, z=0.55), "50 KM/H", cap_f="#2ff3ffe6", sfx="whoosh"))

v.plano(110, "micro: el emú de cerca, tan tranquilo")(micro(CIELO, lambda d: [campo(), OB("emu_cara", 560, 1140, 800, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}])],
                                                          None, sfx="pop", foco=(560, 1000)))
golpes(v, n=5, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-e-03-guerra-de-los-emus", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1221, "db": -13},
            claves=["ganó", "Australia", "treinta", "veinte", "emús", "trigo", "granjeros", "soldados", "ayuda", "comandante", "ametralladoras",
                    "guerra", "mal?", "todo", "grupitos", "cincuenta", "camión", "alcanzaba", "atascó", "prensa", "retiró", "tampoco", "informe",
                    "diez", "balas", "tanques", "fueron", "quedaron", "apostado?"],
            ep_extra={"sfx_bajo_voz": True})
