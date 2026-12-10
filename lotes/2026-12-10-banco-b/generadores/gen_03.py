"""03 · El déjà vu (cuántos lo sienten, el pueblo de realidad virtual y el escáner) — método denso, estilo del vídeo largo.
Experimento del lote: gancho de NEGACIÓN («No lo has vivido antes.»). Lote 2026-12-10-banco-b.
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210b as C  # noqa: E402
from comun_1210b import *  # noqa: E402,F401,F403
import ilus_1210b  # noqa: E402

SVG = ilus_1210b.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NOCHE = ["#0a0f2a", "#05060e"]
VIRT = ["#05061a", "#140a3a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


def cara(ex, x, y, ancho, keys=None, z=0.5, op=1.0, rv=False):
    """Busto de la estudiante (900×900) y, si rv, las gafas de realidad virtual encima (mismas claves)."""
    k = list(keys or [])
    els = [OB(f"estud_{ex}", x, y, ancho, z=z, keys=k, **({"op": op} if op < 1 else {}))]
    if rv:
        s = ancho / 900
        els.append(OB("gafas_rv", x, y + (330 - 450) * s, 300 * s, z=z + 0.01, keys=k))
    return els


def doble(x, y, ancho, d, ex="sorpresa", dx=70):
    """La cara y su «copia» translúcida desplazada, que se juntan: lo de ahora y lo que parece recuerdo."""
    return (cara(ex, x, y, ancho, keys=[{"t": 0, "x": x + dx, "op": 0.45}, {"t": d * 0.8, "x": x, "op": 0.0, "ease": "suave"}], z=0.48)
            + cara(ex, x, y, ancho, keys=[{"t": 0, "x": x - dx * 0.3, "escala": 1.0}, {"t": d, "x": x, "escala": 1.05, "ease": "suave"}], z=0.5))


def cerebro_frente(x, y, ancho, t0, z=0.5, keys=None):
    """El cerebro de lado (la frente a la izquierda) con la zona de la frente que se enciende en t0."""
    s = ancho / 800
    fx, fy = x + (190 - 400) * s, y + (230 - 280) * s
    return [OB("cerebro", x, y, ancho, z=z, keys=keys or []),
            brillo(fx, fy, 260 * s, MAG, 0.95, z + 0.02, keys=[{"t": 0, "op": 0}, {"t": t0, "op": 0}, {"t": t0 + 0.2, "op": 1}]),
            brillo(fx, fy, 130 * s, "#ffffff", 0.8, z + 0.03, keys=[{"t": 0, "op": 0}, {"t": t0, "op": 0}, {"t": t0 + 0.2, "op": 1}] + late(t0 + 0.3, 3, 0.15, 0.4)),
            senala(fx, fy, t0 + 0.1, 99, 150 * s, ORO, z + 0.05)]


@v.plano(0, "gancho: la cara de una chica sorprendida y su copia translúcida que se le junta (lo vivo y lo «ya visto»)")
def _(d):
    return P(NOCHE, [BG("bg_ciudad")] + doble(540, 1080, 1150, d, dx=120) + [brillo(540, 900, 380, CIAN, 0.3, 0.3, pulso=[0.12, 0.6])],
             cam(1.1, 1.0, (540, 1000)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.1, "senal", -18), (0.6, "brillo", -18)])


@v.plano(5, "aunque lo parezca: las dos imágenes encajan y vibra un anillo")
def _(d):
    return P(NOCHE, [BG("bg_ciudad")] + cara("concentrada", 540, 1100, 1000, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}])
             + ondas(540, 860, 0.05, d, 0.5, r1=380, color=CIAN, z=0.6),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "PARECE…", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(8, "eso es el déjà vu: la palabra en grande sobre el espacio virtual")
def _(d):
    return P(VIRT, [BG("bg_virtual")] + cara("neutra", 540, 1260, 820, keys=[{"t": 0, "y": 1320}, {"t": d, "y": 1240}]),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "DÉJÀ VU", "#ffffff", "#ff3df2e6", 140, y=560)], sfx=[(0.15, "ding", -16)])


@v.plano(19, "lo sienten dos de cada tres personas: tres personas y dos se encienden")
def _(d):
    s = C.SUELO["bg_ciudad"]
    els = [BG("bg_ciudad")]
    for k, (n, x) in enumerate((("voluntario_2", 230), ("voluntario_4", 540), ("voluntario_5", 850))):
        on = k < 2
        ti = 0.3 + k * 0.25
        els.append(PZ(n, x, s, 760, z=0.5, keys=[{"t": 0, "op": 0.45}, {"t": ti, "op": 0.45}, {"t": ti + 0.1, "op": 1.0 if on else 0.35}]))
        if on:
            els.append(brillo(x, s - 380, 300, CIAN, 0.0, 0.45, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 0}, {"t": ti + 0.12, "op": 0.6}]))
    return P(NOCHE, els, cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "2 DE CADA 3", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.3, "pop", -18), (0.55, "pop", -18)])


EDADES = ((10, 0.55), (20, 1.0), (30, 0.7), (40, 0.5), (50, 0.35), (60, 0.25))


def barras(d, t0=0.0, rojo=None):
    els = []
    for k, (_, h) in enumerate(EDADES):
        x = 170 + k * 148
        col = MAG if k == 1 else "#7a86b8"
        els.append({"tipo": "barra", "x": x, "y": 1050, "ancho": 100, "alto": 520, "vertical": True, "color": col, "fondo": "#ffffff14", "z": 0.6,
                    "keys": [{"t": 0, "progreso": 0 if t0 == 0 else h}, {"t": t0 + 0.08 * k, "progreso": 0 if t0 == 0 else h}, {"t": t0 + 0.08 * k + 0.4, "progreso": h, "ease": "salida"}]})
    if rojo is not None:
        els.append(flecha([[318, 760], [500, 900], [700, 1010], [920, 1120]], rojo, rojo + 0.6, ROJO, 10, z=0.7))
    return els


@v.plano(27, "sobre todo entre los quince y los veinticinco años: barras por edad, la más alta en la juventud")
def _(d):
    return P(VIRT, [BG("bg_virtual")] + barras(d), cam(1.0, 1.04, (540, 1000)), "corte",
             hud=[cap(0.1, d - 0.05, "15–25 AÑOS", "#ffffff", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "subida", -20)])


@v.plano(36, "y luego cada vez menos: una flecha roja baja por las barras")
def _(d):
    return P(VIRT, [BG("bg_virtual")] + barras(d, 0.0001, 0.1), cam(1.0, 1.04, (540, 1000)), "corte",
             hud=[cap(0.15, d - 0.05, "CADA VEZ MENOS", "#ffffff", "#ff3d3de6", 100, y=560)], sfx=[(0.1, "trazo", -18)])


@v.plano(41, "¿y qué pasa en tu cabeza?: la silueta de una cabeza y el cerebro que brilla")
def _(d):
    return P(VIRT, [BG("bg_seccion_cabeza"), OB("cerebro_brillo", 540, 820, 560, z=0.5, keys=late(0.2, 2, 0.08, 0.4))],
             cam(1.0, 1.06, (540, 900)), "corte", hud=[cap(0.15, d - 0.05, "¿QUÉ PASA?", "#141414", "#ff3df2e6", 120, y=1150)], sfx=[(0.15, "senal", -18)])


@v.plano(47, "en 2012, en Estados Unidos: la estudiante de pie en el espacio virtual, con el año")
def _(d):
    s = C.SUELO["bg_virtual"]
    return P(VIRT, [BG("bg_virtual"), PZ("estud_pie", 540, s, 900, z=0.5, keys=[{"t": 0, "x": 480}, {"t": d, "x": 560, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.15, d - 0.05, 2000, 2012, max(0.6, d * 0.5), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.2, "tic", -18)])


@v.plano(54, "una psicóloga metió a estudiantes en un pueblo virtual: la estudiante se pone las gafas")
def _(d):
    t = min(0.5, d * 0.4)
    return P(OSC, [BG("bg_oficina_gris")] + cara("neutra", 540, 1100, 1000)
             + [OB("gafas_rv", 540, 1100 + (330 - 450) * 1000 / 900, 333, z=0.52, keys=[{"t": 0, "y": 700, "op": 0}, {"t": 0.05, "op": 1}, {"t": t, "y": 1100 + (330 - 450) * 1000 / 900, "ease": "rebote"}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(t, d - 0.05, "ESTUDIANTES", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(t, "golpe", -18), (t + 0.1, "zap", -20)])


@v.plano(61, "en un pueblo de realidad virtual: una escena (un patio) aparece flotando en la rejilla")
def _(d):
    return P(VIRT, [BG("bg_virtual"), OB("sala_patio", 540, 1090, 800, z=0.5, keys=aparece(0.05, 0.4) + [{"t": 0.45, "rot": -2}, {"t": d, "rot": 2}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "REALIDAD VIRTUAL", "#141414", "#2ff3ffe6", 90, y=560)], sfx=[(0.05, "whoosh", -16), (0.3, "brillo", -18)])


def mismo(xc, yc, ancho, t0, color=CIAN):
    """Los tres puntos del reparto (objeto central y dos laterales) señalados en una sala de `ancho` px centrada en (xc, yc)."""
    s = ancho / 900
    return [senala(xc + (px - 450) * s, yc + (py - 400) * s, t0 + k * 0.12, 99, 70 * s, color) for k, (px, py) in enumerate(((450, 600), (190, 630), (710, 630)))]


@v.plano(65, "algunas escenas nuevas tenían las cosas colocadas igual: el patio arriba, el museo abajo, mismos puntos")
def _(d):
    return P(VIRT, [BG("bg_virtual"), OB("sala_patio", 540, 840, 560, z=0.5, keys=[{"t": 0, "x": 520}, {"t": d, "x": 560}]),
                    OB("sala_museo", 540, 1330, 560, z=0.5, keys=aparece(0.2, 0.35) + [{"t": 0.6, "x": 560}, {"t": d, "x": 520}])]
             + mismo(540, 840, 560, 0.5) + mismo(540, 1330, 560, 0.7),
             cam(1.0, 1.03, (540, 980)), "corte", hud=[cap(0.4, d - 0.05, "MISMO SITIO", "#141414", "#2ff3ffe6", 104, y=560)], sfx=[(0.5, "pop", -18), (0.7, "pop", -18)])


@v.plano(79, "pero con objetos distintos: la planta se convierte en estatua y los arbustos en bancos")
def _(d):
    t = min(0.6, d * 0.4)
    return P(VIRT, [BG("bg_virtual"), OB("sala_patio", 540, 1090, 800, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0, "ease": "suave"}]),
                    OB("sala_museo", 540, 1090, 800, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1, "ease": "suave"}, {"t": d, "escala": 1.04}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "OTROS OBJETOS", "#141414", "#ffd23fe6", 104, y=560)], sfx=[(0.1, "zap", -18)])


@v.plano(83, "y ahí saltaba el déjà vu: la estudiante con las gafas, sorprendida, con ondas")
def _(d):
    return P(VIRT, [BG("bg_virtual")] + cara("sorpresa", 540, 1100, 1000, rv=True, keys=[{"t": 0, "escala": 1.0}, {"t": 0.3, "escala": 1.06, "ease": "rebote"}, {"t": d, "escala": 1.04}])
             + ondas(540, 980, 0.1, d, 0.4, r1=420, color=MAG, z=0.6),
             cam(1.0, 1.06, (540, 1000), temblor=1), "corte", hud=[cap(0.15, d - 0.05, "¡DÉJÀ VU!", "#ffffff", "#ff3df2e6", 130, y=560)], sfx=[(0.1, "impacto", -16)], energia=0.85)


@v.plano(89, "el cerebro reconoce la forma: el cerebro y, a su lado, el reparto de los tres puntos que se enciende")
def _(d):
    return P(VIRT, [BG("bg_cerebro"), OB("cerebro", 540, 860, 600, z=0.5, keys=late(0.2, 1, 0.05, 0.4)),
                    OB("sala_museo", 540, 1290, 480, z=0.5, keys=[{"t": 0, "op": 0.9}])] + mismo(540, 1290, 480, 0.3, LIMA),
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.05, d - 0.05, "FORMA: SÍ", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(0.3, "ding", -18)])


@v.plano(94, "pero no encuentra el recuerdo: una foto del recuerdo que se borra y se tacha")
def _(d):
    t = d * 0.45
    return P(VIRT, [BG("bg_cerebro"), OB("recuerdo_3", 540, 1000, 560, z=0.5, keys=[{"t": 0, "op": 1, "rot": -4}, {"t": d, "op": 0.25, "rot": 3, "ease": "suave"}])]
             + tacha(540, 1000, t, 230),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "EL RECUERDO: NO", "#ffffff", "#ff3d3de6", 96, y=560)], sfx=[(t, "golpe", -16)])


@v.plano(99, "es una falsa familiaridad: la cara y su copia que no encaja")
def _(d):
    return P(NOCHE, [BG("bg_dormitorio")] + cara("concentrada", 600, 1100, 1000, keys=[{"t": 0, "x": 620, "op": 0.4}, {"t": d, "x": 720, "op": 0.25}], z=0.48)
             + cara("concentrada", 500, 1100, 1000, keys=[{"t": 0, "x": 500}, {"t": d, "x": 480}]),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "FALSA FAMILIARIDAD", "#141414", "#ffd23fe6", 80, y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(103, "otra pista llegó desde Escocia: el escáner aparece en una sala")
def _(d):
    s = C.SUELO["bg_oficina_gris"]
    return P(OSC, [BG("bg_oficina_gris"), PZ("escaner", 540, s, 560, z=0.5, pie=40, keys=aparece(0.05, 0.35))],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "ESCOCIA", "#ffffff", "#2a6ad8e6", 120, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(108, "al provocarlo dentro de un escáner: la camilla entra en el anillo")
def _(d):
    s = C.SUELO["bg_oficina_gris"]
    return P(OSC, [BG("bg_oficina_gris"), PZ("escaner", 540, s, 700, z=0.5, pie=40, keys=[{"t": 0, "x": 640}, {"t": d, "x": 560, "ease": "suave"}]),
                   brillo(700, s - 320, 160, CIAN, 0.4, 0.55, pulso=[0.2, 0.5])],
             cam(1.0, 1.08, (640, 1150)), "corte", hud=[cap(0.15, d - 0.05, "ESCÁNER", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "senal", -16), (0.4, "zap", -20)])


@v.plano(114, "se encendían zonas de la frente que revisan la memoria: la parte de delante del cerebro se ilumina")
def _(d):
    return P(VIRT, [BG("bg_cerebro")] + cerebro_frente(540, 1000, 900, 0.3, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 2}])
             + [flecha([[160, 1400], [290, 1080]], 0.4, 0.9, ORO, 9, z=0.7)],
             cam(1.0, 1.06, (480, 1000)), "corte", hud=[cap(0.2, d - 0.05, "LA FRENTE", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.3, "brillo", -16)])


@v.plano(124, "quizá el déjà vu es tu cerebro comprobando que no le engañan: el cerebro con un visto bueno que se dibuja")
def _(d):
    return P(VIRT, [BG("bg_cerebro"), OB("cerebro_brillo", 540, 1000, 820, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                    flecha([[400, 1020], [500, 1120], [700, 880]], 0.4, 0.9, LIMA, 22, punta=False, z=0.7)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "COMPRUEBA", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.5, "ding", -16)])


@v.plano(136, "¿cuándo fue tu último déjà vu? (bucle): la cara y su copia que se juntan otra vez")
def _(d):
    return P(NOCHE, [BG("bg_ciudad")] + doble(540, 1080, 1150, d, dx=120),
             cam(1.0, 1.1, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "¿Y EL TUYO?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "whoosh", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=560, tam=130):
    def fn(d):
        return P(fondo, els(d) + [polvo("#cfe8ff", 25, (0, 300, 1080, 1500), 5)], cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, tam, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(16, "micro: «ya visto»")(micro(VIRT, lambda d: [BG("bg_virtual")] + cara("sorpresa", 540, 1100, 1000), "«YA VISTO»", "#ffffff", "#ff3df2e6", "brillo", foco=(540, 900), tam=110))
v.plano(71, "micro: colocadas igual")(micro(VIRT, lambda d: [BG("bg_virtual"), OB("sala_museo", 540, 1050, 900, z=0.5)] + mismo(540, 1050, 900, 0.0), None, sfx="tic", foco=(540, 1150)))
v.plano(121, "micro: revisan la memoria")(micro(VIRT, lambda d: [BG("bg_cerebro")] + cerebro_frente(540, 1000, 900, 0.0), "REVISA", sfx="tic", foco=(330, 950)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=4, golpe=0.35)
v.construir("2026-12-10-banco-b-03-deja-vu", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1212, "db": -13},
            claves=["vivido", "parezca", "déjà", "vu", "francés", "visto»", "dos", "tres", "quince", "veinticinco", "menos", "cabeza?", "doce",
                    "psicóloga", "realidad", "virtual", "igual", "distintos", "cerebro", "forma", "recuerdo", "falsa", "familiaridad",
                    "Escocia", "escáner", "frente", "memoria", "comprobando", "último"],
            ep_extra={"sfx_bajo_voz": True})
