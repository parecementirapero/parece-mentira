"""02 · Ese Sol ya es pasado — VERSIÓN 4 con el ESTILO DEL VÍDEO LARGO, para resubir (2026-12-11).
Misma voz (02-locucion.mp3 de la v3), mismos planos atados a las mismas palabras, mismo texto, música y claves que
`gen_02.py` (v3, la publicada). Se respetan las reglas de la v3 (DECISIONS «Variedad y claridad en los planos»): un solo
reloj («8 min 20 s»), sin reloj en el gancho ni en el cierre.
Cambios: gancho más fuerte (el Sol ya enorme, con granulación y protuberancias, subiendo y soltando un rayo de luz que
sale disparado con estela desde el fotograma 0), escenarios donde antes había paneles oscuros (el atardecer sobre el mar
para la persona que recibe la luz y para el reloj, el espacio detrás del Sol cortado, la grada vista desde arriba, la
cueva con hoguera) y la persona del vídeo dibujada con `ilus_personajes` (cara de perfil y de cuerpo entero en el cierre).
Uso: python3 -B gen_02_v4.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..", "..", "..")))
sys.dont_write_bytecode = True
from motor.denso import *  # noqa: E402,F401,F403
import ilus_tarde2  # noqa: E402  (v2: estilo del vídeo largo, 2026-12-11)

SVG = ilus_tarde2.generar(os.path.join(sys.argv[1], "_svg_lote"))
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)

DENTRO = ["#3a0a00", "#1a0400"]
TARDE = ["#2a1a4a", "#1a1030"]
SOL_R = 0.36       # radio del disco de sol_v / sol_apagado respecto al ancho de la pieza
TIE_R = 330 / 800  # radio de tierra_v respecto al ancho


def solv(x, y, ancho, keys=None, z=0.3, giro=2, halo=True, n="sol_v", op=None):
    """El Sol (pieza sol_v) con halo cálido que le sigue. `ancho` es el de la pieza (disco = 0,72 × ancho)."""
    out = []
    if halo:
        h = brillo(x, y, ancho * 0.9, "#ffcf6a", 0.5, z - 0.01, pulso=[0.06, 2.0])
        if keys:
            h["keys"] = [{k2: v2 for k2, v2 in k.items() if k2 in ("t", "x", "y", "ease")} for k in keys]
        out.append(h)
    s = IMG(n, ancho=ancho, x=x, y=y, z=z, keys=keys or [], anim={"girar": giro})
    if op is not None:
        s["op"] = op
    out.append(s)
    return out


def tierra_v(x, y, ancho, z=0.4, keys=None): return IMG("tierra_v", ancho=ancho, x=x, y=y, z=z, keys=keys or [])


def foton(x, y, z=0.7, ancho=120, keys=None):
    return IMG("foton", ancho=ancho, x=x, y=y, z=z, keys=keys or [], anim={"pulso": [0.12, 0.3]})


def corte(ancho=980, x=540, y=1050, z=0.5, keys=None, giro=3):
    return IMG("sol_corte", ancho=ancho, x=x, y=y, z=z, keys=keys or [], anim={"girar": giro})


def zigzag(cx, cy, r, n, sem):
    import random
    rr = random.Random(sem)
    pts, x, y = [[cx, cy]], cx, cy
    for _ in range(n):
        x = min(max(x + rr.uniform(-r, r), cx - 2.4 * r), cx + 2.4 * r)
        y = min(max(y + rr.uniform(-r, r), cy - 2.4 * r), cy + 2.4 * r)
        pts.append([round(x), round(y)])
    return pts


def por_camino(pts, t0, t1):
    """Claves x/y que recorren los puntos de una línea a velocidad constante entre t0 y t1."""
    import math
    L = [0.0]
    for a, b in zip(pts, pts[1:]):
        L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    return [{"t": round(t0 + (t1 - t0) * l / L[-1], 3), "x": p[0], "y": p[1], "ease": "lineal"} for p, l in zip(pts, L)]


# ================================================================== PLANOS
@v.plano(0, "gancho: el Sol, ya enorme, sube de golpe y suelta un rayo de luz que sale disparado con estela")
def _(d):
    t_r = 0.25
    t_f = min(d - 0.05, t_r + 0.9)
    return P(ESPACIO, [BG("bg_esp_ambar"), estrellas(50, 4),
             *solv(540, 1080, 1320, keys=arranque(540, 1080, d, "abajo", 600, 50) + [{"t": 0, "rot": -6}, {"t": d, "rot": 4, "ease": "lineal"}], giro=0),
             IMG("chispa", ancho=520, x=790, y=1230, z=0.45, keys=[{"t": t_r - 0.05, "op": 0, "escala": 0.3}, {"t": t_r + 0.05, "op": 1, "escala": 1.0, "ease": "golpe"}, {"t": t_r + 0.6, "op": 0, "escala": 1.4}]),
             flecha([[790, 1230], [1260, 1640]], t_r, t_f, "#fff3b0", 16, punta=False, z=0.6),
             flecha([[790, 1230], [1260, 1640]], t_r, t_f, "#ffffff", 5, punta=False, z=0.61),
             foton(790, 1230, ancho=230, z=0.62, keys=[{"t": 0, "op": 0}, {"t": t_r, "x": 790, "y": 1230, "op": 1}, {"t": t_f, "x": 1260, "y": 1640, "ease": "entrada"}]),
             *[fugaz(0.05 + k * 0.3, 1080 - k * 150, 150 + k * 90, 600 - k * 150, 450 + k * 90) for k in range(3)],
             polvo("#ffcf6a", 40, (0, 400, 1080, 1800), 2, "chispas")],
             cam(1.0, 1.25, (540, 1080), (640, 1150)), vineta=0.55,
             sfx=[(0.0, "subida", -13, {"dur": 0.5}), (t_r, "zap", -14), (0.45, "golpe", -15)])


@v.plano(5, "lo ves con retraso: el Sol a la izquierda, la Tierra a la derecha y la luz que todavía va de camino")
def _(d):
    return P(ESPACIO, [BG("bg_esp_petroleo"), estrellas(40, 5), *solv(160, 900, 640),
             tierra_v(900, 1010, 380, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
             flecha([[400, 930], [730, 990]], 0.05, d * 0.9, AMBAR, 8, [18, 14]),
             foton(400, 930, ancho=90, keys=[{"t": 0.05, "x": 400, "y": 930}, {"t": d * 0.9, "x": 700, "y": 985, "ease": "lineal"}])],
             cam(1.0, 1.05, (540, 960), (560, 960)), "desenfoque", hud=[amarillo(0.1, d - 0.05, "CON RETRASO", y=1360, color=AMBAR)])


@v.plano(9, "la luz que te da en la cara: la persona, de perfil y con los ojos cerrados, frente al Sol que se pone en el mar")
def _(d):
    fx_, fy_ = 520, 960       # la cara (nariz y mejilla) en pantalla
    return P(TARDE, [BG("bg_atardecer_mar"), *solv(900, 800, 360, z=0.2, giro=1),
             *[flecha([[830 - k * 4, 830 + k * 18], [fx_ + 70, fy_ - 90 + k * 50]], 0.05 + k * 0.1, d * 0.6, "#ffe08acc", 6, punta=False, z=0.55) for k in range(4)],
             IMG("cara_perfil", ancho=1000, x=300, y=1180, z=0.5, keys=[{"t": 0, "x": 280, "escala": 1.0}, {"t": d, "x": 310, "escala": 1.04, "ease": "suave"}]),
             brillo(fx_ + 20, fy_, 240, "#fff3b0", 0.0, 0.55, keys=[{"t": 0, "intensidad": 0.0}, {"t": d * 0.6, "intensidad": 0.55}]),
             polvo("#ffe08a", 40, (300, 600, 1080, 1400), 3)],
             cam(1.0, 1.06, (540, 1000), (520, 980)), sfx=[(0.1, "brillo", -18)])


@v.plano(17, "salió de allí: la luz sale de la superficie del Sol con estela")
def _(d):
    return P(ESPACIO, [BG("bg_esp_ambar"), *solv(480, 1040, 1150, giro=3),
             flecha([[760, 880], [1180, 640]], 0.05, d * 0.95, "#fff3b0", 10, punta=False, z=0.6),
             foton(760, 880, ancho=150, keys=[{"t": 0, "x": 760, "y": 880, "op": 0}, {"t": 0.08, "op": 1}, {"t": d * 0.95, "x": 1180, "y": 640, "ease": "entrada"}])],
             cam(1.0, 1.12, (540, 960), (700, 860)), "zoom", sfx=[(0.1, "zap", -20)])


@v.plano(22, "ocho minutos y veinte segundos: el único reloj del vídeo, sobre el atardecer")
def _(d):
    return P(TARDE, [BG("bg_amanecer"), brillo(540, 1040, 640, "#ffcf6a", 0.3), *cronometro(0, 300, 0, d)],
             cam(1.05, 1.12, (540, 1050), (540, 1050)),
             hud=[rotulo(0.05, d - 0.05, "8 MIN 20 S", tam=120, color="#ffffff", capsula="#0d1330d8", borde=AMBAR, y=560)],
             sfx=[(0.0, "tictac", -16, {"dur": d, "ritmo": 0.2})])


@v.plano(27, "trescientos mil km por segundo: la luz cruza la pantalla con estela desde el Sol")
def _(d):
    t1 = d * 0.85
    return P(ESPACIO, [BG("bg_esp_violeta"), estrellas(50, 6), *solv(-60, 1000, 640, giro=2),
             flecha([[160, 1000], [1180, 1000]], 0.0, t1, "#ffe08a", 10, punta=False, z=0.5),
             flecha([[160, 1000], [1180, 1000]], 0.0, t1, "#ffffff", 3, punta=False, z=0.51),
             brillo(160, 1000, 120, "#ffe08a", 0.0, 0.52, keys=[{"t": 0, "x": 160, "intensidad": 0.9}, {"t": t1, "x": 1180, "intensidad": 0.9, "ease": "salida"}]),
             foton(160, 1000, ancho=220, keys=[{"t": 0, "x": 160}, {"t": t1, "x": 1180, "ease": "salida"}]), *lineas_vel(700, 1000, 3, "#ffe08a88")],
             cam(1.0, 1.04), hud=[contador(0.05, d - 0.05, 0, 300000, d * 0.6, "KM/S", tam=110, y=560, borde=AMBAR)],
             sfx=[(0.05, "whoosh", -14, {"dur": 0.6})], energia=0.7)


@v.plano(35, "aun así tarda eso en cruzar: la luz avanza despacio por el hueco entre el Sol y la Tierra")
def _(d):
    return P(ESPACIO, [BG("bg_esp_petroleo"), estrellas(40, 7), *solv(130, 960, 560), tierra_v(960, 960, 300),
             flecha([[360, 960], [860, 960]], 0.1, d * 0.95, AMBAR, 7, [16, 14]),
             foton(360, 960, keys=[{"t": 0.1, "x": 360}, {"t": d * 0.95, "x": 840, "ease": "lineal"}], ancho=90)],
             cam(1.0, 1.04), hud=[amarillo(0.1, d - 0.05, "Y AUN ASÍ…", y=1360, color=AMBAR)])


@v.plano(40, "micro: «cruzar»: la luz de cerca, estirada por la velocidad")
def _(d):
    return P(ESPACIO, [BG("bg_esp_violeta"), estrellas(60, 14),
             flecha([[-100, 980], [1180, 940]], 0.0, d * 0.7, "#fff3b0", 14, punta=False, z=0.5),
             foton(-100, 980, ancho=300, keys=[{"t": 0, "x": -100, "y": 980}, {"t": d, "x": 1200, "y": 940, "ease": "lineal"}]), *lineas_vel(600, 960, 9, "#fff3b0aa")],
             cam(1.1, 1.15), "corte", sfx=[(0.02, "whoosh", -16, {"dur": 0.4})])


@v.plano(42, "ciento cincuenta millones de kilómetros: la distancia se mide entre los dos")
def _(d):
    return P(ESPACIO, [BG("bg_esp_ambar"), estrellas(40, 8), *solv(130, 960, 560, giro=3), tierra_v(960, 960, 300),
             flecha([[360, 1110], [860, 1110]], 0.05, d * 0.5, CIAN, 6), flecha([[860, 1110], [360, 1110]], 0.05, d * 0.5, CIAN, 6)],
             cam(1.3, 1.2, (700, 980), (620, 980)), hud=[contador(0.1, d - 0.05, 0, 150, d * 0.6, "MILLONES DE KM", tam=100, y=560, borde=CIAN)],
             sfx=[(0.1, "subida", -18, {"dur": d * 0.6})])


@v.plano(50, "si se apagara ahora mismo: el interruptor baja y el Sol de detrás se apaga")
def _(d):
    t = d * 0.4
    return P(ESPACIO, [BG("bg_esp_petroleo"), estrellas(40, 9),
             *solv(540, 720, 900, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.12, "op": 0}], giro=2),
             IMG("sol_apagado", ancho=900, x=540, y=720, z=0.29, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.12, "op": 1}]),
             IMG("interruptor_on", ancho=360, x=540, y=1300, z=0.6, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
             IMG("interruptor_off", ancho=360, x=540, y=1300, z=0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}] + late(t, 1, 0.06))],
             cam(1.0, 1.08, (540, 1000), (540, 1000)), "corte", sfx=[(t, "golpe", -14)])


@v.plano(55, "lo seguirías viendo brillar: el Sol ya está apagado, pero su última luz sigue de camino a la Tierra")
def _(d):
    return P(ESPACIO, [BG("bg_esp_petroleo"), estrellas(40, 10), IMG("sol_apagado", ancho=560, x=130, y=960, z=0.3),
             tierra_v(960, 960, 340, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
             brillo(960, 960, 260, "#ffe08a", 0.25, 0.39),
             *[foton(400 + k * 130, 960, ancho=70, keys=[{"t": 0, "x": 400 + k * 130}, {"t": d, "x": 520 + k * 130, "ease": "lineal"}]) for k in range(4)]],
             cam(1.0, 1.05), hud=[amarillo(0.1, d - 0.05, "SIGUE BRILLANDO", y=1360, color=AMBAR, tam=88)], sfx=[(0.1, "brillo", -20)])


@v.plano(59, "ocho minutos más: la última luz llega a la Tierra con su estela")
def _(d):
    return P(ESPACIO, [BG("bg_esp_violeta"), estrellas(40, 8), tierra_v(820, 1050, 760),
             flecha([[-50, 1000], [520, 1030]], 0.0, d * 0.8, "#ffe08a", 8, punta=False),
             foton(-50, 1000, ancho=150, keys=[{"t": 0, "x": -50, "y": 1000}, {"t": d * 0.8, "x": 540, "y": 1030, "ease": "lineal"}]),
             brillo(560, 1030, 260, "#ffe08a", 0.0, 0.6, keys=[{"t": d * 0.75, "intensidad": 0}, {"t": d * 0.85, "intensidad": 0.8}, {"t": d, "intensidad": 0.3}])],
             cam(1.0, 1.06, (540, 1000), (620, 1020)), hud=[contador(0.05, d - 0.05, 0, 8, d * 0.7, "MIN", tam=130, y=560, borde=AMBAR, contar_prefijo="+")],
             sfx=[(0.05, "whoosh", -18, {"dur": 0.6}), (d * 0.8, "brillo", -18)])


@v.plano(62, "pero lo más raro pasa antes: la cámara se mete hacia el Sol")
def _(d):
    return P(ESPACIO, [BG("bg_esp_ambar"), *solv(540, 1000, 1350, giro=4)],
             cam(1.0, 1.35, (540, 1000), (540, 1000)), "desenfoque", 0.3,
             hud=[rotulo(0.1, d - 0.05, "LO MÁS RARO", tam=100, color="#ffffff", capsula="#0d1330d8", borde=MAGENTA, y=1250)], energia=0.3,
             sfx=[(0.0, "rumor", -20, {"dur": d})])


@v.plano(68, "¿dónde nace esa energía?: el Sol se abre por la mitad y se ven sus capas")
def _(d):
    return P(ESPACIO, [BG("bg_esp_ambar"), estrellas(30, 11), brillo(540, 1050, 700, "#ff8a1a", 0.35), corte(980, keys=aparece(0.0, 0.45))],
             cam(1.0, 1.06, (540, 1050), (540, 1050)), "zoom", hud=[rotulo(0.1, d - 0.05, "¿DÓNDE?", tam=130, color=AMBAR, capsula=None, y=560)],
             sfx=[(0.05, "whoosh", -16, {"dur": 0.5})])


@v.plano(72, "en el centro del Sol: el núcleo blanco se señala")
def _(d):
    return P(ESPACIO, [BG("bg_esp_ambar"), corte(980), senala(540, 1050, d * 0.2, d - 0.05, 170, CIAN)],
             cam(1.0, 1.5, (540, 1050), (540, 1050)), hud=[contexto(0.05, d - 0.05, "NÚCLEO")], sfx=[(d * 0.2, "pop", -18)])


@v.plano(77, "a quince millones de grados: el núcleo late y el termómetro se dispara")
def _(d):
    return P(DENTRO, [corte(1500, z=0.4, giro=4), brillo(540, 1050, 300, "#ffffff", 0.7, 0.5, pulso=[0.2, 0.3]), polvo("#fff3a0", 50, (200, 700, 880, 1400), 7, "chispas"),
             IMG("termo_rayo", ancho=220, x=880, y=1250, z=0.7, keys=late(0.1, 2, 0.12, 0.35))],
             cam(1.0, 1.08), hud=[contador(0.1, d - 0.05, 0, 15, d * 0.6, "MILLONES °C", tam=110, y=560, borde=MAGENTA)],
             sfx=[(0.1, "subida", -16, {"dur": d * 0.6}), (d * 0.62, "golpe", -16)])


@v.plano(82, "micro: «y ahí»: la cámara cae hacia el núcleo del Sol cortado")
def _(d):
    return P(ESPACIO, [BG("bg_esp_ambar"), corte(1000, y=1000, giro=6)],
             cam(1.1, 1.6, (540, 1000), (540, 1000)), "zoom", sfx=[(0.02, "whoosh", -18, {"dur": 0.4})])


@v.plano(84, "micro: «dentro»: rodeados de luz atrapada, chispas por todas partes")
def _(d):
    return P(DENTRO, [corte(2600, y=980, z=0.4, giro=8), polvo("#fff3a0", 80, (0, 400, 1080, 1600), 21, "chispas"),
             IMG("chispa", ancho=380, x=380, y=880, z=0.7, keys=[{"t": 0, "op": 0, "escala": 0.5}, {"t": 0.12, "op": 1, "escala": 1.0}, {"t": d, "op": 0.2, "escala": 1.3}]),
             IMG("chispa", ancho=260, x=760, y=1180, z=0.7, keys=[{"t": 0.15, "op": 0, "escala": 0.5}, {"t": 0.27, "op": 1, "escala": 1.0}, {"t": d, "op": 0.3}])],
             cam(1.0, 1.08), "corte", sfx=[(0.05, "pop", -18), (0.2, "pop", -20)])


@v.plano(85, "no puede ir en línea recta: la luz sale recta y se frena en seco")
def _(d):
    return P(DENTRO, [corte(1250, x=620, y=1000, z=0.4, giro=4), polvo("#fff3a0", 50, (200, 700, 880, 1400), 8, "chispas"),
             flecha([[300, 1050], [800, 1050]], 0.05, d * 0.4, "#ffffffaa", 8, [16, 12]),
             foton(300, 1050, keys=[{"t": 0, "x": 300}, {"t": d * 0.4, "x": 470, "ease": "salida"}, {"t": d * 0.5, "x": 430}]),
             rotulo(d * 0.45, d - 0.05, "X", tam=160, color="#ffffff", capsula="#c0392be6", x=600, y=1050, fijo=True, sin_pop=True)],
             cam(1.0, 1.05), hud=[rotulo(0.1, d - 0.05, "NI EN LÍNEA RECTA", tam=76, color="#ffffff", capsula="#0d1330d8", borde=CIAN, y=1250)], sfx=[(d * 0.45, "golpe", -16)])


@v.plano(91, "micro: choca")
def _(d):
    return P(DENTRO, [corte(1700, y=960, z=0.4, giro=0), polvo("#fff3a0", 60, (150, 500, 930, 1400), 9, "chispas"),
             foton(540, 960, ancho=200, keys=[{"t": 0, "x": 300}, {"t": d * 0.5, "x": 540, "ease": "entrada"}, {"t": d, "x": 380}]),
             IMG("chispa", ancho=320, x=600, y=960, z=0.8, keys=[{"t": d * 0.45, "op": 0}, {"t": d * 0.5, "op": 1}, {"t": d, "op": 0}])],
             cam(1.0, 1.1), "corte", sfx=[(d * 0.5, "pop", -14)])


@v.plano(92, "micro: rebota")
def _(d):
    return P(DENTRO, [corte(1700, x=700, y=900, z=0.4, giro=0), polvo("#fff3a0", 60, (150, 500, 930, 1400), 10, "chispas"),
             foton(540, 960, ancho=200, keys=[{"t": 0, "y": 700}, {"t": d * 0.5, "y": 1150, "ease": "entrada"}, {"t": d, "y": 760, "ease": "salida"}]),
             IMG("chispa", ancho=240, x=540, y=1150, z=0.8, keys=[{"t": d * 0.45, "op": 0}, {"t": d * 0.5, "op": 1}, {"t": d, "op": 0}])],
             cam(1.0, 1.1), "corte", sfx=[(d * 0.5, "pop", -14)])


@v.plano(94, "cambia de dirección una y otra vez: el camino en zigzag se dibuja y la luz lo recorre")
def _(d):
    pts = zigzag(540, 1050, 120, 22, 5)
    return P(DENTRO, [corte(1300, z=0.4, giro=4), polvo("#fff3a0", 40, (200, 700, 880, 1400), 11, "chispas"),
             flecha(pts, 0.05, d * 0.95, CIAN, 6, punta=False), foton(pts[0][0], pts[0][1], keys=por_camino(pts, 0.05, d * 0.95), ancho=110)],
             cam(1.0, 1.08), hud=[rotulo(0.1, d - 0.05, "UNA Y OTRA VEZ", tam=80, color="#ffffff", capsula="#0d1330d8", borde=CIAN, y=1250)],
             sfx=[(0.1 + k * 0.25, "tic", -22) for k in range(int(d / 0.25))])


@v.plano(101, "como salir de un estadio lleno: la grada desde arriba y una persona que se abre paso en zigzag")
def _(d):
    pts = zigzag(540, 1000, 150, 18, 9)
    return P(["#1a1a24", "#0a0a10"], [BG("gente_estadio"),
             flecha(pts, 0.1, d * 0.95, AMBAR, 10, punta=False, z=0.6),
             IMG("persona_arriba", ancho=210, x=pts[0][0], y=pts[0][1], z=0.7, keys=por_camino(pts, 0.1, d * 0.95))],
             cam(1.0, 1.1, (540, 1000), (540, 1000)), "barrido", hud=[contexto(0.05, d - 0.05, "ESTADIO LLENO")],
             sfx=[(0.0, "rumor", -16, {"dur": d})])


@v.plano(112, "según la NASA: el Sol cortado, con la luz atrapada dando tumbos dentro")
def _(d):
    return P(ESPACIO, [BG("bg_esp_violeta"), estrellas(40, 12), corte(980),
             flecha(zigzag(540, 1050, 60, 10, 3), 0.05, d * 0.9, CIAN, 5, punta=False)],
             cam(1.0, 1.06), "desenfoque", hud=[rotulo(0.05, d - 0.05, "NASA", tam=120, color="#ffffff", capsula="#0b3d91e6", y=560)])


@v.plano(115, "ciento setenta mil años: las hojas del calendario vuelan delante del Sol cortado")
def _(d):
    hojas = [IMG("calendario_hoja", ancho=260, x=540, y=1060, z=0.55 + k * 0.01,
                 keys=[{"t": 0.1 + k * 0.18, "x": 540, "y": 1060, "rot": 0, "op": 0}, {"t": 0.12 + k * 0.18, "op": 1},
                       {"t": 0.6 + k * 0.18, "x": 540 + (300 if k % 2 else -300), "y": 700 - k * 40, "rot": 40 if k % 2 else -40, "op": 0, "ease": "salida"}])
             for k in range(max(1, int((d - 0.6) / 0.18)))]
    return P(ESPACIO, [BG("bg_esp_ambar"), corte(1100, z=0.3), brillo(540, 1060, 500, "#000000", 0.35, 0.35),
             IMG("calendario_taco", ancho=520, x=540, y=1100, z=0.5, keys=late(0.1, 3, 0.06, 0.3)), *hojas],
             cam(1.0, 1.06), hud=[contador(0.05, d - 0.05, 0, 170000, d * 0.7, "AÑOS", tam=120, y=560, borde=AMBAR, contar_prefijo="≈")],
             sfx=[(0.05, "subida", -16, {"dur": d * 0.7}), (d * 0.72, "impacto", -12)], energia=0.9)


@v.plano(121, "en llegar a la superficie: el zigzag termina por fin en el borde del Sol")
def _(d):
    pts = zigzag(540, 1050, 70, 16, 11) + [[540 + 300, 1050 - 300]]
    return P(ESPACIO, [BG("bg_esp_ambar"), corte(980),
             flecha(pts, 0.05, d * 0.95, CIAN, 6), senala(840, 750, d * 0.8, d - 0.05, 70, LIMA)],
             cam(1.0, 1.08, (540, 1050), (640, 950)), hud=[rotulo(0.1, d - 0.05, "SUPERFICIE", tam=96, color="#ffffff", capsula="#0d1330d8", borde=LIMA, y=1250)])


@v.plano(126, "cuando empezó ese viaje: la luz nace en el núcleo")
def _(d):
    return P(DENTRO, [corte(1200, y=960, z=0.4), foton(540, 960, ancho=260, keys=aparece(0.0, 0.4)), polvo("#fff3a0", 40, (300, 700, 780, 1200), 12, "chispas"),
             brillo(540, 960, 300, "#ffffff", 0.7, pulso=[0.2, 0.2])], cam(1.0, 1.1), "zoom", sfx=[(0.05, "brillo", -18)])


@v.plano(130, "micro: «en la Tierra»: la Tierra de hace 170.000 años, de día")
def _(d):
    return P(ESPACIO, [BG("bg_esp_petroleo"), estrellas(50, 15), tierra_v(540, 1000, 900, keys=[{"t": 0, "escala": 1.15, "rot": -4}, {"t": d, "escala": 1.0, "rot": 0, "ease": "salida"}])],
             cam(1.0, 1.06), "corte", sfx=[(0.05, "brillo", -20)])


@v.plano(133, "aún vivían los neandertales: un neandertal con su lanza junto a la hoguera, en una cueva")
def _(d):
    return P(["#0a0604", "#2a1a10"], [BG("bg_cueva"),
             IMG("hoguera", ancho=420, x=780, y=1440 - 130 * 420 / 400, z=0.5, anim={"pulso": [0.06, 0.22]}),
             brillo(780, 1320, 480, "#ff9a3a", 0.6, 0.45, pulso=[0.15, 0.3]),
             IMG("neandertal", ancho=700, x=330, y=1440 - 0.475 * 1000, z=0.6, keys=[{"t": 0, "x": 300}, {"t": d, "x": 350, "ease": "suave"}]),
             polvo("#ffb84a", 30, (620, 1000, 940, 1330), 5, "chispas")],
             cam(1.0, 1.08, (540, 1000), (560, 1000)), "desenfoque", hud=[contexto(0.05, d - 0.05, "NEANDERTALES")], sfx=[(0.0, "rumor", -22, {"dur": d})])


@v.plano(137, "después, ocho minutos de carrera: la luz corre del Sol a la Tierra")
def _(d):
    return P(ESPACIO, [BG("bg_esp_violeta"), estrellas(40, 13), *solv(110, 960, 480), tierra_v(960, 960, 340),
             foton(300, 960, ancho=150, keys=[{"t": 0, "x": 300}, {"t": d, "x": 820, "ease": "entrada"}]), *lineas_vel(500, 960, 4, "#ffe08aaa")],
             cam(1.0, 1.04), "barrido", hud=[contador(0.05, d - 0.05, 0, 8, d * 0.7, "MIN", tam=120, y=560, borde=AMBAR)],
             sfx=[(0.05, "whoosh", -14, {"dur": 0.6})], energia=0.8)


@v.plano(143, "hasta tus ojos: la luz entra en la pupila")
def _(d):
    k = 1150 / 900
    px, py = 540 + (450 - 450) * k, 1000 + (290 - 260) * k
    return P(["#d89a76", "#d89a76"], [IMG("ojo", ancho=1150, x=540, y=1000, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.08, "ease": "suave"}]),
             brillo(px, py, 260, "#fff3a0", 0.0, 0.6, keys=[{"t": 0, "intensidad": 0.0}, {"t": d * 0.4, "intensidad": 0.9}]),
             flecha([[-100, 600], [px - 30, py - 25]], 0.0, d * 0.4, "#fff3b0", 8, punta=False, z=0.55),
             foton(-100, 600, keys=[{"t": 0, "x": -100, "y": 600}, {"t": d * 0.4, "x": px, "y": py, "ease": "entrada"}, {"t": d * 0.45, "op": 0}])],
             cam(1.0, 1.08), sfx=[(d * 0.4, "brillo", -16)])


@v.plano(146, "¿nunca has visto el Sol de ahora?: la persona mira el Sol que se pone sobre el mar (bucle)")
def _(d):
    return P(TARDE, [BG("bg_atardecer_mar"), *solv(640, 1110, 520, z=0.2, giro=1, keys=[{"t": 0, "y": 1080}, {"t": d, "y": 1120, "ease": "lineal"}]),
             fugaz(0.3, 900, 300, 500, 520), fugaz(1.2, 1000, 420, 640, 600),
             IMG("mira_sol", ancho=470, x=290, y=1580 - (955 - 490) * 470 / 620, z=0.6, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.02}]),
             polvo("#ffe08a", 30, (0, 600, 1080, 1400), 2)],
             cam(1.0, 1.75, (540, 1100), (640, 1100)), "desenfoque", sfx=[(0.1, "brillo", -22), (d - 1.0, "subida", -20, {"dur": 0.9})])


v.construir("2026-11-17-tarde-02-sol-pasado", version=4, bucle=0.35, musica={"generar": "curiosidad", "semilla": 22, "db": -13},
            claves=["pasado", "retraso", "ocho", "veinte", "trescientos", "ciento", "cincuenta", "millones", "quince", "NASA", "setenta", "neandertales"])
