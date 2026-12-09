"""03 · Roma escondía un truco: el hormigón que se cura solo — método denso, estilo del vídeo largo. Lote 2026-12-05-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]   (sin voz: tiempos provisionales a 2,85 palabras/s)"""
import os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1205t as C  # noqa: E402
from comun_1205t import *  # noqa: E402,F401,F403
import ilus_1205t  # noqa: E402

SVG = ilus_1205t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
CAMPO = ["#5a9ad8", "#5a4424"]
PIEDRA = ["#b8a080", "#5a4a30"]
LAB = ["#c8d4dc", "#2a343e"]
TALLER = ["#8a5a3a", "#4a3e30"]
OSC = ["#1a1c22", "#0a0b0e"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SC = SUELO["bg_campina_roma"]
SL = SUELO["bg_laboratorio"]
ST = SUELO["bg_taller_roma"]


def muro(d, x=540, y=1000, ancho=1200, keys=None, fases=None, z=0.4):
    """Muro romano con su grieta. fases = (t_a, t_b, t_c, t_blanca): cuándo aparece cada tramo de la grieta y cuándo se cierra (None = no)."""
    k = list(keys or [])
    els = [OB("muro_romano", x, y, ancho, z=z, keys=list(k))]
    if fases:
        ta, tb, tc, tw = fases
        for nm, t0, t1 in (("grieta_a", ta, tb), ("grieta_b", tb, tc), ("grieta_c", tc, None)):
            if t0 is None:
                continue
            ks = [{"t": 0, "op": 0}, {"t": t0, "op": 0}, {"t": t0 + 0.02, "op": 1}]
            if t1 is not None:
                ks += [{"t": t1 + 0.02, "op": 1}, {"t": t1 + 0.04, "op": 0}]
            elif tw is not None:
                ks += [{"t": tw + 0.3, "op": 1}, {"t": tw + 0.5, "op": 0}]
            els.append(OB(nm, x, y, ancho, z=z + 0.01, keys=list(k) + ks))
        if tw is not None:
            els.append(OB("grieta_blanca", x, y, ancho, z=z + 0.02, keys=list(k) + [{"t": 0, "op": 0}, {"t": tw, "op": 0}, {"t": tw + 0.4, "op": 1}]))
    return els


@v.plano(0, "gancho: una grieta recorre un muro romano y enseguida se rellena de blanco ella sola")
def _(d):
    return P(PIEDRA, muro(d, 540, 1000, 1250, keys=[{"t": 0, "escala": 1.06}, {"t": d, "escala": 1.0, "ease": "suave"}], fases=(0.0, 0.25, 0.5, max(0.9, d * 0.6))),
             cam(1.1, 1.0, (540, 1000), temblor=3), vineta=0.4, sfx=[(0.0, "golpe", -12), (0.3, "zap", -18), (max(0.9, d * 0.6), "brillo", -16)])


@v.plano(4, "su hormigón se curaba solo: la grieta blanca brilla, cerrada")
def _(d):
    r = random.Random(4)
    els = muro(d, 540, 1000, 1250, fases=(None, None, None, 0.0))
    for i in range(6):
        x, y = r.uniform(300, 780), r.uniform(600, 1400)
        els.append(brillo(x, y, 60, "#ffffff", 0.8, 0.5, keys=[{"t": 0, "op": 0}, {"t": 0.15 + i * 0.12, "op": 0}, {"t": 0.3 + i * 0.12, "op": 1}, {"t": 0.6 + i * 0.12, "op": 0}]))
    return P(PIEDRA, els, cam(1.3, 1.4, (520, 900)), "corte", hud=[cap(0.2, d - 0.05, "SE CURA SOLO", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.15, "brillo", -16)])


@v.plano(9, "el Panteón lleva en pie: el Panteón en la luz de la tarde")
def _(d):
    return P(CAMPO, [BG("bg_campina_roma"), BANDA(), PZ("panteon", 540, SC, 760, z=0.5, keys=aparece(0.0, 0.35))],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.25, d - 0.05, "PANTEÓN", "#141414", "#ffffffe6", 120, y=600)], sfx=[(0.05, "golpe", -16)])


