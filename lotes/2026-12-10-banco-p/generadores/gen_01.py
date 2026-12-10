"""01 · Las uñas de las manos crecen más del doble de rápido que las de los pies — método denso, estilo del vídeo largo.
Lote 2026-12-10-banco-p. Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210p as C  # noqa: E402
from comun_1210p import *  # noqa: E402,F401,F403
import ilus_1210p  # noqa: E402

SVG = ilus_1210p.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
OSC = ["#1c1630", "#07060e"]
CALIDO = ["#3a2418", "#120a06"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
# uñas en el lienzo de la mano (900×1300): pulgar, índice, medio, anular, meñique
UNAS_M = {"pulgar": (96, 760), "indice": (272, 350), "medio": (446, 318), "anular": (612, 352), "menique": (757, 445)}


def pt(x, y, ancho, px, py, w=900, h=1300):
    """Punto (px, py) del lienzo de una pieza colocada en (x, y) con `ancho` → coordenadas de pantalla."""
    s = ancho / w
    return x + (px - w / 2) * s, y + (py - h / 2) * s


def mano(x, y, ancho, d, crece=None, fot="a", keys=None, z=0.5):
    """La mano por el dorso. `crece`=(t1, t2): las uñas crecen a → b → c en seco; si no, se queda el fotograma `fot`."""
    k = list(keys or [])
    if not crece:
        return [OB(f"mano_unas_{fot}", x, y, ancho, z=z, keys=k)]
    t1, t2 = crece
    return [OB("mano_unas_a", x, y, ancho, z=z, keys=k + [{"t": 0, "op": 1}, {"t": t1, "op": 1, "ease": "lineal"}, {"t": t1 + 0.001, "op": 0}]),
            OB("mano_unas_b", x, y, ancho, z=z + 0.001, keys=k + [{"t": 0, "op": 0}, {"t": t1, "op": 0, "ease": "lineal"}, {"t": t1 + 0.001, "op": 1},
                                                                  {"t": t2, "op": 1, "ease": "lineal"}, {"t": t2 + 0.001, "op": 0}]),
            OB("mano_unas_c", x, y, ancho, z=z + 0.002, keys=k + [{"t": 0, "op": 0}, {"t": t2, "op": 0, "ease": "lineal"}, {"t": t2 + 0.001, "op": 1}])]


def pie(x, y, ancho, d, crece=None, keys=None, z=0.5):
    k = list(keys or [])
    if not crece:
        return [OB("pie_unas_a", x, y, ancho, z=z, keys=k)]
    return [OB("pie_unas_a", x, y, ancho, z=z, keys=k + [{"t": 0, "op": 1}, {"t": crece, "op": 1, "ease": "lineal"}, {"t": crece + 0.001, "op": 0}]),
            OB("pie_unas_b", x, y, ancho, z=z + 0.001, keys=k + [{"t": 0, "op": 0}, {"t": crece, "op": 0, "ease": "lineal"}, {"t": crece + 0.001, "op": 1}])]


def amb(fondo=OSC):
    return [polvo("#ffe6c0", 26, (0, 300, 1080, 1700), 4), brillo(540, 900, 520, "#ffb070" if fondo is CALIDO else "#7a6aff", 0.3, 0.06)]


def barra(x, ybase, ancho, alto, color, t0, dur, z=0.55):
    """Barra que crece desde abajo."""
    return {"tipo": "forma", "forma": "rect", "ancho": ancho, "alto": alto, "relleno": color, "x": x, "y": ybase - alto / 2, "z": z,
            "keys": [{"t": 0, "ey": 0.01, "y": ybase}, {"t": t0, "ey": 0.01, "y": ybase}, {"t": t0 + dur, "ey": 1.0, "y": ybase - alto / 2, "ease": "salida"}]}


@v.plano(0, "gancho: la mano enorme entra girando y sus uñas crecen a golpes")
def _(d):
    els = mano(540, 1050, 1000, d, crece=(0.45, 0.95), keys=arranque(540, 1050, d, "abajo", 300, 30))
    x, y = pt(540, 1050, 1000, *UNAS_M["medio"])
    els += [brillo(x, y - 40, 160, CIAN, 0.5, 0.6, pulso=[0.3, 0.9])]
    return P(OSC, els + amb(), cam(1.15, 1.05, (540, 900)), vineta=0.45,
             sfx=[(0.0, "whoosh", -14), (0.45, "pop", -14), (0.95, "pop", -12), (0.5, "brillo", -20)], energia=0.8)


@v.plano(3, "una carrera: cae la bandera de meta y ondea")
def _(d):
    return P(OSC, [OB("bandera_meta", 560, 1000, 760, z=0.5, keys=cae(0.0, 0.35, 300, 1000) + [{"t": 0.6, "rot": -4}, {"t": d, "rot": 4, "ease": "suave"}])] + amb(),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "CARRERA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.3, "golpe", -16)])


@v.plano(5, "ganan las de las manos: dos calles; la mano corre delante y llega a la meta, el pie se queda atrás")
def _(d):
    els = [{"tipo": "forma", "forma": "rect", "ancho": 1000, "alto": 260, "relleno": "#2a2440", "x": 540, "y": 900, "z": 0.2},
           {"tipo": "forma", "forma": "rect", "ancho": 1000, "alto": 260, "relleno": "#221c36", "x": 540, "y": 1200, "z": 0.2},
           {"tipo": "forma", "forma": "rect", "ancho": 14, "alto": 560, "relleno": "#ffffff", "x": 900, "y": 1050, "z": 0.3},
           flecha([[60, 1050], [1020, 1050]], 0, 0.01, "#ffffff55", 4, punta=False, z=0.25)]
    for x in range(120, 900, 120):
        els.append({"tipo": "forma", "forma": "rect", "ancho": 60, "alto": 8, "relleno": "#ffffff33", "x": x, "y": 1050, "z": 0.25})
    els += [OB("mano_unas_b", 200, 900, 220, z=0.5, keys=[{"t": 0, "x": 160}, {"t": d * 0.8, "x": 830, "ease": "suave"}, {"t": d, "x": 840}] + flota(d, 8, 900, 0.3)),
            OB("pie_unas_a", 200, 1200, 210, z=0.5, keys=[{"t": 0, "x": 160}, {"t": d, "x": 470, "ease": "suave"}] + flota(d, 6, 1200, 0.5)),
            brillo(830, 900, 140, LIMA, 0.4, 0.45, keys=[{"t": 0, "op": 0}, {"t": d * 0.8, "op": 0}, {"t": d * 0.85, "op": 1}])]
    return P(OSC, els + amb(), cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[cap(0.15, d - 0.05, "GANAN LAS MANOS", "#141414", "#5dff8ae6", 96, y=600)], sfx=[(0.1, "whoosh", -18), (d * 0.8, "ding", -16)])


@v.plano(10, "crecen unos tres milímetros y medio al mes: primer plano del dedo medio con la regla, la uña asoma")
def _(d):
    x0, y0, A = 560, 1500, 2600
    els = mano(x0, y0, A, d, crece=(max(0.3, d * 0.35), max(0.6, d * 0.7)), keys=[{"t": 0, "y": y0 + 30}, {"t": d, "y": y0 - 20}])
    x, y = pt(x0, y0, A, *UNAS_M["medio"])
    els += [OB("regla_en", x + 230, y + 60, 700, z=0.6, keys=[{"t": 0, "rot": 90, "x": x + 240}, {"t": 0.3, "rot": 90, "x": x + 230, "ease": "elastico"}])]
    return P(CALIDO, els + amb(CALIDO), cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 3.5, max(0.6, d * 0.5), " MM", decimales=1, tam=120, color="#141414", capsula="#ffd23fe6", y=600),
                  contexto(0.15, d - 0.05, "CADA MES")],
             sfx=[(0.2, "trazo", -18), (0.4, "tic", -20), (0.7, "tic", -20)])


@v.plano(18, "las de los pies, poco más de uno y medio: el pie grande desde arriba, la uña del dedo gordo apenas asoma")
def _(d):
    els = pie(540, 1100, 900, d, crece=max(0.5, d * 0.6), keys=[{"t": 0, "y": 1150, "escala": 0.95}, {"t": 0.4, "y": 1100, "escala": 1.0, "ease": "elastico"}])
    x, y = pt(540, 1100, 900, 300, 300, 900, 1200)
    els += [senala(x, y - 20, 0.4, d - 0.05, 110, CIAN)]
    return P(CALIDO, [BG("bg_cocina")] + els + amb(CALIDO), cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 1.6, max(0.6, d * 0.45), " MM", decimales=1, tam=120, color="#141414", capsula="#2ff3ffe6", y=600)],
             sfx=[(0.1, "whoosh", -18), (0.4, "pop", -18)])


@v.plano(28, "menos de la mitad: dos barras crecen, la de la mano el doble que la del pie")
def _(d):
    yb = 1450
    els = [barra(330, yb, 320, 760, "#5dff8a", 0.0, 0.35), barra(750, yb, 320, 350, "#2ff3ff", 0.1, 0.35),
           OB("mano_unas_c", 330, yb + 170, 300, z=0.6, keys=late(0.4, 1, 0.08, 0.3)), OB("pie_unas_a", 750, yb + 170, 290, z=0.6),
           flecha([[960, yb - 760], [960, yb - 380]], 0.35, 0.65, MAG, 12, z=0.7)]
    return P(OSC, els + amb(), cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[cap(0.1, d - 0.05, "MENOS DE LA MITAD", "#ffffff", "#ff3df2e6", 90, y=600)], sfx=[(0.1, "subida", -20), (0.6, "golpe", -18)])


@v.plano(32, "una uña de la mano se renueva entera en unos seis meses: la uña del medio se ilumina de la raíz a la punta")
def _(d):
    x0, y0, A = 540, 1350, 1900
    els = mano(x0, y0, A, d, fot="b")
    x, y = pt(x0, y0, A, *UNAS_M["medio"])
    els += [brillo(x, y + 110, 110, LIMA, 0.6, 0.6, keys=[{"t": 0, "y": y + 130}, {"t": d, "y": y - 60, "ease": "suave"}]),
            flecha([[x + 150, y + 150], [x + 150, y - 90]], 0.2, d * 0.8, LIMA, 9, z=0.7)]
    return P(CALIDO, els + amb(CALIDO), cam(1.0, 1.06, (540, 900)), "corte",
             hud=[contador(0.3, d - 0.05, 0, 6, max(0.6, d * 0.5), " MESES", tam=120, color="#141414", capsula="#5dff8ae6", y=600)],
             sfx=[(0.3, "subida", -20), (0.5, "tic", -20)])


@v.plano(44, "una del pie tarda hasta un año y medio: las hojas del calendario vuelan junto al pie")
def _(d):
    els = pie(380, 1180, 620, d, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}])
    for i in range(6):
        ti = 0.1 + i * min(0.22, d / 8)
        els.append(OB("calendario_hoja", 780, 1000, 300, z=0.55 + i * 0.01,
                      keys=[{"t": 0, "op": 0}, {"t": ti, "op": 1, "x": 780, "y": 1000, "rot": 0}, {"t": ti + 0.5, "x": 1100, "y": 600, "rot": 50, "op": 0, "ease": "entrada"}]))
    els.append(OB("calendario_taco", 780, 1050, 320, z=0.5))
    return P(OSC, [BG("bg_dormitorio")] + els + amb(), cam(1.0, 1.05, (560, 1100)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 18, max(0.7, d * 0.55), " MESES", tam=120, color="#141414", capsula="#2ff3ffe6", y=600),
                  contexto(0.3, d - 0.05, "AÑO Y MEDIO")],
             sfx=[(0.1, "roce", -18), (0.4, "roce", -18), (0.7, "roce", -18)])


@v.plano(53, "¿y por qué tanta diferencia?: la mano y el pie frente a frente, con una pregunta")
def _(d):
    els = mano(320, 1100, 480, d, fot="c", keys=flota(d, 10, 1100, 1.2)) + pie(780, 1110, 440, d, keys=flota(d, 10, 1110, 1.4))
    els += [OB("bandera_meta", 540, 820, 200, z=0.4, keys=[{"t": 0, "rot": -6}, {"t": d, "rot": 6}])]
    return P(OSC, els + amb(), cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[cap(0.1, d - 0.05, "¿POR QUÉ?", "#ffffff", "#ff3df2e6", 130, y=600)], sfx=[(0.1, "pop", -16)])


@v.plano(58, "una explicación: las manos trabajan más; dos manos teclean sobre el teclado")
def _(d):
    els = [OB("teclado", 540, 1250, 1050, z=0.4)]
    for i, (x, fase) in enumerate(((330, 0.0), (750, 0.12))):
        ks, t = [{"t": 0, "y": 1020}], fase
        while t < d:
            ks += [{"t": round(t, 3), "y": 1000, "ease": "suave"}, {"t": round(t + 0.12, 3), "y": 1040, "ease": "entrada"}]
            t += 0.26
        els.append(OB("mano_unas_a", x, 1020, 360, z=0.5 + i * 0.01, keys=ks + [{"t": 0, "rot": 180 + (10 if i else -10)}]))
    return P(CALIDO, [BG("bg_oficina_gris")] + els + amb(CALIDO), cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[cap(0.4, d - 0.05, "TRABAJAN MÁS", "#141414", "#ffd23fe6", 110, y=600)],
             sfx=[(0.1, "tic", -20), (0.36, "tic", -20), (0.62, "tic", -20), (0.88, "tic", -20)])


@v.plano(64, "y cada golpe: el martillo baja y saltan chispas")
def _(d):
    t = min(0.3, d * 0.4)
    return P(CALIDO, [BG("bg_oficina_gris"), OB("martillo", 540, 1050, 1000, z=0.5, keys=[{"t": 0, "rot": -40}, {"t": t, "rot": 8, "ease": "entrada"}, {"t": t + 0.15, "rot": 0}]),
                      brillo(900, 1150, 200, ORO, 0.7, 0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}, {"t": t + 0.4, "op": 0}])] + amb(CALIDO),
             cam(1.0, 1.08, (600, 1050), temblor=2), "corte", hud=[cap(0.02, d - 0.05, "GOLPES", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(t, "golpe", -12)])


@v.plano(68, "y cada roce: la mano frota adelante y atrás, con rayas de movimiento")
def _(d):
    ks, t, s = [], 0.0, 1
    while t < d + 0.01:
        ks.append({"t": round(t, 3), "x": 540 + s * 120, "ease": "suave"})
        t += 0.25
        s = -s
    return P(OSC, [OB("mano_unas_b", 540, 1080, 700, z=0.5, keys=ks + [{"t": 0, "rot": -90}]),
                   flecha([[260, 1350], [820, 1350]], 0.05, 0.3, CIAN, 8, z=0.6), flecha([[820, 1400], [260, 1400]], 0.2, 0.45, CIAN, 8, z=0.6)] + amb(),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.0, d - 0.03, "ROCES", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.05, "roce", -16), (0.3, "roce", -16)])


@v.plano(70, "estimulan la raíz de la uña: el dedo en corte, la raíz brilla bajo la piel")
def _(d):
    x0, y0, A = 560, 1050, 1900
    sx, sy = pt(x0, y0, A, 455, 178, 1100, 560)
    return P(CALIDO, [OB("dedo_corte", x0, y0, A, z=0.4, keys=[{"t": 0, "escala": 1.06}, {"t": d, "escala": 1.0}]),
                      brillo(sx, sy, 170, CIAN, 0.6, 0.5, pulso=[0.3, 0.9]), senala(sx, sy, 0.3, d - 0.05, 150, CIAN),
                      flecha([[sx - 280, sy - 330], [sx - 90, sy - 120]], 0.2, 0.5, CIAN, 10, z=0.7)],
             cam(1.0, 1.06, (sx, sy + 150)), "corte", hud=[cap(0.3, d - 0.05, "LA RAÍZ", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.3, "brillo", -16)])


@v.plano(76, "algunos estudios: una investigadora mide uñas con la regla")
def _(d):
    s = C.SUELO["bg_lab"]
    return P(CALIDO, [BG("bg_lab"), PZ("investigadora", 380, s, 760, z=0.5, keys=[{"t": 0, "x": 340}, {"t": d, "x": 400}]),
                      OB("regla_en", 760, 1000, 420, z=0.55, keys=aparece(0.2, 0.3) + [{"t": 0.5, "rot": 0}, {"t": d, "rot": -6}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "ESTUDIOS", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.2, "trazo", -18)])


@v.plano(80, "crecen algo más rápido en la mano que más usas: dos manos, la derecha brilla y sus uñas crecen")
def _(d):
    els = [OB("mano_unas_a", 310, 1150, 440, z=0.5, keys=[{"t": 0, "ex": -1.0}])] + mano(770, 1150, 440, d, crece=(max(0.3, d * 0.4), max(0.6, d * 0.75)))
    els += [brillo(770, 1100, 300, LIMA, 0.45, 0.4, pulso=[0.3, 0.8]), senala(770, 1000, 0.2, d - 0.05, 260, LIMA)]
    return P(OSC, els + amb(), cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[cap(0.2, d - 0.05, "LA QUE MÁS USAS", "#141414", "#5dff8ae6", 96, y=600)], sfx=[(0.3, "pop", -18), (0.6, "pop", -18)])


@v.plano(90, "¿y dentro de la mano?: la mano grande, la cámara se acerca a los dedos")
def _(d):
    return P(OSC, mano(540, 1150, 1000, d, fot="b", keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 2}]) + amb(), cam(1.0, 1.25, (540, 1100), (540, 800)), "corte",
             hud=[cap(0.1, d - 0.05, "¿Y DENTRO?", "#ffffff", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(95, "la uña del dedo medio es la más rápida: anillo en el dedo medio y cae una medalla de oro")
def _(d):
    x0, y0, A = 540, 1250, 1300
    x, y = pt(x0, y0, A, *UNAS_M["medio"])
    return P(OSC, mano(x0, y0, A, d, fot="c") + [senala(x, y, 0.1, d - 0.05, 100, ORO), OB("medalla_oro", x + 190, y + 90, 190, z=0.7, keys=cae(0.25, 0.6, y - 300, y + 90)),
                                                 brillo(x, y, 160, ORO, 0.5, 0.6, pulso=[0.2, 0.8])] + amb(),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "DEDO MEDIO", "#141414", "#ffd23fe6", 110, y=600), contexto(0.3, d - 0.05, "LA MÁS RÁPIDA")],
             sfx=[(0.1, "ding", -16), (0.55, "golpe", -18)])


@v.plano(104, "y la del meñique, la más lenta: anillo en el meñique, reloj de arena")
def _(d):
    x0, y0, A = 540, 1250, 1300
    x, y = pt(x0, y0, A, *UNAS_M["menique"])
    return P(OSC, mano(x0, y0, A, d, fot="c") + [senala(x, y, 0.1, d - 0.05, 90, CIAN), OB("reloj_arena_a", x - 120, y + 260, 200, z=0.7, keys=aparece(0.2, 0.3) + [{"t": 0.5, "rot": 0}, {"t": d, "rot": 180}])] + amb(),
             cam(1.0, 1.06, (620, 1050)), "corte", hud=[cap(0.1, d - 0.05, "MEÑIQUE", "#141414", "#2ff3ffe6", 110, y=600), contexto(0.5, d - 0.05, "LA MÁS LENTA")],
             sfx=[(0.1, "pop", -18), (0.5, "tictac", -22)])


@v.plano(111, "un médico midió su propia uña: el médico joven con la regla junto al pulgar")
def _(d):
    return P(CALIDO, [BG("bg_estudio_1800"), OB("medico_joven", 520, 1080, 900, z=0.5, keys=[{"t": 0, "escala": 0.97}, {"t": d, "escala": 1.02}]),
                      OB("regla_en", 800, 1250, 380, z=0.6, keys=aparece(0.3, 0.3) + [{"t": 0.6, "rot": -20}, {"t": d, "rot": -14}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "UN MÉDICO", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.2, "trazo", -18)])


@v.plano(117, "durante treinta y cinco años: las hojas del calendario pasan y el contador sube")
def _(d):
    els = [OB("calendario_taco", 540, 1100, 520, z=0.5, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 2}])]
    n = 8
    for i in range(n):
        ti = 0.05 + i * min(0.14, d / (n + 2))
        els.append(OB("calendario_hoja", 540, 1060, 480, z=0.55 + i * 0.01,
                      keys=[{"t": 0, "op": 0}, {"t": ti, "op": 1, "x": 540, "y": 1060, "rot": 0}, {"t": ti + 0.4, "x": 140 + (i % 2) * 800, "y": 600, "rot": -60 + (i % 2) * 120, "op": 0, "ease": "entrada"}]))
    return P(CALIDO, [BG("bg_estudio_1800")] + els + amb(CALIDO), cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 35, max(0.7, d * 0.6), " AÑOS", tam=120, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "roce", -18), (0.4, "roce", -18), (0.7, "roce", -18)])


@v.plano(122, "¿y qué vio?: el médico ya mayor, sorprendido")
def _(d):
    return P(CALIDO, [BG("bg_estudio_1800"), OB("medico_viejo", 540, 1080, 900, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "escala": 1.0}, {"t": d, "escala": 1.04}])],
             cam(1.0, 1.06, (540, 950)), "corte", hud=[cap(0.1, d - 0.05, "¿QUÉ VIO?", "#ffffff", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "pop", -16)])


@v.plano(125, "que con la edad crece más despacio: la gráfica que baja")
def _(d):
    els = [barra(200 + i * 170, 1450, 130, 620 - i * 120, ("#5dff8a", "#a8f05a", "#ffd23f", "#ff9a3a", "#ff3d3d")[i], 0.05 + i * 0.08, 0.3) for i in range(5)]
    els += [OB("mano_unas_b", 200 + i * 170, 1450 - (620 - i * 120) - 70, 110, z=0.6) for i in range(5)]
    els += [flecha([[160, 760], [920, 1180]], 0.3, 0.8, ROJO, 12, z=0.7)]
    return P(OSC, els + amb(),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.05, d - 0.05, "MÁS DESPACIO", "#ffffff", "#ff3d3de6", 110, y=600)], sfx=[(0.2, "subida", -20), (0.8, "golpe", -18)])


@v.plano(132, "¿cuál de tus uñas crees que va ganando? (bucle): la mano enorme otra vez, las uñas crecen")
def _(d):
    els = mano(540, 1050, 1000, d, crece=(max(0.4, d * 0.3), max(0.8, d * 0.6)), keys=[{"t": 0, "rot": -3, "escala": 0.97}, {"t": d, "rot": 3, "escala": 1.03}])
    x, y = pt(540, 1050, 1000, *UNAS_M["medio"])
    els += [brillo(x, y - 40, 160, CIAN, 0.5, 0.6, pulso=[0.3, 0.9])]
    return P(OSC, els + amb(), cam(1.1, 1.15, (540, 900)), "corte", hud=[cap(0.2, d - 0.05, "¿CUÁL GANA?", "#ffffff", "#ff3df2e6", 120, y=600)],
             sfx=[(0.3, "pop", -16), (0.7, "pop", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(16, "micro: al mes, la hoja del calendario cae")(micro(OSC, lambda d: [OB("calendario_hoja", 540, 1000, 640, z=0.5, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 8, "y": 1060}])], None, sfx="roce"))
v.plano(27, "micro: la uña del dedo gordo del pie, de cerca")(micro(CALIDO, lambda d: pie(540, 1400, 1800, d), None, sfx="tic", foco=(540, 900)))
v.plano(52, "micro: el calendario, de cerca")(micro(OSC, lambda d: [OB("calendario_taco", 540, 1000, 700, z=0.5, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 2}])], None, sfx="tic"))
v.plano(103, "micro: la uña del dedo medio, de cerca")(micro(OSC, lambda d: mano(540, 1550, 2600, d, fot="c"), None, sfx="tic", foco=(540, 1000)))
v.plano(131, "micro: la cara del médico mayor")(micro(CALIDO, lambda d: [BG("bg_estudio_1800"), OB("medico_viejo", 540, 1100, 1300, z=0.5)], None, sfx="tic", foco=(540, 950)))

golpes(v, n=5, deja=1.4, maximo=0.7)
partir(v, n=1)
v.construir("2026-12-10-banco-p-01-unas-carrera", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1251, "db": -13},
            claves=["uñas", "carrera", "manos", "milímetros", "mes", "pies", "mitad", "seis", "meses", "año", "diferencia", "trabajan", "golpe",
                    "roce", "raíz", "estudios", "usas", "medio", "rápida", "meñique", "lenta", "médico", "treinta", "cinco", "edad", "despacio", "ganando"],
            ep_extra={"sfx_bajo_voz": True})
