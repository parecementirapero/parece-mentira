"""02 · La rana de bosque se congela y revive (corazón parado, glucosa como anticongelante, Alaska: −18 °C y 218 días) — método denso,
estilo del vídeo largo. Lote 2026-12-10-banco-k. Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210k as C  # noqa: E402
from comun_1210k import *  # noqa: E402,F401,F403
import ilus_1210k  # noqa: E402

AMB = ("#e8f6ff", (700, 600))

_P = P


def P(fondo, els, *a, **k):
    """P con ambiente: polvo de luz que deriva y una luz suave (capas de fondo que se mueven en todos los planos)."""
    return _P(fondo, list(els) + [polvo(AMB[0], 22, sem=len(els) + 3), brillo(AMB[1][0], AMB[1][1], 520, AMB[0], 0.18, 0.08, pulso=[0.1, 3.0])], *a, **k)

SVG = ilus_1210k.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
FRIO = ["#1a2a40", "#0a1220"]
VERDE = ["#2a3a1a", "#101808"]
NEGRO = ["#0b0f24", "#1b1340"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
BI = C.SUELO["bg_bosque_invierno"]


def rana_pz(n, x, alto, suelo=BI, z=0.5, keys=None, **k):
    return PZ(n, x, suelo, alto, z=z, keys=keys, pie=35, **k)


def congela(x, alto, t0, t1, suelo=BI, z=0.5, keys=None):
    """La rana normal y, encima, la helada que aparece de t0 a t1 (con las mismas claves de movimiento)."""
    k = keys or []
    return [rana_pz("rana", x, alto, suelo, z, list(k)),
            rana_pz("rana_hielo", x, alto, suelo, z + 0.01, list(k) + [{"t": 0, "op": 0}, {"t": t0, "op": 0}, {"t": t1, "op": 1, "ease": "lineal"}])]


def descongela(x, alto, t0, t1, suelo=BI, z=0.5, keys=None):
    k = keys or []
    return [rana_pz("rana", x, alto, suelo, z, list(k)),
            rana_pz("rana_hielo", x, alto, suelo, z + 0.01, list(k) + [{"t": 0, "op": 1}, {"t": t0, "op": 1}, {"t": t1, "op": 0, "ease": "lineal"}])]


def nieve(sem=1):
    return polvo("#ffffff", 50, (0, 0, 1080, 1920), sem, "nieve")


@v.plano(0, "gancho: una rana enorme salta al primer plano y el hielo la cubre entera mientras cae la nieve")
def _(d):
    return P(FRIO, [BG("bg_bosque_invierno"), nieve(1)] + congela(540, 700, 0.2, max(0.8, d * 0.75), BI + 40, 0.5, keys=arranque(540, 1240, d, "derecha", 300, 30)) +
             [OB("copo_nieve", 820, 760, 230, z=0.6, keys=[{"t": 0, "rot": 0, "y": 560}, {"t": d, "rot": 120, "y": 900}]),
              brillo(540, 1250, 380, CIAN, 0.5, 0.45, keys=[{"t": 0, "op": 0}, {"t": d * 0.7, "op": 1}])],
             cam(1.05, 1.15, (540, 1200)), vineta=0.5, sfx=[(0.0, "whoosh", -14), (0.3, "brillo", -16), (0.6, "rumor", -22)])


@v.plano(4, "entera, y en primavera revive: el bosque se vuelve verde y la rana helada sale de un salto")
def _(d):
    t = max(0.6, d * 0.55)
    return P(VERDE, [BG("bg_bosque_primavera"), rana_pz("rana_hielo", 400, 640, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.02, "op": 0}]),
                     OB("rana_salta", 520, 1100, 900, z=0.55, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0, "x": 520, "y": 1250}, {"t": t + 0.02, "op": 1}, {"t": d, "x": 300, "y": 900, "ease": "salida"}]),
                     OB("flor_primavera", 860, 1430, 180, z=0.6, keys=aparece(0.2, 0.4))],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(t, d - 0.05, "¡REVIVE!", "#141414", "#5dff8ae6", 120, y=600)],
             sfx=[(0.1, "brillo", -18), (t, "whoosh", -12)], energia=0.85)


@v.plano(9, "es la rana de bosque: sentada en las hojas, con su antifaz oscuro")
def _(d):
    return P(VERDE, [BG("bg_bosque_primavera"), rana_pz("rana", 560, 760, C.SUELO["bg_bosque_primavera"] + 60, keys=aparece(0.0, 0.3) + late(0.5, 2, 0.04, 0.4)),
                     senala(380, 1170, 0.4, d - 0.05, 90, ORO)],
             cam(1.0, 1.06, (540, 1250)), "corte", hud=[cap(0.04, d - 0.03, "RANA DE BOSQUE", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.4, "ding", -18)])


@v.plano(14, "de Norteamérica, y vive incluso en Alaska: el mapa entra y la cámara viaja hasta Alaska, que se marca")
def _(d):
    t = max(0.9, min(d - 0.8, v.w(18) - v.w(14)))
    return P(FRIO, [BG("bg_lago_invierno"), OB("mapa_america", 540, 1080, 900, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": -2}, {"t": d, "rot": 0}]),
                    senala(230, 690, t, d - 0.05, 120, CIAN)],
             cam(1.0, 1.4, (540, 1080), (360, 820)), "corte",
             hud=[cap(0.1, t - 0.05, "NORTEAMÉRICA", "#141414", "#ffd23fe6", 100, y=600), cap(t, d - 0.05, "ALASKA", "#141414", "#2ff3ffe6", 120, y=600)],
             sfx=[(0.1, "whoosh", -18), (t, "senal", -18)])


@v.plano(21, "¿qué hace en invierno?: el bosque nevado, nieve que cae y la rana sola en el suelo")
def _(d):
    return P(FRIO, [BG("bg_ventana_invierno"), nieve(2), OB("copo_nieve", 540, 1050, 260, z=0.55, keys=[{"t": 0, "rot": 0, "y": 900}, {"t": d, "rot": 90, "y": 1150}]),
                    OB("termometro", 840, 1150, 160, z=0.55, keys=aparece(0.2, 0.3))],
             cam(1.0, 1.08, (540, 1200)), "corte", hud=[cap(0.1, d - 0.05, "¿EN INVIERNO?", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "rumor", -20)])


@v.plano(25, "se esconde bajo las hojas del suelo: la rana se agacha y la hojarasca la tapa")
def _(d):
    t = max(0.5, d * 0.5)
    return P(FRIO, [BG("bg_bosque_invierno"), rana_pz("rana", 540, 620, BI + 160, keys=[{"t": 0, "y": 1300}, {"t": t, "y": 1380}]),
                    OB("hojarasca", 540, 1700, 1300, z=0.6, keys=[{"t": 0, "y": 1900}, {"t": t, "y": 1560, "ease": "salida"}, {"t": d, "y": 1540}]),
                    OB("hoja_otono", 300, 700, 160, z=0.7, keys=[{"t": 0, "y": 600, "rot": 0}, {"t": d, "y": 1300, "rot": 200}]),
                    OB("hoja_otono", 800, 500, 130, z=0.7, keys=[{"t": 0, "y": 400, "rot": 30}, {"t": d, "y": 1200, "rot": -160}])],
             cam(1.0, 1.06, (540, 1300)), "corte", hud=[cap(0.2, d - 0.05, "BAJO LAS HOJAS", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.2, "whoosh", -20), (t, "roce", -18)])


@v.plano(32, "y el hielo empieza a entrar por la piel: de cerca, la escarcha avanza por la piel de la rana")
def _(d):
    return P(FRIO, [BG("bg_bosque_invierno")] + congela(540, 1150, 0.1, max(0.8, d * 0.9), BI + 300) +
             [OB("copo_nieve", 260, 900, 200, z=0.6, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 90}]), brillo(540, 1250, 300, CIAN, 0.4, 0.45, pulso=[0.2, 0.6])],
             cam(1.0, 1.08, (480, 1150)), "corte", hud=[cap(0.05, d - 0.03, "POR LA PIEL", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "brillo", -18), (0.5, "brillo", -20)])


@v.plano(41, "se le para el corazón: el corazón late, el monitor pita y la línea se vuelve plana")
def _(d):
    t = max(0.5, d * 0.5)
    return P(NEGRO, [BG("bg_cerebro"), OB("corazon", 540, 1120, 520, z=0.5, keys=late(0.0, 2, 0.08, 0.3) + [{"t": t, "escala": 1.0}]),
                     brillo(540, 1120, 300, CIAN, 0.5, 0.45, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.3, "op": 1}]),
                     OB("ecg_late", 540, 1600, 760, z=0.6, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.02, "op": 0}]),
                     OB("ecg_plano", 540, 1600, 760, z=0.61, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.02, "op": 1}])],
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[cap(t, d - 0.05, "SE PARA", "#ffffff", "#ff3d3de6", 120, y=600)],
             sfx=[(0.05, "golpe", -20), (0.35, "golpe", -22), (t, "senal", -16)])


@v.plano(46, "deja de respirar: la cabeza helada de la rana, quieta, y las burbujas de aire se apagan")
def _(d):
    return P(FRIO, [BG("bg_bosque_invierno"), rana_pz("rana_hielo", 700, 1500, BI + 420)] +
             [OB("copo_nieve", 260, 820, 160, z=0.6, keys=[{"t": 0, "rot": 0, "op": 1}, {"t": d, "rot": 60, "op": 0.4}])],
             cam(1.0, 1.06, (420, 1050)), "corte", hud=[cap(0.15, d - 0.05, "NO RESPIRA", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.2, "tic", -20)])


@v.plano(49, "la sangre ya no circula: los glóbulos corren y se paran; una cruz roja")
def _(d):
    t = max(0.4, d * 0.45)
    return P(NEGRO, [BG("bg_cerebro"), OB("vaso_sangre", 540, 1080, 1250, z=0.5, keys=[{"t": 0, "x": 660}, {"t": t, "x": 480, "ease": "salida"}, {"t": d, "x": 476}]),
                     brillo(540, 1080, 400, CIAN, 0.3, 0.55, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}])] + C.tacha(540, 1080, t, 130),
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "NO CIRCULA", "#ffffff", "#ff3d3de6", 110, y=600)], sfx=[(0.1, "agua", -20), (t, "golpe", -16)])


@v.plano(54, "parece muerta: la rana helada, sola en la nieve, y la luz baja")
def _(d):
    return P(FRIO, [BG("bg_bosque_invierno"), nieve(4), rana_pz("rana_hielo", 540, 640, BI + 140, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 0.96}]),
                    brillo(540, 1300, 300, "#9fd8ff", 0.4, 0.45)],
             cam(1.06, 1.0, (540, 1250)), "corte", hud=[cap(0.15, d - 0.05, "¿MUERTA?", "#141414", "#ffffffe6", 120, y=600)], sfx=[(0.1, "rumor", -20)], energia=0.35)


@v.plano(56, "¿y cómo no se rompe por dentro?: el hielo cruje alrededor de la rana")
def _(d):
    return P(FRIO, [BG("bg_bosque_invierno"), rana_pz("rana_hielo", 540, 800, BI + 200, keys=C.tiembla(540, 1185, 0.3, 0.7, 6)),
                    OB("copo_nieve", 300, 1000, 180, z=0.6, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -90}]), OB("copo_nieve", 820, 1150, 140, z=0.6, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 90}]),
                    brillo(540, 1200, 360, MAG, 0.4, 0.45, pulso=[0.3, 0.4])],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.1, d - 0.05, "¿Y NO SE ROMPE?", "#141414", "#ff3df2e6", 100, y=600)], sfx=[(0.3, "golpe", -20), (0.4, "tic", -18)])


@v.plano(63, "su hígado inunda el cuerpo: el hígado se enciende y suelta puntos dorados")
def _(d):
    t = max(0.4, d * 0.4)
    return P(NEGRO, [BG("bg_cerebro"), OB("higado", 540, 1100, 760, z=0.5, keys=aparece(0.0, 0.3) + [{"t": t, "op": 1}, {"t": t + 0.2, "op": 0}]),
                     OB("higado_glucosa", 540, 1100, 760, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.2, "op": 1}] + late(t, 2, 0.05, 0.4))],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "HÍGADO", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(t, "brillo", -16)])


@v.plano(69, "de glucosa: el azúcar llena el cuerpo de la rana, que brilla dorada")
def _(d):
    els = [BG("bg_bosque_invierno"), rana_pz("rana_hielo", 540, 760, BI + 160), brillo(540, 1250, 380, ORO, 0.6, 0.55, keys=[{"t": 0, "op": 0}, {"t": d * 0.6, "op": 1}])]
    for i, (x0, y0) in enumerate(((100, 1700), (980, 1650), (200, 800), (900, 850))):
        els.append(OB("azucar", x0, y0, 220, z=0.6, keys=lanza(0.0 + i * 0.08, max(0.5, d * 0.7), (x0, y0), (540, 1250)) + [{"t": d * 0.7, "op": 1}, {"t": d * 0.8, "op": 0}]))
    return P(FRIO, els, cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.1, d - 0.05, "GLUCOSA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "whoosh", -18), (0.5, "brillo", -18)])


@v.plano(73, "funciona como anticongelante: el termómetro baja pero un escudo dorado frena los copos")
def _(d):
    return P(NEGRO, [BG("bg_cerebro"), OB("termometro", 320, 1100, 240, z=0.5, keys=aparece(0.0, 0.3)),
                     OB("azucar", 700, 1100, 360, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 20}]), brillo(700, 1100, 260, ORO, 0.7, 0.45, pulso=[0.3, 0.5]),
                     OB("copo_nieve", 760, 700, 150, z=0.6, keys=[{"t": 0, "y": 500, "op": 1}, {"t": d * 0.6, "y": 900, "op": 1}, {"t": d * 0.75, "y": 920, "op": 0}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "ANTICONGELANTE", "#141414", "#ffd23fe6", 92, y=600)], sfx=[(0.3, "brillo", -18), (d * 0.7, "pop", -18)])


@v.plano(76, "y protege sus células: una célula con un brillo dorado alrededor")
def _(d):
    return P(NEGRO, [BG("bg_cerebro"), OB("celula", 540, 1080, 680, z=0.5, keys=aparece(0.0, 0.3) + late(0.4, 2, 0.04, 0.4)),
                     brillo(540, 1080, 420, ORO, 0.5, 0.45, pulso=[0.3, 0.6])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "CÉLULAS", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.2, "pop", -18)])


@v.plano(80, "el hielo se forma alrededor de las células: los cristales crecen entre ellas")
def _(d):
    return P(NEGRO, [BG("bg_cerebro"), OB("celulas_hielo", 540, 1080, 1000, z=0.5, keys=[{"t": 0, "escala": 1.08}, {"t": d, "escala": 1.0}]),
                     senala(540, 920, 0.4, d - 0.05, 80, CIAN)],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "HIELO FUERA", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.2, "brillo", -18)])


@v.plano(88, "pero no dentro: de cerca, una célula intacta con su glucosa")
def _(d):
    return P(NEGRO, [BG("bg_cerebro"), OB("celulas_hielo", 540, 1080, 2300, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                     senala(530, 1080, 0.15, d - 0.05, 250, LIMA)],
             cam(1.0, 1.04, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "DENTRO, NO", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.15, "ding", -18)])


@v.plano(91, "en Alaska, unas ranas aguantaron a dieciocho grados bajo cero: termómetro que baja junto a la rana helada")
def _(d):
    return P(FRIO, [BG("bg_alpes_nieve"), nieve(5), rana_pz("rana_hielo", 640, 620, BI + 120), OB("termometro", 260, 1050, 260, z=0.55, keys=aparece(0.0, 0.3))],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contexto(0.1, d - 0.05, "ALASKA"), contador(0.3, d - 0.05, 0, -18, max(0.6, d * 0.5), " °C", tam=130, color="#141414", capsula="#2ff3ffe6", y=600)],
             sfx=[(0.3, "subida", -20)])


@v.plano(101, "y hasta doscientos dieciocho días congeladas: el calendario pasa hojas")
def _(d):
    return P(FRIO, [BG("bg_ventana_invierno"), nieve(6), OB("calendario_taco", 540, 1100, 520, z=0.5, keys=aparece(0.0, 0.3)),
                    OB("calendario_hoja", 560, 1000, 420, z=0.55, keys=[{"t": 0, "y": 1000, "op": 1, "rot": 0}, {"t": 0.5, "y": 700, "op": 0, "rot": -40}]),
                    OB("calendario_hoja", 560, 1000, 420, z=0.55, keys=[{"t": 0, "op": 0}, {"t": 0.5, "op": 1, "y": 1000, "rot": 0}, {"t": 1.0, "y": 700, "op": 0, "rot": 40}])],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 218, max(0.6, min(1.4, (v.w(107) - v.w(101)) * 0.8)), " DÍAS", tam=120, color="#141414", capsula="#ffd23fe6", y=600),
                  contexto(v.w(105) - v.w(101), d - 0.05, "+7 MESES")], sfx=[(0.1, "trazo", -18), (0.5, "trazo", -18), (v.w(107) - v.w(101), "tic", -18)])


@v.plano(111, "cuando llega el calor, se descongela: el bosque reverdece y el hielo se va de la rana")
def _(d):
    return P(VERDE, [BG("bg_bosque_primavera")] + sol(820, 420, 140, 0.3) + descongela(540, 760, 0.2, max(0.8, d * 0.85), C.SUELO["bg_bosque_primavera"] + 100) +
             [OB("gota", 760, 1250, 60, z=0.6, keys=[{"t": 0, "y": 1180, "op": 0}, {"t": 0.4, "op": 1}, {"t": d, "y": 1420, "op": 0}])],
             cam(1.0, 1.06, (540, 1250)), "corte", hud=[cap(0.2, d - 0.05, "SE DESCONGELA", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.2, "agua", -18), (0.6, "brillo", -20)])


@v.plano(117, "primero vuelve a latir el corazón: el corazón late y el monitor vuelve a pitar")
def _(d):
    return P(NEGRO, [BG("bg_cerebro"), OB("corazon", 540, 1080, 560, z=0.5, keys=late(0.1, 4, 0.1, 0.35)), brillo(540, 1080, 340, ROJO, 0.5, 0.45, pulso=[0.3, 0.35]),
                     OB("ecg_late", 540, 1600, 760, z=0.6, keys=aparece(0.0, 0.2))],
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "1 · CORAZÓN", "#ffffff", "#ff3d3de6", 110, y=600)], sfx=[(0.15, "golpe", -18), (0.5, "golpe", -18), (0.3, "senal", -20)])


@v.plano(123, "después respira: la rana hincha la garganta, despacio")
def _(d):
    return P(VERDE, [BG("bg_bosque_primavera"), rana_pz("rana", 560, 900, C.SUELO["bg_bosque_primavera"] + 200, keys=late(0.1, 2, 0.05, 0.5))],
             cam(1.0, 1.05, (500, 1200)), "corte", hud=[cap(0.1, d - 0.05, "2 · RESPIRA", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.2, "rumor", -22)])


@v.plano(126, "y, al final, mueve las patas: la rana da un salto enorme")
def _(d):
    return P(VERDE, [BG("bg_bosque_primavera"), OB("rana_salta", 800, 1400, 900, z=0.55, keys=lanza(0.05, max(0.5, d * 0.7), (800, 1400), (360, 900)) + [{"t": 0, "rot": 10}, {"t": d, "rot": -6}])]
             + lineas_vel(820, 1300, 3, "#ffffffaa"),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "3 · PATAS", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.05, "whoosh", -12)], energia=0.8)


@v.plano(131, "¿tú aguantarías un invierno así? (bucle): la rana vuelve a congelarse en la nieve")
def _(d):
    return P(FRIO, [BG("bg_bosque_invierno"), nieve(7)] + congela(540, 700, 0.3, max(0.9, d * 0.8), BI + 40) +
             [OB("copo_nieve", 820, 760, 230, z=0.6, keys=[{"t": 0, "rot": 0, "y": 560}, {"t": d, "rot": 120, "y": 900}])],
             cam(1.0, 1.1, (540, 1200)), "corte", hud=[cap(0.3, d - 0.05, "¿Y TÚ?", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.3, "brillo", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(38, "micro: el ojo de la rana se cubre de escarcha")(micro(FRIO, lambda d: [BG("bg_bosque_invierno")] + congela(700, 1900, 0.0, d, BI + 700), None, sfx="brillo", foco=(300, 1000)))
v.plano(97, "micro: el termómetro, de cerca")(micro(FRIO, lambda d: [BG("bg_bosque_invierno"), OB("termometro", 540, 1080, 420, z=0.5), brillo(540, 1300, 200, CIAN, 0.6, 0.45)], None, sfx="tic", foco=(540, 1200)))
v.plano(122, "micro: el corazón late de cerca")(micro(NEGRO, lambda d: [BG("bg_cerebro"), OB("corazon", 540, 1080, 900, z=0.5, keys=late(0.0, 2, 0.1, 0.3))], None, sfx="golpe", foco=(540, 1100)))

golpes(v, n=10, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-k-02-rana-congelada", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1212, "db": -13},
            claves=["rana", "congela", "Entera", "primavera", "revive", "bosque", "Norteamérica", "Alaska", "invierno", "hojas", "hielo", "piel",
                    "corazón", "respirar", "sangre", "circula", "muerta", "rompe", "hígado", "glucosa", "anticongelante", "células", "dentro",
                    "dieciocho", "cero", "doscientos", "días", "siete", "meses", "calor", "descongela", "latir", "respira", "patas", "invierno"],
            ep_extra={"sfx_bajo_voz": True})
