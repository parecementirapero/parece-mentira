"""02 · El ornitorrinco brilla con luz ultravioleta — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-k.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209k as C  # noqa: E402
from comun_1209k import *  # noqa: E402,F401,F403
import ilus_1209k  # noqa: E402

SVG = ilus_1209k.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
RIO = ["#060a1e", "#020612"]
OSCURO = ["#141428", "#06060e"]
NEGRO = ["#02030a", "#0a1030"]
MUSEO = ["#0a0818", "#06040e"]
CIAN, MAG, LIMA, ORO, ROJO, VIOLETA = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d", "#b070ff"
SM = C.SUELO["bg_museo_noche"]


def nada(base, x, y, ancho, d, keys=None, fps=4.0, z=0.5):
    """Ornitorrinco nadando: los dos fotogramas de la brazada alternados."""
    return flip([f"{base}_a", f"{base}_b"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


def haz(x, y, largo=760, abre=260, rot=0, z=0.45, keys=None, op=0.3):
    """Haz de luz violeta que sale de la linterna hacia la derecha."""
    return {"tipo": "forma", "forma": "poligono", "puntos": [[0, -26], [largo, -abre], [largo, abre], [0, 26]], "relleno": VIOLETA, "op_relleno": op,
            "desenfoque": 18, "x": x, "y": y, "z": z, "rot": rot, "keys": keys or []}


def linterna(x, y, ancho=420, z=0.6, keys=None):
    return OB("linterna_uv", x, y, ancho, z=z, keys=keys or [])


def cambia(a, b, x, y, ancho, t, z=0.5, keys=None, dur=0.3):
    """La pieza `a` pasa a ser `b` (se enciende el brillo) en el instante t."""
    k = list(keys or [])
    return [OB(a, x, y, ancho, z=z, keys=k + [{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + dur, "op": 0}]),
            OB(b, x, y, ancho, z=z + 0.01, keys=k + [{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + dur, "op": 1}])]


@v.plano(0, "gancho: el ornitorrinco nada de noche y su pelaje brilla verde azulado")
def _(d):
    return P(RIO, [BG("bg_rio_noche"), brillo(540, 1080, 520, "#38ffd8", 0.35, 0.4, pulso=[0.12, 0.8])]
             + nada("orni_uv", 540, 1060, 1020, d, keys=arranque(540, 1060, d, "derecha", 240, 60))
             + [polvo("#9affe8", 30, (0, 800, 1080, 1400), 2)],
             cam(1.04, 1.0, (540, 1060)), vineta=0.5, sfx=[(0.0, "whoosh", -14), (0.2, "brillo", -14), (0.3, "agua", -20)])


@v.plano(3, "con luz ultravioleta: la linterna violeta se enciende sobre el ornitorrinco marrón")
def _(d):
    t = min(0.4, d * 0.3)
    return P(MUSEO, [BG("bg_museo_noche"), haz(170, 1000, 900, 330, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}]), linterna(140, 1000, 380), OB("orni_a", 640, 1060, 900, z=0.5)],
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.15, d - 0.05, "ULTRAVIOLETA", "#ffffff", "#8a3affe6", 104, y=560)], sfx=[(t, "zap", -16)])


@v.plano(6, "se vuelve verde: bajo el haz, el ornitorrinco se enciende verde")
def _(d):
    return P(MUSEO, [BG("bg_museo_noche"), haz(170, 1000, 900, 330), linterna(140, 1000, 380), brillo(640, 1060, 460, "#38ffd8", 0.35, 0.45, pulso=[0.15, 0.5])]
             + cambia("orni_a", "orni_uv_a", 640, 1060, 900, 0.02, dur=0.15, keys=late(0.1, 1, 0.05)),
             cam(1.05, 1.12, (600, 1050)), "corte", hud=[cap(0.1, d - 0.05, "VERDE", "#141414", "#38ffd8e6", 130, y=560)], sfx=[(0.05, "brillo", -14)])


@v.plano(9, "su pelaje marrón absorbe esa luz: de cerca, el pelo marrón y flechas violetas que entran en él")
def _(d):
    els = [BG("bg_museo_noche"), OB("orni_a", 620, 1100, 1900, z=0.45, keys=[{"t": 0, "x": 640}, {"t": d, "x": 580, "ease": "suave"}])]
    els += [flecha([[80 + k * 120, 620], [260 + k * 160, 1000]], 0.05 + k * 0.12, 0.45 + k * 0.12, VIOLETA, 9, z=0.6) for k in range(4)]
    return P(MUSEO, els, cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.15, d - 0.05, "PELAJE MARRÓN", "#ffffff", "#6a4a30e6", 104, y=560)], sfx=[(0.1, "zap", -20)])


@v.plano(15, "que nuestros ojos no ven: un ojo humano que mira y no ve la luz (tachado)")
def _(d):
    t = min(0.5, d * 0.4)
    return P(OSCURO, [BG("bg_cerebro"), OB("ojo", 540, 1000, 700, z=0.5, keys=aparece(0.0, 0.3)), haz(-20, 1000, 300, 200, z=0.45, op=0.25)] + tacha(540, 1000, t, 200),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "NO LA VEMOS", "#141414", "#ffffffe6", 110, y=560)], sfx=[(t, "zap", -16)])


@v.plano(20, "y la devuelve verde azulada: flechas verdes salen del pelaje, que brilla")
def _(d):
    els = [BG("bg_museo_noche"), OB("orni_uv_a", 620, 1100, 1900, z=0.45, keys=[{"t": 0, "x": 580}, {"t": d, "x": 640, "ease": "suave"}]),
           brillo(540, 1100, 600, "#38ffd8", 0.35, 0.44, pulso=[0.15, 0.6])]
    els += [flecha([[260 + k * 160, 1000], [100 + k * 220, 660]], 0.05 + k * 0.12, 0.45 + k * 0.12, "#38ffd8", 9, z=0.6) for k in range(4)]
    return P(MUSEO, els, cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.15, d - 0.05, "VERDE AZULADO", "#141414", "#38ffd8e6", 104, y=560)], sfx=[(0.1, "brillo", -16)])


@v.plano(25, "lo descubrieron en dos mil veinte, casi por casualidad: el almacén del museo de noche, la cifra corre")
def _(d):
    return P(MUSEO, [BG("bg_museo_noche"), linterna(300, 1250, 360, keys=[{"t": 0, "rot": -10}, {"t": d, "rot": 10, "ease": "suave"}]),
                     haz(330, 1250, 700, 220, rot=-10, keys=[{"t": 0, "rot": -10}, {"t": d, "rot": 10, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2020, max(0.5, d * 0.45), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "tic", -18)])


@v.plano(34, "unos científicos estaban alumbrando: una científica con la linterna violeta en la mano")
def _(d):
    return P(MUSEO, [BG("bg_museo_noche"), OB("cient_neutra", 420, 1100, 900, z=0.5, keys=arranque(420, 1100, d, "izquierda", 120, 20)),
                     haz(760, 1240, 400, 200, z=0.58), linterna(700, 1240, 300, z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "CIENTÍFICOS", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "zap", -20)])


@v.plano(38, "ardillas voladoras: dentro de un cajón, una ardilla voladora bajo la luz")
def _(d):
    return P(MUSEO, [BG("bg_museo_noche"), OB("cajon", 540, 1080, 1000, z=0.4), OB("ardilla", 540, 1060, 640, z=0.5, keys=[{"t": 0, "escala": 0.97}, {"t": d, "escala": 1.03}]),
                     haz(-40, 900, 900, 380, rot=12, z=0.55, op=0.2)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "ARDILLAS", "#141414", "#ffffffe6", 120, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(42, "en un museo de Chicago: la ciudad de noche")
def _(d):
    return P(OSCURO, [BG("bg_ciudad"), polvo("#ffe6c0", 30, (0, 400, 1080, 1400), 8)],
             cam(1.0, 1.08, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "CHICAGO", "#ffffff", "#c8301ee6", 120, y=560)], sfx=[(0.1, "tic", -20)])


@v.plano(45, "porque brillan de color rosa: la ardilla planea y brilla rosa")
def _(d):
    return P(MUSEO, [BG("bg_museo_noche"), brillo(540, 1000, 480, "#ff6ad8", 0.35, 0.4, pulso=[0.15, 0.6]),
                     OB("ardilla_uv", 540, 1000, 900, z=0.5, keys=[{"t": 0, "x": 300, "y": 1200, "rot": -12}, {"t": d, "x": 700, "y": 900, "rot": 6, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "ROSA", "#ffffff", "#ff3df2e6", 140, y=560)], sfx=[(0.1, "brillo", -16)])


@v.plano(50, "por curiosidad, abrieron el cajón de al lado: un cajón sale del armario hacia nosotros")
def _(d):
    t = min(0.6, d * 0.45)
    return P(MUSEO, [BG("bg_museo_noche"), OB("cajon", 540, 1080, 1000, z=0.4, keys=[{"t": 0, "y": 1500, "escala": 0.6}, {"t": t, "y": 1080, "escala": 1.0, "ease": "salida"}]),
                     OB("orni_piel", 540, 1060, 330, z=0.5, keys=[{"t": 0, "y": 1460, "escala": 0.6, "rot": 90}, {"t": t, "y": 1060, "escala": 1.0, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "AL LADO", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.05, "whoosh", -18), (t, "golpe", -18)])


@v.plano(59, "y alumbraron un ornitorrinco: el haz violeta barre el ornitorrinco del cajón")
def _(d):
    return P(MUSEO, [BG("bg_museo_noche"), OB("cajon", 540, 1080, 1000, z=0.4), OB("orni_piel", 540, 1060, 330, z=0.5, keys=[{"t": 0, "rot": 90}]),
                     haz(-60, 760, 1000, 300, rot=25, z=0.55, keys=[{"t": 0, "rot": 10}, {"t": d, "rot": 35, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1060)), "corte", hud=[cap(0.15, d - 0.05, "ORNITORRINCO", "#141414", "#ffffffe6", 104, y=560)], sfx=[(0.1, "zap", -18)])


@v.plano(62, "también brillaba: el ornitorrinco del cajón se enciende verde")
def _(d):
    t = min(0.3, d * 0.25)
    return P(MUSEO, [BG("bg_museo_noche"), OB("cajon", 540, 1080, 1000, z=0.4), brillo(540, 1060, 420, "#38ffd8", 0.4, 0.45, keys=[{"t": 0, "op": 0}, {"t": t + 0.3, "op": 1}])]
             + cambia("orni_piel", "orni_piel_uv", 540, 1060, 330, t, keys=[{"t": 0, "rot": 90}]),
             cam(1.05, 1.15, (540, 1060)), "corte", hud=[cap(0.15, d - 0.05, "¡BRILLABA!", "#141414", "#38ffd8e6", 120, y=560)], sfx=[(t, "brillo", -12)])


@v.plano(64, "lo comprobaron con tres ejemplares de dos museos: tres ornitorrincos verdes en fila")
def _(d):
    els = [BG("bg_museo_noche"), OB("cajon", 540, 1080, 1000, z=0.4)]
    for i, x in enumerate((260, 540, 820)):
        ti = 0.05 + i * 0.18
        els.append(OB("orni_piel_uv", x, 1080, 260, z=0.5, keys=aparece(ti, 0.35)))
    return P(MUSEO, els, cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 3, max(0.4, d * 0.35), " EJEMPLARES", tam=110, color="#141414", capsula="#38ffd8e6", y=560)],
             sfx=[(0.1, "pop", -18), (0.28, "pop", -18), (0.46, "pop", -18)])


@v.plano(72, "y después otro equipo lo vio en Australia: en un río de noche, un ornitorrinco brilla bajo la linterna")
def _(d):
    return P(RIO, [BG("bg_rio_noche"), haz(1100, 1150, 600, 220, rot=180, z=0.45, op=0.22), *nada("orni_uv", 520, 1150, 820, d, keys=[{"t": 0, "x": 700}, {"t": d, "x": 380, "ease": "lineal"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "AUSTRALIA", "#ffffff", "#c8301ee6", 116, y=560)], sfx=[(0.1, "agua", -18)])


@v.plano(80, "¿y para qué le sirve? Nadie lo sabe: el ornitorrinco verde nada hacia la cámara entre estrellas")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), brillo(540, 1150, 500, "#38ffd8", 0.3, 0.4), *nada("orni_uv", 540, 1150, 1000, d, keys=[{"t": 0, "escala": 0.7}, {"t": d, "escala": 1.1, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "¿PARA QUÉ?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "agua", -20), (1.2, "rumor", -22)])


@v.plano(88, "quizá le ayuda a esconderse de animales que sí ven la luz ultravioleta: un ave rapaz vuela sobre el río y busca")
def _(d):
    return P(RIO, [BG("bg_rio_noche"), *nada("orni", 600, 1300, 700, d, keys=[{"t": 0, "x": 700}, {"t": d, "x": 520}], z=0.45),
                   OB("rapaz", 540, 760, 820, z=0.55, keys=[{"t": 0, "x": 1000, "y": 820, "rot": 8}, {"t": d, "x": 360, "y": 800, "rot": -4, "ease": "suave"}]),
                   flecha([[560, 860], [600, 1210]], 0.5, 0.9, ROJO, 6, disc=[16, 12], punta=True, z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "¿CAMUFLAJE?", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(101, "o quizá no sirve para nada: el ornitorrinco verde se aleja nadando, tranquilo")
def _(d):
    return P(RIO, [BG("bg_rio_noche"), *nada("orni_uv", 540, 1150, 900, d, keys=[{"t": 0, "x": 540, "escala": 1.0}, {"t": d, "x": 800, "escala": 0.8, "ease": "suave"}])],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "¿O NADA?", "#141414", "#ffffffe6", 120, y=560)], sfx=[(0.1, "agua", -20)])


@v.plano(107, "no es el único: un koala que brilla azul aparece en su rama")
def _(d):
    return P(MUSEO, [BG("bg_museo_noche"), brillo(540, 1000, 460, "#6ad8ff", 0.35, 0.4), OB("koala_uv", 540, 1000, 640, z=0.5, keys=arranque(540, 1000, d, "abajo", 160, 20))],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "NO ES ÚNICO", "#141414", "#ffd23fe6", 116, y=560)], sfx=[(0.1, "brillo", -16)])


@v.plano(111, "en dos mil veintitrés, un museo de Australia: los armarios del museo, la cifra corre")
def _(d):
    return P(MUSEO, [BG("bg_galeria"), OB("cajon", 540, 1150, 900, z=0.4, keys=[{"t": 0, "y": 1450}, {"t": min(0.5, d * 0.4), "y": 1150, "ease": "salida"}]),
                     OB("wombat", 540, 1130, 600, z=0.5, keys=[{"t": 0, "y": 1430}, {"t": min(0.5, d * 0.4), "y": 1130, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2023, max(0.5, d * 0.45), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "whoosh", -20)])


def celda(n, w=280, h=230):
    """Ancho para que la pieza quepa en una celda de la rejilla (w×h)."""
    a, b = C.dim(n)
    return min(w, h * a / b)


GRID = ["koala_uv", "wombat_uv", "murcielago_uv", "gato_blanco_uv", "ardilla_uv", "orni_uv_a", "koala_uv", "wombat_uv", "gato_blanco_uv"]


@v.plano(119, "revisó ciento veinticinco especies de mamíferos: una rejilla de animales que se van encendiendo")
def _(d):
    els = [BG("bg_museo_noche")]
    for i, n in enumerate(GRID):
        fila, col = divmod(i, 3)
        x, y = 220 + col * 320, 780 + fila * 270
        ti = 0.05 + i * min(0.12, d / 14)
        els.append(OB(n, x, y, celda(n), z=0.5, keys=aparece(ti, 0.3)))
    return P(MUSEO, els, cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 125, max(0.6, d * 0.55), " ESPECIES", tam=104, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.1, "pop", -18), (0.4, "pop", -18), (0.7, "pop", -18)])


@v.plano(125, "y todas brillaban algo: toda la rejilla late a la vez")
def _(d):
    els = [BG("bg_museo_noche"), brillo(540, 1060, 620, "#38ffd8", 0.3, 0.4, pulso=[0.2, 0.5])]
    for i, n in enumerate(GRID):
        fila, col = divmod(i, 3)
        x, y = 220 + col * 320, 780 + fila * 270
        els.append(OB(n, x, y, celda(n), z=0.5, keys=late(0.1, 2, 0.08, 0.35)))
    return P(MUSEO, els, cam(1.05, 1.12, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "TODAS", "#141414", "#38ffd8e6", 140, y=560)], sfx=[(0.1, "brillo", -14)])


def bicho(n, color, ancho=760, y=1050):
    def fn(d):
        return P(MUSEO, [BG("bg_museo_noche"), brillo(540, y, 460, color, 0.35, 0.4), OB(n, 540, y, ancho, z=0.5, keys=[{"t": 0, "escala": 0.6, "rot": -3}, {"t": 0.2, "escala": 1.0, "ease": "elastico"}, {"t": d, "rot": 3}])],
                 cam(1.0, 1.06, (540, y)), "corte", sfx=[(0.02, "pop", -16)])
    return fn


v.plano(129, "koalas: un koala azul de golpe")(bicho("koala_uv", "#6ad8ff", 560))
v.plano(130, "wombats: un wombat verde de golpe")(bicho("wombat_uv", "#7affc8", 820))
v.plano(131, "murciélagos: un murciélago naranja de golpe")(bicho("murcielago_uv", "#ffb05a", 760))


@v.plano(132, "hasta el pelo blanco de un gato: el gato blanco se ilumina bajo la linterna")
def _(d):
    t = min(0.5, d * 0.35)
    return P(MUSEO, [BG("bg_museo_noche"), haz(-40, 900, 900, 380, rot=8, z=0.45, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}]), linterna(40, 900, 300, z=0.6)]
             + cambia("gato_blanco", "gato_blanco_uv", 600, 1080, 600, t),
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.15, d - 0.05, "GATO BLANCO", "#141414", "#8ab8ffe6", 110, y=560)], sfx=[(t, "zap", -16), (t + 0.2, "brillo", -18)])


@v.plano(139, "¿qué otro animal crees que brilla? (bucle): el ornitorrinco verde vuelve a nadar como al principio")
def _(d):
    return P(RIO, [BG("bg_rio_noche"), brillo(540, 1080, 520, "#38ffd8", 0.35, 0.4, pulso=[0.12, 0.8])]
             + nada("orni_uv", 540, 1080, 1180, d, keys=[{"t": 0, "x": 860, "escala": 0.8}, {"t": d, "x": 600, "escala": 1.0, "ease": "suave"}]),
             cam(1.0, 1.1, (540, 1080)), "corte", hud=[cap(0.1, d * 0.85, "¿CUÁL MÁS?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "agua", -20)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1050), y=560):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 140, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(29, "micro: 2020")(micro(MUSEO, lambda d: [BG("bg_museo_noche"), OB("cajon", 540, 1080, 1000, z=0.4), OB("orni_piel_uv", 540, 1060, 330, z=0.5, keys=[{"t": 0, "rot": 90}])], "2020", sfx="golpe", foco=(540, 1060)))

golpes(v, n=7, deja=0.9, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-k-02-ornitorrinco-brilla", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1292, "db": -13},
            claves=["ornitorrinco", "brilla", "ultravioleta", "verde", "marrón", "ojos", "azulada", "veinte", "casualidad", "científicos",
                    "ardillas", "Chicago", "rosa", "cajón", "brillaba", "tres", "museos", "Australia", "sirve", "esconderse", "nada", "único",
                    "veintitrés", "ciento", "especies", "todas", "koalas", "wombats", "murciélagos", "gato"],
            ep_extra={"sfx_bajo_voz": True})
