"""01 · El agua de tu vaso es más vieja que el Sol — método denso, estilo del vídeo largo. Lote 2026-12-05-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]   (sin voz: tiempos provisionales a 2,85 palabras/s)"""
import math, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1205t as C  # noqa: E402
from comun_1205t import *  # noqa: E402,F401,F403
import ilus_1205t  # noqa: E402

SVG = ilus_1205t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
COC = ["#e8dcc8", "#a89a80"]
NUBE = ["#03040e", "#1a1050"]
CAMP = ["#5aa0e0", "#7aa04a"]
LAB = ["#c8d4dc", "#2a343e"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SC = SUELO["bg_cocina"]
SL = SUELO["bg_laboratorio"]


def solp(x, y, ancho, keys=None, z=0.4, glow=True):
    """Sol de dibujo (con rayos) que gira despacio, con su resplandor."""
    els = [brillo(x, y, ancho * 0.9, "#ffcf6a", 0.55, z - 0.01, pulso=[0.06, 2.0], keys=[dict(k) for k in (keys or []) if "op" in k or "x" in k or "y" in k])] if glow else []
    return els + [OB("sol_dibujo", x, y, ancho, z=z, anim={"girar": 6}, keys=list(keys or []))]


def coc(*els):
    return [BG("bg_cocina"), BANDA(), *els]


def llenando(d, x=540, y=1150, ancho=640, z=0.5, keys=None, fps=12):
    """Vaso enorme que se llena: el chorro cae desde arriba (dos fases que se alternan), salpica en corona y saltan gotas."""
    k = keys or []
    alto = ancho * 760 / 520
    sup = y - alto / 2 + 0.36 * alto       # superficie del agua dentro del vaso
    cw = ancho * 0.24
    ch = cw * 1400 / 260
    cy = sup + 30 - ch / 2
    els = [OB("vaso_frente", x, y, ancho, z=z, keys=list(k))]
    els += flip(["chorro_a", "chorro_b"], d, fps, base=lambda n: OB(n, x, cy, cw, z=z + 0.02, keys=list(k)))
    els += flip(["corona_a", "corona_b"], d, fps * 0.7, base=lambda n: OB(n, x, sup - ancho * 0.12, ancho * 0.95, z=z + 0.03, keys=list(k)))
    r = random.Random(5)
    for i in range(6):   # gotas que saltan hacia la cámara
        t0 = r.uniform(0, 0.9)
        dx = r.choice((-1, 1)) * r.uniform(120, 380)
        g = []
        t = t0
        while t < d:
            g += [{"t": round(t, 3), "x": x, "y": sup, "op": 1, "escala": 0.4}, {"t": round(t + 0.55, 3), "x": x + dx, "y": sup - r.uniform(150, 380), "escala": 1.4, "ease": "salida"},
                  {"t": round(t + 0.7, 3), "op": 0}]
            t += r.uniform(0.7, 1.1)
        els.append(OB("gota_normal", x, sup, r.uniform(40, 70), z=z + 0.04, keys=[{"t": 0, "op": 0}] + g))
    els.append(brillo(x, sup, ancho * 0.5, "#bfe8ff", 0.35, z + 0.01, pulso=[0.15, 0.4]))
    return els


@v.plano(0, "gancho: un chorro cae y llena un vaso enorme que salpica hacia la cámara")
def _(d):
    return P(COC, coc(*llenando(d, 540, 1180, 700, keys=arranque(540, 1180, d, "abajo", 260, 30))),
             cam(1.3, 1.0, (540, 1050)), vineta=0.35, sfx=[(0.0, "agua", -12), (0.3, "burbuja", -20)])


@v.plano(5, "es más antigua que el Sol: detrás del vaso sale un Sol enorme")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), brillo(760, 1000, 500, "#ffb040", 0.5, 0.25, keys=[{"t": 0, "op": 0.2}, {"t": 0.6, "op": 1}]),
                     *solp(760, 1000, 560, keys=[{"t": 0, "y": 1250}, {"t": d, "y": 980, "ease": "salida"}]),
                     OB("vaso_frente", 340, 1180, 400, z=0.5, keys=[{"t": 0, "y": 1200}, {"t": d, "y": 1160, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "MÁS VIEJA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "subida", -18)])


@v.plano(11, "al menos, parte del agua de tu vaso: unas gotas del vaso se iluminan, no todas")
def _(d):
    r = random.Random(11)
    els = [BG("bg_cocina"), BANDA(), PZ("vaso_frente", 540, SC, 900, z=0.45)]
    for i in range(9):
        x, y = r.uniform(380, 700), r.uniform(1000, 1330)
        on = i < 4
        ti = 0.25 + i * 0.07
        els.append(OB("gota_normal", x, y, 70, z=0.5 + i * 0.001, keys=[{"t": 0, "op": 0.55}, {"t": ti, "op": 0.55}, {"t": ti + 0.1, "op": 1 if on else 0.35}]))
        if on:
            els.append(brillo(x, y, 70, ORO, 0.7, 0.49, keys=[{"t": ti, "op": 0}, {"t": ti + 0.15, "op": 1}]))
    return P(COC, els, cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "PARTE", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.25, "brillo", -18)])


@v.plano(19, "el Sol tiene cuatro mil seiscientos millones de años: el Sol gira en el espacio y la cifra corre")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), *solp(540, 1150, 900, z=0.45, keys=[{"t": 0, "escala": 0.9}, {"t": d, "escala": 1.0}])],
             cam(1.0, 1.06, (540, 1150)), "corte",
             hud=[contador(0.15, d - 0.05, 0, 4600, max(0.7, d * 0.55), "", tam=150, color="#141414", capsula="#ffd23fe6", y=560),
                  rotulo(0.4, d - 0.05, "MILLONES DE AÑOS", tam=62, color="#ffffff", capsula="#141414cc", y=700)], sfx=[(0.15, "subida", -18)])


