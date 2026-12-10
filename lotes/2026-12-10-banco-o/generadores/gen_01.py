"""01 · Tiritar es para calentarte (los músculos se contraen en ráfagas y fabrican calor; el hipotálamo como termostato) — método denso,
estilo del vídeo largo. Lote 2026-12-10-banco-o. Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210o as C  # noqa: E402
from comun_1210o import *  # noqa: E402,F401,F403
import ilus_1210o  # noqa: E402

SVG = ilus_1210o.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
FRIO = ["#1a2a44", "#0a1222"]
ROJO_OSC = ["#2a0608", "#12020a"]
CEREBRO = ["#0b0f24", "#1b1340"]
CIAN, MAG, LIMA, ORO, ROJO, NARANJA = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d", "#ff8a2a"
VENT = C.SUELO["bg_ventana_invierno"]


def nieve(sem=1):
    return polvo("#eaf6ff", 46, (0, 250, 1080, 1750), sem, "nieve")


def tiritando(x, y, ancho, d, fps=12.0, keys=None, z=0.5, amp=7):
    """La mujer envuelta en la manta, tiritando: fotogramas a/b alternados en seco + temblor rápido."""
    base = lambda n: OB(n, x, y, ancho, z=z, keys=list(keys) if keys else vibra(0.0, d, x, amp, 0.045))
    return flip(["tirita_a", "tirita_b"], d, fps, base=base)


def calor(x, y, t0, d, r=380, z=0.45):
    """Halo naranja que late (el calor que sale) y ondas que se expanden."""
    return [brillo(x, y, r, NARANJA, 0.55, z, pulso=[0.25, 0.5], keys=[{"t": 0, "op": 0}, {"t": t0, "op": 0}, {"t": t0 + 0.2, "op": 1}])] + \
        ondas(x, y, t0, d, 0.5, r1=r * 0.9, color=NARANJA, z=z + 0.01, grosor=7)


def chasquea(x, y, ancho, d, fps=14.0, z=0.5):
    """Los dientes castañeteando (abierta/cerrada en seco) con un temblor vertical."""
    return flip(["dientes_a", "dientes_b"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=[]))


@v.plano(0, "gancho: la mujer envuelta en la manta tiritando en grande, con el halo de calor que late y la nieve")
def _(d):
    els = [BG("bg_ventana_invierno"), nieve(2)] + calor(540, 1150, 0.15, d, 460, 0.4) + \
        tiritando(540, 1180, 1250, d, keys=arranque(540, 1180, d, "abajo", 220, 25)) + \
        [OB("copo_nieve", 230, 700, 150, z=0.6, keys=[{"t": 0, "rot": 0, "y": 640}, {"t": d, "rot": 90, "y": 820}]),
         OB("copo_nieve", 880, 820, 110, z=0.6, keys=[{"t": 0, "rot": 0, "y": 760}, {"t": d, "rot": -90, "y": 900}])]
    return P(FRIO, els, cam(1.12, 1.0, (540, 1080)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.15, "tic", -18), (0.4, "tic", -24), (0.2, "rumor", -24)])


@v.plano(3, "cada temblor es un músculo fabricando calor: el músculo se contrae y brilla en naranja")
def _(d):
    ks = [{"t": 0, "ex": 1.0, "ey": 1.0}]
    t = 0.1
    while t < d:
        ks += [{"t": round(t, 3), "ex": 0.9, "ey": 1.14, "ease": "salida"}, {"t": round(t + 0.12, 3), "ex": 1.0, "ey": 1.0, "ease": "suave"}]
        t += 0.24
    return P(ROJO_OSC, [BG("bg_musculo")] + calor(540, 1050, 0.3, d, 420, 0.4) + [OB("musculo", 540, 1050, 1000, z=0.5, keys=ks)],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.4, d - 0.05, "CALOR", "#141414", "#ff8a2ae6", 120, y=600)],
             sfx=[(0.1, "golpe", -20), (0.34, "golpe", -22), (0.58, "golpe", -20), (0.4, "subida", -20)])


@v.plano(10, "lo decide el hipotálamo: la cabeza en corte y el hipotálamo que se enciende")
def _(d):
    return P(CEREBRO, [BG("bg_cerebro"), OB("cabeza_hipo", 540, 960, 900, z=0.5, keys=aparece(0.0, 0.35)),
                       brillo(530, 890, 120, ORO, 0.8, 0.55, pulso=[0.3, 0.5], keys=[{"t": 0, "op": 0}, {"t": 0.4, "op": 1}]), senala(530, 890, 0.45, d - 0.05, 90, CIAN)],
             cam(1.0, 1.08, (540, 920)), "corte", hud=[amarillo(0.35, d - 0.05, "HIPOTÁLAMO", y=1130, tam=100, color=ORO)], sfx=[(0.1, "whoosh", -18), (0.45, "brillo", -16)])


@v.plano(14, "una zona del cerebro: el cerebro gira y su zona de abajo late")
def _(d):
    return P(CEREBRO, [BG("bg_cerebro"), OB("cerebro", 540, 980, 820, z=0.5, keys=[{"t": 0, "rot": -6, "escala": 0.95}, {"t": d, "rot": 4, "escala": 1.02}]),
                       brillo(560, 1130, 110, ORO, 0.8, 0.55, pulso=[0.3, 0.45])],
             cam(1.0, 1.06, (540, 1000)), "corte", sfx=[(0.1, "brillo", -20)])


@v.plano(20, "del tamaño de una almendra: la almendra cae junto al hipotálamo")
def _(d):
    return P(CEREBRO, [BG("bg_cerebro"), OB("cabeza_hipo", 540, 960, 900, z=0.45),
                       brillo(530, 890, 100, ORO, 0.7, 0.5, pulso=[0.3, 0.5]),
                       OB("almendra", 760, 1250, 300, z=0.6, keys=cae(0.05, 0.5, 700, 1250)),
                       flecha([[700, 1180], [580, 930]], 0.5, 0.8, CIAN, 7, z=0.6)],
             cam(1.0, 1.06, (600, 1050)), "corte", hud=[cap(0.1, d - 0.03, "ALMENDRA", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.3, "golpe", -18), (0.55, "trazo", -20)])


@v.plano(23, "funciona como un termostato: la aguja del termostato gira hacia el centro")
def _(d):
    return P(FRIO, [BG("bg_ventana_invierno", z=0.05), OB("termostato", 540, 1120, 760, z=0.5, keys=aparece(0.0, 0.35)),
                    OB("termostato_aguja", 540, 1120, 760, z=0.55, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": 100}, {"t": d * 0.8, "rot": 0, "ease": "elastico"}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.3, d - 0.05, "TERMOSTATO", "#141414", "#2ff3ffe6", 100, y=560)], sfx=[(0.35, "trazo", -18), (0.9, "tic", -18)])


@v.plano(27, "quiere tu cuerpo a treinta y siete grados: el termómetro sube y marca 37")
def _(d):
    return P(FRIO, [BG("bg_ventana_invierno"), OB("termometro", 540, 1050, 380, z=0.5, keys=[{"t": 0, "y": 1150, "ey": 0.9}, {"t": 0.4, "y": 1050, "ey": 1.0, "ease": "elastico"}]),
                    brillo(540, 1250, 150, ROJO, 0.5, 0.45, pulso=[0.3, 0.6])],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 30, 37, max(0.6, d * 0.5), " °C", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.2, "subida", -20), (0.7, "ding", -18)])


@v.plano(35, "si la piel le avisa de que hace frío: los copos caen sobre el brazo y una señal sube al cerebro")
def _(d):
    els = [BG("bg_ventana_invierno"), nieve(4), OB("brazo_liso", 540, 1150, 1200, z=0.5, keys=[{"t": 0, "x": 520}, {"t": d, "x": 560}])]
    for i, x in enumerate((360, 560, 760)):
        ti = 0.05 + i * 0.15
        els.append(OB("copo_nieve", x, 1080, 110, z=0.6, keys=cae(ti, ti + 0.45, 500, 1080) + [{"t": 0, "rot": 0}, {"t": d, "rot": 80}]))
    els.append(flecha([[600, 1060], [640, 800], [700, 520]], max(0.5, d * 0.45), max(0.8, d * 0.7), CIAN, 9, z=0.65))
    return P(FRIO, els, cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "FRÍO", "#141414", "#2ff3ffe6", 130, y=600)],
             sfx=[(0.2, "brillo", -20), (0.5, "senal", -18)])


@v.plano(44, "da la orden: la neurona se dispara y la señal corre hasta el final")
def _(d):
    return P(CEREBRO, [BG("bg_cerebro"), OB("neurona", 540, 1000, 1080, z=0.5, keys=[{"t": 0, "op": 1}, {"t": 0.25, "op": 0}]),
                       OB("neurona_chispa", 540, 1000, 1080, z=0.51, keys=[{"t": 0, "op": 0}, {"t": 0.2, "op": 0}, {"t": 0.3, "op": 1}] + late(0.3, 1, 0.06, 0.3)),
                       brillo(980, 1000, 160, MAG, 0.7, 0.6, keys=[{"t": 0, "op": 0}, {"t": 0.35, "op": 1}])],
             cam(1.0, 1.06, (600, 1000)), "corte", hud=[cap(0.25, d - 0.05, "¡ORDEN!", "#ffffff", "#ff3df2e6", 120, y=600)], sfx=[(0.25, "zap", -14)])


@v.plano(47, "¿y qué pasa entonces?: la mujer tiembla más y la nieve arrecia")
def _(d):
    return P(FRIO, [BG("bg_ventana_invierno"), nieve(5)] + tiritando(540, 1250, 1000, d, amp=10) + calor(540, 1250, 0.2, d, 360, 0.4),
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¿Y ENTONCES?", "#141414", "#ff3df2e6", 110, y=600)], sfx=[(0.15, "pop", -18), (0.3, "tic", -20)])


@v.plano(51, "tus músculos se tensan y se relajan: las fibras se encogen y se estiran")
def _(d):
    ks, t = [{"t": 0, "ex": 1.0}], 0.1
    while t < d:
        ks += [{"t": round(t, 3), "ex": 0.82, "ease": "salida"}, {"t": round(t + 0.18, 3), "ex": 1.0, "ease": "suave"}]
        t += 0.36
    return P(ROJO_OSC, [BG("bg_musculo"), OB("fibras", 540, 1050, 1150, z=0.5, keys=ks),
                        flecha([[120, 1500], [380, 1500]], 0.15, 0.4, CIAN, 8, z=0.6), flecha([[960, 1500], [700, 1500]], 0.15, 0.4, CIAN, 8, z=0.6)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.08, d - 0.03, "TENSA Y RELAJA", "#141414", "#5dff8ae6", 96, y=600)], sfx=[(0.1, "golpe", -20), (0.46, "golpe", -20)])


@v.plano(58, "en ráfagas muy rápidas: el músculo vibra muy deprisa con ondas")
def _(d):
    return P(ROJO_OSC, [BG("bg_musculo"), OB("musculo", 540, 1050, 1050, z=0.5, keys=tiembla(540, 1050, 0.0, d, 12, 0.035))] + ondas(540, 1050, 0.05, d, 0.25, r1=520, color=CIAN, z=0.55),
             cam(1.05, 1.15, (540, 1050), temblor=3), "corte", hud=[cap(0.1, d - 0.05, "RÁFAGAS", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.05, "tic", -18), (0.25, "tic", -24)], energia=0.8)


@v.plano(62, "hasta los de la mandíbula: la boca de cerca empieza a castañetear")
def _(d):
    return P(FRIO, chasquea(540, 1000, 1500, d, 10.0) + [senala(540, 1200, 0.3, d - 0.05, 180, CIAN)],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "MANDÍBULA", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "tic", -16), (0.3, "tic", -16)])


@v.plano(69, "por eso castañetean los dientes: los dientes chocan muy rápido")
def _(d):
    return P(FRIO, chasquea(540, 1000, 1900, d, 16.0),
             cam(1.1, 1.2, (540, 1000), temblor=2), "corte", hud=[cap(0.1, d - 0.05, "¡CLAC, CLAC!", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.03, "tic", -16), (0.2, "tic", -18), (0.37, "tic", -18)], energia=0.85)


@v.plano(72, "cada contracción gasta energía: la barra de energía se vacía mientras las fibras se encogen")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), OB("fibras", 540, 900, 1000, z=0.5, keys=[{"t": 0, "ex": 1.0}, {"t": 0.2, "ex": 0.85}, {"t": 0.4, "ex": 1.0}, {"t": 0.6, "ex": 0.85}, {"t": 0.8, "ex": 1.0}]),
                        {"tipo": "barra", "ancho": 700, "alto": 70, "color": LIMA, "fondo": "#00000088", "x": 540, "y": 1380, "z": 0.6,
                         "keys": [{"t": 0, "progreso": 1.0}, {"t": d, "progreso": 0.35}]}],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "ENERGÍA", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "subida", -22)])


@v.plano(77, "y gran parte se escapa en forma de calor: del músculo sale calor en ondas naranjas")
def _(d):
    els = [BG("bg_musculo"), OB("musculo", 540, 1100, 1000, z=0.5, keys=late(0.1, 3, 0.05, 0.3))] + calor(540, 1100, 0.1, d, 480, 0.45)
    for i, x in enumerate((360, 540, 720)):
        ti = 0.1 + i * 0.12
        els.append(flecha([[x, 950], [x + 30, 820], [x - 10, 680], [x + 20, 560]], ti, ti + 0.5, NARANJA, 10, z=0.6))
    return P(ROJO_OSC, els, cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "CALOR", "#141414", "#ff8a2ae6", 130, y=600)], sfx=[(0.2, "subida", -18)])


@v.plano(85, "tiritando fuerte: la mujer tirita con fuerza y el halo crece")
def _(d):
    return P(FRIO, [BG("bg_ventana_invierno"), nieve(6)] + calor(540, 1200, 0.0, d, 560, 0.4) + tiritando(540, 1200, 1150, d, 16.0, amp=12),
             cam(1.05, 1.15, (540, 1100), temblor=3), "corte", sfx=[(0.05, "tic", -16), (0.15, "tic", -16)], energia=0.8)


@v.plano(87, "fabricas hasta cinco veces más calor que en reposo: la barra de tiritar crece hasta 5 veces la de reposo")
def _(d):
    base = {"tipo": "barra", "ancho": 220, "alto": 520, "fondo": "#ffffff22", "vertical": True, "z": 0.6}
    return P(ROJO_OSC, [BG("bg_cuerpo"),
                        {**base, "color": CIAN, "x": 330, "y": 880, "keys": [{"t": 0, "progreso": 0.0}, {"t": 0.3, "progreso": 0.2, "ease": "salida"}]},
                        {**base, "color": NARANJA, "x": 750, "y": 880, "keys": [{"t": 0, "progreso": 0.0}, {"t": 0.3, "progreso": 0.2}, {"t": max(0.9, d * 0.6), "progreso": 1.0, "ease": "salida"}]},
                        brillo(750, 700, 200, NARANJA, 0.6, 0.55, keys=[{"t": 0, "op": 0}, {"t": max(0.9, d * 0.6), "op": 1}])],
             cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[contador(0.2, d - 0.05, 1, 5, max(0.7, d * 0.55), "", contar_prefijo="×", tam=150, color="#141414", capsula="#ff8a2ae6", y=600),
                  rotulo(0.1, d - 0.05, "REPOSO", tam=56, color="#ffffff", capsula="#2a6a8ae6", x=330, y=1195),
                  rotulo(0.3, d - 0.05, "TIRITANDO", tam=56, color="#141414", capsula="#ff8a2ae6", x=750, y=1195)],
             sfx=[(0.3, "subida", -16), (max(0.9, d * 0.6), "ding", -14)], energia=0.9)


@v.plano(96, "¿y con fiebre?: el hombre con fiebre, tapado con la manta y el termómetro en la boca, tirita")
def _(d):
    return P(ROJO_OSC, [BG("bg_dormitorio"), brillo(540, 1150, 420, ROJO, 0.35, 0.4, pulso=[0.2, 0.6])] +
             flip(["fiebre_a", "fiebre_b"], d, 10.0, base=lambda n: OB(n, 540, 1200, 1150, z=0.5, keys=vibra(0.0, d, 540, 6, 0.05))),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "¿FIEBRE?", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.15, "pop", -18)])


@v.plano(99, "el hipotálamo sube el termostato: la aguja gira hacia el rojo")
def _(d):
    return P(CEREBRO, [BG("bg_cerebro"), OB("termostato", 540, 1000, 760, z=0.5), brillo(800, 820, 180, ROJO, 0.6, 0.45, keys=[{"t": 0, "op": 0}, {"t": 0.6, "op": 1}]),
                       OB("termostato_aguja", 540, 1000, 760, z=0.55, keys=[{"t": 0, "rot": 0}, {"t": max(0.6, d * 0.5), "rot": -70, "ease": "elastico"}]),
                       flecha([[300, 700], [540, 560], [780, 700]], 0.1, 0.5, ROJO, 9, z=0.6)],
             cam(1.0, 1.06, (540, 950)), "corte", hud=[cap(0.2, d - 0.05, "LO SUBE", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.1, "trazo", -18), (0.5, "subida", -18)])


@v.plano(104, "aunque estés a treinta y siete grados: el termómetro de la boca marca 37")
def _(d):
    return P(ROJO_OSC, [BG("bg_dormitorio"), OB("fiebre_a", 540, 1200, 1500, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                        senala(700, 1130, 0.2, d - 0.05, 130, ORO)],
             cam(1.25, 1.35, (640, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 30, 37, max(0.6, d * 0.5), " °C", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.2, "tic", -18)])


@v.plano(111, "tu cuerpo cree que tiene frío: copos alrededor del hombre que tirita bajo la manta")
def _(d):
    els = [BG("bg_dormitorio"), nieve(8)] + flip(["fiebre_a", "fiebre_b"], d, 12.0, base=lambda n: OB(n, 540, 1200, 1150, z=0.5, keys=vibra(0.0, d, 540, 9, 0.04)))
    els += [OB("copo_nieve", 230, 800, 170, z=0.6, keys=aparece(0.1, 0.3) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": 70}]),
            OB("copo_nieve", 860, 880, 130, z=0.6, keys=aparece(0.25, 0.3) + [{"t": 0.55, "rot": 0}, {"t": d, "rot": -70}])]
    return P(FRIO, els, cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "¿FRÍO?", "#141414", "#2ff3ffe6", 130, y=600)], sfx=[(0.1, "brillo", -18), (0.3, "tic", -20)])


@v.plano(117, "la piel de gallina llega en el mismo paquete: el brazo liso se eriza")
def _(d):
    t = max(0.45, d * 0.35)
    return P(FRIO, [BG("bg_ventana_invierno"), OB("brazo_liso", 540, 1100, 1300, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t - 0.05, "op": 1}, {"t": t, "op": 0}]),
                    OB("brazo_gallina", 540, 1100, 1300, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t - 0.05, "op": 0}, {"t": t, "op": 1}] + late(t, 1, 0.05, 0.3))],
             cam(1.1, 1.25, (560, 1100)), "corte", hud=[cap(t, d - 0.05, "PIEL DE GALLINA", "#141414", "#ffd23fe6", 92, y=600)], sfx=[(t, "brillo", -18)])


@v.plano(126, "¿y los bebés?: el bebé sentado en la cuna, con un interrogante")
def _(d):
    return P(FRIO, [BG("bg_dormitorio"), PZ("cuna", 540, C.SUELO["bg_dormitorio"], 1250, z=0.45),
                    OB("bebe", 540, 1180, 700, z=0.5, keys=aparece(0.05, 0.35) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": 3}])],
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "¿BEBÉS?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.15, "pop", -18)])


@v.plano(129, "casi no tiritan: el bebé quieto y un temblor tachado")
def _(d):
    return P(FRIO, [BG("bg_dormitorio"), OB("bebe", 540, 1150, 620, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}])] +
             tacha(540, 1000, 0.3, 200),
             cam(1.05, 1.12, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "NO TIRITAN", "#ffffff", "#ff3d3de6", 110, y=600)], sfx=[(0.3, "zap", -16)])


@v.plano(132, "se calientan con grasa parda: las células de grasa parda se encienden y dan calor")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), OB("grasa_parda", 540, 1050, 900, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": 0}, {"t": d, "rot": 8}])] + calor(540, 1050, 0.35, d, 480, 0.45),
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "GRASA PARDA", "#141414", "#ff8a2ae6", 110, y=600)], sfx=[(0.3, "brillo", -16)])


@v.plano(137, "¿tú tiritas mucho con el frío? (bucle): la mujer en la manta, tiritando otra vez")
def _(d):
    return P(FRIO, [BG("bg_ventana_invierno"), nieve(9)] + calor(540, 1180, 0.15, d, 460, 0.4) + tiritando(540, 1180, 1250, d),
             cam(1.0, 1.1, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "¿Y TÚ?", "#141414", "#ff3df2e6", 130, y=600)], sfx=[(0.2, "tic", -18), (0.35, "tic", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(82, "micro: el calor que sale del músculo, de cerca")(micro(ROJO_OSC, lambda d: [BG("bg_musculo"), OB("musculo", 540, 1100, 1000, z=0.5)] + calor(540, 1100, 0.0, d, 380, 0.45), None, sfx="brillo", foco=(700, 1050)))
v.plano(33, "micro: el 37 del termómetro")(micro(FRIO, lambda d: [BG("bg_ventana_invierno"), OB("termometro", 540, 1050, 500, z=0.5), brillo(540, 1300, 160, ROJO, 0.6, 0.55)], None, sfx="tic", foco=(540, 1250)))
v.plano(108, "micro: la aguja del termostato en el rojo")(micro(CEREBRO, lambda d: [BG("bg_cerebro"), OB("termostato", 540, 1000, 760, z=0.5),
                                                                                      OB("termostato_aguja", 540, 1000, 760, z=0.55, keys=[{"t": 0, "rot": -66}, {"t": d, "rot": -74}])],
                                                                    None, sfx="tic", foco=(470, 860)))

golpes(v, n=7, deja=1.0, maximo=0.7)
partir(v, n=0)
v.construir("2026-12-10-banco-o-01-tiritar-calienta", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1260, "db": -13},
            claves=["Tiritar", "calienta", "temblor", "músculo", "calor", "hipotálamo", "cerebro", "almendra", "termostato", "treinta", "siete",
                    "piel", "frío", "orden", "músculos", "tensan", "relajan", "ráfagas", "mandíbula", "dientes", "contracción", "energía",
                    "cinco", "veces", "reposo", "fiebre", "sube", "gallina", "bebés", "grasa", "parda"],
            ep_extra={"sfx_bajo_voz": True})
