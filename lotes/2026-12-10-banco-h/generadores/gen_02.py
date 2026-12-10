"""02 · El caballito de mar macho da a luz — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-h.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210h as C  # noqa: E402
from comun_1210h import *  # noqa: E402,F401,F403
import ilus_1210h  # noqa: E402

SVG = ilus_1210h.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
MAR = ["#0b3a62", "#04182c"]
ALBA = ["#3a7aa8", "#061a30"]
ROSA = ["#2a0a1a", "#14040c"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


def prad(alba=False, n=None):
    return BG(n or ("bg_pradera_alba" if alba else "bg_pradera"))


def bolsa_xy(x, y, ancho, abre=True):
    """Dónde queda la bolsa (abierta o llena) de las piezas `macho_*` (600×1000) dibujadas en (x, y) con `ancho`."""
    s = ancho / 600
    return (x + (188 if abre else 126) * s, y + (100 if abre else 120) * s)


def nada(x, y, d, amp=18, periodo=1.6, rot=4, extra=None):
    """Claves de un caballito que flota: sube y baja despacio y se balancea."""
    ks, t, s = [{"t": 0, "x": x, "y": y, "rot": -rot}], periodo / 2, 1
    while t < d + periodo / 2:
        ks.append({"t": round(t, 3), "y": y - s * amp, "rot": rot * s, "ease": "suave"})
        t += periodo / 2
        s = -s
    return ks + list(extra or [])


def salen(x, y, t0, d, hacia=(900, 700), n="crias", ancho=700, z=0.6):
    """Nube de crías que sale disparada desde la bolsa (x, y) hacia `hacia`, creciendo."""
    return OB(n, x, y, ancho, z=z, keys=[{"t": 0, "op": 0, "escala": 0.05, "x": x, "y": y}, {"t": t0, "op": 0, "escala": 0.05, "x": x, "y": y},
                                         {"t": t0 + 0.05, "op": 1}, {"t": min(d, t0 + 0.9), "escala": 1.0, "x": hacia[0], "y": hacia[1], "ease": "salida"},
                                         {"t": d, "x": hacia[0] + 40, "y": hacia[1] - 40, "rot": 6}])


def burbujas(sem=1):
    return polvo("#dff6ff", 30, (100, 500, 980, 1500), sem)


@v.plano(0, "gancho: un caballito de mar macho enorme abre la bolsa y salen disparadas decenas de crías")
def _(d):
    x, y = 380, 1150
    bx, by = bolsa_xy(x, y, 720)
    return P(MAR, [prad(), OB("macho_parto", x, y, 720, z=0.5, keys=arranque(x, y, d, "izquierda", 160, 30)),
                   OB("crias", 760, 1000, 700, z=0.6, keys=[{"t": 0, "x": bx + 120, "y": by - 40, "escala": 0.45, "op": 1},
                                                           {"t": min(d, 0.9), "x": 800, "y": 900, "escala": 1.0, "ease": "salida"}, {"t": d, "x": 840, "y": 860, "rot": 6}]),
                   salen(bx, by, 0.25, d, (760, 1300), "crias_pocas", 560, 0.61), burbujas()],
             cam(1.15, 1.0, (560, 1080)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.15, "burbuja", -14), (0.4, "burbuja", -16)], energia=0.6)


@v.plano(5, "es un caballito de mar: el macho entero flota en la pradera marina")
def _(d):
    return P(MAR, [prad(), OB("macho", 540, 1000, 640, z=0.5, keys=nada(540, 1000, d) + aparece(0.0, 0.3)), burbujas(2)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "CABALLITO DE MAR", "#141414", "#ffd23fe6", 80, y=560)], sfx=[(0.1, "burbuja", -18)])


@v.plano(10, "aquí, el embarazo es cosa del macho: el macho con la bolsa llena y un anillo que la señala")
def _(d):
    x, y = 500, 1050
    bx, by = bolsa_xy(x, y, 760, abre=False)
    return P(MAR, [prad(), OB("macho_embarazado", x, y, 760, z=0.5, keys=nada(x, y, d, 10, 1.4, 3)), senala(bx, by - 10, 0.3, d - 0.05, 120, ORO)],
             cam(1.0, 1.08, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "ES DEL MACHO", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.3, "ding", -18)])


@v.plano(17, "primero, la pareja baila al amanecer: el macho y la hembra se miran y giran juntos con la luz cálida")
def _(d):
    return P(ALBA, [prad(True), OB("macho", 360, 1050, 520, z=0.5, keys=nada(360, 1050, d, 30, 1.2, 8, [{"t": d, "x": 400}])),
                    OB("hembra_izq", 720, 1050, 520, z=0.5, keys=nada(720, 1080, d, 30, 1.2, 8, [{"t": d, "x": 680}])),
                    brillo(540, 500, 400, "#ffd8a8", 0.4, 0.3, pulso=[0.1, 2.0]), burbujas(3)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "AL AMANECER", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.2, "brillo", -18)])


@v.plano(23, "con las colas entrelazadas: de cerca, las dos colas enroscadas una con otra")
def _(d):
    return P(ALBA, [prad(True), OB("macho", 380, 860, 700, z=0.5, keys=[{"t": 0, "rot": -22}, {"t": d, "rot": -26, "y": 840, "ease": "suave"}]),
                    OB("hembra_izq", 700, 860, 700, z=0.51, keys=[{"t": 0, "rot": 22}, {"t": d, "rot": 26, "y": 840, "ease": "suave"}]),
                    senala(540, 1290, 0.2, d - 0.05, 150, MAG)],
             cam(1.0, 1.08, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "COLAS UNIDAS", "#141414", "#ff3df2e6", 110, y=560)], sfx=[(0.2, "pop", -18)])


@v.plano(27, "después, la hembra deja sus huevos: un racimo naranja pasa de la hembra a la bolsa del macho")
def _(d):
    xm, xh, y = 330, 760, 1050
    bx, by = bolsa_xy(xm, y, 600, abre=False)
    t1 = max(0.6, d * 0.6)
    return P(MAR, [prad(), OB("macho", xm, y, 600, z=0.5, keys=nada(xm, y, d, 8, 1.4, 3)),
                   OB("hembra_izq", xh, y - 40, 600, z=0.5, keys=nada(xh, y - 40, d, 8, 1.4, 3, [{"t": 0, "x": xh + 40}, {"t": d, "x": xh - 40}])),
                   OB("huevos", 680, 1150, 240, z=0.6, keys=[{"t": 0, "x": 690, "y": 1180, "escala": 0.6, "op": 0}, {"t": 0.15, "op": 1},
                                                            {"t": t1, "x": bx, "y": by, "escala": 0.9, "ease": "suave"}, {"t": d, "op": 0.6, "escala": 0.5}]),
                   flecha([[640, 1260], [bx + 60, by + 120]], 0.2, t1, ORO, 8, z=0.62)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "HUEVOS", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.2, "burbuja", -16)])


@v.plano(33, "dentro de una bolsa que el macho tiene en la tripa: primer plano de la bolsa, que se ilumina")
def _(d):
    x, y = 420, 980
    bx, by = bolsa_xy(x, y, 1100, abre=False)
    return P(MAR, [prad(), OB("macho_embarazado", x, y, 1100, z=0.5, keys=nada(x, y, d, 8, 1.6, 2)),
                   brillo(bx, by, 220, "#ffe6b0", 0.5, 0.55, pulso=[0.15, 0.9]), senala(bx, by, 0.25, d - 0.05, 170, CIAN)],
             cam(1.05, 1.15, (bx - 40, by - 60)), "corte", hud=[cap(0.2, d - 0.05, "BOLSA", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.25, "ding", -18)])


@v.plano(44, "allí se fecundan: la bolsa por dentro, los huevos se encienden uno a uno")
def _(d):
    els = [BG("bg_cerebro"), OB("bolsa_corte", 540, 1050, 900, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "escala": 1.0}, {"t": d, "escala": 1.04}])]
    for i, (x, y) in enumerate(((390, 900), (540, 1050), (690, 1180))):
        els.append(brillo(x, y, 80, "#fff2b0", 0.6, 0.6, keys=[{"t": 0, "op": 0}, {"t": 0.3 + i * 0.15, "op": 0}, {"t": 0.4 + i * 0.15, "op": 1}]))
    return P(ROSA, els, cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "SE FECUNDAN", "#ffffff", "#ff3df2e6", 110, y=560)],
             sfx=[(0.3, "brillo", -18), (0.45, "brillo", -20), (0.6, "brillo", -20)])


@v.plano(51, "esa bolsa funciona como un útero: la bolsa por dentro, latiendo, con los embriones enroscados")
def _(d):
    return P(ROSA, [BG("bg_cerebro"), OB("bolsa_corte", 540, 1050, 980, z=0.5, keys=late(0.2, 3, 0.05, 0.5))],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "COMO UN ÚTERO", "#ffffff", "#ff3df2e6", 104, y=560)], sfx=[(0.2, "golpe", -20)])


@v.plano(57, "les da oxígeno y alimento: burbujas cian y gotas doradas entran en la bolsa")
def _(d):
    els = [BG("bg_cerebro"), OB("bolsa_corte", 540, 1050, 900, z=0.5)]
    for i in range(6):
        ti = 0.05 + i * 0.12
        x0 = 120 if i % 2 == 0 else 960
        els.append(flecha([[x0, 800 + i * 80], [540 + (x0 - 540) * 0.35, 950 + i * 40]], ti, ti + 0.4, CIAN if i % 2 == 0 else ORO, 8, z=0.6))
    return P(ROSA, els, cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "OXÍGENO", "#141414", "#2ff3ffe6", 120, y=560)],
             sfx=[(0.1, "burbuja", -18)])


@v.plano(62, "el embarazo dura entre diez días y seis semanas: el macho embarazado flota y corren los días")
def _(d):
    return P(MAR, [prad(n="bg_pradera_turquesa"), OB("macho_embarazado", 380, 1050, 700, z=0.5, keys=nada(380, 1050, d, 14, 1.4, 4)),
                   OB("calendario_taco", 820, 1150, 300, z=0.55, keys=aparece(0.1, 0.3) + late(0.5, 3, 0.08, 0.35))],
             cam(1.0, 1.05, (560, 1080)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 10, max(0.6, d * 0.45), " DÍAS", tam=120, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "tictac", -22, {"dur": 1.0})])


@v.plano(71, "según la especie: tres caballitos de colores y tamaños distintos, uno al lado del otro")
def _(d):
    return P(MAR, [prad(n="bg_pradera_turquesa"), OB("macho", 230, 1000, 380, z=0.5, keys=nada(230, 1000, d, 10, 1.2, 4) + aparece(0.0, 0.3)),
                   OB("hembra", 540, 980, 480, z=0.5, keys=nada(540, 980, d, 10, 1.4, 4) + aparece(0.12, 0.3)),
                   OB("cria", 850, 1020, 300, z=0.5, keys=nada(850, 1020, d, 10, 1.0, 4) + aparece(0.24, 0.3))],
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.05, d - 0.03, "ESPECIES", "#141414", "#5dff8ae6", 120, y=560)],
             sfx=[(0.0, "pop", -18), (0.12, "pop", -18), (0.24, "pop", -18)])


@v.plano(74, "y llega el parto: el macho embarazado tiembla, la bolsa a punto de reventar")
def _(d):
    return P(MAR, [prad(n="bg_pradera_turquesa"), OB("macho_embarazado", 500, 1050, 820, z=0.5, keys=tiembla(500, 1050, 0.1, d, 7, 0.05)), burbujas(7)],
             cam(1.05, 1.15, (560, 1150), temblor=3), "corte", hud=[cap(0.05, d - 0.05, "¡PARTO!", "#ffffff", "#ff3d3de6", 130, y=560)],
             sfx=[(0.05, "impacto", -16)], energia=0.8)


@v.plano(78, "el padre se dobla, se sacude con fuerza: el macho se encorva adelante y atrás a sacudidas")
def _(d):
    ks = [{"t": 0, "rot": 0}]
    t, s = 0.12, 1
    while t < d:
        ks.append({"t": round(t, 3), "rot": 16 * s, "ease": "salida"})
        t += 0.24
        s = -s
    return P(MAR, [prad(n="bg_pradera_turquesa"), OB("macho_embarazado", 520, 1050, 820, z=0.5, keys=ks), burbujas(8)] + lineas_vel(820, 950, 3, "#dff6ffaa"),
             cam(1.0, 1.06, (540, 1080), temblor=4), "corte", hud=[cap(0.15, d - 0.05, "SE SACUDE", "#141414", "#ffd23fe6", 120, y=560)],
             sfx=[(0.1, "whoosh", -16), (0.35, "whoosh", -18), (0.6, "whoosh", -18)], energia=0.85)


@v.plano(86, "y la bolsa se abre: la bolsa del macho se abre de golpe")
def _(d):
    x, y = 420, 1000
    bx, by = bolsa_xy(x, y, 1000)
    return P(MAR, [prad(), OB("macho_embarazado", x, y, 1000, z=0.5, keys=[{"t": 0, "op": 1}, {"t": 0.25, "op": 0}]),
                   OB("macho_parto", x, y, 1000, z=0.51, keys=[{"t": 0, "op": 0}, {"t": 0.25, "op": 1}, {"t": d, "rot": 3}]),
                   senala(bx, by, 0.25, d - 0.05, 110, ROJO)],
             cam(1.1, 1.2, (bx - 60, by - 100)), "corte", hud=[cap(0.25, d - 0.05, "SE ABRE", "#ffffff", "#ff3d3de6", 130, y=560)], sfx=[(0.25, "pop", -14)])


@v.plano(91, "las crías salen disparadas, en nubes: oleadas de crías salen de la bolsa")
def _(d):
    x, y = 300, 1050
    bx, by = bolsa_xy(x, y, 760)
    return P(MAR, [prad(), OB("macho_parto", x, y, 760, z=0.5, keys=nada(x, y, d, 8, 0.8, 5)),
                   salen(bx, by, 0.05, d, (800, 800)), salen(bx, by, 0.4, d, (760, 1250), "crias_pocas", 600, 0.61),
                   salen(bx, by, 0.8, d, (900, 1050), "crias_pocas", 500, 0.62), burbujas(9)],
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.2, d - 0.05, "¡EN NUBES!", "#141414", "#2ff3ffe6", 120, y=560)],
             sfx=[(0.05, "burbuja", -14), (0.4, "burbuja", -16), (0.8, "burbuja", -16)], energia=0.85)


@v.plano(97, "cientos de golpe: la pantalla se llena de crías")
def _(d):
    return P(MAR, [prad(n="bg_agua_abierta")] + [OB("crias", 300 + 480 * (i % 2), 800 + 380 * (i // 2), 600, z=0.6, keys=[{"t": 0, "op": 0, "escala": 0.6}, {"t": 0.1 + i * 0.1, "op": 1, "escala": 1.0, "ease": "salida"}, {"t": d, "y": 760 + 380 * (i // 2)}]) for i in range(4)],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[cap(0.1, d - 0.05, "CIENTOS", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.1, "burbuja", -16), (0.3, "burbuja", -18)])


@v.plano(100, "y a veces más de mil: todavía más crías y corre la cifra")
def _(d):
    return P(MAR, [prad(n="bg_agua_abierta")] + [OB("crias", 200 + 340 * (i % 3), 700 + 300 * (i // 3), 480, z=0.6, keys=[{"t": 0, "op": 0.0}, {"t": 0.05 + i * 0.05, "op": 1}, {"t": d, "y": 680 + 300 * (i // 3), "rot": 4}]) for i in range(9)],
             cam(1.05, 1.0, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 1000, max(0.6, d * 0.55), "", contar_prefijo="+", tam=140, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.1, "subida", -18)], energia=0.9)


@v.plano(108, "caballitos diminutos y ya formados: la cría al lado del ojo del padre, minúscula")
def _(d):
    return P(MAR, [prad(), OB("macho", 380, 1200, 1100, z=0.45, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 2}]),
                   OB("cria", 760, 900, 110, z=0.55, keys=nada(760, 900, d, 10, 1.0, 10)), senala(760, 900, 0.3, d - 0.05, 90, CIAN)],
             cam(1.0, 1.05, (600, 1000)), "corte", hud=[cap(0.2, d - 0.05, "DIMINUTOS", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.3, "ding", -18)])


@v.plano(113, "sus padres en miniatura: el padre y la cría, con la misma forma, uno al lado del otro")
def _(d):
    return P(MAR, [prad(), OB("macho", 360, 1030, 600, z=0.5, keys=nada(360, 1030, d, 10, 1.4, 4)),
                   OB("cria", 800, 1230, 160, z=0.5, keys=nada(800, 1230, d, 10, 1.0, 6) + aparece(0.1, 0.3)),
                   flecha([[560, 1000], [740, 1180]], 0.2, 0.6, LIMA, 8, disc=[16, 10], z=0.6)],
             cam(1.0, 1.05, (560, 1080)), "corte", hud=[cap(0.2, d - 0.05, "EN MINIATURA", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(0.2, "pop", -18)])


@v.plano(117, "y desde ese momento se van solos: las crías suben y se alejan entre las hierbas")
def _(d):
    return P(MAR, [prad(n="bg_agua_abierta"), OB("crias", 540, 1100, 800, z=0.6, keys=[{"t": 0, "y": 1150, "escala": 1.0}, {"t": d, "y": 760, "escala": 0.7, "op": 0.6, "ease": "suave"}]),
                   OB("crias_pocas", 300, 1300, 500, z=0.6, keys=[{"t": 0, "x": 300}, {"t": d, "x": 120, "y": 1100, "op": 0.5, "ease": "suave"}]), burbujas(12)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "SE VAN SOLOS", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "burbuja", -18)])


@v.plano(124, "nadie los cuida: el padre se aleja hacia el otro lado y las crías quedan solas")
def _(d):
    return P(MAR, [prad(n="bg_pradera_noche"), OB("macho_izq", 700, 1000, 520, z=0.5, keys=[{"t": 0, "x": 700}, {"t": d, "x": 360, "ease": "suave"}] + nada(700, 1000, d, 10, 1.4, 3)[1:]),
                   OB("crias_pocas", 820, 1250, 420, z=0.6, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 8, "y": 1200}])],
             cam(1.0, 1.04, (540, 1080)), "corte", hud=[cap(0.02, d - 0.03, "NADIE LOS CUIDA", "#ffffff", "#ff3d3de6", 92, y=560)], sfx=[(0.15, "senal", -20)], energia=0.4)


@v.plano(127, "así que en esta familia, el que se pone de parto es él: el macho embarazado, enorme, con un anillo dorado")
def _(d):
    x, y = 470, 1050
    bx, by = bolsa_xy(x, y, 900, abre=False)
    return P(ALBA, [prad(True), OB("macho_embarazado", x, y, 900, z=0.5, keys=nada(x, y, d, 12, 1.6, 4)), senala(bx, by, 0.6, d - 0.05, 150, ORO),
                    brillo(bx, by, 200, "#ffe6b0", 0.4, 0.55, pulso=[0.12, 1.0])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "ES ÉL", "#141414", "#ffd23fe6", 140, y=560)], sfx=[(0.6, "ding", -18)])


@v.plano(140, "¿lo sabías? (bucle): el macho abre la bolsa y vuelven a salir las crías")
def _(d):
    x, y = 400, 1080
    bx, by = bolsa_xy(x, y, 900)
    return P(MAR, [prad(), OB("macho_parto", x, y, 900, z=0.5, keys=nada(x, y, d, 8, 1.0, 3)), salen(bx, by, 0.1, d, (820, 900)), burbujas()],
             cam(1.0, 1.1, (560, 1080)), "corte", sfx=[(0.1, "burbuja", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=560):
    def fn(d):
        return P(fondo, els(d) + [burbujas(20)], cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(60, "micro: alimento")(micro(ROSA, lambda d: [BG("bg_cerebro"), OB("bolsa_corte", 540, 1050, 1100, z=0.5, keys=late(0.0, 1, 0.06, 0.4))],
                                    "ALIMENTO", sfx="burbuja"))
v.plano(69, "micro: seis semanas")(micro(MAR, lambda d: [prad(n="bg_pradera_turquesa"), OB("macho_embarazado", 540, 1100, 900, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}])],
                                        "6 SEMANAS", sfx="tic", foco=(600, 1150)))

v.plano(13, "micro: la bolsa llena")(micro(MAR, lambda d: [prad(), OB("macho_embarazado", 420, 980, 1300, z=0.5)], None, sfx="tic", foco=(560, 1100)))
v.plano(96, "micro: una cría que pasa rozando")(micro(MAR, lambda d: [prad(n="bg_agua_abierta"), OB("cria", 540, 1000, 700, z=0.5, keys=[{"t": 0, "x": 300, "rot": -20}, {"t": d, "x": 760, "rot": 15}])],
                                                    None, sfx="whoosh"))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=1)
v.construir("2026-12-10-banco-h-02-caballito-de-mar", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1211, "db": -13},
            claves=["papá", "luz", "caballito", "mar", "embarazo", "macho", "baila", "amanecer", "colas", "hembra", "huevos", "bolsa", "tripa",
                    "fecundan", "él", "útero", "oxígeno", "alimento", "diez", "seis", "semanas", "especie", "parto", "sacude", "abre", "crías",
                    "nubes", "cientos", "mil", "diminutos", "miniatura", "solos", "nadie"],
            ep_extra={"sfx_bajo_voz": True})
