"""02 · Esta pata vuelve a crecer (el ajolote) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-d.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209d as C  # noqa: E402
from comun_1209d import *  # noqa: E402,F401,F403
import ilus_1209d  # noqa: E402

SVG = ilus_1209d.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
AGUA = ["#2a6a5a", "#123a30"]
RX = ["#04101e", "#0a2a40"]
OFI = ["#dfe4ea", "#7a8490"]
CANAL = ["#5aa8e0", "#163a2e"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
HX, HY = ilus_1209d.HOMBRO
_P = P


def P(fondo, els, *a, **k):
    """Como `P`, con ambiente detrás de los sujetos: burbujas y luz en el agua, polvo de luz en los demás sitios."""
    if fondo in (AGUA, RX):
        amb = [polvo("#e8fff4", 22, (0, 300, 1080, 1700), 7, "burbujas"), brillo(300, 500, 420, "#d8ffe8" if fondo is AGUA else "#2a6aaa", 0.25, 0.08)]
    else:
        amb = [polvo("#ffffff", 18, (0, 300, 1080, 1600), 9), brillo(800, 500, 380, "#fff6d8", 0.25, 0.08)]
    return _P(fondo, els[:1] + amb + els[1:], *a, **k)   # hombro de la pata en el lienzo del ajolote (1000×520)


def hombro(x, y, A):
    """Dónde cae el hombro en pantalla si el ajolote (1000×520) va centrado en (x, y) con ancho A."""
    return x + (HX - 500) * A / 1000, y + (HY - 260) * A / 1000


def aj(base, x, y, A, d, keys=None, fps=3.0, z=0.45):
    """El ajolote con las branquias que se mueven (fotogramas a/b alternados)."""
    return flip([f"{base}_a", f"{base}_b"], d, fps, base=lambda n: OB(n, x, y, A, z=z, keys=list(keys or [])))


def pata(x, y, A, t0, t1, z=0.44, nombre="pata_ajolote", e0=0.05):
    """La pata nueva que crece desde el hombro (la pieza tiene el hombro en el centro)."""
    hx, hy = hombro(x, y, A)
    return OB(nombre, hx, hy, 300 * A / 1000, z=z, keys=[{"t": 0, "escala": e0, "op": 1}, {"t": t0, "escala": e0}, {"t": t1, "escala": 1.0, "ease": "suave"}])


def rx_fondo():
    return [polvo("#7ad0ff", 30, (0, 300, 1080, 1700), 5), brillo(540, 1080, 700, "#1a4a7a", 0.5, 0.06)]


@v.plano(0, "gancho: al ajolote le falta una pata y le vuelve a crecer delante de nosotros, con un brillo verde")
def _(d):
    A, x, y = 1150, 680, 1060
    hx, hy = hombro(x, y, A)
    return P(AGUA, [BG("bg_agua_dulce")] + aj("ajolote_sin_pata", x, y, A, d, keys=arranque(x, y, d, "abajo", 160, 30))
             + [pata(x, y, A, 0.0, min(1.1, d * 0.7), e0=0.3), brillo(hx, hy + 120, 220, LIMA, 0.55, 0.5, pulso=[0.15, 0.5])],
             cam(1.2, 1.05, (hx + 60, hy + 40)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.1, "brillo", -16), (0.5, "subida", -18)])


@v.plano(5, "es de un ajolote: el ajolote rosa entero nada por el agua")
def _(d):
    return P(AGUA, [BG("bg_agua_dulce")] + aj("ajolote", 540, 1100, 950, d, keys=[{"t": 0, "x": 640, "rot": 3}, {"t": d, "x": 470, "rot": -3, "ease": "suave"}]),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "AJOLOTE", "#141414", "#ff8ac8e6", 130, y=560)], sfx=[(0.1, "agua", -18)])


@v.plano(9, "este pequeño anfibio de México: canal con árboles altos, una trajinera pasa y el ajolote nada bajo el agua")
def _(d):
    return P(CANAL, [BG("bg_xochimilco"), OB("trajinera", 540, 1060, 760, z=0.3, keys=[{"t": 0, "x": 900}, {"t": d, "x": 640, "ease": "lineal"}]),
                     OB("ajolote_a", 540, 1560, 760, z=0.5, keys=[{"t": 0, "x": 300, "op": 0.85}, {"t": d, "x": 560, "op": 0.85}])],
             cam(1.0, 1.05, (540, 1250)), "corte", hud=[cap(0.15, d - 0.05, "MÉXICO", "#141414", "#5dff8ae6", 130, y=560)], sfx=[(0.1, "agua", -18)])


@v.plano(14, "pierde una pata: la pata se suelta y cae hacia el fondo")
def _(d):
    A, x, y = 1100, 540, 1000
    hx, hy = hombro(x, y, A)
    return P(AGUA, [BG("bg_agua_dulce")] + aj("ajolote_sin_pata", x, y, A, d)
             + [OB("pata_ajolote", hx, hy, 330, z=0.44, keys=[{"t": 0, "y": hy, "rot": 0, "op": 1}, {"t": d, "y": hy + 420, "x": hx - 60, "rot": -50, "op": 0.2, "ease": "entrada"}])],
             cam(1.0, 1.06, (hx + 100, hy + 120)), "corte", hud=[cap(0.15, d - 0.05, "SIN PATA", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.1, "golpe", -18)])


@v.plano(19, "y le sale otra nueva: la pata crece desde el hombro con un brillo")
def _(d):
    A, x, y = 1250, 540, 1000
    hx, hy = hombro(x, y, A)
    return P(AGUA, [BG("bg_agua_dulce")] + aj("ajolote_sin_pata", x, y, A, d)
             + [pata(x, y, A, 0.05, max(0.6, d * 0.7)), brillo(hx, hy + 130, 240, LIMA, 0.6, 0.5, keys=[{"t": 0, "op": 1}, {"t": d, "op": 0.3}])],
             cam(1.05, 1.15, (hx + 80, hy + 100)), "corte", hud=[cap(0.05, d - 0.05, "NUEVA", "#141414", "#5dff8ae6", 130, y=560)], sfx=[(0.1, "brillo", -16)])


@v.plano(22, "con sus huesos y sus dedos: la pata a rayos X, con los huesos que se encienden")
def _(d):
    A, x, y = 1500, 640, 980
    hx, hy = hombro(x, y, A)
    return P(RX, rx_fondo() + [OB("ajolote_x", x, y, A, z=0.45, keys=aparece(0.0, 0.25)), senala(hx + 10, hy + 165, 0.35, d - 0.05, 120, CIAN)],
             cam(1.0, 1.08, (hx + 60, hy + 80)), "corte", hud=[cap(0.05, d - 0.05, "HUESOS", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.1, "zap", -18)])


@v.plano(28, "y sin cicatriz: la pata nueva, lisa, brilla limpia")
def _(d):
    A, x, y = 1500, 640, 1000
    hx, hy = hombro(x, y, A)
    return P(AGUA, [BG("bg_agua_dulce")] + aj("ajolote", x, y, A, d) + [brillo(hx, hy + 100, 200, "#ffffff", 0.45, 0.5, pulso=[0.1, 0.6])],
             cam(1.1, 1.2, (hx + 60, hy + 80)), "corte", hud=[cap(0.15, d - 0.05, "SIN CICATRIZ", "#141414", "#5dff8ae6", 104, y=560)], sfx=[(0.1, "ding", -18)])


@v.plano(31, "y no solo patas: el ajolote se da la vuelta nadando")
def _(d):
    return P(AGUA, [BG("bg_agua_dulce")] + aj("ajolote", 540, 1080, 1000, d, keys=[{"t": 0, "ex": 1.0, "x": 440}, {"t": d * 0.5, "ex": -0.2}, {"t": d, "ex": -1.0, "x": 640, "ease": "suave"}]),
             cam(1.0, 1.04, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "NO SOLO PATAS", "#141414", "#ffd23fe6", 104, y=560)], sfx=[(0.1, "agua", -18)])


def organo(i, nombre, txt, cx, cy, col, cap_f, extra=lambda d: []):
    @v.plano(i, nombre)
    def _(d):
        A, x, y = 1200, 560, 1080
        px, py = x + (cx - 500) * A / 1000, y + (cy - 260) * A / 1000
        return P(RX, rx_fondo() + [OB("ajolote_x", x, y, A, z=0.45), senala(px, py, 0.15, d - 0.05, 110, col),
                                   brillo(px, py, 160, col, 0.6, 0.5, pulso=[0.15, 0.45])] + extra(d),
                 cam(1.0, 1.12, (px, py)), "corte", hud=[cap(0.12, d - 0.05, txt, "#141414", cap_f, 120, y=560)], sfx=[(0.12, "zap", -18)])


organo(35, "también la cola: rayos X, se enciende la cola", "COLA", 900, 300, LIMA, "#5dff8ae6")
organo(38, "partes del corazón: rayos X, late el corazón", "CORAZÓN", 300, 330, ROJO, "#ff3d3de6")
organo(41, "la médula espinal: una línea de luz recorre la columna", "MÉDULA", 560, 278, CIAN, "#2ff3ffe6",
       lambda d: [flecha([[560 + (230 - 500) * 1.2, 1080 + (282 - 260) * 1.2], [560 + (960 - 500) * 1.2, 1080 + (300 - 260) * 1.2]], 0.1, max(0.5, d * 0.6), CIAN, 10, z=0.6)])
organo(44, "y hasta partes del cerebro: rayos X, se enciende el cerebro", "CEREBRO", 185, 270, MAG, "#ff3df2e6")


@v.plano(49, "¿y nosotros?: un brazo humano aparece en una sala clara")
def _(d):
    return P(OFI, [BG("bg_oficina_gris"), OB("brazo_liso", 540, 1100, 1250, z=0.45, keys=[{"t": 0, "x": 1300}, {"t": min(0.4, d * 0.5), "x": 540, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[BANDA(), cap(0.1, d - 0.05, "¿Y TÚ?", "#141414", "#ff3df2e6", 130, y=560)], sfx=[(0.05, "whoosh", -16)])


@v.plano(51, "si nos hacemos una herida, nos queda una cicatriz: en el brazo aparece la cicatriz cosida")
def _(d):
    t = max(0.5, d * 0.45)
    return P(OFI, [BG("bg_oficina_gris"), OB("brazo_liso", 540, 1100, 1250, z=0.45), OB("brazo_cicatriz", 540, 1100, 1250, z=0.46, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}])],
             cam(1.0, 1.25, (540, 1100), (480, 1080)), "corte", hud=[BANDA(), cap(t, d - 0.05, "CICATRIZ", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(t, "golpe", -18)])


@v.plano(60, "él conserva algo: el ajolote de frente sonríe")
def _(d):
    return P(AGUA, [BG("bg_agua_dulce")] + aj("ajolote_cara", 540, 1120, 900, d, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": -3}, {"t": d, "rot": 3}]),
             cam(1.0, 1.06, (540, 1100)), "corte", sfx=[(0.1, "pop", -18)])


@v.plano(63, "que nosotros apagamos al crecer: un bebé antes de nacer (cuando ese programa aún funciona) y un interruptor que se apaga")
def _(d):
    t = max(0.5, d * 0.5)
    return P(["#2a1020", "#0a0410"], [BG("bg_cerebro"), OB("feto", 380, 1100, 620, z=0.45, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}]),
                                      OB("interruptor_on", 820, 1100, 300, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                                      OB("interruptor_off", 820, 1100, 300, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}])],
             cam(1.0, 1.05, (600, 1100)), "corte", hud=[cap(t, d - 0.05, "APAGADO", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(t, "tic", -14)])


@v.plano(68, "las instrucciones para volver a construir su cuerpo: un plano azul con el ajolote se despliega")
def _(d):
    return P(["#0a1a3a", "#061028"], [BG("bg_laboratorio"), OB("plano_ajolote", 540, 1100, 1000, z=0.45, keys=[{"t": 0, "ey": 0.05, "rot": -6}, {"t": min(0.5, d * 0.4), "ey": 1.0, "rot": 0, "ease": "salida"}, {"t": d, "rot": 2}]),
                                      flecha([[160, 1480], [540, 1300], [700, 1200]], 0.5, 1.0, ORO, 8, z=0.6)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "INSTRUCCIONES", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.1, "trazo", -18)])


@v.plano(76, "y su ADN: una doble hélice enorme sube girando")
def _(d):
    return P(RX, rx_fondo() + [OB("adn", 540, 1080, 420, z=0.45, keys=[{"t": 0, "y": 1600, "ex": 1.0}, {"t": min(0.5, d * 0.5), "y": 1080, "ease": "salida"}, {"t": d * 0.6, "ex": -1.0}, {"t": d, "ex": 1.0}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "ADN", "#141414", "#2ff3ffe6", 140, y=560)], sfx=[(0.1, "subida", -18)])


@v.plano(81, "unas diez veces más grande que el nuestro: la hélice del ajolote al lado de una diminuta, la nuestra")
def _(d):
    return P(RX, rx_fondo() + [OB("adn", 380, 1080, 480, z=0.45, keys=[{"t": 0, "escala": 0.3}, {"t": min(0.6, d * 0.5), "escala": 1.0, "ease": "elastico"}]),
                               OB("adn", 820, 1340, 90, z=0.45), brillo(820, 1340, 90, LIMA, 0.4, 0.4)],
             cam(1.0, 1.04, (560, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 1, 10, max(0.5, d * 0.5), "", contar_prefijo="×", tam=140, color="#141414", capsula="#5dff8ae6", y=560)], sfx=[(0.1, "golpe", -16)])


@v.plano(88, "además, nunca termina de crecer: el ajolote de frente, pequeño y con cara de bebé")
def _(d):
    return P(AGUA, [BG("bg_agua_dulce")] + aj("ajolote_cara", 540, 1120, 760, d, keys=[{"t": 0, "escala": 0.8}, {"t": d, "escala": 1.0, "ease": "suave"}]),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "NO CRECE", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(93, "se queda toda la vida con cara de cría: primer plano de la cara sonriente")
def _(d):
    return P(AGUA, [BG("bg_agua_dulce")] + aj("ajolote_cara", 540, 1120, 1000, d, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 4}]),
             cam(1.1, 1.25, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "CARA DE CRÍA", "#141414", "#ff8ac8e6", 110, y=560)], sfx=[(0.1, "brillo", -20)])


@v.plano(102, "con branquias en la cabeza como plumas: la cámara sube a las branquias, que se mueven")
def _(d):
    return P(AGUA, [BG("bg_agua_dulce")] + aj("ajolote_cara", 540, 1120, 1000, d, fps=5) + [senala(330, 860, 0.2, d - 0.05, 140, MAG)],
             cam(1.2, 1.45, (420, 930)), "corte", hud=[cap(0.15, d - 0.05, "BRANQUIAS", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "agua", -18)])


@v.plano(109, "pero en libertad quedan menos de mil: un ajolote oscuro, salvaje, solo en el canal")
def _(d):
    return P(AGUA, [BG("bg_agua_dulce"), OB("ajolote_salvaje", 540, 1150, 1000, z=0.45, keys=[{"t": 0, "x": 640}, {"t": d, "x": 460, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[cap(0.15, d - 0.05, "EN LIBERTAD", "#ffffff", "#ff3d3de6", 110, y=560)], sfx=[(0.1, "senal", -18)], energia=0.4)


@v.plano(116, "solo vive en unos canales de Ciudad de México: la trajinera de colores cruza el canal")
def _(d):
    return P(CANAL, [BG("bg_xochimilco"), OB("trajinera", 540, 1140, 980, z=0.45, keys=[{"t": 0, "x": 1300}, {"t": d, "x": 420, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[contexto(0.1, d - 0.05, "CIUDAD DE MÉXICO")], sfx=[(0.1, "agua", -18)])


@v.plano(125, "como Xochimilco: el canal de lejos, con la barca que se aleja")
def _(d):
    return P(CANAL, [BG("bg_xochimilco"), OB("trajinera", 380, 1110, 600, z=0.4, keys=[{"t": 0, "x": 420}, {"t": d, "x": 300}])],
             cam(1.1, 1.0, (540, 1000)), "corte", hud=[cap(0.05, d - 0.05, "XOCHIMILCO", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(0.1, "pop", -20)])


@v.plano(127, "¿qué te gustaría que te volviera a crecer? (bucle): la pata vuelve a crecer como al principio")
def _(d):
    A, x, y = 1250, 600, 1060
    hx, hy = hombro(x, y, A)
    return P(AGUA, [BG("bg_agua_dulce")] + aj("ajolote_sin_pata", x, y, A, d)
             + [pata(x, y, A, 0.1, max(0.8, d * 0.8)), brillo(hx, hy + 120, 220, LIMA, 0.55, 0.5, pulso=[0.15, 0.5])],
             cam(1.0, 1.2, (hx + 60, hy + 40)), "corte", sfx=[(0.1, "brillo", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=560):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(26, "micro: los dedos a rayos X")(micro(RX, lambda d: rx_fondo() + [OB("pata_ajolote_x", 540, 860, 1100, z=0.45, keys=late(0.0, 1, 0.06, 0.3))], None, sfx="zap", foco=(540, 1300)))
v.plano(57, "micro: la cicatriz de cerca")(micro(OFI, lambda d: [BG("bg_oficina_gris"), OB("brazo_cicatriz", 540, 1100, 1250, z=0.46)], None, sfx="tic", foco=(470, 1080)))
v.plano(114, "micro: menos de mil")(micro(AGUA, lambda d: [BG("bg_agua_dulce"), OB("ajolote_salvaje", 460, 1150, 1000, z=0.45)], "<1000", col="#ffffff", cap_f="#ff3d3de6", sfx="golpe", foco=(400, 1120)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-d-02-ajolote", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1220, "db": -13},
            claves=["pata", "crecer", "ajolote", "México", "pierde", "nueva", "huesos", "dedos", "cicatriz", "cola", "corazón", "médula", "cerebro",
                    "nosotros", "herida", "apagamos", "instrucciones", "ADN", "diez", "cría", "branquias", "plumas", "libertad", "mil",
                    "Xochimilco", "Ciudad"],
            ep_extra={"sfx_bajo_voz": True})
