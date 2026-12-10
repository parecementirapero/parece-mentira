"""02 · La medusa inmortal (Turritopsis dohrnii: vuelve a pólipo y empieza de nuevo; no es invencible) — método denso, estilo del vídeo largo.
Lote 2026-12-10-banco-j. Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210j as C  # noqa: E402
from comun_1210j import *  # noqa: E402,F401,F403
import ilus_1210j  # noqa: E402

SVG = ilus_1210j.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
AZUL = ["#062448", "#020a18"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
FONDO = C.SUELO["bg_fondo_marino"]


def agua(k=0):
    """Agua abierta (alterna fondos) con partículas que suben."""
    return [BG(("bg_oceano", "bg_abismo")[k % 2]), polvo("#dff6ff", 30, (0, 300, 1080, 1700), 5 + k)]


def medusa(x, y, ancho, d, z=0.5, fps=3.0, keys=None):
    """Medusa que late: campana abierta y cerrada alternadas en seco, subiendo a golpes."""
    k = keys if keys is not None else [{"t": 0, "y": y + 40}, {"t": d, "y": y - 40, "ease": "lineal"}]
    return flip(["medusa_a", "medusa_b"], d, fps, base=lambda n: OB(n, x, y, ancho, z=z, keys=list(k)))


def halo(x, y, r, color=CIAN, t0=0.0, z=0.45, i=0.5):
    return brillo(x, y, r, color, i, z, pulso=[0.25, 0.7], keys=[{"t": 0, "op": 0}, {"t": t0, "op": 0}, {"t": t0 + 0.15, "op": 1}])


# ------------------------------------------------------------------ gancho
@v.plano(0, "gancho: la medusa grande ya late y sube, con su estómago rojo; brilla un halo")
def _(d):
    k = arranque(540, 1080, d, "abajo", 260, 60)
    return P(AZUL, agua(0) + [brillo(540, 900, 420, CIAN, 0.35, 0.3, keys=k)] + medusa(540, 1080, 860, d, keys=k, fps=3.5),
             cam(1.12, 1.0, (540, 1000)), vineta=0.5, sfx=[(0.0, "whoosh", -14), (0.3, "agua", -18), (0.6, "brillo", -18)], energia=0.7)


@v.plano(4, "cuando algo va mal, vuelve a empezar: la medusa se encoge y en su sitio crece un pólipo")
def _(d):
    t = max(0.4, d * 0.4)
    return P(AZUL, [BG("bg_fondo_marino"),
                    OB("medusa_c", 540, 1000, 600, z=0.5, keys=[{"t": 0, "y": 900, "op": 1, "escala": 1.0}, {"t": t, "y": 1300, "op": 0, "escala": 0.4, "ease": "entrada"}]),
                    PZ("polipo_solo", 540, FONDO + 60, 560, z=0.5, keys=[{"t": 0, "op": 0, "escala": 0.3}, {"t": t, "op": 0, "escala": 0.3}, {"t": t + 0.35, "op": 1, "escala": 1.0, "ease": "elastico"}]),
                    flecha([[820, 900], [900, 1150], [760, 1360]], 0.2, t, ORO, 8, z=0.6)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "VUELVE A EMPEZAR", "#141414", "#5dff8ae6", 90, y=600)],
             sfx=[(0.2, "whoosh", -18), (t, "pop", -16)])


@v.plano(11, "se llama Turritopsis dohrnii: la medusa de perfil, con su nombre")
def _(d):
    return P(AZUL, agua(1) + [halo(540, 1000, 380, MAG, 0.1)] + medusa(540, 1080, 700, d, fps=2.5),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.05, d - 0.05, "TURRITOPSIS", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(16, "y mide unos cuatro milímetros y medio: una regla a su lado y el tamaño que corre")
def _(d):
    return P(AZUL, agua(0) + [OB("cinta_altura", 230, 1150, 120, z=0.5, keys=aparece(0.0, 0.3))] + medusa(600, 1120, 640, d, fps=2.5)
             + [flecha([[300, 860], [300, 1380]], 0.2, 0.6, ORO, 6, punta=False, z=0.6)],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 4.5, max(0.5, d * 0.45), " MM", decimales=1, tam=120, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "trazo", -18)])


@v.plano(22, "menos que una uña: la medusa diminuta, posada sobre la uña de un dedo")
def _(d):
    return P(AZUL, agua(1) + [OB("dedo_una", 540, 1350, 760, z=0.45, keys=[{"t": 0, "y": 1500}, {"t": 0.35, "y": 1350, "ease": "salida"}]),
                              OB("medusa_a", 540, 1080, 230, z=0.55, keys=[{"t": 0, "y": 1050}, {"t": d, "y": 1070}]), halo(540, 1060, 160, CIAN, 0.2, 0.5)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "MENOS QUE UNA UÑA", "#141414", "#2ff3ffe6", 90, y=600)], sfx=[(0.2, "pop", -18)])


@v.plano(26, "nace de un pólipo pegado al fondo del mar: la colonia en la roca, mecida por el agua")
def _(d):
    return P(AZUL, [BG("bg_fondo_marino"), PZ("polipo_solo", 540, FONDO + 60, 760, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": -1}, {"t": d, "rot": 1}]),
                    senala(540, 1140, 0.4, d - 0.05, 200, ORO)],
             cam(1.0, 1.06, (540, 1250)), "corte", hud=[cap(0.15, d - 0.05, "PÓLIPO", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.3, "ding", -18)])


@v.plano(35, "que suelta medusas diminutas: de los tallos se sueltan medusitas que suben")
def _(d):
    els = [BG("bg_fondo_marino"), PZ("polipo", 540, FONDO + 60, 760, z=0.5)]
    for i, (x0, x1) in enumerate(((380, 300), (560, 600), (720, 820))):
        ti = 0.1 + i * min(0.2, d / 8)
        els.append(OB("medusa_cria", x0, 1150, 120, z=0.55 + i * 0.01, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 1, "x": x0, "y": 1150}, {"t": d, "x": x1, "y": 760, "ease": "salida"}]))
    return P(AZUL, els, cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "SUELTA MEDUSAS", "#141414", "#2ff3ffe6", 100, y=600)],
             sfx=[(0.2, "pop", -20), (0.45, "pop", -22)])


@v.plano(39, "crecen y se reproducen: la medusita crece hasta ser adulta")
def _(d):
    t = max(0.5, d * 0.55)
    return P(AZUL, [BG("bg_kelp"), polvo("#dff6ff", 30, (0, 300, 1080, 1700), 24), OB("medusa_cria", 540, 1080, 220, z=0.5, keys=[{"t": 0, "escala": 1.0, "op": 1}, {"t": t, "escala": 2.4, "op": 0}]),
                              OB("medusa_a", 540, 1080, 640, z=0.5, keys=[{"t": 0, "op": 0, "escala": 0.5}, {"t": t * 0.8, "op": 0, "escala": 0.7}, {"t": t, "op": 1, "escala": 1.0, "ease": "elastico"}]),
                              OB("medusa_cria", 860, 1350, 100, z=0.45, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.2, "op": 0.9, "y": 1350}, {"t": d, "y": 1250}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "CRECEN", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.2, "subida", -20)])


@v.plano(43, "¿y si algo sale mal?: la medusa sola en el agua oscura, una luz roja late")
def _(d):
    return P(AZUL, agua(1) + [halo(540, 1080, 520, ROJO, 0.1, 0.3, 0.35)] + medusa(540, 1080, 640, d, fps=2.0),
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.05, d - 0.05, "¿Y SI SALE MAL?", "#ffffff", "#ff3d3de6", 100, y=600)],
             sfx=[(0.1, "subida", -20)], energia=0.5)


@v.plano(48, "si se hiere: un pez pasa rozando y la medusa se sacude; destello rojo")
def _(d):
    t = max(0.3, d * 0.4)
    return P(AZUL, agua(0) + [OB("medusa_a", 560, 1100, 600, z=0.5, keys=tiembla(560, 1100, t, t + 0.4, 14)),
                              OB("pez_a", 1000, 1000, 380, z=0.55, keys=[{"t": 0, "x": 1150}, {"t": d, "x": -100, "ease": "lineal"}]),
                              brillo(560, 1000, 260, ROJO, 0.7, 0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}, {"t": t + 0.4, "op": 0}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.05, d - 0.05, "HERIDA", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(t, "golpe", -16)])


@v.plano(51, "pasa hambre: la medusa busca y no hay nada que comer; partículas que se apagan")
def _(d):
    return P(AZUL, [BG("bg_abismo")] + medusa(540, 1080, 560, d, fps=1.6) + [OB("caja_comida", 860, 1480, 220, z=0.5, keys=aparece(0.0, 0.3)), *tacha(860, 1480, 0.35, 110)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "HAMBRE", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.35, "zap", -18)])


@v.plano(54, "o el agua cambia de golpe: el termómetro sube y baja de golpe")
def _(d):
    return P(AZUL, agua(0) + medusa(380, 1100, 520, d, fps=3) + [OB("termometro", 800, 1100, 220, z=0.55, keys=tiembla(800, 1100, 0.2, d, 8)),
                                                                halo(800, 1300, 160, ROJO, 0.2, 0.5)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.05, d - 0.05, "¡CAMBIO!", "#141414", "#2ff3ffe6", 100, y=600)], sfx=[(0.2, "tictac", -22)])


@v.plano(59, "no se rinde: la medusa se ilumina")
def _(d):
    return P(AZUL, agua(1) + [halo(540, 1000, 420, LIMA, 0.05, 0.4, 0.6)] + medusa(540, 1080, 700, d, fps=4),
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.0, d, "NO SE RINDE", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.1, "brillo", -16)])


@v.plano(62, "se hunde: la medusa cae despacio hacia la arena, con una flecha hacia abajo")
def _(d):
    return P(AZUL, [BG("bg_fondo_marino"), OB("medusa_b", 540, 900, 520, z=0.5, keys=[{"t": 0, "y": 800, "rot": 0}, {"t": d, "y": 1180, "rot": 8, "ease": "entrada"}]),
                    flecha([[860, 760], [860, 1300]], 0.1, 0.6, ORO, 9, z=0.6)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.0, d, "¡ABAJO!", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "whoosh", -18)])


@v.plano(64, "recoge los tentáculos: la campana se cierra y los tentáculos se recogen")
def _(d):
    t = max(0.4, d * 0.5)
    return P(AZUL, [BG("bg_fondo_marino"), OB("medusa_b", 540, 1150, 560, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                    OB("medusa_c", 540, 1150, 560, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}, {"t": d, "escala": 0.85, "y": 1250}])],
             cam(1.05, 1.12, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "RECOGE", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(t, "pop", -18)])


@v.plano(68, "y se queda en una bolita en el fondo: el quiste se posa en la arena")
def _(d):
    return P(AZUL, [BG("bg_fondo_marino"), PZ("quiste", 540, FONDO + 40, 420, z=0.5, keys=cae(0.0, 0.4, 1100, 1430)),
                    senala(540, 1430, 0.45, d - 0.05, 170, ORO), polvo("#e8dcc0", 20, (380, 1450, 700, 1520), 9)],
             cam(1.0, 1.08, (540, 1350)), "corte", hud=[cap(0.0, d, "UNA BOLITA", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.4, "golpe", -20)])


@v.plano(76, "en uno o dos días: el calendario pasa hojas junto a la bolita")
def _(d):
    return P(AZUL, [BG("bg_fondo_marino"), PZ("quiste", 360, FONDO + 40, 360, z=0.5, keys=late(0.2, 3, 0.05, 0.4)),
                    OB("calendario_hoja", 780, 1100, 300, z=0.55, keys=[{"t": 0, "rot": -6}, {"t": 0.3, "rot": 4}, {"t": 0.6, "rot": -3}, {"t": d, "rot": 2}])],
             cam(1.0, 1.05, (540, 1250)), "corte", hud=[cap(0.05, d - 0.05, "1–2 DÍAS", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.2, "tic", -18), (0.5, "tic", -20)])


@v.plano(81, "esa bolita vuelve a ser un pólipo: de la bolita brotan tallos")
def _(d):
    t = max(0.4, d * 0.4)
    return P(AZUL, [BG("bg_fondo_marino"), PZ("quiste_brilla", 540, FONDO + 40, 420, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                    PZ("polipo_solo", 540, FONDO + 60, 700, z=0.5, keys=[{"t": 0, "op": 0, "escala": 0.4}, {"t": t, "op": 0.6, "escala": 0.6}, {"t": t + 0.4, "op": 1, "escala": 1.0, "ease": "elastico"}])],
             cam(1.0, 1.06, (540, 1250)), "corte", hud=[cap(0.05, d - 0.05, "OTRA VEZ PÓLIPO", "#141414", "#5dff8ae6", 100, y=600)], sfx=[(t, "subida", -18)])


@v.plano(88, "y de él salen medusas nuevas: medusitas que suben en fila")
def _(d):
    els = [BG("bg_fondo_marino"), PZ("polipo", 540, FONDO + 60, 760, z=0.5)]
    for i, x in enumerate((260, 420, 600, 780, 900)):
        ti = 0.05 + i * min(0.14, d / 10)
        els.append(OB("medusa_cria", x, 1100, 130, z=0.55 + i * 0.01, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 1, "y": 1150}, {"t": d, "y": 700 + (i % 2) * 80, "ease": "salida"}]))
    return P(AZUL, els, cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.05, d - 0.05, "MEDUSAS NUEVAS", "#141414", "#2ff3ffe6", 100, y=600)],
             sfx=[(0.1, "pop", -20), (0.3, "pop", -22), (0.5, "pop", -22)])


@v.plano(94, "sus células adultas se transforman en otras: las células cambian de color")
def _(d):
    t = max(0.4, d * 0.45)
    return P(AZUL, [BG("bg_laboratorio"), polvo("#dff6ff", 20, (0, 300, 1080, 1700), 21), OB("celulas_madre", 540, 1080, 700, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 20}]),
                              brillo(540, 1080, 420, MAG, 0.5, 0.55, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}]),
                              brillo(540, 1080, 300, "#ffffff", 0.6, 0.56, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0.9}, {"t": t + 0.25, "op": 0}])],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.05, d - 0.05, "SE TRANSFORMAN", "#141414", "#ff3df2e6", 100, y=600)],
             sfx=[(t, "zap", -16)])


@v.plano(101, "en teoría, podría repetirlo sin fin: ciclo medusa → bolita → pólipo con flechas que giran")
def _(d):
    return P(AZUL, agua(0) + [OB("medusa_a", 540, 1000, 300, z=0.5, keys=aparece(0.0, 0.3)), OB("quiste", 820, 1430, 220, z=0.5, keys=aparece(0.15, 0.3)),
                              OB("polipo_solo", 260, 1430, 300, z=0.5, keys=aparece(0.3, 0.3)),
                              flecha([[700, 1040], [860, 1170], [860, 1320]], 0.2, 0.6, LIMA, 8, z=0.6),
                              flecha([[700, 1500], [540, 1560], [380, 1500]], 0.4, 0.8, LIMA, 8, z=0.6),
                              flecha([[220, 1300], [240, 1120], [380, 1010]], 0.6, 1.0, LIMA, 8, z=0.6)],
             cam(1.0, 1.05, (540, 1130)), "corte", hud=[cap(0.05, d - 0.05, "SIN FIN", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.2, "trazo", -18), (0.6, "trazo", -20)])


@v.plano(107, "por eso la llaman la medusa inmortal: la medusa enorme con halo dorado")
def _(d):
    return P(AZUL, agua(1) + [halo(540, 1000, 520, ORO, 0.05, 0.4, 0.6)] + medusa(540, 1080, 820, d, fps=3),
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.05, d - 0.05, "INMORTAL", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "ding", -16)], energia=0.8)


@v.plano(114, "pero no es invencible: el halo se apaga y una cruz roja aparece")
def _(d):
    return P(AZUL, agua(0) + medusa(540, 1100, 620, d, fps=2) + tacha(540, 1100, 0.3, 200),
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.05, d - 0.05, "NO ES INVENCIBLE", "#ffffff", "#ff3d3de6", 90, y=600)], sfx=[(0.3, "zap", -16)])


@v.plano(118, "se la comen peces y tortugas: una tortuga y un pez van a por la medusa")
def _(d):
    return P(AZUL, agua(1) + [OB("medusa_a", 420, 1000, 260, z=0.5, keys=[{"t": 0, "y": 1000}, {"t": d, "y": 960}]),
                              OB("tortuga_marina", 900, 1250, 700, z=0.55, keys=[{"t": 0, "x": 1100}, {"t": d, "x": 700, "ease": "suave"}]),
                              OB("pez_b", 100, 1500, 300, z=0.55, ex=-1, keys=[{"t": 0, "x": -100}, {"t": d, "x": 300}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "PECES Y TORTUGAS", "#141414", "#ffd23fe6", 90, y=600)], sfx=[(0.2, "mordisco", -16)])


@v.plano(124, "y también enferma: la medusa pierde el color")
def _(d):
    return P(AZUL, [BG("bg_abismo"), polvo("#8a9aa4", 30, (0, 300, 1080, 1700), 22), brillo(540, 1100, 360, "#6a7a8a", 0.4, 0.3), OB("medusa_c", 540, 1100, 560, z=0.5, keys=[{"t": 0, "op": 1, "y": 1060}, {"t": d, "op": 0.45, "y": 1180}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.05, d - 0.05, "ENFERMA", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.1, "pop", -20)], energia=0.4)


@v.plano(127, "nació en el Mediterráneo: mar azul de día, la medusa en primer plano")
def _(d):
    return P(AZUL, [BG("bg_mar_abierto"), polvo("#ffffff", 20, (0, 900, 1080, 1700), 23), brillo(540, 1350, 300, CIAN, 0.4, 0.45), OB("medusa_a", 540, 1350, 380, z=0.5, keys=[{"t": 0, "y": 1400}, {"t": d, "y": 1330}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.05, d - 0.05, "MEDITERRÁNEO", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "ola", -18)])


@v.plano(131, "y hoy viaja por medio mundo en barcos: un barco de carga cruza el mar")
def _(d):
    return P(AZUL, [BG("bg_mar_abierto"), OB("barco_carga", 540, 900, 1000, z=0.5, keys=[{"t": 0, "x": 860}, {"t": d, "x": 380, "ease": "lineal"}] + late(0.1, 2, 0.01, 0.6)),
                    flecha([[1000, 1150], [200, 1150]], 0.2, d * 0.8, CIAN, 7, disc=[22, 12], z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.05, d - 0.05, "EN BARCOS", "#141414", "#ffd23fe6", 120, y=600), contexto(0.6, d - 0.05, "MEDIO MUNDO")],
             sfx=[(0.1, "rumor", -18)])


@v.plano(139, "¿te gustaría poder volver a empezar? (bucle): la medusa grande late y sube, como al principio")
def _(d):
    return P(AZUL, agua(0) + [brillo(540, 900, 420, CIAN, 0.35, 0.3)] + medusa(540, 1080, 860, d, fps=3.5),
             cam(1.0, 1.1, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "¿Y TÚ?", "#141414", "#5dff8ae6", 130, y=600)], sfx=[(0.1, "ding", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(33, "micro: la cabeza de un pólipo")(micro(AZUL, lambda d: [BG("bg_fondo_marino"), PZ("polipo_solo", 540, FONDO + 60, 760, z=0.5)], None, sfx="tic", foco=(520, 1000)))
v.plano(74, "micro: la bolita roja")(micro(AZUL, lambda d: [BG("bg_fondo_marino"), PZ("quiste", 540, FONDO + 40, 520, z=0.5, keys=late(0.0, 2, 0.05, 0.3))], None, sfx="pop", foco=(540, 1380)))
v.plano(98, "micro: una célula se enciende")(micro(AZUL, lambda d: [BG("bg_abismo"), OB("quiste_brilla", 540, 1080, 900, z=0.5), brillo(540, 1060, 200, "#fff6a8", 0.8, 0.55, pulso=[0.2, 0.2])], None, sfx="brillo", foco=(540, 1080)))

golpes(v, n=5, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-j-02-medusa-inmortal", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1212, "db": -13},
            claves=["medusa", "rejuvenecer", "empezar", "Turritopsis", "milímetros", "uña", "pólipo", "fondo", "diminutas", "reproducen", "mal",
                    "hiere", "hambre", "agua", "rinde", "hunde", "tentáculos", "bolita", "días", "nuevas", "células", "transforman", "fin",
                    "inmortal", "invencible", "peces", "tortugas", "enferma", "Mediterráneo", "barcos"],
            ep_extra={"sfx_bajo_voz": True})