@v.plano(14, "casi dos mil años: los años corren sobre el Panteón")
def _(d):
    return P(CAMPO, [BG("bg_campina_roma"), BANDA(), PZ("panteon", 540, SC, 760, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}])],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 2000, max(0.6, d * 0.6), " AÑOS", tam=120, color="#141414", capsula="#ffd23fe6", y=600, contar_prefijo="≈")], sfx=[(0.05, "subida", -18)])


@v.plano(18, "con la cúpula de hormigón: se marca la cúpula")
def _(d):
    return P(CAMPO, [BG("bg_campina_roma"), BANDA(), PZ("panteon", 540, SC, 1000, z=0.5), senala(540, 790, 0.15, d - 0.05, 250, ORO)],
             cam(1.15, 1.25, (540, 900)), "corte", hud=[cap(0.2, d - 0.05, "CÚPULA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.15, "ding", -18)])


@v.plano(23, "sin armar, la más grande del mundo: un hierro de armadura se tacha y la cúpula sube al primer puesto")
def _(d):
    return P(CAMPO, [BG("bg_campina_roma"), BANDA(), PZ("panteon", 540, SC, 1000, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                     brillo(540, 790, 380, "#ffe08a", 0.5, 0.5, keys=[{"t": 0, "op": 0}, {"t": 0.4, "op": 1}]),
                     OB("trofeo", 860, 1000, 240, z=0.6, keys=aparece(0.5, 0.35))],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[cap(0.1, d - 0.05, "LA MÁS GRANDE", "#141414", "#ffd23fe6", 100, y=600)],
             sfx=[(0.5, "ding", -16)])


@v.plano(29, "y algunos acueductos todavía llevan agua a Roma: el acueducto con el agua corriendo arriba")
def _(d):
    r = random.Random(9)
    els = [BG("bg_campina_roma"), BANDA(), OB("acueducto", 540, 1100, 1500, z=0.5, keys=[{"t": 0, "x": 600}, {"t": d, "x": 480, "ease": "lineal"}])]
    for i in range(7):
        t0 = r.uniform(0, 0.6)
        els.append(brillo(0, 0, 26, "#bfe8ff", 0.8, 0.55, keys=[{"t": 0, "x": -200 + i * 180, "y": 862}, {"t": d, "x": 300 + i * 180 + 400, "y": 862, "ease": "lineal"}]))
    els.append(flecha([[100, 800], [980, 800]], 0.1, min(0.9, d * 0.5), CIAN, 10, z=0.6))
    return P(CAMPO, els, cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "TODAVÍA", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "agua", -18)])


@v.plano(37, "¿por qué duran tanto?: una lupa recorre el muro")
def _(d):
    return P(PIEDRA, muro(d, 540, 1000, 1250) + [OB("lupa", 540, 1100, 560, z=0.6, keys=[{"t": 0, "x": 300, "y": 1300, "rot": -15}, {"t": d, "x": 720, "y": 950, "rot": 10, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¿POR QUÉ?", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "roce", -18)])


@v.plano(41, "en ese hormigón hay unas piedrecitas blancas: el corte del hormigón y las piedrecitas que se marcan")
def _(d):
    return P(OSC, [BG("bg_taller_roma"), OB("hormigon_corte", 540, 1100, 860, z=0.5, keys=aparece(0.0, 0.3)),
                   senala(540 + (250 - 450) * 0.955, 1100 + (300 - 450) * 0.955, 0.4, d - 0.05, 70, ORO),
                   senala(540 + (480 - 450) * 0.955, 1100 + (560 - 450) * 0.955, 0.55, d - 0.05, 80, ORO),
                   senala(540 + (720 - 450) * 0.955, 1100 + (640 - 450) * 0.955, 0.7, d - 0.05, 65, ORO)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "PIEDRECITAS", "#141414", "#ffffffe6", 110, y=600)], sfx=[(0.4, "pop", -20), (0.55, "pop", -20), (0.7, "pop", -20)])


@v.plano(48, "de cal: una piedrecita bajo la lupa, enorme y blanca")
def _(d):
    return P(OSC, [BG("bg_taller_roma"), OB("clasto_lupa", 540, 1100, 820, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": 8}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.03, d - 0.03, "CAL", "#141414", "#ffffffe6", 140, y=600)], sfx=[(0.05, "golpe", -16)])


@v.plano(50, "de unos milímetros: una regla junto a la piedrecita")
def _(d):
    return P(OSC, [BG("bg_taller_roma"), OB("hormigon_corte", 540, 1100, 860, z=0.45),
                   OB("regla_en", 540, 1420, 700, z=0.55, keys=[{"t": 0, "y": 1600}, {"t": 0.35, "y": 1380, "ease": "salida"}]), senala(540 + 30 * 0.955, 1100 + 110 * 0.955, 0.2, d - 0.05, 80, CIAN)],
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.1, d - 0.05, "MILÍMETROS", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.2, "tic", -18)])


@v.plano(53, "durante siglos se pensó que eran un fallo: sello rojo de «¿fallo?» sobre el hormigón")
def _(d):
    return P(OSC, [BG("bg_taller_roma"), OB("hormigon_corte", 540, 1100, 860, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}])],
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[{**rotulo(0.3, d - 0.05, "¿FALLO?", tam=150, color="#ffffff", capsula="#ff3d3de6", y=1100), "rot": -10}], sfx=[(0.3, "golpe", -14)])


@v.plano(61, "mezcla mal hecha: en la artesa, terrones de cal sin deshacer")
def _(d):
    return P(TALLER, [BG("bg_taller_roma"), PZ("artesa_cal", 540, ST, 880, z=0.5, keys=[{"t": 0, "rot": -2}, {"t": 0.2, "rot": 2}, {"t": 0.4, "rot": 0}])] + tacha(540, 1180, 0.35, 140),
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "MAL HECHA", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.35, "zap", -16)])


@v.plano(64, "pero en dos mil veintitrés, un equipo del Instituto Tecnológico de Massachusetts: el laboratorio con dos investigadores y una probeta")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), BANDA(), PZ("investigadora", 300, SL + 300, 560, z=0.45), PZ("voluntario_5", 800, SL + 300, 570, z=0.45),
                   PZ("muestra_a", 540, SL, 330, z=0.55, keys=aparece(0.3, 0.35))],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2023, max(0.6, d * 0.3), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=650),
                  contexto(0.6, d - 0.05, "MASSACHUSETTS")], sfx=[(0.1, "pop", -18)])


