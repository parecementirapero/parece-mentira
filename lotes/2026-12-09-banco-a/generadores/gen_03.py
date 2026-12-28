"""03 · Era blanca (la Gran Pirámide de Guiza) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-a.
EXPERIMENTO del lote: gancho de contraste («Era blanca.»).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209a as C  # noqa: E402
from comun_1209a import *  # noqa: E402,F401,F403
import ilus_1209a  # noqa: E402

SVG = ilus_1209a.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
CIELO = ["#3a8ad0", "#d8b07a"]
NOCHE = ["#141428", "#06060e"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SG = C.SUELO["bg_giza"]


def pir(n, x, alto, z=0.45, keys=None, suelo=SG, **k):
    """Pirámide posada en el suelo: `alto` = alto del lienzo en pantalla (la base cae en `suelo`)."""
    return PZ(n, x, suelo, alto, z=z, keys=keys or [], pie=70, **k)


def destellos(xs, t0, z=0.6, ancho=120):
    """Brillos que saltan sobre la caliza pulida, uno tras otro."""
    out = []
    for i, (x, y) in enumerate(xs):
        ti = t0 + i * 0.18
        out.append(OB("destello", x, y, ancho, z=z, keys=[{"t": 0, "op": 0, "escala": 0.2}, {"t": ti, "op": 0, "escala": 0.2},
                                                          {"t": ti + 0.15, "op": 1, "escala": 1.0, "rot": 20, "ease": "salida"}, {"t": ti + 0.6, "op": 0, "escala": 0.6, "rot": 45}]))
    return out


def barrido(x0, x1, y, t0, t1, z=0.5):
    """Reflejo del sol que barre la cara de la pirámide."""
    return brillo(x0, y, 260, "#ffffff", 0.9, z, keys=[{"t": 0, "x": x0, "op": 0}, {"t": t0, "x": x0, "op": 1}, {"t": t1, "x": x1, "op": 0.2, "ease": "suave"}])


@v.plano(0, "gancho: la pirámide blanca y reluciente sube enorme y un reflejo de sol barre su cara")
def _(d):
    return P(CIELO, [BG("bg_giza"), pir("piramide_blanca", 540, 900, keys=[{"t": 0, "y": SG - 900 / 2 + 70 / 860 * 900 + 380, "escala": 0.86, "rot": -5}, {"t": 0.4, "y": SG - 900 / 2 + 70 / 860 * 900, "escala": 1.0, "rot": 0, "ease": "elastico"}, {"t": d, "escala": 1.05}]),
                     barrido(150, 700, 1000, 0.1, max(0.8, d * 0.8))] + destellos([(420, 900), (600, 760), (330, 1120)], 0.3),
             cam(1.4, 1.0, (540, 1000)), vineta=0.35, sfx=[(0.0, "whoosh", -14), (0.3, "brillo", -14), (0.6, "brillo", -18)])


@v.plano(2, "y brillaba: de cerca, la cara pulida de la pirámide y brillos que saltan")
def _(d):
    return P(CIELO, [BG("bg_giza"), pir("piramide_blanca", 640, 1500, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                     barrido(100, 800, 1050, 0.0, d)] + destellos([(380, 1000), (560, 860), (300, 1200), (480, 1150)], 0.05, ancho=150),
             cam(1.0, 1.06, (480, 1000)), "corte", hud=[cap(0.2, d - 0.05, "BRILLABA", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.05, "brillo", -16), (0.4, "brillo", -18)])


@v.plano(4, "la Gran Pirámide de Guiza: la de hoy, de color arena, en el desierto")
def _(d):
    return P(CIELO, [BG("bg_giza"), pir("piramide_hoy", 540, 900, keys=[{"t": 0, "escala": 1.06}, {"t": d, "escala": 1.0, "ease": "suave"}]),
                     polvo("#fff4d8", 30, (0, 900, 1080, 1400), 4)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "GUIZA", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "rumor", -20)])


@v.plano(9, "no siempre fue de color arena: el bloque color arena se tacha")
def _(d):
    t = min(0.7, d * 0.5)
    return P(CIELO, [BG("bg_giza"), pir("piramide_hoy", 540, 700, z=0.3), OB("bloque_arena", 540, 1050, 520, z=0.55, keys=aparece(0.05, 0.35))] + tacha(540, 1050, t, 220),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "¿COLOR ARENA?", "#141414", "#ffffffe6", 110, y=560)], sfx=[(t, "zap", -14)])


@v.plano(15, "se construyó hace unos cuatro mil quinientos años: la pirámide blanca se levanta desde el suelo")
def _(d):
    t = max(0.7, d * 0.6)
    yb = SG - 900 / 2 + 70 / 860 * 900
    return P(CIELO, [BG("bg_giza"), pir("piramide_blanca", 540, 900, keys=[{"t": 0, "y": yb + 600}, {"t": t, "y": yb, "ease": "salida"}]),
                     {"tipo": "forma", "forma": "rect", "ancho": 1200, "alto": 600, "relleno": ["#d8b07a", "#9a7040"], "x": 540, "y": SG + 300, "z": 0.5},
                     polvo("#fff0d0", 40, (100, SG - 200, 980, SG), 7)],
             cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 4500, max(0.6, d * 0.55), " AÑOS", contar_prefijo="≈", tam=120, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.1, "rumor", -14), (t, "golpe", -16)])


@v.plano(23, "para el faraón Keops: el rostro del faraón con su tocado aparece delante de la pirámide")
def _(d):
    return P(CIELO, [BG("bg_giza"), pir("piramide_blanca", 540, 700, z=0.3), OB("keops", 540, 1100, 820, z=0.55, keys=arranque(540, 1100, d, "abajo", 200, 20))],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.25, d - 0.05, "KEOPS", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.1, "golpe", -16), (0.3, "brillo", -18)])


@v.plano(27, "por fuera la forraron con caliza blanca: bloques blancos vuelan y se pegan al núcleo, que se vuelve blanco")
def _(d):
    t = max(0.8, d * 0.65)
    if d < 1.0:   # golpe de detalle al final del plano: ya está forrada
        els = [BG("bg_giza"), pir("piramide_blanca", 540, 900, z=0.46)]
        return P(CIELO, els + destellos([(420, 900)], 0.05), cam(1.0, 1.04, (540, 1050)), "corte")
    els = [BG("bg_giza"), pir("piramide_hoy", 540, 900, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.3, "op": 0}]),
           pir("piramide_blanca", 540, 900, z=0.46, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.3, "op": 1}])]
    for i, (x0, y0, x1, y1) in enumerate(((-100, 700, 380, 1080), (1180, 760, 760, 1050), (-80, 1300, 300, 1260), (1150, 1300, 860, 1230))):
        ti = 0.05 + i * min(0.18, d / 8)
        els.append(OB("bloque_blanco", x0, y0, 180, z=0.6, keys=lanza(ti, ti + 0.45, (x0, y0), (x1, y1)) + [{"t": ti + 0.45, "op": 1}, {"t": ti + 0.6, "op": 0}]))
    return P(CIELO, els, cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "CALIZA BLANCA", "#141414", "#ffffffe6", 110, y=560)],
             sfx=[(0.3, "golpe", -18), (0.5, "golpe", -18), (t, "brillo", -16)])


@v.plano(36, "de Tura, a unos quince kilómetros, al otro lado del Nilo: una barca cruza el río cargada de bloques")
def _(d):
    sn = 1260
    return P(CIELO, [BG("bg_nilo"), OB("barca_nilo", 540, sn - 200, 600, z=0.5, keys=[{"t": 0, "x": 820, "rot": -1}, {"t": d, "x": 300, "rot": 1, "ease": "lineal"}]),
                     flecha([[860, 860], [180, 860]], 0.2, max(0.6, d * 0.7), ORO, 8, disc=[22, 14], z=0.45)],
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 15, max(0.6, d * 0.5), " KM", tam=120, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "agua", -16)])


@v.plano(44, "al otro lado del Nilo: la barca con su vela, de cerca, y el agua que corre")
def _(d):
    return P(CIELO, [BG("bg_nilo"), OB("barca_nilo", 560, 1080, 900, z=0.5, keys=[{"t": 0, "x": 640, "rot": -2}, {"t": d, "x": 480, "rot": 2, "ease": "suave"}])]
             + lineas_vel(1000, 1300, 6, "#cfefffaa"),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "NILO", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.1, "agua", -18)])


@v.plano(47, "la pulieron hasta que relucía al sol: un obrero frota el bloque blanco y salta un brillo")
def _(d):
    return P(CIELO, [BG("bg_giza"), pir("piramide_blanca", 800, 600, z=0.3), PZ("obrero", 330, SG, 720, z=0.5),
                     PZ("bloque_blanco", 640, SG, 380, z=0.55, keys=late(0.6, 2, 0.05)),
                     {"tipo": "forma", "forma": "elipse", "ancho": 90, "alto": 50, "relleno": "#c8b894", "x": 560, "y": SG - 230, "z": 0.6,
                      "keys": [{"t": 0, "x": 540}, {"t": d * 0.25, "x": 620}, {"t": d * 0.5, "x": 540}, {"t": d * 0.75, "x": 620}, {"t": d, "x": 560}]}]
             + destellos([(700, SG - 260), (600, SG - 200)], 0.5, ancho=140),
             cam(1.0, 1.05, (520, 1150)), "corte", hud=[cap(0.2, d - 0.05, "PULIDA", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "roce", -18), (0.6, "brillo", -16)])


@v.plano(51, "relucía al sol: la pirámide brilla como un espejo bajo el sol")
def _(d):
    return P(CIELO, [BG("bg_giza"), pir("piramide_blanca", 540, 900),
                     barrido(200, 640, 1050, 0.0, d), brillo(420, 1000, 380, "#ffffff", 0.6, 0.5, pulso=[0.2, 0.6])] + destellos([(400, 900), (560, 800)], 0.1),
             cam(1.0, 1.06, (520, 1050)), "corte", sfx=[(0.1, "brillo", -14)])


@v.plano(54, "medía unos ciento cuarenta y seis metros: una flecha la mide de la base a la punta")
def _(d):
    yb = SG - 10
    return P(CIELO, [BG("bg_giza"), pir("piramide_blanca", 480, 900),
                     flecha([[960, yb], [960, yb - 760]], 0.1, max(0.5, d * 0.5), ORO, 10, z=0.6), flecha([[960, yb - 760], [960, yb]], 0.1, max(0.5, d * 0.5), ORO, 10, z=0.6)],
             cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 146, max(0.6, d * 0.5), " M", tam=130, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "trazo", -18)])


@v.plano(61, "como un edificio de cincuenta pisos: el edificio sube a su lado, igual de alto")
def _(d):
    t = max(0.6, d * 0.5)
    return P(CIELO, [BG("bg_giza"), pir("piramide_blanca", 400, 900),
                     PZ("edificio", 900, SG, 790, z=0.5, pie=10, keys=[{"t": 0, "ey": 0.05, "y": SG - 790 * 0.05 / 2}, {"t": t, "ey": 1.0, "y": SG - 790 / 2, "ease": "salida"}]),
                     flecha([[60, SG - 770], [1040, SG - 770]], t, t + 0.4, "#ffffffcc", 5, disc=[20, 14], punta=False, z=0.6)],
             cam(1.0, 1.04, (560, 1050)), "corte", hud=[cap(0.1, d, "50 PISOS", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "subida", -18)])


@v.plano(67, "con más de dos millones de bloques: los bloques se apilan sin parar y la cifra corre")
def _(d):
    els = [BG("bg_giza"), pir("piramide_blanca", 540, 600, z=0.3)]
    for i in range(12):
        fila, col = divmod(i, 4)
        x, y = 240 + col * 200 + fila * 0, SG - 60 - fila * 140
        ti = 0.05 + i * min(0.08, d / 16)
        els.append(OB("bloque_blanco", x, y, 220, z=0.5 + fila * 0.01, keys=cae(ti, ti + 0.3, y - 300, y) + [{"t": 0, "op": 0}, {"t": ti, "op": 1}]))
    return P(CIELO, els, cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 2000000, max(0.6, d * 0.6), "", contar_prefijo="+", tam=110, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.2, "golpe", -20), (0.5, "golpe", -20), (0.8, "golpe", -20)])


@v.plano(74, "¿cuánto tiempo fue lo más alto del mundo?: la pirámide con una corona de luz y una interrogación")
def _(d):
    return P(["#4a2a6a", "#1a1020"], [BG("bg_amanecer"), pir("piramide_blanca", 540, 900, suelo=C.SUELO["bg_amanecer"], keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                     OB("trofeo", 540, 820, 180, z=0.6, keys=aparece(0.2, 0.4) + late(0.8, 2, 0.1))],
             cam(1.0, 1.06, (540, 950)), "corte", hud=[cap(0.15, d - 0.05, "¿CUÁNTO TIEMPO?", "#141414", "#ff3df2e6", 104, y=560)], sfx=[(0.2, "ding", -16)])


@v.plano(83, "casi cuatro mil años: una línea del tiempo larguísima que se dibuja y la cifra corre")
def _(d):
    sa = C.SUELO["bg_amanecer"]
    return P(["#4a2a6a", "#1a1020"], [BG("bg_amanecer"), pir("piramide_blanca", 300, 560, z=0.5, suelo=sa, keys=[{"t": 0, "x": 320}, {"t": d, "x": 280}]),
                     flecha([[560, sa - 60], [1040, sa - 60]], 0.05, max(0.6, d * 0.8), ORO, 10, z=0.6)],
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 3800, max(0.6, d * 0.6), " AÑOS", contar_prefijo="≈", tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "trazo", -18)])


@v.plano(87, "nadie construyó nada más alto hasta las catedrales de la Edad Media: la catedral sube y su aguja pasa la punta")
def _(d):
    t = max(0.7, d * 0.6)
    return P(CIELO, [BG("bg_giza"), pir("piramide_blanca", 360, 760),
                     PZ("catedral", 840, SG, 860, z=0.5, pie=20, keys=[{"t": 0, "y": SG + 500}, {"t": t, "y": SG - 860 / 2 + 20 / 1300 * 860, "ease": "salida"}]),
                     flecha([[40, SG - 640], [1040, SG - 640]], t, t + 0.4, "#ffffffcc", 5, disc=[20, 14], punta=False, z=0.6)],
             cam(1.0, 1.04, (560, 1050)), "corte", hud=[cap(0.2, d - 0.05, "EDAD MEDIA", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "rumor", -18), (t, "ding", -16)])


@v.plano(99, "en Inglaterra: la catedral de cerca, su aguja contra el cielo")
def _(d):
    return P(CIELO, [BG("bg_giza"), PZ("catedral", 540, SG + 200, 1300, z=0.5, pie=20, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}])],
             cam(1.0, 1.06, (540, 900)), "corte", hud=[cap(0.15, d - 0.05, "INGLATERRA", "#ffffff", "#c8301ee6", 110, y=560)], sfx=[(0.1, "ding", -20)])


@v.plano(101, "¿y dónde está la piedra blanca?: la pirámide de hoy y una interrogación que late")
def _(d):
    return P(CIELO, [BG("bg_giza"), pir("piramide_hoy", 540, 900, keys=[{"t": 0, "escala": 1.03}, {"t": d, "escala": 1.0}]),
                     OB("bloque_blanco", 860, 1200, 160, z=0.6, keys=[{"t": 0, "op": 1}, {"t": d * 0.5, "op": 1}, {"t": d, "op": 0, "y": 900}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¿DÓNDE ESTÁ?", "#141414", "#ff3df2e6", 110, y=560)], sfx=[(0.15, "pop", -18)])


@v.plano(107, "con los siglos la fueron arrancando: los bloques blancos salen volando de la pirámide, que se queda color arena")
def _(d):
    t = max(0.8, d * 0.7)
    els = [BG("bg_giza"), pir("piramide_hoy", 540, 900), pir("piramide_blanca", 540, 900, z=0.46, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0, "ease": "suave"}])]
    for i, (x0, y0, x1, y1) in enumerate(((380, 1080, -150, 700), (760, 1050, 1250, 700), (300, 1260, -150, 1500), (860, 1230, 1250, 1450), (540, 860, 900, 300))):
        ti = 0.1 + i * min(0.16, d / 8)
        els.append(OB("bloque_blanco", x0, y0, 170, z=0.6, keys=lanza(ti, ti + 0.6, (x0, y0), (x1, y1)) + [{"t": 0, "op": 0}, {"t": ti, "op": 1}, {"t": ti, "rot": 0}, {"t": ti + 0.6, "rot": 90}]))
    return P(CIELO, els, cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "ARRANCADA", "#ffffff", "#ff3d3de6", 120, y=560)],
             sfx=[(0.2, "golpe", -16), (0.45, "whoosh", -18), (0.7, "golpe", -18)])


@v.plano(113, "para levantar otros edificios: la ciudad medieval de cúpulas y alminares, con los bloques que llegan")
def _(d):
    els = [BG("bg_giza"), OB("ciudad_cairo", 540, SG - 320 + 20, 1080, z=0.45, keys=[{"t": 0, "y": SG - 300 + 80}, {"t": min(0.5, d * 0.4), "y": SG - 300, "ease": "salida"}])]
    for i, x in enumerate((240, 540, 840)):
        ti = 0.2 + i * 0.15
        els.append(OB("bloque_blanco", x, SG - 60, 160, z=0.6, keys=cae(ti, ti + 0.35, 600, SG - 60) + [{"t": 0, "op": 0}, {"t": ti, "op": 1}]))
    return P(CIELO, els, cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "OTROS EDIFICIOS", "#141414", "#ffd23fe6", 100, y=560)],
             sfx=[(0.4, "golpe", -18), (0.55, "golpe", -18), (0.7, "golpe", -18)])


@v.plano(117, "hoy queda el núcleo, unos ocho metros más bajo: la pirámide de hoy y, encima, la punta que le falta en fantasma")
def _(d):
    yb = SG - 900 / 2 + 70 / 860 * 900
    return P(CIELO, [BG("bg_giza"), pir("piramide_hoy", 540, 900), pir("piramide_blanca", 540, 900, z=0.46, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 0.0}, {"t": 0.7, "op": 0.35}]),
                     senala(512, yb - 380, 0.3, d - 0.05, 70, ROJO)],
             cam(1.1, 1.35, (520, 800)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 8, max(0.5, d * 0.5), " M", contar_prefijo="−", tam=130, color="#ffffff", capsula="#ff3d3de6", y=1120)], sfx=[(0.3, "senal", -18)])


@v.plano(126, "apenas sobreviven unas pocas piezas junto a la base: la cámara baja a la base y un anillo marca la franja blanca")
def _(d):
    return P(CIELO, [BG("bg_giza"), pir("piramide_hoy", 540, 900), senala(330, SG - 55, 0.3, d - 0.05, 90, ORO), *destellos([(300, SG - 60), (420, SG - 50)], 0.5, ancho=90)],
             cam(1.6, 1.75, (380, SG - 120)), "corte", hud=[cap(0.2, d - 0.05, "LAS ÚLTIMAS", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.3, "brillo", -16)])


@v.plano(135, "la pirámide que conocemos es su esqueleto: sobre la de hoy, la blanca aparece en fantasma y desaparece")
def _(d):
    return P(["#4a2a6a", "#1a1020"], [BG("bg_amanecer"), pir("piramide_hoy", 540, 900, suelo=C.SUELO["bg_amanecer"]),
                     pir("piramide_blanca", 540, 900, z=0.46, suelo=C.SUELO["bg_amanecer"], keys=[{"t": 0, "op": 0}, {"t": d * 0.4, "op": 0.5, "ease": "suave"}, {"t": d, "op": 0.0, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "ESQUELETO", "#ffffff", "#141414e6", 120, y=560)], sfx=[(0.2, "rumor", -18)], energia=0.4)


@v.plano(142, "¿lo sabías? (bucle): la pirámide vuelve a ser blanca y reluce como al principio")
def _(d):
    return P(CIELO, [BG("bg_giza"), pir("piramide_hoy", 540, 900, keys=[{"t": 0, "op": 1}, {"t": 0.4, "op": 0}]),
                     pir("piramide_blanca", 540, 900, z=0.46, keys=[{"t": 0, "op": 0}, {"t": 0.4, "op": 1}]), barrido(150, 700, 1000, 0.3, d)]
             + destellos([(420, 900), (600, 760)], 0.4),
             cam(1.0, 1.15, (540, 1000)), "corte", sfx=[(0.3, "brillo", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1050), y=560):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(19, "micro: 4.500 años")(micro(CIELO, lambda d: [BG("bg_giza"), pir("piramide_blanca", 540, 900)], "4.500", sfx="golpe", foco=(540, 900)))
v.plano(65, "micro: el edificio de cerca")(micro(CIELO, lambda d: [BG("bg_giza"), PZ("edificio", 540, SG, 1300, z=0.5, pie=10)], "50", cap_f="#2ff3ffe6", foco=(540, 900)))

golpes(v, n=7, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-a-03-piramide-blanca", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1211, "db": -13},
            claves=["blanca", "brillaba", "Pirámide", "Guiza", "arena", "cuatro", "quinientos", "Keops", "caliza", "Tura", "quince", "Nilo",
                    "pulieron", "sol", "ciento", "cuarenta", "cincuenta", "millones", "alto", "mil", "catedrales", "Inglaterra", "piedra",
                    "arrancando", "edificios", "núcleo", "ocho", "base", "esqueleto"],
            ep_extra={"sfx_bajo_voz": True})
