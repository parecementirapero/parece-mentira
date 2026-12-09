"""02 · Mil doscientos latidos por minuto (el corazón del colibrí y su letargo nocturno) — método denso, estilo del vídeo largo.
Lote 2026-12-09-banco-f. Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209f as C  # noqa: E402
from comun_1209f import *  # noqa: E402,F401,F403
import ilus_1209f  # noqa: E402

SVG = ilus_1209f.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
VERDE = ["#7ac0e8", "#1e4a1e"]
NOCHE = ["#020616", "#2a3a60"]
SALA = ["#3a2a20", "#14100c"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SA = C.SUELO["bg_andes_noche"]


def colibri(x, y, ancho, d, keys=None, z=0.55, fps=16.0):
    """El colibrí suspendido: las alas suben y bajan (dos fotogramas) y el cuerpo con las `keys` comunes."""
    return flip(["colibri_a", "colibri_b"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


def ecg(x0, x1, y, picos, t0, t1, color=LIMA, alto=150, z=0.7):
    """Electrocardiograma que se dibuja de izquierda a derecha con un pico en cada fracción de `picos` (0..1)."""
    pts = [[x0, y]]
    for p in sorted(picos):
        x = x0 + (x1 - x0) * p
        pts += [[x - 14, y], [x - 7, y + alto * 0.18], [x, y - alto], [x + 7, y + alto * 0.45], [x + 14, y]]
    pts.append([x1, y])
    return flecha(pts, t0, t1, color, 7, punta=False, z=z)


def latidos(t0, d, periodo, amp=0.09):
    ks, t = [{"t": 0, "escala": 1.0}], t0
    sube, baja = min(0.12, periodo * 0.3), min(0.35, periodo * 0.7)
    while t < d:
        ks += [{"t": round(t, 3), "escala": 1.0}, {"t": round(t + sube, 3), "escala": 1 + amp, "ease": "salida"}, {"t": round(t + baja, 3), "escala": 1.0, "ease": "suave"}]
        t += periodo
    return ks


def corazon(x, y, ancho, d, periodo, t0=0.05, z=0.6, amp=0.09, keys=()):
    return [brillo(x, y, ancho * 0.7, "#ff4a4a", 0.4, z - 0.01, pulso=[0.15, max(0.1, periodo)]), OB("corazon", x, y, ancho, z=z, keys=list(keys) + latidos(t0, d, periodo, amp))]


def picos(n):
    return [(k + 0.5) / n for k in range(n)]


def luna(d):
    """Escarcha que flota en el aire frío de la noche (detalle de fondo de todos los planos de noche)."""
    return [polvo("#e8f4ff", 26, (0, 500, 1080, 1700), 7, "nieve")]


@v.plano(0, "gancho: un colibrí enorme batiendo las alas delante de una flor, el corazón brilla en su pecho y el electro se llena de picos")
def _(d):
    return P(VERDE, [BG("bg_jardin"), PZ("flor_tubo", 170, 1700, 900, z=0.4, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 2}])]
             + colibri(600, 1000, 980, d, keys=arranque(600, 1000, d, "derecha", 220, 30) + [{"t": 0, "rot": -8}])
             + [brillo(565, 1035, 110, "#ff3a5a", 0.7, 0.6, pulso=[0.25, 0.1]), ecg(40, 1040, 1520, picos(14), 0.0, max(0.9, d * 0.85), ROJO, 110)],
             cam(1.15, 1.0, (600, 1050)), vineta=0.4, sfx=[(0.0, "whoosh", -14), (0.05, "rumor", -20), (0.2, "tictac", -22, {"dur": 1.6, "ritmo": 0.05})])


@v.plano(5, "así late un colibrí: el colibrí entero suspendido junto a la flor, con el corazoncito latiendo")
def _(d):
    return P(VERDE, [BG("bg_jardin"), PZ("flor_tubo", 280, 1700, 1100, z=0.4, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 3}])]
             + colibri(700, 980, 760, d, keys=flota(d, 12, 980, 0.5)) + [senala(650, 990, 0.3, d - 0.05, 60, ROJO)],
             cam(1.0, 1.05, (560, 1000)), "corte", hud=[cap(0.2, d - 0.05, "COLIBRÍ", "#141414", "#5dff8ae6", 120, y=520)], sfx=[(0.1, "whoosh", -18)])


@v.plano(9, "lo que alcanza su corazón cuando vuela: rayos X, el corazón late a toda velocidad dentro del pájaro")
def _(d):
    return P(SALA, [BG("bg_cerebro"), OB("colibri_b", 560, 1020, 1050, z=0.45, keys=[{"t": 0, "x": 520, "op": 0.45}, {"t": d, "x": 600, "op": 0.45}])]
             + corazon(520, 1060, 200, d, 0.15, amp=0.16) + [ecg(40, 1040, 1520, picos(12), 0.1, max(0.8, d * 0.8), LIMA, 110)],
             cam(1.0, 1.06, (540, 1060)), "corte", hud=[cap(0.2, d - 0.05, "EN VUELO", "#141414", "#2ff3ffe6", 120, y=520)], sfx=[(0.1, "zap", -18)])


@v.plano(17, "el tuyo, en reposo, late unas setenta veces: una persona tranquila y su corazón que late despacio")
def _(d):
    return P(SALA, [BG("bg_dormitorio"), OB("cara_reposo", 540, 1150, 1000, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03, "ease": "suave"}])]
             + corazon(540, 1480, 220, d, 0.85, z=0.6, amp=0.08) + [ecg(40, 1040, 1720, picos(3), 0.1, max(0.8, d * 0.85), LIMA, 90)],
             cam(1.0, 1.04, (540, 1200)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 70, max(0.6, d * 0.5), " / MIN", tam=120, color="#141414", capsula="#5dff8ae6", y=520)],
             sfx=[(0.2, "golpe", -20), (1.05, "golpe", -20), (1.9, "golpe", -20)])


@v.plano(25, "el suyo, unas veinte veces cada segundo: el corazón del colibrí tiembla de tan deprisa y el electro es un peine")
def _(d):
    return P(SALA, [BG("bg_cerebro")] + corazon(540, 1100, 520, d, 0.1, amp=0.07, keys=[{"t": 0, "rot": -2}]) + [ecg(40, 1040, 1580, picos(26), 0.0, max(0.7, d * 0.7), ROJO, 120)],
             cam(1.0, 1.06, (540, 1100), temblor=3), "corte",
             hud=[contador(0.1, d - 0.05, 0, 20, max(0.6, d * 0.5), " / SEGUNDO", tam=110, color="#ffffff", capsula="#ff3d3de6", y=520)],
             sfx=[(0.05, "tictac", -18, {"dur": 1.5, "ritmo": 0.05})], energia=0.8)


@v.plano(32, "gasta tanta energía: el colibrí cruza zumbando y su barra de energía se vacía")
def _(d):
    return P(VERDE, [BG("bg_jardin")] + colibri(540, 1050, 560, d, keys=[{"t": 0, "x": 1000, "y": 1100}, {"t": d, "x": 300, "y": 950, "ease": "suave"}])
             + lineas_vel(820, 1080, 4, "#ffffffaa")
             + [{"tipo": "forma", "forma": "redondeado", "ancho": 640, "alto": 70, "relleno": "#1a1a1a", "op_relleno": 0.7, "grosor": 6, "borde": "#ffffff", "x": 540, "y": 1560, "z": 0.7},
                {"tipo": "forma", "forma": "redondeado", "ancho": 600, "alto": 46, "relleno": LIMA, "op_relleno": 1, "grosor": 0, "borde": LIMA, "x": 540, "y": 1560, "z": 0.71,
                 "keys": [{"t": 0, "ex": 1.0, "x": 540}, {"t": d, "ex": 0.15, "x": 285, "ease": "suave"}]}],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "ENERGÍA", "#141414", "#ffd23fe6", 120, y=520)], sfx=[(0.1, "whoosh", -16)])


@v.plano(37, "se pasa el día buscando néctar: mete el pico en las flores rojas, una tras otra")
def _(d):
    return P(VERDE, [BG("bg_jardin"), PZ("flor_tubo", 330, 1750, 1300, z=0.4, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -3}])]
             + colibri(800, 900, 640, d, keys=[{"t": 0, "x": 860, "y": 820}, {"t": min(0.6, d * 0.4), "x": 720, "y": 780, "ease": "suave"},
                                                {"t": d * 0.75, "x": 760, "y": 1050, "ease": "suave"}, {"t": d, "x": 740, "y": 1040}]),
             cam(1.0, 1.06, (560, 1000)), "corte", hud=[cap(0.3, d - 0.05, "NÉCTAR", "#141414", "#ffd23fe6", 120, y=520)], sfx=[(0.4, "burbuja", -18)])


@v.plano(42, "pero ¿qué pasa por la noche?: anochece en los Andes y el colibrí se posa en una rama")
def _(d):
    return P(NOCHE, [BG("bg_andes_noche")] + luna(d)
             + [OB("colibri_letargo", 560, 1150, 420, z=0.55, keys=[{"t": 0, "y": 1050, "op": 0.0}, {"t": 0.4, "y": 1150, "op": 1, "ease": "salida"}])],
             cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿Y DE NOCHE?", "#141414", "#ff3df2e6", 110, y=520)], sfx=[(0.1, "rumor", -20)])


@v.plano(48, "cuando no puede comer: la flor cerrada en la oscuridad y una cruz")
def _(d):
    return P(NOCHE, [BG("bg_andes_noche")] + luna(d)
             + [PZ("flor_tubo", 540, 1750, 1200, z=0.45, keys=[{"t": 0, "rot": 0, "op": 0.6}, {"t": d, "rot": 4, "op": 0.6}])] + tacha(560, 1050, 0.3, r=170),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "SIN COMER", "#ffffff", "#ff3d3de6", 120, y=520)], sfx=[(0.3, "zap", -18)])


@v.plano(52, "podría morir de hambre mientras duerme: la barra de energía del pájaro dormido baja y parpadea en rojo")
def _(d):
    return P(NOCHE, [BG("bg_andes_noche")] + luna(d)
             + [OB("colibri_letargo", 540, 1050, 520, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                {"tipo": "forma", "forma": "redondeado", "ancho": 640, "alto": 70, "relleno": "#1a1a1a", "op_relleno": 0.7, "grosor": 6, "borde": "#ffffff", "x": 540, "y": 1560, "z": 0.7},
                {"tipo": "forma", "forma": "redondeado", "ancho": 600, "alto": 46, "relleno": ROJO, "op_relleno": 1, "grosor": 0, "borde": ROJO, "x": 540, "y": 1560, "z": 0.71,
                 "keys": [{"t": 0, "ex": 0.4, "x": 420}, {"t": d, "ex": 0.04, "x": 252, "ease": "suave"}]}],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "HAMBRE", "#ffffff", "#ff3d3de6", 120, y=520)], sfx=[(0.2, "senal", -18)])


@v.plano(58, "para evitarlo, entra en letargo: el colibrí ahueca las plumas, cierra los ojos y se queda quieto")
def _(d):
    return P(NOCHE, [BG("bg_andes_noche")] + luna(d)
             + [OB("colibri_letargo", 540, 1100, 640, z=0.55, keys=[{"t": 0, "ex": 0.9, "ey": 1.05}, {"t": min(0.7, d * 0.5), "ex": 1.06, "ey": 0.98, "ease": "elastico"}]),
                OB("zzz", 760, 760, 200, z=0.6, keys=aparece(0.4, 0.4) + flota(d, 14, 760, 1.2))],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "LETARGO", "#141414", "#2ff3ffe6", 120, y=520)], sfx=[(0.3, "brillo", -18)])


@v.plano(63, "una especie de hibernación de una sola noche: la luna cruza el cielo sobre el pájaro dormido")
def _(d):
    return P(NOCHE, [BG("bg_andes_noche")] + luna(d)
             + [OB("colibri_letargo", 640, 1250, 380, z=0.55), brillo(640, 1250, 220, "#9fc4ff", 0.3, 0.54, pulso=[0.1, 2.0])],
             cam(1.06, 1.0, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "1 NOCHE", "#141414", "#ffd23fe6", 120, y=520)], sfx=[(0.2, "senal", -22)])


@v.plano(71, "su corazón baja hasta unos cuarenta latidos: el corazón late muy despacio y el electro se estira")
def _(d):
    return P(NOCHE, [BG("bg_andes_noche")] + corazon(540, 1080, 560, d, 1.1, z=0.6, amp=0.06) + [ecg(40, 1040, 1560, [0.25, 0.75], 0.1, max(0.8, d * 0.85), CIAN, 110)],
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.15, d - 0.05, 1200, 40, max(0.7, d * 0.6), " / MIN", tam=120, color="#141414", capsula="#2ff3ffe6", y=520)],
             sfx=[(0.15, "golpe", -18), (1.25, "golpe", -18)])


@v.plano(80, "su temperatura cae desde unos cuarenta grados: un termómetro junto al pájaro y una flecha que baja")
def _(d):
    return P(NOCHE, [BG("bg_andes_noche")] + luna(d)
             + [OB("colibri_letargo", 380, 1150, 440, z=0.55), OB("termometro", 800, 1050, 260, z=0.6, keys=aparece(0.05, 0.3)),
                flecha([[960, 760], [960, 1300]], 0.3, max(0.7, d * 0.7), CIAN, 12, z=0.65)],
             cam(1.0, 1.04, (600, 1100)), "corte", hud=[cap(0.15, d - 0.05, "40 °C", "#ffffff", "#ff3d3de6", 130, y=520)], sfx=[(0.3, "whoosh", -18)])


@v.plano(87, "gasta hasta un noventa y cinco por ciento menos de energía: la barra casi vacía se queda quieta")
def _(d):
    return P(NOCHE, [BG("bg_andes_noche")] + luna(d)
             + [OB("colibri_letargo", 540, 1080, 500, z=0.55),
                {"tipo": "forma", "forma": "redondeado", "ancho": 640, "alto": 70, "relleno": "#1a1a1a", "op_relleno": 0.7, "grosor": 6, "borde": "#ffffff", "x": 540, "y": 1560, "z": 0.7},
                {"tipo": "forma", "forma": "redondeado", "ancho": 600, "alto": 46, "relleno": CIAN, "op_relleno": 1, "grosor": 0, "borde": CIAN, "x": 540, "y": 1560, "z": 0.71,
                 "keys": [{"t": 0, "ex": 1.0, "x": 540}, {"t": max(0.6, d * 0.5), "ex": 0.05, "x": 255, "ease": "suave"}]}],
             cam(1.0, 1.04, (540, 1200)), "corte",
             hud=[contador(0.15, d - 0.05, 0, 95, max(0.7, d * 0.5), " % MENOS", contar_prefijo="−", tam=110, color="#141414", capsula="#2ff3ffe6", y=520)],
             sfx=[(0.2, "subida", -20)])


@v.plano(99, "en los Andes de Perú: las montañas nevadas de noche, gran plano general")
def _(d):
    return P(NOCHE, [BG("bg_andes_noche")] + luna(d) + [OB("colibri_letargo", 760, 1380, 220, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}])],
             cam(1.15, 1.0, (540, 900)), "corte", hud=[contexto(0.1, d - 0.05, "ANDES · PERÚ")], sfx=[(0.1, "rumor", -18)])


@v.plano(104, "un colibrí llegó a enfriarse hasta unos tres grados: escarcha sobre el pájaro y el termómetro se desploma")
def _(d):
    return P(NOCHE, [BG("bg_andes_noche")] + luna(d)
             + [OB("colibri_escarcha", 400, 1150, 480, z=0.55), OB("termometro", 820, 1060, 260, z=0.6),
                brillo(400, 1150, 260, "#cfefff", 0.3, 0.56, pulso=[0.1, 1.2])],
             cam(1.0, 1.05, (560, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 40, 3, max(0.7, d * 0.6), " °C", tam=130, color="#141414", capsula="#2ff3ffe6", y=520)],
             sfx=[(0.1, "subida", -18)])


@v.plano(113, "el pájaro más frío jamás medido: el colibrí escarchado de cerca y un trofeo de hielo")
def _(d):
    return P(NOCHE, [BG("bg_andes_noche"), OB("colibri_escarcha", 540, 1150, 760, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                     OB("trofeo", 860, 820, 220, z=0.6, keys=aparece(0.3, 0.35)), brillo(860, 820, 160, "#cfefff", 0.6, 0.59)],
             cam(1.0, 1.05, (600, 1050)), "corte", hud=[cap(0.2, d - 0.05, "RÉCORD", "#141414", "#ffd23fe6", 130, y=520)], sfx=[(0.3, "ding", -16)])


@v.plano(119, "parecía muerto: el colibrí escarchado, inmóvil y ladeado")
def _(d):
    return P(NOCHE, [BG("bg_andes_noche"), OB("colibri_escarcha", 540, 1100, 620, z=0.55, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -6, "ease": "suave"}])],
             cam(1.05, 1.12, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "¿MUERTO?", "#ffffff", "#141428e6", 120, y=520)], sfx=[(0.1, "rumor", -22)], energia=0.3)


@v.plano(121, "al amanecer empieza a temblar: sale el sol y el pájaro tiembla")
def _(d):
    return P(SALA, [BG("bg_amanecer"), OB("colibri_letargo", 540, 1150, 560, z=0.55, keys=tiembla(540, 1150, 0.3, d, 6, 0.04))],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "TIEMBLA", "#141414", "#ffd23fe6", 120, y=520)], sfx=[(0.3, "tictac", -22, {"dur": 1.2, "ritmo": 0.06})])


@v.plano(126, "se calienta poco a poco: el termómetro sube con la luz del amanecer")
def _(d):
    return P(SALA, [BG("bg_amanecer"), OB("colibri_letargo", 380, 1150, 440, z=0.55, keys=tiembla(380, 1150, 0.0, d, 3, 0.05)),
                    OB("termometro", 800, 1050, 260, z=0.6), flecha([[960, 1300], [960, 760]], 0.2, max(0.7, d * 0.7), ORO, 12, z=0.65)],
             cam(1.0, 1.04, (600, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 3, 40, max(0.7, d * 0.6), " °C", tam=130, color="#141414", capsula="#ffd23fe6", y=520)], sfx=[(0.1, "subida", -20)])


@v.plano(131, "y su corazón vuelve a dispararse: el colibrí arranca a volar y el electro vuelve a llenarse")
def _(d):
    return P(VERDE, [BG("bg_jardin")] + colibri(560, 1000, 820, d, keys=[{"t": 0, "y": 1150, "escala": 0.85}, {"t": min(0.5, d * 0.4), "y": 980, "escala": 1.0, "ease": "rebote"}])
             + [brillo(520, 1030, 90, "#ff3a5a", 0.7, 0.6, pulso=[0.25, 0.1]), ecg(40, 1040, 1560, picos(16), 0.1, max(0.8, d * 0.8), ROJO, 110)],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "¡ARRANCA!", "#141414", "#5dff8ae6", 120, y=520)],
             sfx=[(0.1, "whoosh", -16), (0.2, "tictac", -20, {"dur": 1.2, "ritmo": 0.05})], energia=0.8)


@v.plano(137, "¿lo sabías? (bucle): el colibrí enorme vuelve a batir las alas delante de la flor")
def _(d):
    return P(VERDE, [BG("bg_jardin"), PZ("flor_tubo", 170, 1700, 900, z=0.4)] + colibri(600, 1000, 980, d, keys=[{"t": 0, "rot": -8}, {"t": d, "rot": -4}])
             + [brillo(600, 1040, 120, "#ff3a5a", 0.7, 0.6, pulso=[0.25, 0.1])],
             cam(1.0, 1.1, (600, 1050)), "corte", sfx=[(0.1, "whoosh", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=520):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(2, "micro: el electro lleno de picos", mas=0.15)(micro(SALA, lambda d: [BG("bg_cerebro"), ecg(40, 1040, 1100, picos(18), 0.0, 0.3, ROJO, 260)], sfx="tic"))
v.plano(30, "micro: 20 por segundo")(micro(SALA, lambda d: [BG("bg_cerebro")] + corazon(540, 1100, 700, d, 0.08, amp=0.06), "20", cap_f="#ff3d3de6", col="#ffffff", sfx="golpe"))
v.plano(76, "micro: 40 latidos")(micro(NOCHE, lambda d: [BG("bg_andes_noche")] + corazon(540, 1100, 700, d, 1.0, amp=0.05), "40", cap_f="#2ff3ffe6", sfx="golpe"))
v.plano(111, "micro: 3 °C")(micro(NOCHE, lambda d: [BG("bg_andes_noche"), OB("colibri_escarcha", 540, 1050, 900, z=0.55)], "3 °C", cap_f="#2ff3ffe6", sfx="tic", foco=(540, 950)))

golpes(v, n=9, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-f-02-corazon-colibri", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1211, "db": -13},
            claves=["Mil", "doscientos", "latidos", "colibrí", "corazón", "vuela", "setenta", "veinte", "segundo", "energía", "néctar",
                    "noche", "comer", "hambre", "letargo", "hibernación", "cuarenta", "grados", "noventa", "cinco", "Andes", "Perú",
                    "tres", "frío", "muerto", "temblar", "calienta", "dispararse"],
            ep_extra={"sfx_bajo_voz": True})
