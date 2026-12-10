"""02 · Los delfines duermen con medio cerebro — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-d.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import math, os, sys
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210d as C  # noqa: E402
from comun_1210d import *  # noqa: E402,F401,F403
import ilus_1210d  # noqa: E402

SVG = ilus_1210d.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
MAR = ["#062448", "#020a18"]
CLARO = ["#5aa8e0", "#031226"]
NEON = ["#0b0f24", "#1b1340"]
CASA = ["#1a1424", "#06040a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
AZUL_SUENO = "#7a8aff"
SM = C.SUELO["bg_mar_superficie"]
# el ojo del delfín en su lienzo (1400×560): (262, 312) → desplazamiento desde el centro (700, 280)
OJO = (262 - 700, 312 - 280)


def delfin(x, y, ancho, d, keys=None, z=0.5, fps=3.0, ojo=True):
    """Delfín nadando: la cola sube y baja (dos fotogramas, cambio seco)."""
    n = ("delfin_a", "delfin_b") if ojo else ("delfin_cierra_a", "delfin_cierra_b")
    return flip(list(n), d, fps, base=lambda nm: OB(nm, x, y, ancho, z=z, keys=list(keys or [])))


def ojo_en(x, y, ancho):
    s = ancho / 1400
    return x + OJO[0] * s, y + OJO[1] * s


def eeg(x0, x1, y, amp, periodo, t0, t1, color, ruido=0.0, z=0.7, g=7):
    """Onda cerebral que se dibuja de izquierda a derecha: lenta y alta (sueño) o rápida y baja (despierto)."""
    pts, n = [], int((x1 - x0) / 6)
    for k in range(n + 1):
        x = x0 + (x1 - x0) * k / n
        f = x / periodo * 2 * math.pi
        pts.append([round(x, 1), round(y + amp * math.sin(f) + ruido * math.sin(f * 3.7 + 1.3), 1)])
    return flecha(pts, t0, t1, color, g, punta=False, z=z)


def zzz(x, y, t0=0.1, z=0.7, ancho=170):
    return OB("zzz", x, y, ancho, z=z, keys=[{"t": 0, "op": 0}, {"t": t0, "op": 0, "y": y + 40}, {"t": t0 + 0.3, "op": 1}, {"t": t0 + 3, "y": y - 80, "ease": "suave"}])


def burbujas(x, y, sem=1):
    return {**polvo("#dff6ff", 18, (x - 120, y - 300, x + 120, y + 100), sem, "burbujas"), "vel": [0, -60]}


@v.plano(0, "gancho: un delfín enorme pasa nadando con el ojo que se cierra y otro que vigila; zzz")
def _(d):
    k = arranque(600, 1040, d, "derecha", 300, 60)
    ox, oy = ojo_en(600, 1040, 960)
    return P(MAR, [BG("bg_oceano"), burbujas(300, 900, 2)] + delfin(600, 1040, 960, d, k, fps=3.5)
             + [zzz(ox - 20, oy - 170, 0.15), brillo(540, 1060, 600, "#7ad8ff", 0.25, 0.3, pulso=[0.1, 1.2])],
             cam(1.05, 1.0, (560, 1080)), vineta=0.45, sfx=[(0.05, "agua", -14), (0.2, "whoosh", -18)])


@v.plano(4, "así descansa un delfín: el delfín nada despacio bajo los rayos de luz")
def _(d):
    k = [{"t": 0, "x": 820, "y": 1100}, {"t": d, "x": 460, "y": 1060, "ease": "lineal"}]
    return P(MAR, [BG("bg_oceano"), burbujas(700, 1000, 3)] + delfin(820, 1100, 1000, d, k, fps=2.2),
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "DELFÍN", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "agua", -18)])


def cerebro(n, d, keys=None):
    return [BG("bg_cerebro"), OB(n, 540, 1050, 860, z=0.5, keys=list(keys or [{"t": 0, "escala": 0.96}, {"t": d, "escala": 1.02, "ease": "suave"}]))]


@v.plano(8, "una mitad de su cerebro se queda dormida: el hemisferio izquierdo se apaga en azul y salen zzz")
def _(d):
    t = min(0.5, d * 0.3)
    return P(NEON, cerebro("cerebro_delfin", d)[:1]
             + [OB("cerebro_delfin", 540, 1050, 860, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.3, "op": 0}]),
                OB("cerebro_delfin_izq", 540, 1050, 860, z=0.49), zzz(360, 760, t + 0.2), brillo(360, 1050, 300, AZUL_SUENO, 0.4, 0.48)],
             cam(1.0, 1.05, (540, 1050)), "desenfoque", hud=[cap(t, d - 0.05, "DORMIDA", "#ffffff", "#3a4ad8e6", 120, y=600)], sfx=[(t, "brillo", -18)], energia=0.35)


@v.plano(16, "y la otra sigue despierta: el hemisferio derecho se enciende y late")
def _(d):
    return P(NEON, cerebro("cerebro_delfin_izq", d) + [brillo(720, 1050, 300, MAG, 0.55, 0.52, pulso=[0.25, 0.5]),
                                                     brillo(360, 1050, 280, AZUL_SUENO, 0.35, 0.48), zzz(360, 760, 0.0)],
             cam(1.05, 1.15, (680, 1050)), "corte", hud=[cap(0.1, d - 0.05, "DESPIERTA", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "zap", -18)])


@v.plano(21, "el ojo de la mitad despierta se queda abierto, vigilando: primer plano del ojo abierto del delfín")
def _(d):
    x, y, a = 900, 1100, 2400
    ox, oy = ojo_en(x, y, a)
    return P(MAR, [BG("bg_oceano")] + delfin(x, y, a, d, [{"t": 0, "x": x + 30}, {"t": d, "x": x - 30}], fps=2.0)
             + [senala(ox - 30, oy, 0.3, d - 0.05, 90, CIAN)],
             cam(1.0, 1.05, (ox, oy + 50)), "corte", hud=[cap(0.15, d - 0.05, "OJO ABIERTO", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.3, "pop", -18)])


@v.plano(33, "¿por qué tanto lío?: el delfín se para y da media vuelta")
def _(d):
    return P(MAR, [BG("bg_oceano"), burbujas(540, 1100, 5),
                   OB("delfin_a", 540, 1080, 1100, z=0.5, keys=[{"t": 0, "ex": 1, "rot": 0}, {"t": d * 0.5, "ex": -1, "rot": -8, "ease": "suave"}, {"t": d, "ex": -1, "rot": 4}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "¿POR QUÉ?", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(37, "un delfín no respira solo, como nosotros: una persona duerme y respira sola, el pecho sube y baja")
def _(d):
    s = C.SUELO["bg_dormitorio"]
    return P(CASA, [BG("bg_dormitorio"), PZ("cama_duerme", 540, s + 20, 700, z=0.5, keys=late(0.2, 3, 0.025, 1.0)),
                    zzz(700, 980, 0.2)],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "TÚ: AUTOMÁTICO", "#141414", "#5dff8ae6", 100, y=600)], sfx=[(0.2, "rumor", -22)], energia=0.4)


@v.plano(45, "decide cada respiración: el delfín sube, asoma el espiráculo y sopla")
def _(d):
    t = max(0.5, d * 0.5)
    return P(CLARO, [BG("bg_mar_superficie")] + delfin(540, SM + 60, 1000, d, [{"t": 0, "y": SM + 400, "rot": 20}, {"t": t, "y": SM + 60, "rot": 0, "ease": "salida"}])
             + [OB("soplo", 450, SM - 200, 260, z=0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0, "escala": 0.4}, {"t": t + 0.35, "op": 1, "escala": 1.0, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 950)), "corte", hud=[cap(0.15, d - 0.05, "LO DECIDE", "#141414", "#ffd23fe6", 120, y=1230)], sfx=[(t, "ola", -14)])


@v.plano(48, "si se durmiera entero, podría ahogarse: el delfín con los dos ojos cerrados se hunde y salen burbujas")
def _(d):
    return P(["#041a34", "#01060e"], [BG("bg_abismo"), burbujas(560, 900, 7)]
             + delfin(560, 1000, 1100, d, [{"t": 0, "y": 900, "rot": 0}, {"t": d, "y": 1250, "rot": -18, "ease": "entrada"}], fps=1.0, ojo=False)
             + [flecha([[880, 800], [880, 1300]], 0.1, 0.6, ROJO, 10, z=0.6)],
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¡SE AHOGARÍA!", "#ffffff", "#ff3d3de6", 110, y=600)], sfx=[(0.1, "agua", -16)], energia=0.3)


@v.plano(54, "unos científicos le midieron el cerebro con electrodos: científico, ventosas y pantalla con ondas")
def _(d):
    s = C.SUELO["bg_oficina_gris"]
    return P(["#141428", "#06060e"], [BG("bg_oficina_gris"), OB("pantalla_ordenador", 640, 1060, 700, z=0.5),
                                     {"tipo": "forma", "forma": "rect", "ancho": 660, "alto": 376, "relleno": "#06121c", "x": 638, "y": 968, "z": 0.505},
                                     eeg(330, 950, 920, 40, 120, 0.2, max(0.6, d * 0.8), AZUL_SUENO, z=0.51, g=5),
                                     eeg(330, 950, 1030, 12, 28, 0.2, max(0.6, d * 0.8), MAG, 6, z=0.51, g=4),
                                     PZ("cient_delfin", 170, s, 640, z=0.55),
                                     OB("electrodos", 840, 1380, 220, z=0.56, keys=aparece(0.15, 0.35))],
             cam(1.0, 1.05, (560, 1080)), "corte", hud=[cap(0.2, d - 0.05, "ELECTRODOS", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.15, "pop", -16), (0.3, "senal", -22)])


@v.plano(63, "vieron ondas de sueño en una mitad y en la otra no: ondas lentas azules frente a ondas rápidas rosas")
def _(d):
    t1 = max(0.8, d * 0.85)
    return P(NEON, [BG("bg_cerebro"), OB("cerebro_delfin_izq", 540, 1000, 520, z=0.4, keys=[{"t": 0, "op": 0.5}]),
                    eeg(60, 1020, 760, 70, 200, 0.0, t1, AZUL_SUENO, z=0.6, g=9), eeg(60, 1020, 1240, 18, 34, 0.0, t1, MAG, 8, z=0.6, g=6)],
             cam(1.0, 1.04, (540, 1000)), "corte",
             hud=[rotulo(0.1, d - 0.05, "DUERME", tam=70, color="#ffffff", capsula="#3a4ad8e6", x=230, y=640),
                  rotulo(0.3, d - 0.05, "DESPIERTA", tam=70, color="#141414", capsula="#ff3df2e6", x=300, y=1140)],
             sfx=[(0.1, "senal", -20)])


@v.plano(75, "duerme unas ocho horas al día, como tú: una cama y las horas que corren")
def _(d):
    s = C.SUELO["bg_dormitorio"]
    return P(CASA, [BG("bg_dormitorio"), PZ("cama_duerme", 540, s + 20, 640, z=0.5), zzz(700, 1000, 0.1)]
             + delfin(540, 760, 520, d, [{"t": 0, "x": 760}, {"t": d, "x": 360, "ease": "lineal"}], z=0.45, fps=2.0, ojo=False),
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 8, max(0.6, d * 0.5), " HORAS", miles=False, tam=120, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "tictac", -22, {"dur": 1.0})])


@v.plano(83, "pero por turnos, unas cuatro cada mitad: se apaga una mitad y luego la otra")
def _(d):
    t = max(0.6, d * 0.5)
    return P(NEON, [BG("bg_cerebro"),
                    OB("cerebro_delfin_izq", 540, 1050, 860, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.01, "op": 0}]),
                    OB("cerebro_delfin_der", 540, 1050, 860, z=0.5, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.01, "op": 1}]),
                    ],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "POR TURNOS", "#141414", "#ffd23fe6", 110, y=600),
                  rotulo(0.1, d - 0.05, "4 H", tam=90, color="#ffffff", capsula="#3a4ad8e6", x=330, y=1230),
                  rotulo(t, d - 0.05, "4 H", tam=90, color="#ffffff", capsula="#3a4ad8e6", x=750, y=1230)], sfx=[(t, "tic", -16)])


@v.plano(90, "¿y mientras duerme?: un delfín con un ojo cerrado flota quieto en el azul")
def _(d):
    ox, oy = ojo_en(540, 1080, 1300)
    return P(MAR, [BG("bg_oceano")] + delfin(540, 1080, 1300, d, [{"t": 0, "y": 1060}, {"t": d, "y": 1100}], fps=1.2, ojo=False) + [zzz(ox, oy - 160, 0.1)],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "¿Y MIENTRAS?", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "agua", -20)], energia=0.35)


@v.plano(93, "sigue nadando despacio: el delfín cruza lento, de derecha a izquierda")
def _(d):
    return P(MAR, [BG("bg_oceano"), burbujas(800, 1200, 8)] + delfin(0, 1150, 900, d, [{"t": 0, "x": 960}, {"t": d, "x": 300, "ease": "lineal"}], fps=1.6, ojo=False),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "DESPACIO", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.1, "agua", -20)])


@v.plano(96, "sube a respirar: el delfín asoma y sopla en la superficie")
def _(d):
    t = max(0.4, d * 0.45)
    return P(CLARO, [BG("bg_mar_superficie")] + delfin(560, SM + 60, 900, d, [{"t": 0, "y": SM + 340, "rot": 16}, {"t": t, "y": SM + 60, "rot": 0, "ease": "salida"}], ojo=False)
             + [OB("soplo", 480, SM - 190, 230, z=0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0, "escala": 0.4}, {"t": t + 0.3, "op": 1, "escala": 1.0, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 950)), "corte", hud=[cap(0.1, d - 0.05, "RESPIRA", "#141414", "#ffd23fe6", 120, y=1230)], sfx=[(t, "ola", -14)])


@v.plano(99, "no pierde de vista a su grupo: tres delfines nadan juntos y el del ojo abierto los mira")
def _(d):
    els = [BG("bg_oceano"), burbujas(500, 1200, 9)]
    for i, (x, y, a) in enumerate(((620, 900, 700), (380, 1150, 820), (760, 1360, 640))):
        els += delfin(x, y, a, d, [{"t": 0, "x": x + 120}, {"t": d, "x": x - 120, "ease": "lineal"}], z=0.5 + i * 0.01, fps=2.4 + i * 0.3)
    return P(MAR, els + [senala(380, 1150, 0.3, d - 0.05, 300, CIAN)],
             cam(1.0, 1.04, (540, 1120)), "corte", hud=[cap(0.15, d - 0.05, "SU GRUPO", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "agua", -18)])


@v.plano(107, "el ojo abierto vigila a los tiburones y a los suyos: un tiburón pasa al fondo y el delfín lo mira")
def _(d):
    ox, oy = ojo_en(700, 1250, 1100)
    return P(MAR, [BG("bg_oceano"), OB("tiburon", 0, 780, 760, z=0.3, keys=[{"t": 0, "x": 1250, "op": 0.75}, {"t": d, "x": 300, "ease": "lineal"}])]
             + delfin(700, 1250, 1100, d, [{"t": 0, "x": 720}, {"t": d, "x": 660}], fps=2.0)
             + [senala(ox, oy, 0.2, d - 0.05, 70, ROJO), flecha([[ox, oy - 40], [640, 900]], 0.4, 0.9, "#ff3d3daa", 5, disc=[16, 12], punta=False, z=0.6)],
             cam(1.0, 1.05, (560, 1080)), "corte", hud=[cap(0.15, d - 0.05, "VIGILA", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.2, "rumor", -16)], energia=0.7)


@v.plano(118, "¿y las crías?: la madre y una cría pequeña nadan pegadas")
def _(d):
    k = [{"t": 0, "x": 760}, {"t": d, "x": 480, "ease": "lineal"}]
    return P(MAR, [BG("bg_oceano")] + delfin(760, 1000, 1100, d, k, fps=2.0)
             + delfin(760, 1230, 520, d, [{"t": 0, "x": 700}, {"t": d, "x": 420, "ease": "lineal"}], z=0.55, fps=4.0),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "CRÍAS", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(121, "sus primeras semanas casi no paran de nadar: la cría nada deprisa con líneas de velocidad")
def _(d):
    return P(MAR, [BG("bg_oceano"), burbujas(700, 1100, 11)] + delfin(0, 1100, 620, d, [{"t": 0, "x": 900}, {"t": d, "x": 300, "ease": "lineal"}], fps=5.0)
             + lineas_vel(1100, 1100, 4, "#bfe6ffaa"),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "SIN PARAR", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(129, "¿te imaginas dormir con un ojo abierto? (bucle): el delfín enorme otra vez, como al principio")
def _(d):
    ox, oy = ojo_en(600, 1040, 960)
    return P(MAR, [BG("bg_oceano"), burbujas(300, 900, 2)] + delfin(600, 1040, 960, d, [{"t": 0, "x": 680}, {"t": d, "x": 600, "ease": "suave"}], fps=3.0)
             + [zzz(ox - 20, oy - 170, 0.2)],
             cam(1.0, 1.1, (560, 1050)), "corte", sfx=[(0.1, "agua", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1050), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(3, "micro: el cerebro partido en dos")(micro(NEON, lambda d: [BG("bg_cerebro"), OB("cerebro_delfin_izq", 540, 1050, 1000, z=0.5, keys=late(0.02, 1, 0.05))],
                                                    "MEDIO", "#ffffff", "#3a4ad8e6", "zap", foco=(540, 1050)))
v.plano(79, "micro: 8 horas")(micro(CASA, lambda d: [BG("bg_dormitorio"), PZ("cama_duerme", 540, C.SUELO["bg_dormitorio"] + 20, 900, z=0.5)],
                                    "8 H", sfx="tic", foco=(540, 1200)))
v.plano(71, "micro: la onda rápida de la mitad despierta")(micro(NEON, lambda d: [BG("bg_cerebro"), eeg(-100, 1180, 1050, 30, 34, 0.0, max(0.15, d * 0.35), MAG, 10, z=0.6, g=10)],
                                                                 "DESPIERTA", cap_f="#ff3df2e6", sfx="zap", foco=(540, 1050)))
v.plano(105, "micro: el grupo de cerca")(micro(MAR, lambda d: [BG("bg_oceano")] + delfin(640, 1050, 1300, d, [{"t": 0, "x": 680}, {"t": d, "x": 600}], fps=3.0)
                                               + delfin(300, 1300, 1000, d, [{"t": 0, "x": 340}, {"t": d, "x": 260}], z=0.52, fps=3.4), sfx="pop", foco=(540, 1150)))
v.plano(113, "micro: el tiburón de cerca")(micro(MAR, lambda d: [BG("bg_oceano"), burbujas(500, 1100, 15), OB("tiburon", 600, 1050, 1700, z=0.5, keys=[{"t": 0, "x": 700}, {"t": d, "x": 560}])],
                                                 sfx="golpe", foco=(500, 1000)))

golpes(v, n=6, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-d-02-delfines-medio-cerebro", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1302, "db": -13},
            claves=["medio", "cerebro", "delfín", "mitad", "dormida", "despierta", "ojo", "abierto", "vigilando", "respira", "respiración",
                    "ahogarse", "científicos", "electrodos", "sueño", "ocho", "horas", "turnos", "cuatro", "nadando", "grupo", "tiburones", "crías", "nadar"],
            ep_extra={"sfx_bajo_voz": True})
