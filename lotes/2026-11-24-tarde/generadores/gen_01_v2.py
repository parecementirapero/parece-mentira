"""01 · Tu gato ignora el dulce — v2 para resubir a TikTok (2026-12-11), con el ESTILO DEL VÍDEO LARGO.
Misma voz, mismos planos atados a las mismas palabras, mismos rótulos y música que `gen_01.py`; cambia el arte
(`ilus_1124t2`: piezas redibujadas en `ilus_1124t_v01.py`), el arranque (pastel enorme ya volando en el fotograma 0 y el gato
que se aparta), los planos que eran un panel sobre fondo oscuro (ahora cocina, laboratorio, superficie de la lengua o el
interior de la célula) y las personas (investigadores genéricos con volumen en vez de siluetas).
Uso: python3 gen_01_v2.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from comun_1124t import *  # noqa: E402,F401,F403
import ilus_1124t2  # noqa: E402

RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
_s = importlib.util.spec_from_file_location("comun_1210a_g", os.path.join(RAIZ, "lotes", "2026-12-10-banco-a", "generadores", "comun_1210a.py"))
C10 = importlib.util.module_from_spec(_s); _s.loader.exec_module(C10)

SVG = ilus_1124t2.generar(os.path.join(sys.argv[1], "_svg_lote"))
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
COC = ["#ffe9c8", "#f6c98e"]
LAB = ["#dff4f4", "#a8d8dc"]
CEL = ["#0c0a2a", "#1c1450"]
PAP = ["#4a1428", "#c8607a"]
ENC = 1380          # encimera de bg_cocina y mesa de bg_lab_claro
PIE = {"gato": 24, "gato_lengua": 24, "gato_gris": 24, "tigre": 24, "guepardo": 24, "pastel": 30, "cuenco": 18, "filete": 32,
       "microscopio": 26, "azucar": 28, "cient_a": 25, "cient_b": 25}
_DIM = {}


def dim(n):
    if n not in _DIM:
        t = open(os.path.join(SVG, n + ".svg")).read(600)
        m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', t)
        _DIM[n] = (float(m.group(1)), float(m.group(2)))
    return _DIM[n]


def PZ(n, x, ancho, suelo=ENC, z=0.5, keys=None, **k):
    """Pieza posada: sus pies (o su base) caen en `suelo`."""
    w, h = dim(n)
    alto = ancho * h / w
    y = suelo - alto / 2 + PIE.get(n, 0) / h * alto
    return IMG(n, ancho=ancho, x=x, y=round(y, 1), z=z, keys=keys or [], **k)


def cy(n, ancho, suelo=ENC):
    w, h = dim(n)
    alto = ancho * h / w
    return round(suelo - alto / 2 + PIE.get(n, 0) / h * alto, 1)


def gato(n="gato", x=540, ancho=600, keys=None, z=0.5, suelo=ENC): return PZ(n, x, ancho, suelo, z=z, keys=keys)


def cocina(): return [BG("bg_cocina"), polvo("#fff4d8", 22, (300, 500, 1080, 1300), 7), brillo(300, 600, 420, "#fff2cc", 0.25, 0.07)]
def celula(): return [BG("bg_celula"), polvo("#d8d0ff", 24, (0, 400, 1080, 1400), 5)]


@v.plano(0, "gancho: un pastel enorme entra volando hacia el gato, que saca la lengua y aparta la cara")
def _(d):
    yg = cy("gato_lengua", 800)
    return P(COC, [*cocina(),
                   gato("gato_lengua", 650, 800, keys=[{"t": 0, "x": 600, "y": yg + 30, "rot": -6, "escala": 1.05},
                                                        {"t": 0.35, "x": 690, "y": yg, "rot": 10, "escala": 1.0, "ease": "salida"},
                                                        {"t": d, "x": 710, "y": yg, "rot": 13, "ease": "suave"}]),
                   IMG("pastel", ancho=760, x=300, y=1420, z=0.62, keys=[{"t": 0, "x": 140, "y": 1560, "rot": -24, "escala": 1.3},
                                                                         {"t": 0.4, "x": 300, "y": 1420, "rot": -6, "escala": 1.0, "ease": "salida"},
                                                                         {"t": d, "x": 330, "y": 1405, "rot": -3}]),
                   IMG("caramelo", ancho=340, x=240, y=860, z=0.6, keys=[{"t": 0, "x": -60, "y": 700, "rot": -120}, {"t": 0.45, "x": 240, "y": 860, "rot": 10, "ease": "salida"},
                                                                         {"t": d, "x": 260, "y": 880, "rot": 30}]),
                   brillo(300, 1380, 360, "#ff9ab8", 0.45, 0.58, pulso=[0.25, 0.6]),
                   polvo("#fff4d8", 30, (60, 1250, 700, 1750), 3)],
             cam(1.0, 1.24, (540, 1120), (600, 1050)), vineta=0.45, hud=[BANDA()], sfx=[(0.0, "whoosh", -16), (0.35, "pop", -16)])


@v.plano(5, "no es que no le guste: el gato huele el pastel, con interrogación")
def _(d):
    return P(COC, [*cocina(), gato(x=600, keys=[{"t": 0, "rot": 0}, {"t": d * 0.5, "rot": -8, "ease": "suave"}, {"t": d, "rot": 0, "ease": "suave"}]),
                   PZ("pastel", 290, 440, z=0.6, keys=late(0.3, 2, 0.06, 0.5))],
             cam(1.05, 1.12, (480, 1150)), "corte", hud=[BANDA(), rotulo(0.05, d - 0.03, "¿NO LE GUSTA?", tam=96, color="#ffffff", capsula="#c0392be6", y=560)], sfx=[(0.2, "roce", -20)])


@v.plano(11, "es que no lo nota: primer plano de la lengua del gato")
def _(d):
    return P(COC, [*cocina(), gato("gato_lengua", ancho=1000, suelo=1700, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06, "ease": "suave"}]),
                   brillo(540, 1240, 180, "#ff6a86", 0.4, 0.55, pulso=[0.2, 0.6])],
             cam(1.0, 1.15, (540, 1100), (540, 1230)), "corte", hud=[BANDA(), rotulo(0.3, d - 0.05, "NO LO NOTA", tam=110, color="#ffffff", capsula="#c0392be6", y=560)], sfx=[(0.2, "pop", -20)])


@v.plano(16, "dale un pastel: el pastel cae sobre la encimera")
def _(d):
    y = cy("pastel", 640)
    return P(COC, [*cocina(), PZ("pastel", 540, 640, z=0.55, keys=cae(0.0, 0.45, 500, y))],
             cam(1.3, 1.36, (540, 1200)), "corte", hud=[BANDA()], sfx=[(0.35, "golpe", -18)])


@v.plano(19, "o un caramelo: el caramelo cae al lado, girando")
def _(d):
    return P(COC, [*cocina(), PZ("pastel", 330, 480, z=0.55),
                   IMG("caramelo", ancho=420, x=780, y=1270, z=0.6, keys=[{"t": 0, "y": 500, "rot": -90}, {"t": 0.45, "y": 1270, "rot": 10, "ease": "bote"}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[BANDA()], sfx=[(0.35, "pop", -16)])


@v.plano(22, "para él, nada de eso sabe dulce: el gato pasa de largo entre el pastel y el caramelo")
def _(d):
    return P(COC, [*cocina(), gato("gato_gris", 540, 560, keys=[{"t": 0, "x": 520}, {"t": d, "x": 560, "ease": "suave"}]),
                   PZ("pastel", 210, 320, z=0.6), IMG("caramelo", ancho=280, x=870, y=1330, z=0.6, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 30}])],
             cam(1.0, 1.02, (540, 960)), "corte", hud=[BANDA(), rotulo(0.3, d - 0.05, "DULCE: 0", tam=120, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.3, "zap", -20)])


@v.plano(29, "¿por qué?: el gato inclina la cabeza, en la cocina en penumbra")
def _(d):
    return P(COC, [*cocina(), gato(ancho=680, keys=[{"t": 0, "rot": 0}, {"t": d * 0.5, "rot": 10, "ease": "salida"}]), brillo(540, 1000, 500, "#ffd23f", 0.3, 0.06)],
             cam(1.0, 1.08, (540, 1050)), "corte", vineta=0.85, hud=[BANDA(), rotulo(0.05, d - 0.03, "¿POR QUÉ?", tam=130, color=AMBAR, capsula="#141414e6", y=560)], sfx=[(0.05, "impacto", -18)])


@v.plano(31, "para notar el dulce, la lengua: aparece la lengua enorme sobre la superficie de papilas")
def _(d):
    return P(PAP, [BG("bg_papilas"), IMG("lengua", ancho=600, x=540, y=1000, z=0.5, keys=arranque(540, 1000, d, "abajo", 400, 20))],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[rotulo(0.4, d - 0.05, "LA LENGUA", tam=100, color="#141414", capsula="#ff9aa8e6", y=560)], sfx=[(0.1, "whoosh", -20)])


@v.plano(37, "necesita un receptor: la cámara baja a la superficie de la lengua y señala una papila")
def _(d):
    return P(PAP, [BG("bg_papilas"), brillo(600, 1330, 120, "#7df9ff", 0.6, 0.5, pulso=[0.2, 0.6]), senala(600, 1300, 0.15, d - 0.05, 90, CIAN)],
             cam(1.0, 1.5, (540, 1100), (600, 1280)), "corte", sfx=[(0.15, "ding", -20)])


@v.plano(40, "hecho con dos piezas: las dos piezas encajan sobre la membrana de la célula")
def _(d):
    t = d * 0.55
    return P(CEL, celula() + [IMG("pieza_a", ancho=330, x=370, y=1000, z=0.5, keys=[{"t": 0, "x": 120}, {"t": t, "x": 395, "ease": "salida"}]),
                              IMG("pieza_b", ancho=330, x=690, y=1000, z=0.5, keys=[{"t": 0, "x": 960}, {"t": t, "x": 685, "ease": "salida"}]),
                              brillo(540, 1000, 300, "#7df9ff", 0.0, 0.4, keys=[{"t": t, "op": 0}, {"t": t + 0.1, "op": 1}, {"t": d, "op": 0.4}])],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[rotulo(0.1, d - 0.03, "RECEPTOR", tam=110, color="#141414", capsula="#7df9ffe6", y=560)], sfx=[(t, "ding", -16)])


@v.plano(44, "y la receta de una de ellas está en un gen: la pieza rosa late y sale la tira de ADN")
def _(d):
    return P(CEL, celula() + [IMG("pieza_a", ancho=260, x=200, y=1200, z=0.45, keys=[{"t": 0, "op": 1}, {"t": 0.4, "op": 0.3}]),
                              IMG("pieza_b", ancho=260, x=400, y=1200, z=0.5, keys=late(0.1, 2, 0.12, 0.35)),
                              IMG("adn", ancho=900, x=540, y=830, z=0.55, keys=[{"t": 0, "op": 0, "ex": 0.1}, {"t": d * 0.55, "op": 0, "ex": 0.1}, {"t": d * 0.75, "op": 1, "ex": 1.0, "ease": "salida"}]),
                              flecha([[400, 1060], [540, 960]], d * 0.4, d * 0.6, MAGENTA, 10, z=0.6)],
             cam(1.22, 1.28, (520, 980)), "corte", hud=[rotulo(d * 0.7, d - 0.03, "UN GEN", tam=110, color="#141414", capsula="#ff9af2e6", y=560)], sfx=[(d * 0.7, "brillo", -18)])


@v.plano(55, "en dos mil cinco: laboratorio, el año corre")
def _(d):
    return P(LAB, [BG("bg_lab_claro"), PZ("microscopio", 760, 380, keys=aparece(0.1))],
             cam(1.0, 1.05, (540, 1000)), "desenfoque",
             hud=[BANDA(), contador(0.05, d - 0.03, 1990, 2005, 0.5, miles=False, tam=180, color="#141414", capsula="#ffffffe6", x=380, y=900)], sfx=[(0.1, "tic", -18)])


@v.plano(59, "unos científicos del Centro Monell, en Estados Unidos: dos investigadores junto al microscopio")
def _(d):
    return P(LAB, [BG("bg_lab_claro"), PZ("microscopio", 540, 400, z=0.5),
                   PZ("cient_a", 250, 700, suelo=1900, z=0.55, keys=[{"t": 0, "x": 200}, {"t": d, "x": 250, "ease": "suave"}]),
                   PZ("cient_b", 840, 720, suelo=1910, z=0.56, keys=[{"t": 0, "x": 900}, {"t": d, "x": 840, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[BANDA(), rotulo(0.3, d - 0.05, "CENTRO MONELL · EE. UU.", tam=72, color="#ffffff", capsula="#2a5ae8e6", y=560)], sfx=[(0.2, "roce", -20)])


@v.plano(67, "miraron ese gen en los gatos: el ADN sobre el gato con la lupa")
def _(d):
    return P(LAB, [BG("bg_lab_claro"), gato("gato_gris", ancho=520), IMG("adn", ancho=860, x=540, y=760, z=0.55, keys=[{"t": 0, "x": 600}, {"t": d, "x": 480, "ease": "suave"}]),
                   IMG("lupa", ancho=360, x=420, y=780, z=0.7, keys=[{"t": 0, "x": 250}, {"t": d, "x": 760, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[BANDA()], sfx=[(0.1, "whoosh", -22)])


@v.plano(73, "y estaba roto: el ADN se parte y le falta un trozo")
def _(d):
    return P(CEL, celula() + [IMG("adn_roto", ancho=960, x=540, y=1000, z=0.5, keys=[{"t": 0, "escala": 1.1}, {"t": 0.3, "escala": 1.0, "ease": "golpe"}]),
                              brillo(540, 1000, 250, "#ff3d3d", 0.6, 0.55, pulso=[0.2, 0.5])],
             cam(1.0, 1.1, (540, 1000), (540, 1000), temblor=6), "corte", hud=[rotulo(0.1, d - 0.03, "ROTO", tam=150, color="#ffffff", capsula="#c0392be6", y=560)], sfx=[(0.05, "impacto", -15)])


@v.plano(76, "le faltaban doscientas cuarenta y siete letras: la cuenta corre en el hueco")
def _(d):
    return P(CEL, celula() + [IMG("adn_roto", ancho=960, x=540, y=1000, z=0.5), polvo("#ffd23f", 30, (400, 860, 680, 1140), 3)],
             cam(1.0, 1.6, (540, 1000)), "corte", hud=[rotulo(0.1, d - 0.03, "FALTAN", tam=110, color="#ffffff", capsula="#c0392be6", y=560), contador(0.05, d - 0.03, 0, 247, min(1.4, d * 0.7), "", tam=150, color="#141414", capsula="#ffd23fe6", y=1130)],
             sfx=[(0.05, "subida", -22, {"dur": min(1.4, d * 0.7)})])


@v.plano(83, "sin esa pieza: la pieza rosa se agrieta")
def _(d):
    return P(CEL, celula() + [IMG("pieza_a", ancho=330, x=395, y=1000, z=0.5),
                              IMG("pieza_b", ancho=330, x=685, y=1000, z=0.5, keys=[{"t": 0, "op": 1}, {"t": d * 0.4, "op": 0}]),
                              IMG("pieza_b_rota", ancho=330, x=685, y=1000, z=0.51, keys=[{"t": 0, "op": 0}, {"t": d * 0.4, "op": 1}])],
             cam(1.0, 1.08, (540, 1000), temblor=3), "corte", sfx=[(d * 0.4, "golpe", -16)])


@v.plano(86, "el receptor no se monta: la pieza rota se cae y no encaja")
def _(d):
    return P(CEL, celula() + [IMG("pieza_a", ancho=330, x=395, y=1000, z=0.5, keys=late(0.6, 1, 0.05)),
                              IMG("pieza_b_rota", ancho=330, x=685, y=1000, z=0.51, keys=[{"t": 0, "x": 685, "y": 1000, "rot": 0}, {"t": d, "x": 800, "y": 1700, "rot": 40, "ease": "entrada"}])],
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[rotulo(0.3, d - 0.05, "NO ENCAJA", tam=110, color="#ffffff", capsula="#c0392be6", y=560)], sfx=[(0.3, "zap", -18)])


@v.plano(91, "y el azúcar pasa sin avisar: el terrón rueda por la superficie de la lengua sin que pase nada")
def _(d):
    return P(PAP, [BG("bg_papilas"),
                   IMG("azucar", ancho=340, x=540, y=1420, z=0.6, keys=[{"t": 0, "x": -150, "rot": 0}, {"t": d, "x": 1230, "rot": 270, "ease": "lineal"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[amarillo(0.3, d - 0.05, "SIN AVISAR", y=620, tam=110, color=CIAN)], sfx=[(0.1, "whoosh", -20)])


@v.plano(97, "lo mismo les pasa a los tigres: el tigre entra en la selva")
def _(d):
    y = cy("tigre", 700, 1420)
    return P(["#2a6a3a", "#0a2a14"], [BG("bg_jungla"), gato("tigre", ancho=700, suelo=1420, keys=arranque(540, y, d, "izquierda", 300, 20))],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[BANDA(), rotulo(0.3, d - 0.05, "TIGRE", tam=110, color="#141414", capsula="#ff9a2ae6", y=560)], sfx=[(0.1, "whoosh", -20)])


@v.plano(104, "y a los guepardos: el guepardo en la sabana")
def _(d):
    y = cy("guepardo", 640, 1350)
    return P(["#e8c070", "#a87a30"], [BG("bg_paisaje"), gato("guepardo", ancho=640, suelo=1350, keys=arranque(540, y, d, "derecha", 300, 20))],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[BANDA(), rotulo(0.2, d - 0.05, "GUEPARDO", tam=110, color="#141414", capsula="#ffd27ae6", y=560)], sfx=[(0.1, "whoosh", -22)])


@v.plano(108, "y tiene sentido: el gato asiente")
def _(d):
    y = cy("gato", 620)
    return P(COC, [*cocina(), gato(ancho=620, keys=[{"t": 0, "y": y}, {"t": d * 0.3, "y": y + 30, "ease": "salida"}, {"t": d * 0.6, "y": y, "ease": "suave"}])],
             cam(1.05, 1.1, (540, 1050)), "corte", hud=[BANDA()], sfx=[(0.1, "pop", -22)])


@v.plano(111, "los gatos solo comen carne: el filete cae en el cuenco")
def _(d):
    return P(COC, [*cocina(), gato("gato_lengua", 320, 540), PZ("cuenco", 790, 420, z=0.55),
                   IMG("filete", ancho=360, x=790, y=1290, z=0.54, keys=cae(0.0, 0.5, 600, 1290))],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[BANDA(), rotulo(0.4, d - 0.05, "SOLO CARNE", tam=100, color="#ffffff", capsula="#c0392be6", y=560)], sfx=[(0.35, "golpe", -18)])


@v.plano(116, "y la carne casi no tiene azúcar: filete y terrón en la encimera, el terrón se tacha")
def _(d):
    return P(COC, [*cocina(), PZ("filete", 330, 500, keys=late(0.2, 1, 0.05)),
                   PZ("azucar", 790, 280, z=0.55, keys=aparece(0.2)), *tacha(790, cy("azucar", 280), d * 0.55, 150)],
             cam(1.15, 1.2, (560, 1200)), "corte", vineta=0.7, hud=[BANDA()], sfx=[(d * 0.55, "zap", -18)])


@v.plano(123, "perder el dulce no les costó nada: el gato come tranquilo del cuenco")
def _(d):
    return P(COC, [*cocina(), gato("gato_gris", 420, 540, keys=[{"t": 0, "rot": 0}, {"t": d * 0.5, "rot": 6, "ease": "suave"}, {"t": d, "rot": 0}]),
                   PZ("cuenco", 800, 400, z=0.6, keys=late(0.3, 2, 0.05, 0.6))],
             cam(1.0, 1.03, (560, 960)), "corte", hud=[BANDA(), rotulo(0.4, d - 0.05, "NO LE HACE FALTA", tam=86, color="#141414", capsula="#7dff3ae6", y=560)], sfx=[(0.3, "mordisco", -20)])


@v.plano(130, "entonces, ¿por qué tu gato lame el helado?: el helado llega y el gato saca la lengua")
def _(d):
    return P(COC, [*cocina(), gato("gato_lengua", 380, 580),
                   IMG("helado", ancho=300, x=800, y=1080, z=0.6, keys=[{"t": 0, "x": 1250, "rot": 20}, {"t": 0.6, "x": 800, "rot": -8, "ease": "salida"}, {"t": d, "rot": 4}])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[BANDA(), rotulo(0.6, d - 0.05, "¿Y EL HELADO?", tam=100, color="#ffffff", capsula="#c0392be6", y=560)], sfx=[(0.1, "whoosh", -20)])


@v.plano(138, "por la grasa: la bola del helado brilla, en primer plano en la cocina")
def _(d):
    return P(COC, [*cocina(), IMG("helado", ancho=440, x=540, y=1080, z=0.5, keys=late(0.1, 2, 0.08, 0.4)), brillo(540, 920, 260, "#fff4d8", 0.6, 0.45, pulso=[0.2, 0.5])],
             cam(1.0, 1.1, (540, 1000)), "corte", vineta=0.75, hud=[BANDA(), rotulo(0.2, d - 0.05, "GRASA", tam=130, color="#141414", capsula="#7dff3ae6", y=560)], sfx=[(0.2, "ding", -18)])


@v.plano(141, "no por el azúcar: el terrón en la encimera, tachado")
def _(d):
    y = cy("azucar", 380)
    return P(COC, [*cocina(), PZ("azucar", 540, 380, keys=aparece(0.0)), *tacha(540, y, 0.25, 190)],
             cam(1.0, 1.08, (540, 1150)), "corte", vineta=0.7, hud=[BANDA()], sfx=[(0.25, "zap", -18)])


@v.plano(145, "¿tu gato te roba comida?: el gato arrastra el filete por la encimera")
def _(d):
    y = cy("filete", 300)
    return P(COC, [*cocina(), gato(x=540, ancho=560, keys=[{"t": 0, "x": 800}, {"t": d, "x": 380, "ease": "suave"}]),
                   PZ("filete", 540, 300, z=0.6, keys=[{"t": 0, "x": 860, "y": y}, {"t": d, "x": 440, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[BANDA()], sfx=[(0.1, "roce", -20)])


@v.plano(150, "cuéntame cuál: vuelve el gato con el pastel (bucle)")
def _(d):
    yg = cy("gato_lengua", 860)
    return P(COC, [*cocina(), gato("gato_lengua", 600, 860, keys=[{"t": 0, "escala": 1.0, "y": yg}, {"t": d, "escala": 1.04, "x": 580, "ease": "suave"}]),
                   IMG("pastel", ancho=860, x=330, y=1560, z=0.62, keys=[{"t": 0, "x": 330, "rot": -6}, {"t": d, "x": 250, "y": 1620, "rot": -14, "escala": 1.1, "ease": "entrada"}])],
             cam(1.05, 1.15, (520, 1150)), "corte", hud=[BANDA()], sfx=[(0.1, "pop", -22)])


C10.golpes(v, n=8, deja=1.35, maximo=0.7)
C10.partir(v, n=4)
v.construir("2026-11-24-tarde-01-gato-dulce", version=2, bucle=0.35, musica={"generar": "curiosidad", "semilla": 124, "db": -13},
            claves=["gato", "dulce", "nota", "pastel", "caramelo", "lengua", "receptor", "piezas", "gen", "Monell", "roto", "letras",
                    "azúcar", "tigres", "guepardos", "carne", "helado", "grasa"])
