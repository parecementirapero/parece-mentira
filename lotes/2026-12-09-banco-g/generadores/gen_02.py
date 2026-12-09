"""02 · Miras al sol y estornudas (el reflejo fótico del estornudo) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-g.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import math, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209g as C  # noqa: E402
from comun_1209g import *  # noqa: E402,F401,F403
import ilus_1209g  # noqa: E402

SVG = ilus_1209g.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
CIELO = ["#3a8ad0", "#bfe2f6"]
CALIDO = ["#ffb45a", "#ffe6b0"]
NOCHE = ["#0b0f24", "#1b1340"]
ANTIGUO = ["#3a2a1a", "#6a4a2a"]
CIAN, MAG, LIMA, ORO, ROJO, AMBAR = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d", "#ffb060"
SP = C.SUELO["bg_playa_verano"]


def en_pieza(pts, cx, cy, ancho, w, h):
    s = ancho / w
    return [[round(cx + (x - w / 2) * s), round(cy + (y - h / 2) * s)] for x, y in pts]


def sol_grande(x, y, ancho, z=0.3, keys=None):
    return [brillo(x, y, ancho * 0.8, "#fff2b0", 0.7, z - 0.01, pulso=[0.1, 0.8]), OB("sol_dibujo", x, y, ancho, z=z, keys=list(keys or [{"t": 0, "rot": 0}, {"t": 6, "rot": 30}]))]


def cara(n, x=540, y=1150, ancho=1000, keys=None, z=0.5):
    return OB(n, x, y, ancho, z=z, keys=list(keys or []))


def estornuda(x, y, ancho, t, d, z=0.5, base=None):
    """La cara entrecierra los ojos, aguanta y estornuda en el instante t (con la nube de gotas hacia la cámara)."""
    k = base or []
    return [cara("ach_mira", x, y, ancho, k + [{"t": 0, "op": 1}, {"t": t * 0.55, "op": 0}], z),
            cara("ach_aguanta", x, y, ancho, k + [{"t": 0, "op": 0}, {"t": t * 0.55, "op": 1}, {"t": t, "op": 0}], z + 0.01),
            cara("ach_estornuda", x, y, ancho, k + [{"t": 0, "op": 0}, {"t": t, "op": 1, "escala": 1.0}, {"t": t + 0.12, "escala": 1.05, "ease": "salida"}, {"t": d, "escala": 1.0}], z + 0.02),
            OB("estornudo", x, y + ancho * 0.1, ancho * 0.9, z=z + 0.05, keys=[{"t": 0, "op": 0, "escala": 0.3}, {"t": t, "op": 0, "escala": 0.3}, {"t": t + 0.05, "op": 1},
                                                                             {"t": t + 0.5, "escala": 1.3, "ease": "salida"}, {"t": d, "op": 0.4, "escala": 1.5}])]


@v.plano(0, "gancho: una cara enorme mira al sol, entrecierra los ojos y estornuda hacia la cámara")
def _(d):
    t = min(0.8, d * 0.45)
    base = arranque(540, 1150, d, "abajo", 160, 20)
    return P(CALIDO, [BG("bg_playa_verano")] + sol_grande(820, 520, 360) + estornuda(540, 1150, 1050, t, d, base=base)
             + [brillo(540, 900, 300, "#fff6d8", 0.4, 0.55)],
             cam(1.1, 1.0, (540, 1050), temblor=0), vineta=0.4, sfx=[(0.05, "brillo", -18), (t - 0.05, "golpe", -12), (t, "whoosh", -14)])


@v.plano(5, "no eres raro: la misma chica, de pie al sol, se encoge de hombros")
def _(d):
    return P(CIELO, [BG("bg_playa_verano"), PZ("ach_pie", 540, SP, 820, z=0.5, keys=[{"t": 0, "escala": 0.96}, {"t": d, "escala": 1.02}])] + sol_grande(840, 480, 260),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "NO ERES RARO", "#141414", "#5dff8ae6", 104, y=600)], sfx=[(0.05, "pop", -18)])


@v.plano(8, "le ocurre hasta a una de cada tres personas: seis personas, dos se encienden")
def _(d):
    return P(CIELO, [BG("bg_amanecer")] + gente(6, 2, 0.15, y=1150, ancho=210, color=AMBAR),
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "1 DE CADA 3", "#141414", "#ffb060e6", 120, y=600)], sfx=[(0.2, "pop", -20), (0.3, "pop", -20)])


@v.plano(17, "es el reflejo fótico del estornudo: un rayo de sol entra en el ojo, que se cierra")
def _(d):
    return P(NOCHE, [BG("bg_cerebro"), OB("ojo", 600, 1120, 900, z=0.5, keys=[{"t": 0, "ey": 1.0}, {"t": d * 0.7, "ey": 1.0}, {"t": d * 0.8, "ey": 0.2}, {"t": d, "ey": 1.0}]),
                     OB("rayo_sol", 160, 900, 700, z=0.6, keys=[{"t": 0, "op": 0, "x": -300, "rot": 25}, {"t": 0.35, "op": 1, "x": 160, "ease": "salida"}])],
             cam(1.0, 1.06, (560, 1100)), "corte", hud=[cap(0.1, d - 0.05, "REFLEJO FÓTICO", "#141414", "#ffd23fe6", 104, y=600)], sfx=[(0.1, "brillo", -16)])


@v.plano(23, "Aristóteles ya se lo preguntaba hace más de dos mil años: un sabio griego con un pergamino")
def _(d):
    return P(ANTIGUO, [BG("bg_estudio_1800"), OB("pergamino", 830, 1230, 360, z=0.45, keys=[{"t": 0, "rot": 8}, {"t": d, "rot": 3}]),
                       OB("griego", 420, 1150, 900, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}])],
             cam(1.0, 1.05, (520, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 2000, max(0.6, d * 0.45), " AÑOS", contar_prefijo="+", tam=110, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "tictac", -22, {"dur": 0.8})])


@v.plano(34, "creía que era el calor del sol en la nariz: el sol calienta y el termómetro sube junto a la cara del sabio")
def _(d):
    return P(CALIDO, [BG("bg_playa_verano")] + sol_grande(800, 560, 320)
             + [OB("griego", 400, 1150, 820, z=0.5), OB("termometro", 860, 1180, 150, z=0.55, keys=aparece(0.1, 0.3)),
                brillo(860, 1340, 80, ROJO, 0.7, 0.56, pulso=[0.2, 0.5]), flecha([[700, 600], [560, 900]], 0.1, 0.6, AMBAR, 10, z=0.6)],
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¿EL CALOR?", "#141414", "#ffb060e6", 110, y=560)], sfx=[(0.15, "subida", -18)])


@v.plano(44, "casi dos mil años después, Francis Bacon: un caballero del siglo XVII con gorguera")
def _(d):
    return P(ANTIGUO, [BG("bg_estudio_1800"), brillo(540, 900, 380, "#ffe0a8", 0.35, 0.3), polvo("#fff1c8", 25, sem=7), cara("bacon", 540, 1180, 1000, [{"t": 0, "x": 600, "escala": 0.95}, {"t": d, "x": 540, "escala": 1.0, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "FRANCIS BACON", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.1, "whoosh", -16)])


@v.plano(51, "salió al sol con los ojos cerrados: Bacon al sol, con los ojos cerrados")
def _(d):
    return P(CALIDO, [BG("bg_playa_verano")] + sol_grande(820, 520, 360)
             + [cara("bacon_cerrados", 520, 1180, 1000, [{"t": 0, "rot": -2}, {"t": d, "rot": 2}]), brillo(520, 950, 260, "#fff2c8", 0.4, 0.55)],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "OJOS CERRADOS", "#141414", "#2ff3ffe6", 104, y=560)], sfx=[(0.1, "brillo", -18)])


@v.plano(58, "notaba el calor: el termómetro sube al lado de Bacon")
def _(d):
    return P(CALIDO, [BG("bg_playa_verano")] + sol_grande(820, 520, 300)
             + [cara("bacon_cerrados", 420, 1180, 900), OB("termometro", 870, 1150, 170, z=0.55, keys=late(0.2, 2, 0.08)),
                brillo(870, 1330, 90, ROJO, 0.8, 0.56, pulso=[0.2, 0.5])],
             cam(1.0, 1.05, (600, 1100)), "corte", hud=[cap(0.1, d - 0.05, "CALOR", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.1, "subida", -20)])


@v.plano(61, "y no estornudó: la nube del estornudo aparece y se tacha")
def _(d):
    return P(CALIDO, [BG("bg_playa_verano"), cara("bacon_cerrados", 540, 1180, 1000), OB("estornudo", 540, 1250, 700, z=0.6, keys=[{"t": 0, "op": 0.8}, {"t": d, "op": 0.5}])]
             + tacha(540, 1200, 0.2, 230),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.05, d - 0.05, "NO ESTORNUDÓ", "#ffffff", "#ff3d3de6", 104, y=560)], sfx=[(0.25, "zap", -16)])


@v.plano(64, "la culpa era de los ojos: el ojo enorme, señalado")
def _(d):
    return P(NOCHE, [BG("bg_cerebro"), OB("ojo", 540, 1100, 1000, z=0.5, keys=[{"t": 0, "escala": 1.15}, {"t": 0.35, "escala": 1.0, "ease": "elastico"}]),
                     senala(560, 1105, 0.2, d - 0.05, 190, AMBAR)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "LOS OJOS", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.15, "ding", -18)])


NERV = (540, 1100, 900, 900, 1000)   # cabeza_nervios: cx, cy, ancho, w, h


def nervio(pts, t0, t1, color, g=12):
    return flecha(en_pieza(pts, *NERV), t0, t1, color, g, punta=False, z=0.6)


def cabeza():
    return OB("cabeza_nervios", NERV[0], NERV[1], NERV[2], z=0.45)


@v.plano(70, "¿y cómo llega la luz a la nariz?: la cabeza en corte, una flecha del ojo a la nariz con interrogación")
def _(d):
    return P(NOCHE, [BG("bg_cerebro"), cabeza(), flecha(en_pieza([(700, 380), (760, 460), (720, 550)], *NERV), 0.1, 0.6, AMBAR, 10, disc=[16, 12], z=0.6)],
             cam(1.0, 1.06, (620, 1050)), "corte", hud=[cap(0.1, d - 0.05, "¿Y LA NARIZ?", "#ffffff", "#ff3df2e6", 104, y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(78, "quizá, cables cruzados: dos cables de neón se cruzan dentro de la cabeza")
def _(d):
    return P(NOCHE, [BG("bg_cerebro"), cabeza(), nervio([(420, 330), (560, 520)], 0.05, 0.4, CIAN), nervio([(420, 520), (560, 330)], 0.2, 0.55, ORO),
                     brillo(*en_pieza([(490, 425)], *NERV)[0], 70, "#ffffff", 0.8, 0.65, keys=[{"t": 0, "op": 0}, {"t": 0.5, "op": 0}, {"t": 0.6, "op": 1}])],
             cam(1.0, 1.08, (580, 1050)), "corte", hud=[cap(0.1, d - 0.05, "¿CABLES CRUZADOS?", "#141414", "#2ff3ffe6", 96, y=560)], sfx=[(0.5, "zap", -16)])


@v.plano(81, "el nervio de los picores de la nariz: un nervio amarillo se dibuja hasta la nariz")
def _(d):
    return P(NOCHE, [BG("bg_cerebro"), cabeza(), nervio(ilus_1209g.NERVIO_NARIZ, 0.1, max(0.6, d * 0.6), ORO, 14),
                     senala(*en_pieza([(650, 545)], *NERV)[0], 0.5, d - 0.05, 70, ORO)],
             cam(1.05, 1.15, (640, 1100)), "corte", hud=[cap(0.1, d - 0.05, "NERVIO DE LA NARIZ", "#141414", "#ffd23fe6", 92, y=560)], sfx=[(0.1, "trazo", -18)])


@v.plano(89, "pasa muy cerca del de la luz de los ojos: el nervio cian del ojo se dibuja justo al lado")
def _(d):
    return P(NOCHE, [BG("bg_cerebro"), cabeza(), nervio(ilus_1209g.NERVIO_NARIZ, 0.0, 0.01, ORO, 14),
                     nervio(ilus_1209g.NERVIO_OPTICO, 0.1, max(0.6, d * 0.5), CIAN, 14),
                     flecha(en_pieza([(470, 400), (470, 465)], *NERV), 0.7, 0.9, "#ffffff", 6, z=0.62), flecha(en_pieza([(470, 465), (470, 400)], *NERV), 0.7, 0.9, "#ffffff", 6, z=0.62)],
             cam(1.05, 1.2, (580, 1050)), "corte", hud=[cap(0.1, d - 0.05, "MUY CERCA", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.2, "trazo", -18), (0.7, "tic", -18)])


@v.plano(99, "con un golpe de luz: el sol estalla de brillo")
def _(d):
    return P(CALIDO, [BG("bg_playa_verano"), brillo(540, 900, 700, "#ffffff", 0.0, 0.5, keys=[{"t": 0, "op": 0}, {"t": 0.15, "op": 1}, {"t": d, "op": 0.5}])]
             + sol_grande(540, 900, 600, keys=[{"t": 0, "escala": 0.5}, {"t": 0.2, "escala": 1.2, "ease": "salida"}, {"t": d, "escala": 1.1, "rot": 20}]),
             cam(1.0, 1.1, (540, 950), temblor=4), "corte", hud=[cap(0.1, d - 0.05, "¡LUZ!", "#141414", "#ffd23fe6", 140, y=600)], sfx=[(0.05, "brillo", -12)], energia=0.8)


@v.plano(104, "el cerebro confunde una señal con la otra: el cerebro se enciende y las dos señales se mezclan")
def _(d):
    return P(NOCHE, [BG("bg_cerebro"), OB("cerebro_brillo", 540, 1100, 900, z=0.5, keys=late(0.2, 3, 0.06, 0.4)),
                     flecha([[100, 1100], [400, 1060], [700, 1160], [1000, 1120]], 0.05, max(0.6, d * 0.5), CIAN, 12, z=0.6),
                     flecha([[100, 1160], [400, 1180], [700, 1060], [1000, 1060]], 0.15, max(0.7, d * 0.55), ORO, 12, z=0.6)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "SE CONFUNDE", "#ffffff", "#ff3df2e6", 110, y=600)], sfx=[(0.1, "senal", -18), (0.4, "zap", -18)])


@v.plano(112, "y estornudas: la cara estornuda hacia la cámara")
def _(d):
    return P(CALIDO, [BG("bg_playa_verano")] + sol_grande(840, 480, 280) + estornuda(540, 1150, 1100, 0.15, d),
             cam(1.1, 1.25, (540, 1050), temblor=6), "corte", sfx=[(0.1, "golpe", -12), (0.15, "whoosh", -14)], energia=0.9)


@v.plano(114, "pasa más al salir de un sitio oscuro: alguien sale de la oscuridad a la luz cegadora")
def _(d):
    s = C.SUELO["bg_salida_luz"]
    return P(["#1a120c", "#0a0604"], [BG("bg_salida_luz"), PZ("ach_pie", 540, s, 640, z=0.5, keys=[{"t": 0, "y": 1300, "escala": 0.8, "op": 0.6}, {"t": d, "escala": 1.0, "op": 1.0, "ease": "suave"}]),
                                      brillo(540, 820, 380, "#fff6e0", 0.6, 0.45, keys=[{"t": 0, "op": 0.4}, {"t": d, "op": 1}])],
             cam(1.0, 1.1, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "SALIR A LA LUZ", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(122, "y se hereda: la doble hélice gira")
def _(d):
    return P(NOCHE, [BG("bg_esp_violeta"), brillo(540, 1100, 400, MAG, 0.3, 0.3), polvo("#ffffff", 30, sem=9), OB("adn", 540, 1100, 340, z=0.5, keys=[{"t": 0, "rot": -20, "escala": 0.8}, {"t": d, "rot": 20, "escala": 1.0}])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "SE HEREDA", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.1, "brillo", -18)])


def familia(d, t_luz, hijos=True, estornudo=False):
    els = [BG("bg_playa_verano")] + sol_grande(880, 440, 220)
    els += [PZ("padre", 250, SP, 760, z=0.5), PZ("madre", 470, SP, 740, z=0.5),
            brillo(470, 1150, 200, AMBAR, 0.7, 0.49, keys=[{"t": 0, "op": 0}, {"t": t_luz, "op": 0}, {"t": t_luz + 0.15, "op": 1}])]
    if hijos:
        els += [PZ("hija", 700, SP, 560, z=0.5, keys=aparece(0.05, 0.35)), PZ("hijo", 890, SP, 560, z=0.5, keys=aparece(0.15, 0.35))]
    if estornudo:
        els.append(OB("estornudo", 890, 1110, 260, z=0.6, keys=[{"t": 0, "op": 0, "escala": 0.3}, {"t": 0.4, "op": 0}, {"t": 0.45, "op": 1}, {"t": 0.9, "escala": 1.2}]))
    return els


@v.plano(125, "si tu padre o tu madre lo tienen: el padre y la madre al sol; la madre se ilumina")
def _(d):
    return P(CIELO, familia(d, 0.4, hijos=False), cam(1.0, 1.04, (400, 1150)), "corte",
             hud=[cap(0.1, d - 0.05, "PADRE O MADRE", "#141414", "#ffb060e6", 104, y=600)], sfx=[(0.45, "pop", -20)])


@v.plano(133, "tienes la mitad de probabilidades: llegan los dos hijos; uno de los dos se enciende")
def _(d):
    els = familia(d, 0.0) + [brillo(890, 1220, 160, AMBAR, 0.7, 0.49, keys=[{"t": 0, "op": 0}, {"t": 0.5, "op": 0}, {"t": 0.65, "op": 1}])]
    return P(CIELO, els, cam(1.0, 1.04, (560, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 50, max(0.6, d * 0.5), " %", tam=140, color="#141414", capsula="#5dff8ae6", y=600, miles=False)], sfx=[(0.6, "ding", -18)])


@v.plano(138, "¿a alguien de tu familia le pasa?: el hijo estornuda al sol")
def _(d):
    return P(CIELO, familia(d, 0.0, estornudo=True), cam(1.0, 1.1, (600, 1150), (760, 1150)), "corte",
             hud=[cap(0.1, d - 0.05, "¿Y EN TU FAMILIA?", "#ffffff", "#ff3df2e6", 96, y=560)], sfx=[(0.45, "pop", -16)])


@v.plano(143, "bucle: la cara enorme vuelve a mirar al sol")
def _(d):
    return P(CALIDO, [BG("bg_playa_verano")] + sol_grande(820, 520, 360) + [cara("ach_mira", 540, 1150, 1050, [{"t": 0, "escala": 0.95}, {"t": d, "escala": 1.02}])],
             cam(1.0, 1.1, (540, 1050)), "corte", sfx=[(0.1, "brillo", -20)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(15, "micro: 1 de cada 3")(micro(CIELO, lambda d: [BG("bg_amanecer")] + gente(6, 2, 0.0, y=1150, ancho=210, color=AMBAR), "1/3", cap_f="#ffb060e6", foco=(400, 1100)))
v.plano(31, "micro: el pergamino de cerca")(micro(ANTIGUO, lambda d: [BG("bg_estudio_1800"), OB("pergamino", 540, 1150, 700, z=0.5, keys=[{"t": 0, "rot": 4}, {"t": d, "rot": 1}]), brillo(540, 1100, 300, "#ffe0a8", 0.4, 0.4)],
                                                      "2.000", sfx="tic", foco=(540, 1100)))
v.plano(96, "micro: el ojo de cerca")(micro(NOCHE, lambda d: [BG("bg_cerebro"), OB("ojo", 540, 1100, 1000, z=0.5), OB("rayo_sol", 200, 1000, 600, z=0.6, keys=[{"t": 0, "rot": 25}])], None, sfx="tic", foco=(560, 1100)))

golpes(v, n=7, deja=1.3, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-g-02-estornudo-sol", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1220, "db": -13},
            claves=["sol", "estornudas", "raro", "tres", "fótico", "Aristóteles", "mil", "calor", "nariz", "Bacon", "cerrados", "estornudó",
                    "ojos", "cables", "cruzados", "nervio", "cerca", "luz", "cerebro", "confunde", "oscuro", "hereda", "padre", "madre", "mitad", "familia"],
            ep_extra={"sfx_bajo_voz": True})
