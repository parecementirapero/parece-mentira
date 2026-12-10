"""02 · El perezoso baja del árbol una vez por semana para ir al baño (digestión lentísima, jaguares, polillas y algas) — método denso,
estilo del vídeo largo. Lote 2026-12-10-banco-b. Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210b as C  # noqa: E402
from comun_1210b import *  # noqa: E402,F401,F403
import ilus_1210b  # noqa: E402

SVG = ilus_1210b.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
SELVA = ["#2a5a3a", "#1e140a"]
NOCHE = ["#0e2a1e", "#05080a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
S = C.SUELO["bg_selva"]


def selva(noche=False):
    return [BG("bg_selva_noche" if noche else "bg_selva"), OB("tronco", 540, 960, 440, z=0.2),
            polvo("#c8ffd8" if noche else "#fff8d0", 30, (0, 300, 1080, 1500), 7), brillo(760, 420, 260, "#fff8d0", 0.15 if noche else 0.3, 0.1, pulso=[0.1, 3.0])]


def dosel():
    return [BG("bg_dosel"), polvo("#fff8d0", 30, (0, 300, 1080, 1500), 9)]


def suelo():
    return [BG("bg_suelo_selva"), polvo("#fff8d0", 25, (0, 300, 1080, 1500), 11)]


def trepa(x, y, ancho, d, keys=None, fps=3.0, verde=False, z=0.5):
    """El perezoso abrazado al tronco, moviendo los brazos (dos fotogramas en seco)."""
    b = "perezoso_verde" if verde else "perezoso"
    return flip([f"{b}_a", f"{b}_b"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


def rama(x, y, ancho, keys=None, verde=False, z=0.5):
    return OB("perezoso_rama_verde" if verde else "perezoso_rama", x, y, ancho, z=z, keys=keys or [])


def polillas(d, pts, t0=0.0, z=0.7, ancho=110):
    """Una polilla que aletea (dos fotogramas) y recorre `pts`."""
    ks = [{"t": round(t0 + (d - t0) * k / max(1, len(pts) - 1), 3), "x": x, "y": y, "ease": "suave"} for k, (x, y) in enumerate(pts)]
    return flip(["polilla_a", "polilla_b"], d, 14, base=lambda n: OB(n, pts[0][0], pts[0][1], ancho, z=z, keys=list(ks)))


@v.plano(0, "gancho: el perezoso enorme baja por el tronco, brazo tras brazo")
def _(d):
    return P(SELVA, selva() + trepa(540, 900, 640, d, keys=arranque(540, 860, d, "arriba", 220, -90), fps=4)
             + [brillo(540, 700, 300, "#fff8d0", 0.25, 0.3)],
             cam(1.15, 1.0, (540, 950)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.3, "trazo", -20), (0.7, "trazo", -20)])


@v.plano(4, "así va al baño un perezoso: el taco del calendario pasa siete hojas")
def _(d):
    return P(SELVA, [BG("bg_amanecer"), brillo(540, 1000, 400, "#ffd08a", 0.3, 0.1, pulso=[0.1, 2.0]), OB("calendario_taco", 540, 1050, 560, z=0.5, keys=late(0.1, 5, 0.06, max(0.15, d / 7)))],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 1, 7, max(0.6, d * 0.55), " DÍAS", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.1, "tictac", -20, {"dur": 1.0})])


@v.plano(10, "¿por qué tan poco?: la cara del perezoso colgado de la rama, de cerca")
def _(d):
    return P(SELVA, dosel() + [rama(560, 1000, 1150, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 2}])],
             cam(1.3, 1.4, (360, 1020)), "corte", hud=[cap(0.15, d - 0.05, "¿POR QUÉ?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(14, "el de tres dedos come hojas duras: el perezoso en la rama y las tres garras señaladas")
def _(d):
    return P(SELVA, dosel() + [rama(560, 900, 1150, keys=[{"t": 0, "y": 920}, {"t": d, "y": 900}]),
                     OB("rama_hojas", 560, 1260, 980, z=0.6, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 2}]), senala(268, 770, 0.25, d - 0.05, 80, ORO)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "3 DEDOS", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.25, "ding", -18)])


@v.plano(22, "que apenas dan energía: una hoja y una barra de energía casi vacía")
def _(d):
    return P(SELVA, [BG("bg_selva"), OB("hoja", 400, 1000, 520, z=0.5, keys=[{"t": 0, "rot": -10}, {"t": d, "rot": 8}]),
                     {"tipo": "barra", "x": 820, "y": 1000, "ancho": 120, "alto": 460, "vertical": True, "color": ROJO, "fondo": "#ffffff33", "z": 0.6,
                      "keys": [{"t": 0, "progreso": 0}, {"t": 0.5, "progreso": 0.15, "ease": "salida"}]}],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "POCA ENERGÍA", "#ffffff", "#ff3d3de6", 104, y=560)], sfx=[(0.2, "zap", -18)])


@v.plano(25, "su cuerpo gasta menos de la mitad de lo normal: dos barras, lo normal y lo del perezoso")
def _(d):
    t = max(0.6, d * 0.45)
    return P(SELVA, dosel() + [rama(540, 1300, 760, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 3}]),
                     {"tipo": "barra", "x": 380, "y": 900, "ancho": 130, "alto": 440, "vertical": True, "color": "#9aa4b0", "fondo": "#ffffff22", "z": 0.6,
                      "keys": [{"t": 0, "progreso": 0}, {"t": 0.4, "progreso": 1.0, "ease": "salida"}]},
                     {"tipo": "barra", "x": 700, "y": 900, "ancho": 130, "alto": 440, "vertical": True, "color": LIMA, "fondo": "#ffffff22", "z": 0.6,
                      "keys": [{"t": 0, "progreso": 0}, {"t": t, "progreso": 0.42, "ease": "salida"}]}],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "MENOS DE LA MITAD", "#141414", "#5dff8ae6", 84, y=560)], sfx=[(0.1, "subida", -20)])


@v.plano(38, "una sola hoja puede tardar hasta un mes en su estómago: la hoja avanza muy despacio por dentro")
def _(d):
    return P(["#2a0a14", "#0a0206"], [BG("bg_selva_noche"), OB("estomago", 540, 1000, 820, z=0.45, keys=late(0.2, 2, 0.04, 0.6)),
                                       OB("hoja", 440, 900, 200, z=0.55, keys=[{"t": 0, "x": 420, "y": 820, "rot": 0}, {"t": d, "x": 560, "y": 1040, "rot": 60, "ease": "lineal"}])],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 30, max(0.8, d * 0.6), " DÍAS", tam=130, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.2, "tictac", -20, {"dur": 1.2})])


@v.plano(50, "entonces baja muy despacio: el perezoso desciende por el tronco a cámara lenta")
def _(d):
    return P(SELVA, selva() + trepa(540, 900, 520, d, keys=[{"t": 0, "y": 700}, {"t": d, "y": 960, "ease": "lineal"}], fps=2.5)
             + [flecha([[860, 700], [860, 1200]], 0.2, max(0.8, d * 0.8), CIAN, 8, z=0.7)],
             cam(1.0, 1.04, (540, 950)), "corte", hud=[cap(0.2, d - 0.05, "MUY DESPACIO", "#141414", "#2ff3ffe6", 104, y=560)], sfx=[(0.2, "trazo", -20)])


@v.plano(54, "hace su visita junto al tronco y vuelve a subir: abajo, en la hojarasca, y de nuevo arriba")
def _(d):
    t = d * 0.55
    return P(SELVA, suelo() + trepa(540, 1200, 460, d, keys=[{"t": 0, "y": 1220}, {"t": t, "y": 1220}, {"t": d, "y": 960, "ease": "suave"}], fps=3)
             + [flecha([[860, 1300], [860, 900]], t, d - 0.05, LIMA, 8, z=0.7)],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.1, t, "JUNTO AL TRONCO", "#141414", "#ffd23fe6", 96, y=560)], sfx=[(0.1, "trazo", -20), (t, "whoosh", -20)])


@v.plano(64, "en cada viaje pierde de golpe una quinta parte de su peso: báscula y la barra que baja")
def _(d):
    t = max(0.6, d * 0.5)
    return P(SELVA, [BG("bg_selva"), PZ("bascula", 380, S, 640, z=0.5, keys=late(t, 2, 0.05, 0.3)), OB("perezoso_a", 400, S - 250, 300, z=0.55, keys=[{"t": 0, "y": S - 250}, {"t": t, "y": S - 240, "ease": "rebote"}]),
                     {"tipo": "barra", "x": 820, "y": 1040, "ancho": 130, "alto": 460, "vertical": True, "color": ORO, "fondo": "#ffffff22", "z": 0.6,
                      "keys": [{"t": 0, "progreso": 1.0}, {"t": 0.2, "progreso": 1.0}, {"t": t, "progreso": 0.8, "ease": "rebote"}]}],
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "−1/5 DEL PESO", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(t, "golpe", -16)])


@v.plano(76, "pero ahí abajo lo esperan los jaguares: un jaguar acecha en la selva de noche")
def _(d):
    return P(NOCHE, [BG("bg_selva_noche"), OB("jaguar", 540, 1330, 1000, z=0.5, keys=[{"t": 0, "x": 1000}, {"t": d, "x": 520, "ease": "suave"}]),
                     brillo(330, 1260, 60, "#ffe060", 0.5, 0.55, pulso=[0.2, 0.6])],
             cam(1.0, 1.06, (560, 1250)), "corte", hud=[cap(0.2, d - 0.05, "JAGUARES", "#ffffff", "#ff3d3de6", 120, y=560)],
             sfx=[(0.1, "rumor", -16), (0.5, "impacto", -18)], energia=0.8)


@v.plano(83, "cerca de la mitad de las muertes de perezosos ocurren en ese viaje: el perezoso abajo y la sombra del jaguar")
def _(d):
    return P(NOCHE, selva(True) + trepa(540, 1240, 440, d, keys=[{"t": 0, "y": 1240}], fps=3)
             + [OB("jaguar", 160, 1400, 760, z=0.6, keys=[{"t": 0, "x": -200, "op": 0.9}, {"t": d, "x": 120, "ease": "suave"}])],
             cam(1.0, 1.05, (500, 1200), temblor=1), "corte",
             hud=[contador(0.2, d - 0.05, 0, 50, max(0.6, d * 0.5), " %", contar_prefijo="≈", tam=130, color="#ffffff", capsula="#ff3d3de6", y=560)],
             sfx=[(0.2, "subida", -18)], energia=0.85)


@v.plano(96, "¿por qué se arriesga?: la cara del perezoso en el tronco")
def _(d):
    return P(SELVA, selva() + trepa(540, 1000, 640, d, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}], fps=2),
             cam(1.4, 1.5, (540, 740)), "corte", hud=[cap(0.15, d - 0.05, "¿Y EL RIESGO?", "#141414", "#ff3df2e6", 104, y=560)], sfx=[(0.15, "senal", -18)], energia=0.4)


@v.plano(100, "los científicos tienen una pista: el pelo del perezoso de muy cerca, con un anillo")
def _(d):
    return P(SELVA, [BG("pelo_limpio", ancho=1960), senala(540, 1000, 0.25, d - 0.05, 160, CIAN)],
             cam(1.0, 1.08, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "UNA PISTA", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.2, "brillo", -18)])


@v.plano(105, "en su pelo viven unas polillas: polillas que aletean entre los pelos")
def _(d):
    return P(SELVA, [BG("pelo_limpio", ancho=1960)] + polillas(d, [(300, 900), (420, 1100), (380, 1240)], 0.0, ancho=260)
             + polillas(d, [(800, 1200), (700, 980), (760, 820)], 0.0, ancho=220),
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "POLILLAS", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "fugaz", -20)])


@v.plano(110, "que ponen sus huevos justo ahí: la polilla baja al pie del árbol y aparecen los huevecillos")
def _(d):
    t = d * 0.5
    return P(SELVA, suelo() + trepa(540, 640, 420, d, fps=2) + polillas(d, [(640, 760), (720, 1200), (700, 1420)], 0.0, ancho=190)
             + [OB("huevos", 700, 1500, 330, z=0.6, keys=aparece(t, 0.3))],
             cam(1.0, 1.06, (580, 1250)), "corte", hud=[cap(t, d - 0.05, "HUEVOS", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(t, "pop", -16)])


@v.plano(117, "sus crías vuelven volando al pelo: polillas que suben desde el suelo hasta el perezoso del tronco")
def _(d):
    return P(SELVA, selva() + trepa(540, 820, 520, d, fps=2)
             + polillas(d, [(620, 1440), (700, 1100), (600, 860)], 0.0, ancho=100) + polillas(d, [(460, 1460), (380, 1150), (470, 900)], 0.1, ancho=90)
             + [flecha([[880, 1400], [880, 900]], 0.1, 0.8, LIMA, 8, z=0.7)],
             cam(1.0, 1.04, (540, 1100)), "corte", sfx=[(0.1, "fugaz", -20), (0.4, "fugaz", -22)])


@v.plano(122, "lo abonan y crecen algas verdes: el pelo se llena de algas")
def _(d):
    t = max(0.5, d * 0.45)
    return P(SELVA, [BG("pelo_limpio", ancho=1960), {**BG("pelo_algas", ancho=1960), "keys": [{"t": 0, "op": 0}, {"t": t, "op": 1, "ease": "suave"}]}],
             cam(1.0, 1.1, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "ALGAS", "#141414", "#5dff8ae6", 130, y=560)], sfx=[(0.2, "brillo", -18)])


@v.plano(129, "que lo esconden entre las hojas: el perezoso verde casi desaparece en la rama")
def _(d):
    return P(SELVA, dosel() + [rama(620, 950, 1150, verde=True, keys=[{"t": 0, "op": 1}, {"t": d, "op": 0.75}]),
                     OB("rama_hojas", 420, 1000, 900, z=0.6, keys=[{"t": 0, "rot": 4}, {"t": d, "rot": -2}]),
                     OB("rama_hojas", 760, 1120, 900, z=0.62, keys=[{"t": 0, "rot": -6}, {"t": d, "rot": 2}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "CAMUFLAJE", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.2, "brillo", -20)])


@v.plano(135, "¿lo sabías? (bucle): el perezoso vuelve a bajar por el tronco")
def _(d):
    return P(SELVA, selva() + trepa(540, 860, 640, d, keys=[{"t": 0, "y": 760}, {"t": d, "y": 900, "ease": "suave"}], fps=4),
             cam(1.0, 1.12, (540, 950)), "corte", sfx=[(0.1, "whoosh", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=560):
    def fn(d):
        return P(fondo, els(d) + [polvo("#fff8d0", 25, (0, 300, 1080, 1500), 5)], cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(18, "micro: la hoja dura de cerca")(micro(SELVA, lambda d: [BG("bg_selva"), OB("hoja", 540, 1000, 900, z=0.5, keys=[{"t": 0, "rot": -6}, {"t": d, "rot": 4}])], None, sfx="mordisco"))
v.plano(45, "micro: un mes")(micro(SELVA, lambda d: [BG("bg_selva"), OB("calendario_hoja", 540, 1000, 600, z=0.5, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 3}])], "1 MES", sfx="tic"))
v.plano(120, "micro: una polilla de cerca")(micro(SELVA, lambda d: [BG("pelo_limpio", ancho=1960)] + polillas(d, [(460, 1100), (620, 900)], 0.0, ancho=520), None, sfx="fugaz"))
v.plano(82, "micro: los ojos del jaguar")(micro(NOCHE, lambda d: [BG("bg_selva_noche"), OB("jaguar", 1150, 1100, 1900, z=0.5, keys=[{"t": 0, "x": 1180}, {"t": d, "x": 1120}])], None, sfx="impacto", foco=(520, 1060)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-b-02-perezoso-semana", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1211, "db": -13},
            claves=["semana", "baño", "perezoso", "poco?", "tres", "dedos", "hojas", "energía", "mitad", "mes", "estómago", "despacio", "tronco",
                    "quinta", "peso", "jaguares", "muertes", "arriesga?", "pista", "pelo", "polillas", "huevos", "volando", "algas", "verdes", "esconden"],
            ep_extra={"sfx_bajo_voz": True})