@v.plano(76, "descubrió que eran a propósito: las piedrecitas se encienden en verde")
def _(d):
    els = [BG("bg_taller_roma"), OB("hormigon_corte", 540, 1100, 860, z=0.45)]
    for i, (cx, cy) in enumerate(((250, 300), (620, 230), (480, 560), (180, 650), (720, 640))):
        x, y = 540 + (cx - 450) * 0.955, 1100 + (cy - 450) * 0.955
        els.append(brillo(x, y, 90, LIMA, 0.7, 0.5, keys=[{"t": 0, "op": 0}, {"t": 0.15 + i * 0.1, "op": 0}, {"t": 0.3 + i * 0.1, "op": 1}]))
    return P(OSC, els, cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "A PROPÓSITO", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.2, "ding", -16)])


@v.plano(81, "los romanos mezclaban cal viva: un obrero romano junto a la artesa llena de cal")
def _(d):
    return P(TALLER, [BG("bg_taller_roma"), PZ("lavandero", 250, ST, 720, z=0.5, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 2}]),
                      PZ("artesa_cal", 650, ST + 10, 560, z=0.55, keys=aparece(0.1, 0.35))],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.25, d - 0.05, "CAL VIVA", "#141414", "#ffffffe6", 120, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(86, "que se calienta muchísimo al tocar el agua: cae agua en la cal y sale vapor, todo se pone al rojo")
def _(d):
    t = min(0.55, d * 0.3)
    return P(TALLER, [BG("bg_taller_roma"), PZ("artesa_cal", 540, ST, 900, z=0.5, keys=tiembla(540, ST - 450 + 25 / 520 * 900, t, d, 3, 0.08)),
                      OB("gota", 540, 700, 90, z=0.6, keys=[{"t": 0, "y": 600, "op": 1}, {"t": t, "y": 1080, "ease": "entrada"}, {"t": t + 0.02, "op": 0}]),
                      brillo(540, 1150, 420, "#ff6a2a", 0.7, 0.45, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.3, "op": 1}], pulso=[0.15, 0.4])]
             + [{**e, "keys": e["keys"] + [{"t": 0, "op": 0}, {"t": t, "op": 0}]} for e in flip(["vapor_a", "vapor_b"], d, 5, base=lambda n: OB(n, 540, 820, 600, z=0.55, keys=[]))],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(t, d - 0.05, "¡QUEMA!", "#ffffff", "#ff3d3de6", 130, y=560)], sfx=[(t, "agua", -16), (t + 0.1, "rumor", -16)])


