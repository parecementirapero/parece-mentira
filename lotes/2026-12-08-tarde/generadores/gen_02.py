"""02 · Este animal sobrevivió al ESPACIO sin traje (ositos de agua) — método denso, estilo del vídeo largo. Lote 2026-12-08-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]   (sin voz: tiempos provisionales)"""
import math, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1208t as C  # noqa: E402
from comun_1208t import *  # noqa: E402,F401,F403
import ilus_1208t  # noqa: E402

SVG = ilus_1208t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
C.SVG_DIR = os.path.join(sys.argv[1], "svg")   # biblioteca del motor + arte del lote (para medir piezas con PZ)
NEGRO = ["#02030a", "#0a1030"]
AGUA = ["#04201e", "#021010"]
CLARO = ["#1a1c2a", "#06060e"]
CIAN, MAG, LIMA, ORO, ROJO, UV = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d", "#b46aff"


def funde(t, dur=0.35):
    return ([{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + dur, "op": 0}], [{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + dur, "op": 1}])


def osito(x, y, ancho, d, keys=None, fps=6.0, z=0.5, extra=None):
    """El osito de agua andando: alterna los dos pasos (patas) y se mueve con `keys`."""
    k = keys or []
    return flip(["tardigrado_a", "tardigrado_b"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(k) + list(extra or [])))


def burbujas(sem=1):
    return {"tipo": "particulas", "clase": "burbujas", "color": "#bff8ff", "area": [0, 500, 1080, 1700], "n": 26, "tam": [3, 9], "vel": [0, -40], "z": 0.8, "semilla": sem}


def bolitas(xs, y, ancho, t_off=None, d=9, z=0.5):
    """Fila de ositos secos (bolitas) en la bandeja; `t_off` = {i: t} los que se apagan en t."""
    out = []
    for i, x in enumerate(xs):
        ks = [{"t": 0, "rot": (i * 37) % 30 - 15}]
        if t_off and i in t_off:
            ks += [{"t": t_off[i], "op": 1}, {"t": t_off[i] + 0.25, "op": 0.18}]
        out.append(OB("tardigrado_tun", x, y, ancho, z=z + i * 0.002, keys=ks))
    return out


@v.plano(0, "gancho: el osito de agua enorme flota en el espacio moviendo las patas, con la Tierra detrás")
def _(d):
    return P(NEGRO, [BG("bg_estratosfera"), brillo(540, 1080, 560, "#7ac8ff", 0.25, 0.3)]
             + osito(540, 1080, 1000, d, keys=arranque(540, 1080, d, "derecha", 320, 40) + [{"t": 0, "rot": -12}, {"t": d, "rot": 8, "ease": "suave"}], fps=7)
             + [estrellas(60, 4)],
             cam(1.12, 1.0, (540, 1080)), vineta=0.35, sfx=[(0.0, "whoosh", -14), (0.3, "brillo", -20)])


@v.plano(3, "sin traje: el astronauta con su traje y una cruz roja encima")
def _(d):
    return P(NEGRO, [BG("bg_estratosfera"), OB("astronauta", 540, 1120, 420, z=0.5, keys=aparece(0.0, 0.3) + flota(d, 10, 1120, 1.2))] + tacha(540, 1120, min(0.4, d * 0.4), 200),
             cam(1.0, 1.05, (540, 1120)), "corte", hud=[cap(0.02, d - 0.02, "SIN TRAJE", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.35, "zap", -16)])


@v.plano(5, "es un osito de agua: a través de una lupa, el bichito camina dentro de una gota")
def _(d):
    return P(AGUA, [BG("bg_esp_petroleo"), OB("gota", 540, 1150, 620, z=0.3, keys=[{"t": 0, "op": 0.35}]), burbujas(2)]
             + osito(540, 1120, 520, d, keys=[{"t": 0, "x": 640}, {"t": d, "x": 440, "ease": "lineal"}])
             + [OB("lupa", 590, 1180, 900, z=0.7, keys=aparece(0.0, 0.35))],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "OSITO DE AGUA", "#141414", "#2ff3ffe6", 100, y=560)], sfx=[(0.05, "agua", -18)])


