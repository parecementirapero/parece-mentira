"""01 · Tu cerebro gasta un quinto de tu energía (≈2 % del peso, ≈20 W, en reposo; un examen apenas suma; glucosa; bebés) — método denso,
estilo del vídeo largo. Lote 2026-12-10-banco-k. Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210k as C  # noqa: E402
from comun_1210k import *  # noqa: E402,F401,F403
import ilus_1210k  # noqa: E402

AMB = ("#ffe6c0", (540, 700))

_P = P


def P(fondo, els, *a, **k):
    """P con ambiente: polvo de luz que deriva y una luz suave (capas de fondo que se mueven en todos los planos)."""
    return _P(fondo, list(els) + [polvo(AMB[0], 22, sem=len(els) + 3), brillo(AMB[1][0], AMB[1][1], 520, AMB[0], 0.18, 0.08, pulso=[0.1, 3.0])], *a, **k)

SVG = ilus_1210k.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#0b0f24", "#1b1340"]
CALIDO = ["#2a1a10", "#120a06"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
DORM = C.SUELO["bg_dormitorio"]


def neon(k=0):
    """Fondo de cerebro (neuronas de neón) o la cabeza en corte, alternados."""
    return [BG(("bg_cerebro", "bg_seccion_cabeza")[k % 2])]


def cerebro_luz(x, y, ancho, t0=0.0, z=0.5, keys=None):
    """Cerebro con brillo de neón que late."""
    k = keys or []
    return [brillo(x, y, ancho * 0.6, MAG, 0.6, z - 0.01, pulso=[0.35, 0.8], keys=list(k)),
            OB("cerebro_brillo", x, y, ancho, z=z, keys=list(k) + late(t0, 3, 0.04, 0.5))]


@v.plano(0, "gancho: un cerebro enorme cae sobre la báscula y rebota; la báscula apenas se mueve")
def _(d):
    return P(CALIDO, [BG("bg_cocina"), brillo(540, 1150, 520, "#fff1d8", 0.35, 0.1),
                      OB("bascula", 540, 1050, 620, z=0.4, keys=[{"t": 0, "y": 1050}, {"t": 0.42, "y": 1050}, {"t": 0.5, "y": 1062}, {"t": 0.62, "y": 1050, "ease": "rebote"}]),
                      OB("cerebro", 540, 1180, 660, z=0.55, keys=cae(0.0, 0.45, 640, 1180) + [{"t": 0, "rot": -14}, {"t": 0.45, "rot": 0}, {"t": d, "rot": 3}])],
             cam(1.08, 1.0, (540, 1050)), vineta=0.5, hud=[BANDA()], sfx=[(0.0, "whoosh", -14), (0.45, "golpe", -12), (0.5, "tic", -18)])


@v.plano(4, "y gasta un quinto de tu energía: la cabeza en corte, el cerebro se enciende y un rayo de energía sube por el cuello")
def _(d):
    return P(NEGRO, neon(1) + cerebro_luz(560, 780, 520, 0.2, keys=aparece(0.0, 0.3)) +
             [flecha([[600, 1700], [600, 1300], [580, 960]], 0.1, max(0.6, d * 0.5), ORO, 12, z=0.6)],
             cam(1.0, 1.05, (560, 950)), "corte", hud=[cap(0.3, d - 0.05, "1/5 DE TU ENERGÍA", "#141414", "#ffd23fe6", 92, y=600)],
             sfx=[(0.1, "subida", -18), (0.4, "brillo", -16)], energia=0.8)


@v.plano(11, "pesa algo más de un kilo: el cerebro en la báscula, de cerca")
def _(d):
    return P(CALIDO, [BG("bg_cocina"), OB("bascula", 540, 1050, 700, z=0.4),
                      OB("cerebro", 540, 1230, 700, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}]),
                      senala(540, 760, 0.2, d - 0.05, 160, ORO)],
             cam(1.0, 1.08, (540, 900)), "corte", hud=[BANDA(), contador(0.1, d - 0.05, 0, 1, max(0.4, d * 0.4), " KG", contar_prefijo="+", tam=120, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.2, "tic", -18)])


@v.plano(17, "alrededor del dos por ciento de tu cuerpo: una persona entera y su cerebro diminuto que brilla")
def _(d):
    return P(CALIDO, [BG("bg_ciudad"), PZ("compradora", 760, DORM, 900, z=0.5, keys=aparece(0.0, 0.3)),
                      OB("cerebro_brillo", 757, DORM - 812, 62, z=0.55, keys=late(0.4, 3, 0.15, 0.4)),
                      senala(757, DORM - 795, 0.3, d - 0.05, 70, CIAN)],
             cam(1.0, 1.04, (620, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 2, max(0.4, d * 0.4), " %", tam=130, color="#141414", capsula="#2ff3ffe6", y=600), contexto(0.5, d - 0.05, "DEL PESO DEL CUERPO")],
             sfx=[(0.3, "ding", -18)])


@v.plano(25, "y aun así, de cada cinco calorías: una tarta en cinco porciones cae en la mesa")
def _(d):
    return P(CALIDO, [BG("bg_cocina"), OB("mesa_cocina", 540, 1450, 1000, z=0.35),
                      OB("tarta_5", 540, 1060, 860, z=0.5, keys=cae(0.0, 0.4, 700, 1060))],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[BANDA(), contador(0.2, d - 0.05, 0, 5, max(0.4, d * 0.35), " PORCIONES", tam=110, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.4, "golpe", -18)])


@v.plano(33, "que gastas en reposo: alguien duerme en la cama")
def _(d):
    return P(CALIDO, [BG("bg_dormitorio"), PZ("cama_duerme", 540, DORM, 620, z=0.5),
                      OB("zzz", 700, 1100, 200, z=0.6, keys=[{"t": 0, "y": 1150, "op": 0}, {"t": 0.3, "op": 1}, {"t": d, "y": 1020}])],
             cam(1.0, 1.06, (540, 1250)), "corte", hud=[cap(0.15, d - 0.05, "EN REPOSO", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.2, "tic", -22)])


@v.plano(36, "una es para él: una porción sale volando de la tarta hacia el cerebro")
def _(d):
    t = max(0.5, d * 0.55)
    return P(CALIDO, [BG("bg_cocina"), OB("mesa_cocina", 540, 1500, 1000, z=0.35), OB("tarta_4", 380, 1200, 640, z=0.45),
                      OB("porcion", 520, 1230, 300, z=0.55, keys=lanza(0.1, t, (520, 1230), (760, 800)) + [{"t": 0.1, "rot": 0}, {"t": t, "rot": -30}, {"t": d, "rot": -30}]),
                      *cerebro_luz(780, 760, 400, t)],
             cam(1.0, 1.04, (560, 1000)), "corte", hud=[BANDA(), cap(0.2, d - 0.05, "1 DE CADA 5", "#141414", "#ff3df2e6", 110, y=560)],
             sfx=[(0.1, "whoosh", -16), (t, "mordisco", -14)])


@v.plano(40, "son unos veinte vatios: la bombilla se enciende de golpe")
def _(d):
    t = max(0.3, d * 0.25)
    return P(NEGRO, [BG("bg_ventana_invierno"), OB("bombilla_off", 540, 1000, 520, z=0.5), OB("bombilla_on", 540, 1000, 520, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.01, "op": 1}]),
                     brillo(540, 900, 520, "#ffd27a", 0.7, 0.4, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.08, "op": 1}])],
             cam(1.0, 1.06, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 20, max(0.4, d * 0.5), " W", contar_prefijo="≈", tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(t, "zap", -16)])


@v.plano(46, "lo que una bombilla de bajo consumo: la bombilla y el cerebro brillan juntos, igual de fuerte")
def _(d):
    return P(NEGRO, neon(0) + [OB("bombilla_on", 300, 1000, 380, z=0.5, keys=late(0.2, 2, 0.04, 0.5)), brillo(300, 920, 300, "#ffd27a", 0.6, 0.4)] +
             cerebro_luz(760, 1020, 420, 0.2) + [flecha([[440, 1000], [560, 1000]], 0.3, 0.6, CIAN, 8, punta=False, disc=[16, 10], z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "BAJO CONSUMO", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.3, "brillo", -18)])


@v.plano(51, "¿y en qué los gasta?: el cerebro gira despacio entre neuronas de neón")
def _(d):
    return P(NEGRO, neon(0) + cerebro_luz(540, 1050, 720, 0.1, keys=[{"t": 0, "rot": -10, "escala": 0.9}, {"t": d, "rot": 8, "escala": 1.0}]),
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "¿EN QUÉ?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(56, "sobre todo en tener sus neuronas cargadas: una neurona enorme se carga de luz")
def _(d):
    return P(NEGRO, neon(0) + [OB("neurona", 560, 1050, 1150, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": 0}, {"t": d, "rot": -4}]),
                               brillo(260, 1050, 220, MAG, 0.8, 0.45, pulso=[0.4, 0.4])],
             cam(1.0, 1.06, (500, 1050)), "corte", hud=[cap(0.2, d - 0.05, "NEURONAS", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.2, "senal", -18)])


@v.plano(63, "como pilas: una pila se carga, raya a raya")
def _(d):
    return P(NEGRO, neon(1) + C.flip(["pila_vacia", "pila_media", "pila_llena"], d, 6, base=lambda n: OB(n, 540, 1050, 420, z=0.5)) +
             [brillo(540, 1050, 360, LIMA, 0.4, 0.4, pulso=[0.3, 0.4])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "PILAS", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "tic", -18), (0.3, "tic", -18)])


@v.plano(65, "listas para disparar: el impulso recorre la neurona y estalla en las puntas")
def _(d):
    t = max(0.2, d * 0.3)
    return P(NEGRO, neon(0) + [OB("neurona", 540, 1050, 1250, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                               OB("neurona_chispa", 540, 1050, 1250, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.02, "op": 1}]),
                               brillo(990, 1050, 260, "#fff27a", 0.9, 0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.05, "op": 1}, {"t": d, "op": 0.3}])],
             cam(1.0, 1.08, (700, 1050), temblor=2), "corte", hud=[cap(t, d - 0.05, "¡ZAS!", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(t, "zap", -12)], energia=0.9)


@v.plano(68, "por eso, pensar mucho apenas suma: un chico concentrado y su cerebro que casi no cambia")
def _(d):
    return P(CALIDO, [BG("bg_oficina_gris"), OB("est_piensa", 540, 1250, 900, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                      brillo(540, 860, 170, MAG, 0.6, 0.55, pulso=[0.3, 0.6])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[BANDA(), cap(0.2, d - 0.05, "PENSAR MUCHO", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.2, "tic", -22)])


@v.plano(74, "resolver un examen difícil: la hoja del examen cae y el lápiz marca casillas")
def _(d):
    return P(CALIDO, [BG("bg_oficina_gris"), OB("examen", 540, 1080, 640, z=0.5, keys=cae(0.0, 0.35, 700, 1080) + [{"t": 0, "rot": -8}, {"t": 0.35, "rot": 3}])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[BANDA(), cap(0.15, d - 0.05, "EXAMEN DIFÍCIL", "#ffffff", "#ff3d3de6", 100, y=600)], sfx=[(0.35, "golpe", -20), (0.6, "trazo", -18)])


@v.plano(78, "gasta menos de un cinco por ciento más: dos pilas casi iguales, la del examen apenas más alta")
def _(d):
    return P(NEGRO, neon(1) + [OB("pila_llena", 340, 1080, 360, z=0.5), OB("pila_llena", 740, 1060, 380, z=0.5, keys=late(0.3, 2, 0.05, 0.4)),
                               brillo(740, 1060, 260, LIMA, 0.5, 0.4, pulso=[0.3, 0.4])],
             cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 5, max(0.4, d * 0.45), " %", contar_prefijo="< +", tam=120, color="#141414", capsula="#5dff8ae6", y=600)],
             sfx=[(0.3, "pop", -18)])


@v.plano(86, "que mirar el techo: el chico mira arriba, aburrido, y la lámpara del techo se balancea")
def _(d):
    return P(CALIDO, [BG("bg_oficina_gris"), OB("est_techo", 540, 1300, 900, z=0.5, keys=[{"t": 0, "escala": 1.04}, {"t": d, "escala": 1.0}]),
                      OB("bombilla_on", 700, 520, 180, z=0.45, anim={"balanceo": [8, 1.6]})],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[BANDA(), cap(0.2, d - 0.05, "MIRAR EL TECHO", "#141414", "#2ff3ffe6", 100, y=600)], sfx=[(0.2, "tic", -22)])


@v.plano(90, "casi todo se va en estar encendido: el cerebro brilla siempre, como una bombilla que no se apaga")
def _(d):
    return P(NEGRO, neon(0) + cerebro_luz(540, 1050, 760, 0.1) + [brillo(540, 1050, 600, MAG, 0.4, 0.3, pulso=[0.2, 1.0])],
             cam(1.0, 1.08, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "ENCENDIDO", "#141414", "#ff3df2e6", 110, y=600)], sfx=[(0.2, "rumor", -20)])


@v.plano(97, "su combustible favorito es la glucosa: granos de azúcar vuelan hacia el cerebro")
def _(d):
    els = neon(1) + cerebro_luz(560, 800, 520, 0.4)
    for i, (x0, y0) in enumerate(((140, 1500), (900, 1550), (300, 1700), (760, 1350))):
        els.append(OB("azucar", x0, y0, 220, z=0.6, keys=lanza(0.05 + i * 0.1, max(0.5, d * 0.7), (x0, y0), (560, 820)) + [{"t": d * 0.7, "op": 1}, {"t": d * 0.75, "op": 0}]))
    return P(NEGRO, els, cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "GLUCOSA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.2, "whoosh", -18), (0.6, "brillo", -18)])


@v.plano(107, "si la sangre deja de llegarle: la sangre corre por el vaso y se para")
def _(d):
    t = max(0.4, d * 0.5)
    return P(NEGRO, [BG("bg_seccion_cabeza"), OB("vaso_sangre", 540, 1080, 1250, z=0.5, keys=[{"t": 0, "x": 640}, {"t": t, "x": 470, "ease": "salida"}, {"t": d, "x": 466}])]
             + C.tacha(540, 1080, t, 130),
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "SIN SANGRE", "#ffffff", "#ff3d3de6", 110, y=600)], sfx=[(0.1, "agua", -20), (t, "golpe", -16)])


@v.plano(113, "en unos diez segundos te desmayas: el chico cierra los ojos y se inclina; cuenta atrás de diez")
def _(d):
    return P(CALIDO, [BG("bg_oficina_gris"), OB("est_desmaya", 540, 1300, 900, z=0.5, keys=[{"t": 0, "rot": 0, "x": 540}, {"t": d, "rot": 16, "x": 600, "y": 1360, "ease": "entrada"}])],
             cam(1.0, 1.06, (540, 1050)), "corte",
             hud=[BANDA(), contador(0.05, d - 0.05, 10, 0, max(0.6, d * 0.8), " S", tam=130, color="#ffffff", capsula="#ff3d3de6", y=600, sin_pop=True)],
             sfx=[(0.1, "tictac", -20), (d * 0.8, "golpe", -16)], energia=0.4)


@v.plano(119, "y en un bebé: un bebé sentado y, en su cabeza, un brillo enorme")
def _(d):
    return P(CALIDO, [BG("bg_dormitorio"), PZ("bebe", 540, DORM, 640, z=0.5, keys=aparece(0.0, 0.3)),
                      brillo(540, DORM - 520, 220, MAG, 0.8, 0.55, pulso=[0.3, 0.5])],
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "UN BEBÉ", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.2, "pop", -18)])


@v.plano(124, "el cerebro se lleva la mitad o más: media tarta vuela al brillo del bebé")
def _(d):
    return P(NEGRO, neon(0) + cerebro_luz(540, 900, 560, 0.2) +
             [OB("porcion", 260, 1400, 300, z=0.55, keys=lanza(0.1, max(0.4, d * 0.5), (260, 1450), (480, 950))),
              OB("porcion", 820, 1450, 300, z=0.55, keys=lanza(0.2, max(0.5, d * 0.6), (820, 1500), (600, 950))),
              OB("porcion", 540, 1600, 300, z=0.55, keys=lanza(0.3, max(0.6, d * 0.7), (540, 1650), (540, 950)))],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 50, max(0.4, d * 0.45), " %", contar_prefijo="≥ ", tam=130, color="#141414", capsula="#ff3df2e6", y=600)],
             sfx=[(0.1, "whoosh", -18), (0.5, "mordisco", -16)])


@v.plano(131, "¿a que no pensabas que pensar costara tan poco? (bucle): el cerebro vuelve a caer en la báscula")
def _(d):
    return P(CALIDO, [BG("bg_cocina"), brillo(540, 1150, 520, "#fff1d8", 0.35, 0.1),
                      OB("bascula", 540, 1050, 620, z=0.4),
                      OB("cerebro", 540, 1180, 660, z=0.55, keys=cae(0.1, 0.5, 640, 1180) + [{"t": 0, "rot": -14}, {"t": 0.5, "rot": 0}, {"t": d, "rot": 3}])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[BANDA(), cap(0.6, d - 0.05, "¿TAN POCO?", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.5, "golpe", -14)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(31, "micro: una porción de la tarta, de cerca")(micro(CALIDO, lambda d: [BG("bg_cocina"), OB("tarta_5", 540, 1100, 1300, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 4}])],
                                                             None, sfx="tic", foco=(640, 1150)))
v.plano(95, "micro: el cerebro encendido de cerca")(micro(NEGRO, lambda d: neon(0) + cerebro_luz(540, 1080, 900, 0.0), None, sfx="brillo", foco=(540, 1080)))
v.plano(102, "micro: un grano de glucosa gira")(micro(NEGRO, lambda d: neon(1) + [brillo(540, 1080, 400, ORO, 0.5, 0.4), OB("azucar", 540, 1080, 700, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 25}])],
                                                    None, sfx="brillo", foco=(540, 1080)))
v.plano(116, "micro: la línea del pulso se vuelve plana")(micro(NEGRO, lambda d: [BG("bg_seccion_cabeza"), OB("ecg_plano", 540, 1080, 1000, z=0.5), brillo(540, 1080, 400, ROJO, 0.4, 0.4, pulso=[0.2, 0.4])], None, sfx="senal", foco=(540, 1080)))

golpes(v, n=6, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-k-01-cerebro-energia", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1211, "db": -13},
            claves=["cerebro", "poco", "quinto", "energía", "kilo", "dos", "ciento", "cinco", "calorías", "reposo", "veinte", "vatios", "bombilla",
                    "neuronas", "pilas", "disparar", "examen", "techo", "encendido", "glucosa", "sangre", "diez", "segundos", "desmayas",
                    "bebé", "mitad", "pensar"],
            ep_extra={"sfx_bajo_voz": True})
