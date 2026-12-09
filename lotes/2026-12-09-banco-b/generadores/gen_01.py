"""01 · Las piedras que se mueven solas (Racetrack Playa, Valle de la Muerte) — método denso, estilo del vídeo largo.
Banco 2026-12-09-banco-b (Jorge con el agente). Estructura: misterio por pistas.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209b as C  # noqa: E402
from comun_1209b import *  # noqa: E402,F401,F403
import ilus_1209b  # noqa: E402

SVG = ilus_1209b.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
DIA = ["#2a78c8", "#bca886"]
NOCHE = ["#03061a", "#2a3448"]
ALBA = ["#2a2a6a", "#a8886c"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SURCO = "#7a6448"
SR = C.SUELO["bg_racetrack"]


def surco(p0, p1, t0, t1, prog0=0.0, g=26, z=0.3, color=SURCO):
    """Surco que se va dibujando detrás de la piedra (progreso lineal de prog0 a 1 entre t0 y t1)."""
    return {"tipo": "flecha", "puntos": [list(p0), list(p1)], "grosor": g, "color": color, "punta": False, "z": z,
            "keys": [{"t": 0, "progreso": prog0}, {"t": t0, "progreso": prog0, "ease": "lineal"}, {"t": t1, "progreso": 1}]}


def roca_desliza(n, x0, x1, y, ancho, d, z=0.5, t0=0.0, prog_desde=-260, rot=(0, 3)):
    """Piedra que resbala de x0 a x1 entre t0 y d dejando su surco desde fuera de la pantalla."""
    cola = ancho * 0.42
    ini = prog_desde
    largo = (x1 - cola) - ini
    p0 = max(0.0, ((x0 - cola) - ini) / largo)
    return [surco((ini, y + ancho * 0.18), (x1 - cola, y + ancho * 0.18), t0, d, p0, g=ancho * 0.22, z=z - 0.02),
            OB(n, x0, y, ancho, z=z, keys=[{"t": 0, "x": x0, "rot": rot[0]}, {"t": t0, "x": x0, "ease": "lineal"}, {"t": t0 + 0.3, "x": x0 + (x1 - x0) * 0.3 / max(0.3, d - t0), "ease": "lineal"}, {"t": d, "x": x1, "rot": rot[1]}])]


def playa(fondo="bg_racetrack", *els):
    return [BG(fondo)] + list(els) + [polvo("#fff4dc", 18, (0, 900, 1080, 1700), 4)]


@v.plano(0, "gancho: una piedra enorme resbala sola por el lago seco y deja su surco detrás")
def _(d):
    return P(DIA, playa("bg_racetrack", *roca_desliza("piedra_a", 380, 640, 1200, 780, d, 0.5, prog_desde=-300),
                        brillo(420, 1300, 300, "#fff4dc", 0.25, 0.45)),
             cam(1.05, 1.3, (460, 1200), (560, 1210)), vineta=0.4, sfx=[(0.0, "rumor", -18), (0.1, "roce", -16)])


@v.plano(5, "algunas pesan más de trescientos kilos: la piedra cae sobre una báscula y la aguja se dispara")
def _(d):
    t = min(0.45, d * 0.3)
    return P(DIA, playa("bg_racetrack", OB("bascula_sol", 540, 1350, 760, z=0.5),
                        OB("aguja_bascula", 540, 1350 - 300 * 0.76 + 400 * 0.76, 300 * 0.76, z=0.52, keys=[{"t": 0, "rot": -130}, {"t": t + 0.1, "rot": -130}, {"t": t + 0.6, "rot": 110, "ease": "rebote"}]),
                        OB("piedra_b", 540, 1124, 460, z=0.55, keys=cae(0.0, t + 0.2, 700, 1124))),
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(t, d - 0.05, 0, 300, max(0.5, d * 0.45), " KG", contar_prefijo="+", tam=120, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(t + 0.1, "golpe", -12)])


@v.plano(11, "en el Valle de la Muerte, en California: la playa entera con sus montañas, piedras pequeñas y surcos")
def _(d):
    rocas = []
    for x, y, a, n in ((250, 1150, 120, "piedra_c"), (700, 1080, 90, "piedra_a"), (860, 1300, 150, "piedra_b"), (420, 1450, 180, "piedra_a")):
        rocas += [surco((x - 300, y + 30), (x - 40, y + a * 0.15), 0, 0.01, 1.0, g=a * 0.2, z=0.3), OB(n, x, y, a, z=0.4)]
    return P(DIA, playa("bg_racetrack", *rocas), cam(1.0, 1.08, (540, 1100), (560, 1060)), "corte",
             hud=[contexto(0.15, d - 0.05, "VALLE DE LA MUERTE")], sfx=[(0.1, "rumor", -20)])


@v.plano(20, "sobre un lago seco: el suelo cuarteado de cerca")
def _(d):
    return P(DIA, playa("bg_racetrack", OB("piedra_c", 720, 1500, 300, z=0.5)), cam(1.5, 1.62, (520, 1500)), "corte",
             hud=[cap(0.1, d - 0.05, "LAGO SECO", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.05, "roce", -20)])


@v.plano(25, "tan plano como una mesa: una línea recta recorre el horizonte de la playa y aparece una mesa")
def _(d):
    return P(DIA, playa("bg_racetrack", flecha([[40, 1100], [1040, 1100]], 0.05, min(0.6, d * 0.5), CIAN, 8, punta=False, z=0.5),
                        PZ("mesa_cocina", 540, 1330, 360, z=0.55, keys=aparece(0.3, 0.4))),
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "PLANO", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(0.05, "trazo", -18)])


@v.plano(29, "detrás dejan surcos de cientos de metros: un surco larguísimo cruza la playa hasta la piedra")
def _(d):
    return P(DIA, playa("bg_racetrack", surco((-60, 1700), (700, 1120), 0.0, max(0.6, d * 0.7), 0.0, g=40, z=0.4),
                        OB("piedra_b", 760, 1090, 220, z=0.5, keys=late(0.6, 1, 0.08))),
             cam(1.0, 1.06, (480, 1350), (620, 1180)), "corte",
             hud=[cap(0.3, d - 0.05, "CIENTOS DE METROS", "#141414", "#ffd23fe6", 96, y=600)], sfx=[(0.05, "roce", -16)])


@v.plano(37, "pero nadie las había visto moverse: un ojo enorme mira la piedra quieta y se tacha")
def _(d):
    t = min(0.7, d * 0.45)
    return P(DIA, playa("bg_racetrack", OB("piedra_a", 540, 1330, 520, z=0.45), OB("ojo", 540, 900, 640, z=0.6, keys=aparece(0.05, 0.35))) + tacha(540, 900, t, 170),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "NADIE LO VIO", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(t, "zap", -16)])


@v.plano(43, "durante unos setenta años: el reloj de arena gira y cuenta los años")
def _(d):
    return P(["#2a1a10", "#120a06"], [BG("bg_estudio_1800"), PZ("reloj_arena_a", 540, C.SUELO["bg_estudio_1800"], 520, z=0.55, keys=[{"t": 0, "rot": 0}, {"t": min(0.5, d * 0.3), "rot": 180, "ease": "rebote"}]), polvo("#fff1c8", 20, None, 5)],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 70, max(0.6, d * 0.55), " AÑOS", miles=False, tam=120, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "brillo", -18)])


@v.plano(50, "se habló de huracanes: un huracán gira sobre la playa")
def _(d):
    return P(["#02030a", "#0a1030"], [BG("bg_estratosfera"), OB("huracan", 540, 1100, 900, z=0.35, keys=aparece(0.0, 0.4) + [{"t": 0, "rot": 0}, {"t": d, "rot": -160}])] + lineas_vel(600, 1250, 3, "#ffffffaa"),
             cam(1.0, 1.06, (540, 1050), temblor=2), "corte", hud=[cap(0.0, d - 0.03, "¿HURACÁN?", "#141414", "#ffffffe6", 110, y=560)], sfx=[(0.05, "rumor", -14)])


@v.plano(52, "de remolinos de polvo: un remolino cruza la playa")
def _(d):
    return P(DIA, playa("bg_racetrack", OB("remolino_polvo", 300, 1050, 330, z=0.45, keys=[{"t": 0, "x": 160, "rot": -4}, {"t": d, "x": 760, "rot": 4, "ease": "lineal"}]),
                        OB("piedra_a", 700, 1380, 300, z=0.5)),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "¿REMOLINOS?", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.05, "whoosh", -16)])


@v.plano(55, "y hasta de algas resbaladizas: una película verde brilla bajo la piedra")
def _(d):
    return P(DIA, playa("bg_racetrack", OB("mancha_algas", 540, 1420, 760, z=0.4, keys=aparece(0.05, 0.4)),
                        OB("piedra_b", 420, 1330, 300, z=0.5, keys=[{"t": 0, "x": 380, "rot": 0}, {"t": d, "x": 640, "rot": 8, "ease": "suave"}])),
             cam(1.0, 1.06, (540, 1350)), "corte", hud=[cap(0.2, d - 0.05, "¿ALGAS?", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "agua", -18)])


@v.plano(60, "¿quién las empuja?: la piedra sola en el centro y un anillo que la señala")
def _(d):
    return P(DIA, playa("bg_racetrack", OB("piedra_a", 540, 1250, 560, z=0.5, keys=late(0.3, 2, 0.06)), senala(540, 1250, 0.2, d - 0.05, 330, MAG)),
             cam(1.0, 1.12, (540, 1250)), "corte", hud=[cap(0.1, d - 0.05, "¿QUIÉN?", "#ffffff", "#ff3df2e6", 140, y=600)], sfx=[(0.1, "subida", -18)])


@v.plano(63, "en dos mil once: la hoja del calendario cae")
def _(d):
    return P(["#d8d8d8", "#8a8a8a"], [BG("bg_oficina_gris"), OB("calendario_hoja", 540, 1150, 420, z=0.55, keys=cae(0.0, min(0.5, d * 0.4), 800, 1150))],
             cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[contador(0.05, d - 0.05, 1990, 2011, max(0.5, d * 0.5), "", miles=False, tam=150, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.3, "golpe", -18)])


@v.plano(67, "unos científicos les pusieron GPS: un científico junto a la piedra; la cajita aparece encima")
def _(d):
    t = min(0.8, d * 0.45)
    return P(DIA, playa("bg_racetrack", PZ("cientifico_gps", 330, 1460, 760, z=0.5), PZ("cientifica_mira", 140, 1400, 600, z=0.45),
                        OB("piedra_a", 760, 1380, 440, z=0.5), OB("gps_caja", 760, 1230, 170, z=0.55, keys=aparece(t, 0.35)),
                        brillo(800, 1240, 60, LIMA, 0.7, 0.56, pulso=[0.3, 0.6])),
             cam(1.0, 1.05, (520, 1250)), "corte", hud=[cap(t, d - 0.05, "GPS", "#141414", "#5dff8ae6", 130, y=600)], sfx=[(t, "pop", -16), (t + 0.2, "senal", -20)])


@v.plano(73, "a quince piedras: quince piedras con su luz verde que se enciende una a una")
def _(d):
    els = [BG("bg_racetrack")]
    for i in range(15):
        f, c = divmod(i, 5)
        x, y = 150 + c * 195 + (60 if f == 1 else 0), 1050 + f * 170
        ti = 0.1 + i * min(0.06, (d * 0.5) / 15)
        els += [OB(["piedra_a", "piedra_b", "piedra_c"][i % 3], x, y, 130 + f * 25, z=0.45 + f * 0.01),
                brillo(x + 20, y - 30, 30, LIMA, 0.9, 0.5 + f * 0.01, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 0}, {"t": ti + 0.08, "op": 1}])]
    return P(DIA, els, cam(1.0, 1.04, (540, 1200)), "corte",
             hud=[contador(0.0, d - 0.03, 0, 15, max(0.5, d * 0.5), " PIEDRAS", miles=False, tam=110, color="#141414", capsula="#5dff8ae6", y=600)], sfx=[(0.1, "tic", -20)])


@v.plano(76, "y esperaron: el sol cruza el cielo y la científica sigue mirando")
def _(d):
    return P(DIA, playa("bg_racetrack", *sol(200, 500, 90, z=0.2), PZ("cientifica_mira", 360, 1450, 720, z=0.5), OB("piedra_c", 780, 1350, 300, z=0.45))
             + [{**brillo(200, 500, 300, "#fff4c8", 0.3, 0.19), "keys": [{"t": 0, "x": 200}, {"t": d, "x": 880}]}],
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[cap(0.0, d - 0.03, "ESPERAN…", "#141414", "#ffffffe6", 110, y=560)], sfx=[(0.1, "tictac", -22, {"dur": 0.8})])


@v.plano(77, "primera pista: un número uno entra de golpe")
def _(d):
    return P(DIA, playa("bg_racetrack", OB("piedra_a", 540, 1350, 340, z=0.45)), cam(1.1, 1.15, (540, 1150)), "corte",
             hud=[cap(0.0, d - 0.03, "PISTA 1", "#ffffff", "#c0392be6", 150, y=640)], sfx=[(0.02, "golpe", -14)])


@v.plano(79, "en invierno: un copo de nieve cae sobre la playa")
def _(d):
    return P(ALBA, playa("bg_racetrack_alba", OB("copo_nieve", 540, 1000, 300, z=0.5, keys=[{"t": 0, "y": 700, "rot": 0}, {"t": d, "y": 1150, "rot": 90, "ease": "suave"}]),
                         OB("termometro", 860, 1150, 150, z=0.5)),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[contexto(0.05, d - 0.05, "INVIERNO")], sfx=[(0.1, "brillo", -18)])


@v.plano(81, "el lago se llena: una lámina de agua cubre el suelo cuarteado")
def _(d):
    agua = {"tipo": "forma", "forma": "rect", "ancho": 1300, "alto": 1100, "relleno": ["#7ac4e8", "#3a86b8"], "x": 540, "z": 0.4, "op_relleno": 0.55,
            "keys": [{"t": 0, "y": 2500}, {"t": max(0.6, d * 0.8), "y": 1450, "ease": "salida"}]}
    return P(DIA, playa("bg_racetrack", agua, OB("piedra_b", 540, 1250, 360, z=0.5)), cam(1.0, 1.05, (540, 1200)), "corte",
             hud=[cap(0.3, d - 0.05, "SE LLENA", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "agua", -14)])


@v.plano(86, "unos centímetros de agua: una regla junto a la piedra marca la altura del agua")
def _(d):
    agua = {"tipo": "forma", "forma": "rect", "ancho": 1300, "alto": 700, "relleno": ["#7ac4e8", "#3a86b8"], "x": 540, "y": 1700, "z": 0.52, "op_relleno": 0.6}
    return P(DIA, playa("bg_racetrack", OB("piedra_a", 600, 1300, 560, z=0.45), OB("regla", 250, 1300, 220, z=0.55, keys=aparece(0.05, 0.3) + [{"t": 0, "rot": 90}]), agua,
                        flecha([[150, 1352], [460, 1352]], 0.3, 0.6, CIAN, 8, punta=False, z=0.6)),
             cam(1.25, 1.32, (400, 1320)), "corte", hud=[cap(0.1, d - 0.05, "HASTA 7 CM", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "agua", -18)])


@v.plano(90, "segunda pista")
def _(d):
    return P(NOCHE, playa("bg_racetrack_noche", OB("piedra_a", 540, 1350, 340, z=0.45)), cam(1.1, 1.15, (540, 1150)), "corte",
             hud=[cap(0.0, d - 0.03, "PISTA 2", "#ffffff", "#c0392be6", 150, y=640)], sfx=[(0.02, "golpe", -14)])


@v.plano(91, "de noche, el agua se congela: placas de hielo aparecen y se extienden alrededor de la piedra")
def _(d):
    els = [BG("bg_racetrack_noche")]
    for i, (x, y, a) in enumerate(((250, 1250, 460), (760, 1200, 520), (500, 1520, 640), (880, 1550, 420))):
        els.append(OB("placa_hielo" if i % 2 == 0 else "placa_hielo_b", x, y, a, z=0.4 + i * 0.01, keys=aparece(0.1 + i * 0.15, 0.45)))
    els += [OB("piedra_b", 560, 1330, 300, z=0.5), OB("copo_nieve", 860, 800, 160, z=0.3, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 60}]),
            brillo(560, 1330, 600, "#cfefff", 0.45, 0.45)]
    return P(NOCHE, els, cam(1.0, 1.05, (540, 1300)), "corte", hud=[cap(0.15, d - 0.05, "HIELO", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(0.1, "brillo", -16)])


@v.plano(97, "en una capa de hielo finísima: corte del suelo con la lámina de hielo señalada")
def _(d):
    return P(NOCHE, [BG("bg_racetrack_noche"), OB("corte_hielo", 540, 1250, 1000, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                     senala(260, 1262, 0.25, d - 0.05, 120, CIAN)],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.1, d - 0.05, "3–5 MM", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(0.25, "ding", -18)])


@v.plano(103, "tercera pista")
def _(d):
    return P(ALBA, playa("bg_racetrack_alba", OB("piedra_a", 540, 1350, 340, z=0.45)), cam(1.1, 1.15, (540, 1150)), "corte",
             hud=[cap(0.0, d - 0.03, "PISTA 3", "#ffffff", "#c0392be6", 150, y=640)], sfx=[(0.02, "golpe", -14)])


@v.plano(104, "por la mañana sale el sol: el sol sube detrás de las montañas y el hielo brilla")
def _(d):
    s = sol(300, 900, 110, z=0.12)
    for e in s:
        e["keys"] = [{"t": 0, "y": 900}, {"t": d, "y": 640, "ease": "suave"}]
    return P(ALBA, [BG("bg_racetrack_alba", z=0.05)] + s + [OB("placa_hielo", 400, 1300, 640, z=0.4), OB("placa_hielo_b", 820, 1500, 500, z=0.41),
                                                       OB("piedra_c", 700, 1250, 260, z=0.5), brillo(400, 1300, 200, "#fff4c8", 0.5, 0.45, pulso=[0.2, 0.8])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "SOL", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.1, "brillo", -16)])


@v.plano(110, "y ese hielo se rompe en placas enormes: las placas se separan con grietas blancas")
def _(d):
    t = min(0.5, d * 0.3)
    els = [BG("bg_racetrack_alba")]
    for i, (x, y, dx, dy, a) in enumerate(((330, 1200, -80, -40, 560), (790, 1180, 90, -30, 520), (360, 1560, -70, 60, 600), (800, 1580, 80, 70, 540))):
        els.append(OB("placa_hielo" if i % 2 else "placa_hielo_b", x, y, a, z=0.4 + i * 0.01, keys=[{"t": 0, "x": x + dx * -0.3, "y": y}, {"t": t, "x": x + dx * -0.3, "y": y},
                                                                                                    {"t": d, "x": x + dx, "y": y + dy, "ease": "salida"}]))
    els += [flecha([[540, 1000], [520, 1250], [560, 1450], [540, 1750]], t - 0.15, t + 0.1, "#ffffff", 8, punta=False, z=0.5),
            flecha([[80, 1390], [400, 1380], [700, 1400], [1000, 1380]], t - 0.1, t + 0.15, "#ffffff", 8, punta=False, z=0.5)]
    return P(ALBA, els, cam(1.0, 1.06, (540, 1380), temblor=2), "corte", hud=[cap(t, d - 0.05, "PLACAS ENORMES", "#141414", "#ffffffe6", 100, y=600)],
             sfx=[(t - 0.1, "golpe", -14), (t, "zap", -20)])


@v.plano(118, "y una brisa suave: rachas de viento cruzan las placas")
def _(d):
    return P(ALBA, [BG("bg_racetrack_alba"), OB("placa_hielo", 540, 1350, 720, z=0.4, keys=[{"t": 0, "x": 500}, {"t": d, "x": 560, "ease": "lineal"}])]
             + lineas_vel(800, 900, 2, "#ffffffcc") + lineas_vel(500, 1150, 4, "#ffffffcc") + lineas_vel(900, 1600, 6, "#ffffffcc"),
             cam(1.0, 1.04, (540, 1250)), "corte", hud=[cap(0.05, d - 0.05, "BRISA", "#141414", "#ffffffe6", 130, y=560)], sfx=[(0.05, "whoosh", -16)])


@v.plano(122, "las empuja contra las piedras: la placa de hielo choca con la piedra y la arrastra; aparece el surco")
def _(d):
    t = min(0.5, d * 0.3)
    return P(ALBA, [BG("bg_racetrack_alba"),
                    surco((520, 1440), (930, 1440), t, d, 0.0, g=60, z=0.38),
                    OB("placa_hielo", 280, 1380, 640, z=0.4, keys=[{"t": 0, "x": 120}, {"t": t, "x": 260, "ease": "lineal"}, {"t": d, "x": 520, "ease": "lineal"}]),
                    OB("piedra_a", 640, 1360, 330, z=0.5, keys=[{"t": 0, "x": 640, "rot": 0}, {"t": t, "x": 640}, {"t": d, "x": 900, "rot": 4, "ease": "lineal"}]),
                    flecha([[180, 1150], [420, 1150]], 0.0, 0.4, ORO, 12, z=0.6)],
             cam(1.0, 1.06, (540, 1350), (640, 1350)), "corte", hud=[cap(t, d - 0.05, "¡EMPUJA!", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(t, "golpe", -12), (t + 0.1, "roce", -16)])


@v.plano(127, "en diciembre de dos mil trece: el calendario marca la fecha")
def _(d):
    return P(DIA, playa("bg_racetrack", OB("calendario_hoja", 540, 1150, 420, z=0.55, keys=aparece(0.05, 0.35) + late(0.6, 1, 0.08))),
             cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[contador(0.05, d - 0.05, 2011, 2013, max(0.4, d * 0.4), "", miles=False, tam=150, color="#141414", capsula="#ffd23fe6", y=560),
                  contexto(0.2, d - 0.05, "DICIEMBRE")], sfx=[(0.1, "pop", -18)])


@v.plano(133, "por fin, las vieron moverse: la científica sorprendida y, detrás, la piedra que resbala")
def _(d):
    return P(DIA, playa("bg_racetrack", *roca_desliza("piedra_b", 500, 900, 1050, 300, d, 0.4, prog_desde=0),
                        OB("cara_cient_sorpresa", 330, 1350, 700, z=0.55, keys=aparece(0.0, 0.3))),
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.2, d - 0.05, "¡SE MUEVEN!", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.05, "ding", -16)])


@v.plano(138, "¿lo sabías? (bucle): la piedra enorme sigue resbalando con su surco, como al principio")
def _(d):
    return P(DIA, playa("bg_racetrack", *roca_desliza("piedra_a", 250, 380, 1200, 780, d, 0.5, prog_desde=-300),
                        brillo(420, 1300, 300, "#fff4dc", 0.25, 0.45)),
             cam(1.3, 1.15, (500, 1230), (420, 1220)), "corte", hud=[cap(0.1, d - 0.05, "¿LO SABÍAS?", "#ffffff", "#ff3df2e6", 110, y=560)], sfx=[(0.1, "roce", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(9, "micro: trescientos kilos")(micro(DIA, lambda d: playa("bg_racetrack", OB("piedra_b", 540, 1250, 640, z=0.5, keys=late(0.0, 1, 0.08))), "300 KG", sfx="golpe", foco=(540, 1250)))
v.plano(71, "micro: la luz del GPS parpadea")(micro(DIA, lambda d: playa("bg_racetrack", OB("gps_caja", 540, 1200, 420, z=0.55), brillo(640, 1235, 120, LIMA, 0.9, 0.56, pulso=[0.4, 0.3])), None, sfx="senal", foco=(560, 1200)))
# v.plano(101, "micro: el hielo finísimo de cerca")(micro(NOCHE, lambda d: [BG("bg_racetrack_noche"), OB("placa_hielo", 540, 1300, 900, z=0.5), brillo(540, 1250, 200, "#ffffff", 0.5, 0.55, pulso=[0.3, 0.4])], None, sfx="brillo", foco=(540, 1300)))

golpes(v, n=3, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-b-01-piedras-que-se-mueven", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1291, "db": -13},
            claves=["piedras", "solas", "trescientos", "kilos", "Valle", "Muerte", "California", "lago", "seco", "mesa", "surcos", "metros", "nadie",
                    "setenta", "huracanes", "remolinos", "algas", "empuja?", "once,", "GPS", "quince", "Primera", "agua", "Segunda", "congela", "hielo",
                    "finísima", "Tercera", "sol", "placas", "brisa", "empuja", "diciembre", "trece,", "moverse"],
            ep_extra={"sfx_bajo_voz": True})
