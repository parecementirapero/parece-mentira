"""02 · La nutria marina guarda su piedra favorita en un «bolsillo» de piel bajo la axila — método denso, estilo del vídeo largo.
Lote 2026-12-10-banco-a. Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210a as C  # noqa: E402
from comun_1210a import *  # noqa: E402,F401,F403
import ilus_1210a  # noqa: E402

SVG = ilus_1210a.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
MAR = ["#5aa0d8", "#0c3a6a"]
HONDO = ["#145a8a", "#062038"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
AGUA = C.SUELO["bg_mar_abierto"]   # línea del agua del fondo de mar abierto


_P = P


def P(fondo, els, *a, **k):
    """Como P, con ambiente: destellos del sol sobre el mar en la superficie y burbujas bajo el agua (densidad)."""
    if fondo is MAR:
        amb = [polvo("#ffffff", 26, (0, 880, 1080, 1500), 3, "estrellas"), brillo(880, 420, 260, "#fff4d0", 0.35, 0.07)]
    else:
        amb = [polvo("#dff6ff", 34, (0, 300, 1080, 1700), 5), brillo(540, 300, 380, "#bfe8ff", 0.3, 0.07)]
    return _P(fondo, list(els) + amb, *a, **k)


def flotando(x, ancho, d, fot=("a", "b"), fps=5.0, keys=None, z=0.5):
    """La nutria boca arriba en la línea del agua (fotogramas alternados en seco)."""
    alto = ancho * 620 / 1400
    y = AGUA - (400 - 310) / 620 * alto
    if keys == "mece":
        keys = mece(d, y, 6)
    return flip([f"nutria_espalda_{f}" for f in fot], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


def mece(d, y, amp=10):
    """Vaivén vertical suave alrededor de `y` (la ola)."""
    return flota(d, amp, y, 1.6)


@v.plano(0, "gancho: la nutria boca arriba golpea la almeja contra la piedra del pecho, en grande")
def _(d):
    els = [BG("bg_mar_abierto")] + flotando(600, 1100, d, fps=5.5, keys=arranque(600, AGUA - 71, d, "abajo", 200, 20))
    return P(MAR, els, cam(1.35, 1.2, (430, 780)), vineta=0.4, sfx=[(0.0, "whoosh", -14), (0.18, "golpe", -14), (0.36, "golpe", -16), (0.55, "golpe", -16), (0.2, "ola", -22)])


@v.plano(4, "y dentro guarda una piedra: la piedra entra en el pliegue de piel")
def _(d):
    t = max(0.45, d * 0.45)
    return P(MAR, [OB("nutria_bolsillo_vacio", 540, 960, 2000, z=0.3, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                   OB("nutria_bolsillo", 540, 960, 2000, z=0.31, keys=[{"t": 0, "op": 0}, {"t": t - 0.05, "op": 0}, {"t": t, "op": 1}, {"t": d, "escala": 1.04}]),
                   OB("piedra_nutria", 540, 1100, 520, z=0.5, keys=[{"t": 0, "x": 900, "y": 500, "rot": -30, "op": 1}, {"t": t, "x": 590, "y": 1290, "rot": 0, "op": 1, "ease": "entrada"}, {"t": t + 0.02, "op": 0}])],
             cam(1.0, 1.05, (560, 1150)), "corte", hud=[cap(t, d - 0.05, "UNA PIEDRA", "#141414", "#ffd23fe6", 110, y=560)],
             sfx=[(0.1, "whoosh", -16), (t, "golpe", -16)])


@v.plano(9, "es la nutria marina: la cabeza asoma del agua")
def _(d):
    return P(MAR, [BG("bg_mar_abierto"), OB("nutria_cabeza", 540, 1000, 700, z=0.5, keys=[{"t": 0, "y": 1250}, {"t": 0.4, "y": 1000, "ease": "elastico"}, {"t": d, "y": 990}])],
             cam(1.0, 1.05, (540, 950)), "corte", hud=[cap(0.3, d - 0.05, "NUTRIA MARINA", "#141414", "#2ff3ffe6", 100, y=560)], sfx=[(0.1, "agua", -16), (0.4, "pop", -18)])


@v.plano(13, "bajo cada axila tiene un pliegue de piel suelta: el brazo se levanta y se ve el pliegue")
def _(d):
    return P(MAR, [BG("bg_mar_abierto")] + flotando(600, 1100, d, ("a",), keys="mece") + [senala(365, 760, 0.4, d - 0.05, 90, CIAN)],
             cam(1.15, 1.25, (450, 760)), "corte", hud=[cap(0.15, d - 0.05, "BAJO LA AXILA", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.4, "ding", -18)])


@v.plano(18, "pliegue de piel suelta: el pliegue se estira como un bolsillo")
def _(d):
    return P(MAR, [OB("nutria_bolsillo_vacio", 540, 960, 2000, z=0.3, keys=[{"t": 0, "ey": 1.0}, {"t": min(0.6, d * 0.5), "ey": 1.06, "ease": "elastico"}, {"t": d, "ey": 1.0}]),
                   flecha([[260, 1290], [110, 1420]], 0.2, 0.6, CIAN, 8, z=0.6), flecha([[960, 1290], [1060, 1420]], 0.2, 0.6, CIAN, 8, z=0.6)],
             cam(1.0, 1.04, (560, 1200)), "corte", hud=[cap(0.15, d - 0.05, "PIEL SUELTA", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.2, "roce", -18)])


@v.plano(22, "ahí mete la comida del fondo del mar: la nutria baja buceando entre las algas")
def _(d):
    return P(HONDO, [BG("bg_kelp"), OB("nutria_nada", 540, 900, 900, z=0.5, keys=[{"t": 0, "x": 760, "y": 600, "rot": 30}, {"t": d, "x": 420, "y": 1300, "rot": 35, "ease": "suave"}]),
                     OB("almeja", 380, 1640, 160, z=0.45), OB("almeja", 700, 1680, 140, z=0.45)],
             cam(1.0, 1.05, (540, 1100)), "corte", sfx=[(0.05, "burbuja", -16), (0.4, "agua", -20)])


@v.plano(27, "del fondo del mar: la nutria recoge almejas y las mete bajo el brazo")
def _(d):
    els = [BG("bg_kelp"), OB("nutria_nada", 600, 1420, 760, z=0.5, keys=[{"t": 0, "rot": 10}, {"t": d, "rot": 0, "x": 640}])]
    for i, x in enumerate((300, 420)):
        ti = 0.1 + i * 0.25
        els.append(OB("almeja", x, 1660, 150, z=0.55, keys=[{"t": 0, "x": x, "y": 1660}, {"t": ti, "x": x, "y": 1660}, {"t": ti + 0.35, "x": 470, "y": 1480, "escala": 0.6, "op": 0.0, "ease": "entrada"}]))
    return P(HONDO, els, cam(1.0, 1.06, (520, 1450)), "corte", hud=[cap(0.2, d - 0.05, "COMIDA", "#141414", "#5dff8ae6", 110, y=600)],
             sfx=[(0.2, "burbuja", -18), (0.45, "pop", -20)])


@v.plano(30, "y su piedra favorita: la piedra gira con un brillo dorado")
def _(d):
    return P(HONDO, [BG("bg_kelp"), OB("piedra_nutria", 540, 1100, 620, z=0.5, keys=aparece(0.0, 0.4) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": 10}]),
                     brillo(540, 1080, 380, ORO, 0.5, 0.4, pulso=[0.2, 0.8])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "SU FAVORITA", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.2, "brillo", -16)])


@v.plano(34, "¿y para qué quiere una piedra?: la piedra sola en el fondo, con una pregunta")
def _(d):
    return P(HONDO, [BG("bg_rocas_marea"), PZ("piedra_nutria", 540, C.SUELO["bg_rocas_marea"], 330, z=0.5, keys=late(0.2, 2, 0.1, 0.4))],
             cam(1.0, 1.08, (540, 1300)), "corte", hud=[cap(0.1, d - 0.05, "¿PARA QUÉ?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(40, "sube: la nutria sube hacia la luz entre burbujas")
def _(d):
    return P(HONDO, [BG("bg_kelp"), OB("nutria_nada", 540, 1100, 900, z=0.5, keys=[{"t": 0, "y": 1500, "rot": -60}, {"t": d, "y": 500, "rot": -70, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "SUBE", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.05, "burbuja", -14)])


@v.plano(43, "se pone boca arriba: la nutria gira y queda flotando panza arriba")
def _(d):
    return P(MAR, [BG("bg_mar_abierto")] + flotando(600, 1100, d, ("c",), keys=[{"t": 0, "rot": 180, "escala": 0.7}, {"t": min(0.5, d * 0.5), "rot": 0, "escala": 1.0, "ease": "elastico"}]),
             cam(1.0, 1.05, (540, 880)), "corte", hud=[cap(0.15, d - 0.05, "BOCA ARRIBA", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "agua", -16), (0.3, "ola", -20)])


@v.plano(49, "y se deja la piedra sobre el pecho: la piedra cae en el pecho")
def _(d):
    return P(MAR, [BG("bg_mar_abierto")] + flotando(600, 1100, d, ("c",), keys="mece")
             + [OB("piedra_nutria", 420, 600, 160, z=0.6, keys=cae(0.05, 0.5, 300, 700) + [{"t": 0.5, "op": 1}, {"t": 0.55, "op": 0}]), senala(419, 735, 0.6, d - 0.05, 110, ORO)],
             cam(1.05, 1.15, (500, 780)), "corte", hud=[cap(0.4, d - 0.05, "EN EL PECHO", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.35, "golpe", -16)])


@v.plano(53, "como una mesa: la piedra brilla sobre el pecho, plana como una mesa")
def _(d):
    return P(MAR, [BG("bg_mar_abierto")] + flotando(600, 1100, d, ("c",), keys="mece") + [brillo(419, 735, 120, ORO, 0.6, 0.6, pulso=[0.2, 0.7])],
             cam(1.1, 1.2, (500, 780)), "corte", hud=[cap(0.15, d - 0.05, "UNA MESA", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(0.15, "ding", -18)])


@v.plano(56, "toma una almeja y la golpea contra la piedra: los fotogramas alternan y saltan chispas")
def _(d):
    return P(MAR, [BG("bg_mar_abierto")] + flotando(600, 1100, d, fps=6.0),
             cam(1.0, 1.08, (520, 760)), "corte", hud=[cap(0.3, d - 0.05, "¡CLAC!", "#141414", "#ffd23fe6", 130, y=560)],
             sfx=[(0.1, "golpe", -14), (0.27, "golpe", -16), (0.43, "golpe", -14), (0.6, "golpe", -16), (0.77, "golpe", -14)], energia=0.8)


def _una_y_otra(d):  # (sin usar: el golpeo sigue en el plano anterior)
    return P(MAR, [BG("bg_mar_abierto")] + flotando(600, 1700, d, fps=8.0),
             cam(1.0, 1.05, (380, 720), temblor=2), "corte", sfx=[(0.05, "golpe", -14), (0.18, "golpe", -16), (0.31, "golpe", -14), (0.44, "golpe", -16), (0.57, "golpe", -14)], energia=0.85)


@v.plano(69, "hasta romper la concha: la almeja entera salta en pedazos")
def _(d):
    t = max(0.35, d * 0.3)
    return P(HONDO, [BG("bg_oceano"), OB("almeja", 540, 1100, 600, z=0.5, keys=[{"t": 0, "op": 1}] + late(0.0, 1, 0.1, t) + [{"t": t, "op": 0}]),
                     OB("almeja_rota", 540, 1100, 680, z=0.5, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1, "escala": 0.8}, {"t": t + 0.3, "escala": 1.0, "ease": "elastico"}])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(t, d - 0.05, "¡CRAC!", "#ffffff", "#ff3d3de6", 130, y=600)], sfx=[(t, "impacto", -12)], energia=0.9)


@v.plano(73, "le hace falta comer mucho: caen almejas una tras otra junto a la nutria")
def _(d):
    els = [BG("bg_mar_abierto"), OB("nutria_cabeza", 330, 950, 520, z=0.5, keys=mece(d, 950, 8))]
    for i in range(5):
        ti = 0.05 + i * min(0.15, d / 8)
        els.append(OB("almeja", 680 + (i % 2) * 140, 1150 - i * 60, 220, z=0.55 + i * 0.01, keys=cae(ti, ti + 0.4, 500, 1150 - i * 60) + [{"t": 0, "op": 0}, {"t": ti, "op": 1}]))
    return P(MAR, els, cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "COME MUCHO", "#141414", "#5dff8ae6", 110, y=560)],
             sfx=[(0.2, "pop", -20), (0.35, "pop", -20), (0.5, "pop", -20)])


@v.plano(78, "cada día, casi un cuarto de lo que pesa: la báscula marca una cuarta parte")
def _(d):
    return P(MAR, [BG("bg_rocas_marea"), PZ("bascula", 540, C.SUELO["bg_rocas_marea"], 700, z=0.5, keys=aparece(0.0, 0.3)),
                   OB("almeja", 540, 930, 260, z=0.55, keys=cae(0.1, 0.5, 600, 930))],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.15, d - 0.05, 0, 25, max(0.6, d * 0.5), " %", tam=130, color="#141414", capsula="#ffd23fe6", y=600), contexto(0.3, d - 0.05, "DE SU PESO, CADA DÍA")],
             sfx=[(0.3, "golpe", -18), (0.5, "tic", -18)])


@v.plano(87, "no tiene grasa contra el frío: copos y termómetro alrededor de la nutria")
def _(d):
    return P(MAR, [BG("bg_mar_abierto"), OB("nutria_cabeza", 540, 1000, 560, z=0.5, keys=mece(d, 1000, 8)),
                   OB("copo_nieve", 230, 700, 180, z=0.55, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 60, "y": 760}]),
                   OB("copo_nieve", 860, 780, 140, z=0.55, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -60, "y": 840}]),
                   OB("termometro", 860, 1120, 220, z=0.55, keys=aparece(0.2, 0.3))],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "SIN GRASA", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.2, "brillo", -20)])


@v.plano(93, "solo pelo: el pelo al microscopio, con el aire atrapado")
def _(d):
    return P(HONDO, [OB("pelo_corte", 540, 960, 1960, z=0.4, keys=[{"t": 0, "escala": 1.1}, {"t": d, "escala": 1.0}])],
             cam(1.0, 1.05, (540, 1000)), "corte", sfx=[(0.1, "roce", -18)])


@v.plano(95, "hasta un millón de pelos: los pelos de cerca y el contador")
def _(d):
    return P(HONDO, [OB("pelo_corte", 540, 960, 2100, z=0.4, keys=[{"t": 0, "y": 1000}, {"t": d, "y": 930}])],
             cam(1.0, 1.06, (540, 1100)), "corte",
             hud=[contador(0.03, d - 0.02, 0, 1000000, max(0.7, d * 0.55), " PELOS", tam=96, color="#141414", capsula="#2ff3ffe6", y=600)],
             sfx=[(0.1, "subida", -20)])


@v.plano(101, "en cada pulgada cuadrada de piel: un cuadradito marcado sobre la piel")
def _(d):
    return P(HONDO, [OB("pelo_corte", 540, 960, 1960, z=0.4),
                     {"tipo": "forma", "forma": "rect", "ancho": 300, "alto": 300, "relleno": "#ffffff", "op_relleno": 0, "grosor": 8, "borde": LIMA, "x": 540, "y": 1150, "z": 0.6,
                      "keys": aparece(0.1, 0.3)}],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "1 PULGADA²", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.1, "trazo", -18)])


@v.plano(106, "y la piedra tiene otro premio: cae una medalla de oro sobre la piedra")
def _(d):
    s = C.SUELO["bg_rocas_marea"]
    return P(MAR, [BG("bg_rocas_marea"), PZ("piedra_nutria", 540, s, 420, z=0.5), OB("medalla_oro", 540, 1100, 260, z=0.55, keys=cae(0.1, 0.6, 600, 1150)),
                   brillo(540, 1150, 260, ORO, 0.5, 0.45, pulso=[0.2, 0.8])],
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.3, d - 0.05, "OTRO PREMIO", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.4, "ding", -16)])


@v.plano(112, "en dos mil veinticuatro, un estudio: investigadora con su cuaderno en la costa")
def _(d):
    s = C.SUELO["bg_rocas_marea"]
    return P(MAR, [BG("bg_rocas_marea"), PZ("investigadora", 380, s, 700, z=0.5, keys=[{"t": 0, "x": 340}, {"t": d, "x": 400}]),
                   OB("nutria_cabeza", 820, 1060, 300, z=0.45, keys=mece(d, 1060, 6))],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2024, max(0.5, d * 0.5), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.2, "trazo", -20)])


@v.plano(118, "siguió a ciento noventa y seis nutrias de California: muchas cabezas que se encienden")
def _(d):
    els = [BG("bg_mar_abierto")]
    for i in range(12):
        fila, col = divmod(i, 4)
        x, y = 170 + col * 250, 900 + fila * 230
        ti = 0.05 + i * min(0.06, d / 20)
        els.append(OB("nutria_cabeza", x, y, 200 - fila * 10, z=0.5 + fila * 0.01, keys=[{"t": 0, "op": 0, "y": y + 60}, {"t": ti, "op": 0, "y": y + 60}, {"t": ti + 0.2, "op": 1, "y": y, "ease": "elastico"}]))
    return P(MAR, els, cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 196, max(0.6, d * 0.5), " NUTRIAS", tam=110, color="#141414", capsula="#2ff3ffe6", y=600), contexto(0.4, d - 0.05, "CALIFORNIA")],
             sfx=[(0.1, "pop", -20), (0.3, "pop", -20), (0.5, "pop", -20)])


@v.plano(127, "las que más usaban piedras: la nutria golpea con su piedra")
def _(d):
    return P(MAR, [BG("bg_mar_abierto")] + flotando(600, 1100, d, fps=5.0),
             cam(1.0, 1.06, (540, 780)), "corte", hud=[cap(0.2, d - 0.05, "+ PIEDRAS", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "golpe", -16), (0.3, "golpe", -18)])


@v.plano(132, "se rompían menos los dientes: un diente sano que brilla y una grieta tachada")
def _(d):
    return P(HONDO, [BG("bg_oceano"), OB("diente", 540, 1100, 460, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": 0}, {"t": d, "rot": 4}]),
                     brillo(540, 1100, 320, LIMA, 0.45, 0.4, pulso=[0.2, 0.8])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "DIENTES SANOS", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.15, "brillo", -16), (0.45, "zap", -18)])


@v.plano(137, "¿tú también tienes un objeto favorito? (bucle): la nutria boca arriba, golpeando otra vez")
def _(d):
    return P(MAR, [BG("bg_mar_abierto")] + flotando(600, 1100, d, fps=5.5),
             cam(1.2, 1.35, (430, 780)), "corte", hud=[cap(0.2, d - 0.05, "¿Y TÚ?", "#141414", "#ff3df2e6", 130, y=560)], sfx=[(0.2, "golpe", -16), (0.4, "golpe", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(117, "micro: una nutria de cerca, mirando")(micro(MAR, lambda d: [BG("bg_mar_abierto"), OB("nutria_cabeza", 540, 1000, 800, z=0.5, keys=mece(d, 1000, 6))], None, sfx="tic", foco=(540, 950)))
v.plano(39, "micro: la piedra, de cerca")(micro(HONDO, lambda d: [BG("bg_rocas_marea"), PZ("piedra_nutria", 540, C.SUELO["bg_rocas_marea"], 420, z=0.5)], None, sfx="tic", foco=(540, 1300)))

golpes(v, n=7, deja=1.0, maximo=0.7)
partir(v, n=1)
v.construir("2026-12-10-banco-a-02-nutria-bolsillo", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1211, "db": -13},
            claves=["bolsillo", "secreto", "piedra", "nutria", "marina", "axila", "pliegue", "piel", "comida", "favorita", "arriba", "pecho", "mesa",
                    "almeja", "golpea", "concha", "comer", "cuarto", "grasa", "frío", "pelo", "millón", "pelos", "premio", "veinticuatro",
                    "noventa", "California", "dientes", "objeto"],
            ep_extra={"sfx_bajo_voz": True})
