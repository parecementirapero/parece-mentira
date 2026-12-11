"""03 · Los vikingos no llevaban cuernos — VERSIÓN 2 con el ESTILO DEL VÍDEO LARGO, para resubir a TikTok (2026-12-11, Jorge).
Misma voz, mismos planos atados a las mismas palabras, mismo texto y música que `gen_03.py` (lote 2026-11-24-tarde).
Cambios: arranque más fuerte (el casco de cuernos ya enorme y en movimiento en el fotograma 0; en el «no» los cuernos
saltan con un chispazo hacia la cámara), escenario donde antes había paneles sobre fondo oscuro vacío (sala de museo con
peana y foco, fiordo de noche, escenario de ópera con la cantante), personas del sistema del vídeo largo (vikingos,
cantante de ópera y arqueólogo genéricos, de frente) posados en el suelo de cada fondo, y un final en bucle (los cuernos
vuelven al casco y el vídeo enlaza con el arranque).
Uso: python3 gen_03_v2.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.dont_write_bytecode = True
from comun_1124t import *  # noqa: E402,F401,F403
import ilus_1124t2  # noqa: E402  (v2: estilo del vídeo largo, 2026-12-11)

SVG = ilus_1124t2.generar(os.path.join(sys.argv[1], "_svg_lote"))
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
PAP = ["#f8eed8", "#e8d4b0"]
FIO = ["#8ac8ff", "#e8f4ff"]
NOC = ["#060a1e", "#142048"]
TEA = ["#1a0a10", "#2a1a2a"]
MUS = ["#0c121c", "#18222e"]
EXC = ["#a8d0f0", "#6a4626"]
TUR = ["#c8d2d6", "#5a4a2a"]
ROJO, ORO = "#c0392be6", "#ffd23fe6"
# suelo (y) de cada fondo vertical (ilus_1124t_v03)
SUELO = {"bg_fiordo": 1500, "bg_fiordo_noche": 1500, "bg_excavacion": 1500, "bg_teatro": 1460, "bg_turbera": 1480, "bg_museo_vik": 1384}
_DIM = {}


def dim(n):
    if n not in _DIM:
        t = open(os.path.join(SVG, n + ".svg")).read(400)
        m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', t)
        _DIM[n] = (float(m.group(1)), float(m.group(2)))
    return _DIM[n]


def PZ(n, x, suelo, alto, z=0.5, keys=None, pie=25, **k):
    """Pieza posada en el suelo: `alto` = altura en pantalla del lienzo; los pies (h - pie) caen en `suelo`."""
    w, h = dim(n)
    y = suelo - alto / 2 + pie / h * alto
    return IMG(n, ancho=alto * w / h, x=x, y=y, z=z, keys=keys or [], **k)


def flip(nombres, d, fps=10.0, base=None):
    """Fotogramas que se alternan con cambio seco (sin fundido)."""
    out, paso = [], 1.0 / fps
    for i, nm in enumerate(nombres):
        e = base(nm)
        ks, t, j, prev = [{"t": 0, "op": 1.0 if i == 0 else 0.0}], paso, 1, 1.0 if i == 0 else 0.0
        while t < d + paso:
            on = 1.0 if (j % len(nombres) == i) else 0.0
            ks += [{"t": round(t, 3), "op": prev, "ease": "lineal"}, {"t": round(t + 0.001, 3), "op": on, "ease": "lineal"}]
            prev = on
            t += paso
            j += 1
        e["keys"] = e.get("keys", []) + ks
        out.append(e)
    return out


# ---------------------------------------------------------------- piezas de la escena
# casco_cuernos / casco_sin: lienzo 900×620; cuernos (300×360) centrados en (190, 190) y (710, 190) del lienzo
def cuernos_pos(x, y, ancho):
    k = ancho / 900
    return (x + (190 - 450) * k, y + (190 - 310) * k), (x + (710 - 450) * k, y + (190 - 310) * k), 300 * k


def casco_rompe(x, y, ancho, t, d, z=0.5, vuelan=True):
    """Casco de disfraz ya en pantalla y moviéndose desde el fotograma 0; en el segundo t los cuernos saltan con un chispazo
    y salen volando hacia la cámara (se agrandan y giran), y el casco bota."""
    (cx1, cy), (cx2, _), w = cuernos_pos(x, y, ancho)
    casco = IMG("casco_sin", ancho=ancho, x=x, y=y, z=z,
                keys=[{"t": 0, "rot": -7, "y": y + 30, "escala": 1.0}, {"t": t * 0.55, "rot": 5, "y": y - 16, "ease": "suave"},
                      {"t": t, "rot": -2, "y": y, "escala": 1.0, "ease": "suave"}, {"t": t + 0.06, "escala": 0.93, "y": y + 30, "ease": "salida"},
                      {"t": t + 0.45, "escala": 1.0, "y": y, "rot": 0, "ease": "elastico"}, {"t": d, "rot": 2, "escala": 1.03}])

    def cuerno_k(cx, sx, rot_fin):
        ks = [{"t": 0, "x": cx, "y": cy + 30, "rot": -7, "op": 1, "escala": 1.0}, {"t": t * 0.55, "y": cy - 16, "rot": 5, "ease": "suave"},
              {"t": t, "x": cx, "y": cy, "rot": -2, "escala": 1.0, "ease": "suave"}]
        if vuelan:
            ks += [{"t": t + 0.55, "x": cx + sx * 560, "y": cy - 420, "rot": rot_fin, "escala": 1.9, "ease": "salida"},
                   {"t": t + 0.56, "op": 0}]
        return ks
    return [casco,
            IMG("cuerno", ancho=w, x=cx1, y=cy, z=z + 0.01, keys=cuerno_k(cx1, -1, -260)),
            IMG("cuerno_d", ancho=w, x=cx2, y=cy, z=z + 0.01, keys=cuerno_k(cx2, 1, 260)),
            brillo(cx1 + w * 0.15, cy + w * 0.35, w * 0.7, "#fff2c0", 0.9, z + 0.02, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.03, "op": 1}, {"t": t + 0.35, "op": 0}]),
            brillo(cx2 - w * 0.15, cy + w * 0.35, w * 0.7, "#fff2c0", 0.9, z + 0.02, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.03, "op": 1}, {"t": t + 0.35, "op": 0}])]


def casco_recupera(x, y, ancho, t, d, z=0.5):
    """Al revés (final en bucle): casco sin cuernos; en t los cuernos entran volando desde fuera y encajan con un golpe,
    y queda igual que en el fotograma 0 del vídeo."""
    (cx1, cy), (cx2, _), w = cuernos_pos(x, y, ancho)
    casco = IMG("casco_sin", ancho=ancho, x=x, y=y, z=z,
                keys=[{"t": 0, "rot": 3, "y": y}, {"t": t, "rot": 0, "y": y - 10, "ease": "suave"}, {"t": t + 0.05, "y": y + 26, "escala": 0.95, "ease": "salida"},
                      {"t": t + 0.4, "y": y + 30, "rot": -7, "escala": 1.0, "ease": "elastico"}, {"t": d, "y": y + 30, "rot": -7}])

    def cuerno_k(cx, sx, rot0):
        return [{"t": 0, "x": cx + sx * 620, "y": cy - 480, "rot": rot0, "escala": 1.9, "op": 0}, {"t": max(0.0, t - 0.5), "op": 0},
                {"t": max(0.0, t - 0.49), "op": 1}, {"t": t, "x": cx, "y": cy - 10, "rot": 0, "escala": 1.0, "ease": "entrada"},
                {"t": t + 0.05, "y": cy + 26, "ease": "salida"}, {"t": t + 0.4, "y": cy + 30, "rot": -7, "ease": "elastico"}, {"t": d, "y": cy + 30, "rot": -7}]
    return [casco, IMG("cuerno", ancho=w, x=cx1, y=cy, z=z + 0.01, keys=cuerno_k(cx1, -1, -260)),
            IMG("cuerno_d", ancho=w, x=cx2, y=cy, z=z + 0.01, keys=cuerno_k(cx2, 1, 260))]


def barco_lejos(x0=780, x1=700, d=2.0, ancho=300, y_agua=1250, z=0.2):
    """Drakkar pequeño navegando al fondo del fiordo (línea de flotación de la pieza en y≈575/700)."""
    w, h = dim("drakkar_c")
    s = ancho / w
    y = y_agua - 575 * s + h * s / 2
    return IMG("drakkar_c", ancho=ancho, x=x0, y=y, z=z, keys=[{"t": 0, "x": x0, "rot": -1.5}, {"t": d * 0.5, "rot": 1.5, "ease": "suave"}, {"t": d, "x": x1, "rot": -1, "ease": "suave"}])


def en_peana(n, ancho, base_frac, x=540, z=0.5, keys=None):
    """Pieza apoyada en la peana del museo: `base_frac` = fracción de la altura del lienzo donde está su punto más bajo."""
    w, h = dim(n)
    alto = ancho * h / w
    y = SUELO["bg_museo_vik"] - base_frac * alto + alto / 2
    return IMG(n, ancho=ancho, x=x, y=y, z=z, keys=keys or [])


def museo(foco=0.0):
    """Sala del museo con el foco que se enciende sobre la peana en `foco` s."""
    return [BG("bg_museo_vik"), brillo(540, 1150, 520, "#ffe8c0", 0.35, 0.3, keys=[{"t": 0, "op": 0 if foco else 1}, {"t": foco, "op": 0 if foco else 1}, {"t": foco + 0.12, "op": 1}])]


GJ_BASE = 664 / 720      # punto más bajo del casco de Gjermundbu (la nariz)
VK_BASE = 560 / 700      # borde inferior del casco de Veksø


def gj(ancho=700, keys=None, z=0.5): return en_peana("casco_gjermundbu", ancho, GJ_BASE, z=z, keys=keys)
def vk(ancho=820, keys=None, z=0.5): return en_peana("casco_vekso", ancho, VK_BASE, z=z, keys=keys)


def gj_y(ancho, fy):
    """y en pantalla de la fracción fy (0 = arriba) del lienzo del casco de Gjermundbu puesto en la peana."""
    alto = ancho * 720 / 800
    return SUELO["bg_museo_vik"] - GJ_BASE * alto + fy * alto


def respira(d, amp=0.012, periodo=1.6):
    """Respiración de una persona quieta (sube y baja un pelo la escala en y)."""
    ks, t, s = [], 0.0, 1
    while t <= d + 0.01:
        ks.append({"t": round(t, 3), "ey": 1 + s * amp, "ease": "suave"})
        t += periodo / 2
        s = -s
    return ks


# ---------------------------------------------------------------- planos
@v.plano(0, "gancho: el casco de cuernos, enorme y ya moviéndose; en el «no» los cuernos saltan con un chispazo hacia la cámara")
def _(d):
    t_no = max(0.35, v.w(2) - v.w(0))
    return P(FIO, [BG("bg_fiordo"), barco_lejos(800, 700, d), *casco_rompe(540, 1060, 820, t_no, d)],
             cam(1.25, 1.0, (540, 1000), (540, 1020), temblor=2), vineta=0.4, hud=[BANDA()],
             sfx=[(0.0, "whoosh", -12), (max(0.0, t_no - 0.03), "zap", -10), (t_no, "impacto", -12), (t_no + 0.08, "whoosh", -14)])


@v.plano(5, "ese casco es un invento: el vikingo de los cuernos en la orilla y el sello INVENTO")
def _(d):
    return P(FIO, [BG("bg_fiordo"), barco_lejos(820, 760, d),
                   PZ("vikingo_cuernos", 540, SUELO["bg_fiordo"], 1020, keys=arranque(540, 1015, d, "abajo", 180, 10) + respira(d))],
             cam(1.0, 1.08, (540, 900)), "corte",
             hud=[BANDA(), {**rotulo(0.5, d - 0.03, "INVENTO", tam=130, color="#ffffff", capsula=ROJO, y=1170), "rot": -8}], sfx=[(0.5, "impacto", -16)])


@v.plano(10, "el único casco vikingo casi completo que se conoce: se enciende el foco del museo sobre el casco real")
def _(d):
    return P(MUS, museo(0.1) + [gj(700, keys=aparece(0.1) + late(1.2, 1, 0.05))],
             cam(1.0, 1.08, (540, 1100)), "corte", hud=[rotulo(0.4, d - 0.05, "EL ÚNICO CASI COMPLETO", tam=72, color="#141414", capsula=ORO, y=560)],
             sfx=[(0.08, "golpe", -18), (0.15, "brillo", -18)])


@v.plano(19, "apareció en Noruega: un barco vikingo navega por el fiordo")
def _(d):
    w, h = dim("drakkar_c")
    s = 820 / w
    y = 1270 - 575 * s + h * s / 2
    return P(FIO, [BG("bg_fiordo"), IMG("drakkar_c", ancho=820, x=300, y=y, z=0.5, keys=[{"t": 0, "x": 330, "rot": -3}, {"t": d * 0.5, "rot": 3, "ease": "suave"}, {"t": d, "x": 640, "rot": -2, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1100)), "desenfoque", hud=[BANDA(), rotulo(0.2, d - 0.05, "NORUEGA", tam=110, color="#ffffff", capsula="#2a5ae8e6", y=560)], sfx=[(0.1, "ola", -22)])


@v.plano(22, "en mil novecientos cuarenta y tres: excavación, el arqueólogo cava y el año corre")
def _(d):
    S = SUELO["bg_excavacion"]
    arq = flip(["arqueologo_a", "arqueologo_b"], d, 2.6, base=lambda n: PZ(n, 700, S, 1000, z=0.5))
    return P(EXC, [BG("bg_excavacion"), *arq, polvo("#6a3e1e", 26, (560, 1300, 1000, 1500), 3)],
             cam(1.0, 1.05, (600, 1050)), "corte",
             hud=[BANDA(), contador(0.05, d - 0.03, 1900, 1943, 0.6, miles=False, tam=170, color="#141414", capsula="#ffffffe6", x=330, y=700)],
             sfx=[(0.38, "golpe", -18), (1.15, "golpe", -18), (1.92, "golpe", -18)])


@v.plano(28, "el casco de Gjermundbu: el casco sale de la tierra y el arqueólogo se sorprende")
def _(d):
    S = SUELO["bg_excavacion"]
    return P(EXC, [BG("bg_excavacion"), PZ("arqueologo_sorpresa", 860, S, 960, z=0.48, keys=respira(d)),
                   IMG("casco_gjermundbu", ancho=560, x=470, y=1300, z=0.5, keys=[{"t": 0, "y": 1600, "op": 0.0}, {"t": 0.1, "op": 1}, {"t": d * 0.6, "y": 1300, "ease": "salida"}]),
                   polvo("#6a3e1e", 30, (300, 1400, 660, 1560), 4),
                   brillo(470, 1300, 360, "#fff4c8", 0.0, 0.45, keys=[{"t": d * 0.5, "op": 0}, {"t": d * 0.8, "op": 1}])],
             cam(1.0, 1.08, (560, 1200)), "corte", hud=[BANDA(), rotulo(0.3, d - 0.05, "GJERMUNDBU", tam=110, color="#141414", capsula=ORO, y=560)],
             sfx=[(0.1, "rumor", -20), (d * 0.6, "brillo", -18)])


@v.plano(32, "es de hierro: primer plano del metal con óxido en la peana")
def _(d):
    return P(MUS, museo() + [gj(780)], cam(1.3, 1.45, (540, gj_y(780, 0.35))), "corte",
             hud=[rotulo(0.3, d - 0.05, "HIERRO", tam=130, color="#141414", capsula="#c8ccd8e6", y=560)], sfx=[(0.2, "golpe", -18)])


@v.plano(35, "redondo: anillo alrededor de la cúpula")
def _(d):
    y0, y1, ys = gj_y(780, 0.14), gj_y(780, 0.3), gj_y(780, 0.64)
    return P(MUS, museo() + [gj(780, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}]),
                             flecha([[270, ys], [300, y1], [540, y0 - 10], [780, y1], [810, ys]], 0.1, min(0.8, d - 0.1), CIAN, 12, punta=False, z=0.6)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[rotulo(0.05, d - 0.02, "REDONDO", tam=110, color="#141414", capsula="#7df9ffe6", y=560)], sfx=[(0.1, "roce", -20)])


@v.plano(36, "con una protección para los ojos y la nariz: zoom a la gafa del casco")
def _(d):
    yo = gj_y(780, 0.76)
    return P(MUS, museo() + [gj(780), senala(540, yo, 0.4, d - 0.05, 230, AMBAR)],
             cam(1.0, 1.4, (540, 1050), (540, yo)), "corte", hud=[rotulo(0.5, d - 0.05, "OJOS Y NARIZ", tam=100, color="#141414", capsula="#ffe93de6", y=560)], sfx=[(0.4, "ding", -20)])


@v.plano(45, "ni un solo cuerno: en la excavación, un cuerno intenta pegarse al casco y se tacha")
def _(d):
    yc = 1180
    return P(EXC, [BG("bg_excavacion"), IMG("casco_gjermundbu", ancho=600, x=540, y=1290, z=0.5, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 2}]),
                   IMG("cuerno", ancho=230, x=330, y=yc - 40, z=0.6, keys=[{"t": 0, "x": -100, "y": yc - 300, "rot": -40}, {"t": 0.4, "x": 330, "y": yc - 40, "rot": 0, "ease": "salida"},
                                                                             {"t": 0.75, "op": 1}, {"t": 0.95, "op": 0.35}]),
                   *tacha(330, yc - 40, 0.5, 130)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[BANDA(), rotulo(0.3, d - 0.05, "NI UNO", tam=130, color="#ffffff", capsula=ROJO, y=560)], sfx=[(0.5, "zap", -16)])


@v.plano(49, "y en una batalla: dos vikingos frente a frente en la orilla")
def _(d):
    S = SUELO["bg_fiordo"]
    return P(FIO, [BG("bg_fiordo"), barco_lejos(560, 520, d, 260),
                   PZ("vikingo", 300, S, 940, keys=[{"t": 0, "x": 200}, {"t": d, "x": 300, "ease": "suave"}]),
                   PZ("vikingo_cuernos", 780, S, 940, z=0.51, keys=[{"t": 0, "x": 880}, {"t": d, "x": 780, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[BANDA()], sfx=[(0.1, "whoosh", -20)])


@v.plano(53, "unos cuernos serían más un estorbo que una ayuda: el de los cuernos se engancha y se tambalea")
def _(d):
    S = SUELO["bg_fiordo"]
    return P(FIO, [BG("bg_fiordo"), barco_lejos(520, 480, d, 260), PZ("vikingo", 300, S, 940, keys=respira(d)),
                   PZ("vikingo_cuernos", 780, S, 940, z=0.51, keys=[{"t": 0, "rot": 0}, {"t": 0.4, "rot": 10, "ease": "golpe"}, {"t": 0.9, "rot": -5, "ease": "elastico"}, {"t": d, "rot": 0}]),
                   senala(780, 760, 0.3, d - 0.05, 150, "#ff3d3d")],
             cam(1.0, 1.06, (540, 1050), temblor=3), "corte", hud=[BANDA(), rotulo(0.3, d - 0.05, "ESTORBO", tam=120, color="#ffffff", capsula=ROJO, y=560)], sfx=[(0.35, "golpe", -16)])


@v.plano(62, "¿entonces de dónde salen?: el casco de cuernos gira, solo, en el fiordo de noche")
def _(d):
    return P(NOC, [BG("bg_fiordo_noche"), IMG("casco_cuernos", ancho=800, x=540, y=1080, z=0.5, keys=[{"t": 0, "rot": -8, "y": 1100}, {"t": d, "rot": 8, "y": 1060, "ease": "suave"}]),
                   brillo(540, 1080, 500, "#9fc4ff", 0.3, 0.06)],
             cam(1.0, 1.08, (540, 1050)), "corte", hud=[amarillo(0.1, d - 0.05, "¿DE DÓNDE?", y=560, tam=130, color=AMBAR)], sfx=[(0.05, "impacto", -18)])


@v.plano(66, "de la ópera: se enciende el foco y aparece la cantante en el escenario")
def _(d):
    S = SUELO["bg_teatro"]
    return P(TEA, [BG("bg_teatro"), brillo(540, 1150, 420, "#fff4c8", 0.0, 0.3, keys=[{"t": 0, "op": 0}, {"t": 0.5, "op": 1}]),
                   PZ("cantante_alas", 540, S, 1000, keys=aparece(0.3) + respira(d))],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[rotulo(0.3, d - 0.05, "LA ÓPERA", tam=120, color="#141414", capsula=ORO, y=560)], sfx=[(0.2, "brillo", -18)])


@v.plano(69, "en mil ochocientos setenta y seis: el año corre sobre el escenario, la cantante canta")
def _(d):
    S = SUELO["bg_teatro"]
    return P(TEA, [BG("bg_teatro"), brillo(540, 1150, 420, "#fff4c8", 0.3, 0.3, pulso=[0.1, 0.4]),
                   PZ("cantante_alas", 540, S, 900, keys=respira(d) + [{"t": 0, "rot": -1}, {"t": d, "rot": 1.5, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[contador(0.05, d - 0.03, 1850, 1876, 0.6, miles=False, tam=180, color="#141414", capsula="#ffffffe6", y=660)], sfx=[(0.1, "tic", -18)])


@v.plano(75, "se estrenó El anillo del nibelungo, de Wagner: en el escenario, un anillo dorado brillando entre los dos cantantes")
def _(d):
    S = SUELO["bg_teatro"]
    anillo = {"tipo": "forma", "forma": "elipse", "ancho": 300, "alto": 300, "relleno": "#ffffff", "op_relleno": 0, "grosor": 34, "borde": "#ffc83a", "x": 540, "y": 1000, "z": 0.55,
              "keys": aparece(0.2) + [{"t": 0.6, "rot": 0}, {"t": d, "rot": 30}]}
    return P(TEA, [BG("bg_teatro"), PZ("vikingo_cuernos", 220, S, 760, z=0.45, keys=respira(d)), PZ("cantante_alas", 860, S, 760, z=0.45, keys=respira(d, periodo=1.9)),
                   anillo, brillo(540, 1000, 260, "#ffd23f", 0.6, 0.5, pulso=[0.2, 0.6])],
             cam(1.0, 1.08, (540, 1050)), "corte", hud=[rotulo(0.4, d - 0.05, "EL ANILLO DEL NIBELUNGO", tam=66, color="#141414", capsula=ORO, y=560)], sfx=[(0.2, "ding", -18)])


@v.plano(83, "y el diseñador Carl Emil Doepler: el lápiz dibuja el boceto")
def _(d):
    return P(PAP, [BG("bg_papel"), IMG("boceto", ancho=640, x=540, y=1050, z=0.5, keys=aparece(0.0)),
                   IMG("lapiz", ancho=420, x=600, y=900, z=0.6, keys=[{"t": 0, "x": 520, "y": 820, "rot": -30}, {"t": d * 0.3, "x": 680, "y": 900, "rot": -25}, {"t": d * 0.6, "x": 560, "y": 980, "rot": -35}, {"t": d, "x": 700, "y": 1060, "rot": -28}])],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[BANDA(), rotulo(0.4, d - 0.05, "EL DISEÑADOR", tam=100, color="#ffffff", capsula="#2a5ae8e6", y=560)], sfx=[(0.2, "roce", -18), (0.8, "roce", -18)])


@v.plano(89, "vistió a los guerreros con cascos con cuernos: el vikingo con cuernos entra en el escenario")
def _(d):
    S = SUELO["bg_teatro"]
    return P(TEA, [BG("bg_teatro"), brillo(540, 1150, 420, "#fff4c8", 0.4, 0.3),
                   PZ("vikingo_cuernos", 540, S, 1000, keys=[{"t": 0, "x": 1300}, {"t": 0.5, "x": 540, "ease": "salida"}, {"t": d, "x": 520}])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[rotulo(0.4, d - 0.05, "CUERNOS", tam=120, color="#141414", capsula="#fff0d0e6", y=560)], sfx=[(0.1, "whoosh", -20)])


@v.plano(97, "y alas: entra la cantante con alas")
def _(d):
    S = SUELO["bg_teatro"]
    return P(TEA, [BG("bg_teatro"), PZ("vikingo_cuernos", 330, S, 880), PZ("cantante_alas", 760, S, 880, z=0.51, keys=aparece(0.0))],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[amarillo(0.05, d - 0.02, "¡Y ALAS!", y=560, tam=120, color="#ffffff")], sfx=[(0.05, "pop", -16)])


@v.plano(99, "y la imagen se quedó para siempre: una fila de vikingos con cuernos que se multiplica en la orilla")
def _(d):
    S = SUELO["bg_fiordo"]
    els = []
    for k, (x, fila) in enumerate(((540, 0), (300, 1), (780, 1), (100, 2), (980, 2))):
        alto = (760, 640, 640, 540, 540)[k]
        els.append(PZ("vikingo_cuernos", x, S - fila * 40, alto, z=0.5 - fila * 0.01, keys=aparece(0.15 * k)))
    return P(FIO, [BG("bg_fiordo"), barco_lejos(760, 700, d, 240), *els], cam(1.0, 1.06, (540, 1100)), "corte",
             hud=[BANDA(), rotulo(0.5, d - 0.05, "PARA SIEMPRE", tam=110, color="#141414", capsula=ORO, y=560)],
             sfx=[(0.15 * k, "pop", -22) for k in range(5)])


@v.plano(106, "lo más curioso es que sí existen cascos con cuernos: fogonazo y casco de bronce en el museo")
def _(d):
    return P(MUS, museo(0.3) + [vk(820, keys=aparece(0.3) + late(1.2, 1, 0.05) + [{"t": 1.6, "rot": 0}, {"t": d, "rot": 2.5, "ease": "suave"}]),
                                brillo(540, 1080, 450, "#ffc83a", 0.4, 0.4, pulso=[0.2, 0.6])],
             cam(1.0, 1.1, (540, 1100)), "corte", hud=[amarillo(0.2, d - 0.05, "¡SÍ EXISTEN!", y=560, tam=120, color=AMBAR)],
             sfx=[(0.05, "subida", -20, {"dur": 0.3}), (0.3, "impacto", -16), (1.2, "brillo", -20), (2.6, "ding", -22)])


@v.plano(118, "los de Veksø, en Dinamarca: el casco sale de la turbera")
def _(d):
    return P(TUR, [BG("bg_turbera"), IMG("casco_vekso", ancho=620, x=540, y=1170, z=0.5, keys=[{"t": 0, "y": 1440, "op": 0.4}, {"t": d * 0.7, "y": 1170, "op": 1, "ease": "salida"}]),
                   polvo("#a8b870", 20, (300, 1250, 780, 1420), 4)],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[BANDA(), rotulo(0.3, d - 0.05, "VEKSØ · DINAMARCA", tam=86, color="#ffffff", capsula=ROJO, y=560)], sfx=[(0.2, "agua", -22)])


@v.plano(123, "pero son de hace unos tres mil años: la cuenta de años corre sobre el casco en el museo")
def _(d):
    return P(MUS, museo() + [vk(700, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[contador(0.1, d - 0.03, 0, 3000, min(1.2, d * 0.6), " AÑOS", tam=130, color="#141414", capsula=ORO, y=600)],
             sfx=[(0.1, "subida", -22, {"dur": 1.0})])


@v.plano(131, "de la Edad del Bronce: el casco brilla dorado, de cerca")
def _(d):
    return P(MUS, museo() + [vk(860, keys=late(0.2, 1, 0.05)), brillo(540, 1060, 420, "#ffc83a", 0.6, 0.45, pulso=[0.2, 0.6])],
             cam(1.15, 1.3, (540, 1080)), "corte", hud=[rotulo(0.2, d - 0.05, "EDAD DEL BRONCE", tam=90, color="#141414", capsula="#e8b860e6", y=560)], sfx=[(0.2, "brillo", -18)])


@v.plano(136, "más de mil quinientos años antes de los vikingos: línea del tiempo del casco de bronce al vikingo")
def _(d):
    return P(PAP, [BG("bg_papel"), IMG("casco_vekso", ancho=380, x=250, y=920, z=0.5, keys=aparece(0.0)),
                   PZ("vikingo", 830, 1140, 560, keys=aparece(d * 0.55)),
                   flecha([[200, 1180], [880, 1180]], 0.3, d * 0.55, "#c0392b", 14, z=0.55)],
             cam(1.0, 1.04, (540, 1000)), "corte",
             hud=[BANDA(), rotulo(0.2, d - 0.05, "≈900 a. C.", tam=64, color="#141414", capsula="#e8b860e6", x=260, y=1250),
                  rotulo(d * 0.55, d - 0.05, "793 d. C.", tam=64, color="#ffffff", capsula="#3a6a4ae6", x=700, y=1250),
                  rotulo(0.4, d - 0.05, "+1.500 AÑOS", tam=110, color="#ffffff", capsula=ROJO, y=560)], sfx=[(0.3, "whoosh", -20), (d * 0.55, "pop", -18)])


@v.plano(145, "¿qué otro mito quieres que desmonte?: los cuernos vuelven volando al casco (bucle con el arranque)")
def _(d):
    t = max(0.8, d * 0.55)
    return P(FIO, [BG("bg_fiordo"), barco_lejos(700, 800, d), *casco_recupera(540, 1060, 820, t, d)], cam(1.0, 1.06, (540, 1020)), "corte",
             hud=[BANDA(), rotulo(0.2, d - 0.05, "¿OTRO MITO?", tam=110, color="#ffffff", capsula=ROJO, y=560)], sfx=[(t - 0.4, "whoosh", -16), (t, "golpe", -14)])


v.construir("2026-11-24-tarde-03-vikingos-cuernos", version=2, bucle=0.35, musica={"generar": "curiosidad", "semilla": 324, "db": -13},
            claves=["vikingos", "cuernos", "invento", "casco", "Noruega", "Gjermundbu", "hierro", "redondo", "ojos", "nariz", "batalla", "estorbo",
                    "ópera", "Wagner", "Doepler", "alas", "Veksø", "Dinamarca", "Bronce"])
