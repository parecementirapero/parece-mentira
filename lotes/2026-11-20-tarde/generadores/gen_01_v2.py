"""01 · Dieciséis amaneceres al día (Estación Espacial) — VERSIÓN 2 con el ESTILO DEL VÍDEO LARGO, para resubir (2026-12-11).
Misma voz y alineación, mismos planos atados a las mismas palabras y misma música que `gen_01.py`. Cambia el arte
(`ilus_1120t_v01.py`: Estación, Tierra de día y de noche, amaneceres, Sol, ojo de buey, indicador, campo, torre y astronautas
genéricos con cara), el arranque (la Estación enorme ya cruzando el amanecer en el fotograma 0 y el «16» que cuenta),
los planos que eran un panel sobre fondo oscuro (ahora el módulo de la Estación o la órbita) y los relojes: quedan dos
(el despertador de las 24 h y la torre de Londres), como pide DENSO.md.
SVG: se cargan por ruta, en este orden, ilus_1203t → ilus_1120t → ilus_1120t_v01 (las piezas redibujadas, con el mismo
nombre, pisan a las antiguas).
Uso: python3 -B gen_01_v2.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import importlib.util, math, os, sys

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, RAIZ)
from motor.denso import *  # noqa: E402,F401,F403


def _mod(ruta, nombre):
    s = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def _svg(dirsvg):
    os.makedirs(dirsvg, exist_ok=True)
    _mod(os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"), "ilus_1203t_g1120t01").generar(dirsvg)
    _mod(os.path.join(AQUI, "ilus_1120t.py"), "ilus_1120t_g1120t01").generar(dirsvg)
    _mod(os.path.join(AQUI, "ilus_1120t_v01.py"), "ilus_1120t_v01_g1120t01").generar(dirsvg)
    return dirsvg


C10 = _mod(os.path.join(RAIZ, "lotes", "2026-12-10-banco-a", "generadores", "comun_1210a.py"), "comun_1210a_g1120t01")
SVG = _svg(os.path.join(sys.argv[1], "_svg_lote"))
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)

OSC = ["#01020a", "#0a1030"]
MOD = ["#dfe4ec", "#aab2be"]
AZUL = "#1f7fff"     # sobre el módulo claro el cian no se lee


# ------------------------------------------------------------------ ayudas
def iss(ancho=760, x=540, y=900, z=0.55, keys=None, **k):
    return IMG("iss", ancho=ancho, x=x, y=y, z=z, keys=keys or [], **k)


def alba(n="bg_amanecer_orbital"): return BG(n)
def modulo(): return [BG("bg_modulo"), polvo("#ffffff", 26, (100, 400, 980, 1500), 9)]


def BANDA():
    """Franja oscura bajo el subtítulo en el módulo claro (fija, sin sonido), como en el lote 2026-11-24-tarde."""
    return {**IMG("banda_sub", ancho=1080, x=540, y=330), "hud": True, "z": 0.5, "sin_pop": True, "keys": [{"t": 0, "op": 1}, {"t": 98, "op": 1}, {"t": 99, "op": 1}]}


def flota(d, amp=16, y=0, periodo=1.8, x=None, dx=0):
    """Deriva de ingravidez: sube y baja sin pararse (y, opcionalmente, se desliza dx en x)."""
    ks, t, s = [], 0.0, 1
    while t <= d + 0.01:
        k = {"t": round(t, 3), "y": y + s * amp, "ease": "suave"}
        if x is not None:
            k["x"] = x + dx * (t / max(d, 0.01))
        ks.append(k)
        t += periodo / 2
        s = -s
    return ks


def orbita_keys(d, cx=540, cy=1050, r=470, a0=200, a1=340, pasos=8, esc=0.3):
    ks = []
    for i in range(pasos + 1):
        u = i / pasos
        a = math.radians(a0 + (a1 - a0) * u)
        ks.append({"t": round(d * u, 3), "x": cx + r * math.cos(a), "y": cy + r * math.sin(a), "rot": (a0 + (a1 - a0) * u) + 90, "escala": esc, "ease": "lineal"})
    return ks


def circulo(cx, cy, r, a0=0, a1=360, n=40):
    return [[cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))] for i in range(n + 1)]


def flip(nombres, d, fps=10.0, base=None):
    """Fotogramas que se alternan (martillo del despertador): copia de la versión corregida de comun_1209l.flip."""
    out, paso = [], 1.0 / fps
    for i, nm in enumerate(nombres):
        e = base(nm)
        ks, t, j, prev = [{"t": 0, "op": 1.0 if i == 0 else 0.0}], paso, 1, 1.0 if i == 0 else 0.0
        while t < d + paso:   # cambio seco: se mantiene el valor anterior hasta t y salta en t + 0,001 (sin fundido)
            on = 1.0 if (j % len(nombres) == i) else 0.0
            ks += [{"t": round(t, 3), "op": prev, "ease": "lineal"}, {"t": round(t + 0.001, 3), "op": on, "ease": "lineal"}]
            prev = on
            t += paso
            j += 1
        e["keys"] = e.get("keys", []) + ks
        out.append(e)
    return out


def vibra(t0, t1, x, amp=9, paso=0.05):
    ks, t, s = [{"t": 0, "x": x}], t0, 1
    while t < t1:
        ks.append({"t": round(t, 3), "x": x + s * amp, "ease": "lineal"})
        t += paso
        s = -s
    ks.append({"t": round(t1 + 0.02, 3), "x": x})
    return ks


def sol_img(x, y, ancho, z=0.3, keys=None):
    return [brillo(x, y, ancho * 0.9, "#ffcf6a", 0.45, z - 0.01, pulso=[0.06, 1.6]), IMG("sol_espacio", ancho=ancho, x=x, y=y, z=z, keys=keys or [])]


# ================================================================== PLANOS
@v.plano(0, "gancho: la Estación enorme ya cruza el Sol que revienta por el borde de la Tierra; el 16 cuenta")
def _(d):
    return P(OSC, [alba("bg_amanecer_orbital2"),
                   brillo(720, 700, 560, "#ffc070", 0.7, 0.07, keys=[{"t": 0, "op": 0.55}, {"t": 0.5, "op": 1}, {"t": d, "op": 0.8}]),
                   iss(ancho=1120, x=560, y=930, z=0.6, keys=[{"t": 0, "x": 820, "y": 980, "rot": -14, "escala": 1.12},
                                                             {"t": 0.55, "x": 560, "y": 930, "rot": -4, "escala": 1.0, "ease": "salida"},
                                                             {"t": d, "x": 430, "y": 905, "rot": 3, "escala": 0.96, "ease": "suave"}]),
                   polvo("#fff4d8", 24, (300, 500, 1080, 1100), 4)],
             cam(1.0, 1.25, (600, 900), (700, 760)), vineta=0.45,
             hud=[contador(0.05, d - 0.03, 1, 16, min(1.3, d * 0.65), "", y=1160, tam=210, color="#ffd23f")],
             sfx=[(0.0, "whoosh", -14, {"dur": 0.6}), (0.02, "subida", -16, {"dur": 1.2}), (1.3, "impacto", -14)])


@v.plano(4, "los ven en la Estación Espacial: una astronauta saluda flotando dentro del módulo")
def _(d):
    return P(MOD, [*modulo(), IMG("astro_a_saluda", ancho=470, x=540, y=1040, z=0.55, keys=[{"t": 0, "rot": -6, "escala": 0.92}] + flota(d, 18, 1040)[1:]
                                                                                       + [{"t": d, "rot": 5, "escala": 1.0, "ease": "suave"}])],
             cam(1.0, 1.08, (540, 1000)), "desenfoque", hud=[BANDA()], sfx=[(0.2, "pop", -20)])


@v.plano(10, "da vueltas a la Tierra: la Tierra gira y la Estación la rodea")
def _(d):
    return P(OSC, [estrellas(60, 2), tierra(540, 1050, 760, 0.4, giro=10), iss(keys=orbita_keys(d, a0=180, a1=330), z=0.6),
                   flecha(circulo(540, 1050, 470, 180, 330), 0.0, d, CIAN, 6, z=0.5)],
             cam(1.0, 1.05, (540, 1000)), "corte", sfx=[(0.05, "whoosh", -22, {"dur": 0.8})])


@v.plano(15, "a cuatrocientos veinte kilómetros: flecha desde la Tierra hasta la Estación")
def _(d):
    return P(OSC, [BG("bg_orbita"), iss(ancho=440, x=540, y=560, keys=late(0.2, 1)), flecha([[540, 1560], [540, 720]], 0.05, d * 0.6, LIMA, 10, z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[contador(0.05, d - 0.03, 0, 420, d * 0.6, " KM", y=1150, tam=130, color=LIMA, capsula="#000000a0")],
             sfx=[(0.05, "subida", -20, {"dur": min(1.0, d)}), (d * 0.6, "ding", -22)])


@v.plano(22, "y va rapidísimo: la Estación cruza la pantalla con líneas de velocidad")
def _(d):
    return P(OSC, [BG("bg_orbita"), iss(ancho=680, y=900, keys=[{"t": 0, "x": -220, "rot": -4}, {"t": d, "x": 1300, "rot": 4, "ease": "lineal"}]), *lineas_vel(420, 900, 3),
                   brillo(160, 300, 380, "#fff4d8", 0.35, 0.08), polvo("#cfefff", 30, (0, 500, 1080, 1300), 12)],
             cam(1.0, 1.04, (540, 900)), "corte", sfx=[(0.05, "whoosh", -16, {"dur": 0.6})])


def _vel(d, r0, r1, t1, tiembla=False):
    ag = IMG("aguja_vel", ancho=650, x=540, y=1080, z=0.56)
    if tiembla:
        ag["keys"] = [{"t": 0, "rot": -14}, {"t": d * 0.3, "rot": -8}, {"t": d * 0.6, "rot": -16}, {"t": d, "rot": -9}]
    else:
        ag["keys"] = [{"t": 0, "rot": r0}, {"t": t1, "rot": r1, "ease": "salida"}, {"t": d, "rot": r1 - 4}]
    return [*modulo(), brillo(540, 1080, 520, "#2ff3ff", 0.25, 0.3), IMG("velocimetro", ancho=920, x=540, y=1080, z=0.5), ag]


@v.plano(25, "veintiocho mil kilómetros por hora: el indicador de la consola se dispara")
def _(d):
    return P(MOD, _vel(d, -178, -10, d * 0.7), cam(1.0, 1.06, (540, 1080)), "corte",
             hud=[BANDA(), contador(0.05, d - 0.03, 0, 28000, d * 0.7, " KM/H", y=1240, tam=110, color="#ffd23f", capsula="#000000b0")],
             sfx=[(0.05, "subida", -18, {"dur": d * 0.7})])


@v.plano(31, "unos ocho kilómetros cada segundo: la Estación salta 8 km sobre la Tierra en un segundo")
def _(d):
    t1 = min(1.0, d * 0.7)
    return P(OSC, [BG("bg_orbita"), iss(ancho=380, y=820, keys=[{"t": 0, "x": 200}, {"t": t1, "x": 880, "ease": "suave"}, {"t": d, "x": 900}]),
                   flecha([[200, 980], [880, 980]], 0.0, t1, CIAN, 9, z=0.6)],
             cam(1.0, 1.05, (540, 900)), "corte",
             hud=[contador(0.1, d - 0.03, 0, 8, t1, " KM", y=1150, tam=130, color=CIAN, capsula="#000000a0"),
                  rotulo(0.3, d - 0.05, "CADA SEGUNDO", tam=80, color="#141414", capsula="#7df9ffe6", y=560)],
             sfx=[(0.05, "whoosh", -18, {"dur": t1})])


@v.plano(36, "¿y por qué tantos amaneceres?: la astronauta, sorprendida, ante el Sol que asoma")
def _(d):
    return P(OSC, [alba(), brillo(720, 700, 420, "#ffd08a", 0.5, 0.07, pulso=[0.1, 1.2]),
                   IMG("cara_a_sorpresa", ancho=900, x=540, y=1420, z=0.55, keys=[{"t": 0, "y": 1560, "rot": -3}, {"t": 0.45, "y": 1420, "rot": 0, "ease": "salida"}, {"t": d, "y": 1400, "rot": 2, "ease": "suave"}])],
             cam(1.0, 1.08, (620, 1000)), "corte", hud=[rotulo(0.1, d - 0.05, "¿POR QUÉ?", tam=120, color="#141414", capsula="#ffb22ee6", y=560)], sfx=[(0.1, "roce", -20), (d * 0.6, "pop", -22)])


@v.plano(41, "porque a esa velocidad rodea el planeta entero: vuelta completa con trazo")
def _(d):
    return P(OSC, [estrellas(60, 5), tierra(540, 1050, 700, 0.4, giro=14), iss(keys=orbita_keys(d, a0=-90, a1=270, pasos=16), z=0.6),
                   flecha(circulo(540, 1050, 470, -90, 270, 60), 0.0, d, MAGENTA, 7, z=0.5)],
             cam(1.0, 1.04, (540, 1050)), "corte", sfx=[(0.05, "whoosh", -20, {"dur": d})])


@v.plano(49, "en unos noventa minutos: la Estación cierra la vuelta junto al Sol y el contador llega a 90")
def _(d):
    return P(OSC, [estrellas(50, 6), *sol_img(170, 620, 260), tierra(560, 1150, 620, 0.4, giro=8),
                   iss(keys=orbita_keys(d, cx=560, cy=1150, r=420, a0=-90, a1=250, pasos=14, esc=0.26), z=0.6),
                   flecha(circulo(560, 1150, 420, -90, 250, 50), 0.0, d, AMBAR, 7, z=0.5)],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.05, d - 0.03, 0, 90, d * 0.8, " MIN", y=560, tam=130, color="#ffd23f")], sfx=[(0.05, "subida", -22, {"dur": d * 0.8})])


@v.plano(53, "en cada vuelta pasa la mitad del tiempo al sol: Sol a la izquierda, Estación iluminada")
def _(d):
    return P(OSC, [estrellas(40, 7), *sol_img(170, 760, 300), tierra(620, 1150, 640, 0.4, giro=6),
                   iss(ancho=320, keys=[{"t": 0, "x": 300, "y": 1100}, {"t": d, "x": 440, "y": 780, "ease": "suave"}], z=0.6),
                   brillo(440, 800, 220, "#fff0c0", 0.0, 0.58, keys=[{"t": 0, "op": 0.2}, {"t": d, "op": 0.7}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[amarillo(0.1, d - 0.05, "AL SOL", y=1230, tam=120, color="#ffd23f")], sfx=[(0.1, "brillo", -20)])


@v.plano(63, "y la otra mitad a oscuras: la Tierra de noche con ciudades")
def _(d):
    return P(OSC, [BG("bg_noche"), iss(ancho=520, y=920, keys=[{"t": 0, "x": 280, "op": 0.85}, {"t": d, "x": 780, "ease": "lineal"}])],
             cam(1.0, 1.06, (540, 1100)), "desenfoque", hud=[amarillo(0.1, d - 0.05, "A OSCURAS", y=560, tam=110, color=CIAN)], sfx=[(0.1, "roce", -22)])


@v.plano(69, "un amanecer o un atardecer: el Sol sube por el borde y la Estación lo cruza")
def _(d):
    return P(OSC, [alba(), brillo(720, 700, 520, "#ffc070", 0.7, 0.07, keys=[{"t": 0, "op": 0.2}, {"t": d * 0.5, "op": 1}, {"t": d, "op": 0.3}]),
                   iss(ancho=360, y=820, z=0.6, keys=[{"t": 0, "x": 1150}, {"t": d, "x": 300, "ease": "lineal"}])],
             cam(1.1, 1.2, (720, 760)), "corte", sfx=[(0.05, "subida", -20, {"dur": d * 0.5})])


@v.plano(74, "cada cuarenta y cinco minutos: la Estación pasa de la luz a la sombra sobre la Tierra")
def _(d):
    return P(OSC, [alba(), brillo(720, 700, 520, "#ffc070", 0.6, 0.07, pulso=[0.1, 1.4]), polvo("#fff4d8", 26, (0, 600, 1080, 1300), 8),
                   iss(ancho=760, y=930, z=0.6, keys=[{"t": 0, "x": 200, "op": 1, "rot": -3}, {"t": d, "x": 880, "op": 0.75, "rot": 3, "ease": "lineal"}]),
                   {"tipo": "forma", "forma": "rect", "ancho": 700, "alto": 2200, "relleno": "#000010", "x": 1080, "y": 960, "z": 0.62, "keys": [{"t": 0, "op": 0.0}, {"t": d, "op": 0.45}]}],
             cam(1.0, 1.05, (600, 950)), "corte",
             hud=[contador(0.05, d - 0.03, 0, 45, d * 0.7, " MIN", y=1230, tam=130, color=MAGENTA, capsula="#000000a0")], sfx=[(0.05, "whoosh", -22, {"dur": d})])


@v.plano(81, "dieciséis veces: dieciséis soles se encienden en cuadrícula")
def _(d):
    els = [BG("bg_noche")]
    for i in range(16):
        x, y = 240 + (i % 4) * 200, 760 + (i // 4) * 200
        t = 0.05 + i * min(0.09, (d * 0.8) / 16)
        els.append(brillo(x, y, 90, "#ffc070", 0.9, 0.5, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}]))
        els.append(IMG("sol_espacio", ancho=150, x=x, y=y, z=0.55, keys=[{"t": 0, "escala": 0, "op": 0}, {"t": t, "escala": 1, "op": 1, "ease": "golpe"}]))
    return P(OSC, els, cam(1.0, 1.04, (540, 1060)), "corte", hud=[contador(0.05, d - 0.03, 1, 16, d * 0.8, "", y=560, tam=140, color="#ffd23f")],
             sfx=[(0.05, "tictac", -22, {"dur": d * 0.8, "ritmo": 0.09})])


@v.plano(84, "cada veinticuatro horas: el despertador suena en el módulo")
def _(d):
    els = flip(["despertador_a", "despertador_b"], d, 14, base=lambda n: IMG(n, ancho=520, x=540, y=1080, z=0.55, keys=vibra(0.0, d, 540, 8, 0.04)))
    els.append(IMG("ondas_vibra", ancho=760, x=540, y=900, z=0.6, keys=late(0.0, 3, 0.07, 0.25)))
    return P(MOD, [*modulo(), *els], cam(1.0, 1.06, (540, 1050)), "corte",
             hud=[BANDA(), contador(0.05, d - 0.03, 0, 24, d * 0.7, " H", y=560, tam=130, color=LIMA, capsula="#000000b0")], sfx=[(0.1, "ding", -18)])


@v.plano(86, "en un solo día recorre: la Tierra abajo, el trazo empieza a subir")
def _(d):
    return P(OSC, [estrellas(70, 11), tierra(540, 1650, 520, 0.4, giro=6), flecha([[480, 1400], [400, 1000], [420, 700]], 0.05, d, CIAN, 8, disc=[26, 18], z=0.5)],
             cam(1.0, 1.04, (540, 1200)), "corte", sfx=[(0.05, "whoosh", -22)])


@v.plano(90, "lo mismo que ir a la Luna y volver: ida y vuelta entre la Tierra y la Luna")
def _(d):
    return P(OSC, [estrellas(70, 11), tierra(540, 1650, 520, 0.4, giro=6), IMG("luna_llena", ancho=320, x=560, y=560, z=0.4, keys=late(d * 0.5, 1)),
                   flecha([[480, 1400], [390, 1000], [470, 720]], 0.0, d * 0.45, CIAN, 8, disc=[26, 18], z=0.5),
                   flecha([[640, 720], [700, 1000], [610, 1400]], d * 0.5, d * 0.95, MAGENTA, 8, disc=[26, 18], z=0.5)],
             cam(1.0, 1.03, (540, 1100)), "corte", hud=[rotulo(0.2, d - 0.05, "IDA Y VUELTA", tam=90, color="#141414", capsula="#ffd23fe6", y=1100)],
             sfx=[(d * 0.45, "pop", -20)])


@v.plano(100, "entonces, ¿qué hora es ahí arriba?: el astronauta flota dudando junto al ojo de buey")
def _(d):
    return P(MOD, [*modulo(), IMG("astro_b_flota", ancho=480, x=500, y=1080, z=0.55, keys=[{"t": 0, "rot": -4}] + flota(d, 16, 1080)[1:] + [{"t": d, "rot": 6, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1050)), "desenfoque", hud=[BANDA(), rotulo(0.3, d - 0.05, "¿QUÉ HORA?", tam=110, color="#ffffff", capsula="#1f5fd8e6", y=560)], sfx=[(0.1, "roce", -20)])


@v.plano(106, "para no volverse locos, usan la hora: el astronauta mareado, el Sol y la Luna le dan vueltas")
def _(d):
    els = [*modulo(), IMG("cara_b_mareo", ancho=900, x=540, y=1260, z=0.5, keys=[{"t": 0, "rot": -5}, {"t": d * 0.5, "rot": 5}, {"t": d, "rot": -3}])]
    for k, (n, a0) in enumerate((("sol_espacio", 0), ("luna_llena", 180))):
        ks = []
        for i in range(9):
            a = math.radians(a0 + 400 * i / 8)
            ks.append({"t": round(d * i / 8, 3), "x": 540 + 330 * math.cos(a), "y": 900 + 110 * math.sin(a), "ease": "lineal"})
        els.append(IMG(n, ancho=170 if n == "sol_espacio" else 120, x=540, y=900, z=0.6, keys=ks))
    return P(MOD, els, cam(1.0, 1.08, (540, 1050), temblor=4), "corte", hud=[BANDA()], sfx=[(0.05, "zap", -20), (d * 0.5, "whoosh", -22)])


@v.plano(115, "la de Londres: torre de reloj junto al río al anochecer")
def _(d):
    return P(OSC, [BG("bg_londres_noche"), IMG("torre_reloj", ancho=440, x=540, y=1008, z=0.5, keys=aparece(0.0)),
                   IMG("manecillas", ancho=170, x=540, y=699, z=0.56, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 90, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 900)), "corte", hud=[rotulo(0.3, d - 0.05, "LONDRES", tam=100, color="#141414", capsula="#ffd23fe6", y=1200)], sfx=[(0.2, "ding", -18)])


@v.plano(118, "la estación mide casi lo mismo: la Estación entera, enorme")
def _(d):
    return P(OSC, [BG("bg_orbita"), brillo(200, 300, 420, "#fff4d8", 0.4, 0.08), polvo("#cfefff", 30, (0, 500, 1080, 1400), 13), iss(ancho=1250, y=900, keys=[{"t": 0, "escala": 0.85, "rot": -2}, {"t": d, "escala": 1.0, "rot": 1, "ease": "suave"}])],
             cam(1.0, 1.04, (540, 900)), "corte", sfx=[(0.1, "whoosh", -20)])


@v.plano(125, "que un campo de fútbol americano: la Estación encima del campo, casi igual de larga")
def _(d):
    return P(["#0a2a1a", "#02100a"], [brillo(540, 1080, 900, "#d8ffd0", 0.25, 0.1), IMG("campo_futbol", ancho=560, x=540, y=1080, z=0.4, keys=aparece(0.0)),
                                      iss(ancho=1120, x=540, y=1080, z=0.55, rot=90, op=0.92, keys=[{"t": 0, "y": 600, "op": 0}, {"t": 0.5, "y": 1080, "op": 0.92, "ease": "salida"}])],
             cam(1.0, 1.03, (540, 1080)), "corte", hud=[rotulo(0.6, d - 0.05, "≈ 109 M", tam=96, color="#141414", capsula="#b8ff3ae6", y=560)], sfx=[(0.5, "golpe", -18)])


@v.plano(130, "y lleva habitada sin parar: dos astronautas flotan en el módulo")
def _(d):
    return P(MOD, [*modulo(), IMG("astro_b_flota", ancho=400, x=330, y=1180, z=0.52, keys=[{"t": 0, "rot": 8}] + flota(d, 14, 1180, 1.6)[1:]),
                   IMG("astro_a_flota", ancho=420, x=760, y=1060, z=0.55, keys=[{"t": 0, "rot": -10}] + flota(d, 18, 1060, 2.0)[1:] + [{"t": d, "rot": -2}])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[BANDA(), rotulo(0.2, d - 0.05, "SIN PARAR", tam=110, color="#141414", capsula="#b8ff3ae6", y=560)], sfx=[(0.1, "brillo", -20)])


@v.plano(135, "desde noviembre del año dos mil: el taco de calendario flota en el módulo y el año corre")
def _(d):
    return P(MOD, [*modulo(), IMG("calendario_taco", ancho=520, x=540, y=1100, z=0.5, keys=[{"t": 0, "rot": -6}] + flota(d, 14, 1100)[1:] + [{"t": d, "rot": 4}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[BANDA(), contador(0.05, d - 0.03, 1990, 2000, d * 0.6, "", y=560, tam=150, color="#ffd23f", miles=False, capsula="#000000b0")],
             sfx=[(0.05, "tictac", -22, {"dur": d * 0.6, "ritmo": 0.08})])


@v.plano(141, "ahora mismo, alguien está viendo amanecer desde allí: la astronauta con casco ante el Sol que sale")
def _(d):
    return P(OSC, [alba(), IMG("casco_sol", ancho=820, x=540, y=1380, z=0.5, keys=[{"t": 0, "y": 1500}, {"t": d, "y": 1360, "ease": "suave"}]),
                   brillo(720, 700, 500, "#ffc070", 0.6, 0.07, keys=[{"t": 0, "op": 0.3}, {"t": d, "op": 1}])],
             cam(1.0, 1.08, (600, 1000)), "desenfoque", sfx=[(0.1, "subida", -20, {"dur": d})])


@v.plano(149, "y dentro de noventa minutos, otra vez: la Estación vuelve a cruzar el amanecer (bucle)")
def _(d):
    return P(OSC, [alba("bg_amanecer_orbital2"), iss(ancho=1000, keys=[{"t": 0, "x": 1350, "y": 1000, "rot": -10}, {"t": d, "x": 640, "y": 950, "rot": -4, "ease": "salida"}]),
                   brillo(720, 700, 520, "#ffc070", 0.6, 0.07)],
             cam(1.0, 1.06, (600, 900)), "corte", hud=[contador(0.2, d - 0.3, 0, 90, d * 0.5, " MIN", y=1230, tam=110, color="#ffd23f")],
             sfx=[(0.05, "whoosh", -20), (d * 0.6, "ding", -22)])


# ------------------------------------------------------------------ micro planos (ritmo)
@v.plano(19, "micro: «kilómetros de altura», la Tierra muy abajo vista desde la Estación")
def _(d):
    return P(OSC, [BG("bg_orbita"), iss(ancho=320, x=540, y=430, keys=[{"t": 0, "x": 480}, {"t": d, "x": 600}])],
             cam(1.0, 1.06, (540, 900)), "corte", sfx=[(0.02, "roce", -22)])


@v.plano(28, "micro: «kilómetros por hora», la aguja tiembla al máximo")
def _(d):
    return P(MOD, _vel(d, 0, 0, 0, tiembla=True), cam(1.15, 1.25, (600, 1000)), "corte", hud=[BANDA()], sfx=[(0.02, "zap", -20)])


@v.plano(47, "micro: «planeta entero», la Tierra gira deprisa muy cerca")
def _(d):
    return P(OSC, [estrellas(40, 14), tierra(540, 1000, 1200, 0.4, giro=40)], cam(1.0, 1.1, (540, 1000)), "corte", sfx=[(0.02, "whoosh", -20)])


@v.plano(61, "micro: «al sol», el Sol enorme")
def _(d):
    return P(OSC, [estrellas(30, 4), *sol_img(540, 1000, 760, keys=[{"t": 0, "escala": 0.9, "rot": 0}, {"t": d, "escala": 1.05, "rot": 8}])],
             cam(1.0, 1.1, (540, 1000)), "corte", sfx=[(0.02, "brillo", -18)])


@v.plano(73, "o un atardecer: el Sol se esconde tras el borde")
def _(d):
    return P(OSC, [alba(), brillo(720, 700, 520, "#ff7a3a", 0.7, 0.07, keys=[{"t": 0, "op": 1}, {"t": d, "op": 0.1}]),
                   {"tipo": "forma", "forma": "rect", "ancho": 1300, "alto": 2200, "relleno": "#000010", "x": 540, "y": 960, "z": 0.5, "keys": [{"t": 0, "op": 0}, {"t": d, "op": 0.55}]}],
             cam(1.2, 1.1, (720, 760)), "corte", sfx=[(0.05, "roce", -22)])


@v.plano(79, "y eso: la Estación da otra vuelta rápida")
def _(d):
    return P(OSC, [estrellas(60, 15), tierra(540, 1050, 600, 0.4, giro=14), iss(keys=orbita_keys(d, r=420, a0=-90, a1=270, pasos=12), z=0.6)],
             cam(1.0, 1.04, (540, 1050)), "corte", sfx=[(0.05, "whoosh", -20, {"dur": d})])


@v.plano(104, "ahí arriba: la Estación muy alta sobre la Tierra, flecha hacia arriba")
def _(d):
    return P(OSC, [BG("bg_orbita"), iss(ancho=380, x=540, y=560, keys=late(0.1, 1)), flecha([[540, 1500], [540, 740]], 0.0, d * 0.6, CIAN, 10, z=0.6)],
             cam(1.0, 1.05, (540, 900)), "corte", sfx=[(0.05, "subida", -22, {"dur": d})])


@v.plano(114, "micro: «Greenwich», la línea del meridiano cruza la Tierra")
def _(d):
    return P(OSC, [estrellas(40, 16), tierra(540, 1050, 760, 0.4, giro=0), flecha([[540, 640], [540, 1460]], 0.0, d * 0.7, AMBAR, 8, punta=False, z=0.6)],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[rotulo(0.15, d - 0.03, "GMT", tam=150, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.05, "trazo", -20)])


@v.plano(145, "viendo amanecer: el ojo de buey se llena de luz")
def _(d):
    return P(OSC, [estrellas(50, 17), IMG("ventanilla", ancho=880, x=540, y=1050, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 2}]),
                   brillo(700, 1180, 420, "#ffc070", 0.8, 0.6, keys=[{"t": 0, "op": 0}, {"t": d, "op": 1}])],
             cam(1.0, 1.1, (560, 1050)), "corte", sfx=[(0.05, "brillo", -20)])


C10.golpes(v, n=10, deja=1.35, maximo=0.7)
C10.partir(v, n=5)
v.construir("2026-11-20-tarde-01-dieciseis-amaneceres", version=2, bucle=0.35, musica={"generar": "curiosidad", "semilla": 71, "db": -13},
            claves=["amaneceres", "Estación", "Tierra", "cuatrocientos", "rapidísimo", "veintiocho", "ocho", "segundo", "noventa", "mitad", "sol", "oscuras",
                    "cuarenta", "dieciséis", "veinticuatro", "Luna", "volver", "hora", "Greenwich", "Londres", "campo", "fútbol", "habitada", "dos", "mil", "amanecer"])
