"""02 · Veinte mil billones de hormigas (PNAS 2022) — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-f.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import math, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210f as C  # noqa: E402
from comun_1210f import *  # noqa: E402,F401,F403
import ilus_1210f  # noqa: E402

SVG = ilus_1210f.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
VERDE = ["#a8d0a0", "#3a5a2a"]
TIERRA = ["#6a4a2e", "#2a1a0e"]
LAB = ["#dfe8ee", "#8a98a4"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
CIFRA = "20.000.000.000.000.000"
SM = C.SUELO["bg_suelo_macro"]


def anda(x, y, ancho, d, x1=None, col="", z=0.5, fps=9.0, espejo=False, rot=0, y1=None):
    """Hormiga de perfil que anda (patas alternas) de x a x1."""
    nm = [f"hormiga{col}_a", f"hormiga{col}_b"]
    x1 = x if x1 is None else x1
    y1 = y if y1 is None else y1
    ks = [{"t": 0, "x": x, "y": y, "rot": rot}, {"t": d, "x": x1, "y": y1, "rot": rot, "ease": "lineal"}]
    if espejo:
        ks = [{**k, "ex": -1} for k in ks]
    return flip(nm, d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=[dict(k) for k in ks]))


def enjambre(n, d, area=(40, 500, 1040, 1700), sem=1, ancho=(60, 110), cols=("", "", "_negra"), z=0.5, op=1.0):
    """Muchas hormigas vistas desde arriba que se mueven cada una hacia su lado."""
    r = random.Random(sem)
    els = []
    for i in range(n):
        x, y = r.uniform(area[0], area[2]), r.uniform(area[1], area[3])
        a = r.uniform(0, 360)
        dist = r.uniform(60, 180) * d
        dx, dy = dist * math.sin(math.radians(a)), -dist * math.cos(math.radians(a))
        els.append(OB(f"hormiga_arriba{r.choice(cols)}", x, y, r.uniform(*ancho), z=z + i * 0.0005,
                      keys=[{"t": 0, "x": x, "y": y, "rot": a, "op": op}, {"t": d, "x": x + dx, "y": y + dy, "rot": a, "ease": "lineal"}]))
    return els


def balanza(d, angs, x=540, suelo=1380, alto=640, izq=(), der=(), z=0.5):
    """Balanza de platillos (copiada de 2026-12-09-banco-c/gen_01). angs = [(t, grados)]: + = baja el platillo de la derecha."""
    s = alto / 820
    top = suelo - alto + 20 * s
    py = top + 50 * s
    els = [PZ("balanza_base", x, suelo, alto, z=z, pie=20)]
    els.append(OB("balanza_brazo", x, py, 900 * s, z=z + 0.02, keys=[{"t": t, "rot": a, "ease": "suave"} for t, a in angs]))
    for lado, cosas in ((-1, izq), (1, der)):
        pk = []
        for t, a in angs:
            ex = x + lado * 410 * s * math.cos(math.radians(a))
            ey = py + lado * 410 * s * math.sin(math.radians(a))
            pk.append({"t": t, "x": ex, "y": ey + 216 * s, "ease": "suave"})
        els.append(OB("balanza_plato", pk[0]["x"], pk[0]["y"], 420 * s, z=z + 0.01, keys=pk))
        for j, (nm, an, dy) in enumerate(cosas):
            kk = [{**k, "y": k["y"] + 150 * s - dy, "x": k["x"] + (j - (len(cosas) - 1) / 2) * an * 0.45} for k in pk]
            els.append(OB(nm, kk[0]["x"], kk[0]["y"], an, z=z + 0.005 + j * 0.001, keys=kk))
    return els


def suelo_macro():
    return BG("bg_suelo_macro")


@v.plano(0, "gancho: una hormiga enorme avanza hacia nosotros a ras de suelo y detrás llega un río de hormigas")
def _(d):
    return P(VERDE, [suelo_macro()] + enjambre(30, d, (0, 1250, 1080, 1700), 2, (50, 90), op=0.95)
             + flip(["hormiga_a", "hormiga_b"], d, 10, base=lambda n: OB(n, 540, 1180, 1000, z=0.6,
                    keys=arranque(540, 1180, d, "derecha", 300, 60)))
             + [brillo(600, 900, 360, "#fff4c8", 0.35, 0.2)],
             cam(1.1, 1.0, (540, 1150)), vineta=0.4, sfx=[(0.0, "whoosh", -14), (0.2, "golpe", -14), (0.1, "rumor", -22)])


@v.plano(5, "esa es la cuenta: la pantalla se llena de hormigas que vienen de todas partes")
def _(d):
    return P(TIERRA, [suelo_macro()] + enjambre(70, d, (0, 400, 1080, 1800), 4, (50, 95), cols=("", "_negra", "_amarilla")),
             cam(1.0, 1.06, (540, 1100)), "corte", sfx=[(0.1, "rumor", -18)], energia=0.7)


@v.plano(9, "un veinte seguido de quince ceros: la cifra entera sobre el hormiguero")
def _(d):
    return P(TIERRA, [suelo_macro()] + enjambre(40, d, (0, 1000, 1080, 1800), 6, (50, 85), op=0.9),
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[cap(0.05, d - 0.05, CIFRA, "#141414", "#ffd23fe6", 64, y=640), cap(0.5, d - 0.05, "15 CEROS", "#ffffff", "#c0392be6", 80, y=820)],
             sfx=[(0.05, "pop", -16), (0.5, "ding", -18)])


@v.plano(15, "lo calcularon en 2022: una científica en el laboratorio mira hormigas al microscopio")
def _(d):
    s = C.SUELO["bg_lab"]
    return P(LAB, [BG("bg_lab"), PZ("cientifica", 360, s, 760, z=0.5, keys=[{"t": 0, "x": 330}, {"t": d, "x": 370}]),
                   PZ("microscopio", 720, s - 20, 520, z=0.52, keys=aparece(0.1, 0.3)),
                   OB("hormiga_a", 760, s - 620, 120, z=0.55, keys=aparece(0.4, 0.3))],
             cam(1.0, 1.05, (540, s - 420)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2022, max(0.6, d * 0.5), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.2, "tic", -18)])


@v.plano(21, "científicos de Hong Kong y de Alemania: dos investigadores se giran y sonríen; dos puntos se encienden en un globo")
def _(d):
    s = C.SUELO["bg_lab"]
    return P(LAB, [BG("bg_lab"), PZ("investigador", 330, s, 760, z=0.5, keys=aparece(0.05, 0.3)), PZ("cientifica", 750, s, 760, z=0.5, keys=aparece(0.2, 0.3)),
                   OB("tierra_azul", 540, 820, 260, z=0.45, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 20}])],
             cam(1.0, 1.04, (540, s - 400)), "corte", hud=[cap(0.1, d - 0.05, "HONG KONG + ALEMANIA", "#141414", "#2ff3ffe6", 76, y=600)],
             sfx=[(0.1, "pop", -18), (0.3, "pop", -18)])


@v.plano(28, "juntaron 489 estudios: hojas y revistas caen y se apilan")
def _(d):
    els = [BG("bg_biblioteca")]
    r = random.Random(28)
    for i in range(9):
        x = 540 + r.uniform(-120, 120)
        ti = 0.05 + i * min(0.12, d / 14)
        nm = r.choice(("hoja_impresa", "revista", "hoja_impresa"))
        an = 300 if nm == "revista" else 180
        els.append(OB(nm, x, 1240 - i * 18, an, z=0.5 + i * 0.01, keys=cae(ti, ti + 0.4, 500, 1240 - i * 18) + [{"t": 0, "op": 0, "rot": r.uniform(-25, 25)}, {"t": ti, "op": 1}]))
    return P(TIERRA, els, cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 489, max(0.6, d * 0.6), " ESTUDIOS", tam=110, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.2, "pop", -18), (0.5, "pop", -18), (0.8, "pop", -18)])


@v.plano(34, "de todos los continentes: la Tierra gira y se encienden puntos por todo el mundo")
def _(d):
    r = random.Random(34)
    pts = [(r.uniform(330, 750), r.uniform(900, 1300)) for _ in range(8)]
    return P(NEGRO, [BG("bg_espacio_hondo"), OB("tierra_azul", 540, 1100, 720, z=0.45, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 25}])]
             + [brillo(x, y, 40, LIMA, 0.9, 0.6, keys=[{"t": 0, "op": 0}, {"t": 0.1 + i * 0.1, "op": 1}]) for i, (x, y) in enumerate(pts)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.05, d - 0.05, "TODO EL MUNDO", "#141414", "#5dff8ae6", 110, y=600)],
             sfx=[(0.1, "ding", -20)])


@v.plano(38, "con trampas en el suelo: un vaso enterrado a ras de suelo; una hormiga se asoma y cae dentro")
def _(d):
    t = min(0.9, d * 0.5)
    return P(TIERRA, [BG("bg_corte_tierra"), OB("trampa_suelo", 540, 1150, 1080, z=0.45, keys=aparece(0.0, 0.3)),
                      OB("hormiga_arriba", 540, 860, 80, z=0.6, keys=[{"t": 0, "x": 200, "y": 830, "rot": 90}, {"t": t, "x": 520, "y": 840, "rot": 90},
                                                                    {"t": t + 0.35, "x": 540, "y": 1180, "rot": 200, "ease": "entrada"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "TRAMPAS", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(t + 0.3, "pop", -16)])


@v.plano(43, "y hojas contadas a mano: una lupa pasa sobre la hojarasca y aparecen hormigas")
def _(d):
    return P(TIERRA, [suelo_macro(), OB("hoja", 380, 1450, 380, z=0.45, keys=[{"t": 0, "rot": -20}]), OB("hoja", 760, 1560, 340, z=0.45, keys=[{"t": 0, "rot": 30}])]
             + enjambre(14, d, (150, 1350, 930, 1700), 8, (50, 80))
             + [OB("lupa_gr", 540, 1400, 520, z=0.7, keys=[{"t": 0, "x": 300, "y": 1450, "rot": -20}, {"t": d, "x": 760, "y": 1420, "rot": -10, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1350)), "corte", hud=[cap(0.15, d - 0.05, "A MANO", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.2, "tic", -20)])


@v.plano(48, "¿y cuánto pesan todas juntas?: una balanza vacía se balancea")
def _(d):
    return P(LAB, [BG("bg_lab")] + balanza(d, [(0, -6), (d * 0.4, 6), (d, -3)], suelo=C.SUELO["bg_lab"], alto=700),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "¿CUÁNTO PESAN?", "#141414", "#ff3df2e6", 104, y=600)], sfx=[(0.2, "tic", -18)])


@v.plano(53, "más que todas las aves y todos los mamíferos salvajes: hormigas en un platillo, animales en el otro; ganan las hormigas")
def _(d):
    t = min(0.9, d * 0.45)
    hormigas = [("hormiga_a", 170, 0), ("hormiga_negra_a", 170, 30), ("hormiga_amarilla_a", 170, 60)]
    animales = [("rapaz", 190, 10), ("elefante_a", 230, 40), ("koala", 110, 30)]
    return P(LAB, [BG("bg_lab")] + balanza(d, [(0, 0), (t, -14), (d, -12)], suelo=C.SUELO["bg_lab"], alto=700, izq=hormigas, der=animales),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.05, d - 0.05, "PESAN MÁS", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(t, "golpe", -15)])


@v.plano(57, "las aves: una rapaz y un colibrí cruzan la sabana")
def _(d):
    return P(["#f2d8a0", "#8a6a2a"], [BG("bg_sabana"), OB("rapaz", 540, 800, 520, z=0.5, keys=[{"t": 0, "x": 1100}, {"t": d, "x": 300, "ease": "lineal"}])]
                                      + flip(["colibri_a", "colibri_b"], d, 14, base=lambda n: OB(n, 300, 1100, 300, z=0.55, keys=[{"t": 0, "x": -50}, {"t": d, "x": 600}])),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "AVES", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(61, "y todos los mamíferos salvajes del planeta: el elefante cruza la sabana con un wombat y un koala")
def _(d):
    s = C.SUELO["bg_sabana"]
    return P(["#f2d8a0", "#8a6a2a"], [BG("bg_sabana"), PZ("elefante_a", 600, s + 80, 600, z=0.5, pie=40, keys=[{"t": 0, "x": 760}, {"t": d, "x": 560}]),
                                      PZ("wombat", 220, s + 200, 230, z=0.55, keys=aparece(0.2, 0.3)), PZ("koala", 900, s + 170, 300, z=0.55, keys=aparece(0.35, 0.3))],
             cam(1.0, 1.05, (540, s - 200)), "corte", hud=[cap(0.02, d - 0.05, "MAMÍFEROS", "#141414", "#ffd23fe6", 110, y=600)],
             sfx=[(0.2, "golpe", -20)])


@v.plano(66, "y casi una quinta parte de lo que pesamos todos los humanos: cinco personas en fila, una se ilumina")
def _(d):
    s = C.SUELO["bg_llanura"] + 250
    els = [BG("bg_llanura")]
    for i, nm in enumerate(("voluntario_1", "voluntario_2", "voluntario_3", "voluntario_4", "voluntario_5")):
        x = 140 + i * 200
        els.append(PZ(nm, x, s, 560, z=0.5, keys=[{"t": 0, "op": 1.0}, {"t": 0.5, "op": 1.0}, {"t": 0.7, "op": 1.0 if i == 0 else 0.4}]))
    els.append(brillo(140, s - 280, 240, CIAN, 0.7, 0.45, keys=[{"t": 0, "op": 0}, {"t": 0.7, "op": 1}]))
    els.append(senala(140, s - 280, 0.7, d - 0.05, 170, CIAN))
    return P(["#6fb6e8", "#3a6a2a"], els, cam(1.0, 1.04, (540, s - 250)), "corte", hud=[cap(0.2, d - 0.05, "≈ 1/5 DE LOS HUMANOS", "#141414", "#2ff3ffe6", 80, y=600)],
             sfx=[(0.6, "ding", -18)])


@v.plano(78, "hay más de quince mil especies: desfilan hormigas de colores distintos")
def _(d):
    els = [suelo_macro()]
    for i, (col, y) in enumerate((("", 1180), ("_negra", 1330), ("_verde", 1480), ("_amarilla", 1630))):
        els += anda(-200 + i * 80, y, 380, d, 1250 - i * 60, col, z=0.5 + i * 0.02, fps=10)
    return P(VERDE, els, cam(1.0, 1.04, (540, 1350)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 15000, max(0.6, d * 0.55), " ESPECIES", contar_prefijo="+", tam=96, color="#141414", capsula="#5dff8ae6", y=600)],
             sfx=[(0.1, "pop", -18)])


@v.plano(84, "tocamos a unos dos millones y medio por cada persona: una persona de pie y a su alrededor un mar de hormigas")
def _(d):
    s = C.SUELO["bg_llanura"]
    return P(["#6fb6e8", "#3a6a2a"], [BG("bg_llanura"), PZ("voluntario_2", 540, s + 260, 760, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}])]
             + enjambre(60, d, (0, s + 120, 1080, s + 600), 14, (40, 70), z=0.6),
             cam(1.0, 1.05, (540, s)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 2.5, max(0.6, d * 0.5), " MILLONES", decimales=1, tam=110, color="#141414", capsula="#ffd23fe6", y=600),
                  cap(min(0.9, d * 0.5), d - 0.05, "POR PERSONA", "#ffffff", "#c0392be6", 70, y=760)],
             sfx=[(0.1, "rumor", -20)])


@v.plano(98, "la mayoría vive en las selvas: una fila de hormigas cruza el suelo de la selva")
def _(d):
    s = C.SUELO["bg_selva"]
    els = [BG("bg_selva")]
    for i in range(4):
        els += anda(-100 - i * 300, s + 20, 340, d, 1300 - i * 300, "_amarilla" if i % 2 else "", z=0.55, fps=10)
    return P(["#3a6a2a", "#140c06"], els + [polvo("#fffbe0", 20, (0, 400, 1080, 1300), 16)], cam(1.0, 1.05, (540, s - 200)), "corte",
             hud=[cap(0.1, d - 0.05, "SELVAS", "#141414", "#5dff8ae6", 130, y=600)], sfx=[(0.1, "rumor", -20)])


@v.plano(104, "y sabanas tropicales: la sabana al sol, hormigas en primer plano")
def _(d):
    s = C.SUELO["bg_sabana"]
    return P(["#f2d8a0", "#8a6a2a"], [BG("bg_sabana")] + anda(200, s + 300, 420, d, 700, "_amarilla", z=0.6, fps=10),
             cam(1.0, 1.05, (540, s)), "corte", hud=[cap(0.05, d - 0.05, "SABANAS", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(107, "y aun así, la cifra se queda corta: la cifra tiembla y una flecha sube por encima")
def _(d):
    return P(TIERRA, [suelo_macro()] + enjambre(50, d, (0, 900, 1080, 1800), 18, (50, 90))
             + [flecha([[540, 1300], [540, 900]], 0.3, max(0.7, d * 0.5), LIMA, 14, z=0.8)],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[cap(0.05, d - 0.05, CIFRA, "#141414", "#ffd23fe6", 64, y=640), cap(0.6, d - 0.05, "¡Y MÁS!", "#141414", "#5dff8ae6", 100, y=820)],
             sfx=[(0.3, "subida", -18)])


@v.plano(115, "casi no se contaron las de los árboles: hormigas suben por un tronco de la selva")
def _(d):
    s = C.SUELO["bg_selva"]
    els = [BG("bg_selva"), {"tipo": "forma", "forma": "rect", "ancho": 220, "alto": 1600, "relleno": ["#a07a50", "#5a3a20"], "x": 540, "y": 900, "z": 0.4}]
    for i in range(4):
        els += anda(540, s - i * 300, 230, d, None, "_verde" if i % 2 else "_amarilla", z=0.5, rot=-90, y1=s - i * 300 - 500, fps=10)
    return P(["#3a6a2a", "#140c06"], els, cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "ÁRBOLES", "#141414", "#5dff8ae6", 130, y=600)],
             sfx=[(0.1, "trazo", -20)])


@v.plano(123, "ni las de bajo tierra: corte del suelo con túneles llenos de hormigas")
def _(d):
    els = [BG("bg_corte_tierra")]
    for i, (x, y, x1) in enumerate(((100, 900, 900), (980, 1150, 200), (150, 1400, 950))):
        els.append(flecha([[x, y], [x1, y + 40]], 0.0, 0.5, "#2a1a0ecc", 60, punta=False, z=0.4))
        els += anda(x, y, 160, d, x1, "_negra" if i % 2 else "", z=0.5, espejo=x1 < x)
    return P(TIERRA, els, cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.03, d - 0.05, "BAJO TIERRA", "#141414", "#ffd23fe6", 110, y=600)],
             sfx=[(0.1, "rumor", -20)])


@v.plano(128, "¿cuántas tendrás ahora mismo debajo de los pies? (bucle): la hormiga enorme vuelve, con el río de hormigas")
def _(d):
    return P(VERDE, [suelo_macro()] + enjambre(30, d, (0, 1250, 1080, 1700), 2, (50, 90), op=0.95)
             + flip(["hormiga_a", "hormiga_b"], d, 10, base=lambda n: OB(n, 540, 1180, 1000, z=0.6, keys=[{"t": 0, "x": 560}, {"t": d, "x": 500}])),
             cam(1.0, 1.1, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "¿BAJO TUS PIES?", "#141414", "#ff3df2e6", 100, y=600)], sfx=[(0.1, "whoosh", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(47, "micro: la lupa de cerca sobre una hormiga")(micro(TIERRA, lambda d: [suelo_macro()] + anda(300, 1350, 500, d, 700) + [OB("lupa_gr", 560, 1300, 700, z=0.7)],
                                                                   sfx="tic", foco=(540, 1300)))
v.plano(96, "micro: hormigas junto a un zapato")(micro(["#6fb6e8", "#3a6a2a"], lambda d: [BG("bg_llanura")] + enjambre(30, d, (0, 1100, 1080, 1700), 20, (70, 110), z=0.6),
                                                       foco=(540, 1400), sfx="rumor"))
v.plano(65, "micro: el elefante de cerca")(micro(["#f2d8a0", "#8a6a2a"], lambda d: [BG("bg_sabana"), PZ("elefante_a", 560, C.SUELO["bg_sabana"] + 200, 760, z=0.5, pie=40, keys=[{"t": 0, "x": 580}, {"t": d, "x": 540}])],
                                                 foco=(640, 1150), sfx="golpe"))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-f-02-hormigas-tierra", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1211, "db": -13},
            claves=["Veinte", "billones", "hormigas", "quince", "ceros", "veintidós", "Hong", "Kong", "Alemania", "cuatrocientos", "estudios",
                    "continentes", "trampas", "mano", "pesan", "aves", "mamíferos", "salvajes", "quinta", "humanos", "especies", "millones",
                    "persona", "selvas", "sabanas", "corta", "árboles", "tierra", "pies"],
            ep_extra={"sfx_bajo_voz": True})