@v.plano(30, "¿cómo se sabe?: una lupa pasa por delante del vaso")
def _(d):
    return P(COC, coc(PZ("vaso_frente", 540, SC, 760, z=0.45), OB("lupa", 540, 1100, 520, z=0.6, keys=[{"t": 0, "x": 260, "y": 1300, "rot": -20}, {"t": d, "x": 700, "y": 1000, "rot": 10, "ease": "suave"}])),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¿CÓMO?", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(0.1, "roce", -18)])


@v.plano(33, "hay agua normal: una gota azul clara cae en la mesa")
def _(d):
    return P(COC, coc(PZ("gota_normal", 330, SC, 420, z=0.5, keys=cae(0.0, min(0.5, d * 0.5), 700, SC - 210 + 25 / 560 * 420))),
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "NORMAL", "#141414", "#bfe8ffe6", 120, y=600)], sfx=[(0.3, "burbuja", -16)])


@v.plano(37, "y agua pesada: al lado cae una gota azul marino, más gorda, que pesa más")
def _(d):
    yb = SC - 210 + 25 / 560 * 420
    return P(COC, coc(PZ("gota_normal", 330, SC, 420, z=0.5), PZ("gota_pesada", 750, SC, 440, z=0.5, keys=cae(0.0, min(0.45, d * 0.4), 600, yb + 5)), ),
             cam(1.0, 1.05, (540, 1150), temblor=0), "corte", hud=[cap(0.2, d - 0.05, "PESADA", "#ffffff", "#1f2a8ae6", 120, y=600)], sfx=[(0.2, "golpe", -12)])


@v.plano(39, "con un hidrógeno que pesa el doble: dos átomos, hidrógeno a la izquierda y deuterio (protón + neutrón) a la derecha")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("atomo_h", 300, 1150, 440, z=0.5, keys=aparece(0.05, 0.35) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": -12}]),
                     OB("atomo_d", 790, 1150, 440, z=0.5, keys=aparece(0.4, 0.35) + [{"t": 0.75, "rot": 0}, {"t": d, "rot": 12}])],
             cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[rotulo(0.15, d - 0.05, "H", tam=90, color="#141414", capsula="#2ff3ffe6", x=300, y=1420), rotulo(0.5, d - 0.05, "×2", tam=110, color="#141414", capsula="#ffd23fe6", x=790, y=1420)],
             sfx=[(0.05, "pop", -18), (0.4, "pop", -16)])


@v.plano(46, "el deuterio: en la balanza, la gota pesada hace bajar su platillo")
def _(d):
    t = min(0.5, d * 0.4)
    return P(COC, coc(PZ("balanza_igual", 540, SC, 880, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.08, "op": 0}]),
                      PZ("balanza_inclina", 540, SC, 880, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.08, "op": 1}])),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "DEUTERIO", "#ffffff", "#1f2a8ae6", 120, y=600)], sfx=[(t, "golpe", -16)])


