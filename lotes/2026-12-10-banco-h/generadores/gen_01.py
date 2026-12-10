"""01 · La cola de los cometas va delante (siempre apunta en contra del Sol) — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-h.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import math, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210h as C  # noqa: E402
from comun_1210h import *  # noqa: E402,F401,F403
import ilus_1210h  # noqa: E402

SVG = ilus_1210h.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
AZUL = ["#040818", "#0c1640"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


def esp(n="violeta"):
    return BG(n if n.startswith("bg_") else "bg_esp_" + n)


def pos_cometa(hx, hy, ang, ancho):
    """Centro de la pieza `cometa_*` (1600×700, cabeza en 180,260) para que la cabeza quede en (hx, hy) con la cola girada `ang` grados."""
    s = ancho / 1600
    ox, oy = (180 - 800) * s, (260 - 350) * s
    a = math.radians(ang)
    return hx - (ox * math.cos(a) - oy * math.sin(a)), hy - (ox * math.sin(a) + oy * math.cos(a))


def cometa_k(t, hx, hy, ang, ancho, **k):
    x, y = pos_cometa(hx, hy, ang, ancho)
    return {"t": round(t, 3), "x": round(x, 1), "y": round(y, 1), "rot": round(ang, 2), **k}


def cometa(n, hx, hy, ang, ancho, z=0.5, keys=None, **k):
    x, y = pos_cometa(hx, hy, ang, ancho)
    return OB(n, x, y, ancho, z=z, keys=keys or [], **k)


def huye(n, sx, sy, hx0, hy0, hx1, hy1, ancho, d, z=0.5, t0=0.0, t1=None):
    """Cometa que va de (hx0,hy0) a (hx1,hy1) con la cola siempre en contra del Sol (sx, sy)."""
    t1 = d if t1 is None else t1
    ks = []
    for k in range(9):
        u = k / 8
        hx, hy = hx0 + (hx1 - hx0) * u, hy0 + (hy1 - hy0) * u
        ang = math.degrees(math.atan2(hy - sy, hx - sx))
        ks.append(cometa_k(t0 + (t1 - t0) * u, hx, hy, ang, ancho, ease="lineal"))
    return OB(n, ks[0]["x"], ks[0]["y"], ancho, z=z, keys=ks)


def orbita(n, sx, sy, a, b, ang0, ang1, ancho, d, z=0.5, t0=0.0, t1=None, cx=None):
    """Cometa que recorre un arco de elipse (centro cx, semiejes a, b) alrededor del Sol; la cola, siempre en contra del Sol."""
    t1 = d if t1 is None else t1
    cx = sx if cx is None else cx
    ks = []
    for k in range(17):
        u = k / 16
        th = math.radians(ang0 + (ang1 - ang0) * u)
        hx, hy = cx + a * math.cos(th), sy + b * math.sin(th)
        ang = math.degrees(math.atan2(hy - sy, hx - sx))
        ks.append(cometa_k(t0 + (t1 - t0) * u, hx, hy, ang, ancho, ease="lineal"))
    return OB(n, ks[0]["x"], ks[0]["y"], ancho, z=z, keys=ks)


def viento(x, y, ancho, d, z=0.35, op=0.8):
    """Partículas del viento solar que salen hacia la derecha, en bucle."""
    return [OB("viento_solar", x, y, ancho, z=z, keys=[{"t": 0, "x": x - 200, "op": op}, {"t": d, "x": x + 300, "op": op, "ease": "lineal"}]),
            OB("viento_solar", x - 600, y + 120, ancho * 0.8, z=z, keys=[{"t": 0, "x": x - 800, "op": op * 0.7}, {"t": d, "x": x - 200, "op": op * 0.7, "ease": "lineal"}])]


@v.plano(0, "gancho: un cometa enorme se aleja del Sol (a la izquierda) y su cola va por delante, hacia donde viaja")
def _(d):
    return P(NEGRO, [esp("violeta")] + sol(-80, 1000, 260, z=0.3) + viento(520, 1000, 1300, d, op=0.5)
             + [huye("cometa_dos", -80, 1000, 300, 1050, 470, 1000, 1700, d, z=0.5),
                lineas_vel(300, 1060, 2, "#cfefffaa")[0], lineas_vel(260, 1000, 3, "#cfefffaa")[1]],
             cam(1.12, 1.0, (560, 1000)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.2, "rumor", -18), (0.5, "brillo", -18)], energia=0.6)


@v.plano(4, "así se aleja un cometa: plano general, el Sol pequeño a la izquierda y el cometa que se va hacia la derecha")
def _(d):
    return P(NEGRO, [esp("violeta")] + sol(130, 1050, 120, z=0.3)
             + [huye("cometa_dos", 130, 1050, 420, 1050, 620, 1000, 900, d, z=0.5),
                flecha([[380, 1240], [820, 1240]], 0.2, 0.7, LIMA, 10, z=0.6)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "SE ALEJA", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(9, "su cola no va detrás: la cola fantasma detrás del cometa se tacha y la de verdad brilla delante")
def _(d):
    return P(NEGRO, [esp("petroleo")] + sol(-20, 1100, 140, z=0.3)
             + [cometa("cometa_dos", 560, 1100, 180, 900, z=0.35, keys=[{"t": 0, "op": 0.0}, {"t": 0.15, "op": 0.35}]),
                cometa("cometa_dos", 560, 1100, 0, 900, z=0.5, keys=[{"t": 0, "op": 0.0}, {"t": 0.6, "op": 0.0}, {"t": 0.9, "op": 1.0}])]
             + tacha(380, 1110, 0.35, 110),
             cam(1.0, 1.05, (520, 1100)), "corte", hud=[cap(0.15, d - 0.05, "¿DETRÁS? NO", "#ffffff", "#ff3d3de6", 110, y=600)],
             sfx=[(0.35, "zap", -18), (0.8, "brillo", -18)])


@v.plano(14, "siempre apunta en contra del Sol: el Sol en el centro y cuatro cometas alrededor, todas las colas hacia fuera")
def _(d):
    sx, sy = 540, 1050
    els = [esp("petroleo")] + sol(sx, sy, 130, z=0.3)
    for i, (dx, dy) in enumerate(((-230, -200), (230, -180), (-220, 230), (230, 220))):
        hx, hy = sx + dx, sy + dy
        ang = math.degrees(math.atan2(dy, dx))
        ti = 0.05 + i * 0.18
        els.append(cometa("cometa_dos", hx, hy, ang, 480, z=0.5, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 0}, {"t": ti + 0.15, "op": 1}]))
        els.append(flecha([[sx + dx * 0.5, sy + dy * 0.5], [sx + dx * 0.85, sy + dy * 0.85]], ti, ti + 0.3, ORO, 7, z=0.55))
    return P(NEGRO, els, cam(1.0, 1.06, (sx, sy)), "corte", hud=[cap(0.2, d - 0.05, "CONTRA EL SOL", "#141414", "#ffd23fe6", 104, y=560)],
             sfx=[(0.1, "pop", -18), (0.3, "pop", -18), (0.5, "pop", -18), (0.7, "pop", -18)])


@v.plano(20, "¿por qué?: la cabeza del cometa de cerca, brillando, con la pregunta")
def _(d):
    return P(NEGRO, [esp("ambar"), cometa("cometa_dos", 360, 1150, -15, 2400, z=0.5, keys=[]),
                     brillo(360, 1150, 260, "#bff4ff", 0.5, 0.55, pulso=[0.12, 0.8])],
             cam(1.0, 1.08, (420, 1100)), "corte", hud=[cap(0.0, d - 0.03, "¿POR QUÉ?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "senal", -18)])


@v.plano(22, "un cometa es una bola de hielo y polvo: el núcleo, una roca sucia con placas de hielo, gira de cerca")
def _(d):
    return P(AZUL, [esp("ambar"), OB("nucleo", 560, 1080, 1100, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": 0}, {"t": d, "rot": 12, "ease": "suave"}])],
             cam(1.0, 1.06, (600, 1080)), "corte", hud=[cap(0.02, d - 0.03, "HIELO Y POLVO", "#141414", "#2ff3ffe6", 104, y=600)], sfx=[(0.05, "golpe", -16)])


@v.plano(31, "al acercarse al Sol: el núcleo avanza hacia el Sol, que asoma enorme por la izquierda")
def _(d):
    return P(NEGRO, [esp("bg_espacio")] + sol(-40, 1050, 300, z=0.3)
             + [OB("nucleo", 760, 1050, 700, z=0.5, keys=[{"t": 0, "x": 880, "rot": 0}, {"t": d, "x": 640, "rot": -10, "ease": "suave"}]),
                brillo(-40, 1050, 700, "#ffcf6a", 0.4, 0.31, keys=[{"t": 0, "op": 0.5}, {"t": d, "op": 1}])],
             cam(1.0, 1.06, (520, 1050)), "corte", hud=[cap(0.02, d - 0.03, "AL SOL", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "rumor", -18)])


@v.plano(35, "el hielo se convierte en gas y suelta polvo: del lado del Sol salen chorros blancos")
def _(d):
    t = min(0.5, d * 0.3)
    return P(NEGRO, [esp("bg_espacio")] + sol(-60, 1050, 260, z=0.3)
             + [OB("nucleo", 620, 1050, 900, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}, {"t": d, "rot": -4}]),
                OB("nucleo_chorros", 620, 1050, 900, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1, "escala": 1.0}, {"t": d, "escala": 1.04, "rot": -4}])]
             + [polvo("#e8f8ff", 40, (300, 800, 700, 1300), 3)],
             cam(1.0, 1.07, (560, 1050), temblor=2), "corte", hud=[cap(t, d - 0.05, "GAS Y POLVO", "#141414", "#2ff3ffe6", 110, y=600)],
             sfx=[(t, "roce", -16)])


@v.plano(44, "y el Sol sopla: el Sol de cerca lanza el viento solar, rayas amarillas que salen hacia fuera")
def _(d):
    return P(NEGRO, [esp("ambar")] + sol(200, 1050, 330, z=0.3) + viento(720, 1000, 1200, d, z=0.4, op=0.95) + viento(760, 1250, 1000, d, z=0.4, op=0.8),
             cam(1.0, 1.05, (440, 1050)), "corte", hud=[cap(0.2, d - 0.05, "VIENTO SOLAR", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "whoosh", -14)], energia=0.7)


@v.plano(53, "a unos cuatrocientos kilómetros por segundo: las partículas pasan rapidísimo y corre la cifra")
def _(d):
    return P(NEGRO, [esp("ambar")] + sol(-120, 1100, 260, z=0.3) + viento(560, 1000, 1400, d * 0.5, z=0.4, op=1) + viento(600, 1250, 1300, d * 0.5, z=0.4, op=1)
             + lineas_vel(900, 900, 4, "#fff2b0cc") + lineas_vel(960, 1300, 5, "#fff2b0cc"),
             cam(1.0, 1.06, (540, 1080), temblor=3), "corte",
             hud=[contador(0.1, d - 0.05, 0, 400, max(0.6, d * 0.5), " KM/S", tam=120, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.05, "whoosh", -14), (0.3, "subida", -20)], energia=0.85)


@v.plano(59, "ese viento empuja el gas y forma una cola azul: el viento choca con la cabeza y crece la cola azul")
def _(d):
    t = max(0.6, d * 0.55)
    return P(NEGRO, [esp("petroleo")] + sol(-100, 1050, 200, z=0.3) + viento(400, 1050, 1000, d, z=0.36, op=0.6)
             + [cometa("cometa_cabeza", 260, 1050, 0, 1500, z=0.5),
                cometa("cometa_ion", 260, 1050, 0, 1500, z=0.49, keys=[{"t": 0, "op": 0, "ex": 0.4}, {"t": t, "op": 1, "ex": 1.0, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "COLA AZUL", "#ffffff", "#2a6affe6", 120, y=600)], sfx=[(0.2, "zap", -18)])


@v.plano(69, "recta como una flecha: una flecha cian recorre la cola azul de punta a punta")
def _(d):
    return P(NEGRO, [esp("petroleo"), cometa("cometa_ion", 180, 1050, -4, 1700, z=0.5, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": -2}]),
                     flecha([[260, 1180], [1040, 1130]], 0.1, max(0.5, d * 0.5), CIAN, 10, z=0.6)],
             cam(1.0, 1.04, (560, 1060)), "corte", hud=[cap(0.15, d - 0.05, "RECTA", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(0.1, "trazo", -18)])


@v.plano(73, "el polvo forma otra cola, blanca y curvada: la cola de polvo se abre en curva debajo")
def _(d):
    t = max(0.6, d * 0.5)
    return P(NEGRO, [esp("violeta"), cometa("cometa_ion", 200, 950, 0, 1500, z=0.5),
                     cometa("cometa_polvo", 200, 950, 0, 1500, z=0.49, keys=[{"t": 0, "op": 0, "ex": 0.4}, {"t": t, "op": 1, "ex": 1.0, "ease": "salida"}]),
                     flecha([[260, 1120], [600, 1200], [980, 1400]], 0.3, t + 0.3, ORO, 9, z=0.6)],
             cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.3, d - 0.05, "COLA DE POLVO", "#141414", "#fff0c0e6", 104, y=600)], sfx=[(0.3, "brillo", -18)])


@v.plano(81, "por eso muchos cometas tienen dos colas: una persona mira desde el campo de noche un cometa con sus dos colas")
def _(d):
    s = C.SUELO["bg_campo_noche"]
    return P(NEGRO, [BG("bg_campo_noche"), cometa("cometa_dos", 330, 640, 20, 1050, z=0.3, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                     brillo(330, 640, 160, "#bff4ff", 0.5, 0.31, pulso=[0.1, 1.0]),
                     PZ("mira_arriba", 760, s, 700, z=0.55, keys=[{"t": 0, "x": 790}, {"t": d, "x": 760, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "2 COLAS", "#141414", "#5dff8ae6", 130, y=560)], sfx=[(0.2, "brillo", -18)])


@v.plano(88, "mientras se acerca al Sol, la cola queda detrás: el cometa llega desde la izquierda hacia el Sol, con la cola detrás")
def _(d):
    sx, sy = 900, 1050
    return P(NEGRO, [esp("ambar")] + sol(sx, sy, 140, z=0.3)
             + [huye("cometa_dos", sx, sy, 200, 1150, 560, 1080, 900, d, z=0.5),
                flecha([[160, 1300], [560, 1250]], 0.1, 0.6, LIMA, 9, z=0.6)],
             cam(1.0, 1.05, (560, 1080)), "corte", hud=[cap(0.4, d - 0.05, "COLA DETRÁS", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(97, "pero cuando da la vuelta: el cometa gira alrededor del Sol y la cola va girando, siempre hacia fuera")
def _(d):
    sx, sy = 640, 1080
    return P(NEGRO, [esp("ambar")] + sol(sx, sy, 110, z=0.3)
             + [orbita("cometa_dos", sx, sy, 250, 250, 180, 360 + 10, 700, d, z=0.5),
                flecha([[sx - 300, sy + 60], [sx - 200, sy + 250], [sx, sy + 310], [sx + 220, sy + 240], [sx + 310, sy + 40]], 0.1, d - 0.1, ORO, 7, disc=[20, 14], z=0.45)],
             cam(1.0, 1.05, (sx, sy)), "corte", hud=[cap(0.1, d - 0.05, "PERO…", "#ffffff", "#ff3d3de6", 130, y=560)], sfx=[(0.1, "subida", -18)], energia=0.5)


@v.plano(105, "la cola va por delante: el cometa se aleja hacia la derecha con la cola abriendo camino")
def _(d):
    sx, sy = 120, 1100
    return P(NEGRO, [esp("petroleo")] + sol(sx, sy, 150, z=0.3)
             + [huye("cometa_dos", sx, sy, 300, 1120, 560, 1060, 1300, d, z=0.5),
                flecha([[300, 1320], [900, 1300]], 0.1, 0.5, LIMA, 10, z=0.6)],
             cam(1.05, 1.0, (560, 1100)), "corte", hud=[cap(0.15, d - 0.05, "¡DELANTE!", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "impacto", -16)], energia=0.8)


@v.plano(110, "¿y cuánto puede medir?: el cometa cruza la pantalla de punta a punta y la cámara se aleja")
def _(d):
    return P(NEGRO, [esp("bg_via_lactea"), cometa("cometa_dos", 120, 800, 25, 1900, z=0.5)],
             cam(1.25, 1.0, (500, 1000)), "corte", hud=[cap(0.1, d - 0.05, "¿CUÁNTO MIDE?", "#141414", "#ff3df2e6", 104, y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(114, "la del cometa Hyakutake: un cometa enorme sobre el campo de noche, con su cola cruzando todo el cielo")
def _(d):
    return P(NEGRO, [BG("bg_campo_noche"), cometa("cometa_dos", 900, 540, 160, 1800, z=0.3, keys=[{"t": 0, "op": 0.6}, {"t": 0.5, "op": 1}]),
                     brillo(900, 540, 200, "#bff4ff", 0.6, 0.31, pulso=[0.1, 1.0])],
             cam(1.0, 1.06, (600, 900)), "corte", hud=[cap(0.02, d - 0.03, "HYAKUTAKE", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.2, "brillo", -18)])


@v.plano(119, "medía más de quinientos millones de kilómetros: una regla recorre la cola mientras corre la cifra")
def _(d):
    return P(NEGRO, [esp("petroleo"), cometa("cometa_dos", 120, 1050, 0, 1900, z=0.5),
                     flecha([[140, 1350], [1060, 1350]], 0.1, max(0.6, d * 0.6), ORO, 10, z=0.6)],
             cam(1.0, 1.04, (560, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 500, max(0.6, d * 0.6), " MILLONES KM", contar_prefijo="+", tam=96, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "trazo", -18)])


@v.plano(125, "más de tres veces la distancia de la Tierra al Sol: tres tramos Tierra-Sol caben a lo largo de la cola")
def _(d):
    els = [esp("petroleo"), OB("tierra_azul", 1000, 1330, 110, z=0.6, keys=aparece(0.0, 0.3))] + sol(100, 1330, 70, z=0.55)
    for i in range(3):
        ti = 0.2 + i * min(0.3, d / 6)
        x0 = 120 + i * 300
        els.append(flecha([[x0, 1240], [x0 + 280, 1240]], ti, ti + 0.25, CIAN, 9, z=0.6))
    els.append(cometa("cometa_ion", 100, 900, 0, 1500, z=0.5))
    return P(NEGRO, els, cam(1.0, 1.04, (560, 1200)), "corte", hud=[cap(0.3, d - 0.05, "×3 TIERRA–SOL", "#141414", "#2ff3ffe6", 104, y=600)],
             sfx=[(0.2, "pop", -18), (0.45, "pop", -18), (0.7, "pop", -18)])


@v.plano(136, "¿lo sabías? (bucle): el cometa enorme se aleja del Sol con la cola por delante, como al principio")
def _(d):
    return P(NEGRO, [esp("violeta")] + sol(-80, 1000, 260, z=0.3) + viento(520, 1000, 1300, d, op=0.5)
             + [huye("cometa_dos", -80, 1000, 330, 1040, 420, 1010, 1700, d, z=0.5)],
             cam(1.0, 1.1, (560, 1000)), "corte", sfx=[(0.1, "whoosh", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(57, "micro: 400 km/s")(micro(NEGRO, lambda d: [esp("violeta")] + viento(540, 1080, 1500, d, op=1), "400 KM/S", sfx="whoosh"))
v.plano(28, "micro: el hielo de cerca")(micro(AZUL, lambda d: [esp("violeta"), OB("nucleo", 520, 1080, 1700, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 5}])],
                                           "HIELO", cap_f="#2ff3ffe6", sfx="tic", foco=(500, 1000)))

golpes(v, n=7, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-h-01-cola-cometas", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1210, "db": -13},
            claves=["cola", "delante", "cometa", "detrás", "Sol", "qué", "hielo", "polvo", "gas", "sopla", "viento", "cuatrocientos", "segundo",
                    "azul", "flecha", "blanca", "curvada", "dos", "colas", "acerca", "vuelta", "aleja", "medir", "Hyakutake", "quinientos",
                    "millones", "tres", "Tierra"],
            ep_extra={"sfx_bajo_voz": True})