@v.plano(94, "esas piedrecitas quedaban dentro como una reserva: las piedrecitas laten dentro del hormigón")
def _(d):
    els = [BG("bg_taller_roma"), OB("hormigon_corte", 540, 1100, 860, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}])]
    for i, (cx, cy) in enumerate(((250, 300), (620, 230), (480, 560), (180, 650), (720, 640))):
        x, y = 540 + (cx - 450) * 0.955, 1100 + (cy - 450) * 0.955
        els.append(brillo(x, y, 80, "#ffffff", 0.6, 0.5, pulso=[0.3, 0.8 + i * 0.1]))
    return P(OSC, els, cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.25, d - 0.05, "RESERVA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.2, "brillo", -18)])


def seccion(d, fase_ini="a", cambios=(), keys=None):
    """El corte de la grieta: empieza en `fase_ini` y pasa a otras fases en los tiempos de `cambios` [(t, 'b'), …]."""
    fases = [(0.0, fase_ini)] + list(cambios)
    els = [BG("bg_taller_roma")]
    for i, (t0, f) in enumerate(fases):
        t1 = fases[i + 1][0] if i + 1 < len(fases) else None
        ks = [{"t": 0, "op": 1 if t0 == 0 else 0}]
        if t0 > 0:
            ks += [{"t": t0, "op": 0}, {"t": t0 + 0.25, "op": 1}]
        if t1 is not None:
            ks += [{"t": t1 + 0.25, "op": 1}, {"t": t1 + 0.3, "op": 0}]
        els.append(OB("seccion_" + f, 540, 1080, 820, z=0.45 + i * 0.01, keys=list(keys or []) + ks))
    return els


@v.plano(101, "¿y cuando sale una grieta?: la grieta se abre en el corte de hormigón")
def _(d):
    return P(OSC, seccion(d, "a", keys=[{"t": 0, "ex": 0.94}, {"t": 0.3, "ex": 1.0, "ease": "golpe"}]), cam(1.0, 1.05, (540, 1080), temblor=3), "corte",
             hud=[cap(0.2, d - 0.05, "¿GRIETA?", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.05, "golpe", -12)])


@v.plano(106, "entra el agua: el agua baja por la grieta")
def _(d):
    return P(OSC, seccion(d, "a", [(0.1, "b")]) + [flecha([[540, 600], [520, 730], [570, 850], [530, 970], [575, 1080]], 0.05, min(0.6, d * 0.6), CIAN, 12, z=0.6)],
             cam(1.0, 1.05, (500, 1000)), "corte", hud=[cap(0.15, d - 0.05, "AGUA", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(0.1, "agua", -16)])


@v.plano(109, "llega a la cal: la piedrecita de cal se marca mientras el agua la toca")
def _(d):
    return P(OSC, seccion(d, "b") + [senala(670, 1110, 0.1, d - 0.05, 120, ORO)],
             cam(1.2, 1.3, (600, 1100)), "corte", hud=[cap(0.15, d - 0.05, "CAL", "#141414", "#ffffffe6", 130, y=600)], sfx=[(0.1, "ding", -18)])


@v.plano(113, "y se forma un mineral que la tapa: el mineral blanco crece y sella la grieta")
def _(d):
    t = min(0.5, d * 0.3)
    return P(OSC, seccion(d, "b", [(t, "c")]) + [brillo(530, 1000, 300, "#ffffff", 0.5, 0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.4, "op": 1}, {"t": d, "op": 0.3}])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(t, d - 0.05, "MINERAL", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(t, "brillo", -14)])


@v.plano(121, "lo probaron, rompieron muestras: la probeta cae en la mesa y se parte")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), BANDA(), PZ("muestra_a", 540, SL, 620, z=0.5, keys=cae(0.0, min(0.6, d * 0.4), 700, SL - 310 + 25 / 760 * 620))],
             cam(1.0, 1.05, (540, 1100), temblor=2), "corte", hud=[cap(0.3, d - 0.05, "ROTAS", "#ffffff", "#ff3d3de6", 130, y=600)], sfx=[(min(0.45, d * 0.3), "golpe", -12)])


