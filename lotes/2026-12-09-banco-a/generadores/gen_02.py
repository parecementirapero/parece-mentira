"""02 · Dos latidos por minuto (el corazón de la ballena azul) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-a.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209a as C  # noqa: E402
from comun_1209a import *  # noqa: E402,F401,F403
import ilus_1209a  # noqa: E402

SVG = ilus_1209a.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
MAR = ["#062448", "#020a18"]
CLARO = ["#5aa8e0", "#031226"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SM = C.SUELO["bg_mar_superficie"]


def ballena(x, y, ancho, d, keys=None, z=0.5, fps=2.2):
    """La ballena nadando: la cola sube y baja (dos fotogramas) y el cuerpo con las `keys` comunes."""
    return flip(["ballena_a", "ballena_b"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


def ecg(x0, x1, y, picos, t0, t1, color=LIMA, alto=150, z=0.7):
    """Electrocardiograma que se dibuja de izquierda a derecha con un pico en cada fracción de `picos` (0..1)."""
    pts = [[x0, y]]
    for p in sorted(picos):
        x = x0 + (x1 - x0) * p
        pts += [[x - 30, y], [x - 15, y + alto * 0.18], [x, y - alto], [x + 15, y + alto * 0.45], [x + 30, y]]
    pts.append([x1, y])
    return flecha(pts, t0, t1, color, 8, punta=False, z=z)


def latidos(t0, d, periodo, amp=0.09):
    """Claves de escala de un corazón que late cada `periodo` s."""
    ks, t = [{"t": 0, "escala": 1.0}], t0
    while t < d:
        ks += [{"t": round(t, 3), "escala": 1.0}, {"t": round(t + 0.12, 3), "escala": 1 + amp, "ease": "salida"}, {"t": round(t + 0.35, 3), "escala": 1.0, "ease": "suave"}]
        t += periodo
    return ks


def corazon(x, y, ancho, d, periodo, t0=0.1, z=0.55, amp=0.09, keys=()):
    return [brillo(x, y, ancho * 0.7, "#ff4a4a", 0.35, z - 0.01, pulso=[0.15, periodo]), OB("corazon", x, y, ancho, z=z, keys=list(keys) + latidos(t0, d, periodo, amp))]


def golpes_sfx(t0, d, periodo, db=-14):
    out, t = [], t0
    while t < d:
        out.append((round(t, 3), "golpe", db))
        t += periodo
    return out


@v.plano(0, "gancho: un corazón enorme late en el mar oscuro y el electro dibuja un pico")
def _(d):
    return P(MAR, [BG("bg_oceano")] + corazon(540, 1050, 760, d, max(0.9, d * 0.55), 0.05, keys=arranque(540, 1050, d, "abajo", 220, 30))
             + [ecg(40, 1040, 1500, [0.3], 0.0, max(0.8, d * 0.8))],
             cam(1.15, 1.0, (540, 1050)), vineta=0.45, sfx=[(0.05, "golpe", -10), (0.3, "whoosh", -18)] + golpes_sfx(0.05 + max(0.9, d * 0.55), d, 9))


@v.plano(4, "así late una ballena azul: la ballena enorme cruza nadando y su corazón brilla por dentro")
def _(d):
    k = [{"t": 0, "x": 760, "y": 1080}, {"t": d, "x": 440, "y": 1050, "ease": "lineal"}]
    return P(MAR, [BG("bg_oceano")] + ballena(760, 1080, 1700, d, k) + [brillo(440, 1137, 90, "#ff4a4a", 0.7, 0.56, keys=[{"t": 0, "x": 760 - 321}, {"t": d, "x": 440 - 321, "ease": "lineal"}], pulso=[0.3, 0.9])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "BALLENA AZUL", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "agua", -18)])


@v.plano(9, "es el animal más grande del mundo: la ballena pasa tan cerca que no cabe en la pantalla; un buceador minúsculo")
def _(d):
    return P(MAR, [BG("bg_oceano")] + ballena(540, 1100, 3000, d, [{"t": 0, "x": 1500}, {"t": d, "x": 600, "ease": "lineal"}], fps=1.6)
             + [OB("krill", 160, 1500, 260, z=0.3, keys=[{"t": 0, "x": 180}, {"t": d, "x": 140}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "EL MÁS GRANDE", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "rumor", -16)])


@v.plano(16, "su corazón pesa unos ciento ochenta kilos: el corazón cae sobre una báscula y la aguja sube")
def _(d):
    s = C.SUELO["bg_oficina_gris"]
    t = min(0.55, d * 0.35)
    return P(["#141428", "#06060e"], [BG("bg_oficina_gris"), PZ("bascula", 540, s, 700, z=0.5),
                                     OB("corazon", 540, 870, 380, z=0.55, keys=cae(0.0, t, 300, 870))],
             cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[contador(t, d - 0.05, 0, 180, max(0.5, d * 0.45), " KG", tam=130, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(t * 0.75, "golpe", -12)])


@v.plano(24, "como tres personas juntas: tres personas aparecen en fila al lado del corazón")
def _(d):
    s = C.SUELO["bg_oficina_gris"]
    els = [BG("bg_oficina_gris"), OB("corazon", 200, 1100, 320, z=0.55, keys=latidos(0.3, d, 0.9, 0.05)), flecha([[330, 1100], [400, 1100]], 0.05, 0.3, ORO, 10, z=0.6)]
    for i, (p, x) in enumerate((("voluntario_1", 520), ("investigadora", 720), ("medico_1", 920))):
        els.append(PZ(p, x, s, 640, z=0.5 + i * 0.01, keys=aparece(0.1 + i * 0.15, 0.35)))
    return P(["#141428", "#06060e"], els, cam(1.0, 1.04, (560, 1100)), "corte", hud=[cap(0.3, d - 0.05, "= 3 PERSONAS", "#141414", "#ffd23fe6", 110, y=560)],
             sfx=[(0.1, "pop", -18), (0.25, "pop", -18), (0.4, "pop", -18)])


@v.plano(28, "en dos mil diecinueve: la bahía en calma y el año que corre")
def _(d):
    return P(CLARO, [BG("bg_mar_superficie"), OB("soplo", 820, SM - 220, 260, z=0.4, keys=[{"t": 0, "op": 0, "escala": 0.6}, {"t": 0.4, "op": 1, "escala": 1.0, "ease": "salida"}, {"t": d, "op": 0.4, "escala": 1.2}])],
             cam(1.0, 1.04, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2019, max(0.5, d * 0.5), "", miles=False, tam=150, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.4, "agua", -18)])


@v.plano(32, "un equipo de Stanford salió en lancha: la lancha naranja cruza la bahía con dos investigadores")
def _(d):
    k = [{"t": 0, "x": 1150}, {"t": d, "x": 520, "ease": "salida"}]
    return P(CLARO, [BG("bg_mar_superficie"), {**PZ("investigadora", 0, SM + 50, 380, z=0.5), "keys": [{"t": 0, "x": 1090}, {"t": d, "x": 460, "ease": "salida"}]},
                     {**PZ("medico_1", 0, SM + 50, 380, z=0.51), "keys": [{"t": 0, "x": 1240}, {"t": d, "x": 610, "ease": "salida"}]},
                     OB("lancha", 1150, SM + 30, 700, z=0.55, keys=k + [{"t": 0, "rot": -2}, {"t": d, "rot": 1}])] + lineas_vel(1400, SM + 30, 2, "#ffffffaa"),
             cam(1.0, 1.05, (620, 950)), "corte", hud=[cap(0.3, d - 0.05, "STANFORD", "#ffffff", "#c8301ee6", 110, y=560)], sfx=[(0.1, "agua", -16), (0.2, "whoosh", -18)])


@v.plano(42, "a la bahía de Monterrey, en California: la lancha frena y al fondo sale el soplido de una ballena")
def _(d):
    return P(CLARO, [BG("bg_mar_superficie"), PZ("investigadora", 430, SM + 50, 380, z=0.5), PZ("medico_1", 580, SM + 50, 380, z=0.51),
                     OB("lancha", 520, SM + 30, 700, z=0.55, keys=[{"t": 0, "rot": 1}, {"t": d, "rot": -1}]),
                     OB("ballena_a", 880, SM + 60, 700, z=0.35, keys=[{"t": 0, "y": SM + 120}, {"t": d, "y": SM + 60, "ease": "suave"}]),
                     OB("soplo", 760, SM - 180, 240, z=0.36, keys=[{"t": 0.3, "op": 0, "escala": 0.5}, {"t": 0.8, "op": 1, "escala": 1.0, "ease": "salida"}])],
             cam(1.0, 1.04, (620, 950)), "corte", hud=[cap(0.15, d - 0.05, "MONTERREY", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.5, "agua", -14)])


@v.plano(49, "con una pértiga de seis metros: la pértiga sale de la lancha hacia la ballena")
def _(d):
    t = max(0.5, d * 0.5)
    return P(CLARO, [BG("bg_mar_superficie"), OB("ballena_a", 820, SM + 60, 900, z=0.35), PZ("investigadora", 300, SM + 50, 420, z=0.5),
                     OB("pertiga", 560, SM - 200, 640, z=0.55, keys=[{"t": 0, "x": 120, "rot": 8}, {"t": t, "x": 560, "rot": 14, "ease": "salida"}]),
                     OB("lancha", 260, SM + 30, 640, z=0.56)],
             cam(1.0, 1.05, (560, 950)), "corte", hud=[cap(0.2, d - 0.05, "6 METROS", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(55, "le pegaron a una ballena un sensor con ventosas junto a la aleta: el sensor cae sobre la piel y se queda pegado")
def _(d):
    t = min(0.6, d * 0.35)
    return P(CLARO, [BG("bg_oceano"), OB("ballena_a", 1000, 1150, 2600, z=0.4, keys=[{"t": 0, "x": 1020}, {"t": d, "x": 980}]),
                     OB("sensor", 560, 980, 300, z=0.6, keys=[{"t": 0, "y": 500, "rot": -15}, {"t": t, "y": 975, "rot": 0, "ease": "bote"}]),
                     senala(560, 990, t, d - 0.05, 190, ORO)],
             cam(1.0, 1.05, (580, 1050)), "corte", hud=[cap(t, d - 0.05, "VENTOSAS", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(t * 0.8, "golpe", -12), (t + 0.05, "pop", -16)])


@v.plano(68, "lo llevó ocho horas y media: la ballena nada con el sensor y la cifra cuenta")
def _(d):
    k = [{"t": 0, "x": 760}, {"t": d, "x": 360, "ease": "lineal"}]
    return P(MAR, [BG("bg_oceano")] + ballena(760, 1150, 1700, d, k) + [OB("sensor", 0, 0, 70, z=0.6, keys=[{"t": 0, "x": 760 - 290, "y": 1110}, {"t": d, "x": 360 - 290, "y": 1110, "ease": "lineal"}]),
                brillo(0, 1100, 40, LIMA, 0.8, 0.61, pulso=[0.4, 0.6], keys=[{"t": 0, "x": 760 - 290}, {"t": d, "x": 360 - 290, "ease": "lineal"}]),
                OB("krill", 900, 1550, 300, z=0.3, keys=[{"t": 0, "x": 920}, {"t": d, "x": 860}])],
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 8.5, max(0.6, d * 0.55), " HORAS", decimales=1, tam=120, color="#141414", capsula="#2ff3ffe6", y=600)], sfx=[(0.1, "senal", -20)])


@v.plano(74, "¿y qué descubrieron?: el electro aparece en una pantalla y se pone a dibujar")
def _(d):
    s = C.SUELO["bg_oficina_gris"]
    return P(["#141428", "#06060e"], [BG("bg_oficina_gris"), OB("pantalla_ordenador", 540, 1080, 760, z=0.5),
                   {"tipo": "forma", "forma": "rect", "ancho": 716, "alto": 406, "relleno": "#06121c", "x": 538, "y": 980, "z": 0.505},
                   PZ("investigadora", 140, s, 620, z=0.55),
                   OB("sensor", 860, 1320, 220, z=0.56, keys=late(0.1, 2, 0.1)), brillo(930, 1290, 40, LIMA, 0.8, 0.57, pulso=[0.4, 0.5]),
                   ecg(200, 870, 1020, [0.5], 0.2, max(0.6, d * 0.8), alto=130)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "¿QUÉ VIERON?", "#141414", "#ff3df2e6", 110, y=600)], sfx=[(0.1, "senal", -16)])


@v.plano(77, "al bajar a buscar comida: la ballena se hunde de cabeza hacia una nube de krill")
def _(d):
    return P(MAR, [BG("bg_oceano"), OB("krill_nube", 540, 1500, 1000, z=0.35, keys=[{"t": 0, "y": 1560}, {"t": d, "y": 1480}])]
             + ballena(600, 900, 1500, d, [{"t": 0, "x": 760, "y": 760, "rot": -28}, {"t": d, "x": 460, "y": 1100, "rot": -32, "ease": "suave"}], fps=2.6)
             + [flecha([[860, 600], [700, 760]], 0.1, 0.6, CIAN, 8, z=0.6)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "A COMER", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.1, "agua", -16)])


@v.plano(82, "su corazón se frena: el corazón late muy despacio y el electro se estira")
def _(d):
    return P(MAR, [BG("bg_oceano")] + corazon(540, 1090, 600, d, 1.6, 0.2, amp=0.06) + [ecg(40, 1040, 1450, [0.25, 0.9], 0.0, d)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "SE FRENA", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.2, "golpe", -16)], energia=0.35)


@v.plano(86, "entre cuatro y ocho latidos por minuto: picos separados en el electro")
def _(d):
    return P(MAR, [BG("bg_oceano")] + corazon(540, 1090, 560, d, 1.2, 0.1, amp=0.06) + [ecg(40, 1040, 1450, [0.2, 0.55, 0.9], 0.0, d)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "4 – 8 / MIN", "#141414", "#5dff8ae6", 120, y=600)], sfx=golpes_sfx(0.1, d, 1.2, -16))


@v.plano(93, "y a veces solo dos: el electro casi plano, un pico solitario")
def _(d):
    return P(MAR, [BG("bg_oceano")] + corazon(540, 1090, 540, d, 9.0, 0.3, amp=0.05) + [ecg(40, 1040, 1450, [0.45], 0.0, d, ROJO)],
             cam(1.05, 1.15, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "2 / MIN", "#ffffff", "#ff3d3de6", 140, y=600)], sfx=[(0.3, "golpe", -14)], energia=0.25)


@v.plano(98, "así ahorra oxígeno: una barra de oxígeno baja muy despacio mientras la ballena bucea")
def _(d):
    return P(MAR, [BG("bg_oceano")] + ballena(540, 1250, 1300, d, [{"t": 0, "x": 640, "rot": -10}, {"t": d, "x": 460, "rot": -12}], fps=1.4)
             + [{"tipo": "barra", "ancho": 120, "alto": 520, "vertical": True, "color": CIAN, "fondo": "#ffffff30", "x": 930, "y": 900, "z": 0.7,
                 "keys": [{"t": 0, "progreso": 0.95}, {"t": d, "progreso": 0.82}]}],
             cam(1.0, 1.04, (560, 1100)), "corte", hud=[cap(0.2, d - 0.05, "OXÍGENO", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.2, "agua", -20)])


@v.plano(101, "pero al subir a respirar: la ballena sube, rompe la superficie y sopla")
def _(d):
    t = max(0.5, d * 0.5)
    return P(CLARO, [BG("bg_mar_superficie")] + ballena(540, SM + 80, 1400, d, [{"t": 0, "y": SM + 500, "rot": 18}, {"t": t, "y": SM + 80, "rot": 0, "ease": "salida"}])
             + [OB("soplo", 300, SM - 220, 320, z=0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0, "escala": 0.4}, {"t": t + 0.4, "op": 1, "escala": 1.0, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1000)), "corte", sfx=[(t, "ola", -14), (t + 0.1, "agua", -16)], energia=0.7)


@v.plano(106, "se dispara hasta treinta y siete latidos: el corazón late a toda prisa y el electro se llena de picos")
def _(d):
    return P(MAR, [BG("bg_oceano")] + corazon(540, 1090, 600, d, 0.32, 0.05, amp=0.1) + [ecg(40, 1040, 1450, [0.08 + 0.105 * k for k in range(9)], 0.0, d * 0.9, ROJO)],
             cam(1.0, 1.06, (540, 1100), temblor=2), "corte",
             hud=[contador(0.1, d - 0.05, 2, 37, max(0.6, d * 0.55), " / MIN", miles=False, tam=130, color="#ffffff", capsula="#ff3d3de6", y=600)],
             sfx=golpes_sfx(0.05, d, 0.32, -18), energia=0.9)


@v.plano(113, "casi al límite: la barra roja llega arriba del todo y parpadea")
def _(d):
    return P(["#0b0f24", "#1b1340"], [BG("bg_cerebro")] + corazon(340, 1050, 420, d, 0.3, 0.05, amp=0.1)
             + [{"tipo": "barra", "ancho": 140, "alto": 620, "vertical": True, "color": ROJO, "fondo": "#ffffff30", "x": 800, "y": 1050, "z": 0.7,
                 "keys": [{"t": 0, "progreso": 0.5}, {"t": min(0.5, d * 0.5), "progreso": 0.96, "ease": "salida"}]}],
             cam(1.0, 1.05, (560, 1050), temblor=2), "corte", hud=[cap(0.3, d - 0.05, "AL LÍMITE", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.4, "zap", -14)])


@v.plano(116, "por eso quizá no existe un animal más grande: detrás aparece la silueta de una ballena aún mayor y se tacha")
def _(d):
    t = min(0.7, d * 0.45)
    return P(MAR, [BG("bg_oceano"), OB("ballena_a", 540, 1050, 1900, z=0.3, keys=[{"t": 0, "op": 0, "ex": 1.3}, {"t": 0.3, "op": 0.25}]),
                   OB("ballena_b", 540, 1100, 1100, z=0.5, keys=[{"t": 0, "x": 600}, {"t": d, "x": 500, "ease": "suave"}])] + tacha(540, 1050, t, 260),
             cam(1.0, 1.04, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "¿MÁS GRANDE?", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(t, "zap", -14)])


@v.plano(125, "su corazón no podría latir más deprisa: el corazón tiembla al máximo y una flecha hacia arriba se tacha")
def _(d):
    return P(["#0b0f24", "#1b1340"], [BG("bg_cerebro")] + corazon(540, 1100, 580, d, 0.3, 0.05, amp=0.08, keys=tiembla(540, 1100, 0.0, d, 6))
             + [flecha([[880, 1300], [880, 800]], 0.1, 0.5, ROJO, 12, z=0.6)] + tacha(880, 1050, min(0.7, d * 0.5), 120),
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.2, d - 0.05, "NO PUEDE MÁS", "#ffffff", "#ff3d3de6", 110, y=600)], sfx=[(0.6, "zap", -14)])


@v.plano(132, "un corazón de ciento ochenta kilos que casi se para: el corazón late una vez en la oscuridad")
def _(d):
    return P(MAR, [BG("bg_oceano")] + corazon(540, 1100, 680, d, 2.2, 0.4, amp=0.07) + [ecg(40, 1040, 1500, [0.5], 0.0, d * 0.95)],
             cam(1.0, 1.08, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "180 KG", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.4, "golpe", -12)], energia=0.3)


@v.plano(142, "¿lo sabías? (bucle): el corazón enorme late otra vez, como al principio")
def _(d):
    return P(MAR, [BG("bg_oceano")] + corazon(540, 1050, 760, d, 0.9, 0.1) + [ecg(40, 1040, 1500, [0.3], 0.0, d)],
             cam(1.0, 1.12, (540, 1050)), "corte", sfx=[(0.1, "golpe", -12)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1050), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(21, "micro: 180 kg")(micro(["#141428", "#06060e"], lambda d: [BG("bg_oficina_gris"), PZ("bascula", 540, C.SUELO["bg_oficina_gris"], 700, z=0.5),
                                                                      OB("corazon", 540, 870, 380, z=0.55)], "180 KG", sfx="golpe", foco=(540, 900)))
v.plano(63, "micro: las ventosas de cerca, pegadas a la piel")(micro(MAR, lambda d: [BG("bg_oceano"), OB("ballena_a", 1400, 1500, 4200, z=0.4),
                                                                       OB("sensor", 540, 1050, 700, z=0.6, keys=late(0.05, 1, 0.08)),
                                                                       brillo(700, 960, 70, LIMA, 0.8, 0.61, pulso=[0.4, 0.6])], sfx="pop"))
v.plano(111, "micro: 37")(micro(MAR, lambda d: [BG("bg_oceano")] + corazon(540, 1100, 900, d, 0.3, 0.02, amp=0.1), "37", "#ffffff", "#ff3d3de6", "golpe"))
v.plano(53, "micro: la pértiga de cerca")(micro(CLARO, lambda d: [BG("bg_mar_superficie"), OB("pertiga", 540, 900, 1400, z=0.55, keys=[{"t": 0, "x": 400}, {"t": d, "x": 600}])],
                                                    "6 M", cap_f="#5dff8ae6", sfx="whoosh", foco=(700, 900)))
v.plano(97, "micro: dos")(micro(MAR, lambda d: [BG("bg_oceano")] + corazon(540, 1050, 900, d, 5, 0.05, amp=0.06), "2", "#ffffff", "#ff3d3de6", "golpe"))

golpes(v, n=6, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-a-02-corazon-ballena-azul", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1210, "db": -13},
            claves=["Dos", "latidos", "minuto", "ballena", "azul", "grande", "corazón", "ochenta", "kilos", "tres", "personas", "diecinueve",
                    "Stanford", "lancha", "Monterrey", "pértiga", "seis", "sensor", "ventosas", "ocho", "horas", "comida", "frena", "cuatro",
                    "dos", "oxígeno", "respirar", "treinta", "siete", "límite", "deprisa", "para"],
            ep_extra={"sfx_bajo_voz": True})
