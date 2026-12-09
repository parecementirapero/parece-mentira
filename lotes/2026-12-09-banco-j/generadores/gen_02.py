"""02 · Tiene miles de dientes (la rádula del caracol y los dientes de la lapa) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-j.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209j as C  # noqa: E402
from comun_1209j import *  # noqa: E402,F401,F403
import ilus_1209j  # noqa: E402

SVG = ilus_1209j.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
VERDE = ["#2e5a1a", "#0a1404"]
NEON = ["#0b0f24", "#1b1340"]
MARV = ["#3a8ac0", "#0e1a20"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SJ = C.SUELO["bg_jardin"]
SR = C.SUELO["bg_rocas_marea"]


def alterna(nombres, d, fps, base):
    """Como `flip`, pero con cambios secos (sin fundido entre fotogramas: el caracol no se vuelve transparente)."""
    out, paso = [], 1.0 / fps
    for i, nm in enumerate(nombres):
        e = base(nm)
        ks, t, j = [], 0.0, 0
        while t < d + paso:
            on = 1.0 if j % len(nombres) == i else 0.0
            ks += [{"t": round(t, 3), "op": on}, {"t": round(t + paso - 0.002, 3), "op": on}]
            t += paso
            j += 1
        e["keys"] = e.get("keys", []) + ks
        out.append(e)
    return out


def caracol(x, y, ancho, d, keys=None, z=0.5, fps=2.0):
    """El caracol avanzando: el pie se estira y encoge (dos fotogramas) y el cuerpo con las `keys` comunes."""
    return alterna(["caracol_a", "caracol_b"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


def boca(x, y, ancho):
    """Punto de la boca del caracol (pieza 1000×600 centrada en x, y)."""
    s = ancho / 1000
    return x + 400 * s, y + 175 * s


def jardin():
    return BG("bg_jardin")


def raspa(x, y, d, t0=0.0, amp=26, paso=0.12):
    """Vaivén rápido (la rádula que raspa)."""
    return vibra(t0, d, x, amp, paso)


@v.plano(0, "gancho: un caracol enorme avanza hacia una hoja y la va raspando; la cinta de dientes asoma de su boca")
def _(d):
    x, y, a = 430, 1120, 1000
    bx, by = boca(x, y, a)
    return P(VERDE, [jardin(), OB("hoja_raspada", 930, 1330, 560, z=0.4, keys=[{"t": 0, "rot": -16}, {"t": d, "rot": -12}])]
             + caracol(x, y, a, d, keys=arranque(x, y, d, "izquierda", 240, -30))
             + [OB("radula", bx + 60, by - 10, 260, z=0.6, keys=[{"t": 0, "rot": -20}] + raspa(bx + 60, by, d, 0.05, 20, 0.1)),
                brillo(bx + 60, by, 120, LIMA, 0.6, 0.59, pulso=[0.2, 0.3])],
             cam(1.1, 1.0, (560, 1150)), vineta=0.45, sfx=[(0.0, "whoosh", -16), (0.1, "roce", -14, {"dur": d}), (0.3, "mordisco", -16)])


@v.plano(4, "y es un caracol: el caracol de jardín entero, avanzando despacio")
def _(d):
    return P(VERDE, [jardin(), OB("hoja", 860, SJ - 20, 420, z=0.4)] + caracol(480, SJ - 230, 760, d, keys=[{"t": 0, "x": 420}, {"t": d, "x": 520, "ease": "lineal"}]),
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[cap(0.1, d - 0.05, "CARACOL", "#141414", "#5dff8ae6", 130, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(8, "no los ves porque están en su lengua: la cámara se mete en la cabeza y un anillo marca la boca")
def _(d):
    x, y, a = 300, 1150, 1500
    bx, by = boca(x, y, a)
    return P(VERDE, [jardin()] + caracol(x, y, a, d, keys=[{"t": 0, "x": x}, {"t": d, "x": x + 30}]) + [senala(bx + 15, by, 0.3, d - 0.05, 120, LIMA)],
             cam(1.0, 1.15, (720, 1150), (860, 1250)), "corte", hud=[cap(0.4, d - 0.05, "EN LA LENGUA", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.3, "ding", -18)])


@v.plano(16, "una cinta llamada rádula: la cinta rosada entra en pantalla, enorme")
def _(d):
    return P(NEON, [BG("bg_cerebro"), OB("radula", 540, 1080, 1700, z=0.5, keys=[{"t": 0, "x": 1500, "rot": -6}, {"t": 0.45, "x": 560, "rot": -4, "ease": "salida"}, {"t": d, "x": 500, "rot": -3}]),
                    brillo(540, 1080, 400, MAG, 0.3, 0.45)],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.3, d - 0.05, "RÁDULA", "#141414", "#ff3df2e6", 130, y=600)], sfx=[(0.05, "whoosh", -14)])


@v.plano(20, "cubierta de filas y filas de dientes diminutos: las filas de dientes al microscopio desfilan")
def _(d):
    return P(NEON, [BG("bg_cerebro"), OB("radula_zoom", 540, 1080, 1000, z=0.5, keys=[{"t": 0, "y": 1200, "escala": 1.15}, {"t": d, "y": 980, "escala": 1.05, "ease": "lineal"}]),
                    {"tipo": "forma", "forma": "elipse", "ancho": 1060, "alto": 1060, "relleno": "#ffffff", "op_relleno": 0, "grosor": 26, "borde": "#2a2e36", "x": 540, "y": 1080, "z": 0.6}],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.05, d - 0.05, "FILAS", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "tic", -18), (0.4, "tic", -20), (0.7, "tic", -22)])


@v.plano(28, "según la especie: caracoles de varios tamaños avanzan en fila")
def _(d):
    els = [jardin()]
    for i, (x, a) in enumerate(((220, 300), (520, 420), (840, 560))):
        els += caracol(x, SJ - a * 0.28, a, d, keys=aparece(i * 0.12, 0.3) + [{"t": 0.5, "x": x}, {"t": d, "x": x + 40, "ease": "lineal"}], z=0.5 + i * 0.01, fps=2.0 + i * 0.3)
    return P(VERDE, els, cam(1.0, 1.04, (540, 1300)), "corte", hud=[cap(0.3, d - 0.05, "ESPECIES", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "pop", -18), (0.25, "pop", -18), (0.4, "pop", -18)])


@v.plano(31, "entre mil y doce mil: la cifra corre sobre las filas de dientes")
def _(d):
    return P(NEON, [BG("bg_cerebro"), OB("radula_zoom", 540, 1150, 900, z=0.5, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 2}]), brillo(540, 1150, 420, ORO, 0.3, 0.45)],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 1000, 12000, max(0.6, d * 0.6), "", tam=140, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.05, "subida", -18)])


@v.plano(36, "y algunas muchos más: la rádula larguísima se estira y no cabe")
def _(d):
    return P(NEON, [BG("bg_cerebro"), OB("radula", 540, 1080, 1400, z=0.5, keys=[{"t": 0, "ex": 1.0}, {"t": min(0.6, d * 0.5), "ex": 2.2, "ease": "salida"}]),
                    brillo(540, 1080, 380, MAG, 0.35, 0.45, pulso=[0.2, 0.5]), flecha([[620, 1320], [1040, 1320]], 0.1, 0.5, CIAN, 10, z=0.6),
                    flecha([[460, 1320], [40, 1320]], 0.1, 0.5, CIAN, 10, z=0.6)]
             + lineas_vel(300, 1300, 3, "#ff3df2aa"),
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "¡MUCHOS MÁS!", "#ffffff", "#ff3df2e6", 110, y=600)], sfx=[(0.1, "whoosh", -16)])


@v.plano(40, "funciona como una lima: la lima va y viene sobre un tablón y salta serrín")
def _(d):
    return P(["#141428", "#06060e"], [BG("bg_taller_roma"), OB("lima", 540, 1100, 980, z=0.5, keys=[{"t": 0, "rot": -8}] + raspa(540, 1100, d, 0.0, 60, 0.16)),
                                     brillo(380, 1140, 90, "#ffe0a0", 0.6, 0.55, pulso=[0.15, 0.16])] + lineas_vel(260, 1200, 3, "#ffe0a0cc"),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "LIMA", "#141414", "#ffd23fe6", 140, y=600)], sfx=[(0.05, "roce", -14, {"dur": d})])


@v.plano(44, "la saca, raspa la hoja: de cerca, la cinta sale de la boca y araña la hoja, que se va quedando en surcos")
def _(d):
    x, y, a = 200, 1180, 1500
    bx, by = boca(x, y, a)
    return P(VERDE, [jardin(), OB("hoja", 860, 1300, 900, z=0.4, keys=[{"t": 0, "op": 1}, {"t": d * 0.6, "op": 0}]),
                     OB("hoja_raspada", 860, 1300, 900, z=0.41, keys=[{"t": 0, "op": 0}, {"t": d * 0.6, "op": 1}])]
             + caracol(x, y, a, d, keys=[{"t": 0, "x": x}, {"t": d, "x": x + 40}])
             + [OB("radula", bx + 90, by - 20, 300, z=0.6, keys=[{"t": 0, "rot": -25, "escala": 0.2}, {"t": 0.25, "escala": 1.0, "ease": "salida"}] + raspa(bx + 90, by, d, 0.25, 30, 0.1))],
             cam(1.0, 1.08, (720, 1250)), "corte", hud=[cap(0.15, d - 0.05, "RASPA", "#141414", "#5dff8ae6", 130, y=600)], sfx=[(0.2, "roce", -12, {"dur": d}), (0.5, "mordisco", -16)])


@v.plano(49, "y se traga lo que arranca: trocitos verdes vuelan hacia la boca")
def _(d):
    x, y, a = 200, 1180, 1500
    bx, by = boca(x, y, a)
    els = [jardin(), OB("hoja_raspada", 860, 1300, 900, z=0.4)] + caracol(x, y, a, d)
    for i in range(6):
        ti = 0.05 + i * 0.12
        els.append({"tipo": "forma", "forma": "elipse", "ancho": 26, "alto": 18, "relleno": "#7ac84a", "x": 0, "y": 0, "z": 0.62,
                    "keys": [{"t": 0, "op": 0, "x": 820, "y": 1300}, {"t": ti, "op": 1, "x": 760 + i * 30, "y": 1240 + (i % 3) * 30}, {"t": ti + 0.5, "x": bx + 10, "y": by, "op": 0.2, "ease": "entrada"}]})
    return P(VERDE, els, cam(1.05, 1.1, (720, 1250)), "corte", hud=[cap(0.2, d - 0.05, "¡AL BUCHE!", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.2, "mordisco", -14), (0.5, "mordisco", -18)])


@v.plano(55, "pero raspar desgasta: los dientes de delante se apagan y se rompen")
def _(d):
    return P(NEON, [BG("bg_cerebro"), OB("radula_zoom", 540, 1080, 900, z=0.5, keys=tiembla(540, 1080, 0.1, d, 4)),
                    {"tipo": "forma", "forma": "rect", "ancho": 900, "alto": 300, "relleno": "#2a0e0a", "x": 540, "y": 1380, "z": 0.55,
                     "keys": [{"t": 0, "op": 0}, {"t": d * 0.7, "op": 0.6}]}],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "SE GASTAN", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.2, "roce", -16), (0.5, "golpe", -18)])


@v.plano(58, "¿y qué pasa cuando se le gastan?: el caracol se para y mira")
def _(d):
    return P(VERDE, [jardin()] + caracol(540, SJ - 250, 820, d, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}], fps=1.2),
             cam(1.0, 1.06, (620, 1200)), "corte", hud=[cap(0.1, d - 0.05, "¿Y AHORA?", "#141414", "#ff3df2e6", 130, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(65, "por detrás le nacen filas nuevas: filas que se encienden por la derecha de la cinta")
def _(d):
    els = [BG("bg_cerebro"), OB("radula", 540, 1080, 1800, z=0.5, keys=[{"t": 0, "x": 620}, {"t": d, "x": 480, "ease": "lineal"}])]
    for i in range(3):
        ti = 0.15 + i * 0.25
        els.append(brillo(900 + i * 60, 1080, 120, LIMA, 0.7, 0.55, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 1}, {"t": ti + 0.5, "op": 0.3}]))
    return P(NEON, els, cam(1.0, 1.05, (640, 1080)), "corte", hud=[cap(0.2, d - 0.05, "FILAS NUEVAS", "#141414", "#5dff8ae6", 110, y=600)],
             sfx=[(0.15, "brillo", -18), (0.4, "brillo", -20), (0.65, "brillo", -22)])


@v.plano(71, "que avanzan como una cinta transportadora: la cinta corre y las flechas marcan el avance")
def _(d):
    return P(NEON, [BG("bg_cerebro"), OB("radula", 540, 1000, 1800, z=0.5, keys=[{"t": 0, "x": 800}, {"t": d, "x": 280, "ease": "lineal"}]),
                    flecha([[960, 1260], [120, 1260]], 0.1, max(0.6, d * 0.6), CIAN, 12, disc=[30, 20], z=0.6),
                    flecha([[960, 760], [120, 760]], 0.3, max(0.8, d * 0.7), CIAN, 12, disc=[30, 20], z=0.6)],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "CINTA", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.1, "roce", -18, {"dur": d})])


@v.plano(77, "y sustituyen a las viejas: dientes viejos caen por la izquierda")
def _(d):
    els = [BG("bg_cerebro"), OB("radula_zoom", 640, 1080, 900, z=0.5, keys=[{"t": 0, "x": 700}, {"t": d, "x": 560, "ease": "lineal"}])]
    for i in range(5):
        ti = 0.1 + i * 0.15
        els.append({"tipo": "forma", "forma": "elipse", "ancho": 40, "alto": 60, "relleno": "#8a5a28", "x": 160 + i * 25, "y": 0, "z": 0.6,
                    "keys": [{"t": 0, "y": 800 + i * 90, "op": 0}, {"t": ti, "op": 1, "y": 800 + i * 90}, {"t": ti + 0.6, "y": 1600, "rot": 90, "op": 0.2, "ease": "entrada"}]})
    return P(NEON, els, cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "RECAMBIO", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.2, "pop", -20), (0.5, "pop", -22)])


@v.plano(82, "su primo del mar, la lapa: la costa con la marea baja y la lapa que cae sobre la roca")
def _(d):
    t = min(0.5, d * 0.35)
    return P(MARV, [BG("bg_rocas_marea"), OB("lapa", 540, SR, 640, z=0.5, keys=cae(0.05, t, 700, SR) + late(t + 1.0, 2, 0.05, 0.4)), brillo(540, SR - 80, 240, "#ffffff", 0.3, 0.45),
                    senala(540, SR - 90, t + 1.0, d - 0.05, 300, ORO)],
             cam(1.0, 1.2, (540, SR - 100)), "corte", hud=[cap(t, min(d - 0.05, t + 1.4), "LAPA", "#141414", "#2ff3ffe6", 140, y=600),
                                                         cap(t + 1.5, d - 0.05, "MÁS LEJOS", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(t * 0.7, "golpe", -12), (0.1, "ola", -18)])


@v.plano(92, "raspa las algas pegadas a las rocas: la lapa se arrastra y deja un camino limpio")
def _(d):
    return P(MARV, [BG("bg_rocas_marea"),
                    {"tipo": "forma", "forma": "rect", "ancho": 10, "alto": 50, "relleno": "#8a8a80", "x": 300, "y": SR + 40, "z": 0.45,
                     "keys": [{"t": 0, "ancho": 10, "x": 300}, {"t": d, "ancho": 560, "x": 560, "ease": "lineal"}]},
                    OB("lapa", 0, SR, 460, z=0.5, keys=[{"t": 0, "x": 300}, {"t": d, "x": 820, "ease": "lineal"}])],
             cam(1.0, 1.05, (540, SR - 50)), "corte", hud=[cap(0.15, d - 0.05, "ALGAS", "#141414", "#5dff8ae6", 130, y=600)], sfx=[(0.1, "roce", -14, {"dur": d})])


@v.plano(99, "con dientes de menos de un milímetro: un diente diminuto crece hasta llenar la pantalla")
def _(d):
    return P(NEON, [BG("bg_cerebro"), OB("diente_lapa", 540, 1080, 520, z=0.5, keys=[{"t": 0, "escala": 0.05}, {"t": min(0.7, d * 0.5), "escala": 1.0, "ease": "salida"}, {"t": d, "rot": 4}]),
                    flecha([[860, 1460], [860, 700]], 0.4, 0.8, CIAN, 8, z=0.6), flecha([[860, 700], [860, 1460]], 0.4, 0.8, CIAN, 8, z=0.6)],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.3, d - 0.05, "< 1 MM", "#141414", "#2ff3ffe6", 140, y=560)], sfx=[(0.05, "subida", -18), (0.6, "ding", -18)])


@v.plano(106, "reforzados con fibras: dentro del diente, una lupa enseña las fibras apretadas")
def _(d):
    return P(NEON, [BG("bg_cerebro"), OB("diente_lapa", 300, 1150, 420, z=0.45),
                    OB("fibras", 680, 1050, 620, z=0.55, keys=aparece(0.1, 0.4) + [{"t": 0.5, "rot": 0}, {"t": d, "rot": 8}]),
                    flecha([[380, 1000], [430, 1030]], 0.1, 0.4, ORO, 8, punta=False, z=0.5),
                    OB("mineral_hierro", 760, 1500, 360, z=0.6, keys=[{"t": 0, "op": 0}, {"t": 1.3, "op": 0}] + cae(1.3, 1.7, 1100, 1500)),
                    brillo(760, 1480, 200, "#ff8a4a", 0.4, 0.58, keys=[{"t": 0, "op": 0}, {"t": 1.6, "op": 0}, {"t": 1.8, "op": 1}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.3, min(d - 0.05, 1.3), "FIBRAS", "#141414", "#ffd23fe6", 130, y=560),
                                                       cap(1.45, d - 0.05, "HIERRO", "#ffffff", "#c8501ee6", 130, y=560)],
             sfx=[(0.1, "brillo", -16), (1.55, "golpe", -12)])


@v.plano(114, "en dos mil quince, en Inglaterra: una científica junto al microscopio")
def _(d):
    s = C.SUELO["bg_oficina_gris"]
    return P(["#141428", "#06060e"], [BG("bg_oficina_gris"), PZ("cientifica", 330, s, 820, z=0.5, keys=[{"t": 0, "x": 300}, {"t": d, "x": 340, "ease": "suave"}]),
                                     PZ("mesa_cocina", 760, s, 560, z=0.45), PZ("microscopio", 760, s - 400, 420, z=0.55, keys=aparece(0.1, 0.35)),
                                     brillo(760, 1000, 90, "#fff6c8", 0.6, 0.56, pulso=[0.2, 0.8])],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2015, max(0.5, d * 0.4), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "tic", -18)])


@v.plano(120, "los pusieron a prueba: el diente, tirado por dos flechas opuestas, no se rompe")
def _(d):
    return P(NEON, [BG("bg_cerebro"), OB("diente_lapa", 540, 1080, 460, z=0.5, keys=tiembla(540, 1080, 0.2, d, 5)),
                    flecha([[540, 700], [540, 480]], 0.1, 0.5, ROJO, 14, z=0.6), flecha([[540, 1460], [540, 1680]], 0.1, 0.5, ROJO, 14, z=0.6),
                    {"tipo": "barra", "ancho": 110, "alto": 520, "vertical": True, "color": ROJO, "fondo": "#ffffff30", "x": 900, "y": 1080, "z": 0.7,
                     "keys": [{"t": 0, "progreso": 0.1}, {"t": d, "progreso": 0.95, "ease": "suave"}]}],
             cam(1.0, 1.05, (560, 1080), temblor=2), "corte", hud=[cap(0.15, d - 0.05, "A PRUEBA", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.1, "subida", -16)], energia=0.8)


@v.plano(124, "son el material biológico más resistente conocido: el diente sube al podio con la medalla de oro")
def _(d):
    t = min(0.6, d * 0.3)
    return P(NEON, [BG("bg_cerebro"), PZ("podio", 540, 1500, 760, z=0.45), OB("diente_lapa", 540, 1000, 300, z=0.5, keys=cae(0.0, t, 500, 1000)),
                    OB("medalla_oro", 700, 980, 180, z=0.55, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}] + aparece(t, 0.35)), brillo(540, 1000, 260, ORO, 0.5, 0.44, pulso=[0.2, 0.7])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "EL MÁS RESISTENTE", "#141414", "#ffd23fe6", 96, y=560)], sfx=[(t * 0.7, "golpe", -12), (t + 0.1, "ding", -14)])


@v.plano(131, "más que la seda de araña: la telaraña y dos barras; la del diente gana")
def _(d):
    return P(NEON, [BG("bg_cerebro"), OB("telarana", 300, 900, 560, z=0.45, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 6}]),
                    OB("diente_lapa", 780, 900, 300, z=0.5),
                    {"tipo": "barra", "ancho": 120, "alto": 420, "vertical": True, "color": CIAN, "fondo": "#ffffff20", "x": 300, "y": 1420, "z": 0.6,
                     "keys": [{"t": 0, "progreso": 0}, {"t": 0.5, "progreso": 0.6, "ease": "salida"}]},
                    {"tipo": "barra", "ancho": 120, "alto": 420, "vertical": True, "color": ORO, "fondo": "#ffffff20", "x": 780, "y": 1420, "z": 0.6,
                     "keys": [{"t": 0, "progreso": 0}, {"t": 0.7, "progreso": 0.95, "ease": "salida"}]}],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "> SEDA DE ARAÑA", "#141414", "#ffd23fe6", 96, y=560)], sfx=[(0.3, "subida", -18), (0.7, "ding", -16)])


@v.plano(137, "¿lo sabías? (bucle): el caracol enorme vuelve a raspar la hoja")
def _(d):
    x, y, a = 430, 1120, 1000
    bx, by = boca(x, y, a)
    return P(VERDE, [jardin(), OB("hoja_raspada", 930, 1330, 560, z=0.4, keys=[{"t": 0, "rot": -16}, {"t": d, "rot": -12}])]
             + caracol(x, y, a, d, keys=[{"t": 0, "x": x}, {"t": d, "x": x + 30}])
             + [OB("radula", bx + 60, by - 10, 260, z=0.6, keys=[{"t": 0, "rot": -20}] + raspa(bx + 60, by, d, 0.05, 20, 0.1))],
             cam(1.0, 1.1, (600, 1150)), "corte", sfx=[(0.1, "roce", -16, {"dur": d})])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1050), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(26, "micro: dientes diminutos de cerca")(micro(NEON, lambda d: [BG("bg_cerebro"), OB("radula_zoom", 540, 1080, 1400, z=0.5, keys=[{"t": 0, "y": 1120}, {"t": d, "y": 1040}]),
                                                                     senala(560, 1060, 0.1, d - 0.05, 140, LIMA), brillo(560, 1060, 160, LIMA, 0.4, 0.55)], "DIMINUTOS", cap_f="#5dff8ae6", sfx="tic"))
v.plano(34, "micro: 12.000")(micro(NEON, lambda d: [BG("bg_cerebro"), OB("radula_zoom", 540, 1080, 1200, z=0.5)], "12.000", sfx="golpe"))
v.plano(104, "micro: 1 mm")(micro(NEON, lambda d: [BG("bg_cerebro"), OB("diente_lapa", 540, 1080, 700, z=0.5)], "1 MM", cap_f="#2ff3ffe6", sfx="golpe"))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=1)
v.construir("2026-12-09-banco-j-02-dientes-caracol", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1229, "db": -13},
            claves=["miles", "dientes", "caracol", "lengua", "rádula", "filas", "diminutos", "especie", "mil", "doce", "lima", "raspa", "hoja",
                    "traga", "desgasta", "gastan", "nuevas", "transportadora", "viejas", "lapa", "algas", "rocas", "milímetro", "fibras",
                    "hierro", "quince", "Inglaterra", "prueba", "resistente", "seda", "araña"],
            ep_extra={"sfx_bajo_voz": True})