@v.plano(48, "en dos mil catorce, un equipo de la Universidad de Michigan: el campus en otoño y dos investigadores por el camino")
def _(d):
    S = SUELO["bg_campus_otono"]
    return P(CAMP, [BG("bg_campus_otono"), BANDA(), PZ("investigadora", 430, S, 430, z=0.5, keys=[{"t": 0, "x": 410}, {"t": d, "x": 460}]),
                    PZ("voluntario_5", 640, S + 10, 440, z=0.5, keys=[{"t": 0, "x": 620}, {"t": d, "x": 670}]),
                    OB("hoja_otono", 200, 600, 60, z=0.7, keys=[{"t": 0, "x": 150, "y": 700, "rot": 0}, {"t": d, "x": 420, "y": 1250, "rot": 260}]),
                    OB("hoja_otono", 900, 500, 50, z=0.7, keys=[{"t": 0, "x": 950, "y": 560, "rot": 0}, {"t": d, "x": 760, "y": 1200, "rot": -200}])],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 1990, 2014, max(0.6, d * 0.35), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=650),
                  contexto(0.5, d - 0.05, "MICHIGAN")], sfx=[(0.1, "pop", -18)])


@v.plano(59, "hizo una simulación: en la pantalla del laboratorio gira un disco de gas")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), BANDA(), PZ("pantalla_ordenador", 540, SL, 900, z=0.5),
                   OB("disco_proto", 540, 1050, 380, z=0.52, anim={"girar": 40}, keys=aparece(0.15, 0.4))],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "SIMULACIÓN", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.15, "senal", -18)])


@v.plano(62, "recreó el disco de gas y polvo: el disco enorme gira alrededor del Sol joven")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("disco_proto", 540, 1150, 1100, z=0.45, anim={"girar": 18}, keys=[{"t": 0, "escala": 0.85}, {"t": d, "escala": 1.0, "ease": "suave"}]),
                     brillo(540, 1150, 260, "#fff2b0", 0.6, 0.5, pulso=[0.1, 1.2])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "GAS Y POLVO", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "rumor", -16)])


@v.plano(69, "donde nacieron el Sol y los planetas: el disco de lado y los planetas que se forman y lo recorren")
def _(d):
    els = [BG("bg_via_lactea"), OB("disco_lado", 540, 1150, 1150, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}])]
    for i, (rx, col, r0) in enumerate(((300, "#c07040", 22), (420, "#4a8ad0", 26), (520, "#d0a060", 34))):
        els.append({"tipo": "esfera", "radio": r0, "textura": "rocosa", "color": col, "x": 540, "y": 1150, "z": 0.5,
                    "keys": aparece(0.2 + i * 0.25, 0.35) + [{"t": round(d * j / 12, 3), "x": 540 + rx * math.cos(math.radians(200 - 25 * j + i * 60)), "y": 1150 + rx * 0.22 * math.sin(math.radians(200 - 25 * j + i * 60)), "ease": "lineal"} for j in range(13)]})
    return P(NEGRO, els, cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "PLANETAS", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.2, "pop", -20), (0.45, "pop", -20), (0.7, "pop", -20)])


@v.plano(76, "y ese disco no podía fabricar tanta agua pesada: el disco produce gotas pesadas que llenan un medidor que se queda corto")
def _(d):
    t = max(0.6, d * 0.55)
    gotas = [OB("gota_pesada", 560, 1150, 70, z=0.55, keys=[{"t": 0, "op": 0}, {"t": 0.15 + i * 0.3, "op": 0, "x": 380, "y": 1150}, {"t": 0.16 + i * 0.3, "op": 1},
                                                              {"t": 0.4 + i * 0.3, "x": 760, "y": 1200 - i * 30, "op": 1, "ease": "entrada"}, {"t": 0.45 + i * 0.3, "op": 0}]) for i in range(3)]
    return P(NEGRO, [BG("bg_via_lactea"), OB("disco_proto", 260, 1150, 420, z=0.45, anim={"girar": 25}),
                     {"tipo": "barra", "x": 800, "y": 1150, "ancho": 130, "alto": 520, "vertical": True, "color": "#3a4ad8", "fondo": "#ffffff30", "z": 0.5,
                      "keys": [{"t": 0, "progreso": 0}, {"t": t, "progreso": 0.25, "ease": "salida"}]},
                     flecha([[690, 890], [910, 890]], 0.1, 0.4, ROJO, 6, punta=False, z=0.6)] + gotas,
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(t, d - 0.05, "NO LLEGA", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(t, "zap", -16)])


