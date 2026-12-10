"""01 · Tus dedos no tienen músculos: los mueven tendones desde el antebrazo (como hilos de una marioneta) — método denso,
estilo del vídeo largo. Lote 2026-12-10-banco-l. Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210l as C  # noqa: E402
from comun_1210l import *  # noqa: E402,F401,F403
import ilus_1210l  # noqa: E402

SVG = ilus_1210l.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
RX = ["#0a2246", "#020814"]
CASA = ["#e8c8a0", "#6a4a30"]
CARNE = ["#4a0a14", "#14020a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


_P = P


def P(fondo, els, *a, **k):
    """Como P, con ambiente: motas frías en la radiografía, polvo dorado en casa y motas rojas dentro del cuerpo."""
    if fondo is RX:
        amb = [polvo("#bff4ff", 30, (0, 300, 1080, 1700), 3), brillo(540, 900, 520, "#2a8aff", 0.25, 0.07)]
    elif fondo is CARNE:
        amb = [polvo("#ffb0b8", 26, (0, 300, 1080, 1700), 5), brillo(540, 900, 520, "#ff3d5a", 0.2, 0.07)]
    else:
        amb = [polvo("#fff1c8", 22, (0, 300, 1080, 1700), 7), brillo(860, 520, 300, "#fff4d0", 0.3, 0.07)]
    return _P(fondo, list(els) + amb, *a, **k)


def mano(x, y, ancho, d, fps=6.0, keys=None, z=0.5, fot=("a", "b", "c")):
    """La mano de frente moviendo los dedos (fotogramas alternados en seco)."""
    return flip([f"mano_{f}" for f in fot], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


def lado(x, y, ancho, d, fot=("a", "b"), fps=3.0, z=0.5, keys=None):
    return flip([f"rx_lado_{f}" for f in fot], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


@v.plano(0, "gancho: una mano enorme mueve los dedos sin parar")
def _(d):
    els = [BG("bg_salon_1209c")] + mano(540, 1060, 980, d, 7.0, keys=arranque(540, 1060, d, "abajo", 260, 30))
    return P(CASA, els, cam(1.1, 1.2, (540, 820)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.15, "pop", -18), (0.45, "roce", -18)])


@v.plano(5, "solo huesos, tendones: radiografía, los huesos se encienden en lima y luego los tendones en cian")
def _(d):
    t = max(0.65, v.w(7) - v.w(5))
    return P(RX, [BG("bg_rayosx"), OB("rx_frente", 540, 1250, 1000, z=0.4),
                  OB("rx_frente_huesos", 540, 1250, 1000, z=0.41, keys=[{"t": 0, "op": 0}, {"t": 0.15, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.01, "op": 0}]),
                  OB("rx_frente_tendones", 540, 1250, 1000, z=0.42, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.01, "op": 1}])],
             cam(1.0, 1.12, (540, 800)), "corte", hud=[cap(0.05, t - 0.02, "HUESOS", "#141414", "#5dff8ae6", 110, y=560)],
             sfx=[(0.1, "zap", -18), (t, "zap", -18)])


@v.plano(8, "nervios y piel: un dedo cortado a lo largo, el nervio amarillo se señala y la cámara se acerca a la piel")
def _(d):
    return P(CARNE, [BG("bg_cuerpo"), OB("dedo_corte", 540, 1050, 640, z=0.5, keys=aparece(0.0, 0.3)), senala(668, 900, 0.2, d - 0.05, 80, ORO)],
             cam(1.0, 1.25, (540, 1000), (420, 950)), "corte", hud=[cap(0.05, d - 0.05, "NERVIOS · PIEL", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(11, "¿entonces quién los mueve?: la mano mueve los dedos y aparece la pregunta")
def _(d):
    els = [BG("bg_salon_1209c")] + mano(540, 1060, 900, d, 5.0, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 4, "ease": "suave"}])
    return P(CASA, els, cam(1.0, 1.06, (540, 900)), "corte", hud=[cap(0.15, d - 0.05, "¿QUIÉN?", "#141414", "#ff3df2e6", 130, y=560)], sfx=[(0.15, "pop", -18)])


@v.plano(15, "el antebrazo: la cámara baja de la mano al antebrazo y lo rodea un anillo")
def _(d):
    els = [BG("bg_salon_1209c")] + mano(540, 760, 900, d, 5.0) + [senala(560, 1380, 0.3, d - 0.05, 200, ORO)]
    return P(CASA, els, cam(1.0, 1.05, (540, 700), (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "ANTEBRAZO", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "whoosh", -18), (0.35, "ding", -18)])


@v.plano(17, "ahí están los músculos: en la radiografía, los músculos del antebrazo se encienden en rojo")
def _(d):
    return P(CARNE, [BG("bg_musculo"), OB("rx_frente", 540, 450, 1000, z=0.4),
                  OB("rx_frente_antebrazo", 540, 450, 1000, z=0.41, keys=[{"t": 0, "op": 0}, {"t": 0.25, "op": 1}] + late(0.3, 2, 0.04, 0.35))],
             cam(1.0, 1.08, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "MÚSCULOS", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(0.2, "zap", -18), (0.4, "golpe", -20)])


@v.plano(22, "que doblan y estiran los dedos: de lado, el dedo se dobla y se estira")
def _(d):
    els = [BG("bg_rayosx")] + lado(540, 1150, 1000, d, ("b", "c"), 2.6)
    return P(RX, els, cam(1.0, 1.05, (540, 900)), "corte", hud=[cap(0.15, d - 0.05, "DOBLAN · ESTIRAN", "#141414", "#2ff3ffe6", 96, y=560)], sfx=[(0.1, "roce", -18), (0.5, "roce", -20)])


@v.plano(27, "¿y cómo llega la fuerza al dedo?: una flecha sube del antebrazo hasta la punta del dedo")
def _(d):
    return P(RX, [BG("bg_rayosx"), OB("rx_frente", 540, 1000, 820, z=0.4),
                  flecha([[560, 1700], [555, 1250], [540, 1000], [530, 700], [528, 470]], 0.1, min(1.2, d - 0.1), ORO, 12, z=0.7)],
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¿CÓMO?", "#141414", "#ff3df2e6", 130, y=560)], sfx=[(0.1, "subida", -20)])


@v.plano(34, "con un tendón: el tendón del dedo corazón late en cian")
def _(d):
    return P(RX, [BG("bg_rayosx"), OB("rx_frente_tendones", 540, 1250, 1000, z=0.45, keys=aparece(0.0, 0.3) + late(0.35, 2, 0.04, 0.3))],
             cam(1.25, 1.35, (540, 820)), "corte", hud=[cap(0.15, d - 0.05, "UN TENDÓN", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.05, "zap", -18), (0.4, "ding", -20)])


@v.plano(37, "cruza la muñeca por el túnel carpiano: la muñeca cortada de través")
def _(d):
    return P(CARNE, [BG("bg_cuerpo"), OB("tunel_carpiano", 540, 1050, 1000, z=0.5, keys=[{"t": 0, "escala": 0.8, "rot": -6}, {"t": 0.5, "escala": 1.0, "rot": 0, "ease": "elastico"}, {"t": d, "escala": 1.05}]),
                     flecha([[200, 760], [330, 920]], 0.6, 0.9, CIAN, 8, z=0.7)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[amarillo(0.4, d - 0.05, "TÚNEL CARPIANO", y=1170, tam=92)], sfx=[(0.1, "whoosh", -16), (0.45, "pop", -18)])


@v.plano(44, "junto a otros ocho: los nueve tendones del túnel, uno encendido; el contador llega a nueve")
def _(d):
    return P(CARNE, [BG("bg_cuerpo"), OB("tunel_carpiano", 540, 1050, 1050, z=0.5),
                     OB("tunel_carpiano_uno", 540, 1050, 1050, z=0.51, keys=[{"t": 0, "op": 0}, {"t": 0.1, "op": 1}] + late(0.2, 2, 0.02, 0.3))],
             cam(1.15, 1.22, (540, 980)), "corte",
             hud=[contador(0.05, d - 0.05, 1, 9, max(0.5, d * 0.5), " TENDONES", tam=100, color="#141414", capsula="#2ff3ffe6", y=560)],
             sfx=[(0.1, "pop", -20), (0.3, "pop", -20), (0.5, "pop", -20)])


@v.plano(48, "y llega hasta el dedo: la cámara sube por el tendón hasta la punta")
def _(d):
    return P(RX, [BG("bg_rayosx"), OB("rx_frente_tendones", 540, 1250, 1000, z=0.45),
                  flecha([[535, 1250], [532, 900], [528, 620], [526, 500]], 0.05, min(0.9, d - 0.1), ORO, 10, z=0.7)],
             cam(1.2, 1.45, (540, 1150), (530, 640)), "corte", sfx=[(0.05, "subida", -20)])


@v.plano(53, "cuando el músculo se contrae: de lado, el flexor se encoge y se pone rojo")
def _(d):
    t = max(0.4, d * 0.45)
    return P(RX, [BG("bg_rayosx"), OB("rx_lado_a", 540, 650, 1000, z=0.45, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.01, "op": 0}]),
                  OB("rx_lado_b", 540, 650, 1000, z=0.46, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.01, "op": 1}])],
             cam(1.0, 1.06, (560, 1200)), "corte", hud=[cap(0.15, d - 0.05, "SE CONTRAE", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(t, "golpe", -16)])


@v.plano(58, "tira del tendón: flecha hacia abajo por el tendón, y el dedo se dobla")
def _(d):
    return P(RX, [BG("bg_rayosx"), OB("rx_lado_b", 540, 1150, 1000, z=0.45),
                  flecha([[640, 760], [640, 1000], [640, 1200]], 0.1, 0.6, ORO, 12, z=0.7)],
             cam(1.0, 1.05, (560, 1000)), "corte", hud=[cap(0.15, d - 0.05, "TIRA", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.1, "roce", -16)])


@v.plano(62, "el dedo se dobla: la mano de cerca dobla dos dedos")
def _(d):
    return P(CASA, [BG("bg_salon_1209c")] + mano(540, 1060, 1000, d, 3.0, fot=("a", "b")),
             cam(1.1, 1.18, (540, 820)), "corte", hud=[cap(0.1, d - 0.05, "SE DOBLA", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "pop", -18), (0.4, "pop", -20)])


@v.plano(66, "para estirarlo, otro músculo tira por encima: de lado, el extensor se enciende y el dedo se estira")
def _(d):
    t = max(0.4, d * 0.35)
    return P(RX, [BG("bg_rayosx"), OB("rx_lado_b", 540, 1150, 1000, z=0.45, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.01, "op": 0}]),
                  OB("rx_lado_c", 540, 1150, 1000, z=0.46, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.01, "op": 1}]),
                  flecha([[352, 1000], [352, 800], [356, 620]], t + 0.05, t + 0.5, ORO, 12, z=0.7)],
             cam(1.0, 1.05, (520, 950)), "corte", hud=[cap(0.15, d - 0.05, "POR ENCIMA", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(t, "golpe", -18)])


@v.plano(76, "como una marioneta: una cruceta de madera mueve la mano con hilos")
def _(d):
    els = [BG("bg_salon_1209c")] + flip(["marioneta_a", "marioneta_b"], d, 2.5, base=lambda n: OB(n, 540, 980, 820, z=0.5, keys=[{"t": 0, "y": 1040}, {"t": d, "y": 960, "ease": "suave"}]))
    return P(CASA, els, cam(1.0, 1.05, (540, 900)), "corte", hud=[amarillo(0.2, d - 0.05, "MARIONETA", y=1170, tam=100, color=ORO)], sfx=[(0.1, "tic", -16), (0.5, "tic", -18)])


@v.plano(79, "diez dedos movidos con hilos desde lejos: dos manos marioneta")
def _(d):
    els = [BG("bg_salon_1209c")]
    for i, x in enumerate((300, 780)):
        f = ("marioneta_a", "marioneta_b") if i == 0 else ("marioneta_b", "marioneta_a")
        els += flip(list(f), d, 3.0, base=lambda n, x=x: OB(n, x, 1000, 560, z=0.5, keys=[{"t": 0, "y": 1040}, {"t": d, "y": 980}]))
    return P(CASA, els, cam(1.0, 1.04, (540, 950)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 10, max(0.4, d * 0.4), " DEDOS", tam=110, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "tic", -18), (0.4, "tic", -18)])


@v.plano(86, "pruébalo: mueve los dedos (la mano grande otra vez)")
def _(d):
    els = [BG("bg_cocina")] + mano(540, 1120, 860, d, 8.0, keys=[{"t": 0, "escala": 0.9}, {"t": 0.3, "escala": 1.0, "ease": "elastico"}])
    return P(CASA, els, cam(1.0, 1.08, (540, 850)), "corte", hud=[cap(0.1, d - 0.05, "¡PRUÉBALO!", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.1, "pop", -16)])


@v.plano(91, "y tócate el antebrazo: una mano toca el antebrazo mientras los dedos se mueven")
def _(d):
    els = [BG("bg_oficina_gris")] + flip(["toca_antebrazo_a", "toca_antebrazo_b"], d, 4.0, base=lambda n: OB(n, 540, 1000, 1180, z=0.5)) + [senala(420, 1020, 0.3, d - 0.05, 150, ORO)]
    return P(CASA, els, cam(1.0, 1.06, (560, 1000)), "corte", hud=[cap(0.1, d - 0.05, "TÓCATE", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.2, "roce", -18)])


@v.plano(94, "¿notas cómo se mueve?: radiografía del antebrazo que se contrae y se suelta")
def _(d):
    els = [BG("bg_rayosx")] + lado(540, 520, 1000, d, ("a", "b"), 4.0)
    return P(RX, els, cam(1.05, 1.12, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¿LO NOTAS?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "golpe", -20), (0.45, "golpe", -20)])


@v.plano(98, "para los gestos finos, como escribir: un lápiz escribe")
def _(d):
    els = [BG("bg_cocina")] + flip(["lapiz_a", "lapiz_b"], d, 3.0, base=lambda n: OB(n, 500, 1050, 1500, z=0.5))
    return P(CASA, els, cam(1.05, 1.15, (600, 1000)), "corte", hud=[cap(0.1, d - 0.05, "GESTOS FINOS", "#141414", "#5dff8ae6", 100, y=560)], sfx=[(0.1, "trazo", -18), (0.4, "trazo", -20)])


@v.plano(106, "hay músculos pequeños en la palma: se encienden en magenta")
def _(d):
    return P(RX, [BG("bg_rayosx"), OB("rx_frente", 540, 1250, 1000, z=0.4),
                  OB("rx_frente_palma", 540, 1250, 1000, z=0.41, keys=[{"t": 0, "op": 0}, {"t": 0.2, "op": 1}] + late(0.3, 2, 0.03, 0.3))],
             cam(1.35, 1.45, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "EN LA PALMA", "#141414", "#ff3df2e6", 110, y=560)], sfx=[(0.15, "zap", -18)])


@v.plano(112, "en total, más de treinta músculos: toda la radiografía con los músculos encendidos")
def _(d):
    return P(CARNE, [BG("bg_musculo"), OB("rx_frente_antebrazo", 540, 960, 760, z=0.45, keys=aparece(0.0, 0.35))],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 30, max(0.5, d * 0.5), " MÚSCULOS", tam=100, color="#ffffff", capsula="#ff3d3de6", y=560, contar_prefijo="+")],
             sfx=[(0.1, "subida", -20)])


@v.plano(119, "y veintisiete huesos entre la mano y la muñeca: los huesos en lima")
def _(d):
    return P(RX, [BG("bg_rayosx"), OB("rx_frente_huesos", 540, 1250, 1000, z=0.45, keys=[{"t": 0, "escala": 1.05}, {"t": d, "escala": 1.0}])],
             cam(1.05, 1.12, (540, 850)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 27, max(0.5, d * 0.45), " HUESOS", tam=110, color="#141414", capsula="#5dff8ae6", y=560)],
             sfx=[(0.1, "tic", -18), (0.4, "tic", -18)])


@v.plano(127, "y ni uno solo de esos músculos está dentro de un dedo: el dedo por dentro y un cero rojo")
def _(d):
    return P(CARNE, [BG("bg_cuerpo"), OB("dedo_corte", 540, 1050, 640, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3, "ease": "suave"}])] + tacha(540, 1000, max(0.5, d * 0.55), 200),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "0 MÚSCULOS", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(max(0.5, d * 0.55), "zap", -16)])


@v.plano(139, "¿ya estás moviendo los dedos? (bucle): la mano enorme mueve los dedos")
def _(d):
    els = [BG("bg_salon_1209c")] + mano(540, 1060, 980, d, 7.0)
    return P(CASA, els, cam(1.15, 1.25, (540, 820)), "corte", hud=[cap(0.2, d - 0.05, "¿Y TÚ?", "#141414", "#ff3df2e6", 130, y=560)], sfx=[(0.2, "pop", -16), (0.5, "roce", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(4, "micro: una punta de dedo, de cerca")(micro(CASA, lambda d: [BG("bg_salon_1209c")] + mano(540, 1060, 980, d, 7.0), None, sfx="tic", foco=(470, 560)))

golpes(v, n=10, deja=1.0, maximo=0.7)
partir(v, n=1)
v.construir("2026-12-10-banco-l-01-dedos-sin-musculos", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1251, "db": -13},
            claves=["dedos", "músculos", "huesos", "tendones", "nervios", "piel", "antebrazo", "doblan", "estiran", "fuerza", "tendón", "muñeca",
                    "túnel", "carpiano", "ocho", "contrae", "tira", "dobla", "encima", "marioneta", "diez", "hilos", "tócate", "finos",
                    "palma", "treinta", "veintisiete", "dedo"],
            ep_extra={"sfx_bajo_voz": True})
