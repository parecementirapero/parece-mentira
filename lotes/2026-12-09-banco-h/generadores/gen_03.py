"""03 · POV: recibes esta señal (la señal Wow!, 1977) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-h.
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import math, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209h as C  # noqa: E402
from comun_1209h import *  # noqa: E402,F401,F403
import ilus_1209h  # noqa: E402

SVG = ilus_1209h.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
NOCHE = ["#03040e", "#24306a"]
SALA = ["#1a1814", "#06060a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
TINTA = "#d0201e"
S = C.SUELO["bg_campo_noche"]


def campo():
    return BG("bg_campo_noche")


def elipse(cx, cy, rx, ry, n=28, vueltas=1.08, a0=-100):
    """Puntos de un óvalo hecho a mano (se pasa un poco del inicio, como un trazo con rotulador)."""
    return [[round(cx + rx * math.cos(math.radians(a0 + 360 * vueltas * k / n)), 1),
             round(cy + ry * math.sin(math.radians(a0 + 360 * vueltas * k / n)) + 6 * math.sin(k * 0.7), 1)] for k in range(n + 1)]


def hoja(x, y, ancho, keys=None, z=0.5):
    return OB("hoja_impresa", x, y, ancho, z=z, keys=keys or [])


def col_hoja(x, y, ancho):
    """Centro de la columna 6EQUJ5 en pantalla para una hoja centrada en (x, y) de ese ancho."""
    s = ancho / 760
    return x + (300 - 380) * s, y + (850 - 850) * s, s


def marca(x, y, ancho, t_circ, t_wow, d, wow=True):
    """El óvalo rojo que se dibuja alrededor de la columna y el «Wow!» al lado."""
    cx, cy, s = col_hoja(x, y, ancho)
    els = [flecha(elipse(cx, cy, 62 * s, 175 * s), t_circ, t_circ + 0.45, TINTA, 9, punta=False, z=0.7)]
    if wow:
        els.append(OB("wow_tinta", cx + 260 * s, cy - 40 * s, 330 * s, z=0.72, keys=[{"t": 0, "op": 0, "escala": 0.6}, {"t": t_wow, "op": 0, "escala": 0.6},
                                                                               {"t": t_wow + 0.25, "op": 1, "escala": 1.0, "ease": "elastico"}, {"t": d, "rot": -3}]))
    return els


@v.plano(0, "gancho POV: el papel sale de la impresora hacia ti, un óvalo rojo rodea 6EQUJ5 y aparece «Wow!»")
def _(d):
    x, y, a = 540, 980, 700
    return P(SALA, [BG("bg_oficina_gris"), BANDA(), brillo(540, 700, 600, "#fff1d0", 0.35, 0.1),
                    OB("impresora", 540, 1560, 980, z=0.4, keys=tiembla(540, 1560, 0.0, 0.6, 3)),
                    hoja(x, y, a, keys=[{"t": 0, "y": y + 260, "rot": 1}, {"t": 0.55, "y": y, "rot": 0, "ease": "salida"}, {"t": d, "y": y - 30}], z=0.45),
                    {"tipo": "forma", "forma": "rect", "ancho": 1000, "alto": 260, "relleno": "#a8987a", "x": 540, "y": 1700, "z": 0.5}]
             + marca(x, y, a, 0.1, 0.55, d),
             cam(1.15, 1.0, (500, 1060)), vineta=0.6, sfx=[(0.0, "trazo", -14), (0.1, "trazo", -16), (0.55, "pop", -14), (0.2, "senal", -22)])


@v.plano(4, "es el 15 de agosto de 1977: noche de verano en el campo, con la fecha")
def _(d):
    return P(NOCHE, [campo(), polvo("#ffffff", 30, (0, 200, 1080, 1200), 3, "estrellas")],
             cam(1.0, 1.06, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 1970, 1977, max(0.8, d * 0.6), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "tictac", -22, {"dur": 0.8})])


@v.plano(15, "en Ohio, Estados Unidos: el campo llano y una luz en el horizonte")
def _(d):
    return P(NOCHE, [campo(), PZ("big_ear", 540, S + 10, 260, z=0.3, keys=aparece(0.05, 0.4)), brillo(540, S - 60, 200, "#ffd27a", 0.4, 0.25, pulso=[0.15, 0.7])],
             cam(1.0, 1.08, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "OHIO · EE. UU.", "#ffffff", "#c8301ee6", 100, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(19, "un radiotelescopio: el reflector enorme entra en plano")
def _(d):
    return P(NOCHE, [campo(), PZ("big_ear", 540, S + 40, 620, z=0.45, keys=[{"t": 0, "x": 900, "escala": 0.8}, {"t": min(0.6, d * 0.5), "x": 540, "escala": 1.0, "ease": "salida"}, {"t": d, "escala": 1.04}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "TELESCOPIO", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.05, "whoosh", -16)])


@v.plano(24, "del tamaño de tres campos de fútbol: tres campos verdes aparecen sobre el suelo de aluminio")
def _(d):
    els = [campo(), PZ("big_ear", 540, S + 40, 620, z=0.45)]
    for i, x in enumerate((260, 540, 820)):
        t0 = 0.1 + i * 0.15
        els += [{"tipo": "forma", "forma": "rect", "ancho": 250, "alto": 150, "relleno": "#3aa04a", "borde": "#ffffff", "grosor": 5, "x": x, "y": 1360, "z": 0.6,
                 "keys": [{"t": 0, "op": 0, "escala": 0.3}, {"t": t0, "op": 0, "escala": 0.3}, {"t": t0 + 0.25, "op": 0.85, "escala": 1.0, "ease": "elastico"}]},
                {"tipo": "forma", "forma": "rect", "ancho": 4, "alto": 150, "relleno": "#ffffff", "x": x, "y": 1360, "z": 0.61,
                 "keys": [{"t": 0, "op": 0}, {"t": t0 + 0.2, "op": 0}, {"t": t0 + 0.3, "op": 0.9}]}]
    return P(NOCHE, els, cam(1.0, 1.04, (540, 1250)), "corte", hud=[cap(0.15, d - 0.05, "3 CAMPOS", "#141414", "#5dff8ae6", 120, y=600)],
             sfx=[(0.15 + i * 0.15, "pop", -20) for i in range(3)])


@v.plano(28, "escucha el cielo: ondas que bajan de las estrellas al telescopio")
def _(d):
    return P(NOCHE, [campo(), PZ("big_ear", 540, S + 40, 640, z=0.45)] + ondas(540, 420, 0.05, d, 0.5, r1=300, color=CIAN, dur=1.0, ey=0.4),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "ESCUCHA", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "senal", -20)])


@v.plano(31, "de pronto, una señal fortísima: la pantalla salta con un pico enorme")
def _(d):
    t = min(0.35, d * 0.3)
    return P(SALA, [BG("bg_oficina_gris"), BANDA(), OB("pantalla_ruido", 540, 1100, 900, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                    OB("pantalla_pico", 540, 1100, 900, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}] + tiembla(540, 1100, t, t + 0.4, 10)),
                    brillo(540, 1000, 300, LIMA, 0.6, 0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}, {"t": t + 0.5, "op": 0.3}])],
             cam(1.0, 1.08, (540, 1050), temblor=2), "corte", hud=[cap(t, d - 0.05, "¡SEÑAL!", "#141414", "#5dff8ae6", 130, y=560)],
             sfx=[(t, "zap", -12), (t, "senal", -16)], energia=0.85)


@v.plano(36, "dura setenta y dos segundos: el pico sigue en pantalla mientras cuenta el reloj")
def _(d):
    return P(SALA, [BG("bg_oficina_gris"), BANDA(), OB("pantalla_pico", 540, 1150, 820, z=0.5, keys=late(0.1, 3, 0.05, 0.4))],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 72, max(0.7, d * 0.6), " SEGUNDOS", tam=100, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "tictac", -20, {"dur": 1.0})])


@v.plano(41, "lo que el telescopio podía mirar ese punto mientras la Tierra gira: la Tierra gira y su haz barre una estrella")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_azul", 540, 1450, 700, z=0.4, keys=[{"t": 0, "rot": -30}, {"t": d, "rot": 30}]),
                     flecha([[540, 1100], [540, 500]], 0.0, 0.01, "#7af0ff66", 40, punta=False, z=0.35),
                     brillo(700, 560, 60, "#ffffff", 0.9, 0.3, keys=[{"t": 0, "x": 860}, {"t": d, "x": 220}]),
                     brillo(540, 520, 140, CIAN, 0.6, 0.34, keys=[{"t": 0, "op": 0.2}, {"t": d * 0.5, "op": 1.0}, {"t": d, "op": 0.2}])],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "LA TIERRA GIRA", "#141414", "#2ff3ffe6", 100, y=600)], sfx=[(0.1, "whoosh", -20)])


@v.plano(54, "días después, el astrónomo la ve en el papel impreso: el astrónomo mira la hoja")
def _(d):
    return P(SALA, [BG("bg_oficina_gris"), BANDA(), OB("cara_astr77_mira", 540, 950, 1000, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                    hoja(540, 2050, 600, keys=[{"t": 0, "y": 2300, "rot": -8}, {"t": min(0.5, d * 0.4), "y": 2000, "rot": -4, "ease": "salida"}], z=0.55)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.02, d - 0.05, "DESPUÉS", "#ffffff", "#c8301ee6", 100, y=600)], sfx=[(0.1, "whoosh", -20)])


@v.plano(58, "Jerry Ehman: su cara de cerca, concentrado")
def _(d):
    return P(SALA, [BG("bg_oficina_gris"), BANDA(), OB("cara_astr77_mira", 540, 1150, 1150, z=0.45, keys=[{"t": 0, "x": 520}, {"t": d, "x": 560}])],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.05, d - 0.05, "JERRY EHMAN", "#141414", "#ffffffe6", 110, y=600)], sfx=[(0.05, "tic", -20)])


@v.plano(63, "en el papel impreso: la hoja de cerca con sus columnas de números")
def _(d):
    return P(SALA, [BG("bg_oficina_gris"), BANDA(), hoja(540, 1080, 1000, keys=[{"t": 0, "y": 1180}, {"t": d, "y": 1040, "ease": "suave"}])],
             cam(1.0, 1.06, (480, 1080)), "corte", sfx=[(0.1, "trazo", -22)])


@v.plano(66, "la rodea: el rotulador dibuja el óvalo rojo")
def _(d):
    return P(SALA, [BG("bg_oficina_gris"), BANDA(), hoja(540, 1080, 1000)] + marca(540, 1080, 1000, 0.05, 9, d, wow=False),
             cam(1.25, 1.35, (450, 1080)), "corte", sfx=[(0.05, "trazo", -14)])


@v.plano(69, "y escribe al lado «Wow!»: el Wow! aparece en tinta roja")
def _(d):
    return P(SALA, [BG("bg_oficina_gris"), BANDA(), hoja(540, 1080, 1000)] + marca(540, 1080, 1000, -1, 0.1, d),
             cam(1.15, 1.22, (560, 1060)), "corte", hud=[cap(0.3, d - 0.05, "WOW!", "#ffffff", "#d0201ee6", 140, y=560)], sfx=[(0.1, "trazo", -14), (0.3, "pop", -16)])


@v.plano(73, "¿y de dónde venía?: el cielo con una interrogación")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), brillo(540, 900, 90, "#ffffff", 0.7, 0.3, pulso=[0.2, 0.6])],
             cam(1.0, 1.08, (540, 900)), "corte", hud=[cap(0.05, d - 0.05, "¿DE DÓNDE?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.05, "pop", -18)])


@v.plano(77, "de la constelación de Sagitario: las estrellas se unen con líneas")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("sagitario", 540, 1050, 900, z=0.45, keys=aparece(0.05, 0.4) + [{"t": 0.5, "rot": 0}, {"t": d, "rot": 3}]),
                     senala(650, 990, 0.5, d - 0.05, 80, MAG)],
             cam(1.0, 1.06, (560, 1050)), "corte", hud=[cap(0.15, d - 0.05, "SAGITARIO", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "brillo", -18)])


@v.plano(82, "en la frecuencia del hidrógeno: el átomo de hidrógeno gira y emite ondas")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), {**OB("atomo_h", 540, 1080, 620, z=0.5, keys=aparece(0.0, 0.35)), "anim": {"girar": 60}}]
             + ondas(540, 1080, 0.2, d, 0.45, r1=420, color=CIAN, dur=0.9),
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "HIDRÓGENO", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.2, "senal", -20)])


@v.plano(87, "justo la que se escucha para buscar extraterrestres: una antena apunta al cielo y escucha")
def _(d):
    return P(NOCHE, [campo(), PZ("antena", 560, S + 120, 820, z=0.45, keys=[{"t": 0, "rot": -6}, {"t": min(0.6, d * 0.4), "rot": 0, "ease": "elastico"}])]
             + ondas(300, 500, 0.1, d, 0.5, r1=260, color=MAG, dur=1.0),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "EXTRATERRESTRES", "#141414", "#ff3df2e6", 90, y=600)], sfx=[(0.1, "senal", -18)])


@v.plano(95, "la buscaron durante años con otros telescopios: antenas que giran y años que pasan")
def _(d):
    return P(NOCHE, [campo(), PZ("antena", 300, S + 100, 620, z=0.4, keys=[{"t": 0, "rot": -10}, {"t": d, "rot": 8}]),
                     PZ("antena", 780, S + 140, 760, z=0.45, keys=[{"t": 0, "rot": 8}, {"t": d, "rot": -10}])],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 1977, 1999, max(0.8, d * 0.65), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "tictac", -22, {"dur": 1.0})])


@v.plano(102, "nunca se repitió: la pantalla solo muestra ruido y se tacha")
def _(d):
    return P(SALA, [BG("bg_oficina_gris"), BANDA(), OB("pantalla_ruido", 540, 1120, 900, z=0.5)] + tacha(540, 1120, 0.3, 200),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "NUNCA MÁS", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.3, "zap", -16)], energia=0.4)


@v.plano(105, "en 2024, un equipo propuso algo natural: el año y una nube de gas que aparece en el espacio")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("nube_hidrogeno", 540, 1150, 900, z=0.4, keys=[{"t": 0, "op": 0}, {"t": d, "op": 0.8}])],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 1977, 2024, max(0.8, d * 0.6), "", miles=False, tam=140, color="#141414", capsula="#5dff8ae6", y=600)],
             sfx=[(0.1, "brillo", -20)])


@v.plano(112, "algo natural: la nube de cerca, quieta y fría")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("nube_hidrogeno", 540, 1080, 1100, z=0.45, keys=[{"t": 0, "rot": 0, "escala": 1.0}, {"t": d, "rot": 4, "escala": 1.05}])],
             cam(1.0, 1.04, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "NATURAL", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "rumor", -22)])


@v.plano(114, "una nube fría de hidrógeno: azul oscura, en calma")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("nube_hidrogeno", 540, 1080, 1250, z=0.45, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -4}]),
                     polvo("#cfeaff", 30, (100, 700, 980, 1450), 5, "estrellas")],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "NUBE FRÍA", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "rumor", -20)])


@v.plano(119, "que brilló de golpe: la nube se enciende con un destello")
def _(d):
    t = min(0.3, d * 0.3)
    return P(NEGRO, [BG("bg_via_lactea"), OB("nube_hidrogeno", 540, 1080, 1250, z=0.45),
                     OB("nube_hidrogeno_on", 540, 1080, 1250, z=0.46, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1, "escala": 1.06, "ease": "golpe"}, {"t": d, "escala": 1.0}]),
                     brillo(540, 1080, 500, "#ffffff", 0.9, 0.5, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}, {"t": t + 0.4, "op": 0.2}])],
             cam(1.0, 1.08, (540, 1080), temblor=3), "corte", hud=[cap(t, d - 0.05, "¡FLASH!", "#141414", "#ffffffe6", 130, y=560)],
             sfx=[(t - 0.15, "subida", -16), (t, "impacto", -12)], energia=0.9)


@v.plano(123, "quizá por el estallido de una estrella muerta: la estrella lanza un chorro hacia la nube")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("nube_hidrogeno_on", 760, 1300, 700, z=0.4, keys=[{"t": 0, "op": 0.5}, {"t": d, "op": 1}]),
                     OB("magnetar", 320, 900, 560, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": 25}]),
                     flecha([[380, 980], [560, 1150], [720, 1280]], 0.3, 0.7, MAG, 12, z=0.6)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "ESTALLIDO", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.3, "zap", -16)])


@v.plano(131, "aún no está demostrado: la hoja con el Wow! y una interrogación")
def _(d):
    return P(SALA, [BG("bg_oficina_gris"), BANDA(), hoja(540, 1100, 820, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 2}]), brillo(540, 700, 500, "#fff1d0", 0.3, 0.1, pulso=[0.1, 1.2]),
                    polvo("#fff1d0", 20, (0, 400, 1080, 1500), 4)] + marca(540, 1100, 820, -1, -1, d),
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "SIN DEMOSTRAR", "#ffffff", "#ff3d3de6", 100, y=560)], sfx=[(0.1, "pop", -20)])


@v.plano(135, "¿tú qué crees que fue? (bucle): el papel vuelve a salir y el óvalo rojo rodea la señal")
def _(d):
    x, y, a = 540, 1080, 900
    return P(SALA, [BG("bg_oficina_gris"), BANDA(), hoja(x, y, a, keys=[{"t": 0, "y": 1300}, {"t": 0.5, "y": y, "ease": "salida"}])] + marca(x, y, a, 0.4, 0.8, d),
             cam(1.0, 1.12, (500, 1060)), "corte", hud=[cap(0.1, d - 0.05, "¿Y TÚ?", "#141414", "#5dff8ae6", 130, y=560)], sfx=[(0.4, "trazo", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(72, "micro: cara de sorpresa")(micro(SALA, lambda d: [BG("bg_oficina_gris"), BANDA(), OB("cara_astr77", 540, 1150, 1100, z=0.5, keys=late(0.02, 1, 0.06, 0.3))], sfx="pop", foco=(540, 950)))
v.plano(129, "micro: el estallido")(micro(NEGRO, lambda d: [BG("bg_via_lactea"), brillo(540, 1080, 500, MAG, 0.5, 0.3, pulso=[0.2, 0.3]), OB("magnetar", 540, 1080, 900, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 20}]), polvo("#ffffff", 30, (0, 300, 1080, 1700), 13, "estrellas")],
                                         sfx="zap"))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-h-03-senal-wow", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1239, "db": -13},
            claves=["POV", "señal", "agosto", "setenta", "Ohio", "radiotelescopio", "tres", "fútbol", "cielo", "fortísima", "dos", "segundos",
                    "Tierra", "Jerry", "Ehman", "rodea", "Wow", "dónde", "Sagitario", "hidrógeno", "extraterrestres", "años", "Nunca", "veinticuatro",
                    "natural", "nube", "fría", "golpe", "estrella", "muerta", "demostrado", "fue"],
            ep_extra={"sfx_bajo_voz": True})
