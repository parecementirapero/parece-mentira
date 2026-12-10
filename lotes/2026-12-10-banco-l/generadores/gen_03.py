"""03 · La primera webcam vigilaba una cafetera (Universidad de Cambridge, 1991; en la web en 1993; subastada en 2001) —
método denso, estilo del vídeo largo. EXPERIMENTO del lote: gancho POV. Sin marcas.
Lote 2026-12-10-banco-l. Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210l as C  # noqa: E402
from comun_1210l import *  # noqa: E402,F401,F403
import ilus_1210l  # noqa: E402

SVG = ilus_1210l.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
LAB = ["#cfc6ae", "#5a5040"]
CIELO = ["#8a9aaa", "#3a5a2a"]
ESP = ["#02030a", "#0a1030"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
LABS = C.SUELO["bg_lab_91"]

_P = P


def P(fondo, els, *a, **k):
    """Como P, con ambiente: polvo al trasluz en el laboratorio, estrellas en el espacio y bruma fría en el patio."""
    if fondo is ESP:
        amb = [estrellas(60, 5), brillo(800, 500, 360, "#5f7aff", 0.3, 0.07)]
    elif fondo is CIELO:
        amb = [polvo("#ffffff", 14, (0, 300, 1080, 1400), 7)]
    else:
        amb = [polvo("#fff8e0", 24, (0, 300, 1080, 1600), 3), brillo(540, 380, 420, "#fffbe0", 0.25, 0.07)]
    return _P(fondo, list(els) + amb, *a, **k)


def gotas(x, y0, y1, t0, d, cada=0.35, z=0.56):
    """Gotas de café que caen del filtro a la jarra mientras dura el plano."""
    out, t = [], t0
    while t < d:
        out.append({"tipo": "forma", "forma": "elipse", "ancho": 22, "alto": 34, "relleno": "#3a1a08", "op_relleno": 1, "grosor": 0, "borde": "#3a1a08",
                    "x": x, "y": y0, "z": z, "keys": [{"t": 0, "op": 0, "y": y0}, {"t": t, "op": 0, "y": y0}, {"t": t + 0.02, "op": 1}, {"t": t + 0.32, "y": y1, "op": 1, "ease": "entrada"}, {"t": t + 0.34, "op": 0}]})
        t += cada
    return out


def cafe(x, y, ancho, d, niveles=(100,), fps=2.0, keys=None, z=0.5, gotea=False):
    """La cafetera (con los niveles de café alternando para que suba) y, si `gotea`, el goteo del filtro."""
    els = flip([f"cafetera_{n}" for n in niveles], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or []))) if len(niveles) > 1 else [OB(f"cafetera_{niveles[0]}", x, y, ancho, z=z, keys=list(keys or []))]
    if gotea:
        s = ancho / 700
        els += gotas(x, y - 460 * s + 300 * s + 10, y - 460 * s + 560 * s, 0.05, d)
    return els


@v.plano(0, "gancho POV: la cafetera enorme vista por el visor de una cámara, el café sube y gotea")
def _(d):
    els = [BG("bg_lab_91")] + cafe(540, 1080, 740, d, (25, 60, 100), 2.2, keys=arranque(540, 1080, d, "abajo", 220, 20), gotea=True)
    els.append({**IMG("visor", ancho=1080, x=540, y=960), "z": 0.9, "keys": [{"t": 0, "op": 1}] + late(0.1, 3, 0.02, 0.5)})
    return P(LAB, els, cam(1.05, 1.15, (540, 960)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.1, "agua", -18), (0.4, "senal", -20)])


@v.plano(4, "y medio mundo te mira por internet: la Tierra de noche y pantallas que se encienden alrededor")
def _(d):
    els = [BG("bg_via_lactea"), OB("tierra_noche", 540, 1000, 760, z=0.4, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 12}])]
    for i, (x, y) in enumerate(((170, 700), (910, 720), (160, 1320), (920, 1300), (540, 600))):
        ti = 0.1 + i * 0.12
        els.append(OB("monitor_lleno", x, y, 230, z=0.6, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 0, "escala": 0.3}, {"t": ti + 0.25, "op": 1, "escala": 1.0, "ease": "elastico"}]))
        els.append(flecha([[x, y], [540 + (x - 540) * 0.45, 1000 + (y - 1000) * 0.45]], ti + 0.1, ti + 0.4, CIAN, 5, z=0.55))
    return P(ESP, els, cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "MEDIO MUNDO", "#141414", "#2ff3ffe6", 110, y=560)],
             sfx=[(0.1, "pop", -20), (0.3, "pop", -20), (0.5, "pop", -20)])


@v.plano(11, "Universidad de Cambridge: un edificio de piedra antiguo en un patio")
def _(d):
    return P(CIELO, [BG("bg_universidad")], cam(1.0, 1.08, (540, 900)), "corte",
             hud=[contexto(0.1, d - 0.05, "REINO UNIDO"), cap(0.2, d - 0.05, "CAMBRIDGE", "#141414", "#ffd23fe6", 110, y=640)], sfx=[(0.1, "ding", -20)])


@v.plano(14, "mil novecientos noventa y uno: la puerta de la universidad de cerca y el año")
def _(d):
    return P(CIELO, [BG("bg_universidad")], cam(1.4, 1.5, (540, 1250)), "corte",
             hud=[contador(0.05, d - 0.05, 1950, 1991, max(0.5, d * 0.5), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "tic", -18)])


@v.plano(19, "en un laboratorio de informática: la sala con monitores de tubo")
def _(d):
    return P(LAB, [BG("bg_lab_91")], cam(1.0, 1.1, (540, 1000), (600, 1020)), "corte",
             hud=[cap(0.15, d - 0.05, "LABORATORIO", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(0.1, "senal", -22)])


@v.plano(24, "unos quince investigadores: personas que se encienden una a una")
def _(d):
    return P(LAB, [BG("bg_lab_91")] + gente(10, 10, 0.05, y=1150, ancho=150, color=ORO), cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 15, max(0.5, d * 0.45), " PERSONAS", tam=100, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.1, "pop", -20), (0.3, "pop", -20), (0.5, "pop", -20)])


@v.plano(27, "compartían una sola cafetera: la cafetera en el laboratorio, señalada")
def _(d):
    return P(LAB, [BG("bg_lab_91")] + cafe(540, 1100, 640, d, keys=aparece(0.0, 0.35)) + [senala(540, 1100, 0.4, d - 0.05, 330, ORO)],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "UNA SOLA", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "pop", -18), (0.45, "ding", -20)])


@v.plano(31, "algunos trabajaban a varios tramos de escalera: una persona sube la escalera")
def _(d):
    return P(LAB, [BG("bg_escalera"), OB("adulto_camina", 200, 1240, 420, z=0.5, keys=[{"t": 0, "x": 200, "y": 1240}, {"t": d, "x": 820, "y": 1000, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "ESCALERAS", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "tic", -20), (0.4, "tic", -20), (0.7, "tic", -20)])


@v.plano(38, "y al llegar, muchas veces ya no quedaba café: la jarra vacía y un investigador decepcionado")
def _(d):
    return P(LAB, [BG("bg_lab_91"), OB("inv1_triste", 300, 1200, 700, z=0.45, keys=[{"t": 0, "y": 1260}, {"t": 0.4, "y": 1200, "ease": "elastico"}])]
             + cafe(760, 1150, 520, d, (0,), keys=late(0.3, 2, 0.05, 0.3)),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "¡VACÍA!", "#ffffff", "#ff3d3de6", 130, y=560)], sfx=[(0.3, "golpe", -18)])


@v.plano(47, "¿la solución?: una investigadora con cara de idea")
def _(d):
    return P(LAB, [BG("bg_lab_91"), OB("inv2_sorpresa", 540, 1150, 900, z=0.45, keys=aparece(0.0, 0.3))],
             cam(1.0, 1.08, (540, 1000)), "corte", hud=[cap(0.05, d - 0.05, "¿SOLUCIÓN?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "ding", -18)])


@v.plano(49, "apuntaron una cámara a la cafetera: la cámara a la izquierda, la cafetera a la derecha y una línea discontinua")
def _(d):
    return P(LAB, [BG("bg_lab_91"), OB("camara_91", 280, 1000, 520, z=0.5, keys=[{"t": 0, "x": -100, "rot": -10}, {"t": 0.4, "x": 280, "rot": 0, "ease": "elastico"}])]
             + cafe(800, 1080, 420, d) + [flecha([[130, 985], [520, 1040], [610, 1060]], 0.5, 0.9, LIMA, 7, disc=[22, 14], z=0.6)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "UNA CÁMARA", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(0.1, "whoosh", -18), (0.5, "senal", -20)])


@v.plano(55, "y la conectaron a sus ordenadores: un cable de la cámara al monitor, que se enciende")
def _(d):
    return P(LAB, [BG("bg_lab_91"), OB("camara_91", 250, 820, 420, z=0.5),
                   OB("monitor_lleno", 680, 1220, 640, z=0.5, keys=[{"t": 0, "op": 0.3}, {"t": 0.5, "op": 0.3}, {"t": 0.55, "op": 1}] + late(0.55, 1, 0.05, 0.3)),
                   flecha([[400, 860], [460, 1000], [560, 1050]], 0.1, 0.5, CIAN, 8, z=0.6)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "CONECTADA", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.55, "zap", -18)])


@v.plano(61, "una imagen diminuta en blanco y negro: la pantalla de cerca")
def _(d):
    return P(LAB, [BG("bg_lab_91"), OB("monitor_lleno", 540, 1100, 1200, z=0.5)], cam(1.2, 1.55, (540, 900), (540, 820)), "corte",
             hud=[cap(0.05, d - 0.05, "DIMINUTA", "#141414", "#ffffffe6", 120, y=560)], sfx=[(0.1, "senal", -20)])


@v.plano(68, "ciento veintiocho por ciento veintiocho píxeles: los píxeles enormes con la rejilla")
def _(d):
    return P(LAB, [OB("pixeles", 540, 1000, 1100, z=0.4, keys=[{"t": 0, "escala": 1.25}, {"t": d, "escala": 1.0, "ease": "suave"}])],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "128 × 128 PÍXELES", "#141414", "#2ff3ffe6", 96, y=560)], sfx=[(0.1, "tic", -18), (0.3, "tic", -18)])


@v.plano(74, "sin levantarse de la silla: una persona sentada frente a su pantalla")
def _(d):
    return P(LAB, [BG("bg_oficina_gris"), PZ("adulto_pantalla", 560, C.SUELO["bg_oficina_gris"], 760, z=0.5, keys=[{"t": 0, "x": 520}, {"t": d, "x": 580}])],
             cam(1.0, 1.06, (560, 1150)), "corte", hud=[cap(0.05, d - 0.05, "SENTADOS", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "roce", -20)])


@v.plano(79, "sabían si había café: el investigador sonríe con su taza")
def _(d):
    return P(LAB, [BG("bg_lab_91"), OB("inv1_feliz", 380, 1200, 760, z=0.45, keys=aparece(0.0, 0.3)),
                   OB("taza_cafe", 800, 1180, 300, z=0.5, keys=cae(0.1, 0.45, 700, 1180))],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "¡HAY CAFÉ!", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.35, "golpe", -18), (0.5, "ding", -20)])


@v.plano(83, "¿y qué pasó después?: la cámara gira hacia nosotros y su piloto late")
def _(d):
    return P(LAB, [BG("bg_lab_91"), OB("camara_91", 560, 1050, 900, z=0.5, keys=[{"t": 0, "rot": -8, "escala": 0.9}, {"t": d, "rot": 3, "escala": 1.05, "ease": "suave"}]),
                   brillo(470, 870, 90, ROJO, 0.7, 0.55, pulso=[0.3, 1.0])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "¿Y DESPUÉS?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(87, "en mil novecientos noventa y tres la conectaron a la web: la Tierra con arcos de luz")
def _(d):
    els = [BG("bg_via_lactea"), OB("tierra_noche", 540, 1050, 820, z=0.4, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 18}])]
    for i, (a, b) in enumerate((((300, 900), (780, 980)), ((380, 1250), (720, 760)), ((260, 1100), (820, 1200)), ((500, 700), (640, 1350)))):
        mid = ((a[0] + b[0]) / 2, min(a[1], b[1]) - 200)
        els.append(flecha([list(a), list(mid), list(b)], 0.1 + i * 0.25, 0.6 + i * 0.25, [CIAN, MAG, LIMA, ORO][i], 6, punta=False, z=0.55))
    return P(ESP, els, cam(1.0, 1.06, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 1991, 1993, max(0.4, d * 0.3), "", miles=False, tam=130, color="#141414", capsula="#2ff3ffe6", y=560), contexto(0.5, d - 0.05, "EN LA WEB")],
             sfx=[(0.1, "subida", -20), (0.6, "senal", -20)])


@v.plano(98, "y se convirtió en la primera webcam: la cámara con una medalla de oro")
def _(d):
    return P(LAB, [BG("bg_lab_91"), OB("camara_91", 540, 1050, 820, z=0.5), OB("medalla_oro", 820, 1250, 260, z=0.55, keys=cae(0.05, 0.45, 700, 1250)),
                   brillo(820, 1250, 200, ORO, 0.5, 0.5, pulso=[0.3, 0.9])],
             cam(1.0, 1.06, (560, 1100)), "corte", hud=[amarillo(0.05, d - 0.05, "LA PRIMERA WEBCAM", y=640, tam=88, color=ORO)], sfx=[(0.35, "ding", -16)])


@v.plano(105, "la vieron millones de personas: una rejilla de pantallas que se encienden")
def _(d):
    els = [BG("bg_via_lactea")]
    for i in range(12):
        fila, col = divmod(i, 3)
        x, y = 220 + col * 320, 760 + fila * 220
        ti = 0.05 + i * min(0.06, d / 20)
        els.append(OB("monitor_lleno" if i % 4 else "monitor_vacio", x, y, 260, z=0.5, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 0, "escala": 0.5}, {"t": ti + 0.2, "op": 1, "escala": 1.0, "ease": "elastico"}]))
    return P(ESP, els, cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 1000000, max(0.6, d * 0.5), " PERSONAS", tam=96, color="#141414", capsula="#ffd23fe6", y=560, contar_prefijo="+")],
             sfx=[(0.1, "pop", -20), (0.3, "pop", -20), (0.5, "pop", -20)])


@v.plano(110, "en dos mil uno la apagaron: el piloto de la cámara se apaga")
def _(d):
    t = max(0.5, d * 0.5)
    return P(LAB, [BG("bg_lab_91"), OB("camara_91", 540, 1050, 820, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.01, "op": 0}]),
                   OB("camara_91_off", 540, 1050, 820, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.01, "op": 1}])],
             cam(1.05, 1.12, (560, 1000)), "corte",
             hud=[contador(0.05, d - 0.05, 1993, 2001, max(0.4, d * 0.4), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(t, "zap", -16)])


@v.plano(116, "y la cafetera se subastó: cae el mazo junto a la cafetera")
def _(d):
    return P(LAB, [BG("bg_lab_91")] + cafe(380, 1100, 520, d, ("apagada",)) + [OB("mazo", 800, 1300, 420, z=0.55, keys=[{"t": 0, "rot": -35}, {"t": 0.35, "rot": 0, "ease": "golpe"}])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "¡SUBASTA!", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.35, "golpe", -12)], energia=0.85)


@v.plano(121, "por más de tres mil libras: monedas de oro y el contador")
def _(d):
    return P(LAB, [BG("bg_lab_91"), OB("monedas_oro", 540, 1150, 760, z=0.5, keys=cae(0.0, 0.4, 800, 1150))] + cafe(540, 830, 300, d, ("apagada",), z=0.45),
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 3000, max(0.5, d * 0.45), " LIBRAS", tam=110, color="#141414", capsula="#ffd23fe6", y=560, contar_prefijo="+")],
             sfx=[(0.3, "golpe", -16), (0.45, "brillo", -18)])


@v.plano(127, "¿tú habrías mirado una cafetera por internet? (bucle): la cafetera en el visor otra vez")
def _(d):
    els = [BG("bg_lab_91")] + cafe(540, 1080, 740, d, (25, 60, 100), 2.2, gotea=True)
    els.append({**IMG("visor", ancho=1080, x=540, y=960), "z": 0.9})
    return P(LAB, els, cam(1.05, 1.15, (540, 960)), "corte", hud=[cap(0.2, d - 0.05, "¿Y TÚ?", "#141414", "#ff3df2e6", 130, y=640)], sfx=[(0.1, "agua", -18), (0.4, "senal", -20)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(46, "micro: el fondo de la jarra vacía, de cerca")(micro(LAB, lambda d: [BG("bg_lab_91")] + cafe(540, 1060, 860, d, (0,)), None, sfx="tic", foco=(540, 1300)))
v.plano(30, "micro: el café de la jarra, de cerca")(micro(LAB, lambda d: [BG("bg_lab_91")] + cafe(540, 1060, 860, d, (100,), gotea=True), None, sfx="agua", foco=(540, 1150)))
v.plano(67, "micro: un píxel gris, de cerca")(micro(LAB, lambda d: [OB("pixeles", 540, 1000, 1100, z=0.4)], None, sfx="tic", foco=(400, 760)))

golpes(v, n=10, deja=1.0, maximo=0.7)
partir(v, n=0)
v.construir("2026-12-10-banco-l-03-webcam-cafetera", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1253, "db": -13},
            claves=["POV", "cafetera", "mundo", "internet", "Cambridge", "noventa", "laboratorio", "quince", "investigadores", "escalera", "café",
                    "solución", "cámara", "ordenadores", "imagen", "blanco", "negro", "veintiocho", "píxeles", "silla", "tres", "web", "webcam",
                    "millones", "apagaron", "subastó", "libras"],
            ep_extra={"sfx_bajo_voz": True})
