"""03 · ¿Cuántas cataratas ves aquí? (el Iguazú) — método denso, estilo del vídeo largo. Lote 2026-12-01-tarde (Agente 20:00 (Jorge)).
Experimento del lote: gancho de pregunta (reto de contar) en el fotograma 0.
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1201t as C  # noqa: E402
from comun_1201t import *  # noqa: E402,F401,F403
import ilus_1201t  # noqa: E402

SVG = ilus_1201t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
CIELO = ["#4a8ac8", "#2a4034"]
OSCURO = ["#14100c", "#05040a"]
CIAN, MAG, LIMA, AMB, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


def agua(x, y, ancho, d, fps=8, z=0.5, cual=("salto_a", "salto_b"), keys=None):
    """Catarata con el agua en movimiento (dos fotogramas alternos)."""
    return flip(list(cual), d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(keys or [])))


def espuma(sem=1, area=(0, 1300, 1080, 1520)):
    return polvo("#ffffff", 70, area, sem)


def panorama(fondo="bg_iguazu", sem=1):
    return [BG(fondo), espuma(sem), espuma(sem + 10, (0, 860, 1080, 960))]


@v.plano(0, "gancho: la panorámica de las cataratas, la cámara se abre y el agua cae (reto: cuéntalas)")
def _(d):
    pan = panorama()
    pan[0] = {**pan[0], "keys": [{"t": 0, "y": 1120, "escala": 1.12}, {"t": d, "y": 960, "escala": 1.0, "ease": "suave"}]}
    vj = flip(["vencejo_a", "vencejo_b"], d, 9, base=lambda n: OB(n, 540, 700, 420, z=0.7, keys=[{"t": 0, "x": 1250, "y": 820}, {"t": d, "x": -200, "y": 560, "ease": "lineal"}]))
    return P(CIELO, pan + vj, cam(1.3, 1.0, (540, 1100)), vineta=0.3, sfx=[(0.0, "agua", -14), (0.1, "whoosh", -20)])


@v.plano(4, "no es una: un solo salto grande, con el agua moviéndose")
def _(d):
    return P(OSCURO, agua(540, 1050, 760, d), cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "NO ES UNA", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "agua", -18)])


@v.plano(7, "son unos doscientos setenta y cinco saltos de agua: el contador sobre la panorámica")
def _(d):
    return P(CIELO, panorama(sem=2), cam(1.0, 1.06, (540, 1050)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 275, max(0.8, d * 0.7), " SALTOS", miles=False, tam=120, color="#141414", capsula="#2ff3ffe6", y=600)], sfx=[(0.05, "subida", -18)])


@v.plano(16, "uno al lado de otro: saltos que aparecen en fila")
def _(d):
    els = []
    for i in range(5):
        els += agua(130 + i * 205, 1100, 250, d, keys=aparece(0.05 + i * 0.12))
    return P(OSCURO, els, cam(1.25, 1.3, (540, 1100)), "corte", sfx=[(0.05 + i * 0.12, "pop", -22) for i in range(5)])


@v.plano(21, "son las cataratas del Iguazú: la panorámica otra vez, más cerca")
def _(d):
    return P(CIELO, panorama(sem=3), cam(1.2, 1.3, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "IGUAZÚ", "#141414", "#ffd23fe6", 150, y=600)], sfx=[(0.3, "ding", -18)])


@v.plano(26, "entre Argentina y Brasil: el mapa con el río de frontera")
def _(d):
    return P(OSCURO, [OB("mapa_iguazu", 540, 1080, 1000, z=0.5, keys=aparece(0.0)), senala(560, 1050, 0.3, d - 0.05, 80, ROJO)],
             cam(1.0, 1.05, (540, 1080)), "corte",
             hud=[cap(0.4, d - 0.05, "BRASIL", "#141414", "#ffffffe6", 100, y=760), cap(0.7, d - 0.05, "ARGENTINA", "#141414", "#ffffffe6", 100, y=1240)], sfx=[(0.3, "pop", -18)])


@v.plano(30, "su frente mide unos dos kilómetros y setecientos metros: flecha de lado a lado")
def _(d):
    return P(CIELO, panorama(sem=4) + [flecha([[40, 1450], [1040, 1450]], 0.1, max(0.6, d * 0.6), CIAN, 12, z=0.7)], cam(1.0, 1.03, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 2.7, max(0.6, d * 0.6), " KM", decimales=1, miles=False, tam=130, color="#141414", capsula="#2ff3ffe6", y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(39, "casi tres veces más ancho que el Niágara: tres saltos frente a uno")
def _(d):
    els = []
    for i in range(3):
        els += agua(200 + i * 340, 800, 330, d, keys=aparece(0.05 + i * 0.12))
    els += agua(420, 1260, 330, d, cual=("salto_b", "salto_a"), keys=aparece(0.5))
    return P(OSCURO, els + [amarillo(0.2, d - 0.05, "IGUAZÚ", 1010, 90, CIAN), amarillo(0.6, d - 0.05, "NIÁGARA", 1250, 70, MAG, x=600)],
             cam(1.0, 1.03, (540, 1050)), "corte", hud=[cap(0.8, d - 0.05, "× 3", "#141414", "#ffd23fe6", 150, y=600)], sfx=[(0.05, "pop", -20), (0.5, "pop", -20), (0.8, "impacto", -18)])


@v.plano(47, "y el salto más alto, la Garganta del Diablo: la herradura de agua y bruma")
def _(d):
    return P(["#7ab0d8", "#ffffff"], [BG("bg_garganta"), polvo("#ffffff", 80, (0, 900, 1080, 1500), 7)], cam(1.0, 1.12, (540, 1100)), "corte",
             hud=[cap(1.2, d - 0.05, "GARGANTA DEL DIABLO", "#ffffff", "#141414e6", 80, y=600)], sfx=[(0.1, "agua", -16)])


@v.plano(56, "cae unos ochenta y dos metros, más que el Niágara: dos saltos con su altura")
def _(d):
    els = agua(330, 1050, 380, d, cual=("salto_alto", "salto_alto")) + agua(800, 1180, 300, d, cual=("salto_bajo", "salto_bajo"))
    return P(OSCURO, els + [flecha([[120, 1500], [120, 640]], 0.1, 0.7, CIAN, 12, z=0.7), flecha([[1010, 1450], [1010, 920]], 0.6, 1.0, MAG, 12, z=0.7),
                            amarillo(0.45, d - 0.05, "NIÁGARA 57 M", 860, 56, MAG, x=640)],
             cam(1.0, 1.03, (540, 1080)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 82, 0.7, " METROS", miles=False, tam=120, color="#141414", capsula="#2ff3ffe6", y=600)], sfx=[(0.1, "subida", -18), (0.9, "pop", -20)])


@v.plano(66, "su nombre viene del guaraní: una gota grande que cae")
def _(d):
    return P(CIELO, [BG("bg_iguazu"), OB("gota", 540, 1000, 360, z=0.6, keys=[{"t": 0, "y": 600, "escala": 0.6}, {"t": d, "y": 1000, "escala": 1.0, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "GUARANÍ", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "agua", -20)])


@v.plano(73, "«agua grande»: la gota crece enorme")
def _(d):
    return P(CIELO, [BG("bg_iguazu"), OB("gota", 540, 1050, 360, z=0.6, keys=[{"t": 0, "escala": 1.0}, {"t": 0.4, "escala": 2.4, "ease": "elastico"}])],
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "«AGUA GRANDE»", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "impacto", -18)])


@v.plano(75, "y a veces es enorme: en junio de 2014, la crecida marrón")
def _(d):
    return P(["#6a7a8a", "#5a3a1a"], [BG("bg_iguazu_crecida"), espuma(8), espuma(9, (0, 860, 1080, 960))], cam(1.05, 1.15, (540, 1100), temblor=3), "corte",
             hud=[cap(0.6, d - 0.05, "JUNIO 2014", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.05, "rumor", -14)])


@v.plano(86, "bajaron más de cuarenta y cinco mil metros cúbicos por segundo: el contador corre")
def _(d):
    return P(["#6a7a8a", "#5a3a1a"], [BG("bg_iguazu_crecida"), espuma(10)], cam(1.0, 1.05, (540, 1100), temblor=2), "corte",
             hud=[contador(0.05, d - 0.05, 0, 45000, max(0.8, d * 0.6), " M³/S", tam=110, color="#141414", capsula="#ff9a5ae6", y=440, contar_prefijo="+")], sfx=[(0.05, "agua", -16)])


@v.plano(97, "unas treinta veces lo normal")
def _(d):
    return P(["#6a7a8a", "#5a3a1a"], [BG("bg_iguazu_crecida"), espuma(11)], cam(1.2, 1.3, (540, 1150), temblor=3), "corte",
             hud=[cap(0.05, d - 0.05, "× 30", "#141414", "#ff9a5ae6", 170, y=600)], sfx=[(0.05, "impacto", -16)])


@v.plano(102, "pero en dos mil veinte, con la sequía: los hilos de agua y la roca")
def _(d):
    return P(["#4a8ac8", "#141c14"], [BG("bg_iguazu_sequia")], cam(1.15, 1.05, (540, 1100)), "corte",
             hud=[cap(0.3, d - 0.05, "2020: SEQUÍA", "#ffffff", "#c0392be6", 110, y=600)], sfx=[(0.3, "roce", -18)])


@v.plano(110, "bajó a menos de una quinta parte: zoom a un hilo de agua")
def _(d):
    return P(["#4a8ac8", "#141c14"], [BG("bg_iguazu_sequia")], cam(1.4, 1.8, (540, 1150)), "corte",
             hud=[cap(0.2, d - 0.05, "MENOS DE 1/5", "#ffffff", "#c0392be6", 120, y=600)], sfx=[(0.2, "golpe", -18)])


@v.plano(117, "y detrás de la cortina viven los vencejos de cascada: un vencejo cruza delante del agua")
def _(d):
    vj = flip(["vencejo_a", "vencejo_b"], d, 9, base=lambda n: OB(n, 540, 900, 440, z=0.7, keys=[{"t": 0, "x": -150, "y": 1100}, {"t": d, "x": 1200, "y": 760, "ease": "lineal"}]))
    return P(OSCURO, agua(540, 1050, 900, d) + vj, cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(0.3, d - 0.05, "VENCEJOS", "#141414", "#5dff8ae6", 130, y=600)], sfx=[(0.3, "whoosh", -20)])


@v.plano(127, "anidan en la roca mojada: el nido con los pichones")
def _(d):
    return P(OSCURO, [OB("roca_nido", 540, 1100, 1100, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.06}]), senala(495, 1060, 0.3, d - 0.05, 190, LIMA)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "ROCA MOJADA", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.3, "ding", -20)])


@v.plano(132, "y cruzan el agua al volar: el vencejo atraviesa la cortina")
def _(d):
    vj = flip(["vencejo_a", "vencejo_b"], d, 9, base=lambda n: OB(n, 540, 1050, 340, z=0.4, keys=[{"t": 0, "x": 540, "y": 1600, "escala": 0.7, "op": 0.3}, {"t": d * 0.5, "y": 1100, "op": 0.5},
                                                                                         {"t": d * 0.55, "op": 1.0}, {"t": d, "x": 600, "y": 600, "escala": 1.2, "ease": "lineal", "op": 1.0}]))
    for e in vj:
        e["z"] = 0.6
    return P(OSCURO, agua(540, 1050, 900, d, z=0.5) + vj, cam(1.0, 1.06, (540, 1050)), "corte", sfx=[(d * 0.5, "agua", -18)])


@v.plano(138, "¿las has visto en persona? (bucle): la panorámica")
def _(d):
    return P(CIELO, panorama(sem=5), cam(1.0, 1.2, (540, 1100)), "corte", sfx=[(0.05, "agua", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), cam_z=(1.2, 1.35)):
    def fn(d):
        return P(fondo, els(d), cam(cam_z[0], cam_z[1], foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=600)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(12, "micro: un salto de cerca")(micro(OSCURO, lambda d: agua(540, 1050, 1000, d), sfx="agua", foco=(540, 1000)))
v.plano(35, "micro: el borde lejano")(micro(CIELO, lambda d: panorama(sem=6), sfx="whoosh", foco=(950, 950), cam_z=(1.6, 1.7)))
v.plano(91, "micro: el agua marrón de cerca")(micro(["#6a7a8a", "#5a3a1a"], lambda d: [BG("bg_iguazu_crecida"), espuma(12)], sfx="rumor", foco=(540, 1200), cam_z=(1.6, 1.8)))
v.plano(122, "micro: el vencejo grande delante del agua")(micro(OSCURO, lambda d: agua(540, 1000, 1100, d) + flip(["vencejo_a", "vencejo_b"], d, 9, base=lambda n: OB(n, 540, 1000, 700, z=0.7, keys=[{"t": 0, "x": 420, "y": 1080}, {"t": d, "x": 660, "y": 940, "ease": "lineal"}])), "VENCEJOS DE CASCADA", "#141414", "#5dff8ae6", "whoosh", foco=(540, 1000), cam_z=(1.0, 1.08)))

golpes(v, n=12, deja=1.0, maximo=0.7)
partir(v)
v.construir("2026-12-01-tarde-03-iguazu", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1203, "db": -13},
            claves=["cataratas", "una", "doscientos", "setenta", "cinco", "saltos", "Iguazú", "Argentina", "Brasil", "kilómetros", "setecientos",
                    "tres", "Niágara", "Garganta", "Diablo", "ochenta", "dos", "guaraní", "agua", "grande", "junio", "catorce", "cuarenta", "mil",
                    "treinta", "veinte", "sequía", "quinta", "vencejos", "roca", "volar"],
            ep_extra={"sfx_bajo_voz": True})
