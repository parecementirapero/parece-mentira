"""01 · El kétchup era medicina (EE. UU., hacia 1834: el tomate «curaba» y luego llegaron las píldoras) — método denso,
estilo del vídeo largo. Lote 2026-12-09-banco-m.
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209m as C  # noqa: E402
from comun_1209m import *  # noqa: E402,F401,F403
import ilus_1209m  # noqa: E402

SVG = ilus_1209m.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
BOT = ["#3a2416", "#1a0e06"]
CREMA = ["#e8d8b8", "#a88a5a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SB = C.SUELO["bg_botica"]
SE = C.SUELO["bg_estudio_1800"]
SC = C.SUELO["bg_cocina"]


def pildoras_caen(n, x0, x1, y_suelo, t0, d, ancho=90, sem=1, z=0.6):
    """Lluvia de píldoras que caen y botan en el suelo."""
    import random
    r = random.Random(sem)
    out = []
    for i in range(n):
        x = r.uniform(x0, x1)
        ti = t0 + i * min(0.07, d / (n * 2.5))
        yy = y_suelo - r.uniform(0, 40)
        out.append(OB("pildora", x, yy, ancho * r.uniform(0.8, 1.2), z=z + r.uniform(0, 0.05),
                      keys=[{"t": 0, "op": 0}, {"t": ti, "op": 1}] + cae(ti, ti + 0.4, yy - r.uniform(500, 900), yy)))
    return out


def peleados(d, cerca=False):
    """Los dos vendedores, cara a cara (uno en espejo), con el brazo en alto."""
    al = 1100 if cerca else 860
    xa, xb = (300, 780) if cerca else (250, 830)
    return [PZ("vendedor_a", xa, SB + (180 if cerca else 0), al, z=0.5, keys=[{"t": 0, "x": xa - 30}, {"t": d, "x": xa + 10, "ease": "suave"}] + late(0.2, 2, 0.04)),
            {**PZ("vendedor_b", xb, SB + (180 if cerca else 0), al, z=0.5, keys=[{"t": 0, "x": xb + 30}, {"t": d, "x": xb - 10, "ease": "suave"}] + late(0.45, 2, 0.04)), "ex": -1}]


@v.plano(0, "gancho: una botella de kétchup enorme cae sobre el mostrador de una botica y saltan píldoras")
def _(d):
    t = 0.3
    return P(BOT, [BG("bg_botica"), brillo(540, 1000, 520, "#ffcf8a", 0.4, 0.3),
                   OB("botella_ketchup", 540, 1000, 400, z=0.55, keys=cae(0.0, t + 0.1, 700, 1000) + [{"t": d, "rot": -3, "ease": "suave"}])]
             + pildoras_caen(8, 160, 920, 1400, 0.15, d, 80, 3, 0.62),
             cam(1.18, 1.0, (540, 1050)), vineta=0.5, sfx=[(0.0, "whoosh", -16), (0.25, "golpe", -10), (0.4, "pop", -18), (0.6, "pop", -20)])


@v.plano(4, "lo recetaba un médico: el médico en su botica levanta la mano, el frasco en el mostrador")
def _(d):
    return P(BOT, [BG("bg_botica"), PZ("doctor_habla", 380, SB, 980, z=0.5, keys=arranque(380, SB - 490 + 25 / 940 * 980, d, "izquierda", 120, 10)),
                   OB("frasco_pildoras", 800, 1300, 300, z=0.6, keys=aparece(0.3, 0.35))],
             cam(1.0, 1.05, (520, 1000)), "corte", hud=[cap(0.2, d - 0.05, "MÉDICO", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.3, "pop", -18)])


@v.plano(8, "hacia mil ochocientos treinta y cuatro: el médico en su estudio, el año corre")
def _(d):
    return P(BOT, [BG("bg_estudio_1800"), PZ("doctor_pie", 560, SE, 900, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                   OB("tomate", 860, SE - 300, 170, z=0.6, keys=aparece(0.5, 0.35) + late(1.0, 2, 0.08))],
             cam(1.0, 1.05, (560, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 1800, 1834, max(0.6, d * 0.45), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=560),
                  {**rotulo(0.4, d - 0.05, "ESTADOS UNIDOS", tam=58, color="#ffffff", capsula="#c8301ee6", y=700)}],
             sfx=[(0.1, "tic", -20)])


@v.plano(17, "John Cook Bennett aseguró: el médico de cerca, hablando con la mano en alto")
def _(d):
    return P(BOT, [BG("bg_botica"), PZ("doctor_habla", 540, SB + 500, 1700, z=0.5, keys=[{"t": 0, "y": SB + 500 - 850 + 25 / 940 * 1700}, {"t": d, "escala": 1.04}])],
             cam(1.0, 1.06, (540, 900)), "corte", hud=[cap(0.2, d - 0.05, "BENNETT", "#ffffff", "#141414e6", 110, y=1180)], sfx=[(0.1, "pop", -20)])


@v.plano(21, "que el tomate curaba: un tomate enorme aparece con un halo, como un remedio")
def _(d):
    return P(BOT, [BG("bg_botica"), brillo(540, 1000, 420, "#ffd890", 0.7, 0.4, pulso=[0.2, 0.8]),
                   OB("tomate", 540, 1000, 560, z=0.55, keys=aparece(0.05, 0.4) + [{"t": d, "rot": 6, "ease": "suave"}])] + [
                   {"tipo": "rayos", "x": 540, "y": 1000, "n": 12, "longitud": 520, "apertura": 7, "intensidad": 0.25, "z": 0.3, "anim": {"girar": 12}}],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "CURA", "#141414", "#5dff8ae6", 130, y=560)], sfx=[(0.1, "brillo", -14)])


@v.plano(25, "la diarrea: el tomate entra en un estómago dolorido, que se calma (brillo verde)")
def _(d):
    t = max(0.5, d * 0.4)
    return P(["#2a0612", "#12020a"], [BG("bg_cuerpo"), OB("estomago", 540, 1020, 760, z=0.5, keys=tiembla(540, 1020, 0.0, t, 8) + [{"t": t + 0.3, "escala": 1.03, "ease": "suave"}]),
                                      OB("tomate", 300, 700, 140, z=0.6, keys=lanza(0.05, t, (240, 600), (520, 1040)) + [{"t": t, "op": 1}, {"t": t + 0.2, "op": 0}]),
                                      brillo(540, 1040, 300, "#5dff8a", 0.5, 0.55, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.3, "op": 1}])],
             cam(1.0, 1.05, (540, 1020)), "corte", hud=[cap(0.05, d - 0.05, "DIARREA", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(t, "brillo", -16)])


@v.plano(30, "y recomendaba tomarlo también en kétchup: el tomate rueda y se convierte en la botella")
def _(d):
    t = max(0.6, d * 0.45)
    return P(BOT, [BG("bg_botica"), OB("tomate", 300, 1160, 260, z=0.55, keys=[{"t": 0, "x": 200, "rot": 0}, {"t": t, "x": 520, "rot": 360, "ease": "suave"}, {"t": t + 0.15, "op": 0}]),
                   OB("botella_ketchup", 700, 1000, 330, z=0.55, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}] + aparece(t, 0.4)),
                   flecha([[300, 1300], [600, 1300]], 0.1, t, ORO, 9, z=0.6)],
             cam(1.0, 1.05, (520, 1050)), "corte", hud=[cap(0.2, d - 0.05, "EN KÉTCHUP", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "roce", -20), (t, "pop", -14)])


@v.plano(36, "hasta entonces el kétchup no llevaba tomate: el tomate junto al cuenco de salsa, y se tacha")
def _(d):
    t = min(0.9, d * 0.5)
    return P(CREMA, [BG("bg_cocina"), PZ("mesa_cocina", 540, SC, 700, z=0.4), OB("cuenco_salsa", 600, SC - 470, 480, z=0.55),
                     OB("tomate", 300, SC - 520, 220, z=0.6, keys=aparece(0.05, 0.3))] + tacha(300, SC - 520, t, 130),
             cam(1.0, 1.05, (480, 1050)), "corte", hud=[cap(0.2, d - 0.05, "¿SIN TOMATE?", "#ffffff", "#c8301ee6", 110, y=560)], sfx=[(t, "zap", -14)])


@v.plano(43, "se hacía con pescado fermentado: un pescado salta al cuenco y salpica")
def _(d):
    t = max(0.5, d * 0.5)
    return P(CREMA, [BG("bg_cocina"), PZ("mesa_cocina", 540, SC, 700, z=0.4), OB("cuenco_salsa", 540, SC - 470, 620, z=0.5),
                     OB("pez_a", 200, 700, 300, z=0.6, keys=lanza(0.05, t, (160, 640), (540, SC - 500)) + [{"t": 0, "rot": 30}, {"t": t, "rot": 70}, {"t": t + 0.05, "op": 0}]),
                     OB("salpicadura", 540, SC - 560, 340, z=0.62, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}] + aparece(t, 0.3))],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "PESCADO", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(t, "agua", -14)])


@v.plano(48, "o con setas: las setas caen sobre la mesa junto al cuenco")
def _(d):
    return P(CREMA, [BG("bg_cocina"), PZ("mesa_cocina", 540, SC, 700, z=0.4), OB("cuenco_salsa", 720, SC - 470, 440, z=0.5),
                     PZ("setas", 320, SC - 380, 360, z=0.6, pie=20, keys=[{"t": 0, "op": 0}, {"t": 0.05, "op": 1}] + cae(0.05, 0.45, SC - 1000, SC - 380 - 180 + 20 / 440 * 360))],
             cam(1.0, 1.05, (520, 1100)), "corte", hud=[cap(0.15, d - 0.05, "SETAS", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.25, "golpe", -18)])


@v.plano(51, "¿y qué pasó después?: el frasco de píldoras brilla en la penumbra de la botica")
def _(d):
    return P(BOT, [BG("bg_botica"), brillo(540, 1060, 360, "#ffcf8a", 0.6, 0.4, pulso=[0.3, 0.9]),
                   OB("frasco_pildoras", 540, 1060, 560, z=0.55, keys=[{"t": 0, "escala": 0.9, "op": 0.3}, {"t": min(0.6, d * 0.5), "escala": 1.0, "op": 1, "ease": "salida"}] + late(min(0.8, d * 0.6), 1, 0.06))],
             cam(1.1, 1.0, (540, 1060)), "corte", hud=[cap(0.15, d - 0.05, "¿Y DESPUÉS?", "#ffffff", "#ff3df2e6", 110, y=560)], sfx=[(0.1, "subida", -18)])


@v.plano(55, "llegaron las píldoras de tomate: llueven píldoras sobre el mostrador")
def _(d):
    return P(BOT, [BG("bg_botica"), OB("frasco_pildoras", 540, 1080, 420, z=0.5, keys=late(0.1, 2, 0.05))] + pildoras_caen(16, 80, 1000, 1420, 0.05, d, 100, 7),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "PÍLDORAS", "#141414", "#ffd23fe6", 120, y=560)],
             sfx=[(0.2, "pop", -18), (0.4, "pop", -20), (0.6, "pop", -20)])


@v.plano(60, "se vendían en farmacias y en tiendas: frascos que aparecen en fila sobre el mostrador")
def _(d):
    els = [BG("bg_botica")]
    for i, x in enumerate((160, 380, 600, 820)):
        ti = i * min(0.15, d / 8)
        els.append(OB("frasco_pildoras", x, 1160, 230, z=0.55, keys=([{"t": 0, "op": 0}, {"t": ti, "op": 1}] + cae(ti, ti + 0.3, 900, 1160)) if i else late(0.0, 1, 0.08)))
    return P(BOT, els, cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "FARMACIAS", "#141414", "#ffd23fe6", 120, y=560)],
             sfx=[(0.2, "golpe", -20), (0.35, "golpe", -20), (0.5, "golpe", -20)])


@v.plano(67, "y prometían curarlo casi todo: el cartel con el tomate radiante y los rayos que giran")
def _(d):
    return P(BOT, [BG("bg_botica"), {"tipo": "rayos", "x": 540, "y": 980, "n": 14, "longitud": 700, "apertura": 6, "intensidad": 0.25, "z": 0.2, "anim": {"girar": 15}},
                   OB("anuncio", 540, 1000, 640, z=0.5, keys=[{"t": 0, "rot": -8, "escala": 0.8}, {"t": 0.4, "rot": -3, "escala": 1.0, "ease": "elastico"}, {"t": d, "rot": -1, "escala": 1.04}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "CURA TODO", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.1, "ding", -16)])


@v.plano(72, "dos vendedores se pelearon: los dos, cara a cara en la botica")
def _(d):
    return P(BOT, [BG("bg_botica")] + peleados(d), cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(0.15, d - 0.05, "2 VENDEDORES", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.2, "golpe", -18)])


@v.plano(76, "en los periódicos: periódicos que vuelan entre los dos y giran")
def _(d):
    els = [BG("bg_botica")] + peleados(d)
    for i, (x0, x1, y) in enumerate(((200, 860, 760), (880, 240, 900), (220, 820, 1050))):
        ti = 0.05 + i * min(0.2, d / 6)
        els.append(OB("periodico", x0, y, 280, z=0.7, keys=lanza(ti, ti + 0.6, (x0, y), (x1, y - 80)) + [{"t": ti, "rot": 0}, {"t": ti + 0.6, "rot": 300}]))
    return P(BOT, els, cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "PERIÓDICOS", "#141414", "#ffffffe6", 110, y=560)],
             sfx=[(0.1, "whoosh", -18), (0.35, "whoosh", -20)])


@v.plano(79, "cada uno decía que el otro era un charlatán: los dos muy cerca, uno contra otro")
def _(d):
    return P(BOT, [BG("bg_botica")] + peleados(d, True), cam(1.0, 1.08, (540, 900)), "corte",
             hud=[cap(0.3, d - 0.05, "¡CHARLATÁN!", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.3, "golpe", -14), (0.8, "golpe", -16)])


@v.plano(88, "pero cuando las analizaron: una lupa enorme pasa sobre una píldora en el estudio")
def _(d):
    return P(BOT, [BG("bg_estudio_1800"), OB("pildora", 540, 1120, 340, z=0.5),
                   OB("lupa", 700, 950, 620, z=0.6, keys=[{"t": 0, "x": 900, "y": 800}, {"t": d * 0.7, "x": 640, "y": 1010, "ease": "suave"}, {"t": d, "x": 620, "y": 1000}])],
             cam(1.0, 1.06, (560, 1050)), "corte", hud=[cap(0.15, d - 0.05, "ANALIZADAS", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.1, "roce", -20)])


@v.plano(92, "muchas no llevaban ni rastro de tomate: la píldora se parte y por dentro solo hay polvo gris; el tomate, tachado")
def _(d):
    t = min(0.4, d * 0.25)
    return P(BOT, [BG("bg_estudio_1800"), OB("pildora", 540, 1120, 340, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                   OB("pildora_rota", 540, 1120, 700, z=0.52, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1, "escala": 0.9}, {"t": t + 0.3, "escala": 1.0, "ease": "elastico"}]),
                   OB("tomate", 860, 800, 170, z=0.6, keys=[{"t": 0, "op": 0}, {"t": t + 0.2, "op": 0.8}])] + tacha(860, 800, t + 0.5, 100),
             cam(1.0, 1.06, (560, 1050)), "corte", hud=[cap(0.15, d - 0.05, "NI RASTRO", "#ffffff", "#c8301ee6", 120, y=560)], sfx=[(t, "golpe", -14), (t + 0.5, "zap", -16)])


@v.plano(99, "algunas eran simples laxantes: la píldora entra en el estómago y lo revuelve (flechas que giran)")
def _(d):
    t = max(0.4, d * 0.3)
    return P(["#2a0612", "#12020a"], [BG("bg_cuerpo"), OB("estomago", 540, 1020, 760, z=0.5, keys=[{"t": 0, "x": 540}] + tiembla(540, 1020, t, d, 10, 0.07)),
                                      OB("pildora", 300, 700, 100, z=0.6, keys=lanza(0.05, t, (260, 640), (540, 1060)) + [{"t": t + 0.1, "op": 0}]),
                                      flecha([[420, 1000], [460, 880], [600, 880], [640, 1000], [560, 1120]], t, d - 0.05, LIMA, 10, z=0.65)],
             cam(1.0, 1.05, (540, 1020)), "corte", hud=[cap(0.15, d - 0.05, "LAXANTES", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(t, "rumor", -14)])


@v.plano(103, "justo lo contrario de lo que prometían: el cartel del tomate milagroso, tachado")
def _(d):
    t = min(0.6, d * 0.35)
    return P(BOT, [BG("bg_botica"), OB("anuncio", 540, 1000, 620, z=0.5, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 2, "escala": 1.03}])] + tacha(540, 1000, t, 260),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "AL REVÉS", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(t, "zap", -14)])


@v.plano(110, "hacia mil ochocientos cincuenta la moda se apagó: el frasco y el cartel se apagan en la botica a oscuras")
def _(d):
    t = max(0.6, d * 0.5)
    return P(BOT, [BG("bg_botica"), OB("anuncio", 300, 900, 380, z=0.45, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0.25, "rot": -10, "ease": "suave"}]),
                   OB("frasco_pildoras", 720, 1150, 380, z=0.55, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0.35, "ease": "suave"}]),
                   {"tipo": "forma", "forma": "rect", "ancho": 1300, "alto": 2100, "relleno": "#000000", "x": 540, "y": 960, "z": 0.8,
                    "keys": [{"t": 0, "op": 0}, {"t": t, "op": 0.55, "ease": "suave"}]}],
             cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 1834, 1850, max(0.6, d * 0.45), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.1, "tic", -20), (t, "rumor", -18)], energia=0.4)


@v.plano(118, "la gente ya comía tomate porque le gustaba: tomates que botan en la mesa de una cocina luminosa")
def _(d):
    els = [BG("bg_cocina"), PZ("mesa_cocina", 540, SC, 700, z=0.4)]
    for i, x in enumerate((340, 540, 740)):
        ti = 0.05 + i * 0.15
        y = SC - 470
        els.append(OB("tomate", x, y, 200, z=0.55, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 1}] + cae(ti, ti + 0.4, y - 600, y)))
    return P(CREMA, els, cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "POR GUSTO", "#141414", "#5dff8ae6", 120, y=560)],
             sfx=[(0.3, "golpe", -20), (0.45, "golpe", -20), (0.6, "golpe", -20)], energia=0.7)


@v.plano(126, "y el kétchup se quedó en la mesa: la botella aterriza entre los tomates")
def _(d):
    y = SC - 470 - 60
    return P(CREMA, [BG("bg_cocina"), PZ("mesa_cocina", 540, SC, 700, z=0.4), OB("tomate", 300, SC - 470, 200, z=0.55), OB("tomate", 790, SC - 470, 200, z=0.55),
                     OB("botella_ketchup", 540, y - 150, 300, z=0.56, keys=cae(0.05, 0.45, y - 900, y - 150))],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "EN LA MESA", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.25, "golpe", -14)])


@v.plano(134, "¿tú te lo habrías tomado? (bucle): la botella enorme vuelve a caer en la botica y saltan las píldoras")
def _(d):
    return P(BOT, [BG("bg_botica"), brillo(540, 1000, 520, "#ffcf8a", 0.4, 0.3),
                   OB("botella_ketchup", 540, 1000, 400, z=0.55, keys=cae(0.2, 0.6, 700, 1000))] + pildoras_caen(8, 160, 920, 1400, 0.35, d, 80, 3, 0.62),
             cam(1.0, 1.15, (540, 1050)), "corte", sfx=[(0.45, "golpe", -12)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1050), y=560):
    def fn(d):
        extra = [brillo(foco[0], foco[1], 380, "#fff0d8", 0.25, 0.3, pulso=[0.1, 0.6]), polvo("#ffffff", 16, (0, 500, 1080, 1400), 13)]
        return P(fondo, els(d) + extra, cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 120, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(29, "micro: indigestión")(micro(["#2a0612", "#12020a"], lambda d: [BG("bg_cuerpo"), OB("estomago", 540, 1020, 760, z=0.5, keys=tiembla(540, 1020, 0, d, 6))],
                                         "INDIGESTIÓN", sfx="rumor", foco=(540, 1020)))
v.plano(59, "micro: una píldora de cerca")(micro(BOT, lambda d: [BG("bg_botica"), OB("pildora", 540, 1050, 520, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 25}])],
                                                 None, sfx="pop", foco=(540, 1050)))
v.plano(97, "micro: el polvo gris de cerca")(micro(BOT, lambda d: [BG("bg_estudio_1800"), OB("pildora_rota", 540, 1080, 900, z=0.5)], "0 TOMATE", cap_f="#ffffffe6",
                                                   sfx="tic", foco=(540, 1080)))
v.plano(114, "micro: la moda se apagó: el frasco se vuelca en la penumbra")(micro(BOT, lambda d: [BG("bg_botica"), OB("frasco_pildoras", 540, 1100, 500, z=0.5,
                                  keys=[{"t": 0, "op": 0.7, "rot": 0}, {"t": min(0.5, d * 0.4), "rot": -80, "x": 470, "y": 1180, "ease": "entrada"}, {"t": d, "op": 0.3}])]
                                  + pildoras_caen(6, 200, 500, 1300, 0.2, d, 70, 9), "SE APAGÓ", cap_f="#ffffffe6", sfx="golpe", foco=(540, 1100)))

golpes(v, n=7, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-m-01-ketchup-medicina", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1251, "db": -13},
            claves=["kétchup", "medicina", "médico", "treinta", "Estados", "Bennett", "tomate", "diarrea", "indigestión", "pescado", "setas",
                    "píldoras", "farmacias", "tiendas", "todo", "vendedores", "periódicos", "charlatán", "analizaron", "rastro", "laxantes",
                    "contrario", "cincuenta", "moda", "gustaba", "mesa"],
            ep_extra={"sfx_bajo_voz": True})
