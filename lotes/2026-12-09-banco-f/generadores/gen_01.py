"""01 · El eclipse perfecto (el Sol, 400 veces más grande y 400 veces más lejos) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-f.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209f as C  # noqa: E402
from comun_1209f import *  # noqa: E402,F401,F403
import ilus_1209f  # noqa: E402

SVG = ilus_1209f.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
DIA = ["#2a78c8", "#d8eef8"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
K_DISCO = 660 / 900   # diámetro del disco / ancho del lienzo (sol_disco, luna_negra, corona)


def sol(x, y, ancho, d, z=0.4, keys=None):
    return [brillo(x, y, ancho * 0.55, "#ffb040", 0.45, z - 0.02, pulso=[0.08, 1.4]),
            OB("sol_disco", x, y, ancho, z=z, keys=list(keys or []) + [{"t": 0, "rot": 0}, {"t": d, "rot": 4}])]


def tapa(x, y, ancho, t0, t1, dx=0.0, dy=0.0, d=9, escala=1.0, corona=True, z=0.5):
    """La Luna oscura llega desde (x+dx, y+dy) en t0 y tapa el disco del Sol en t1; si `corona`, aparece la corona con un destello."""
    ks = [{"t": 0, "x": x + dx, "y": y + dy}, {"t": t0, "x": x + dx, "y": y + dy}, {"t": t1, "x": x, "y": y, "ease": "suave"}]
    els = [OB("luna_negra", x, y, ancho * escala, z=z, keys=ks)]
    if corona:
        els += [OB("corona", x, y, ancho * 1.02, z=z - 0.01, keys=[{"t": 0, "op": 0}, {"t": t1 - 0.05, "op": 0}, {"t": t1 + 0.25, "op": 1}, {"t": d, "rot": 6}]),
                brillo(x, y, ancho * 0.7, "#eaf2ff", 0.6, z - 0.02, keys=[{"t": 0, "op": 0}, {"t": t1 - 0.05, "op": 0}, {"t": t1 + 0.1, "op": 1}, {"t": t1 + 0.6, "op": 0.5}])]
    return els


@v.plano(0, "gancho: el Sol enorme y la Luna oscura que ya se le está poniendo delante; lo tapa justo y sale la corona")
def _(d):
    t1 = max(0.9, d * 0.65)
    return P(NEGRO, [BG("bg_via_lactea")] + sol(540, 1080, 1100, d, keys=arranque(540, 1080, d, "abajo", 160, 20))
             + tapa(540, 1080, 1100, 0.0, t1, dx=430, dy=-120, d=d),
             cam(1.1, 1.0, (540, 1080)), vineta=0.4, sfx=[(0.0, "whoosh", -14), (t1, "impacto", -12), (0.1, "rumor", -20)])


@v.plano(4, "el Sol, comparado con la Luna: el Sol llena la pantalla y la Luna es una canica a su lado")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea")] + sol(760, 1150, 1500, d, keys=[{"t": 0, "escala": 1.1}, {"t": d, "escala": 1.0, "ease": "suave"}])
             + [OB("luna_llena", 150, 1150, 60, z=0.6, keys=aparece(0.15, 0.3)), senala(150, 1150, 0.3, d - 0.05, 70, CIAN)],
             cam(1.0, 1.04, (450, 1150)), "corte", hud=[cap(0.08, d - 0.05, "×400 MÁS GRANDE", "#141414", "#ffd23fe6", 96, y=600)],
             sfx=[(0.1, "whoosh", -16), (0.35, "pop", -18)])


@v.plano(10, "por pura casualidad: dos líneas de mira desde la Tierra rozan los bordes de la Luna y del Sol a la vez")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_azul", 540, 1640, 220, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 10}]),
                     OB("luna_llena", 540, 1260, 90, z=0.5, keys=aparece(0.05, 0.3))] + sol(540, 640, 700, d)
             + [flecha([[520, 1560], [505, 1260], [325, 640]], 0.2, max(0.7, d * 0.7), CIAN, 6, punta=False, z=0.6),
                flecha([[560, 1560], [575, 1260], [755, 640]], 0.2, max(0.7, d * 0.7), CIAN, 6, punta=False, z=0.6)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "CASUALIDAD", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.2, "trazo", -18), (0.5, "brillo", -20)])


@v.plano(14, "también está unas cuatrocientas veces más lejos: una flecha larguísima de la Tierra al Sol, la Luna cerca")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_azul", 120, 1250, 170, z=0.5), OB("luna_llena", 250, 1250, 46, z=0.5)]
             + sol(1000, 1250, 360, d)
             + [flecha([[140, 1360], [250, 1360]], 0.05, 0.3, LIMA, 8, z=0.6), flecha([[140, 1420], [900, 1420]], 0.25, max(0.8, d * 0.65), ORO, 8, z=0.6)],
             cam(1.0, 1.03, (540, 1250)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 400, max(0.6, d * 0.55), "", contar_prefijo="×", tam=130, color="#141414", capsula="#ffd23fe6", y=560),
                  cap(0.5, d - 0.05, "MÁS LEJOS", "#ffffff", "#141428e6", 80, y=1180)],
             sfx=[(0.2, "whoosh", -16), (0.4, "subida", -20)])


@v.plano(21, "por eso, desde la Tierra: una persona con gafas de eclipse mira al cielo de día")
def _(d):
    s = C.SUELO["bg_cielo_naranja"]
    return P(DIA, [BG("bg_cielo_naranja"), OB("sol_disco", 760, 560, 260, z=0.3, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 6}]), brillo(760, 560, 200, "#fff2c0", 0.5, 0.29),
                   PZ("mira_eclipse", 420, s, 900, z=0.55, keys=[{"t": 0, "x": 380, "escala": 1.05}, {"t": d, "x": 430, "escala": 1.0, "ease": "suave"}])],
             cam(1.0, 1.05, (520, 1000)), "corte", hud=[cap(0.1, d - 0.05, "TIERRA", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.2, "whoosh", -18)])


@v.plano(26, "los dos parecen del mismo tamaño: el Sol y la Luna lado a lado en el cielo, iguales")
def _(d):
    s = C.SUELO["bg_paisaje_dia"]
    return P(DIA, [BG("bg_paisaje_dia"), OB("sol_disco", 360, 640, 300, z=0.3, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 6}]), brillo(360, 640, 200, "#fff2c0", 0.5, 0.29),
                   OB("luna_llena", 760, 640, 220 * 0.95, z=0.3, keys=[{"t": 0, "y": 700}, {"t": d, "y": 640, "ease": "suave"}]),
                   PZ("mira_eclipse", 560, s, 760, z=0.55, keys=[{"t": 0, "x": 520}, {"t": d, "x": 560, "ease": "suave"}]),
                   flecha([[300, 860], [420, 860]], 0.4, 0.8, ROJO, 8, punta=False, z=0.6), flecha([[700, 860], [820, 860]], 0.5, 0.9, ROJO, 8, punta=False, z=0.6)],
             cam(1.0, 1.05, (560, 1000)), "corte", hud=[cap(0.5, d - 0.05, "MISMO TAMAÑO", "#141414", "#5dff8ae6", 100, y=560)], sfx=[(0.5, "ding", -20)])


@v.plano(32, "¿y qué pasa cuando la Luna se pone delante?: la Luna oscura entra muy despacio sobre el borde del Sol")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea")] + sol(540, 1100, 1000, d)
             + tapa(540, 1100, 1000, 0.0, d * 2.4, dx=700, dy=-60, d=d, corona=False),
             cam(1.0, 1.06, (680, 1100)), "corte", hud=[cap(0.15, d - 0.05, "¿DELANTE?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.15, "subida", -18)])


@v.plano(41, "que lo tapa justo: la Luna encaja sobre el Sol y no sobra nada")
def _(d):
    t1 = min(0.55, d * 0.5)
    return P(NEGRO, [BG("bg_via_lactea")] + sol(540, 1100, 1000, d) + tapa(540, 1100, 1000, 0.0, t1, dx=260, dy=-20, d=d),
             cam(1.05, 1.12, (540, 1100)), "corte", hud=[cap(t1, d - 0.05, "JUSTO", "#141414", "#ffd23fe6", 140, y=560)], sfx=[(t1, "impacto", -14)])


@v.plano(45, "es un eclipse total: la corona se abre alrededor del disco negro")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("corona", 540, 1100, 1020, z=0.45, keys=[{"t": 0, "escala": 0.9, "rot": 0}, {"t": d, "escala": 1.05, "rot": 10, "ease": "suave"}]),
                     OB("luna_ceniza", 540, 1100, 1000, z=0.5), brillo(540, 1100, 700, "#dfe8ff", 0.3, 0.44, pulso=[0.15, 1.0])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "ECLIPSE TOTAL", "#ffffff", "#141428e6", 110, y=560)], sfx=[(0.1, "brillo", -16)])


@v.plano(49, "en pleno día se hace de noche: el campo soleado se oscurece, salen las estrellas y la persona mira el eclipse")
def _(d):
    s = C.SUELO["bg_paisaje_dia"]
    t = max(0.5, d * 0.45)
    return P(NEGRO, [BG("bg_paisaje_eclipse"), {**BG("bg_paisaje_dia", z=0.06), "keys": [{"t": 0, "op": 1}, {"t": t, "op": 0, "ease": "suave"}]},
                     OB("corona", 740, 860, 430, z=0.3, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}, {"t": d, "rot": 8}]),
                     OB("sol_disco", 740, 860, 422, z=0.31, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                     OB("luna_negra", 740, 860, 422, z=0.32, keys=[{"t": 0, "x": 800, "op": 0.6}, {"t": t, "x": 740, "op": 1}]),
                     PZ("mira_totalidad", 380, s, 780, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}])],
             cam(1.0, 1.05, (540, 950)), "corte", hud=[cap(0.12, d - 0.05, "DE NOCHE", "#ffffff", "#141428e6", 120, y=560)], sfx=[(0.1, "rumor", -18), (t, "senal", -20)])


@v.plano(56, "alrededor de la Luna brilla la corona del Sol: primer plano de la corona, que gira despacio")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("corona", 540, 1100, 1500, z=0.45, keys=[{"t": 0, "rot": 0, "escala": 1.0}, {"t": d, "rot": -8, "escala": 1.06}]),
                     OB("luna_ceniza", 540, 1100, 1470, z=0.5), brillo(540, 1100, 900, "#dfe8ff", 0.35, 0.44, pulso=[0.12, 1.1]),
                     flecha([[200, 520], [230, 610]], 0.4, 0.8, CIAN, 8, z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.4, d - 0.05, "CORONA", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.3, "brillo", -18)])


@v.plano(66, "que normalmente no vemos: el Sol deslumbra y tapa su propia corona")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("corona", 540, 1100, 1060, z=0.44, keys=[{"t": 0, "op": 0.7}, {"t": d * 0.6, "op": 0}])] + sol(540, 1100, 1040, d)
             + [brillo(540, 1100, 900, "#fff6d0", 0.8, 0.6, keys=[{"t": 0, "op": 0}, {"t": d * 0.6, "op": 1}])],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "NO SE VE", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(0.1, "zap", -20)])


@v.plano(70, "¿pasa en otros planetas?: los cuatro planetas rocosos llegan en fila")
def _(d):
    els = [BG("bg_via_lactea")]
    for i, (n, x, a) in enumerate((("mercurio", 150, 190), ("venus", 395, 270), ("tierra_azul", 665, 280), ("marte_globo", 925, 220))):
        ti = 0.05 + i * 0.12
        els.append(OB(n, x, 1150, a, z=0.5, keys=[{"t": 0, "y": 1500, "op": 0}, {"t": ti, "y": 1500, "op": 0}, {"t": ti + 0.35, "y": 1150, "op": 1, "ease": "rebote"}, {"t": d, "rot": 8}]))
    return P(NEGRO, els, cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "¿OTROS PLANETAS?", "#141414", "#ff3df2e6", 90, y=600)],
             sfx=[(0.1, "pop", -18), (0.22, "pop", -18), (0.34, "pop", -18), (0.46, "pop", -18)])


@v.plano(74, "en ninguno rocoso del sistema solar: tres planetas se tachan y la Tierra brilla")
def _(d):
    els = [BG("bg_via_lactea")]
    for n, x, a in (("mercurio", 150, 190), ("venus", 395, 270), ("tierra_azul", 665, 280), ("marte_globo", 925, 220)):
        els.append(OB(n, x, 1150, a, z=0.5, keys=[{"t": 0, "rot": 8}, {"t": d, "rot": 14}]))
    for i, x in enumerate((150, 395, 925)):
        els += tacha(x, 1150, 0.2 + i * 0.15, r=90)
    els.append(senala(665, 1150, 0.7, d - 0.05, 165, LIMA))
    return P(NEGRO, els, cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "NINGUNO", "#ffffff", "#ff3d3de6", 120, y=600)],
             sfx=[(0.2, "zap", -18), (0.35, "zap", -18), (0.5, "zap", -18), (0.7, "ding", -18)])


@v.plano(80, "Mercurio y Venus no tienen lunas: los dos planetas giran solos, con órbitas vacías")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"),
                     OB("mercurio", 330, 900, 300, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 20}]), onda(330, 900, 0.1, 260, CIAN, 1.2, 0.45, 6, 0.35),
                     OB("venus", 740, 1350, 420, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -12}]), onda(740, 1350, 0.3, 340, CIAN, 1.2, 0.45, 6, 0.35)],
             cam(1.0, 1.05, (540, 1120)), "corte", hud=[cap(0.3, d - 0.05, "SIN LUNAS", "#141414", "#2ff3ffe6", 120, y=520)], sfx=[(0.2, "senal", -20)])


@v.plano(86, "las dos de Marte: Marte con sus dos lunas diminutas dando vueltas")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("marte_globo", 540, 1150, 560, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 10}]),
                     OB("fobos", 900, 950, 110, z=0.55, keys=[{"t": 0, "x": 950, "y": 980}, {"t": d, "x": 160, "y": 1260, "ease": "lineal"}]),
                     OB("deimos", 200, 1420, 80, z=0.45, keys=[{"t": 0, "x": 200, "y": 1420}, {"t": d, "x": 620, "y": 1460, "ease": "lineal"}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "2 LUNAS", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.2, "whoosh", -18)])


@v.plano(91, "son demasiado pequeñas: una lunita pasa por delante del Sol y no tapa casi nada")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea")] + sol(540, 1100, 1000, d)
             + [OB("fobos", 540, 1100, 150, z=0.55, keys=[{"t": 0, "x": 120, "y": 980, "rot": 0}, {"t": d, "x": 900, "y": 1200, "rot": 90, "ease": "lineal"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "PEQUEÑAS", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.2, "pop", -18)])


@v.plano(94, "ni siquiera aquí encaja siempre: la Tierra y la Luna, que se va hacia atrás en su órbita")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_azul", 400, 1200, 460, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 12}]),
                     onda(400, 1200, 0.05, 480, CIAN, max(1.0, d), 0.4, 5, 0.45),
                     OB("luna_llena", 860, 900, 150, z=0.55, keys=[{"t": 0, "x": 820, "y": 1000, "escala": 1.0}, {"t": d, "x": 900, "y": 860, "escala": 0.85, "ease": "suave"}])],
             cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.2, d - 0.05, "NO SIEMPRE", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.2, "whoosh", -18)])


@v.plano(99, "cuando la Luna está más lejos: la Luna se aleja por su órbita y se ve más pequeña")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_azul", 260, 1350, 300, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 8}]),
                     OB("luna_llena", 640, 1050, 200, z=0.55, keys=[{"t": 0, "x": 520, "y": 1200, "escala": 1.0}, {"t": d, "x": 860, "y": 820, "escala": 0.7, "ease": "suave"}]),
                     flecha([[420, 1250], [800, 880]], 0.1, max(0.6, d * 0.7), CIAN, 8, disc=[18, 12], z=0.5)],
             cam(1.0, 1.04, (560, 1100)), "corte", hud=[cap(0.15, d - 0.05, "MÁS LEJOS", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(105, "queda un anillo de fuego: la Luna, algo más pequeña, deja un aro del Sol")
def _(d):
    t1 = min(0.5, d * 0.4)
    return P(NEGRO, [BG("bg_via_lactea")] + sol(540, 1100, 1000, d, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}])
             + tapa(540, 1100, 1000, 0.0, t1, dx=-300, dy=40, d=d, escala=0.9, corona=False)
             + [brillo(540, 1100, 520, "#ff8a20", 0.5, 0.6, keys=[{"t": 0, "op": 0}, {"t": t1, "op": 0}, {"t": t1 + 0.2, "op": 1}], pulso=[0.15, 0.8])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.05, d - 0.05, "ANILLO DE FUEGO", "#141414", "#ffd23fe6", 96, y=560)], sfx=[(t1, "brillo", -14)])


@v.plano(110, "y cada año se aleja casi cuatro centímetros: la Luna se separa de la Tierra junto a una regla")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_azul", 260, 1150, 380, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 10}]),
                     OB("luna_llena", 700, 1150, 140, z=0.55, keys=[{"t": 0, "x": 680}, {"t": d, "x": 860, "ease": "suave"}]),
                     OB("regla_en", 700, 1380, 600, z=0.5, keys=aparece(0.1, 0.3)),
                     flecha([[700, 1290], [880, 1290]], 0.2, max(0.6, d * 0.6), LIMA, 8, z=0.6)],
             cam(1.0, 1.04, (560, 1200)), "corte",
             hud=[cap(0.3, d - 0.05, "≈4 CM / AÑO", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.2, "trazo", -18)])


@v.plano(118, "dentro de unos seiscientos millones de años: la Tierra gira deprisa y los años corren")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_azul", 540, 1200, 700, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 120}]),
                     OB("luna_llena", 980, 800, 90, z=0.5, keys=[{"t": 0, "x": 900, "y": 850}, {"t": d, "x": 1010, "y": 760, "escala": 0.8, "ease": "suave"}])],
             cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 600, max(0.7, d * 0.6), "", tam=130, color="#141414", capsula="#ffd23fe6", y=520),
                  cap(0.3, d - 0.05, "MILLONES DE AÑOS", "#ffffff", "#141428e6", 76, y=680)],
             sfx=[(0.1, "subida", -18)])


@v.plano(125, "empezará a quedarse pequeña: la Luna, demasiado pequeña, pasa por delante del Sol y siempre sobra un aro")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea")] + sol(540, 1100, 1000, d)
             + [OB("luna_negra", 540, 1100, 760, z=0.5, keys=[{"t": 0, "x": 300, "escala": 1.0}, {"t": d, "x": 700, "escala": 0.94, "ease": "lineal"}])],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "SE QUEDA CORTA", "#ffffff", "#ff3d3de6", 100, y=560)], sfx=[(max(0.4, d * 0.5), "subida", -18)])


@v.plano(129, "hemos llegado justo a tiempo: la persona, bajo el eclipse, mira la corona en el cielo de noche")
def _(d):
    s = C.SUELO["bg_paisaje_eclipse"]
    return P(NEGRO, [BG("bg_paisaje_eclipse"), OB("corona", 700, 880, 540, z=0.3, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 10}]),
                     OB("luna_negra", 700, 880, 530, z=0.31), brillo(700, 880, 360, "#dfe8ff", 0.35, 0.29, pulso=[0.12, 1.0]),
                     PZ("mira_totalidad", 330, s, 820, z=0.55, keys=[{"t": 0, "x": 300}, {"t": d, "x": 340, "ease": "suave"}])],
             cam(1.0, 1.06, (500, 1000)), "corte", hud=[cap(0.2, d - 0.05, "JUSTO A TIEMPO", "#141414", "#5dff8ae6", 96, y=560)], sfx=[(0.2, "ding", -18)])


@v.plano(134, "¿lo sabías? (bucle): el Sol enorme y la Luna que vuelve a taparlo justo")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea")] + sol(540, 1080, 1100, d) + tapa(540, 1080, 1100, 0.0, max(0.5, d * 0.5), dx=330, dy=-90, d=d),
             cam(1.0, 1.1, (540, 1080)), "corte", sfx=[(0.1, "whoosh", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(62, "micro: la corona de cerca")(micro(NEGRO, lambda d: [BG("bg_via_lactea"), OB("corona", 300, 1000, 1600, z=0.45, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 4}]),
                                                             OB("luna_ceniza", 300, 1000, 1570, z=0.5)], sfx="brillo", foco=(700, 900)))
v.plano(116, "micro: 4 cm")(micro(NEGRO, lambda d: [BG("bg_via_lactea"), OB("regla_en", 540, 1100, 900, z=0.5),
                                                    flecha([[200, 980], [560, 980]], 0.0, 0.3, LIMA, 10, z=0.6)], "4 CM", cap_f="#5dff8ae6", sfx="tic"))

golpes(v, n=9, deja=1.0, maximo=0.7)
partir(v, n=4)
v.construir("2026-12-09-banco-f-01-eclipse-perfecto", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1210, "db": -13},
            claves=["Cuatrocientas", "grande", "Sol", "Luna", "casualidad", "lejos", "Tierra", "tamaño", "delante", "justo", "eclipse", "total",
                    "noche", "corona", "planetas", "ninguno", "Mercurio", "Venus", "Marte", "pequeñas", "siempre", "anillo", "fuego",
                    "centímetros", "seiscientos", "millones", "pequeña", "tiempo"],
            ep_extra={"sfx_bajo_voz": True})
