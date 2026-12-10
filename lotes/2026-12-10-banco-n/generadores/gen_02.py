"""02 · El mapa de los sabores de la lengua es falso (Hänig 1901, la gráfica redibujada de 1942, el umami) — método denso, estilo del vídeo largo.
Lote 2026-12-10-banco-n. Gancho de dato («Este mapa es un error.»).
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210n as C  # noqa: E402
from comun_1210n import *  # noqa: E402,F401,F403
import ilus_1210n  # noqa: E402

SVG = ilus_1210n.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
BOCA = ["#3a1424", "#12060c"]
PAPEL = ["#3a2a1a", "#140c08"]
CIAN, MAG, LIMA, ORO, ROJO, AMB = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d", "#ffb02f"
SA = C.SUELO["bg_aula"]
LX, LY, LA = 540, 1120, 820   # la lengua en pantalla
S = LA / 800
SABOR = {"dulce": ((400, 860), MAG, "azucar", 300), "salado": ((185, 650), CIAN, "sal", 260),
         "acido": ((165, 410), LIMA, "limon", 380), "amargo": ((400, 190), AMB, "taza_cafe", 260)}


def lp(px, py, x=LX, y=LY, s=S):
    """Punto del lienzo de la lengua (800×1000) → pantalla."""
    return (x + (px - 400) * s, y + (py - 500) * s)


def lengua(keys=None, x=LX, y=LY, ancho=LA, zonas=(), t_zonas=None, todo=None, z=0.4):
    """La lengua con las zonas del mapa falso que se encienden (`t_zonas`: instante de cada una) y, si `todo`, los puntos de
    todos los sabores por toda la lengua desde ese instante."""
    k = keys or []
    els = [OB("lengua", x, y, ancho, z=z, keys=list(k))]
    for i, zn in enumerate(zonas):
        t = (t_zonas or [0] * len(zonas))[i]
        els.append(OB("zona_" + zn, x, y, ancho, z=z + 0.01 + i * 0.001, keys=list(k) + [{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.12, "op": 1}]))
    if todo is not None:
        els.append(OB("lengua_todo", x, y, ancho, z=z + 0.02, keys=list(k) + [{"t": 0, "op": 0}, {"t": todo, "op": 0}, {"t": todo + 0.3, "op": 1}]))
    return els


ZON = ("dulce", "salado", "acido", "amargo")


@v.plano(0, "gancho: la lengua enorme con las zonas del mapa que se encienden una a una y una cruz roja que las tacha")
def _(d):
    return P(BOCA, lengua(keys=arranque(LX, LY, d, "abajo", 220, 30), zonas=ZON, t_zonas=[0.0, 0.15, 0.3, 0.45])
             + tacha(540, 1120, min(0.9, d * 0.6), 300), cam(1.0, 1.1, (540, 1120)), vineta=0.6,
             sfx=[(0.0, "pop", -16), (0.15, "pop", -16), (0.3, "pop", -16), (0.45, "pop", -16), (min(0.9, d * 0.6), "zap", -12)], energia=0.8)


@v.plano(5, "lo estudiaste en el colegio: el aula, la lámina del mapa de la lengua colgada y una alumna que mira")
def _(d):
    return P(["#cfe0c8", "#9ab49a"], [BG("bg_aula"), OB("lamina", 760, 800, 380, z=0.4, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 2}])]
             + lengua(x=760, y=820, ancho=300, zonas=ZON, z=0.42) +
             [OB("alumna", 330, 1500, 760, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "x": 330}, {"t": d, "x": 360}])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "EN EL COLEGIO", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "pop", -18)])


def sabor_plano(sab, txt, col_txt="#141414"):
    def fn(d):
        (px, py), col, comida, an = SABOR[sab]
        x, y = lp(px, py)
        cx = 860 if x < 540 or sab == "dulce" else 220
        cy = min(1560, max(820, y + (180 if sab == "dulce" else 0)))
        return P(BOCA, lengua(zonas=(sab,), t_zonas=[0.05]) + [senala(x, y, 0.1, d - 0.05, 120, col),
                                                                 OB(comida, cx, cy, an, z=0.6, keys=cae(0.0, 0.35, cy - 400, cy)),
                                                                 brillo(x, y, 160, col, 0.6, 0.5, pulso=[0.3, 0.8])],
                 cam(1.0, 1.06, (540, 1120)), "corte", hud=[cap(0.1, d - 0.03, txt, col_txt, col + "e6", 120, y=600)], sfx=[(0.05, "pop", -16), (0.3, "golpe", -20)])
    return fn


v.plano(10, "dulce en la punta: se enciende la punta y cae azúcar")(sabor_plano("dulce", "DULCE"))


@v.plano(14, "salado y ácido a los lados: se encienden los lados de delante (cae sal) y luego los de atrás (cae un limón)")
def _(d):
    t2 = max(0.3, v.w(16) - v.w(14))
    els = lengua(zonas=("salado", "acido"), t_zonas=[0.05, t2])
    for sab, t, cx in (("salado", 0.0, 860), ("acido", t2, 220)):
        (px, py), col, comida, an = SABOR[sab]
        x, y = lp(px, py)
        els += [senala(x, y, t + 0.1, d - 0.05, 110, col), OB(comida, cx, 1620 if sab == "salado" else 840, an * 0.8, z=0.6, keys=cae(t, t + 0.35, 1100, 1620 if sab == "salado" else 840) if sab == "salado" else cae(t, t + 0.35, 500, 840))]
    return P(BOCA, els, cam(1.0, 1.06, (540, 1120)), "corte", hud=[cap(0.05, d - 0.03, "SALADO Y ÁCIDO", "#141414", "#2ff3ffe6", 100, y=600)],
             sfx=[(0.05, "pop", -16), (t2, "pop", -16)])
v.plano(20, "amargo al fondo: se enciende el fondo y cae un café")(sabor_plano("amargo", "AMARGO"))


@v.plano(23, "pues no: el mapa entero y un sello rojo de falso")
def _(d):
    return P(BOCA, lengua(zonas=ZON) + tacha(540, 1120, 0.15, 320), cam(1.06, 1.0, (540, 1120), temblor=4), "corte",
             hud=[cap(0.05, d - 0.03, "¡FALSO!", "#ffffff", "#ff3d3de6", 140, y=600)], sfx=[(0.15, "impacto", -12)], energia=0.8)


@v.plano(25, "en 1901: un científico alemán en su gabinete, y los años que corren")
def _(d):
    return P(PAPEL, [BG("bg_estudio_1800"), OB("hanig", 540, 1300, 900, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                     polvo("#fff1c8", 20, (0, 600, 1080, 1500), 3)],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 1850, 1901, max(0.6, d * 0.5), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "subida", -18)])


@v.plano(30, "un alemán llamado Hänig: el científico de cerca, su nombre")
def _(d):
    return P(PAPEL, [BG("bg_estudio_1800"), OB("hanig", 540, 1250, 1300, z=0.5, keys=[{"t": 0, "x": 560}, {"t": d, "x": 520}]),
                     brillo(540, 900, 380, ORO, 0.3, 0.3, pulso=[0.15, 1.0])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "HÄNIG", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "ding", -18)])


@v.plano(33, "midió lo sensible que era cada borde: un cuentagotas recorre el borde y deja gotas")
def _(d):
    pts = [lp(160, 760), lp(130, 560), lp(150, 330), lp(640, 330), lp(670, 560), lp(640, 760)]
    n = len(pts)
    ks, gotas = [], []
    for i, (x, y) in enumerate(pts):
        t = 0.1 + i * (d - 0.4) / n
        ks.append({"t": round(t, 3), "x": x + 40, "y": y - 380, "ease": "suave"})
        gotas.append(OB("gota", x, y, 60, z=0.6, keys=[{"t": 0, "op": 0}, {"t": t + 0.1, "op": 0, "y": y - 80}, {"t": t + 0.25, "op": 1, "y": y, "ease": "entrada"}]))
        gotas.append(senala(x, y, t + 0.25, d - 0.05, 50, [MAG, CIAN, LIMA, AMB, MAG, CIAN][i]))
    return P(BOCA, lengua() + gotas + [OB("gotero", pts[0][0] + 40, pts[0][1] - 380, 150, z=0.7, keys=[{"t": 0, "x": pts[0][0] + 40, "y": pts[0][1] - 380}] + ks)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "CADA BORDE", "#141414", "#2ff3ffe6", 110, y=600)],
             sfx=[(0.35, "agua", -20), (0.9, "agua", -20), (1.5, "agua", -20)])


@v.plano(43, "encontró diferencias, pero mínimas: la gráfica de sus medidas, casi plana")
def _(d):
    return P(PAPEL, [BG("bg_estudio_1800"), OB("grafica_hanig", 540, 1100, 960, z=0.5, keys=aparece(0.0, 0.35)),
                     flecha([[200, 1080], [880, 1080]], 0.4, 1.0, "#ffffffaa", 5, disc=[16, 10], punta=False, z=0.6)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.4, d - 0.05, "MÍNIMAS", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "pop", -18), (0.4, "trazo", -18)])


@v.plano(47, "en 1942, un libro de Estados Unidos: un libro grueso cae abierto en una biblioteca")
def _(d):
    return P(PAPEL, [BG("bg_biblioteca"), OB("libro_abierto", 540, 1250, 900, z=0.5, keys=cae(0.0, 0.4, 800, 1250)),
                     OB("grafica_hanig", 330, 1215, 330, z=0.52, keys=cae(0.0, 0.4, 765, 1215) + [{"t": 0, "rot": -4}]),
                     polvo("#fff1c8", 24, (0, 600, 1080, 1500), 5)],
             cam(1.0, 1.06, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 1901, 1942, max(0.6, d * 0.45), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600),
                  contexto(0.6, d - 0.05, "LIBRO DE EE. UU.")],
             sfx=[(0.3, "golpe", -16), (0.35, "roce", -20)])


@v.plano(58, "volvió a dibujar su gráfica: las curvas planas se convierten en picos enormes")
def _(d):
    t = max(0.2, d * 0.15)
    return P(PAPEL, [BG("bg_biblioteca"), OB("grafica_hanig", 540, 1100, 960, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.35, "op": 0}]),
                     OB("grafica_boring", 540, 1100, 960, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.35, "op": 1}] + late(t + 0.35, 1, 0.05, 0.3))],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "OTRA GRÁFICA", "#141414", "#ffb02fe6", 110, y=600)], sfx=[(t, "subida", -16)])


@v.plano(63, "y otros la leyeron mal: de la gráfica nace el mapa, la lámina se colorea")
def _(d):
    return P(["#cfe0c8", "#9ab49a"], [BG("bg_aula"), OB("lamina", 540, 1050, 700, z=0.4)]
             + lengua(x=540, y=1080, ancho=560, zonas=ZON, t_zonas=[0.2, 0.35, 0.5, 0.65], z=0.42) + tacha(540, 1080, max(0.9, d * 0.6), 220),
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "LEÍDA MAL", "#ffffff", "#ff3d3de6", 120, y=560)],
             sfx=[(0.2, "pop", -18), (0.5, "pop", -18), (max(0.9, d * 0.6), "zap", -16)])


@v.plano(68, "donde había un poco menos de sensibilidad: un valle de la gráfica señalado")
def _(d):
    return P(PAPEL, [BG("bg_biblioteca"), OB("grafica_boring", 540, 1100, 960, z=0.5), senala(440, 1250, 0.2, d - 0.05, 90, CIAN),
                     flecha([[440, 1060], [440, 1200]], 0.3, 0.7, CIAN, 8, z=0.6)],
             cam(1.1, 1.25, (480, 1180)), "corte", hud=[cap(0.3, d - 0.05, "UN POCO MENOS", "#141414", "#2ff3ffe6", 100, y=600)], sfx=[(0.2, "pop", -18)])


@v.plano(75, "entendieron que no había nada: en la lengua, todo se apaga menos una zona")
def _(d):
    tap = {"tipo": "forma", "forma": "rect", "ancho": 1300, "alto": 2200, "relleno": "#05030a", "x": 540, "y": 960, "z": 0.5,
           "keys": [{"t": 0, "op": 0}, {"t": 0.3, "op": 0}, {"t": 0.6, "op": 0.55}]}
    return P(BOCA, lengua(zonas=("dulce",)) + [tap, OB("zona_dulce", LX, LY, LA, z=0.55)] + tacha(*lp(400, 450), 0.7, 160),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.4, d - 0.05, "¿NADA?", "#ffffff", "#ff3d3de6", 130, y=600)], sfx=[(0.3, "rumor", -18), (0.7, "zap", -16)])


@v.plano(80, "¿y la verdad?: la lengua limpia, la cámara se acerca")
def _(d):
    return P(BOCA, lengua(keys=late(0.1, 1, 0.04, 0.4)) + [brillo(540, 1100, 500, "#ffffff", 0.3, 0.3, pulso=[0.2, 0.9])],
             cam(1.0, 1.15, (540, 1100)), "corte", hud=[cap(0.05, d - 0.03, "¿Y LA VERDAD?", "#141414", "#ff3df2e6", 110, y=600)], sfx=[(0.05, "pop", -18)])


@v.plano(83, "en toda la lengua hay receptores de todos los sabores: la lengua se llena de puntos de cinco colores")
def _(d):
    return P(BOCA, lengua(todo=0.2) + [polvo("#ffffff", 20, (0, 600, 1080, 1700), 8)], cam(1.0, 1.08, (540, 1120)), "corte",
             hud=[cap(0.04, d - 0.03, "TODA LA LENGUA", "#141414", "#5dff8ae6", 100, y=600)], sfx=[(0.2, "brillo", -16)])


@v.plano(88, "receptores: el botón gustativo en corte, con células de todos los colores")
def _(d):
    return P(BOCA, [OB("boton_gustativo", 540, 1150, 800, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                    brillo(540, 1000, 300, "#ffffff", 0.4, 0.4, pulso=[0.3, 0.8])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "RECEPTORES", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(93, "cualquier zona nota el dulce, el salado, el ácido y el amargo: una lupa sobre la lengua y los cuatro sabores que llegan")
def _(d):
    els = lengua(todo=0.0) + [OB("lupa", 560, 1150, 360, z=0.7, keys=[{"t": 0, "x": 380, "y": 1300}, {"t": d * 0.5, "x": 700, "y": 1000, "ease": "suave"}, {"t": d, "x": 520, "y": 1200, "ease": "suave"}])]
    for k, (sab, i) in enumerate((("dulce", 97), ("salado", 99), ("acido", 101), ("amargo", 104))):
        t = max(0.05, v.w(i) - v.w(93))
        (px, py), col, comida, an = SABOR[sab]
        x, y = (200, 820) if k == 0 else (880, 820) if k == 1 else (200, 1560) if k == 2 else (880, 1560)
        els.append(OB(comida, x, y, an * 0.7, z=0.6, keys=aparece(t, 0.3)))
        els.append(brillo(x, y, 120, col, 0.6, 0.55, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.1, "op": 1}]))
    return P(BOCA, els, cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.1, min(d - 0.05, 1.6), "CUALQUIER ZONA", "#141414", "#ffd23fe6", 100, y=600)],
             sfx=[(0.1, "pop", -18)] + [(max(0.05, v.w(i) - v.w(93)), "pop", -18) for i in (97, 99, 101, 104)])


@v.plano(105, "y al mapa le faltaba uno: la lámina con un hueco y una interrogación")
def _(d):
    return P(["#cfe0c8", "#9ab49a"], [BG("bg_aula"), OB("lamina", 540, 1050, 700, z=0.4)] + lengua(x=540, y=1080, ancho=560, zonas=ZON, z=0.42)
             + [senala(780, 1450, 0.2, d - 0.05, 80, MAG)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "FALTABA UNO", "#141414", "#ff3df2e6", 110, y=600)], sfx=[(0.2, "pop", -18)])


@v.plano(111, "el umami, el sabor del caldo: un cuenco de caldo que humea")
def _(d):
    return P(["#3a2414", "#140a06"], [BG("bg_cocina"), OB("caldo", 540, 1250, 860, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                                    brillo(540, 1150, 360, ORO, 0.5, 0.45, pulso=[0.3, 0.8])],
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[amarillo(0.15, d - 0.05, "UMAMI", y=640, tam=150)], sfx=[(0.1, "ding", -16)])


@v.plano(117, "que un químico japonés describió en 1908: el químico en su gabinete, con el caldo")
def _(d):
    return P(PAPEL, [BG("bg_estudio_1800"), OB("quimico", 470, 1280, 900, z=0.5, keys=aparece(0.0, 0.35)),
                     OB("caldo", 840, 1500, 380, z=0.55, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}])],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(max(0.2, v.w(123) - v.w(117)), d - 0.05, 1901, 1908, 0.5, "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "pop", -18), (max(0.2, v.w(123) - v.w(117)), "subida", -18)])


@v.plano(126, "¿te lo enseñaron así a ti? (bucle): la lengua con el mapa de colores otra vez")
def _(d):
    return P(BOCA, lengua(keys=[{"t": 0, "escala": 1.08}, {"t": d, "escala": 1.0}], zonas=ZON, t_zonas=[0.1, 0.2, 0.3, 0.4]),
             cam(1.08, 1.0, (540, 1120)), "corte", hud=[cap(0.2, d - 0.05, "¿Y A TI?", "#141414", "#ff3df2e6", 130, y=600)],
             sfx=[(0.1, "pop", -18), (0.3, "pop", -18)], energia=0.6)


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1100), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(45, "micro: las curvas casi planas de cerca")(micro(PAPEL, lambda d: [OB("grafica_hanig", 540, 1100, 1600, z=0.5, keys=[{"t": 0, "x": 600}, {"t": d, "x": 480}]),
                                                                                   flecha([[100, 1100], [980, 1100]], 0.05, 0.5, "#141414aa", 5, disc=[16, 10], punta=False, z=0.6),
                                                                                   polvo("#fff1c8", 14, (0, 600, 1080, 1500), 4)], None, sfx="tic"))
v.plano(116, "micro: el cuenco de caldo de cerca, el vapor")(micro(["#3a2414", "#140a06"], lambda d: [OB("caldo", 540, 1200, 1500, z=0.5), polvo("#ffffff", 20, (200, 400, 900, 1200), 6)],
                                                                 None, sfx="agua", foco=(540, 1000)))

golpes(v, n=6, deja=1.0, maximo=0.7)
partir(v, n=3)
v.construir("2026-12-10-banco-n-02-mapa-lengua-falso", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1402, "db": -13},
            claves=["mapa", "error", "colegio", "Dulce", "salado", "ácido", "amargo", "no", "Hänig", "borde", "mínimas", "cuarenta",
                    "libro", "gráfica", "mal", "sensibilidad", "nada", "verdad", "receptores", "sabores", "zona", "faltaba", "umami", "caldo",
                    "japonés", "ocho"],
            ep_extra={"sfx_bajo_voz": True})