@v.plano(86, "como tienen hoy los océanos: la Tierra gira y sus océanos se marcan")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_azul", 540, 1150, 820, z=0.5, keys=[{"t": 0, "rot": 0, "escala": 0.95}, {"t": d, "rot": 12, "escala": 1.02}]),
                     senala(430, 1250, 0.2, d - 0.05, 130, CIAN)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.25, d - 0.05, "OCÉANOS", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.2, "ola", -18)])


@v.plano(90, "¿entonces de dónde salió?: la gota pesada gira sola en el espacio con interrogantes")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("gota_pesada", 540, 1150, 420, z=0.5, keys=flota(d, 18, 1150, 1.4) + [{"t": 0, "rot": -10}, {"t": d, "rot": 10}]),
                     brillo(540, 1150, 260, "#5a6ad8", 0.5, 0.4, pulso=[0.15, 0.8])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¿DE DÓNDE?", "#ffffff", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "senal", -18)])


@v.plano(94, "de antes: el Sol se encoge y se apaga (todavía no existía)")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), *solp(540, 1150, 620, z=0.45, glow=False, keys=[{"t": 0, "escala": 1.0, "op": 1}, {"t": d * 0.8, "escala": 0.05, "op": 0, "ease": "entrada"}]),
                     brillo(540, 1150, 500, "#ffcf6a", 0.5, 0.44, keys=[{"t": 0, "op": 1}, {"t": d * 0.8, "op": 0}])],
             cam(1.0, 1.08, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "ANTES", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.05, "zap", -16)])


def nube(*els, rayos=0, d=1.0, sem=1):
    r = random.Random(sem)
    out = [BG("bg_nube_helada")]
    for i in range(rayos):   # rayos cósmicos que cruzan
        y0 = r.uniform(500, 1500)
        t = r.uniform(-0.3, 0.3)
        ks = []
        while t < d:
            ks += [{"t": round(max(t, 0), 3), "x": -300, "y": y0, "op": 1}, {"t": round(t + 0.5, 3), "x": 1400, "y": y0 - 400, "ease": "lineal"}]
            t += r.uniform(0.6, 1.2)
        out.append(OB("particula", -300, y0, 420, z=0.6, keys=[{"t": 0, "rot": -20}] + ks))
    return out + list(els) + [polvo("#cfefff", 30, sem=sem)]


@v.plano(96, "de la nube helada donde se formó el Sol: en la nube oscura se enciende una estrella joven")
def _(d):
    return P(NUBE, nube(brillo(540, 1050, 420, "#cfefff", 0.6, 0.3, keys=[{"t": 0, "op": 0}, {"t": d * 0.6, "op": 1}]),
                        *solp(540, 1050, 300, z=0.4, glow=False, keys=[{"t": 0, "escala": 0.05}, {"t": d * 0.7, "escala": 1.0, "ease": "salida"}]), d=d),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "NUBE HELADA", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.2, "brillo", -16)])


@v.plano(105, "donde el frío extremo: copos de hielo enormes giran en la nube")
def _(d):
    return P(NUBE, nube(OB("copo_nieve", 540, 1100, 520, z=0.5, anim={"girar": 30}, keys=aparece(0.0, 0.35)),
                        OB("copo_nieve", 230, 1350, 200, z=0.45, anim={"girar": -40}), OB("copo_nieve", 850, 850, 180, z=0.45, anim={"girar": 50}), d=d, sem=2),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "FRÍO EXTREMO", "#141414", "#bfe8ffe6", 110, y=600)], sfx=[(0.05, "brillo", -18)])


@v.plano(109, "y los rayos cósmicos: rayos de luz cruzan la nube a toda velocidad")
def _(d):
    return P(NUBE, nube(d=d, rayos=7, sem=3), cam(1.0, 1.05, (540, 1100), temblor=2), "corte",
             hud=[cap(0.08, d - 0.05, "RAYOS CÓSMICOS", "#141414", "#ff3df2e6", 100, y=600)], sfx=[(0.05, "zap", -16), (0.4, "zap", -20)])


@v.plano(113, "sí la fabrican: un rayo golpea un grano de hielo y en él aparece una gota pesada")
def _(d):
    t = min(0.5, d * 0.35)
    return P(NUBE, nube(OB("grano_hielo", 540, 1150, 520, z=0.5, keys=late(t, 1, 0.08) + [{"t": 0, "rot": 0}, {"t": d, "rot": 20}]),
                        flecha([[-50, 700], [400, 1000]], 0.0, t, MAG, 10, z=0.55),
                        OB("gota_pesada", 700, 950, 200, z=0.6, keys=aparece(t + 0.1, 0.4)), d=d, sem=4),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "AGUA PESADA", "#ffffff", "#1f2a8ae6", 110, y=600)], sfx=[(t, "zap", -14), (t + 0.1, "ding", -18)])


