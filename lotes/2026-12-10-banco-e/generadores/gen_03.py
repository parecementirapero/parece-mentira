"""03 · Adivina qué significa OK (nació de una broma de periódico en Boston, 1839) — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-e.
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210e as C  # noqa: E402
from comun_1210e import *  # noqa: E402,F401,F403
import ilus_1210e  # noqa: E402

SVG = ilus_1210e.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
TALLER = ["#3a2414", "#140a04"]
CALLE = ["#8ac4ec", "#d8ecf8"]
NEGRO = ["#02030a", "#0a1030"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SI = C.SUELO["bg_imprenta"]
SCA = C.SUELO["bg_calle_1839"]
SG = C.SUELO["bg_granja"]


def tipos(d, y=1120, ancho=440, t0=0.0, sep=250, z=0.5, golpe=True):
    """Los dos tipos de imprenta, O y K, que caen uno detrás de otro y rebotan; salpica tinta."""
    ta, tb = t0 + 0.3, t0 + 0.5
    els = [OB("tipo_o", 540 - sep, y, ancho, z=z, keys=cae(t0, ta, y - 420, y)),
           OB("tipo_k", 540 + sep, y, ancho, z=z + 0.01, keys=cae(t0 + 0.18, tb, y - 420, y))]
    if golpe:
        els += [onda(540 - sep, y - ancho * 0.25, ta, 260, ORO, 0.5, ey=0.4), onda(540 + sep, y - ancho * 0.25, tb, 260, ORO, 0.5, ey=0.4)]
    return els


@v.plano(0, "gancho (reto): dos tipos de imprenta enormes, la O y la K, caen de golpe en el taller y salpican")
def _(d):
    return P(TALLER, [BG("bg_imprenta")] + tipos(d, 1200, 480, 0.0, 240) + [brillo(540, 1000, 500, "#ffd890", 0.3, 0.3)],
             cam(1.15, 1.0, (540, 1150)), vineta=0.45, sfx=[(0.25, "golpe", -10), (0.45, "golpe", -11), (0.05, "whoosh", -16)])


@v.plano(4, "nació como una broma: dos periodistas jóvenes se ríen a carcajadas")
def _(d):
    return P(TALLER, [BG("bg_imprenta"), OB("per1_rie", 330, 1200, 700, z=0.5, keys=aparece(0.0, 0.3) + late(0.3, 3, 0.04, 0.3)),
                      OB("per2_rie", 760, 1230, 700, z=0.51, keys=aparece(0.12, 0.3) + late(0.45, 3, 0.04, 0.3))],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "UNA BROMA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.2, "pop", -18)])


@v.plano(8, "lo dices a diario: un móvil vibra con un mensaje que dice OK")
def _(d):
    return P(["#141428", "#06060e"], [BG("bg_dormitorio"), OB("telefono_movil", 540, 1100, 520, z=0.5, keys=vibra(0.1, 0.5, 540, 8, 0.05))],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[rotulo(0.2, d - 0.05, "OK", tam=150, color="#ffffff", capsula="#2a9d4ae6", y=1020)], sfx=[(0.1, "pop", -14)])


@v.plano(14, "se entiende en medio mundo: la Tierra gira y salen globos de OK por todas partes")
def _(d):
    els = [BG("bg_via_lactea"), OB("tierra_azul", 540, 1150, 720, z=0.45, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 20}])]
    hud = []
    for i, (x, y) in enumerate(((240, 860), (820, 900), (290, 1190), (800, 1170), (560, 800))):
        hud.append(rotulo(0.08 + i * 0.12, d - 0.05, "OK", tam=70, color="#141414", capsula=[ORO, CIAN, LIMA, MAG, "#ffffff"][i] + "e6", y=y, x=x, sin_pop=i > 0))
    return P(NEGRO, els, cam(1.0, 1.05, (540, 1100)), "corte", hud=hud, sfx=[(0.2 + i * 0.12, "pop", -26) for i in range(1, 5)])


@v.plano(18, "Boston, Estados Unidos: calle de ladrillo de 1839; el mapa con un punto en la costa")
def _(d):
    return P(CALLE, [BG("bg_calle_1839"), OB("mapa_eeuu", 760, 920, 420, z=0.6, keys=aparece(0.05, 0.3)),
                     senala(760 + 175, 920 - 60, 0.3, d - 0.05, 40, ROJO),
                     PZ("per1_pie", 260, SCA + 20, 560, z=0.5, keys=[{"t": 0, "x": 200}, {"t": d, "x": 300, "ease": "lineal"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "BOSTON", "#ffffff", "#c0392be6", 130, y=600)], sfx=[(0.3, "ding", -18)])


@v.plano(21, "mil ochocientos treinta y nueve: la misma calle, con farolas, el año corre")
def _(d):
    return P(CALLE, [BG("bg_calle_1839"), PZ("per2_pie", 760, SCA + 20, 560, z=0.5, keys=[{"t": 0, "x": 820}, {"t": d, "x": 720, "ease": "lineal"}]),
                     PZ("per3_pie", 360, SCA + 30, 600, z=0.51, keys=aparece(0.05, 0.3))],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.05, d - 0.05, 1800, 1839, max(0.6, d * 0.55), "", miles=False, tam=150, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "tic", -18)])


@v.plano(26, "entre los periodistas jóvenes: tres periodistas en el taller de imprenta")
def _(d):
    els = [BG("bg_imprenta"), PZ("imprenta_a", 820, SI + 20, 640, z=0.4)]
    for i, (p, x) in enumerate((("per1_pie", 180), ("per2_pie", 400), ("per3_pie", 600))):
        els.append(PZ(p, x, SI + 30, 640, z=0.5 + i * 0.01, keys=aparece(0.05 + i * 0.12, 0.3)))
    return P(TALLER, els, cam(1.0, 1.05, (520, 1200)), "corte", hud=[cap(0.08, d - 0.05, "PERIODISTAS", "#141414", "#ffd23fe6", 110, y=600)],
             sfx=[(0.05, "pop", -20), (0.17, "pop", -20), (0.29, "pop", -20)])


@v.plano(30, "se puso de moda abreviar palabras mal escritas a propósito: la pluma escribe y aparecen tachones")
def _(d):
    return P(TALLER, [BG("bg_imprenta"), OB("periodico_1839", 540, 1120, 640, z=0.45, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": -1}]),
                      OB("pluma_tintero", 860, 1240, 300, z=0.55, keys=[{"t": 0, "rot": -6}, {"t": d, "rot": 4, "ease": "suave"}])]
             + tacha(430, 1000, 0.5, 60) + tacha(600, 1180, 0.8, 50),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "DE MODA", "#ffffff", "#ff3df2e6", 120, y=600)], sfx=[(0.3, "roce", -16), (0.6, "roce", -18)])


@v.plano(40, "en inglés, «todo correcto» se dice «all correct»: las dos frases una encima de otra")
def _(d):
    return P(["#f4ecd6", "#d8c8a0"], [BG("bg_patio_1839"), OB("pergamino", 540, 1150, 560, z=0.4, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": -2}]),
                                     flecha([[540, 930], [540, 1040]], 0.4, 0.7, ORO, 10, z=0.6)],
             cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[rotulo(0.05, d - 0.05, "TODO CORRECTO", tam=80, color="#141414", capsula="#ffd23fe6", y=840),
                  rotulo(0.5, d - 0.05, "ALL CORRECT", tam=90, color="#ffffff", capsula="#2a4a8ae6", y=1140)], sfx=[(0.05, "pop", -18), (0.5, "pop", -16)])


@v.plano(48, "ellos lo escribían con faltas: «oll korrect», con la O y la K señaladas en rojo")
def _(d):
    return P(["#f4ecd6", "#d8c8a0"], [BG("bg_patio_1839"), OB("pergamino", 540, 1150, 560, z=0.4, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 1}]),
                                     OB("pluma_tintero", 860, 1300, 280, z=0.55, keys=[{"t": 0, "rot": -8}, {"t": d, "rot": 6}])]
             + tacha(540, 900, 0.15, 70),
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[rotulo(0.05, d - 0.05, "ALL CORRECT", tam=70, color="#ffffff", capsula="#2a4a8ae6", y=900),
                  rotulo(0.4, d - 0.05, "OLL KORRECT", tam=100, color="#ffffff", capsula="#c0392be6", y=1150)], sfx=[(0.15, "zap", -16), (0.4, "pop", -14)])


@v.plano(55, "O, K: los dos tipos de imprenta caen en primer plano")
def _(d):
    return P(TALLER, [BG("bg_imprenta")] + tipos(d, 1100, 420, 0.0, 230),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.05, d - 0.03, "O.K.", "#141414", "#ffd23fe6", 150, y=600)], sfx=[(0.3, "golpe", -12), (0.5, "golpe", -12)])


@v.plano(57, "el veintitrés de marzo: la hoja del calendario cae")
def _(d):
    return P(TALLER, [BG("bg_imprenta"), OB("calendario_hoja", 540, 1120, 520, z=0.5, keys=cae(0.0, 0.35, 500, 1120))],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "23 DE MARZO", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.3, "golpe", -16)])


@v.plano(61, "un periódico de Boston lo publicó: la prensa baja y sube imprimiendo")
def _(d):
    return P(TALLER, [BG("bg_imprenta")] + flip(["imprenta_a", "imprenta_b"], d, 2.4, base=lambda n: PZ(n, 540, SI + 20, 1000, z=0.5))
             + [PZ("per2_pie", 940, SI + 30, 640, z=0.55)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "IMPRESO", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.42, "golpe", -14), (1.25, "golpe", -14), (2.08, "golpe", -14)])


@v.plano(67, "en una burla contra otro periódico: el periódico llega volando y se ve la broma resaltada")
def _(d):
    t = min(0.5, d * 0.35)
    return P(TALLER, [BG("bg_imprenta"), OB("periodico_1839", 540, 1100, 760, z=0.5, keys=[{"t": 0, "x": 1400, "rot": 30}, {"t": t, "x": 540, "rot": -2, "ease": "salida"}]),
                      senala(540 - 88 * 760 / 700, 1100 + 80 * 760 / 700, t + 0.1, d - 0.05, 110, ROJO)],
             cam(1.0, 1.06, (540, 1100)), "corte",
             hud=[cap(t, d - 0.05, "UNA BURLA", "#ffffff", "#c0392be6", 120, y=600),
                  rotulo(t + 0.2, d - 0.05, "o.k.", tam=60, color="#141414", capsula="#ffe680e6", y=1187, x=445)], sfx=[(0.05, "whoosh", -14), (t, "golpe", -16)])


@v.plano(73, "la moda pasó enseguida: los periódicos se apilan, amarillean y se van")
def _(d):
    els = [BG("bg_imprenta")]
    for i in range(3):
        els.append(OB("periodico_1839", 420 + i * 120, 1150 - i * 30, 520, z=0.45 + i * 0.01,
                      keys=[{"t": 0, "rot": -8 + i * 6, "op": 1}, {"t": 0.3 + i * 0.15, "op": 1}, {"t": 0.8 + i * 0.15, "op": 0, "y": 1500, "ease": "entrada"}]))
    return P(TALLER, els, cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "PASÓ DE MODA", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.4, "roce", -18)])


@v.plano(77, "¿por qué sobrevivió el OK?: los dos tipos solos en la oscuridad, con un foco encima")
def _(d):
    return P(["#0a0604", "#000000"], [BG("bg_negro_cueva"), brillo(540, 1150, 520, "#ffd890", 0.5, 0.3)] + tipos(d, 1150, 400, 0.0, 220, golpe=False),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.05, d - 0.05, "¿POR QUÉ?", "#ffffff", "#ff3df2e6", 130, y=600)], sfx=[(0.3, "golpe", -16)], energia=0.4)


@v.plano(82, "por unas elecciones: guirnaldas de banderines y un candidato saluda en la calle")
def _(d):
    return P(CALLE, [BG("bg_calle_1839"), OB("guirnalda", 540, 820, 1080, z=0.4, keys=[{"t": 0, "y": 700}, {"t": 0.3, "y": 820, "ease": "rebote"}]),
                     PZ("cand_saluda", 540, SCA + 20, 760, z=0.5, keys=aparece(0.05, 0.3))],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "ELECCIONES", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(85, "en mil ochocientos cuarenta: el año corre sobre la calle de campaña")
def _(d):
    return P(CALLE, [BG("bg_calle_1839"), OB("guirnalda", 540, 820, 1080, z=0.4, keys=[{"t": 0, "rot": -1}, {"t": d, "rot": 1}]),
                     PZ("per1_vitorea", 300, SCA + 30, 620, z=0.5, keys=aparece(0.05, 0.3)), PZ("per3_vitorea", 780, SCA + 30, 620, z=0.5, keys=aparece(0.15, 0.3))],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.05, d - 0.05, 1830, 1840, max(0.5, d * 0.5), "", miles=False, tam=150, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "tic", -18)])


@v.plano(89, "el presidente Martin Van Buren quería repetir: el retrato del presidente (genérico) y una flecha que da la vuelta")
def _(d):
    return P(CALLE, [BG("bg_patio_1839"), OB("cand_cara", 540, 1200, 900, z=0.5, keys=[{"t": 0, "escala": 1.05}, {"t": d, "escala": 1.0, "ease": "suave"}]),
                     flecha([[860, 1000], [960, 820], [860, 680]], 0.3, 0.8, ORO, 12, z=0.6)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "PRESIDENTE", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.3, "whoosh", -18)])


@v.plano(96, "le llamaban Old Kinderhook, por su pueblo natal: un pueblo de granjas y las iniciales que se iluminan")
def _(d):
    return P(CALLE, [BG("bg_granja"), OB("cand_cara", 800, 1240, 520, z=0.5, keys=aparece(0.0, 0.3))],
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[rotulo(0.05, d - 0.05, "OLD KINDERHOOK", tam=80, color="#141414", capsula="#ffd23fe6", y=800),
                  rotulo(0.6, d - 0.05, "O.K.", tam=130, color="#ffffff", capsula="#2a4a8ae6", y=980, x=330)], sfx=[(0.05, "pop", -18), (0.6, "ding", -14)])


@v.plano(104, "y sus seguidores montaron clubes OK: gente vitorea bajo una pancarta con OK")
def _(d):
    return P(CALLE, [BG("bg_calle_1839"), OB("guirnalda", 540, 740, 1080, z=0.35),
                     OB("pancarta_ok", 540, 1000, 800, z=0.45, keys=[{"t": 0, "y": 1400, "op": 0}, {"t": 0.35, "y": 1000, "op": 1, "ease": "salida"}, {"t": d, "rot": 2}]),
                     PZ("per1_vitorea", 230, SCA + 40, 640, z=0.5, keys=late(0.4, 3, 0.04, 0.35)), PZ("per3_vitorea", 850, SCA + 40, 640, z=0.5, keys=late(0.5, 3, 0.04, 0.35)),
                     PZ("per2_pie", 540, SCA + 60, 600, z=0.52)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "CLUBES OK", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.3, "whoosh", -18), (0.5, "pop", -18)])


@v.plano(110, "por todo el país: el mapa se llena de puntos encendidos")
def _(d):
    els = [BG("bg_via_lactea"), OB("mapa_eeuu", 540, 1080, 960, z=0.4, keys=aparece(0.0, 0.3))]
    import random
    r = random.Random(7)
    for i in range(14):
        x, y = r.uniform(240, 860), r.uniform(980, 1200)
        tt = 0.1 + i * 0.05
        els.append(brillo(x, y, 30, ORO, 0.0, 0.5, keys=[{"t": 0, "op": 0}, {"t": tt, "op": 0}, {"t": tt + 0.08, "op": 0.95}]))
    return P(NEGRO, els, cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.08, d - 0.05, "TODO EL PAÍS", "#141414", "#ffd23fe6", 110, y=600)],
             sfx=[(0.1 + i * 0.1, "tic", -24) for i in range(6)])


@v.plano(114, "Van Buren perdió las elecciones: el presidente cansado y una tacha roja")
def _(d):
    t = min(0.7, d * 0.5)
    return P(["#141428", "#06060e"], [BG("bg_estudio_1800"), OB("cand_triste", 540, 1200, 880, z=0.5, keys=[{"t": 0, "y": 1180}, {"t": d, "y": 1230, "ease": "suave"}])] + tacha(540, 1000, t, 150),
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "PERDIÓ", "#ffffff", "#c0392be6", 130, y=600)], sfx=[(t, "zap", -14)], energia=0.4)


@v.plano(119, "pero el OK ganó: la pancarta sube con un trofeo y destellos")
def _(d):
    return P(CALLE, [BG("bg_calle_1839"), OB("pancarta_ok", 540, 1060, 880, z=0.45, keys=[{"t": 0, "escala": 0.7}, {"t": 0.35, "escala": 1.0, "ease": "rebote"}]),
                     OB("trofeo", 540, 760, 260, z=0.55, keys=cae(0.25, 0.6, 300, 760)), brillo(540, 760, 200, ORO, 0.6, 0.54, pulso=[0.2, 0.6])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.05, d - 0.05, "¡GANÓ!", "#141414", "#5dff8ae6", 130, y=560)], sfx=[(0.5, "ding", -12)])


@v.plano(123, "y se quedó para siempre: la Tierra con un OK enorme que late")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("tierra_azul", 540, 1150, 760, z=0.45, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 16}]), brillo(540, 1150, 420, "#6ab8ff", 0.3, 0.4)],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[cap(0.15, d - 0.05, "PARA SIEMPRE", "#141414", "#2ff3ffe6", 110, y=600),
                  rotulo(0.4, d - 0.05, "OK", tam=170, color="#ffffff", capsula="#2a9d4ae6", y=1110)], sfx=[(0.4, "pop", -14)])


@v.plano(128, "¿lo habías adivinado? (bucle): los tipos O y K caen otra vez en el taller")
def _(d):
    return P(TALLER, [BG("bg_imprenta")] + tipos(d, 1100, 500, 0.0, 260) + [brillo(540, 900, 500, "#ffd890", 0.3, 0.3)],
             cam(1.0, 1.1, (540, 1080)), "corte", sfx=[(0.25, "golpe", -12), (0.45, "golpe", -12)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1050), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(3, "micro: la O de cerca")(micro(TALLER, lambda d: [BG("bg_imprenta"), OB("tipo_o", 540, 1080, 900, z=0.5, keys=late(0.02, 1, 0.06))], sfx="golpe"))
v.plano(25, "micro: el año")(micro(CALLE, lambda d: [BG("bg_calle_1839"), PZ("per3_pie", 540, SCA + 200, 1400, z=0.5)], sfx="tic", foco=(540, 900)))
v.plano(108, "micro: la pancarta OK de cerca")(micro(CALLE, lambda d: [BG("bg_calle_1839"), OB("pancarta_ok", 540, 1000, 1500, z=0.5, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 1}])], sfx="pop"))
v.plano(118, "micro: perdió")(micro(["#141428", "#06060e"], lambda d: [BG("bg_estudio_1800"), OB("cand_triste", 540, 1200, 1200, z=0.5)] + tacha(540, 1000, 0.02, 200), sfx="zap"))

golpes(v, n=4, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-e-03-ok-1839", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1303, "db": -13},
            claves=["Adivina", "OK", "broma", "diario", "mundo", "Boston", "nueve", "periodistas", "moda", "escritas", "correcto", "correct",
                    "faltas", "korrect", "veintitrés", "marzo", "periódico", "burla", "enseguida", "elecciones", "cuarenta", "presidente",
                    "Kinderhook", "natal", "clubes", "país", "perdió", "ganó", "siempre"],
            ep_extra={"sfx_bajo_voz": True})
