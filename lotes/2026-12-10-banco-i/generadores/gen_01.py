"""01 · Hay más estrellas que granos de arena (probablemente) — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-i.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210i as C  # noqa: E402
from comun_1210i import *  # noqa: E402,F401,F403
import ilus_1210i  # noqa: E402

SVG = ilus_1210i.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
DIA = ["#5aa0d8", "#f0d8a8"]
NOCHE = ["#03040e", "#1a2a50"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


def chorro(x, y, alto, d, keys=None, z=0.5, fps=12):
    """El chorro de arena que cae: dos fotogramas alternados en seco (flip corregido) y las `keys` comunes."""
    w = alto * 300 / 1100
    return flip(["chorro_arena_a", "chorro_arena_b"], d, fps, base=lambda n: OB(n, x, y, w, z=z, keys=list(keys or [])))


def granos(x, y, t0, n=10, sem=1, z=0.62, col="#f3dca6"):
    """Granos que saltan del montón (puntos de arena que suben y caen)."""
    import random
    r = random.Random(sem)
    out = []
    for i in range(n):
        ti = t0 + r.uniform(0, 0.9)
        dx, h = r.uniform(-260, 260), r.uniform(80, 220)
        out.append({"tipo": "forma", "forma": "circulo", "radio": r.uniform(5, 9), "relleno": col, "x": x, "y": y, "z": z,
                    "keys": [{"t": 0, "op": 0}, {"t": ti, "op": 1, "x": x, "y": y}, {"t": ti + 0.25, "x": x + dx * 0.5, "y": y - h, "ease": "salida"},
                             {"t": ti + 0.55, "x": x + dx, "y": y + 30, "op": 0.0, "ease": "entrada"}]})
    return out


def chispas(n, t0, sem=2, area=(80, 420, 1000, 1500), z=0.6, col="#ffffff", r=(4, 9), cada=0.05):
    """Estrellas que se encienden una tras otra."""
    import random
    rr = random.Random(sem)
    out = []
    for i in range(n):
        x, y, ti = rr.uniform(area[0], area[2]), rr.uniform(area[1], area[3]), t0 + i * cada
        out.append({"tipo": "forma", "forma": "circulo", "radio": rr.uniform(*r), "relleno": col, "x": x, "y": y, "z": z,
                    "keys": [{"t": 0, "op": 0, "escala": 0}, {"t": ti, "op": 0, "escala": 0}, {"t": ti + 0.12, "op": 1, "escala": 1.4, "ease": "salida"},
                             {"t": ti + 0.3, "escala": 1.0}]})
        out.append(brillo(x, y, 30, col, 0.5, z - 0.01, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 0}, {"t": ti + 0.15, "op": 1}]))
    return out


@v.plano(0, "gancho: un chorro enorme de arena cae sobre el montón, los granos saltan y el contador corre")
def _(d):
    s = C.SUELO["bg_playa_verano"]
    return P(DIA, [BG("bg_playa_verano")] + chorro(560, 560, 1300, d, keys=[{"t": 0, "y": 420, "ey": 0.8}, {"t": 0.35, "y": 560, "ey": 1.0, "ease": "salida"}])
             + [OB("monton_arena", 560, s - 160, 1000, z=0.55, keys=arranque(560, s - 160, d, "abajo", 160, 0) + [{"t": 0, "ey": 0.7}, {"t": d, "ey": 1.15, "ease": "suave"}])]
             + granos(560, s - 300, 0.0, 14, 3),
             cam(1.12, 1.0, (560, 1150)), vineta=0.35,
             hud=[contador(0.05, d - 0.05, 0, 999999, d * 0.9, "", tam=110, color="#141414", capsula="#ffd23fe6", y=620)],
             sfx=[(0.0, "whoosh", -14), (0.05, "rumor", -16), (0.3, "golpe", -14)])


@v.plano(4, "hay más estrellas, probablemente: el montón de arena en la playa de noche y el cielo lleno de estrellas que se encienden")
def _(d):
    s = C.SUELO["bg_playa_noche"]
    return P(NOCHE, [BG("bg_playa_noche"), OB("monton_arena", 540, s - 130, 760, z=0.5, keys=[{"t": 0, "escala": 1.05}, {"t": d, "escala": 1.0}])]
             + chispas(18, 0.1, 4, (60, 380, 1020, 1100)),
             cam(1.0, 1.08, (540, 1000), (540, 900)), "corte",
             hud=[cap(0.3, d - 0.05, "PROBABLEMENTE", "#141414", "#2ff3ffe6", 100, y=560)], sfx=[(0.1, "brillo", -18), (0.6, "brillo", -20)])


@v.plano(8, "junta las playas de todo el planeta: la Tierra gira y sus costas se encienden en amarillo")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_azul", 540, 1080, 820, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": 0}, {"t": d, "rot": 25}]),
                     senala(420, 940, 0.3, d - 0.05, 90, ORO), senala(700, 1250, 0.45, d - 0.05, 80, ORO), senala(760, 880, 0.6, d - 0.05, 70, ORO)],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.05, d - 0.05, "TODAS LAS PLAYAS", "#141414", "#ffd23fe6", 96, y=560)],
             sfx=[(0.05, "whoosh", -16), (0.35, "ding", -20), (0.55, "ding", -22)])


@v.plano(15, "los cálculos más generosos dan unos cinco mil trillones de granos: el montón crece y el contador sube")
def _(d):
    s = C.SUELO["bg_playa_verano"]
    t = max(0.7, d * 0.6)
    return P(DIA, [BG("bg_playa_verano"), OB("monton_arena", 540, s - 200, 1000, z=0.5, keys=[{"t": 0, "escala": 0.6}, {"t": t, "escala": 1.15, "ease": "suave"}])]
             + chorro(540, 640, 1100, d, z=0.45) + granos(540, s - 380, 0.2, 10, 5),
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 5000, t, " TRILLONES", tam=110, color="#141414", capsula="#ffd23fe6", y=580),
                  rotulo(0.1, d - 0.05, "DE GRANOS", tam=60, color="#ffffff", capsula="#c0392be6", y=700)],
             sfx=[(0.1, "rumor", -16), (0.2, "subida", -20)])


@v.plano(26, "parece imposible ganar eso: un trofeo cae sobre la cima del montón de arena gigante")
def _(d):
    s = C.SUELO["bg_playa_verano"]
    return P(DIA, [BG("bg_playa_verano"), OB("monton_arena", 540, s - 230, 1250, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                   OB("trofeo", 540, 1010, 300, z=0.6, keys=cae(0.05, 0.6, 400, 1010)), brillo(540, 1000, 200, "#fff2a8", 0.5, 0.59, pulso=[0.15, 0.7])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "IMPOSIBLE", "#ffffff", "#ff3d3de6", 120, y=560)],
             sfx=[(0.35, "golpe", -14), (0.45, "ding", -18)])


@v.plano(30, "pero mira arriba: una mujer en la playa de noche levanta la vista y una flecha sube al cielo")
def _(d):
    s = C.SUELO["bg_playa_noche"]
    return P(NOCHE, [BG("bg_playa_noche"), PZ("mira_arriba", 420, s, 900, z=0.55, keys=[{"t": 0, "x": 400}, {"t": d, "x": 430, "ease": "suave"}]),
                     flecha([[560, 1000], [720, 700], [760, 520]], 0.15, max(0.5, d * 0.6), CIAN, 10, z=0.6)] + chispas(10, 0.3, 9, (500, 400, 1000, 800)),
             cam(1.0, 1.08, (540, 1100), (560, 950)), "corte", hud=[cap(0.15, d - 0.05, "MIRA ARRIBA", "#141414", "#2ff3ffe6", 110, y=560)],
             sfx=[(0.15, "whoosh", -18), (0.4, "brillo", -20)])


@v.plano(33, "nuestra galaxia, la Vía Láctea: una galaxia espiral enorme gira despacio")
def _(d):
    return P(NEGRO, [BG("bg_campo_profundo"), {**OB("galaxia", 540, 1100, 1100, z=0.5, keys=aparece(0.0, 0.4) + [{"t": 0.4, "ey": 0.9}]), "anim": {"girar": 12}},
                     senala(540, 1100, 0.4, d - 0.05, 90, ORO)],
             cam(1.0, 1.08, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "VÍA LÁCTEA", "#141414", "#ffd23fe6", 110, y=560)],
             sfx=[(0.05, "whoosh", -16), (0.3, "brillo", -18)])


@v.plano(38, "tiene más de cien mil millones de estrellas: la cámara entra en el brazo y las estrellas se encienden")
def _(d):
    return P(NEGRO, [BG("bg_campo_profundo"), {**OB("galaxia", 540, 1100, 1500, z=0.45), "anim": {"girar": 14}}] + chispas(24, 0.1, 6, (80, 700, 1000, 1500), cada=0.04),
             cam(1.05, 1.2, (600, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 100000, max(0.6, d * 0.5), " MILLONES", contar_prefijo="+", tam=90, color="#141414", capsula="#2ff3ffe6", y=560)],
             sfx=[(0.1, "subida", -20), (0.3, "brillo", -20)])


@v.plano(46, "y en el universo que podemos ver hay cientos de miles de millones de galaxias: la cámara se aleja y aparecen galaxias por todas partes")
def _(d):
    import random
    r = random.Random(14)
    els = [BG("bg_campo_profundo")]
    for i in range(12):
        x, y = r.uniform(120, 960), r.uniform(800, 1560)
        nm = r.choice(("galaxia", "galaxia_b", "galaxia_el_a", "galaxia_el_b"))
        ti = 0.1 + i * min(0.12, d / 20)
        els.append({**OB(nm, x, y, r.uniform(140, 260), z=0.4 + i * 0.01, keys=[{"t": 0, "op": 0, "escala": 0}, {"t": ti, "op": 0, "escala": 0},
                                                                                    {"t": ti + 0.3, "op": 1, "escala": 1.0, "ease": "elastico"}, {"t": d, "rot": r.uniform(-20, 20)}]), "anim": {"girar": 6}})
    return P(NEGRO, els, cam(1.25, 1.0, (540, 1180)), "corte",
             hud=[cap(0.15, d - 0.05, "GALAXIAS", "#141414", "#ffd23fe6", 110, y=560),
                  rotulo(0.5, d - 0.05, "CIENTOS DE MILES DE MILLONES", tam=56, color="#ffffff", capsula="#c0392be6", y=690)],
             sfx=[(0.1, "brillo", -20), (0.5, "pop", -20), (0.8, "pop", -20)])


@v.plano(61, "¿cuántas estrellas salen en total?: galaxias que se multiplican: una por otra")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), {**OB("galaxia", 300, 1100, 460, z=0.5, keys=aparece(0.0, 0.3)), "anim": {"girar": 20}},
                     {**OB("galaxia_b", 780, 1100, 460, z=0.5, keys=aparece(0.2, 0.3)), "anim": {"girar": -20}}],
             cam(1.0, 1.06, (540, 1100)), "corte",
             hud=[cap(0.1, d - 0.05, "¿EN TOTAL?", "#141414", "#ff3df2e6", 120, y=560), rotulo(0.3, d - 0.05, "×", tam=180, color="#ffffff", capsula=None, y=1100)],
             sfx=[(0.1, "pop", -18), (0.3, "pop", -18)])


@v.plano(66, "al menos diez mil trillones: estallido de estrellas y el contador enorme")
def _(d):
    return P(NEGRO, [BG("bg_campo_profundo"), {**OB("galaxia", 540, 1150, 1200, z=0.45, keys=[{"t": 0, "escala": 0.5}, {"t": max(0.6, d * 0.6), "escala": 1.0, "ease": "salida"}]), "anim": {"girar": 18}},
                     brillo(540, 1150, 600, "#fff2c8", 0.5, 0.44, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 1}])] + chispas(30, 0.05, 11, (40, 700, 1040, 1600), cada=0.03),
             cam(1.0, 1.08, (540, 1150), temblor=2), "corte",
             hud=[contador(0.05, d - 0.05, 0, 10000, max(0.6, d * 0.55), " TRILLONES", tam=110, color="#141414", capsula="#5dff8ae6", y=580),
                  rotulo(0.1, d - 0.05, "DE ESTRELLAS", tam=58, color="#ffffff", capsula="#c0392be6", y=700)],
             sfx=[(0.05, "subida", -18), (0.6, "impacto", -16)], energia=0.85)


@v.plano(71, "un uno seguido de veintidós ceros: los ceros aparecen uno a uno detrás del uno")
def _(d):
    els = [BG("bg_campo_profundo")]
    for i in range(23):
        fila, col = divmod(i, 8)
        x, y = 160 + col * 108, 920 + fila * 170
        ti = 0.05 + i * min(0.06, (d - 0.5) / 23)
        els.append({**rotulo(ti, d + 1, "1" if i == 0 else "0", tam=120, color=ORO if i == 0 else "#ffffff", capsula=None, x=x, y=y), "hud": False, "z": 0.6, "sin_pop": True})
    return P(NEGRO, els, cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "1 + 22 CEROS", "#141414", "#ffd23fe6", 110, y=600)],
             sfx=[(0.05, "tictac", -22, {"dur": 1.2})])


@v.plano(77, "y quizá cien veces más: la galaxia se multiplica en un mosaico enorme")
def _(d):
    import random
    r = random.Random(3)
    els = [BG("bg_campo_profundo")]
    for i in range(20):
        x, y = 140 + (i % 5) * 200, 820 + (i // 5) * 200
        ti = 0.05 + i * min(0.04, d / 30)
        els.append({**OB(r.choice(("galaxia", "galaxia_b")), x, y, 170, z=0.5, keys=[{"t": 0, "op": 0, "escala": 0}, {"t": ti, "op": 0, "escala": 0}, {"t": ti + 0.2, "op": 1, "escala": 1.0, "ease": "salida"}]), "anim": {"girar": 25}})
    return P(NEGRO, els, cam(1.0, 1.06, (540, 1120)), "corte", hud=[cap(0.1, d - 0.05, "×100", "#141414", "#5dff8ae6", 140, y=600)], sfx=[(0.05, "subida", -18)])


@v.plano(82, "así que lo más probable es que gane el cielo: el trofeo sube de la arena a las estrellas")
def _(d):
    s = C.SUELO["bg_playa_noche"]
    return P(NOCHE, [BG("bg_playa_noche"), OB("monton_arena", 540, s - 110, 640, z=0.5),
                     OB("trofeo", 540, 1000, 300, z=0.6, keys=[{"t": 0, "y": 1300, "escala": 0.8}, {"t": max(0.6, d * 0.5), "y": 760, "escala": 1.0, "ease": "anticipa"}, {"t": d, "y": 740}]),
                     brillo(540, 760, 220, "#fff2a8", 0.5, 0.59, keys=[{"t": 0, "op": 0}, {"t": max(0.6, d * 0.5), "op": 1}])] + chispas(16, 0.2, 21, (60, 400, 1020, 1000)),
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(0.15, d - 0.05, "GANA EL CIELO", "#141414", "#5dff8ae6", 110, y=560), rotulo(0.5, d - 0.05, "PROBABLEMENTE", tam=58, color="#ffffff", capsula="#c0392be6", y=680)],
             sfx=[(0.2, "subida", -18), (max(0.6, d * 0.5), "ding", -16)])


@v.plano(92, "¿entonces está decidido?: el trofeo duda en el aire, entre la arena y las estrellas")
def _(d):
    s = C.SUELO["bg_playa_noche"]
    return P(NOCHE, [BG("bg_playa_noche"), OB("monton_arena", 540, s - 110, 640, z=0.5),
                     OB("trofeo", 540, 900, 300, z=0.6, keys=[{"t": 0, "rot": -12}, {"t": d * 0.33, "rot": 12, "ease": "suave"}, {"t": d * 0.66, "rot": -12, "ease": "suave"}, {"t": d, "rot": 8, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "¿DECIDIDO?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "senal", -20)])


@v.plano(95, "no del todo: son cálculos aproximados: una investigadora y sus cálculos en pantalla, con una tilde que tiembla")
def _(d):
    s = C.SUELO["bg_oficina_gris"]
    return P(OSC, [BG("bg_oficina_gris"), PZ("pantalla_ordenador", 680, s - 260, 560, z=0.45, keys=aparece(0.05, 0.3)),
                   PZ("investigadora", 300, s, 900, z=0.55, keys=[{"t": 0, "x": 280}, {"t": d, "x": 310, "ease": "suave"}]),
                   rotulo(0.3, d - 0.05, "≈ ?", tam=150, color="#ff3df2", capsula=None, x=680, y=850)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "APROXIMADOS", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.2, "tic", -20), (0.4, "tic", -22)])


@v.plano(101, "y algunos equipos cuentan menos estrellas: las estrellas de la galaxia se apagan")
def _(d):
    return P(NEGRO, [BG("bg_campo_profundo"), {**OB("galaxia", 540, 1100, 1000, z=0.5, keys=[{"t": 0, "op": 1, "escala": 1.0}, {"t": d, "op": 0.45, "escala": 0.8, "ease": "suave"}]), "anim": {"girar": 10}}],
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[cap(0.15, d - 0.05, "MENOS ESTRELLAS", "#ffffff", "#ff3d3de6", 100, y=560)], sfx=[(0.1, "rumor", -18)], energia=0.4)


@v.plano(107, "y si sumas los desiertos, la arena podría ganar: dunas enormes, el chorro de arena cae sin parar y el trofeo cae sobre el montón")
def _(d):
    s = C.SUELO["bg_desierto"]
    tm = d * 0.42
    return P(DIA, [BG("bg_desierto")] + chorro(760, 700, 1300, d, z=0.4)
             + [OB("monton_arena", 620, s - 200, 1150, z=0.45, keys=[{"t": 0, "escala": 0.6}, {"t": d, "escala": 1.0, "ease": "suave"}]),
                OB("trofeo", 560, 1060, 260, z=0.6, keys=[{"t": 0, "op": 0}, {"t": tm, "op": 1}] + cae(tm, tm + 0.5, 420, 1060))] + granos(600, 1150, tm + 0.2, 10, 8),
             cam(1.0, 1.06, (560, 1150), (640, 1150)), "corte",
             hud=[cap(0.0, tm - 0.02, "DESIERTOS", "#141414", "#ffd23fe6", 110, y=560), cap(tm, d - 0.05, "¿GANA LA ARENA?", "#141414", "#ffd23fe6", 100, y=560)],
             sfx=[(0.05, "roce", -18), (0.2, "rumor", -18), (tm + 0.3, "golpe", -14)])


@v.plano(116, "¿y cuántas ves tú?: la cara de una mujer mirando las estrellas, sorprendida")
def _(d):
    return P(NOCHE, [BG("bg_playa_noche"), OB("cara_mira_estrellas", 540, 1200, 980, z=0.5, keys=[{"t": 0, "escala": 1.0, "y": 1250}, {"t": d, "escala": 1.05, "y": 1200, "ease": "suave"}])]
             + chispas(10, 0.1, 31, (60, 400, 1020, 800)),
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "¿Y TÚ?", "#141414", "#ff3df2e6", 130, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(120, "de noche, a simple vista, solo unos pocos miles: la mujer en la playa y el cielo con estrellas que cuentan")
def _(d):
    s = C.SUELO["bg_playa_noche"]
    return P(NOCHE, [BG("bg_playa_noche"), PZ("mira_arriba", 360, s, 860, z=0.55)] + chispas(26, 0.1, 41, (60, 380, 1020, 1000), cada=0.05),
             cam(1.0, 1.06, (540, 1000), (540, 900)), "corte",
             hud=[cap(0.2, d - 0.05, "UNOS POCOS MILES", "#141414", "#2ff3ffe6", 96, y=560)], sfx=[(0.2, "brillo", -20), (0.8, "brillo", -22)], energia=0.4)


@v.plano(129, "¿tú qué crees que gana? (bucle): el chorro de arena cae bajo el cielo estrellado")
def _(d):
    s = C.SUELO["bg_playa_noche"]
    return P(NOCHE, [BG("bg_playa_noche")] + chorro(560, 620, 1200, d) + [OB("monton_arena", 560, s - 160, 1000, z=0.55, keys=[{"t": 0, "ey": 0.9}, {"t": d, "ey": 1.1}])]
             + granos(560, s - 300, 0.0, 10, 13) + chispas(14, 0.1, 51, (60, 380, 1020, 900)),
             cam(1.0, 1.1, (560, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¿ARENA O ESTRELLAS?", "#141414", "#ffd23fe6", 90, y=560)],
             sfx=[(0.05, "rumor", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(21, "micro: un grano de arena bajo la lupa")(micro(DIA, lambda d: [BG("bg_playa_verano"), OB("grano_arena", 540, 1100, 620, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 8}]),
                                                                     OB("lupa", 600, 1150, 900, z=0.6)], "1 GRANO", sfx="tic", foco=(540, 1100)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-i-01-estrellas-arena", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1210, "db": -13},
            claves=["arena", "estrellas", "probablemente", "playas", "planeta", "cinco", "trillones", "granos", "imposible", "arriba", "galaxia",
                    "Vía", "Láctea", "cien", "millones", "universo", "galaxias", "total", "diez", "veintidós", "ceros", "cielo", "decidido",
                    "aproximados", "menos", "desiertos", "ganar", "miles", "gana"],
            ep_extra={"sfx_bajo_voz": True})
