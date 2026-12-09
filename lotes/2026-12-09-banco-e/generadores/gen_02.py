"""02 · No es ácido láctico (el dolor muscular de días después: microrroturas e inflamación) — método denso, estilo del vídeo largo.
Lote 2026-12-09-banco-e. Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209e as C  # noqa: E402
from comun_1209e import *  # noqa: E402,F401,F403
import ilus_1209e  # noqa: E402

SVG = ilus_1209e.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
ROJO_OSC = ["#2a0608", "#1a0204"]
GYM = ["#3a4656", "#121418"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SG = C.SUELO["bg_gimnasio"]


def gym():
    return BG("bg_gimnasio")


def carne():
    return BG("bg_musculo")


def curl(x, d, alto=1150, fps=2.6, z=0.5, keys=None):
    """La persona levantando la mancuerna: dos fotogramas (abajo / arriba) alternados."""
    return flip_duro(["dep_curl_a", "dep_curl_b"], d, fps, base=lambda n: PZ(n, x, SG, alto, z=z, keys=list(keys or [])))


def dolor_brazo(x, y, t0, r=90):
    """Pulso rojo de dolor sobre el brazo."""
    return brillo(x, y, r, "#ff3d3d", 0.75, 0.6, pulso=[0.35, 0.45], keys=[{"t": 0, "op": 0}, {"t": t0, "op": 1}])


def molecula(x, y, ancho, d, keys=None, z=0.5):
    return {**OB("mol_lactico", x, y, ancho, z=z, keys=list(keys or [])), "anim": {"balanceo": [8, 1.6]}}


@v.plano(0, "gancho: la molécula de ácido láctico entra enorme girando y una X roja la tacha")
def _(d):
    t = min(0.7, d * 0.5)
    return P(ROJO_OSC, [carne(), brillo(540, 1060, 520, "#ffd23f", 0.3, 0.3, pulso=[0.1, 0.8]),
                        molecula(540, 1060, 900, d, keys=arranque(540, 1060, d, "derecha", 260, 30) + [{"t": 0, "rot": -20}, {"t": d, "rot": 8}])]
             + tacha(540, 1060, t, 300),
             cam(1.15, 1.0, (540, 1060)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (t, "golpe", -10), (t + 0.1, "zap", -16)])


@v.plano(4, "ese dolor muscular tiene otra causa: en el gimnasio, él se aprieta el brazo con cara de dolor y el brazo late en rojo")
def _(d):
    return P(GYM, [gym(), PZ("dep_dolor", 540, SG, 1150, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": 0}, {"t": d, "rot": -2}]),
                   dolor_brazo(625, 800, 0.2, 120)],
             cam(1.0, 1.08, (560, 1000)), "corte", hud=[cap(0.3, d - 0.05, "OTRA CAUSA", "#ffffff", "#ff3d3de6", 120, y=1150)],
             sfx=[(0.1, "whoosh", -16), (0.3, "golpe", -18)])


@v.plano(10, "hablo del que te da días después de hacer ejercicio: levanta la mancuerna una y otra vez")
def _(d):
    return P(GYM, [gym()] + curl(540, d), cam(1.0, 1.06, (540, 1050)), "corte", sfx=[(0.1, "golpe", -22), (0.5, "golpe", -22)])


@v.plano(15, "días después: tres hojas de calendario caen una tras otra")
def _(d):
    els = [gym(), {**PZ("dep_curl_a", 300, SG, 700, z=0.35), "op": 0.6}]
    for i, (x, y) in enumerate(((560, 860), (720, 1000), (880, 1140))):
        ti = 0.05 + i * min(0.25, d / 6)
        els.append(OB("calendario_hoja", x, y, 280, z=0.6 + i * 0.01, keys=cae(ti, ti + 0.45, y - 500, y) + [{"t": 0, "op": 0, "rot": -6 + i * 6}, {"t": ti, "op": 1}]))
    return P(GYM, els, cam(1.0, 1.05, (600, 1000)), "corte", hud=[cap(0.4, d - 0.05, "DÍAS DESPUÉS", "#141414", "#ffd23fe6", 110, y=560)],
             sfx=[(0.3, "golpe", -18), (0.55, "golpe", -18), (0.8, "golpe", -18)])


@v.plano(20, "al que en España llaman agujetas: primer plano de su cara de dolor")
def _(d):
    return P(GYM, [gym(), OB("dep_cara_dolor", 540, 1080, 1000, z=0.5, keys=[{"t": 0, "escala": 1.0, "rot": 0}, {"t": d, "escala": 1.05, "rot": 3}]),
                   brillo(760, 1380, 160, "#ff3d3d", 0.6, 0.55, pulso=[0.3, 0.5])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "«AGUJETAS»", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.2, "pop", -18)])


@v.plano(26, "el ácido láctico sí aparece cuando haces un esfuerzo fuerte: al levantar, del brazo salen bolitas amarillas")
def _(d):
    els = [gym()] + curl(540, d, fps=3.2)
    for i in range(6):
        ti = 0.15 + i * 0.18
        if ti > d - 0.2:
            break
        els.append(OB("gota_lactato", 750, 700, 100, z=0.6, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 1, "x": 750, "y": 700, "escala": 0.4},
                                                              {"t": ti + 0.6, "x": 750 + (i - 2.5) * 80, "y": 560 - (i % 2) * 90, "escala": 1.0, "ease": "salida"}]))
    return P(GYM, els, cam(1.0, 1.06, (560, 1000)), "corte", hud=[cap(0.2, d - 0.05, "ÁCIDO LÁCTICO", "#141414", "#ffd23fe6", 104, y=1150)],
             sfx=[(0.15, "pop", -20), (0.5, "pop", -20), (0.85, "pop", -20)])


@v.plano(36, "pero tu cuerpo lo limpia en menos de una hora: la sangre corre y se lleva las bolitas amarillas")
def _(d):
    els = [carne(), OB("vaso_sangre", 540, 1060, 1500, z=0.45, keys=[{"t": 0, "x": 520}, {"t": d, "x": 560}])]
    for i in range(7):
        x0 = 120 + i * 120
        els.append(OB("gota_lactato", x0, 1060 + (i % 3 - 1) * 50, 110, z=0.55,
                      keys=[{"t": 0, "x": x0, "op": 1}, {"t": d, "x": x0 + 900, "op": 0.2, "ease": "entrada"}]))
    return P(ROJO_OSC, els + [flecha([[200, 1260], [880, 1260]], 0.1, 0.6, CIAN, 8, z=0.6)], cam(1.0, 1.05, (540, 1060)), "corte",
             hud=[cap(0.15, d - 0.05, "< 1 HORA", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.05, "agua", -16), (0.4, "whoosh", -20)])


@v.plano(46, "y el dolor llega mucho más tarde: en su cuarto, al despertarse, el brazo late en rojo")
def _(d):
    return P(["#1a1e3a", "#0a0c1a"], [BG("bg_dormitorio"), OB("cama_despierta", 540, 1260, 980, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}]),
                                      brillo(560, 1140, 120, "#ff3d3d", 0.7, 0.6, pulso=[0.3, 0.5], keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 1}])],
             cam(1.0, 1.06, (540, 1180)), "corte", hud=[cap(0.2, d - 0.05, "MÁS TARDE", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.3, "golpe", -20)])


@v.plano(53, "entre 24 y 72 horas después: un contador de horas y el sol que sale y se pone")
def _(d):
    return P(["#1a1030", "#f2a860"], [BG("bg_amanecer"), OB("sol_dibujo", 540, 1200, 300, z=0.4, keys=[{"t": 0, "y": 1400}, {"t": d, "y": 980, "ease": "suave"}]),
                                      OB("calendario_hoja", 540, 1100, 360, z=0.55, keys=aparece(0.05, 0.35) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": -4}])],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 24, 72, max(0.6, d * 0.6), " H", tam=150, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.1, "tictac", -22, {"dur": 1.0})])


@v.plano(61, "entonces, ¿qué te duele?: su cara de sorpresa")
def _(d):
    return P(GYM, [gym(), OB("dep_cara_sorpresa", 540, 1080, 1000, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": 0}, {"t": d, "rot": -3}])],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "¿QUÉ DUELE?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.15, "pop", -16)])


@v.plano(65, "al hacer ejercicio, sobre todo si no estás acostumbrado: levanta la mancuerna y el brazo se enciende")
def _(d):
    return P(GYM, [gym()] + curl(540, d, fps=3.0) + [dolor_brazo(655, 760, 0.4, 100)],
             cam(1.05, 1.15, (600, 950)), "corte", hud=[cap(0.3, d - 0.05, "SIN COSTUMBRE", "#141414", "#ffd23fe6", 104, y=1150)], sfx=[(0.2, "golpe", -20)])


@v.plano(74, "se abren roturas microscópicas en las fibras del músculo: las fibras sanas se agrietan con un chispazo")
def _(d):
    t = max(0.5, d * 0.4)
    return P(ROJO_OSC, [carne(), OB("fibras", 540, 1060, 1100, z=0.45, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.05, "op": 0}]),
                        OB("fibras_rotas", 540, 1060, 1100, z=0.46, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.05, "op": 1}]),
                        senala(560, 980, t, d - 0.05, 120, ORO)],
             cam(1.0, 1.08, (540, 1060), temblor=0), "corte", hud=[cap(0.2, d - 0.05, "MICRORROTURAS", "#141414", "#ffd23fe6", 100, y=560)],
             sfx=[(t, "zap", -14), (t, "golpe", -18)])


@v.plano(80, "micro: la grieta de una fibra, muy de cerca")
def _(d):
    return P(ROJO_OSC, [carne(), OB("fibras_rotas", 540, 1060, 2400, z=0.45, keys=[{"t": 0, "x": 520}, {"t": d, "x": 560}])],
             cam(1.25, 1.4, (540, 1000)), "corte", hud=[cap(0.0, d - 0.02, "FIBRAS", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.01, "zap", -18)])


@v.plano(83, "el cuerpo manda células a repararlas: células de reparación llegan nadando a las grietas")
def _(d):
    els = [carne(), OB("fibras_rotas", 540, 1060, 1100, z=0.45)]
    for i, (p0, p1) in enumerate((((-100, 700), (520, 980)), ((1180, 1400), (600, 1180)), ((540, 1700), (420, 1120)))):
        ti = 0.05 + i * 0.2
        els.append(OB("celula_rep", p1[0], p1[1], 220, z=0.6, keys=lanza(ti, ti + 0.6, p0, p1) + [{"t": 0, "rot": 0}, {"t": d, "rot": 20}]))
    return P(ROJO_OSC, els, cam(1.0, 1.05, (540, 1060)), "corte", hud=[cap(0.3, d - 0.05, "REPARACIÓN", "#141414", "#5dff8ae6", 110, y=560)],
             sfx=[(0.1, "whoosh", -20), (0.3, "whoosh", -20), (0.5, "whoosh", -20)])


@v.plano(89, "y esa inflamación es la que duele: el músculo entero se hincha y late en rojo")
def _(d):
    return P(ROJO_OSC, [carne(), brillo(540, 1060, 520, "#ff4a2a", 0.5, 0.4, pulso=[0.3, 0.5]),
                        OB("musculo_roto", 540, 1060, 1000, z=0.5, keys=late(0.1, 4, 0.08, 0.5))],
             cam(1.0, 1.06, (540, 1060)), "corte", hud=[cap(0.2, d - 0.05, "INFLAMACIÓN", "#ffffff", "#ff3d3de6", 110, y=560)],
             sfx=[(0.1, "golpe", -18), (0.6, "golpe", -20), (1.1, "golpe", -22)])


@v.plano(96, "por eso duele más bajar una cuesta corriendo: corre cuesta abajo por el camino")
def _(d):
    return P(["#4a9ad8", "#3a6a2a"], [BG("bg_cuesta")]
             + flip_duro(["dep_corre_a", "dep_corre_b"], d, 6.0, base=lambda n: OB(n, 300, 900, 520, z=0.5, keys=[{"t": 0, "x": 240, "y": 820, "rot": 14},
                                                                                                    {"t": d, "x": 720, "y": 1220, "rot": 14, "ease": "lineal"}]))
             + [flecha([[160, 760], [520, 980]], 0.1, 0.6, ORO, 10, z=0.6)],
             cam(1.0, 1.05, (500, 1050)), "corte", hud=[cap(0.3, d - 0.05, "CUESTA ABAJO", "#141414", "#ffd23fe6", 110, y=560)],
             sfx=[(0.1, "whoosh", -20), (0.3, "golpe", -26), (0.5, "golpe", -26), (0.7, "golpe", -26)])


@v.plano(104, "que subirla: corre cuesta arriba, más tranquilo, con una marca verde")
def _(d):
    return P(["#4a9ad8", "#3a6a2a"], [BG("bg_cuesta")]
             + flip_duro(["dep_corre_a", "dep_corre_b"], d, 4.0, base=lambda n: OB(n, 700, 1200, 520, z=0.5, keys=[{"t": 0, "x": 760, "y": 1260, "rot": -14, "ex": -1},
                                                                                                      {"t": d, "x": 560, "y": 1110, "rot": -14, "ex": -1}]))
             + [brillo(660, 1180, 200, "#5dff8a", 0.35, 0.45)],
             cam(1.0, 1.05, (600, 1150)), "corte", hud=[cap(0.15, d - 0.05, "SUBIR", "#141414", "#5dff8ae6", 100, y=560)], sfx=[(0.1, "golpe", -26)])


@v.plano(106, "al frenar, el músculo se estira mientras hace fuerza: el músculo se alarga con dos flechas que tiran")
def _(d):
    t = max(0.6, d * 0.6)
    return P(ROJO_OSC, [carne(), OB("musculo", 540, 1060, 900, z=0.5, keys=[{"t": 0, "ex": 1.0, "ey": 1.0}, {"t": t, "ex": 1.22, "ey": 0.92, "ease": "suave"}]),
                        flecha([[300, 1300], [80, 1300]], 0.1, t, CIAN, 12, z=0.6), flecha([[780, 1300], [1000, 1300]], 0.1, t, CIAN, 12, z=0.6)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "SE ESTIRA", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "trazo", -18)])


@v.plano(112, "micro: hace fuerza")
def _(d):
    return P(ROJO_OSC, [carne(), OB("musculo", 540, 1060, 1300, z=0.5, keys=[{"t": 0, "ex": 1.22, "ey": 0.92}, {"t": d, "ex": 1.18, "ey": 1.0}])],
             cam(1.25, 1.4, (540, 1060), temblor=4), "corte", hud=[cap(0.0, d - 0.02, "FUERZA", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.01, "golpe", -16)])


@v.plano(115, "al repararse, el músculo se adapta: las grietas se cierran y el músculo brilla en verde")
def _(d):
    t = max(0.6, d * 0.55)
    return P(ROJO_OSC, [carne(), brillo(540, 1060, 520, "#5dff8a", 0.0, 0.4, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0.8}]),
                        OB("musculo_roto", 540, 1060, 1000, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                        OB("musculo", 540, 1060, 1000, z=0.49, keys=[{"t": t, "escala": 1.0}, {"t": t + 0.3, "escala": 1.06, "ease": "elastico"}])],
             cam(1.0, 1.05, (540, 1060)), "corte", hud=[cap(0.2, d - 0.05, "SE ADAPTA", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(t, "brillo", -16)])


@v.plano(121, "y la próxima vez dolerá menos: vuelve a levantar la mancuerna, sin dolor, con un anillo verde")
def _(d):
    return P(GYM, [gym()] + curl(540, d, fps=2.6) + [senala(560, 800, 0.2, d - 0.05, 330, LIMA)],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "DOLERÁ MENOS", "#141414", "#5dff8ae6", 104, y=1150)], sfx=[(0.2, "ding", -18)])


@v.plano(127, "¿y a ti, qué músculo te duele hoy? (bucle): la molécula enorme gira otra vez y la X vuelve")
def _(d):
    return P(ROJO_OSC, [carne(), molecula(540, 1060, 900, d, keys=[{"t": 0, "rot": 10, "escala": 0.9}, {"t": d, "rot": -6, "escala": 1.0}])] + tacha(540, 1060, max(0.3, d - 0.6), 300),
             cam(1.0, 1.12, (540, 1060)), "corte", hud=[cap(0.1, min(d - 0.05, 1.6), "¿Y A TI?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "pop", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1060), y=560, tam=130):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, tam, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(32, "micro: la mancuerna arriba, de cerca")(micro(GYM, lambda d: [gym(), PZ("dep_curl_b", 540, SG, 1150, z=0.5)], "ESFUERZO", sfx="golpe", foco=(700, 760), y=1150))
v.plano(56, "micro: 72 horas")(micro(["#1a1030", "#f2a860"], lambda d: [BG("bg_amanecer"), OB("calendario_hoja", 540, 1100, 500, z=0.55, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 2}])],
                                     "72 H", sfx="tic", foco=(540, 1100)))

golpes(v, n=7, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-e-02-no-es-acido-lactico", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1220, "db": -13},
            claves=["ácido", "láctico", "dolor", "causa", "días", "ejercicio", "agujetas", "esfuerzo", "hora", "tarde", "veinticuatro", "setenta",
                    "duele?", "acostumbrado", "roturas", "microscópicas", "fibras", "células", "inflamación", "bajar", "cuesta", "subirla", "frenar",
                    "estira", "fuerza", "adapta", "menos", "hoy?"],
            ep_extra={"sfx_bajo_voz": True})