@v.plano(125, "hicieron pasar agua: gotas que caen por encima de la probeta partida")
def _(d):
    els = [BG("bg_laboratorio"), BANDA(), PZ("muestra_a", 540, SL, 620, z=0.5)]
    for i in range(4):
        t0 = i * 0.25
        els.append(OB("gota", 470 + i * 40, 600, 50, z=0.6, keys=[{"t": 0, "op": 0}, {"t": t0, "op": 1, "y": 560}, {"t": t0 + 0.45, "y": 790, "ease": "entrada"}, {"t": t0 + 0.47, "op": 0}]))
    return P(LAB, els, cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "AGUA", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.3, "burbuja", -18), (0.6, "burbuja", -18)])


@v.plano(129, "y en dos semanas: el taco del calendario pasa hojas")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), BANDA(), PZ("calendario_taco", 540, SL, 520, z=0.5, keys=late(0.1, 4, 0.05, 0.22)), PZ("muestra_a", 860, SL, 300, z=0.5)],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 14, max(0.5, d * 0.6), " DÍAS", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "tictac", -22, {"dur": 0.9})])


@v.plano(132, "las grietas se habían cerrado: la grieta oscura de la probeta se vuelve blanca")
def _(d):
    t = min(0.6, d * 0.35)
    return P(LAB, [BG("bg_laboratorio"), BANDA(), PZ("muestra_a", 540, SL, 680, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.35, "op": 0}]),
                   PZ("muestra_b", 540, SL, 680, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.35, "op": 1}]),
                   brillo(540, 1010, 280, "#ffffff", 0.5, 0.55, keys=[{"t": 0, "op": 0}, {"t": t + 0.2, "op": 0}, {"t": t + 0.5, "op": 1}, {"t": d, "op": 0.2}])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(t, d - 0.05, "CERRADAS", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(t, "brillo", -14)])


@v.plano(137, "las que no tenían cal viva, nunca: la otra probeta sigue partida y gotea")
def _(d):
    els = [BG("bg_laboratorio"), BANDA(), PZ("muestra_b", 300, SL, 520, z=0.5), PZ("muestra_c", 780, SL, 520, z=0.5)]
    for i in range(3):
        els.append(OB("gota", 790 + (i % 2) * 40, 1330, 30, z=0.6, keys=[{"t": 0, "op": 0}, {"t": 0.2 + i * 0.4, "op": 1, "y": 1300}, {"t": 0.5 + i * 0.4, "y": 1380, "ease": "entrada"}, {"t": 0.52 + i * 0.4, "op": 0}]))
    return P(LAB, els + tacha(780, 1080, 0.5, 120), cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[cap(0.3, d - 0.05, "NUNCA", "#ffffff", "#ff3d3de6", 130, y=600)], sfx=[(0.5, "zap", -16)])


@v.plano(144, "¿construirías tu casa así? (bucle): una casa moderna de hormigón y, detrás, la grieta del muro romano que se cierra")
def _(d):
    return P(CAMPO, [BG("bg_campina_roma"), BANDA(), PZ("casa_hormigon", 540, SC, 900, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.4, "escala": 1.0}, {"t": d, "escala": 1.04}])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "¿TU CASA?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.05, "pop", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v)
v.construir("2026-12-05-tarde-03-hormigon-romano-se-cura", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1353, "db": -13},
            claves=["Roma", "truco", "hormigón", "curaba", "solo", "Panteón", "dos", "mil", "años", "cúpula", "armar", "grande", "acueductos",
                    "agua", "piedrecitas", "blancas", "cal", "milímetros", "fallo", "veintitrés", "Massachusetts", "propósito", "viva",
                    "calienta", "reserva", "grieta", "mineral", "tapa", "semanas", "cerrado", "nunca", "casa"],
            ep_extra={"sfx_bajo_voz": True})
