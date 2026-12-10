"""02 · El búho no puede mover los ojos (y gira la cabeza unos 270°) — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-i.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210i as C  # noqa: E402
from comun_1210i import *  # noqa: E402,F401,F403
import ilus_1210i  # noqa: E402

SVG = ilus_1210i.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NOCHE = ["#060a1e", "#1a2a48"]
LAB = ["#0e1426", "#0a0e1a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


def cabeza(x, y, ancho, d, giros=(), z=0.55, parpadeo=None, keys=None):
    """La cabeza del búho. `giros` = [(t0, dur), ...]: cada giro aplasta la cara (ex → 0) y aparece la nuca, y el siguiente
    vuelve a la cara (media vuelta cada uno). `parpadeo` = t del parpadeo. `keys` comunes (posición, inclinación)."""
    base = list(keys or [])
    cara, nuca, ojos = [{"t": 0, "ex": 1.0, "op": 1}], [{"t": 0, "ex": 0.05, "op": 0}], [{"t": 0, "op": 0}]
    de_cara = True
    for t0, du in giros:
        m = t0 + du / 2
        if de_cara:
            cara += [{"t": t0, "ex": 1.0, "op": 1}, {"t": m, "ex": 0.05, "op": 1, "ease": "entrada"}, {"t": m + 0.001, "op": 0}]
            nuca += [{"t": m, "ex": 0.05, "op": 0}, {"t": m + 0.001, "op": 1}, {"t": t0 + du, "ex": 1.0, "ease": "salida"}]
        else:
            nuca += [{"t": t0, "ex": 1.0, "op": 1}, {"t": m, "ex": 0.05, "op": 1, "ease": "entrada"}, {"t": m + 0.001, "op": 0}]
            cara += [{"t": m, "ex": 0.05, "op": 0}, {"t": m + 0.001, "op": 1}, {"t": t0 + du, "ex": 1.0, "ease": "salida"}]
        de_cara = not de_cara
    els = [OB("buho_cabeza", x, y, ancho, z=z, keys=base + cara), OB("buho_cabeza_espalda", x, y, ancho, z=z, keys=base + nuca)]
    if parpadeo is not None:
        ojos += [{"t": parpadeo, "op": 0}, {"t": parpadeo + 0.001, "op": 1}, {"t": parpadeo + 0.16, "op": 1}, {"t": parpadeo + 0.161, "op": 0}]
        els.append(OB("buho_cabeza_cerrados", x, y, ancho, z=z + 0.005, keys=base + ojos))
    return els


def buho(x, y_rama, ancho, d, giros=(), parpadeo=None, keys=None, z=0.5, con_rama=True):
    """Búho entero posado en la rama: cuerpo de `ancho` px y la cabeza encima, en su cuello."""
    s = ancho / 700
    yc = y_rama - (790 - 410) * s
    cuello_y = yc + (150 - 410) * s
    wh = ancho * 0.95
    yh = cuello_y - (540 - 280) * wh / 640 + 30 * s
    els = []
    if con_rama:
        els.append(OB("rama", x, y_rama + 40 * s, 1300, z=z - 0.02))
    els.append(OB("buho_cuerpo", x, yc, ancho, z=z, keys=list(keys or [])))
    els += cabeza(x, yh, wh, d, giros, z + 0.02, parpadeo, keys=keys)
    return els


def arco(cx, cy, r, a0, a1, t0, t1, color=CIAN, g=12, n=24):
    import math
    pts = [[cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n)) * 0.55] for k in range(n + 1)]
    return flecha(pts, t0, t1, color, g, z=0.7)


@v.plano(0, "gancho: la cabeza del búho enorme, ojos fijos, se balancea y parpadea; los ojos no se mueven")
def _(d):
    return P(NOCHE, [BG("bg_bosque_noche")] + cabeza(540, 1120, 1000, d, parpadeo=min(0.9, d * 0.6),
                                                   keys=arranque(540, 1120, d, "abajo", 220, 20) + [{"t": 0.4, "rot": 0}, {"t": d * 0.5, "rot": -9, "ease": "suave"}, {"t": d, "rot": 7, "ease": "suave"}])
             + [brillo(430, 1080, 90, "#ffb030", 0.5, 0.6, pulso=[0.2, 0.6]), brillo(650, 1080, 90, "#ffb030", 0.5, 0.6, pulso=[0.2, 0.6])],
             cam(1.1, 1.0, (540, 1100)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.2, "senal", -18)])


@v.plano(5, "son dos tubos fijos: rayos X de la cabeza; los dos ojos-tubo brillan en cian")
def _(d):
    return P(NOCHE, [BG("bg_bosque_noche"), OB("buho_rayos", 540, 1100, 950, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                     senala(430, 1080, 0.25, d - 0.05, 120, CIAN), senala(650, 1080, 0.35, d - 0.05, 120, CIAN)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "2 TUBOS", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.05, "zap", -18), (0.3, "brillo", -20)])


@v.plano(9, "no son bolas como los tuyos: tu ojo redondo y el ojo-tubo del búho, en corte, lado a lado")
def _(d):
    return P(LAB, [BG("bg_seccion_cabeza"), OB("corte_ojo", 300, 840, 400, z=0.5, keys=aparece(0.0, 0.3)), OB("ojo_buho_corte", 650, 1130, 700, z=0.5, keys=aparece(0.25, 0.3)),
                   rotulo(0.2, d + 1, "TÚ", tam=70, color="#ffffff", capsula="#2a2a40e6", x=200, y=1060), rotulo(0.45, d + 1, "BÚHO", tam=70, color="#141414", capsula="#ffd23fe6", x=650, y=1190)],
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[cap(0.1, d - 0.05, "¿BOLAS?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.05, "pop", -18), (0.3, "pop", -18)])


@v.plano(15, "los sujeta un anillo de hueso dentro del cráneo: el ojo-tubo de cerca y el anillo de placas de hueso que se ilumina")
def _(d):
    return P(LAB, [BG("bg_seccion_cabeza"), OB("ojo_buho_corte", 560, 1150, 1050, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.08}]),
                   senala(380, 970, 0.3, d - 0.05, 110, ORO), senala(380, 1330, 0.45, d - 0.05, 110, ORO)],
             cam(1.0, 1.08, (480, 1150)), "corte", hud=[cap(0.15, d - 0.05, "ANILLO DE HUESO", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.3, "golpe", -20), (0.45, "golpe", -22)])


@v.plano(24, "por eso el búho, para mirar a un lado, gira toda la cabeza: el búho en la rama gira la cabeza hasta ver la nuca")
def _(d):
    t0 = max(0.5, d * 0.35)
    return P(NOCHE, [BG("bg_bosque_noche")] + buho(540, 1500, 640, d, giros=[(t0, 0.5)], parpadeo=0.2) + [arco(540, 820, 360, 200, 340, t0, t0 + 0.5, CIAN)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "GIRA LA CABEZA", "#141414", "#2ff3ffe6", 100, y=560)], sfx=[(t0, "whoosh", -16)])


@v.plano(37, "hasta unos doscientos setenta grados: la cabeza da media vuelta y sigue, con un arco que se dibuja y el contador")
def _(d):
    t0 = 0.15
    du = max(0.5, (d - 0.4) / 2)
    return P(NOCHE, [BG("bg_bosque_noche")] + buho(540, 1560, 600, d, giros=[(t0, du), (t0 + du, du)]) + [arco(540, 900, 380, -90, 180, t0, t0 + 2 * du, ORO, 14)],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 270, t0 + 2 * du, "°", tam=140, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(t0, "whoosh", -16), (t0 + du, "whoosh", -18)])


@v.plano(42, "tres cuartos de vuelta: la cabeza de frente con un círculo de tres cuartos alrededor")
def _(d):
    return P(NOCHE, [BG("bg_bosque_noche")] + cabeza(540, 1150, 720, d, keys=[{"t": 0, "rot": -10}, {"t": d, "rot": 10, "ease": "suave"}])
             + [arco(540, 1150, 480, -90, 180, 0.05, max(0.5, d * 0.6), LIMA, 16, 30)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "3/4 DE VUELTA", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(0.05, "trazo", -20)])


@v.plano(46, "a ti, un giro así te podría dañar las arterias del cuello: una persona gira la cabeza, el cuello se pone rojo y tiembla")
def _(d):
    return P(OSC, [BG("bg_oficina_gris"), OB("persona_gira", 540, 1250, 1100, z=0.5, keys=tiembla(540, 1250, 0.4, d, 5)),
                   flecha([[490, 1390], [500, 1470], [490, 1560]], 0.3, 0.7, ROJO, 14, punta=False, z=0.6),
                   flecha([[600, 1390], [590, 1470], [600, 1560]], 0.35, 0.75, ROJO, 14, punta=False, z=0.6),
                   brillo(545, 1460, 150, ROJO, 0.5, 0.58, pulso=[0.3, 0.4])],
             cam(1.0, 1.08, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¡LAS ARTERIAS!", "#ffffff", "#ff3d3de6", 100, y=560)],
             sfx=[(0.2, "roce", -18), (0.4, "impacto", -18)], energia=0.7)


@v.plano(58, "¿y por qué a él no le pasa nada?: el búho, tranquilo, parpadea mirando a cámara")
def _(d):
    return P(NOCHE, [BG("bg_via_lactea")] + buho(540, 1620, 760, d, parpadeo=d * 0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}]),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿POR QUÉ?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(67, "en dos mil trece, un equipo de la Universidad Johns Hopkins: el laboratorio, una investigadora y un médico")
def _(d):
    s = C.SUELO["bg_laboratorio"]
    return P(LAB, [BG("bg_laboratorio"), PZ("investigadora", 330, s, 900, z=0.5, keys=aparece(0.05, 0.3)), PZ("medico_1", 750, s, 920, z=0.5, keys=aparece(0.2, 0.3)),
                   brillo(540, 500, 400, "#9fd8ff", 0.4, 0.1, pulso=[0.1, 1.2])],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2013, max(0.6, d * 0.4), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=560),
                  rotulo(0.6, d - 0.05, "JOHNS HOPKINS", tam=60, color="#ffffff", capsula="#c0392be6", y=690)],
             sfx=[(0.1, "tic", -20), (0.6, "pop", -20)])


@v.plano(78, "estudió doce búhos muertos por causas naturales: doce cabezas de búho con los ojos cerrados se van colocando en fila")
def _(d):
    els = [BG("bg_laboratorio")]
    for i in range(12):
        fila, col = divmod(i, 4)
        x, y = 200 + col * 230, 900 + fila * 260
        ti = 0.05 + i * min(0.1, d / 16)
        els.append(OB("buho_cabeza_cerrados", x, y, 220, z=0.5, keys=[{"t": 0, "op": 0, "escala": 0}, {"t": ti, "op": 0, "escala": 0}, {"t": ti + 0.25, "op": 1, "escala": 1.0, "ease": "elastico"}]))
    return P(LAB, els, cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 12, min(1.3, d * 0.6), " BÚHOS", tam=110, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "pop", -20), (0.5, "pop", -20), (0.9, "pop", -20)])


@v.plano(85, "les inyectaron tinte: la jeringa avanza y el tinte azul baja")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("buho_cabeza_cerrados", 760, 1150, 520, z=0.45),
                   OB("jeringa", 380, 1150, 760, z=0.55, keys=[{"t": 0, "x": 200}, {"t": max(0.4, d * 0.6), "x": 380, "ease": "salida"}]),
                   brillo(700, 1150, 160, "#5ac8ff", 0.5, 0.56, keys=[{"t": 0, "op": 0}, {"t": max(0.4, d * 0.6), "op": 1}])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "TINTE", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "roce", -20), (0.4, "burbuja", -20)])


@v.plano(88, "y los escanearon: el anillo del escáner se enciende y aparece la radiografía de la cabeza")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("escaner", 540, 1250, 1000, z=0.45, keys=aparece(0.0, 0.3)),
                   OB("buho_rayos", 540, 1170, 330, z=0.5, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 1}, {"t": d, "escala": 1.05}]),
                   brillo(540, 1170, 220, CIAN, 0.6, 0.49, pulso=[0.3, 0.5])],
             cam(1.0, 1.06, (540, 1170)), "corte", hud=[cap(0.1, d - 0.05, "ESCÁNER", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.1, "zap", -18), (0.3, "senal", -20)])


@v.plano(91, "el búho tiene catorce vértebras en el cuello: la columna del cuello del búho se arma vértebra a vértebra")
def _(d):
    return P(LAB, [BG("bg_seccion_cabeza"), OB("cuello_buho", 540, 1180, 380, z=0.5, keys=[{"t": 0, "ey": 0.2, "y": 1500}, {"t": max(0.5, d * 0.5), "ey": 1.0, "y": 1180, "ease": "elastico"}])],
             cam(1.0, 1.04, (540, 1180)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 14, max(0.5, d * 0.5), " VÉRTEBRAS", tam=100, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "tictac", -22, {"dur": 0.8})])


@v.plano(99, "el doble que tú: tu cuello de siete vértebras al lado del del búho")
def _(d):
    return P(LAB, [BG("bg_seccion_cabeza"), OB("cuello_buho", 700, 1100, 300, z=0.5), OB("cuello_humano", 300, 1300, 300, z=0.5, keys=aparece(0.0, 0.3)),
                   rotulo(0.15, d + 1, "TÚ: 7", tam=70, color="#ffffff", capsula="#2a2a40e6", x=300, y=930), rotulo(0.3, d + 1, "BÚHO: 14", tam=70, color="#141414", capsula="#ffd23fe6", x=700, y=1190)],
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[cap(0.1, d - 0.05, "×2", "#141414", "#5dff8ae6", 150, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(103, "los agujeros por donde pasan sus arterias: el corte del hueso con la arteria roja en un túnel enorme lleno de aire")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("vertebra_buho", 540, 1150, 900, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "escala": 1.0}, {"t": d, "escala": 1.06}]),
                   flecha([[180, 820], [380, 1010]], 0.4, 0.8, ROJO, 10, z=0.6)],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "ARTERIA", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(0.1, "pop", -18), (0.4, "burbuja", -20)])


@v.plano(110, "son unas diez veces más anchos que ellas: al lado, tu hueso: el túnel justo del tamaño de la arteria")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("vertebra_humana", 270, 1080, 380, z=0.5, keys=aparece(0.0, 0.3)), OB("vertebra_buho", 740, 1000, 560, z=0.5),
                   rotulo(0.15, d + 1, "TÚ", tam=64, color="#ffffff", capsula="#2a2a40e6", x=270, y=1190), rotulo(0.25, d + 1, "BÚHO", tam=64, color="#141414", capsula="#ffd23fe6", x=740, y=1190)],
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[cap(0.1, d - 0.05, "×10 MÁS ANCHOS", "#141414", "#5dff8ae6", 100, y=560)], sfx=[(0.1, "golpe", -18)])


@v.plano(118, "y bajo la cabeza, las arterias se ensanchan como depósitos de sangre de reserva: la arteria se hincha y late")
def _(d):
    return P(LAB, [BG("bg_seccion_cabeza"), OB("buho_rayos", 540, 760, 420, z=0.4, keys=[{"t": 0, "op": 0.7}]),
                   OB("arteria_deposito", 540, 1320, 520, z=0.5, keys=[{"t": 0, "ex": 0.5}, {"t": max(0.5, d * 0.35), "ex": 1.0, "ease": "elastico"}] + late(max(0.6, d * 0.4), 4, 0.08, 0.5)),
                   brillo(540, 1220, 200, ROJO, 0.5, 0.49, pulso=[0.25, 0.5])],
             cam(1.0, 1.06, (540, 1150)), "corte",
             hud=[cap(0.1, d * 0.5, "DEPÓSITOS", "#ffffff", "#ff3d3de6", 110, y=560), cap(d * 0.5 + 0.05, d - 0.05, "SANGRE DE RESERVA", "#ffffff", "#ff3d3de6", 90, y=560)],
             sfx=[(0.3, "golpe", -20), (0.8, "golpe", -22), (1.3, "golpe", -22)])


@v.plano(132, "así su cerebro nunca se queda sin riego: el búho gira la cabeza en la rama y una luz late en su cabeza")
def _(d):
    return P(NOCHE, [BG("bg_cerebro")] + buho(540, 1560, 640, d, giros=[(0.3, 0.5), (0.9, 0.5)]) + [brillo(540, 700, 160, LIMA, 0.35, 0.4, pulso=[0.25, 0.6])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "SIEMPRE CON RIEGO", "#141414", "#5dff8ae6", 96, y=560)], sfx=[(0.3, "whoosh", -18), (0.9, "whoosh", -18)])


@v.plano(140, "¿hasta dónde giras tú? (bucle): la cabeza enorme del búho gira y vuelve a mirarte")
def _(d):
    du = max(0.4, (d - 0.3) / 2)
    return P(NOCHE, [BG("bg_bosque_noche")] + cabeza(540, 1120, 1000, d, giros=[(0.1, du), (0.1 + du, du)]),
             cam(1.0, 1.1, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿Y TÚ?", "#141414", "#ff3df2e6", 130, y=560)], sfx=[(0.1, "whoosh", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(20, "micro: las placas de hueso de cerca")(micro(LAB, lambda d: [BG("bg_seccion_cabeza"), OB("ojo_buho_corte", 760, 1300, 1600, z=0.5), brillo(380, 1000, 160, ORO, 0.4, 0.55, pulso=[0.2, 0.3])], None, sfx="golpe", foco=(500, 1150)))
v.plano(75, "micro: la radiografía del búho")(micro(LAB, lambda d: [BG("bg_laboratorio"), OB("buho_rayos", 540, 1100, 800, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]), brillo(540, 1100, 300, CIAN, 0.4, 0.45, pulso=[0.2, 0.3])],
                                                    None, sfx="zap", foco=(540, 1100)))
v.plano(127, "micro: el depósito de sangre de cerca")(micro(LAB, lambda d: [BG("bg_seccion_cabeza"), OB("arteria_deposito", 540, 1250, 900, z=0.5, keys=late(0.0, 2, 0.08, 0.3)), brillo(540, 1050, 240, ROJO, 0.4, 0.45, pulso=[0.25, 0.3])],
                                                            None, sfx="golpe", foco=(540, 1050)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-i-02-buho-ojos", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1211, "db": -13},
            claves=["ojos", "tubos", "fijos", "bolas", "anillo", "hueso", "cráneo", "búho", "cabeza", "doscientos", "setenta", "cuartos",
                    "arterias", "cuello", "nada", "trece", "Johns", "Hopkins", "doce", "tinte", "escanearon", "catorce", "doble", "agujeros",
                    "diez", "anchos", "depósitos", "reserva", "cerebro", "riego", "giras"],
            ep_extra={"sfx_bajo_voz": True})
