"""02 · Ni los gemelos coinciden (huellas dactilares distintas) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-i.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209i as C  # noqa: E402
from comun_1209i import *  # noqa: E402,F401,F403
import ilus_1209i  # noqa: E402

SVG = ilus_1209i.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
LAB = ["#0c1626", "#0a1220"]
UTERO = ["#3a0a12", "#2a060c"]
NEON = ["#0b0f24", "#1b1340"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SL = C.SUELO["bg_laboratorio"]


def yema(n, x, y, ancho, z=0.5, keys=None, **k):
    return OB(n, x, y, ancho, z=z, keys=keys or [], **k)


def foco_xy(x, y, ancho, px, py):
    """Punto (px, py) del lienzo de la yema (520×680) en pantalla, con la yema centrada en (x, y) y de ancho `ancho`."""
    s = ancho / 520
    return x + (px - 260) * s, y + (py - 340) * s


def pulsa(x0, y0, t_toca, d, ancho=760, z=0.6):
    """El dedo baja desde arriba, aprieta (se aplasta un poco) y vuelve a subir. La yema toca en (x0, y0)."""
    alto = ancho * 1000 / 520
    s = ancho / 520
    cx = x0 - (220 - 260) * s
    cy_toca = y0 - (950 - 500) * s
    return OB("dedo_lado", cx, cy_toca, ancho, z=z, keys=[{"t": 0, "y": cy_toca - 170, "ey": 1.0}, {"t": t_toca, "y": cy_toca, "ease": "entrada"},
                                                          {"t": t_toca + 0.08, "ey": 0.97}, {"t": t_toca + 0.5, "y": cy_toca + 4, "ey": 0.97},
                                                          {"t": min(d, t_toca + 1.0), "y": cy_toca - 420, "ey": 1.0, "ease": "salida"}])


def mesa_luz():
    return BG("bg_laboratorio")


@v.plano(0, "gancho: un dedo enorme baja y aprieta sobre la mesa de luz; al levantarse, su huella se queda brillando")
def _(d):
    t = 0.3
    return P(LAB, [mesa_luz(),
                   yema("huella_gemelo_a", 540, 1180, 560, z=0.45, keys=[{"t": 0, "op": 0.0, "escala": 0.9}, {"t": t, "op": 0.0}, {"t": t + 0.25, "op": 1, "escala": 1.0, "ease": "salida"}]),
                   brillo(540, 1180, 380, CIAN, 0.0, 0.44, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.2, "op": 0.9}, {"t": d, "op": 0.4}]),
                   pulsa(540, 1180, t, d, 900)] + ondas(540, 1180, t, d, 0.5, r1=420, color=CIAN, z=0.46, ey=1.25),
             cam(1.1, 1.0, (540, 1000)), vineta=0.4, sfx=[(0.0, "whoosh", -14), (t, "golpe", -12), (t + 0.1, "brillo", -16)])


@v.plano(4, "casi el mismo ADN: dos gemelos idénticos, uno al lado del otro, y la doble hélice entre ellos")
def _(d):
    return P(NEON, [BG("bg_cerebro"), PZ("gemelo_a", 250, 1500, 900, z=0.5, keys=aparece(0.0, 0.35)), PZ("gemelo_b", 830, 1500, 900, z=0.5, keys=aparece(0.12, 0.35)),
                    OB("adn", 540, 1050, 240, z=0.55, keys=[{"t": 0, "ey": 0.2, "op": 0}, {"t": 0.4, "ey": 1.0, "op": 1, "ease": "elastico"}, {"t": d, "rot": 4}]),
                    brillo(540, 1050, 260, MAG, 0.35, 0.4)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "≈ MISMO ADN", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.05, "pop", -18), (0.2, "pop", -18)])


@v.plano(8, "y huellas distintas: las dos huellas, lado a lado, y un signo de distinto que cae entre ellas")
def _(d):
    return P(LAB, [mesa_luz(), yema("huella_gemelo_a", 270, 1100, 390, z=0.5, keys=lanza(0.0, 0.35, (-200, 1100), (270, 1100))),
                   yema("huella_gemelo_b", 810, 1100, 390, z=0.5, keys=lanza(0.0, 0.35, (1300, 1100), (810, 1100))),
                   {**rotulo(0.35, d - 0.05, "≠", tam=300, color="#ff3d3d", capsula=None, x=540, y=1100), "hud": False, "z": 0.7}],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.4, d - 0.05, "DISTINTAS", "#ffffff", "#c8301ee6", 120, y=600)],
             sfx=[(0.05, "whoosh", -16), (0.35, "golpe", -14)])


@v.plano(11, "las huellas se dibujan antes de nacer: el bebé flota dentro del vientre")
def _(d):
    return P(UTERO, [BG("bg_utero"), OB("feto", 540, 1080, 820, z=0.5, keys=[{"t": 0, "escala": 0.85, "rot": -6}, {"t": d, "escala": 1.0, "rot": 4, "ease": "suave"}] + flota(d, 14, 1080, 1.6)),
                     brillo(540, 1080, 420, "#ffb0a0", 0.35, 0.4, pulso=[0.12, 0.9])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "ANTES DE NACER", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.1, "rumor", -22), (0.3, "brillo", -20)])


@v.plano(18, "entre la semana trece y la diecinueve: el bebé crece y las semanas corren")
def _(d):
    t = max(0.8, d * 0.6)
    return P(UTERO, [BG("bg_utero"), OB("feto", 540, 1100, 700, z=0.5, keys=[{"t": 0, "escala": 0.8, "rot": 0}, {"t": t, "escala": 1.1, "rot": 10, "ease": "suave"}, {"t": d, "escala": 1.12}]),
                     flecha([[200, 1560], [880, 1560]], 0.1, t, LIMA, 10, z=0.6)],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 13, 19, t, "", contar_prefijo="SEMANA ", miles=False, tam=110, color="#141414", capsula="#5dff8ae6", y=600)],
             sfx=[(0.1, "tictac", -22, {"dur": 1.0})])


@v.plano(27, "en cada yema: la yema del dedo, todavía lisa, aparece enorme")
def _(d):
    return P(NEON, [BG("bg_cerebro"), yema("yema_ondas_1", 540, 1080, 640, z=0.5, keys=aparece(0.0, 0.4) + [{"t": 0.4, "rot": 0}, {"t": d, "rot": -3}]),
                    brillo(540, 1080, 400, "#ffb08a", 0.3, 0.4)],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "YEMA", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.05, "pop", -18)])


@v.plano(30, "las crestas empiezan en tres puntos: los tres focos se encienden uno tras otro")
def _(d):
    x, y, a = 540, 1080, 640
    els = [BG("bg_cerebro"), yema("yema_ondas_1", x, y, a, z=0.5)]
    for i, (px, py) in enumerate(((260, 350), (260, 40), (260, 645))):
        fx_, fy_ = foco_xy(x, y, a, px, py)
        els += [senala(fx_, fy_, 0.1 + i * 0.25, d - 0.05, 60, CIAN)] + ondas(fx_, fy_, 0.15 + i * 0.25, d, 0.6, r1=120, color=CIAN, z=0.6)
    return P(NEON, els, cam(1.0, 1.04, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "3 PUNTOS", "#141414", "#2ff3ffe6", 120, y=560)],
             sfx=[(0.1, "pop", -18), (0.35, "pop", -18), (0.6, "pop", -18)])


def punto_de(nombre, px, py, txt, col):
    def fn(d):
        x, y, a = 540, 1080, 640
        fx_, fy_ = foco_xy(x, y, a, px, py)
        return P(NEON, [BG("bg_cerebro"), yema("yema_ondas_1", x, y, a, z=0.5), senala(fx_, fy_, 0.0, d - 0.05, 90, col)]
                 + ondas(fx_, fy_, 0.0, d, 0.45, r1=160, color=col, z=0.6),
                 cam(1.5, 1.6, (fx_, fy_)), "corte", hud=[cap(0.0, d - 0.05, txt, "#141414", col + "e6", 110, y=600)], sfx=[(0.01, "tic", -18)])
    return fn


v.plano(36, "el centro: zoom al foco del centro de la yema")(punto_de("centro", 260, 350, "CENTRO", CIAN))
v.plano(38, "debajo de la uña: zoom al borde de arriba")(punto_de("uña", 260, 60, "UÑA", LIMA))
v.plano(43, "y el pliegue del dedo: zoom al borde de abajo")(punto_de("pliegue", 260, 625, "PLIEGUE", MAG))


@v.plano(47, "desde ahí avanzan como ondas en el agua: las crestas crecen desde los tres puntos")
def _(d):
    x, y, a = 540, 1080, 680
    t = max(0.6, d * 0.55)
    els = [BG("bg_cerebro"), yema("yema_ondas_1", x, y, a, z=0.5),
           yema("yema_ondas_2", x, y, a, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t * 0.5, "op": 1}]),
           yema("yema_ondas_3", x, y, a, z=0.52, keys=[{"t": 0, "op": 0}, {"t": t * 0.5, "op": 0}, {"t": t, "op": 1}])]
    for px, py in ((260, 350), (260, 40), (260, 645)):
        fx_, fy_ = foco_xy(x, y, a, px, py)
        els += ondas(fx_, fy_, 0.0, d, 0.5, r1=260, color=CIAN, z=0.6, grosor=5)
    return P(NEON, els, cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "ONDAS", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "agua", -18)])


@v.plano(55, "hasta que chocan: donde se encuentran las ondas saltan chispas")
def _(d):
    x, y, a = 540, 1080, 720
    els = [BG("bg_cerebro"), yema("yema_ondas_3", x, y, a, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}])]
    for i, (px, py) in enumerate(((150, 220), (380, 230), (130, 500), (400, 490))):
        fx_, fy_ = foco_xy(x, y, a, px, py)
        els.append(OB("destello", fx_, fy_, 130, z=0.6, keys=[{"t": 0, "op": 0, "escala": 0.2}, {"t": 0.1 + i * 0.12, "op": 0, "escala": 0.2},
                                                            {"t": 0.25 + i * 0.12, "op": 1, "escala": 1.0, "rot": 20}, {"t": 0.7 + i * 0.12, "op": 0, "rot": 45}]))
    return P(NEON, els, cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "CHOCAN", "#ffffff", "#c8301ee6", 120, y=560)],
             sfx=[(0.2, "zap", -18), (0.45, "zap", -20)])


@v.plano(58, "¿y qué cambia entre dos gemelos?: los dos gemelos se miran, iguales")
def _(d):
    s = C.SUELO["bg_paris"]
    return P(["#6fb6e8", "#d6eefa"], [BG("bg_paris"), PZ("gemelo_a", 300, s + 60, 900, z=0.5, keys=[{"t": 0, "x": 260}, {"t": d, "x": 300, "ease": "suave"}]),
                   PZ("gemelo_a", 780, s + 60, 900, z=0.5, ex=-1, keys=[{"t": 0, "x": 820}, {"t": d, "x": 780, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "¿QUÉ CAMBIA?", "#141414", "#ff3df2e6", 110, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(64, "los genes ponen las reglas: la doble hélice gira enorme")
def _(d):
    return P(NEON, [BG("bg_espacio_polvo"), OB("adn", 540, 1080, 420, z=0.5, keys=[{"t": 0, "rot": 20, "escala": 0.9}, {"t": d, "rot": 35, "escala": 1.05, "ease": "suave"}]),
                    brillo(540, 1080, 400, CIAN, 0.3, 0.4, pulso=[0.1, 1.0])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "GENES", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.1, "brillo", -18)])


@v.plano(69, "pero el dibujo final depende de detalles: una lupa pasa sobre la huella")
def _(d):
    return P(LAB, [mesa_luz(), yema("huella_presilla", 540, 1080, 620, z=0.45),
                   OB("lupa_gr", 540, 1080, 460, z=0.6, keys=[{"t": 0, "x": 380, "y": 900}, {"t": d, "x": 640, "y": 1180, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "DETALLES", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.2, "whoosh", -20)])


@v.plano(76, "la postura en el útero: el bebé gira dentro del vientre")
def _(d):
    return P(UTERO, [BG("bg_utero"), OB("feto", 540, 1080, 760, z=0.5, keys=[{"t": 0, "rot": -40}, {"t": d, "rot": 30, "ease": "suave"}]),
                     flecha([[300, 760], [180, 1080], [300, 1400]], 0.1, max(0.5, d * 0.5), CIAN, 10, z=0.6)],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "POSTURA", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "whoosh", -20)])


@v.plano(81, "el largo del cordón: una flecha recorre el cordón")
def _(d):
    return P(UTERO, [BG("bg_utero"), OB("feto", 540, 1080, 900, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                     flecha([[560, 1140], [760, 1180], [960, 1130]], 0.1, max(0.5, d * 0.6), LIMA, 9, disc=[20, 14], z=0.6)],
             cam(1.2, 1.3, (720, 1120)), "corte", hud=[cap(0.15, d - 0.05, "CORDÓN", "#141414", "#5dff8ae6", 120, y=560)])


@v.plano(85, "la sangre que llega: un pulso rojo recorre los vasos y el bebé late")
def _(d):
    return P(UTERO, [BG("bg_utero"), OB("feto", 540, 1080, 760, z=0.5, keys=late(0.1, 3, 0.05, 0.35)),
                     brillo(540, 1080, 520, "#ff3d3d", 0.4, 0.45, pulso=[0.25, 0.35])] + ondas(540, 1080, 0.05, d, 0.35, r1=520, color="#ff5a5a", z=0.46),
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "SANGRE", "#ffffff", "#c8301ee6", 120, y=560)], sfx=[(0.1, "golpe", -24), (0.45, "golpe", -24)])


@v.plano(89, "y lo rápido que crece cada dedo: el dedo se estira hacia abajo")
def _(d):
    return P(NEON, [BG("bg_cerebro"), OB("dedo_lado", 540, 1000, 420, z=0.5, keys=[{"t": 0, "ey": 0.55, "y": 820}, {"t": max(0.6, d * 0.7), "ey": 1.0, "y": 1000, "ease": "elastico"}]),
                    flecha([[820, 700], [820, 1300]], 0.1, max(0.6, d * 0.6), LIMA, 10, z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "CRECE", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.1, "subida", -20)])


@v.plano(96, "dos gemelos nunca están en el mismo sitio: dos bebés en el vientre, cada uno en su postura")
def _(d):
    return P(UTERO, [BG("bg_utero"), OB("feto", 330, 900, 560, z=0.5, keys=[{"t": 0, "rot": -20}, {"t": d, "rot": -5}] + flota(d, 12, 900, 1.4)),
                     OB("feto", 760, 1260, 560, z=0.51, ex=-1, keys=[{"t": 0, "rot": 40}, {"t": d, "rot": 25}] + flota(d, 12, 1260, 1.7))],
             cam(1.0, 1.04, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "DOS SITIOS", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "rumor", -22)])


@v.plano(104, "así que sus ondas chocan en lugares distintos: las dos huellas y su centro marcado en sitios diferentes")
def _(d):
    a = 440
    ca = foco_xy(290, 1100, a, 240, 340)
    cb = foco_xy(790, 1100, a, 300, 300)
    return P(LAB, [mesa_luz(), yema("huella_gemelo_a", 290, 1100, a, z=0.5), yema("huella_gemelo_b", 790, 1100, a, z=0.5),
                   senala(ca[0], ca[1], 0.15, d - 0.05, 70, CIAN), senala(cb[0], cb[1], 0.35, d - 0.05, 70, MAG)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "LUGARES DISTINTOS", "#141414", "#2ff3ffe6", 90, y=600)], sfx=[(0.15, "pop", -18), (0.35, "pop", -18)])


@v.plano(112, "por eso un experto puede distinguirlos: la investigadora con la lupa junto a las huellas")
def _(d):
    return P(LAB, [mesa_luz(), PZ("investigadora", 250, SL + 200, 1000, z=0.55, keys=[{"t": 0, "x": 220}, {"t": d, "x": 260, "ease": "suave"}]),
                   yema("huella_gemelo_a", 700, 900, 300, z=0.45), yema("huella_gemelo_b", 700, 1260, 300, z=0.45),
                   OB("lupa_gr", 720, 960, 320, z=0.6, keys=[{"t": 0, "y": 920}, {"t": d, "y": 1240, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "EXPERTO", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.2, "ding", -20)])


@v.plano(118, "y no pasa solo entre gemelos: el dedo vuelve a apretar y deja otra huella")
def _(d):
    t = 0.25
    return P(LAB, [mesa_luz(), yema("huella_arco", 540, 1180, 520, z=0.45, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.25, "op": 1}]),
                   brillo(540, 1180, 360, LIMA, 0.0, 0.44, keys=[{"t": 0, "op": 0}, {"t": t + 0.2, "op": 0.8}]),
                   pulsa(540, 1180, t, d, 820)] + ondas(540, 1180, t, d, 0.5, r1=380, color=LIMA, z=0.46, ey=1.25),
             cam(1.0, 1.04, (540, 1050)), "corte", sfx=[(t, "golpe", -16)])


@v.plano(124, "cada uno de tus diez dedos tiene una huella diferente: diez huellas aparecen una tras otra")
def _(d):
    els = [mesa_luz()]
    for i in range(10):
        fila, col = divmod(i, 5)
        x = 140 + col * 200
        y = 920 + fila * 330
        ti = 0.05 + i * min(0.12, d / 14)
        els.append(yema(f"huella_d{i}", x, y, 180, z=0.5, keys=aparece(ti, 0.3)))
    return P(LAB, els, cam(1.0, 1.04, (540, 1080)), "corte",
             hud=[contador(0.05, d - 0.05, 1, 10, min(1.2, d * 0.7), " DEDOS", miles=False, tam=110, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1 + 0.12 * k, "pop", -24) for k in range(0, 10, 2)])


@v.plano(134, "¿las has comparado alguna vez? (bucle): el dedo aprieta y la huella brilla, como al principio")
def _(d):
    t = 0.3
    return P(LAB, [mesa_luz(),
                   yema("huella_gemelo_a", 540, 1180, 560, z=0.45, keys=[{"t": 0, "op": 0.0}, {"t": t, "op": 0.0}, {"t": t + 0.25, "op": 1}]),
                   brillo(540, 1180, 380, CIAN, 0.0, 0.44, keys=[{"t": 0, "op": 0}, {"t": t + 0.2, "op": 0.9}]),
                   pulsa(540, 1180, t, d, 900)],
             cam(1.0, 1.1, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "¿Y LAS TUYAS?", "#141414", "#ff3df2e6", 110, y=600)], sfx=[(t, "golpe", -14)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(21, "micro: semana trece")(micro(UTERO, lambda d: [BG("bg_utero"), OB("feto", 540, 1080, 900, z=0.5, keys=[{"t": 0, "rot": 6}, {"t": d, "rot": 10}])], "13", sfx="tic"))
v.plano(24, "micro: semana diecinueve")(micro(UTERO, lambda d: [BG("bg_utero"), OB("feto", 540, 1080, 1000, z=0.5, keys=[{"t": 0, "rot": 10}, {"t": d, "rot": 14}])], "19", sfx="tic"))
v.plano(116, "micro: la lupa sobre las crestas")(micro(LAB, lambda d: [mesa_luz(), yema("huella_gemelo_b", 540, 1080, 800, z=0.45),
                                                                   OB("lupa_gr", 560, 1060, 700, z=0.6, keys=[{"t": 0, "x": 520}, {"t": d, "x": 600}])], None, sfx="tic"))
v.plano(131, "micro: tus dedos")(micro(LAB, lambda d: [mesa_luz(), yema("huella_d3", 540, 1080, 700, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 5}]),
                                                     brillo(540, 1080, 420, ORO, 0.35, 0.4, pulso=[0.1, 0.8])] + ondas(540, 1080, 0.0, d, 0.5, r1=420, color=ORO, z=0.6, ey=1.3),
                                         None, sfx="tic"))
v.plano(52, "micro: ondas en el agua")(micro(["#0a2a4a", "#14508a"], lambda d: [BG("bg_mar_iceberg"), OB("gota", 540, 1000, 80, z=0.6, keys=cae(0.0, 0.25, 700, 1000))]
                                                + ondas(540, 1000, 0.1, d, 0.25, r1=480, color="#dff4ff", z=0.5, ey=0.35), None, sfx="agua", foco=(540, 1000)))

golpes(v, n=7, deja=1.0, maximo=0.55)
partir(v, n=2)
v.construir("2026-12-09-banco-i-02-huellas-gemelos", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 12092, "db": -13},
            claves=["gemelos", "coinciden", "ADN", "huellas", "distintas", "nacer", "trece", "diecinueve", "yema", "tres", "puntos", "centro",
                    "uña", "pliegue", "ondas", "chocan", "cambia", "genes", "reglas", "detalles", "postura", "cordón", "sangre", "dedo",
                    "sitio", "experto", "diez", "diferente", "comparado"],
            ep_extra={"sfx_bajo_voz": True})