@v.plano(10, "un tardígrado: el osito de cerca, girando hacia la cámara, con su nombre")
def _(d):
    return P(AGUA, [BG("bg_esp_petroleo"), burbujas(3)] + osito(540, 1150, 900, d, keys=[{"t": 0, "escala": 0.9, "rot": 6}, {"t": d, "escala": 1.0, "rot": -4, "ease": "suave"}]),
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[amarillo(0.02, d - 0.02, "TARDÍGRADO", y=650, tam=110)], sfx=[(0.1, "pop", -18)])


@v.plano(12, "un animal diminuto de patas regordetas: primer plano de las patas que se mueven, con sus uñitas")
def _(d):
    return P(AGUA, [BG("bg_esp_petroleo"), burbujas(4)] + osito(540, 1000, 1500, d, keys=[{"t": 0, "x": 620}, {"t": d, "x": 480, "ease": "lineal"}], fps=8)
             + [senala(380, 1380, 0.3, d - 0.05, 130, ORO)],
             cam(1.0, 1.05, (540, 1250)), "corte", hud=[cap(0.3, d - 0.05, "8 PATAS", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.3, "pop", -18)])


@v.plano(18, "que mide como mucho milímetro y medio: el osito diminuto junto a la cabeza de un alfiler")
def _(d):
    return P(CLARO, [BG("bg_oficina_gris"), BANDA(), OB("alfiler", 380, 1250, 300, z=0.5, keys=aparece(0.05, 0.35) + [{"t": 0.05, "rot": 20}, {"t": d, "rot": 24}]),
                     ] + osito(720, 950, 120, d, keys=[{"t": 0, "x": 760}, {"t": d, "x": 700, "ease": "lineal"}]) + [senala(720, 950, 0.3, d - 0.05, 80, MAG)],
             cam(1.0, 1.06, (560, 1000)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 1.5, max(0.5, d * 0.5), " MM", decimales=1, tam=130, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.2, "tic", -18)])


