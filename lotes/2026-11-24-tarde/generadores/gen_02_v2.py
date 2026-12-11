"""02 · Las lágrimas no caen (en el espacio) — VERSIÓN 2 con el ESTILO DEL VÍDEO LARGO, para resubir a TikTok (2026-12-11, Jorge).
Misma voz, mismos planos atados a las mismas palabras, mismo texto y música que `gen_02.py` (lote 2026-11-24-tarde).
Cambios: arranque más fuerte (la bola de agua ya enorme y temblando sobre el ojo en el fotograma 0, gotas sueltas que
flotan y una lágrima que amaga con caer y se vuelve), escenario (el módulo de la estación, la órbita) donde antes había
paneles sobre fondo oscuro vacío, y el astronauta genérico de `ilus_personajes` (sin parecido con nadie real).
Uso: python3 gen_02_v2.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.dont_write_bytecode = True
from comun_1124t import *  # noqa: E402,F401,F403
import ilus_1124t2  # noqa: E402  (v2: estilo del vídeo largo, 2026-12-11)

SVG = ilus_1124t2.generar(os.path.join(sys.argv[1], "_svg_lote"))
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
MOD = ["#dfe4ec", "#aab2be"]
AZUL = "#1f7fff"            # flechas y anillos sobre el módulo claro (el cian no se lee sobre blanco)
# la cara: lienzo 700×820; ojo de la izquierda de la pantalla en (275, 337) del lienzo (ilus_1124t_v02.OJO)
CARA_W, CARA_H, OJO = 700, 820, (275, 337)


def modulo(b=False): return BG("bg_modulo_b" if b else "bg_modulo")


def cara(n="cara_astro", x=540, y=1050, ancho=760, keys=None, z=0.5): return IMG(n, ancho=ancho, x=x, y=y, z=z, keys=keys or [])


def ojo_en(x, y, ancho):
    """Posición en pantalla del ojo izquierdo de la cara colocada en (x, y) con ese ancho."""
    k = ancho / CARA_W
    return x + (OJO[0] - CARA_W / 2) * k, y + (OJO[1] - CARA_H / 2) * k


def bola(x, y, ancho, keys=None, z=0.6): return IMG("bola_agua", ancho=ancho, x=x, y=y, z=z, keys=keys or [])


def tiembla_agua(d, amp=0.05, periodo=0.32, t0=0.0):
    """La piel de la bola ondula (estira y encoge en x/y alternando), sin pararse."""
    ks, t, s = [], t0, 1
    while t <= d + 0.01:
        ks.append({"t": round(t, 3), "ex": 1 + s * amp, "ey": 1 - s * amp, "ease": "suave"})
        t += periodo / 2
        s = -s
    return ks


def gotitas(cx, cy, d, n=6, sem=1, r0=160, r1=420, z=0.62):
    """Gotitas sueltas que flotan alejándose despacio del ojo (ingravidez)."""
    import random
    r = random.Random(sem)
    out = []
    for k in range(n):
        a = 2 * 3.14159 * (k + r.uniform(-0.3, 0.3)) / n
        import math
        x0, y0 = cx + math.cos(a) * r0, cy + math.sin(a) * r0 * 0.9
        x1, y1 = cx + math.cos(a) * r1, cy + math.sin(a) * r1 * 0.9
        w = r.uniform(28, 64)
        out.append(bola(x0, y0, w, z=z, keys=[{"t": 0, "x": x0, "y": y0, "rot": 0}, {"t": d, "x": x1, "y": y1, "rot": r.uniform(-90, 90), "ease": "salida"}]))
    return out


@v.plano(0, "gancho: la bola de agua ya enorme tiembla sobre el ojo, gotitas flotan y una lágrima amaga con caer y vuelve")
def _(d):
    ox, oy = ojo_en(540, 1060, 980)
    t_no = max(0.5, v.w(2) - v.w(0))
    dy0, dy1 = 40, -20          # la cara (y todo lo que va pegado a ella) sube despacio durante el plano

    def y_(t, y): return y + dy0 + (dy1 - dy0) * t / d
    lag = IMG("lagrima", ancho=90, x=ox + 6, y=y_(0, oy + 140), z=0.63,
              keys=[{"t": 0, "y": y_(0, oy + 140)}, {"t": t_no, "y": y_(t_no, oy + 260), "ease": "entrada"},
                    {"t": t_no + 0.35, "y": y_(t_no + 0.35, oy + 95), "ease": "elastico"}, {"t": d, "y": y_(d, oy + 80), "ease": "suave"}])
    return P(MOD, [modulo(), cara(ancho=980, y=1060, keys=[{"t": 0, "y": 1060 + dy0, "rot": -2}, {"t": d, "y": 1060 + dy1, "rot": 1.5, "ease": "lineal"}]),
                   bola(ox, oy, 360, keys=[{"t": 0, "y": oy + dy0, "escala": 0.95}, {"t": d, "y": oy + dy1, "escala": 1.12, "ease": "lineal"}] + tiembla_agua(d, 0.06, 0.34)),
                   lag, *gotitas(ox + 60, oy, d, 7, 3, 230, 560),
                   brillo(ox, oy, 260, "#bfefff", 0.45, 0.61, pulso=[0.3, 0.7])],
             cam(1.2, 1.0, (ox + 80, oy + 60), (540, 1000)), vineta=0.4,
             hud=[BANDA(), rotulo(t_no, d - 0.03, "NO CAEN", tam=130, color="#141414", capsula="#7df9ffe6", y=1220)],
             sfx=[(0.0, "burbuja", -12), (0.25, "whoosh", -18), (t_no, "zap", -16), (t_no + 0.3, "burbuja", -16)])


@v.plano(4, "al menos, en el espacio: la estación pasa sobre el borde de la Tierra")
def _(d):
    return P(ESP, [BG("bg_estratosfera"), estrellas(50, 1), IMG("estacion", ancho=760, x=540, y=850, z=0.55, keys=[{"t": 0, "x": 300, "rot": -6}, {"t": d, "x": 760, "rot": 4, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1000)), "desenfoque", hud=[rotulo(0.3, d - 0.05, "EN EL ESPACIO", tam=100, color="#141414", capsula="#7df9ffe6", y=560)], sfx=[(0.1, "senal", -22)])


@v.plano(9, "en dos mil trece: el año corre dentro del módulo")
def _(d):
    return P(MOD, [modulo(), IMG("botella", ancho=170, x=850, y=1150, z=0.5, keys=flota(d, 20, y=1150) + [{"t": 0, "rot": 0}, {"t": d, "rot": 40}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[BANDA(), contador(0.05, d - 0.03, 2000, 2013, 0.5, miles=False, tam=180, color="#141414", capsula="#ffffffe6", x=470, y=1080)], sfx=[(0.1, "tic", -18)])


@v.plano(13, "el astronauta canadiense: el astronauta flota en el módulo")
def _(d):
    return P(MOD, [modulo(True), IMG("astro_c0", ancho=440, x=540, y=1120, z=0.5, keys=flota(d, 30, y=1120) + [{"t": 0, "rot": -12}, {"t": d, "rot": 10, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[BANDA(), rotulo(0.3, d - 0.05, "ASTRONAUTA CANADIENSE", tam=72, color="#ffffff", capsula="#c0392be6", y=560)], sfx=[(0.1, "roce", -20)])


@v.plano(18, "lo probó en la Estación Espacial Internacional: la estación grande cruzando sobre la Tierra")
def _(d):
    return P(ESP, [BG("bg_esp_petroleo"), estrellas(60, 2), IMG("tierra_arco", ancho=1080, x=540, y=1560, z=0.4),
                   IMG("estacion", ancho=980, x=540, y=900, z=0.55, keys=[{"t": 0, "x": 700}, {"t": d, "x": 380, "ease": "lineal"}])],
             cam(1.0, 1.08, (540, 950)), "corte", hud=[rotulo(0.4, d - 0.05, "ESTACIÓN ESPACIAL", tam=90, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "whoosh", -22)])


@v.plano(25, "se echó agua en el ojo: la botella suelta una gota que vuela al ojo")
def _(d):
    ox, oy = ojo_en(620, 1080, 700)
    return P(MOD, [modulo(), cara(x=620, y=1080, ancho=700), IMG("botella", ancho=170, x=200, y=900, z=0.6, keys=[{"t": 0, "rot": 60}, {"t": d, "rot": 50}]),
                   bola(260, 820, 70, keys=[{"t": 0, "x": 260, "y": 820, "op": 0}, {"t": 0.2, "op": 1}, {"t": d * 0.8, "x": ox, "y": oy, "ease": "suave"}]),
                   flecha([[260, 820], [ox - 60, oy - 30]], 0.2, d * 0.7, AZUL, 8, disc=[18, 14], z=0.55)],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[BANDA()], sfx=[(0.2, "burbuja", -16)])


@v.plano(31, "como si llorara: aparece una bolita en el ojo")
def _(d):
    ox, oy = ojo_en(540, 1080, 820)
    return P(MOD, [modulo(), cara(y=1080, ancho=820), bola(ox, oy, 110, keys=aparece(0.1) + late(0.6, 1, 0.08))],
             cam(1.0, 1.35, (540, 1050), (ox, oy)), "corte", hud=[BANDA()], sfx=[(0.1, "burbuja", -16)])


@v.plano(34, "y la lágrima no bajó por la mejilla: la lágrima amaga con bajar y la flecha se tacha")
def _(d):
    ox, oy = ojo_en(540, 1080, 820)
    return P(MOD, [modulo(), cara(y=1080, ancho=820), bola(ox, oy, 120, keys=[{"t": 0, "y": oy}, {"t": d * 0.3, "y": oy + 20, "ease": "suave"}, {"t": d * 0.6, "y": oy, "ease": "elastico"}]),
                   flecha([[ox - 100, oy + 80], [ox - 100, oy + 340]], 0.1, 0.5, "#ffffffee", 12, z=0.65), *tacha(ox - 100, oy + 210, d * 0.5, 110)],
             cam(1.0, 1.1, (540, 1050)), "corte", hud=[BANDA()], sfx=[(d * 0.5, "zap", -18)])


@v.plano(42, "se quedó pegada al ojo: la bola tiembla pero se queda")
def _(d):
    ox, oy = ojo_en(540, 1080, 820)
    return P(MOD, [modulo(), cara(y=1080, ancho=820), bola(ox, oy, 140, keys=late(0.1, 3, 0.06, 0.35)), senala(ox, oy, 0.2, d - 0.05, 110, AZUL)],
             cam(1.3, 1.5, (ox, oy)), "corte", hud=[BANDA(), rotulo(0.3, d - 0.05, "PEGADA AL OJO", tam=96, color="#141414", capsula="#7df9ffe6", y=560)], sfx=[(0.2, "pop", -20)])


@v.plano(47, "cuanto más agua, más grande se hacía la bola: la bola crece")
def _(d):
    ox, oy = ojo_en(540, 1080, 820)
    return P(MOD, [modulo(True), cara(y=1080, ancho=820), bola(ox, oy, 280, keys=[{"t": 0, "escala": 0.5}, {"t": d, "escala": 1.0, "ease": "suave"}]),
                   IMG("botella", ancho=150, x=180, y=780, z=0.6, keys=[{"t": 0, "rot": 55}, {"t": d, "rot": 70}])],
             cam(1.0, 1.1, (540, 1050)), "corte", hud=[BANDA()], sfx=[(0.1, "burbuja", -18), (0.6, "burbuja", -18), (1.1, "burbuja", -18)])


@v.plano(56, "hasta tapar el ojo entero: la bola cubre el ojo")
def _(d):
    ox, oy = ojo_en(540, 1080, 820)
    return P(MOD, [modulo(True), cara(y=1080, ancho=820), bola(ox, oy, 340, keys=[{"t": 0, "escala": 0.85}, {"t": 0.4, "escala": 1.05, "ease": "golpe"}, {"t": d, "escala": 1.1}])],
             cam(1.1, 1.3, (540, 1050), (ox, oy)), "corte", hud=[BANDA(), rotulo(0.3, d - 0.05, "EL OJO ENTERO", tam=100, color="#ffffff", capsula="#2a5ae8e6", y=560)], sfx=[(0.3, "impacto", -16)])


@v.plano(61, "¿por qué?: la bola sola flota en mitad del módulo")
def _(d):
    return P(MOD, [modulo(), bola(540, 1000, 340, keys=late(0.1, 2, 0.08, 0.4) + tiembla_agua(d, 0.04)), brillo(540, 1000, 420, "#bfefff", 0.5, 0.06)],
             cam(1.0, 1.08, (540, 1000)), "corte", hud=[BANDA(), rotulo(0.05, d - 0.03, "¿POR QUÉ?", tam=130, color="#141414", capsula="#ffd23fe6", y=1220)], sfx=[(0.05, "impacto", -18)])


@v.plano(63, "sin gravedad: en la Tierra la gota cae; arriba, flota")
def _(d):
    return P(OSC, [IMG("bg_cielo_dia", ancho=1080, x=0, y=960, z=0.06), IMG("bg_amanecer_orbital", ancho=1080, x=1080, y=960, z=0.07),
                   {"tipo": "forma", "forma": "rect", "ancho": 8, "alto": 2200, "relleno": "#ffffff", "x": 540, "y": 960, "z": 0.08},
                   IMG("lagrima", ancho=110, x=270, y=700, z=0.5, keys=[{"t": 0, "y": 650}, {"t": d * 0.8, "y": 1300, "ease": "entrada"}]),
                   IMG("lagrima", ancho=110, x=810, y=900, z=0.5, keys=flota(d, 25, y=900) + [{"t": 0, "rot": 0}, {"t": d, "rot": 60}])],
             cam(1.0, 1.03, (540, 960)), "corte", hud=[BANDA(), rotulo(0.2, d - 0.05, "TIERRA", tam=70, color="#141414", capsula="#ffffffe6", x=270, y=1230),
                                                        rotulo(0.2, d - 0.05, "ESPACIO", tam=70, color="#141414", capsula="#7df9ffe6", x=760, y=1230)], sfx=[(0.1, "roce", -20)])


@v.plano(65, "nada tira de la gota hacia abajo: la flecha de la gravedad se apaga")
def _(d):
    return P(MOD, [modulo(True), IMG("lagrima", ancho=200, x=540, y=850, z=0.5, keys=flota(d, 20, y=850)),
                   flecha([[540, 1050], [540, 1400]], 0.1, 0.5, "#ff3d3d", 16, z=0.55), *tacha(540, 1230, d * 0.5, 120)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[BANDA(), rotulo(0.3, d - 0.05, "NADA TIRA", tam=110, color="#ffffff", capsula="#c0392be6", y=560)], sfx=[(d * 0.5, "zap", -18)])


@v.plano(72, "lo que manda es la tensión superficial: la bola con su piel brillante")
def _(d):
    return P(MOD, [modulo(), bola(540, 1000, 560, keys=[{"t": 0, "ex": 1.0, "ey": 1.0}, {"t": d * 0.3, "ex": 1.05, "ey": 0.95, "ease": "suave"}, {"t": d * 0.6, "ex": 0.97, "ey": 1.03, "ease": "suave"}, {"t": d, "ex": 1.0, "ey": 1.0}]),
                   senala(540, 1000, 0.3, d - 0.05, 300, AZUL)],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[BANDA()], sfx=[(0.3, "brillo", -18)])


@v.plano(79, "el agua se agarra a sí misma: las moléculas se juntan dentro de la bola")
def _(d):
    pos = [(300, 800), (780, 820), (320, 1250), (770, 1240), (540, 1030)]
    els = [IMG("molecula_agua", ancho=280, x=x, y=y, z=0.5, keys=[{"t": 0, "x": x + (x - 540) * 0.6, "y": y + (y - 1030) * 0.6}, {"t": d * 0.7, "x": 540 + (x - 540) * 0.5, "y": 1030 + (y - 1030) * 0.5, "ease": "salida"}])
           for x, y in pos]
    return P(MOD, [modulo(True), bola(540, 1030, 1150, z=0.3, keys=[{"t": 0, "escala": 1.05, "op": 0.85}, {"t": d, "escala": 0.95, "op": 0.85, "ease": "suave"}]), *els],
             cam(1.0, 1.05, (540, 1030)), "corte",
             hud=[BANDA(), rotulo(0.3, d - 0.05, "SE AGARRA", tam=110, color="#141414", capsula="#7df9ffe6", y=560)], sfx=[(d * 0.6, "pop", -18)])


@v.plano(86, "y a todo lo que toca: la bola se pega a la botella")
def _(d):
    return P(MOD, [modulo(True), IMG("botella", ancho=260, x=540, y=1100, z=0.5, keys=flota(d, 15, y=1100)),
                   bola(540, 820, 200, keys=[{"t": 0, "x": 850, "y": 700}, {"t": d * 0.6, "x": 600, "y": 860, "ease": "salida"}, {"t": d, "x": 600, "y": 860}])],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[BANDA()], sfx=[(d * 0.6, "burbuja", -16)])


@v.plano(92, "por eso, allí arriba: la estación en órbita sobre la Tierra que gira")
def _(d):
    return P(ESP, [BG("bg_esp_violeta"), estrellas(60, 7), IMG("tierra_arco", ancho=1180, x=540, y=1560, z=0.4, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 2}]),
                   IMG("estacion", ancho=640, x=540, y=800, z=0.55, keys=flota(d, 15, y=800))],
             cam(1.0, 1.05, (540, 1000)), "corte", sfx=[(0.1, "senal", -24)])


@v.plano(96, "las lágrimas se quitan con una toalla: la toalla barre la bola del ojo")
def _(d):
    ox, oy = ojo_en(540, 1080, 820)
    return P(MOD, [modulo(), cara(y=1080, ancho=820), bola(ox, oy, 200, keys=[{"t": 0, "op": 1}, {"t": d * 0.5, "op": 0}]),
                   IMG("toalla", ancho=380, x=ox, y=oy, z=0.7, keys=[{"t": 0, "x": -250, "rot": -20}, {"t": d * 0.5, "x": ox + 60, "rot": 0, "ease": "salida"}, {"t": d, "x": 1300, "rot": 15, "ease": "entrada"}])],
             cam(1.0, 1.08, (540, 1050)), "corte", hud=[BANDA(), rotulo(0.3, d - 0.05, "CON TOALLA", tam=100, color="#141414", capsula="#ff9a3ae6", y=560)], sfx=[(d * 0.4, "roce", -16)])


@v.plano(103, "y no es lo único raro: el astronauta da una vuelta")
def _(d):
    return P(MOD, [modulo(True), IMG("astro_c1", ancho=420, x=540, y=1100, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 160, "ease": "suave"}] + flota(d, 25, y=1100))],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[BANDA(), rotulo(0.2, d - 0.05, "Y HAY MÁS", tam=110, color="#ffffff", capsula="#c0392be6", y=560)], sfx=[(0.1, "whoosh", -22)])


@v.plano(109, "los líquidos del cuerpo también suben hacia la cabeza: flechas azules suben por el cuerpo")
def _(d):
    fl = [flecha([[x, 1500], [x, 800]], 0.2 + k * 0.2, 0.9 + k * 0.2, AZUL, 14, z=0.6) for k, x in enumerate((450, 540, 630))]
    return P(MOD, [modulo(), IMG("cuerpo_flujo", ancho=400, x=540, y=1050, z=0.5, keys=flota(d, 10, y=1050)), *fl,
                   brillo(540, 640, 200, "#5ab0ff", 0.0, 0.55, keys=[{"t": 0.8, "op": 0}, {"t": 1.3, "op": 1}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[BANDA(), rotulo(0.4, d - 0.05, "SUBEN A LA CABEZA", tam=80, color="#141414", capsula="#7df9ffe6", y=560)], sfx=[(0.2, "subida", -22, {"dur": 1.0})])


@v.plano(118, "la cara se hincha: la cara normal pasa a hinchada")
def _(d):
    return P(MOD, [modulo(True), cara(y=1080, ancho=820, keys=[{"t": 0, "op": 1}, {"t": d * 0.5, "op": 0}]), cara("cara_hinchada", y=1080, ancho=820, z=0.51, keys=[{"t": 0, "op": 0}, {"t": d * 0.5, "op": 1, "escala": 1.0}, {"t": d, "escala": 1.04}])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[BANDA()], sfx=[(d * 0.45, "pop", -18)])


@v.plano(122, "las piernas adelgazan: las piernas se afinan")
def _(d):
    return P(MOD, [modulo(), IMG("cuerpo_flujo", ancho=400, x=540, y=1050, z=0.5, keys=[{"t": 0, "op": 1}, {"t": d * 0.5, "op": 0}]),
                   IMG("cuerpo_espacio", ancho=400, x=540, y=1050, z=0.51, keys=[{"t": 0, "op": 0}, {"t": d * 0.5, "op": 1}]), senala(540, 1300, 0.4, d - 0.05, 130, "#ff9a3a")],
             cam(1.0, 1.15, (540, 1050), (540, 1200)), "corte", hud=[BANDA(), rotulo(0.3, d - 0.05, "PIERNAS FINAS", tam=96, color="#141414", capsula="#ffe93de6", y=560)], sfx=[(d * 0.45, "pop", -18)])


@v.plano(126, "y la nariz se tapa, como si tuvieras un resfriado: el pañuelo flota hacia la nariz")
def _(d):
    return P(MOD, [modulo(True), cara("cara_hinchada", y=1080, ancho=820, keys=late(d * 0.6, 1, 0.04)),
                   IMG("panuelo", ancho=280, x=540, y=1180, z=0.6, keys=[{"t": 0, "x": 1000, "y": 800, "rot": 30}, {"t": d * 0.6, "x": 600, "y": 1110, "rot": -8, "ease": "salida"}, {"t": d, "x": 590, "y": 1120}])],
             cam(1.0, 1.08, (540, 1050)), "corte", hud=[BANDA(), rotulo(0.3, d - 0.05, "NARIZ TAPADA", tam=96, color="#ffffff", capsula="#c0392be6", y=560)], sfx=[(0.2, "roce", -20), (d * 0.62, "pop", -18)])


@v.plano(135, "así que en el espacio puedes estar triste: el astronauta junto al ojo de buey con la Tierra")
def _(d):
    return P(MOD, [modulo(), IMG("astro_c0", ancho=340, x=640, y=1180, z=0.5, keys=flota(d, 20, y=1180) + [{"t": 0, "rot": -15}, {"t": d, "rot": -5}])],
             cam(1.0, 1.08, (540, 1000), (700, 900)), "corte", hud=[BANDA()], sfx=[(0.1, "roce", -22), (1.4, "brillo", -22)])


@v.plano(143, "pero llorar es otra historia: la bola vuelve al ojo")
def _(d):
    ox, oy = ojo_en(540, 1050, 900)
    return P(MOD, [modulo(), cara(ancho=900), bola(ox, oy, 230, keys=[{"t": 0, "escala": 0.4}, {"t": d, "escala": 1.0, "ease": "suave"}] + tiembla_agua(d, 0.04))],
             cam(1.0, 1.12, (540, 1000), (ox, oy)), "corte", hud=[BANDA()], sfx=[(0.1, "burbuja", -18)])


@v.plano(148, "¿te atreverías a vivir allí arriba?: la estación sobre el amanecer en la Tierra")
def _(d):
    return P(ESP, [BG("bg_amanecer_orbital"), IMG("estacion", ancho=640, x=540, y=820, z=0.55, keys=[{"t": 0, "x": 460}, {"t": d, "x": 620, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[amarillo(0.3, d - 0.05, "¿TE ATREVES?", y=1150, tam=110, color=AMBAR)], sfx=[(0.1, "brillo", -20)])


def _micro_bola(d, ancho=520, b=False):
    return P(MOD, [modulo(b), bola(540, 1000, ancho, keys=[{"t": 0, "escala": 0.8}, {"t": d, "escala": 1.1, "ease": "salida"}] + tiembla_agua(d, 0.05, 0.24)),
                   brillo(540, 1000, 380, "#bfefff", 0.5, 0.06)],
             cam(1.1, 1.25, (540, 1000)), "corte", hud=[BANDA()], sfx=[(0.02, "burbuja", -16)])


@v.plano(37, "micro: «NO» en rojo sobre la lágrima")
def _(d):
    return P(MOD, [modulo(), IMG("lagrima", ancho=260, x=540, y=1000, z=0.5, keys=[{"t": 0, "escala": 1.2}, {"t": d, "escala": 1.0}]), *tacha(540, 1000, 0.02, 160)],
             cam(1.0, 1.1, (540, 1000)), "corte", hud=[BANDA()], sfx=[(0.02, "zap", -16)])


@v.plano(37, "no bajó: la cara otra vez, la bola quieta en el ojo", mas=0.45)
def _(d):
    ox, oy = ojo_en(540, 1080, 820)
    return P(MOD, [modulo(), cara(y=1080, ancho=820), bola(ox, oy, 120, keys=late(0.1, 2, 0.06, 0.4))], cam(1.15, 1.25, (540, 1000), (ox, oy)), "corte", hud=[BANDA()], sfx=[(0.1, "pop", -22)])


@v.plano(55, "micro: la bola en grande", mas=0.0)
def _(d):
    return _micro_bola(d, 560, True)


@v.plano(77, "micro: la piel de la bola tiembla")
def _(d):
    return _micro_bola(d, 760)


@v.plano(77, "tensión superficial (sigue): la bola con el anillo", mas=0.45)
def _(d):
    return P(MOD, [modulo(), bola(540, 1000, 560, keys=[{"t": 0, "ex": 1.03, "ey": 0.97}, {"t": d, "ex": 1.0, "ey": 1.0, "ease": "elastico"}]), senala(540, 1000, 0.05, d - 0.05, 300, AZUL)],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[BANDA(), rotulo(0.02, d - 0.05, "TENSIÓN", tam=120, color="#141414", capsula="#7df9ffe6", y=560)], sfx=[])


@v.plano(121, "micro: la cara hinchada de golpe")
def _(d):
    return P(MOD, [modulo(True), cara("cara_hinchada", y=1100, ancho=900, keys=[{"t": 0, "escala": 1.15}, {"t": d, "escala": 1.0, "ease": "golpe"}])],
             cam(1.2, 1.3, (540, 1000)), "corte", hud=[BANDA()], sfx=[(0.02, "pop", -16)])


v.construir("2026-11-24-tarde-02-lagrimas-espacio", version=2, bucle=0.35, musica={"generar": "curiosidad", "semilla": 224, "db": -13},
            claves=["lágrimas", "caen", "espacio", "Hadfield", "Estación", "ojo", "mejilla", "bola", "gravedad", "tensión", "superficial",
                    "toalla", "cabeza", "hincha", "piernas", "nariz", "resfriado", "llorar"])