@v.plano(116, "según sus cálculos: la pantalla del laboratorio con las cuentas")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), BANDA(), PZ("pantalla_ordenador", 540, SL, 900, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}])],
             cam(1.0, 1.08, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "CÁLCULOS", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "tic", -18)])


@v.plano(119, "entre el treinta y el cincuenta por ciento: el océano de la Tierra se rellena del 30 al 50 por ciento")
def _(d):
    t = max(0.6, d * 0.5)
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_azul", 330, 1150, 400, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 8}]),
                     {"tipo": "barra", "x": 800, "y": 1150, "ancho": 130, "alto": 520, "vertical": True, "color": "#ff3df2", "fondo": "#ffffff30", "z": 0.5,
                      "keys": [{"t": 0, "progreso": 0}, {"t": 0.3, "progreso": 0.3, "ease": "salida"}, {"t": t, "progreso": 0.5, "ease": "suave"}]}],
             cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[cap(0.15, d - 0.05, "30–50 %", "#ffffff", "#ff3df2e6", 140, y=600)], sfx=[(0.15, "subida", -18)])


@v.plano(127, "del agua de los océanos viene de ahí: una flecha une la nube helada con la Tierra")
def _(d):
    return P(NUBE, [BG("bg_nube_helada"), OB("tierra_azul", 760, 1300, 360, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 10}]),
                    brillo(260, 800, 220, "#cfefff", 0.7, 0.4, pulso=[0.2, 0.6]), OB("grano_hielo", 260, 800, 200, z=0.5),
                    flecha([[330, 880], [520, 1080], [640, 1200]], 0.15, max(0.5, d * 0.55), CIAN, 12, z=0.55)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "VIENE DE AHÍ", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.2, "whoosh", -16)])


@v.plano(135, "así que puede que ese trago: un chico bebe un vaso de agua en la cocina")
def _(d):
    return P(COC, coc(PZ("bebe_vaso", 520, SC, 1000, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}])),
             cam(1.0, 1.06, (560, 1000)), "corte", hud=[cap(0.05, d - 0.05, "ESE TRAGO", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.2, "burbuja", -18), (0.6, "burbuja", -20)])


@v.plano(141, "ya existiera antes que el Sol: el vaso delante y el Sol que nace detrás, después")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), brillo(780, 1350, 420, "#ffcf6a", 0.5, 0.39, keys=[{"t": 0, "op": 0}, {"t": d * 0.6, "op": 1}]),
                     *solp(780, 1350, 480, z=0.4, glow=False, keys=[{"t": 0, "escala": 0.1}, {"t": d * 0.8, "escala": 1.0, "ease": "salida"}]),
                     OB("vaso_frente", 330, 1150, 420, z=0.5, keys=aparece(0.0, 0.3)),
                     flecha([[470, 1150], [600, 1250]], 0.2, 0.6, ORO, 10, z=0.55)],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.3, d - 0.05, "ANTES QUE EL SOL", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.2, "ding", -18)])


@v.plano(147, "¿te lo imaginabas? (bucle): el chorro vuelve a llenar el vaso enorme, como al principio")
def _(d):
    return P(COC, coc(*llenando(d, 540, 1180, 640, keys=[{"t": 0, "escala": 0.92}, {"t": d, "escala": 1.0, "ease": "suave"}])),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "¿LO SABÍAS?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "agua", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(45, "micro: el doble")(micro(NEGRO, lambda d: [BG("bg_via_lactea"), OB("atomo_d", 540, 1150, 700, z=0.5, keys=late(0.0, 1, 0.08))], "×2", sfx="golpe", foco=(540, 1150)))

golpes(v, n=6, deja=1.0, maximo=0.7)
partir(v, n=3)
v.construir("2026-12-05-tarde-01-agua-mas-vieja-que-el-sol", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1351, "db": -13},
            claves=["agua", "nueva", "antigua", "Sol", "vaso", "cuatro", "mil", "seiscientos", "millones", "normal", "pesada", "hidrógeno",
                    "doble", "deuterio", "catorce", "Michigan", "simulación", "disco", "gas", "polvo", "planetas", "océanos", "antes", "nube",
                    "helada", "frío", "rayos", "cósmicos", "treinta", "cincuenta", "ciento", "trago", "imaginabas"],
            ep_extra={"sfx_bajo_voz": True})