@v.plano(25, "en septiembre de dos mil siete: la hoja del calendario corre hasta 2007")
def _(d):
    return P(CLARO, [BG("bg_oficina_gris"), BANDA(), OB("calendario_hoja", 540, 1150, 520, z=0.5, keys=aparece(0.05, 0.35) + late(0.9, 2, 0.06)),
                     OB("hoja_otono", 820, 1350, 160, z=0.6, keys=[{"t": 0, "y": 900, "rot": 0}, {"t": d, "y": 1400, "rot": 120, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1200)), "corte",
             hud=[contador(0.1, d - 0.05, 1990, 2007, max(0.6, d * 0.6), "", miles=False, tam=150, color="#141414", capsula="#ffffffe6", y=1130),
                  cap(0.05, d - 0.02, "SEPTIEMBRE", "#ffffff", "#c0392be6", 80, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(31, "un equipo de Suecia: tres científicos en el laboratorio, uno con una bolita en la mano")
def _(d):
    S = SUELO["bg_oficina_gris"]
    return P(CLARO, [BG("bg_oficina_gris"), BANDA(), PZ("investigadora", 540, S, 760, z=0.5, keys=aparece(0.0, 0.35)),
                     PZ("medico_1", 260, S - 20, 700, z=0.45, keys=aparece(0.15, 0.35)), PZ("fisico", 820, S - 20, 700, z=0.45, keys=aparece(0.3, 0.35))],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[contexto(0.05, d - 0.02, "SUECIA")], sfx=[(0.1, "pop", -20), (0.3, "pop", -22)])


@v.plano(35, "los mandó en un satélite: el cohete despega con fuego y humo")
def _(d):
    return P(["#1a2a4a", "#0a0a14"], [BG("bg_amanecer"), PZ("cohete", 540, 1500, 900, z=0.5, keys=[{"t": 0, "y": 1050}, {"t": d, "y": 600, "ease": "entrada"}]),
                                     brillo(540, 1450, 260, "#ffb040", 0.9, 0.45, keys=[{"t": 0, "y": 1500}, {"t": d, "y": 1050, "ease": "entrada"}], pulso=[0.2, 0.15]),
                                     {"tipo": "particulas", "clase": "polvo", "color": "#e8e0d8", "area": [200, 1400, 880, 1700], "n": 40, "tam": [8, 20], "vel": [0, 30], "z": 0.6, "semilla": 7}],
             cam(1.0, 1.06, (540, 1100), temblor=4), "corte", hud=[cap(0.02, d - 0.02, "SATÉLITE", "#141414", "#ffffffe6", 120, y=600)], sfx=[(0.0, "rumor", -12), (0.1, "whoosh", -16)])


@v.plano(39, "satélite: el satélite gira en órbita sobre la Tierra")
def _(d):
    return P(NEGRO, [BG("bg_estratosfera"), OB("foton", 540, 1000, 760, z=0.5, keys=arranque(540, 1000, d, "izquierda", 200, 40) + [{"t": 0, "rot": -8}, {"t": d, "rot": 6}]), estrellas(50, 6)],
             cam(1.0, 1.05, (540, 1050)), "corte", sfx=[(0.1, "senal", -18)])


@v.plano(41, "a unos doscientos setenta kilómetros de altura: una flecha sube del borde de la Tierra hasta el satélite")
def _(d):
    return P(NEGRO, [BG("bg_estratosfera"), OB("foton", 600, 820, 420, z=0.5, keys=[{"t": 0, "x": 640, "rot": 0}, {"t": d, "x": 560, "rot": 8, "ease": "lineal"}]),
                     flecha([[600, 1580], [600, 980]], 0.1, min(0.8, d * 0.6), ORO, 12, disc=[24, 14], z=0.45)],
             cam(1.0, 1.04, (560, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 270, max(0.6, d * 0.6), " KM", contar_prefijo="≈", tam=130, color="#141414", capsula="#ffd23fe6", y=1250, x=300)], sfx=[(0.1, "subida", -18)])


@v.plano(47, "antes los secaron: el osito se arruga y se convierte en bolita")
def _(d):
    t = min(0.6, d * 0.4)
    a, b = funde(t, 0.6)
    return P(AGUA, [BG("bg_esp_petroleo"), brillo(540, 1150, 500, "#ffb040", 0.3, 0.2)] + osito(540, 1150, 900, d, extra=a)
             + [OB("tardigrado_tun", 540, 1150, 900, z=0.52, keys=b + [{"t": t, "escala": 1.12}, {"t": d, "escala": 1.0, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "SECOS", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(t, "trazo", -18)])


@v.plano(50, "así se encogen como una bolita: la bolita gira despacio")
def _(d):
    return P(AGUA, [BG("bg_esp_petroleo"), OB("tardigrado_tun", 540, 1150, 1000, z=0.5, keys=[{"t": 0, "rot": 0, "escala": 1.0}, {"t": d, "rot": 25, "escala": 0.92, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "BOLITA", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(56, "y su cuerpo casi se detiene: una barra de vida que se vacía hasta casi cero junto a la bolita")
def _(d):
    return P(AGUA, [BG("bg_esp_petroleo"), OB("tardigrado_tun", 540, 1100, 760, z=0.5, keys=[{"t": 0, "rot": 25}, {"t": d, "rot": 28}]),
                    {"tipo": "barra", "ancho": 640, "alto": 50, "x": 540, "y": 1500, "color": "#5dff8a", "fondo": "#ffffff30", "z": 0.6,
                     "keys": [{"t": 0, "progreso": 1.0}, {"t": max(0.5, d * 0.7), "progreso": 0.04, "ease": "suave"}]}],
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[cap(0.2, d - 0.05, "CASI PARADO", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.1, "tictac", -22, {"dur": 1.0})])


@v.plano(62, "arriba, fuera de la nave: el satélite abre el bote de experimentos por fuera")
def _(d):
    t = min(0.5, d * 0.35)
    a, b = funde(t, 0.3)
    return P(NEGRO, [BG("bg_estratosfera"), OB("foton", 540, 1100, 900, z=0.5, keys=a + [{"t": 0, "rot": 0}, {"t": d, "rot": -4}]),
                     OB("foton_abierto", 540, 1100, 900, z=0.51, keys=b + [{"t": 0, "rot": 0}, {"t": d, "rot": -4}]), senala(730, 940, t + 0.1, d - 0.05, 110, ORO), estrellas(50, 7)],
             cam(1.0, 1.06, (620, 1050)), "corte", hud=[cap(0.05, d - 0.02, "FUERA", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(t, "golpe", -20)])


@v.plano(67, "quedaron expuestos al vacío: las bolitas en la bandeja abierta, el aire se escapa")
def _(d):
    xs = [240, 420, 600, 780, 330, 690]
    els = [BG("bg_esp_violeta"), {"tipo": "forma", "forma": "redondeado", "ancho": 900, "alto": 240, "esquinas": 30, "relleno": ["#c89a3a", "#6a4410"], "x": 540, "y": 1300, "z": 0.4}]
    els += bolitas(xs[:4], 1230, 260) + bolitas(xs[4:], 1330, 260, z=0.55)
    els += [flecha([[540, 1100], [540 + 380 * math.cos(a), 1100 - 380 * abs(math.sin(a))]], 0.1 + i * 0.05, 0.6 + i * 0.05, "#ffffff88", 6, z=0.6) for i, a in enumerate((0.3, 1.0, 1.6, 2.2, 2.8))]
    return P(NEGRO, els, cam(1.0, 1.05, (540, 1250)), "corte", hud=[cap(0.2, d - 0.05, "VACÍO", "#141414", "#ffffffe6", 130, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(71, "y a la radiación del espacio: rayos violetas llueven sobre las bolitas")
def _(d):
    xs = [240, 420, 600, 780, 330, 690]
    r = random.Random(5)
    els = [BG("bg_esp_violeta"), {"tipo": "forma", "forma": "redondeado", "ancho": 900, "alto": 240, "esquinas": 30, "relleno": ["#c89a3a", "#6a4410"], "x": 540, "y": 1300, "z": 0.4}]
    els += bolitas(xs[:4], 1230, 260) + bolitas(xs[4:], 1330, 260, z=0.55)
    for i in range(9):
        x = r.uniform(150, 930)
        t0 = 0.05 + (i * 0.13) % max(0.3, d - 0.4)
        els.append(flecha([[x + 120, 500], [x, 1150]], t0, t0 + 0.35, MAG, 8, z=0.6))
    return P(NEGRO, els, cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "RADIACIÓN", "#ffffff", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "zap", -16), (0.4, "zap", -20)])


@v.plano(83, "¿y qué pasó?: una bolita sola en la bandeja, quieta, y la pregunta")
def _(d):
    return P(NEGRO, [BG("bg_esp_violeta"), OB("tardigrado_tun", 540, 1150, 760, z=0.5, keys=late(0.2, 2, 0.08, 0.5)), brillo(540, 1150, 420, MAG, 0.25, 0.3, pulso=[0.2, 0.6])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.02, d - 0.02, "¿QUÉ PASÓ?", "#ffffff", "#ff3df2e6", 110, y=600)], sfx=[(0.1, "subida", -18)], energia=0.4)


@v.plano(86, "la mayoría sobrevivió: en la fila de bolitas casi todas se encienden en verde")
def _(d):
    xs = [160, 350, 540, 730, 920]
    els = [BG("bg_esp_violeta")]
    for fila, y in enumerate((1000, 1300)):
        for i, x in enumerate(xs):
            k = fila * 5 + i
            ti = 0.15 + k * min(0.08, d / 16)
            vivo = k not in (3, 8)
            els.append(OB("tardigrado_tun", x, y, 220, z=0.5, keys=[{"t": 0, "op": 0.6}, {"t": ti, "op": 0.6}, {"t": ti + 0.1, "op": 1.0 if vivo else 0.25}]))
            if vivo:
                els.append(brillo(x, y, 110, LIMA, 0.55, 0.45, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 0}, {"t": ti + 0.12, "op": 0.8}]))
    return P(NEGRO, els, cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "LA MAYORÍA", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.15, "ding", -18)])


@v.plano(89, "unos pocos aguantaron incluso la luz ultravioleta del Sol sin filtro: el Sol dispara rayos violeta; casi todas se apagan y quedan dos")
def _(d):
    xs = [300, 480, 660, 840]
    els = [BG("bg_esp_violeta"), *sol(-40, 760, 220, z=0.35)]
    for fila, y in enumerate((1150, 1380)):
        for i, x in enumerate(xs):
            k = fila * 4 + i
            vivo = k in (1, 6)
            toff = 0.6 + k * 0.08
            els.append(OB("tardigrado_tun", x, y, 200, z=0.5, keys=[{"t": 0, "op": 1}] + ([] if vivo else [{"t": toff, "op": 1}, {"t": toff + 0.2, "op": 0.2}])))
            if vivo:
                els.append(brillo(x, y, 100, LIMA, 0.6, 0.45, keys=[{"t": 0, "op": 0}, {"t": 1.4, "op": 0}, {"t": 1.6, "op": 0.9}]))
    for i, (x, y) in enumerate(((300, 1150), (660, 1150), (480, 1380), (840, 1380), (840, 1150))):
        els.append(flecha([[180, 820], [x - 60, y - 40]], 0.1 + i * 0.08, 0.5 + i * 0.08, UV, 9, z=0.6))
    return P(NEGRO, els, cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "ULTRAVIOLETA", "#ffffff", "#b46affe6", 110, y=600)], sfx=[(0.1, "zap", -16), (1.5, "ding", -18)])


@v.plano(100, "muchísimo más fuerte que en cualquier playa: la playa con su sol, que se queda pequeño")
def _(d):
    return P(["#4a9ae0", "#d8eef8"], [BG("bg_playa_verano"), BANDA(), OB("balon_playa", 760, 1500, 200, z=0.5, keys=cae(0.1, 0.7, 1200, 1500)),
                                     brillo(780, 380, 200, "#fff6d8", 0.6, 0.3, pulso=[0.15, 0.6])],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.2, d - 0.05, "MUCHO MÁS FUERTE", "#ffffff", "#b46affe6", 96, y=600)], sfx=[(0.45, "golpe", -20)])


@v.plano(107, "al volver, con agua, revivieron: cae una gota sobre la bolita y el osito se estira y echa a andar")
def _(d):
    tg = min(0.5, d * 0.3)
    a, b = funde(tg + 0.15, 0.45)
    return P(AGUA, [BG("bg_esp_petroleo"), OB("gota", 540, 900, 160, z=0.6, keys=[{"t": 0, "y": 500, "op": 1}, {"t": tg, "y": 1050, "ease": "entrada"}, {"t": tg + 0.05, "op": 0}]),
                    OB("salpicadura", 540, 1150, 500, z=0.55, keys=[{"t": 0, "op": 0}, {"t": tg, "op": 0, "escala": 0.5}, {"t": tg + 0.05, "op": 1}, {"t": tg + 0.5, "op": 0, "escala": 1.2}]),
                    OB("tardigrado_tun", 540, 1150, 760, z=0.5, keys=a)]
             + osito(540, 1150, 760, d, extra=b + [{"t": 0, "x": 540}, {"t": tg + 0.3, "x": 540}, {"t": d, "x": 400, "ease": "lineal"}]),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(tg + 0.2, d - 0.05, "¡REVIVEN!", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(tg, "agua", -14), (tg + 0.3, "brillo", -18)])


@v.plano(112, "y después pusieron huevos: los huevos con pinchitos aparecen uno a uno")
def _(d):
    pos = [(360, 1100), (620, 1050), (480, 1320), (740, 1300)]
    return P(AGUA, [BG("bg_esp_petroleo"), burbujas(8)] + [OB("huevo_tardi", x, y, 280, z=0.5 + i * 0.01, keys=aparece(0.1 + i * 0.15, 0.35)) for i, (x, y) in enumerate(pos)],
             cam(1.0, 1.05, (540, 1180)), "corte", hud=[cap(0.2, d - 0.05, "HUEVOS", "#141414", "#ffffffe6", 130, y=600)], sfx=[(0.1, "pop", -20), (0.4, "pop", -22)])


@v.plano(116, "que nacieron sin problema: el huevo se abre y sale un osito pequeñito")
def _(d):
    t = min(0.4, d * 0.3)
    a, b = funde(t, 0.15)
    return P(AGUA, [BG("bg_esp_petroleo"), burbujas(9), OB("huevo_tardi", 540, 1250, 600, z=0.5, keys=a + vibra(0.0, t, 540, 6, 0.05)),
                    OB("huevo_tardi_abierto", 540, 1250, 600, z=0.5, keys=b)]
             + osito(540, 1050, 300, d, z=0.55, extra=[{"t": 0, "op": 0, "y": 1150}, {"t": t, "op": 0, "y": 1150}, {"t": t + 0.05, "op": 1}, {"t": t + 0.5, "y": 860, "ease": "elastico"}]),
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(t + 0.1, d - 0.05, "NACEN", "#141414", "#5dff8ae6", 130, y=600)], sfx=[(t, "pop", -16), (t + 0.1, "brillo", -18)])


@v.plano(120, "fueron los primeros animales en aguantar el espacio abierto: el osito con una medalla de oro, flotando sobre la Tierra")
def _(d):
    return P(NEGRO, [BG("bg_estratosfera"), estrellas(60, 11)] + osito(420, 1150, 700, d, keys=flota(d, 12, 1150, 1.4))
             + [OB("medalla_oro", 780, 1050, 280, z=0.6, keys=aparece(0.3, 0.4) + [{"t": 0.3, "rot": -10}, {"t": d, "rot": 10, "ease": "suave"}])],
             cam(1.0, 1.05, (560, 1100)), "corte", hud=[cap(0.2, d - 0.05, "LOS PRIMEROS", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.3, "ding", -16)])


@v.plano(129, "un bichito de milímetro y medio (bucle): el osito enorme flota en el espacio con la Tierra detrás")
def _(d):
    return P(NEGRO, [BG("bg_estratosfera"), brillo(540, 1080, 560, "#7ac8ff", 0.25, 0.3)]
             + osito(540, 1080, 1000, d, keys=[{"t": 0, "x": 600, "rot": 10, "escala": 0.85}, {"t": d, "x": 540, "rot": -10, "escala": 1.0, "ease": "suave"}], fps=7) + [estrellas(60, 4)],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.2, min(d - 0.05, 2.2), "1,5 MM", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "brillo", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600, tam=130):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, tam, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(44, "micro: 270 km")(micro(NEGRO, lambda d: [BG("bg_estratosfera"), OB("foton", 540, 1100, 700, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 6}])], "270 KM", foco=(540, 1100)))
v.plano(77, "micro: sin aire")(micro(NEGRO, lambda d: [BG("bg_esp_violeta"), OB("tardigrado_tun", 540, 1150, 700, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 10}])] + tacha(540, 1150, 0.05, 160),
                                     "SIN AIRE", "#ffffff", "#ff3d3de6", sfx="zap", foco=(540, 1150)))
v.plano(97, "micro: el Sol sin filtro")(micro(NEGRO, lambda d: [BG("bg_esp_violeta"), *sol(540, 1150, 300, z=0.4)], "SIN FILTRO", "#ffffff", "#b46affe6", sfx="zap", foco=(540, 1150)))
v.plano(125, "micro: medalla")(micro(NEGRO, lambda d: [BG("bg_estratosfera"), OB("medalla_oro", 540, 1150, 420, z=0.5, keys=[{"t": 0, "rot": -8}, {"t": d, "rot": 8}]), brillo(540, 1250, 300, "#ffd23f", 0.4, 0.3, pulso=[0.2, 0.5])], None, sfx="ding", foco=(540, 1250)))

golpes(v, n=8, deja=1.3, maximo=0.7)
partir(v, n=2, largo=2.6)
v.construir("2026-12-08-tarde-02-osito-de-agua-en-el-espacio", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1282, "db": -13},
            claves=["espacio", "traje", "osito", "agua", "tardígrado", "patas", "milímetro", "medio", "septiembre", "siete", "Suecia", "satélite",
                    "doscientos", "setenta", "kilómetros", "secaron", "bolita", "detiene", "nave", "vacío", "radiación", "aire", "mayoría",
                    "sobrevivió", "ultravioleta", "Sol", "playa", "revivieron", "huevos", "primeros", "animales", "bichito"],
            ep_extra={"sfx_bajo_voz": True})
