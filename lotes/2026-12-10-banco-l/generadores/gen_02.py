"""02 · Los mosquitos te eligen por tu olor (CO2, calor y ácidos de la piel; estudio Rockefeller 2022) — método denso,
estilo del vídeo largo. Lote 2026-12-10-banco-l. Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210l as C  # noqa: E402
from comun_1210l import *  # noqa: E402,F401,F403
import ilus_1210l  # noqa: E402

SVG = ilus_1210l.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NOCHE = ["#1a2a4a", "#06080f"]
DIA = ["#cfe8d0", "#3a5a2a"]
LAB = ["#dfe8ee", "#8a96a2"]
CARNE = ["#4a0a14", "#14020a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
JAR = C.SUELO["bg_jardin_1209j"]
LABS = C.SUELO["bg_lab_1209d"]

_P = P


def P(fondo, els, *a, **k):
    """Como P, con ambiente: luciérnagas y un mosquito lejano que cruza de noche, polen de día, motas en el laboratorio."""
    if fondo is NOCHE:
        amb = [polvo("#e8ff9a", 18, (0, 500, 1080, 1500), 3), brillo(800, 420, 300, "#9fc4ff", 0.25, 0.07)]
    elif fondo is CARNE:
        amb = [polvo("#ffb0b8", 24, (0, 300, 1080, 1700), 5)]
    elif fondo is DIA:
        amb = [polvo("#fff8c0", 22, (0, 300, 1080, 1600), 7), brillo(860, 420, 320, "#fff4d0", 0.3, 0.07)]
    else:
        amb = [polvo("#ffffff", 16, (0, 300, 1080, 1600), 9)]
    return _P(fondo, list(els) + amb, *a, **k)


def vuela(x, y, ancho, d, keys=None, z=0.55, lleno=False):
    """Mosquito en vuelo: las alas alternan muy rápido (en seco)."""
    fot = ["mosquito_lleno", "mosquito_b"] if lleno else ["mosquito_a", "mosquito_b"]
    return flip(fot, d, 16, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


def zumba(d, x, y, amp=18):
    """Vaivén nervioso del vuelo."""
    ks, t, s = [], 0.0, 1
    while t <= d + 0.01:
        ks.append({"t": round(t, 3), "x": x + s * amp, "y": y - s * amp * 0.6, "ease": "suave"})
        t += 0.18
        s = -s
    return ks


def enjambre(cx, cy, n, d, r=200, ancho=150, sem=1, z=0.6):
    import random
    rr = random.Random(sem)
    els = []
    for i in range(n):
        x, y = cx + rr.uniform(-r, r), cy + rr.uniform(-r * 0.7, r * 0.7)
        els += vuela(x, y, ancho * rr.uniform(0.7, 1.1), d, keys=zumba(d, x, y, rr.uniform(8, 20)), z=z + i * 0.001)
    return els


@v.plano(0, "gancho: un mosquito enorme se lanza hacia la cámara, aleteando")
def _(d):
    els = [BG("bg_campo_noche")] + vuela(450, 900, 1060, d, keys=arranque(450, 900, d, "derecha", 320, 40))
    return P(NOCHE, els, cam(1.1, 1.2, (540, 880)), vineta=0.4, sfx=[(0.0, "whoosh", -14), (0.1, "zap", -20), (0.3, "rumor", -18)])


@v.plano(4, "y no por tu sangre: una gota de sangre que se tacha")
def _(d):
    t = max(0.45, d * 0.5)
    return P(CARNE, [BG("bg_cuerpo"), OB("gota_sangre", 540, 1000, 340, z=0.5, keys=aparece(0.0, 0.3))] + tacha(540, 1000, t, 180),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "NO ES LA SANGRE", "#ffffff", "#ff3d3de6", 96, y=560)], sfx=[(0.1, "pop", -18), (t, "zap", -16)])


@v.plano(9, "por tu olor: ondas de olor suben de un brazo y el mosquito las sigue")
def _(d):
    s = JAR
    return P(DIA, [BG("bg_jardin_1209j"), OB("brazo_liso", 560, 1180, 1100, z=0.45),
                   OB("olor", 560, 880, 300, z=0.5, keys=[{"t": 0, "op": 0, "y": 960}, {"t": 0.3, "op": 0.9}, {"t": d, "op": 0.9, "y": 820}])]
             + vuela(560, 620, 360, d, keys=[{"t": 0, "x": 900, "y": 420}, {"t": d, "x": 640, "y": 640, "ease": "suave"}]),
             cam(1.0, 1.06, (560, 900)), "corte", hud=[cap(0.1, d - 0.05, "TU OLOR", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.2, "brillo", -20)])


@v.plano(12, "solo pican las hembras: el mosquito posado clava la probóscide")
def _(d):
    return P(CARNE, [BG("bg_cuerpo"), OB("mosquito_pica", 540, 1000, 1200, z=0.5, keys=[{"t": 0, "y": 960}, {"t": 0.3, "y": 1000, "ease": "elastico"}])],
             cam(1.05, 1.15, (500, 1000)), "corte", hud=[cap(0.15, d - 0.05, "SOLO LAS HEMBRAS", "#141414", "#ff3df2e6", 96, y=560)], sfx=[(0.25, "mordisco", -16)])


@v.plano(16, "que necesitan sangre: el abdomen se hincha de rojo")
def _(d):
    t = max(0.3, d * 0.35)
    return P(CARNE, [BG("bg_cuerpo"), OB("mosquito_pica", 540, 1000, 1200, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.3, "op": 0}]),
                     OB("mosquito_pica_lleno", 540, 1000, 1200, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.3, "op": 1}])],
             cam(1.3, 1.45, (640, 960)), "corte", hud=[cap(0.1, d - 0.05, "SANGRE", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(t, "agua", -18)])


@v.plano(21, "para sus huevos: un puñado de huevos que aparece")
def _(d):
    return P(DIA, [BG("bg_jardin_1209j"), OB("huevos", 540, 1050, 800, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": 0}, {"t": d, "rot": 6}])],
             cam(1.0, 1.08, (540, 1050)), "corte", hud=[cap(0.05, d - 0.05, "HUEVOS", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.05, "pop", -18)])


@v.plano(22, "primero huelen el dióxido de carbono: una persona respira y salen moléculas de CO2")
def _(d):
    els = [BG("bg_campo_noche"), OB("cara_chico_alerta", 360, 1150, 900, z=0.45)]
    for i in range(4):
        t0 = 0.1 + i * 0.25
        els.append(OB("mol_co2", 520, 900, 220, z=0.55 + i * 0.01,
                      keys=[{"t": 0, "op": 0}, {"t": t0, "op": 0, "x": 430, "y": 1120, "escala": 0.4}, {"t": t0 + 0.1, "op": 1},
                            {"t": t0 + 1.4, "x": 760 + i * 40, "y": 760 - i * 90, "escala": 1.0, "rot": 40 * (i - 1.5), "ease": "suave"}]))
    return P(NOCHE, els, cam(1.0, 1.06, (560, 950)), "corte", hud=[cap(0.15, d - 0.05, "CO2", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.1, "ola", -20), (0.4, "pop", -22)])


@v.plano(32, "desde más de diez metros: el mosquito lejos, una línea discontinua hasta la persona")
def _(d):
    return P(NOCHE, [BG("bg_bosque_noche"), OB("cara_chico_alerta", 830, 1200, 460, z=0.45),
                     flecha([[860, 1000], [520, 900], [200, 820]], 0.1, min(0.9, d - 0.2), CIAN, 8, disc=[26, 18], punta=True, z=0.6)]
             + vuela(170, 790, 140, d, keys=zumba(d, 170, 790, 8)),
             cam(1.0, 1.04, (540, 1000)), "corte",
             hud=[contador(0.02, d - 0.03, 0, 10, max(0.4, d * 0.4), " METROS", tam=110, color="#141414", capsula="#2ff3ffe6", y=560, contar_prefijo="+")],
             sfx=[(0.1, "rumor", -20)])


@v.plano(37, "al acercarse, notan el calor de tu cuerpo: imagen térmica y el mosquito que se acerca")
def _(d):
    return P(NOCHE, [BG("bg_campo_noche"), OB("termica", 540, 1100, 820, z=0.45, keys=[{"t": 0, "op": 0.6}, {"t": 0.4, "op": 1}] + late(0.5, 2, 0.02, 0.4))]
             + vuela(540, 700, 300, d, keys=[{"t": 0, "x": 150, "y": 520, "escala": 0.6}, {"t": d, "x": 700, "y": 800, "escala": 1.0, "ease": "suave"}]),
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "CALOR", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.2, "rumor", -20), (0.5, "brillo", -20)])


@v.plano(45, "y al final, el olor de tu piel: la piel en corte con ondas de olor que suben")
def _(d):
    return P(CARNE, [BG("bg_cuerpo"), OB("piel_corte_a", 540, 1250, 1000, z=0.45),
                     OB("olor", 360, 760, 240, z=0.5, keys=[{"t": 0, "y": 840, "op": 0}, {"t": 0.3, "op": 1}, {"t": d, "y": 720}]),
                     OB("olor", 720, 760, 240, z=0.5, keys=[{"t": 0, "y": 860, "op": 0}, {"t": 0.45, "op": 1}, {"t": d, "y": 740}])]
             + vuela(560, 560, 260, d, keys=zumba(d, 560, 560, 14)),
             cam(1.0, 1.05, (540, 950)), "corte", hud=[cap(0.15, d - 0.05, "TU PIEL", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.2, "brillo", -20)])


@v.plano(53, "¿pero por qué a unos les pican más que a otros?: dos personas, una rodeada de mosquitos")
def _(d):
    els = [BG("bg_jardin_1209j"), PZ("voluntario_2", 330, JAR, 820, z=0.45), PZ("voluntario_1", 760, JAR, 820, z=0.45)]
    els += enjambre(330, 820, 7, d, 170, 120, sem=3) + vuela(760, 760, 110, d, keys=zumba(d, 820, 700, 10))
    return P(DIA, els, cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "¿POR QUÉ?", "#141414", "#ff3df2e6", 130, y=560)], sfx=[(0.1, "rumor", -18)])


@v.plano(64, "en dos mil veintidós: una investigadora en el laboratorio")
def _(d):
    return P(LAB, [BG("bg_lab_1209d"), PZ("investigadora", 540, LABS, 900, z=0.5, keys=[{"t": 0, "x": 500}, {"t": d, "x": 560}])],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2022, max(0.5, d * 0.5), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.2, "tic", -18)])


@v.plano(68, "la Universidad Rockefeller hizo un experimento: la caja de prueba en la mesa")
def _(d):
    return P(LAB, [BG("bg_lab_1209d"), OB("caja_a", 540, 1150, 900, z=0.5, keys=aparece(0.0, 0.4))],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[contexto(0.2, d - 0.05, "UNIVERSIDAD ROCKEFELLER"), cap(0.6, d - 0.05, "EXPERIMENTO", "#141414", "#2ff3ffe6", 100, y=640)],
             sfx=[(0.1, "pop", -18), (0.6, "ding", -20)])


@v.plano(74, "unos voluntarios: una fila de personas")
def _(d):
    els = [BG("bg_oficina_gris")]
    for i, p in enumerate(("voluntario_1", "voluntario_2", "voluntario_3", "voluntario_4", "voluntario_5")):
        x = 140 + i * 200
        els.append(PZ(p, x, C.SUELO["bg_oficina_gris"], 640, z=0.45 + i * 0.01, keys=[{"t": 0, "op": 0}, {"t": 0.05 + i * 0.08, "op": 0}, {"t": 0.15 + i * 0.08, "op": 1}]))
    return P(DIA, els, cam(1.0, 1.04, (540, 1150)), "corte", hud=[], sfx=[(0.1, "pop", -20), (0.3, "pop", -20)])


@v.plano(76, "llevaron medias de nailon en los brazos: el antebrazo con la media")
def _(d):
    return P(LAB, [BG("bg_lab_1209d"), OB("brazo_media", 560, 1050, 1250, z=0.5, keys=[{"t": 0, "x": 420}, {"t": 0.4, "x": 560, "ease": "elastico"}, {"t": d, "x": 580}])],
             cam(1.05, 1.15, (560, 1000)), "corte", hud=[cap(0.15, d - 0.05, "MEDIAS DE NAILON", "#141414", "#ffd23fe6", 96, y=560)], sfx=[(0.1, "roce", -16)])


@v.plano(83, "seis horas al día: un reloj digital corre seis horas")
def _(d):
    return P(DIA, [BG("bg_salon_1209c"), OB("brazo_media", 560, 1250, 1000, z=0.45)],
             cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 6, max(0.4, d * 0.5), " HORAS AL DÍA", tam=100, color="#141414", capsula="#2ff3ffe6", y=560)], sfx=[(0.1, "tictac", -20)])


@v.plano(87, "luego dejaron elegir a los mosquitos: en la caja, casi todos vuelan a un lado")
def _(d):
    t = max(0.5, d * 0.4)
    return P(LAB, [BG("bg_lab_1209d"), OB("trozo_media", 300, 760, 300, z=0.55, keys=cae(0.0, 0.3, 500, 760) + [{"t": 0.35, "op": 1}, {"t": 0.5, "op": 0}]),
                   OB("caja_a", 540, 1150, 900, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.25, "op": 0}]),
                   OB("caja_b", 540, 1150, 900, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.25, "op": 1}])],
             cam(1.05, 1.12, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¡A ELEGIR!", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(t, "rumor", -18)])


@v.plano(93, "una persona los atraía cien veces más: el lado lleno de mosquitos y el contador")
def _(d):
    return P(LAB, [BG("bg_lab_1209d"), OB("caja_b", 540, 1150, 900, z=0.5), senala(228, 830, 0.2, d - 0.05, 150, ROJO)],
             cam(1.15, 1.25, (420, 950)), "corte",
             hud=[contador(0.1, d - 0.05, 1, 100, max(0.6, d * 0.5), " VECES MÁS", tam=100, color="#ffffff", capsula="#ff3d3de6", y=560)], sfx=[(0.1, "subida", -20)])


@v.plano(101, "que la menos atractiva: una persona sola con un mosquito lejos")
def _(d):
    return P(DIA, [BG("bg_jardin_1209j"), PZ("voluntario_3", 540, JAR, 860, z=0.45)] + vuela(880, 640, 110, d, keys=zumba(d, 880, 640, 8)),
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "LA QUE MENOS", "#141414", "#2ff3ffe6", 100, y=560)], sfx=[(0.1, "pop", -20)])


@v.plano(104, "¿su secreto?: la imagen térmica de la persona con un signo de pregunta")
def _(d):
    return P(NOCHE, [BG("bg_bosque_noche"), OB("cara_chica_sorpresa", 540, 1100, 960, z=0.45, keys=aparece(0.0, 0.3))],
             cam(1.0, 1.08, (540, 950)), "corte", hud=[cap(0.0, d - 0.02, "¿SU SECRETO?", "#141414", "#ff3df2e6", 110, y=560)], sfx=[(0.05, "pop", -18)])


@v.plano(106, "ácidos carboxílicos: la molécula del ácido entra girando")
def _(d):
    return P(CARNE, [BG("bg_cuerpo"), OB("mol_acido", 540, 1000, 980, z=0.5, keys=[{"t": 0, "rot": -20, "escala": 0.6}, {"t": 0.4, "rot": 0, "escala": 1.0, "ease": "elastico"}, {"t": d, "rot": 4}]),
                     brillo(860, 980, 220, MAG, 0.5, 0.45, pulso=[0.2, 0.8])],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.05, d - 0.05, "ÁCIDOS", "#141414", "#ff3df2e6", 130, y=560)], sfx=[(0.1, "zap", -18)])


@v.plano(108, "grasas de la piel: la piel en corte y las moléculas en la superficie")
def _(d):
    els = [BG("bg_cuerpo"), OB("piel_corte_a", 540, 1150, 1000, z=0.45)]
    for i, x in enumerate((300, 560, 800)):
        els.append(OB("mol_acido", x, 640, 260, z=0.5, keys=[{"t": 0, "op": 0}, {"t": 0.1 + i * 0.15, "op": 0}, {"t": 0.25 + i * 0.15, "op": 1}, {"t": d, "rot": 10 * (i - 1)}]))
    return P(CARNE, els, cam(1.0, 1.05, (540, 950)), "corte", hud=[cap(0.1, d - 0.05, "GRASAS", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.2, "pop", -20)])


@v.plano(113, "que las bacterias convierten en olor: las bacterias comen las moléculas y sube el olor")
def _(d):
    els = [BG("bg_cuerpo"), OB("bacteria", 380, 1000, 420, z=0.5, keys=[{"t": 0, "x": 200, "rot": 10}, {"t": d, "x": 420, "rot": -5, "ease": "suave"}]),
           OB("bacteria_b", 760, 1180, 380, z=0.5, keys=[{"t": 0, "x": 900, "rot": -10}, {"t": d, "x": 700, "rot": 5, "ease": "suave"}]),
           OB("olor", 560, 760, 300, z=0.55, keys=[{"t": 0, "op": 0, "y": 860}, {"t": max(0.4, d * 0.5), "op": 0}, {"t": max(0.4, d * 0.5) + 0.3, "op": 1}, {"t": d, "y": 700}])]
    return P(CARNE, els, cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "BACTERIAS → OLOR", "#141414", "#5dff8ae6", 96, y=560)], sfx=[(0.2, "burbuja", -18)])


@v.plano(118, "y no cambió en tres años: las hojas del calendario vuelan")
def _(d):
    return P(DIA, [BG("bg_jardin_1209j"), OB("calendario_taco", 540, 1050, 520, z=0.5, keys=late(0.1, 3, 0.06, 0.3))],
             cam(1.0, 1.06, (540, 1050)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 3, max(0.4, d * 0.45), " AÑOS", tam=120, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "roce", -18), (0.4, "roce", -18)])


@v.plano(124, "quien era un imán, lo seguía siendo: un imán atrae a los mosquitos")
def _(d):
    els = [BG("bg_campo_noche"), OB("iman", 540, 1150, 460, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": 0}, {"t": d, "rot": 8}])]
    for i, (x0, y0) in enumerate(((120, 600), (960, 700), (180, 1500), (940, 1400), (540, 520))):
        els += vuela(x0, y0, 230, d, keys=[{"t": 0, "x": x0, "y": y0}, {"t": d, "x": 540 + (x0 - 540) * 0.35, "y": 1290 + (y0 - 1290) * 0.35, "ease": "entrada"}], z=0.6 + i * 0.01)
    return P(NOCHE, els, cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "UN IMÁN", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.1, "zap", -18), (0.3, "rumor", -20)])


@v.plano(131, "¿tú eres de los que se llevan todas las picaduras? (bucle): el mosquito enorme otra vez")
def _(d):
    els = [BG("bg_campo_noche")] + vuela(450, 900, 1060, d, keys=zumba(d, 450, 900, 20))
    return P(NOCHE, els, cam(1.1, 1.2, (540, 880)), "corte", hud=[cap(0.2, d - 0.05, "¿Y TÚ?", "#141414", "#ff3df2e6", 130, y=560)], sfx=[(0.1, "rumor", -18), (0.4, "zap", -20)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(36, "micro: el mosquito lejano, de cerca")(micro(NOCHE, lambda d: [BG("bg_campo_noche")] + vuela(540, 960, 600, d, keys=zumba(d, 540, 960, 10)), None, sfx="tic", foco=(540, 960)))

golpes(v, n=10, deja=1.0, maximo=0.7)
partir(v, n=1)
v.construir("2026-12-10-banco-l-02-mosquitos-olor", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1252, "db": -13},
            claves=["mosquitos", "eligen", "sangre", "olor", "hembras", "huevos", "dióxido", "carbono", "diez", "metros", "calor", "piel",
                    "veintidós", "Rockefeller", "experimento", "voluntarios", "medias", "nailon", "seis", "horas", "elegir", "cien", "secreto",
                    "Ácidos", "carboxílicos", "grasas", "bacterias", "tres", "años", "imán", "picaduras"],
            ep_extra={"sfx_bajo_voz": True})
