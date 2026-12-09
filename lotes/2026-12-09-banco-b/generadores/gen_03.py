"""03 · El Sol pierde unos cuatro millones de toneladas cada segundo — método denso, estilo del vídeo largo.
Banco 2026-12-09-banco-b (Jorge con el agente). Estructura: experimento (el Sol en la báscula). EXPERIMENTO del lote: gancho de pregunta.
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import math, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209b as C  # noqa: E402
from comun_1209b import *  # noqa: E402,F401,F403
import ilus_1209b  # noqa: E402

SVG = ilus_1209b.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
NUCLEO = ["#3a0a04", "#8a2a08"]
ESTUDIO = ["#2a1a10", "#120a06"]
PLAYA = ["#2a86d8", "#d8b47a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
# báscula de baño: lienzo 1000×600 centrado en (540, BY) con ancho BW; el eje de la aguja está en (500, 400) del lienzo
BY, BW = 1420, 900
SB = BW / 1000
AGX, AGY = 540, BY - 300 * SB + 400 * SB
SOLY, SOLR = BY - 300 * SB + 175 * SB - 330 + 25, 330   # el Sol apoyado en la plataforma


def sol_en(x, y, r, keys=None, z=0.4):
    """El Sol de cerca (pieza `sol_grande`, radio r) girando despacio, con un halo que late."""
    k = [dict(c) for c in (keys or [])]
    return [{**brillo(x, y, r * 1.9, "#ffcf6a", 0.45, z - 0.01, pulso=[0.06, 2.0]), "keys": [dict(c) for c in k if "rot" not in c]},
            OB("sol_grande", x, y, r / 0.3667, z=z, keys=k, anim={"girar": 4})]


def bascula(d, rot0, rot1, t0, t1, z=0.5):
    return [OB("bascula_sol", 540, BY, BW, z=z),
            OB("aguja_bascula", AGX, AGY, 300 * SB, z=z + 0.02, keys=[{"t": 0, "rot": rot0}, {"t": t0, "rot": rot0}, {"t": t1, "rot": rot1, "ease": "rebote"}])]


def balanza(d, ang0, ang1, t_inc, izq, der, ancho_izq=200, ancho_der=200, z=0.5):
    """Balanza de dos platos: la viga pasa de ang0 a ang1 con rebote en t_inc; un objeto encima de cada plato."""
    PX, PY, L = 540, 930, 360

    def ends(th):
        r = math.radians(th)
        return (PX - L * math.cos(r), PY + L * math.sin(r)), (PX + L * math.cos(r), PY - L * math.sin(r))

    def ang(t):
        if t <= t_inc: return ang0
        u = min((t - t_inc) / 0.8, 1); c1, c3 = 1.70158, 2.70158
        return ang0 + (ang1 - ang0) * (1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2)
    ts = [0, t_inc] + [t_inc + 0.05 * i for i in range(1, 17)] + [max(d, t_inc + 0.9)]
    kv, ki, kd, oi, od = [], [], [], [], []
    for t in ts:
        th = ang(t); (lx, ly), (rx, ry) = ends(th)
        kv.append({"t": round(t, 3), "rot": round(-th, 3), "ease": "lineal"})
        ki.append({"t": round(t, 3), "x": round(lx, 1), "y": round(ly + 200, 1), "ease": "lineal"})
        kd.append({"t": round(t, 3), "x": round(rx, 1), "y": round(ry + 200, 1), "ease": "lineal"})
        oi.append({"t": round(t, 3), "x": round(lx, 1), "y": round(ly + 345 - ancho_izq * 0.4, 1), "ease": "lineal"})
        od.append({"t": round(t, 3), "x": round(rx, 1), "y": round(ry + 345 - ancho_der * 0.4, 1), "ease": "lineal"})
    return [IMG("balanza_base", ancho=800, x=540, y=1260, z=z),
            IMG("plato_vacio", ancho=320, z=z + 0.01, keys=ki), IMG("plato_vacio", ancho=320, z=z + 0.01, keys=kd),
            IMG(izq, ancho=ancho_izq, z=z + 0.02, keys=oi), IMG(der, ancho=ancho_der, z=z + 0.02, keys=od),
            IMG("balanza_viga", ancho=800, x=PX, y=PY, z=z + 0.03, keys=kv)]


def espacio(*els):
    return [BG("bg_via_lactea")] + list(els)


def nucleo_fondo(*els):
    return [BG("bg_nucleo_sol")] + list(els) + [polvo("#fff0c0", 30, None, 9)]


@v.plano(0, "gancho: el Sol enorme, encima de una báscula, late y la aguja se mueve")
def _(d):
    return P(NEGRO, espacio(*bascula(d, 100, 70, 0.05, 0.6),
                            *sol_en(540, SOLY, SOLR, keys=[{"t": 0, "y": SOLY - 160, "escala": 0.92}, {"t": 0.4, "y": SOLY, "escala": 1.0, "ease": "bote"}, {"t": d, "escala": 1.02}])),
             cam(1.0, 1.25, (540, 1150)), vineta=0.4, sfx=[(0.0, "whoosh", -16), (0.3, "golpe", -14)])


@v.plano(4, "unos cuatro millones de toneladas: la aguja baja y la cifra cuenta")
def _(d):
    return P(NEGRO, espacio(*bascula(d, 70, 40, 0.1, 0.6), *sol_en(540, SOLY, SOLR, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 0.97}]),
                            brillo(AGX, AGY, 160, ROJO, 0.4, 0.53)),
             cam(1.1, 1.18, (540, 1250)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 4000000, max(0.6, d * 0.55), " T", contar_prefijo="−", tam=110, color="#ffffff", capsula="#ff3d3de6", y=560)],
             sfx=[(0.1, "subida", -18)])


@v.plano(9, "cada segundo: el cronómetro salta un segundo")
def _(d):
    return P(["#d8d8d8", "#8a8a8a"], [BG("bg_oficina_gris"), *cronometro(0, 6, 0.05, 0.25)], cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[cap(0.05, d - 0.05, "CADA SEGUNDO", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.05, "tic", -14)])


@v.plano(11, "en su centro: la cámara se mete en el Sol")
def _(d):
    return P(NEGRO, espacio(*sol_en(540, 1100, 520)), cam(1.0, 2.2, (540, 1100)), "corte",
             hud=[contexto(0.0, d - 0.03, "NÚCLEO")], sfx=[(0.0, "whoosh", -14)])


@v.plano(14, "a quince millones de grados: dentro del núcleo, el termómetro al rojo")
def _(d):
    return P(NUCLEO, nucleo_fondo(OB("termometro", 540, 1150, 300, z=0.55, keys=aparece(0.0, 0.3) + late(0.5, 2, 0.06)),
                                  brillo(540, 1430, 200, "#fff0a0", 0.7, 0.56, pulso=[0.2, 0.4])),
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 15000000, max(0.6, d * 0.55), " °C", tam=100, color="#ffffff", capsula="#ff3d3de6", y=560)], sfx=[(0.05, "subida", -18)])


@v.plano(19, "el hidrógeno se aplasta: cuatro núcleos de hidrógeno chocan en el centro")
def _(d):
    t = min(0.6, d * 0.6)
    els = []
    for i, (x, y) in enumerate(((180, 800), (900, 820), (200, 1500), (880, 1480))):
        fx_, fy_ = 540 + (x - 540) * 0.18, 1150 + (y - 1150) * 0.18
        els.append(OB("nucleo_h", x, y, 260, z=0.5 + i * 0.01, keys=[{"t": 0, "x": x, "y": y}, {"t": t, "x": fx_, "y": fy_, "ease": "entrada"}, {"t": d, "x": fx_ * 0.98 + 540 * 0.02, "y": fy_ * 0.98 + 1150 * 0.02}]))
    return P(NUCLEO, nucleo_fondo(*els), cam(1.0, 1.08, (540, 1150), temblor=2), "corte",
             hud=[cap(0.1, d - 0.05, "HIDRÓGENO", "#ffffff", "#d62f22e6", 120, y=560)], sfx=[(t - 0.05, "golpe", -14)])


@v.plano(23, "y se une para formar helio: destello y aparece un núcleo de helio")
def _(d):
    return P(NUCLEO, nucleo_fondo(fundido_blanco([{"t": 0, "op": 0.9}, {"t": 0.25, "op": 0}], "#fff6d0"),
                                  OB("nucleo_he", 540, 1150, 520, z=0.55, keys=aparece(0.05, 0.4) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": 25}]),
                                  brillo(540, 1150, 420, "#fff0a0", 0.6, 0.5, pulso=[0.15, 0.6])),
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "HELIO", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.02, "impacto", -12)])


@v.plano(29, "cada segundo funde unos seiscientos millones de toneladas: una lluvia de núcleos cae al centro")
def _(d):
    import random
    r = random.Random(3)
    els = []
    for i in range(14):
        a = r.uniform(0, 2 * math.pi)
        x0, y0 = 540 + math.cos(a) * 760, 1150 + math.sin(a) * 900
        ti = r.uniform(0, max(0.2, d * 0.5))
        els.append(OB("nucleo_h", x0, y0, r.uniform(110, 170), z=0.5 + i * 0.002, keys=[{"t": 0, "x": x0, "y": y0, "op": 1}, {"t": ti + 0.6, "x": 540, "y": 1150, "op": 0.2, "ease": "entrada"}]))
    els += [OB("nucleo_he", 540, 1150, 300, z=0.6, keys=late(0.3, 3, 0.08, 0.35)), brillo(540, 1150, 360, "#fff0a0", 0.7, 0.55, pulso=[0.2, 0.3])]
    return P(NUCLEO, nucleo_fondo(*els), cam(1.0, 1.06, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 600000000, max(0.6, d * 0.55), " T", tam=96, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "rumor", -16)], energia=0.8)


@v.plano(37, "pero hay un truco: el Sol con un anillo magenta que lo señala")
def _(d):
    return P(NEGRO, espacio(*sol_en(540, 1150, 330), senala(540, 1150, 0.1, d - 0.05, 420, MAG)), cam(1.0, 1.08, (540, 1150)), "corte",
             hud=[cap(0.1, d - 0.05, "EL TRUCO", "#ffffff", "#ff3df2e6", 130, y=560)], sfx=[(0.1, "subida", -18)])


@v.plano(41, "el helio que sale pesa un poquito menos que el hidrógeno que entró: la balanza baja del lado del hidrógeno")
def _(d):
    return P(ESTUDIO, [BG("bg_estudio_1800"), *balanza(d, 0, 9, min(0.9, d * 0.35), "cuatro_h", "nucleo_he", 230, 200)],
             cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[cap(0.1, d - 0.05, "UN POQUITO MENOS", "#141414", "#ffd23fe6", 90, y=560)],
             sfx=[(min(0.9, d * 0.35), "golpe", -16)])


@v.plano(50, "el hidrógeno que entró: primer plano del plato de los cuatro hidrógenos, que pesa más")
def _(d):
    return P(ESTUDIO, [BG("bg_estudio_1800"), *balanza(d, 9, 9, 0.0, "cuatro_h", "nucleo_he", 230, 200), senala(184, 1240, 0.05, d - 0.05, 150, ROJO)],
             cam(1.3, 1.4, (300, 1150)), "corte", hud=[cap(0.05, d - 0.05, "PESA MÁS", "#ffffff", "#d62f22e6", 120, y=560)], sfx=[(0.05, "tic", -18)])


@v.plano(54, "¿adónde va esa masa?: una chispa diminuta sale de la balanza")
def _(d):
    return P(ESTUDIO, [BG("bg_estudio_1800"), OB("particula", 540, 1100, 120, z=0.6, keys=[{"t": 0, "x": 540, "y": 1100}, {"t": d, "x": 700, "y": 800, "ease": "suave"}] + late(0.2, 3, 0.2)),
                       brillo(540, 1100, 180, "#fff0a0", 0.6, 0.59, keys=[{"t": 0, "x": 540, "y": 1100}, {"t": d, "x": 700, "y": 800, "ease": "suave"}])],
             cam(1.0, 1.08, (560, 1000)), "corte", hud=[cap(0.1, d - 0.05, "¿ADÓNDE VA?", "#ffffff", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "brillo", -16)])


@v.plano(58, "se convierte en luz y calor: el helio estalla en rayos dorados")
def _(d):
    rayos = [flecha([[540, 1150], [540 + 520 * math.cos(math.radians(a)), 1150 + 520 * math.sin(math.radians(a))]], 0.1, 0.45, ORO, 12, z=0.55)
             for a in range(0, 360, 45)]
    return P(NUCLEO, nucleo_fondo(OB("nucleo_he", 540, 1150, 320, z=0.6, keys=late(0.05, 2, 0.1)), brillo(540, 1150, 500, "#fff4c0", 0.7, 0.58, pulso=[0.2, 0.4])) + rayos,
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "LUZ Y CALOR", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "zap", -14), (0.2, "brillo", -18)])


@v.plano(64, "es la fórmula de Einstein: una pizarra antigua en el estudio, la tiza escribe")
def _(d):
    return P(ESTUDIO, [BG("bg_estudio_1800"), OB("pergamino", 540, 1150, 760, z=0.5, keys=aparece(0.0, 0.35)),
                       flecha([[300, 1150], [460, 1120], [620, 1170], [780, 1130]], 0.3, max(0.6, d * 0.7), "#3a2a1a", 8, punta=False, z=0.55)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[contexto(0.1, d - 0.05, "EINSTEIN")], sfx=[(0.3, "trazo", -18)])


@v.plano(69, "E igual a eme ce al cuadrado: la fórmula enorme en el pergamino")
def _(d):
    return P(ESTUDIO, [BG("bg_estudio_1800"), OB("pergamino", 540, 1150, 900, z=0.5), brillo(540, 1150, 400, "#fff0c0", 0.3, 0.51, pulso=[0.1, 0.8])],
             cam(1.0, 1.06, (540, 1150)), "corte",
             hud=[rotulo(0.05, d - 0.05, "E = mc²", tam=160, color="#3a1a08", capsula=None, x=540, y=1080)], sfx=[(0.05, "ding", -14)])


@v.plano(76, "un poquito de masa da muchísima energía: una chispa diminuta revienta en un destello enorme")
def _(d):
    t = min(0.6, d * 0.4)
    return P(NEGRO, espacio(OB("particula", 540, 1150, 90, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.05, "op": 0}]),
                            brillo(540, 1150, 700, "#fff4c0", 0.95, 0.55, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.3, "op": 1, "ease": "salida"}]),
            fundido_blanco([{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.06, "op": 0.85}, {"t": t + 0.5, "op": 0}], "#fff6d0"),
            *[flecha([[540, 1150], [540 + 600 * math.cos(math.radians(a)), 1150 + 600 * math.sin(math.radians(a))]], t, t + 0.35, ORO, 12, z=0.56) for a in range(15, 360, 30)]),
             cam(1.0, 1.08, (540, 1150), temblor=3), "corte", hud=[cap(0.15, d - 0.05, "MUCHÍSIMA ENERGÍA", "#141414", "#ffd23fe6", 90, y=560)], sfx=[(t, "impacto", -12)], energia=0.9)


@v.plano(83, "esa es la luz que te calienta la cara: la chica cierra los ojos al sol en la playa")
def _(d):
    return P(PLAYA, [BG("bg_playa_verano"), OB("cara_sol_calor", 540, 1300, 920, z=0.5, keys=aparece(0.0, 0.3)),
                     flecha([[860, 320], [640, 980]], 0.1, 0.5, ORO, 10, z=0.55), brillo(560, 1060, 260, "#ffd890", 0.4, 0.56, pulso=[0.1, 1.0])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "TU CARA", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "brillo", -18)])


@v.plano(92, "y lleva así unos cuatro mil quinientos millones de años: la Tierra da vueltas alrededor del Sol")
def _(d):
    import math as m
    ks = [{"t": round(d * i / 16, 3), "x": 540 + 380 * m.cos(m.radians(-90 + 720 * i / 16)), "y": 1150 - 150 * m.sin(m.radians(-90 + 720 * i / 16)), "ease": "lineal"} for i in range(17)]
    return P(NEGRO, espacio(*sol_en(540, 1150, 170), {"tipo": "forma", "forma": "elipse", "ancho": 760, "alto": 300, "relleno": "#ffffff", "op_relleno": 0, "grosor": 4,
                                                       "borde": CIAN, "x": 540, "y": 1150, "z": 0.3, "keys": [{"t": 0, "op": 0.6}]},
                            OB("tierra_azul", 540, 1300, 120, z=0.5, keys=ks)),
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 4500, max(0.6, d * 0.5), " MILLONES DE AÑOS", tam=78, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(102, "en total ha perdido más o menos lo que pesa Saturno: Saturno sale de la báscula del Sol")
def _(d):
    t = min(0.6, d * 0.3)
    return P(NEGRO, espacio(*bascula(d, 60, 45, t, t + 0.4), *sol_en(540, SOLY, SOLR),
                            OB("saturno", 540, 900, 420, z=0.6, keys=[{"t": 0, "x": 540, "y": 900, "escala": 0.3, "op": 0}, {"t": t, "op": 1, "escala": 0.6},
                                                                        {"t": d, "x": 800, "y": 780, "escala": 1.0, "ease": "salida"}])),
             cam(1.0, 1.05, (600, 1100)), "corte", hud=[cap(t, d - 0.05, "= SATURNO", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(t, "whoosh", -16)])


@v.plano(113, "¿se va a gastar?: la chica pone cara de susto")
def _(d):
    return P(PLAYA, [BG("bg_playa_verano"), OB("cara_sol_sorpresa", 540, 1300, 920, z=0.5, keys=aparece(0.0, 0.3))],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "¿SE GASTA?", "#ffffff", "#ff3df2e6", 120, y=560)], sfx=[(0.05, "pop", -16)])


@v.plano(117, "no te preocupes: eso no llega ni a una milésima parte del Sol (una rodajita finísima del Sol)")
def _(d):
    return P(NEGRO, espacio(*sol_en(540, 1150, 360), {"tipo": "forma", "forma": "rect", "ancho": 6, "alto": 760, "relleno": "#02030a", "x": 905, "y": 1150, "z": 0.6,
                                                       "keys": aparece(0.5, 0.3)}, senala(905, 1150, 0.6, d - 0.05, 90, CIAN)),
             cam(1.0, 1.06, (620, 1150)), "corte", hud=[cap(0.2, d - 0.05, "< 1/1.000", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.5, "zap", -18)])


@v.plano(130, "le queda combustible para unos cinco mil millones de años más: el depósito del Sol, aún medio lleno")
def _(d):
    return P(["#2a1a58", "#120a14"], [BG("bg_amanecer"), *sol_en(360, 1050, 200), {"tipo": "barra", "ancho": 140, "alto": 620, "x": 820, "y": 1150, "vertical": True, "color": ORO, "fondo": "#ffffff33", "z": 0.55,
                                                       "keys": [{"t": 0, "progreso": 0.0}, {"t": max(0.5, d * 0.5), "progreso": 0.55, "ease": "salida"}]}],
             cam(1.0, 1.05, (560, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 5000, max(0.6, d * 0.5), " MILLONES DE AÑOS", tam=78, color="#141414", capsula="#5dff8ae6", y=560)], sfx=[(0.1, "subida", -18)])


@v.plano(141, "¿lo sabías? (bucle): el Sol en la báscula, como al principio")
def _(d):
    return P(NEGRO, espacio(*bascula(d, 60, 100, 0.1, 0.7), *sol_en(540, SOLY, SOLR, keys=[{"t": 0, "escala": 1.02}, {"t": d, "escala": 1.0}])),
             cam(1.2, 1.0, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "¿LO SABÍAS?", "#ffffff", "#ff3df2e6", 110, y=560)], sfx=[(0.1, "tic", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(28, "micro: el helio recién hecho")(micro(NUCLEO, lambda d: nucleo_fondo(OB("nucleo_he", 540, 1150, 700, z=0.55, keys=late(0.0, 1, 0.06))), None, sfx="brillo", foco=(540, 1150)))
v.plano(112, "micro: Saturno de cerca")(micro(NEGRO, lambda d: espacio(OB("saturno", 540, 1150, 900, z=0.5, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 2}])), None, sfx="pop", foco=(540, 1150)))

golpes(v, n=4, deja=1.0, maximo=0.7)
partir(v, n=3)
v.construir("2026-12-09-banco-b-03-sol-adelgaza", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1293, "db": -13},
            claves=["adelgaza", "Sol?", "cuatro", "millones", "toneladas.", "segundo.", "centro,", "quince", "grados,", "hidrógeno", "helio.", "seiscientos",
                    "truco:", "menos", "masa?", "luz", "calor.", "Einstein:", "cuadrado.", "energía.", "cara.", "quinientos", "Saturno.", "gastar?",
                    "milésima", "combustible", "cinco", "más."],
            ep_extra={"sfx_bajo_voz": True})
