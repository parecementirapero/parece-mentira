"""01 · El hielo no debería flotar — método denso, estilo del vídeo largo. Lote 2026-12-02-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1202t as C  # noqa: E402
from comun_1202t import *  # noqa: E402,F401,F403
import ilus_1202t  # noqa: E402

SVG = ilus_1202t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#06121e", "#020810"]
COC = ["#2a2018", "#0e0a06"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SC = SUELO["bg_cocina"]


def en_vaso(cubo_keys, x=540, y=1150, ancho=760, extra=(), z=0.5):
    """Vaso de agua con el cubito dentro: vaso (detrás) · cubito · capa de agua de delante (lo sumergido se ve teñido)."""
    return [OB("vaso", x, y, ancho, z=z), OB("cubito", x, y, ancho * 0.44, z=z + 0.01, keys=cubo_keys), OB("vaso_frente", x, y, ancho, z=z + 0.02)] + list(extra)


AGUA_Y = 1150 - 760 * 760 / 520 / 2 + 250 * 760 / 520   # línea del agua del vaso en pantalla


@v.plano(0, "gancho: un cubito enorme cae en un vaso de agua, salpica y se queda flotando arriba")
def _(d):
    t = min(0.5, d * 0.35)
    ks = [{"t": 0, "y": 640, "rot": -18, "escala": 1.25}, {"t": t, "y": AGUA_Y + 60, "escala": 1.0, "rot": 6, "ease": "entrada"}, {"t": t + 0.35, "y": AGUA_Y - 10, "rot": -3, "ease": "salida"},
          {"t": t + 0.8, "y": AGUA_Y + 20, "rot": 2, "ease": "suave"}] + flota(d, 10, AGUA_Y + 5, 1.6)[2:]
    spl = OB("salpicadura", 540, AGUA_Y - 60, 700, z=0.6, keys=[{"t": 0, "op": 0, "escala": 0.3}, {"t": t, "op": 0, "escala": 0.3}, {"t": t + 0.05, "op": 1, "escala": 0.9},
                                                                  {"t": t + 0.5, "op": 0, "escala": 1.2}])
    return P(COC, [BG("bg_cocina")] + en_vaso(ks, extra=[spl]), cam(1.0, 1.06, (540, 1050)), vineta=0.35,
             sfx=[(0.0, "whoosh", -18), (t, "agua", -12), (t + 0.05, "burbuja", -16)])


@v.plano(5, "casi todo se hunde: un bloque de metal sólido cae en metal derretido y se va abajo")
def _(d):
    return P(["#2a1206", "#0a0402"], [BG("bg_galeria"), OB("crisol", 540, 1250, 900, z=0.5),
                                      OB("lingote", 540, 1000, 300, z=0.52, keys=[{"t": 0, "y": 700, "rot": -10, "op": 1}, {"t": min(0.5, d * 0.3), "y": 1050, "rot": 0, "ease": "entrada"},
                                                                                  {"t": d, "y": 1230, "op": 0.15}]),
                                      OB("crisol_frente", 540, 1250, 900, z=0.55), brillo(540, 1080, 300, "#ffa21e", 0.5, 0.4)]
             + ondas(540, 1080, min(0.5, d * 0.3), d, 0.6, r1=280, color=ORO, ey=0.25),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "SE HUNDE", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "golpe", -16), (0.5, "burbuja", -18)])


@v.plano(11, "se aprieta y se va al fondo: el bloque baja con una flecha hasta el fondo")
def _(d):
    return P(["#2a1206", "#0a0402"], [BG("bg_galeria"), OB("crisol", 540, 1250, 1100, z=0.5),
                                      OB("lingote", 540, 1000, 260, z=0.52, keys=[{"t": 0, "y": 1080, "op": 0.6, "escala": 1.05}, {"t": d, "y": 1300, "op": 0.25, "escala": 0.92}]),
                                      OB("crisol_frente", 540, 1250, 1100, z=0.55),
                                      flecha([[860, 900], [860, 1400]], 0.2, min(1.0, d * 0.6), CIAN, 14, z=0.7)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.4, d - 0.05, "AL FONDO", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.2, "roce", -18)])


@v.plano(22, "el agua hace lo contrario: el cubito sube desde el fondo del vaso hasta la superficie")
def _(d):
    ks = [{"t": 0, "y": 1500, "rot": 10}, {"t": min(1.0, d * 0.6), "y": AGUA_Y + 10, "rot": -4, "ease": "salida"}] + flota(d, 8, AGUA_Y + 10, 1.4)[3:]
    return P(COC, [BG("bg_cocina")] + en_vaso(ks, extra=[flecha([[860, 1550], [860, 950]], 0.1, min(0.8, d * 0.5), LIMA, 14, z=0.7)]),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "AL REVÉS", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.1, "burbuja", -16)])


@v.plano(27, "al congelarse ocupa un nueve por ciento más: el cubito se hincha y un contador llega a 9 %")
def _(d):
    return P(NEGRO, [BG("bg_cueva_hielo"), OB("cubito", 540, 1100, 520, z=0.55, keys=[{"t": 0, "escala": 0.92}, {"t": min(1.6, d * 0.7), "escala": 1.09, "ease": "salida"}]),
                     brillo(540, 1100, 360, "#bfefff", 0.4, 0.4), polvo("#ffffff", 30, (0, 600, 1080, 1700), 7)],
             cam(1.0, 1.06, (540, 1100)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 9, max(0.6, d * 0.6), " % MÁS", miles=False, tam=130, color="#141414", capsula="#2ff3ffe6", y=600)], sfx=[(0.1, "subida", -18)])


@v.plano(35, "¿por qué?: una molécula de agua gigante gira")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("mol_agua", 540, 1050, 700, z=0.55, keys=[{"t": 0, "rot": -20, "escala": 0.8}, {"t": d, "rot": 25, "escala": 1.0, "ease": "salida"}]),
                     brillo(540, 1050, 380, CIAN, 0.35, 0.4)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.05, d - 0.02, "¿POR QUÉ?", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.05, "ding", -16)])


@v.plano(37, "sus moléculas se agarran unas a otras: tres moléculas se acercan y se unen con trazos discontinuos")
def _(d):
    t = min(1.2, d * 0.4)
    m = [OB("mol_agua", 300, 900, 300, z=0.55, keys=[{"t": 0, "x": 160, "y": 820, "rot": -30}, {"t": t, "x": 320, "y": 920, "rot": 0, "ease": "salida"}]),
         OB("mol_agua", 760, 900, 300, z=0.55, keys=[{"t": 0, "x": 920, "y": 800, "rot": 40}, {"t": t, "x": 760, "y": 920, "rot": 10, "ease": "salida"}]),
         OB("mol_agua", 540, 1300, 300, z=0.55, keys=[{"t": 0, "x": 540, "y": 1500, "rot": 150}, {"t": t, "x": 540, "y": 1300, "rot": 180, "ease": "salida"}])]
    return P(NEGRO, [BG("bg_via_lactea")] + m + [flecha([[400, 960], [680, 960]], t, t + 0.3, CIAN, 8, disc=[16, 12], punta=False, z=0.6),
                                                  flecha([[350, 1000], [500, 1230]], t + 0.2, t + 0.5, CIAN, 8, disc=[16, 12], punta=False, z=0.6),
                                                  flecha([[730, 1000], [580, 1230]], t + 0.4, t + 0.7, CIAN, 8, disc=[16, 12], punta=False, z=0.6)],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(max(0.3, t), d - 0.05, "PUENTES DE HIDRÓGENO", "#141414", "#2ff3ffe6", 80, y=600)],
             sfx=[(t, "tic", -18), (t + 0.2, "tic", -18), (t + 0.4, "tic", -18)])


@v.plano(48, "al enfriarse: agua líquida desordenada que tiembla, copos que caen y un termómetro que baja")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("agua_liquida", 480, 1050, 1000, z=0.5, keys=tiembla(480, 1050, 0.0, d, 6, 0.08)),
                     OB("termometro", 900, 1100, 150, z=0.6), OB("copo_nieve", 200, 700, 160, z=0.6, keys=[{"t": 0, "y": 500, "rot": 0}, {"t": d, "y": 900, "rot": 90}])],
             cam(1.0, 1.04, (540, 1050)), "corte", sfx=[(0.1, "brillo", -18)])


@v.plano(51, "forman una red de hexágonos llena de huecos: la red del hielo aparece y la cámara se acerca a un hueco")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("red_hielo", 540, 1050, 1250, z=0.5, keys=aparece(0.0, 0.5)),
                     senala(540, 1050, min(1.3, d * 0.6), d - 0.05, 120, ORO)],
             cam(1.0, 1.25, (540, 1050)), "corte", hud=[cap(min(1.3, d * 0.6), d - 0.05, "HUECOS", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.1, "brillo", -18), (min(1.3, d * 0.6), "pop", -18)])


@v.plano(59, "más huecos, menos peso: líquido apretado a la izquierda y hielo con huecos a la derecha, en cajas iguales")
def _(d):
    caja = lambda x, c: {"tipo": "forma", "forma": "rect", "ancho": 470, "alto": 470, "relleno": "#ffffff", "op_relleno": 0, "grosor": 8, "borde": c, "x": x, "y": 1050, "z": 0.7}
    return P(NEGRO, [BG("bg_via_lactea"), OB("agua_liquida", 290, 1050, 460, z=0.5), OB("red_hielo", 790, 1050, 460, z=0.5), caja(290, MAG), caja(790, CIAN)],
             cam(1.0, 1.03, (540, 1050)), "corte",
             hud=[rotulo(0.2, d - 0.05, "AGUA", tam=80, color="#141414", capsula="#ff3df2e6", x=290, y=1360),
                  rotulo(0.5, d - 0.05, "HIELO", tam=80, color="#141414", capsula="#2ff3ffe6", x=790, y=1360)], sfx=[(0.2, "pop", -18), (0.5, "pop", -18)])


@v.plano(67, "y el hielo sube: el cubito asoma por la superficie del agua")
def _(d):
    ks = [{"t": 0, "y": AGUA_Y + 160}, {"t": min(0.8, d * 0.6), "y": AGUA_Y + 5, "ease": "salida"}]
    return P(COC, [BG("bg_cocina")] + en_vaso(ks, ancho=900, y=1250), cam(1.1, 1.18, (540, 1000)), "corte", sfx=[(0.1, "burbuja", -16)])


@v.plano(71, "un iceberg esconde casi nueve décimas partes bajo el mar: la cámara baja de la punta a la masa sumergida")
def _(d):
    return P(["#0a2a44", "#020a14"], [BG("bg_mar_iceberg"), polvo("#cfefff", 24, (0, 760, 1080, 1900), 5)],
             cam(1.0, 1.0, (540, 700), (540, 1250)), "corte",
             hud=[rotulo(0.25, d - 0.05, "9 DE CADA 10", tam=110, color="#141414", capsula="#2ff3ffe6", y=1450)], sfx=[(0.1, "ola", -16), (0.6, "burbuja", -18)])


@v.plano(83, "esa rareza salva vidas: un pez nada bajo el hielo del lago")
def _(d):
    return P(["#0a2a44", "#020a14"], [BG("bg_lago_invierno"), OB("pez_a", 540, 1150, 460, z=0.55, keys=[{"t": 0, "x": 120}, {"t": d, "x": 860, "ease": "lineal"}] + flota(d, 12, 1150, 1.2)),
                                      polvo("#cfefff", 20, (0, 800, 1080, 1700), 6)],
             cam(1.05, 1.1, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "SALVA VIDAS", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(0.1, "agua", -18)])


@v.plano(88, "el agua líquida pesa más a unos cuatro grados: termómetro grande que se para en 4")
def _(d):
    return P(NEGRO, [BG("bg_ventana_invierno"), OB("termometro", 540, 1100, 260, z=0.55, keys=aparece(0.0)), brillo(540, 1300, 200, ROJO, 0.4, 0.4)],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.2, d - 0.05, 20, 4, max(0.6, d * 0.6), " °C", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.2, "tic", -18)])


@v.plano(97, "en un lago profundo: sección del lago con una flecha de profundidad")
def _(d):
    return P(["#0a2a44", "#020a14"], [BG("bg_lago_invierno"), flecha([[960, 760], [960, 1650]], 0.2, min(1.0, d * 0.6), ORO, 12, z=0.7),
                                      OB("pez_c", 380, 1500, 300, z=0.5, keys=[{"t": 0, "x": 300}, {"t": d, "x": 460}])],
             cam(1.0, 1.04, (540, 1150)), "corte", hud=[cap(0.4, d - 0.05, "PROFUNDO", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.2, "roce", -18)])


@v.plano(102, "el agua más fría se queda arriba y se congela primero: la franja de arriba brilla en cian y cuaja")
def _(d):
    capa = {"tipo": "forma", "forma": "rect", "ancho": 1200, "alto": 160, "relleno": "#bfefff", "op_relleno": 0.55, "grosor": 0, "borde": "#ffffff", "x": 540, "y": 790, "z": 0.45,
            "keys": [{"t": 0, "op": 0}, {"t": min(1.0, d * 0.5), "op": 1}]}
    return P(["#0a2a44", "#020a14"], [BG("bg_lago_invierno"), capa, brillo(540, 800, 400, CIAN, 0.5, 0.46)]
             + [OB("copo_nieve", 150 + k * 260, 400, 90, z=0.6, keys=[{"t": 0, "y": 300 + k * 30, "rot": 0}, {"t": d, "y": 640, "rot": 120}]) for k in range(4)],
             cam(1.0, 1.06, (540, 900)), "corte", hud=[cap(0.2, d - 0.05, "0 °C ARRIBA", "#141414", "#2ff3ffe6", 110, y=1300)], sfx=[(0.2, "brillo", -16)])


@v.plano(113, "el hielo hace de tapa: anillo sobre la capa de hielo")
def _(d):
    return P(["#0a2a44", "#020a14"], [BG("bg_lago_invierno"), senala(540, 675, 0.1, d - 0.05, 300, ORO)],
             cam(1.0, 1.08, (540, 800)), "corte", hud=[cap(0.15, d - 0.05, "TAPA", "#141414", "#ffd23fe6", 130, y=1100)], sfx=[(0.1, "golpe", -18)])


@v.plano(118, "debajo, los peces pasan el invierno a cuatro grados: tres peces nadan cerca del fondo")
def _(d):
    peces = [OB("pez_a", 300, 1450, 300, z=0.55, keys=[{"t": 0, "x": 100}, {"t": d, "x": 560}]),
             OB("pez_b", 700, 1250, 260, z=0.55, keys=[{"t": 0, "x": 560}, {"t": d, "x": 980}]),
             OB("pez_c", 500, 1620, 240, z=0.55, keys=[{"t": 0, "x": 260}, {"t": d, "x": 620}])]
    return P(["#0a2a44", "#020a14"], [BG("bg_lago_invierno")] + peces + [polvo("#cfefff", 20, (0, 800, 1080, 1700), 9)],
             cam(1.0, 1.05, (540, 1250)), "corte", hud=[cap(0.4, d - 0.05, "4 °C", "#141414", "#5dff8ae6", 130, y=1000)], sfx=[(0.2, "agua", -18)])


@v.plano(128, "¿y si el hielo se hundiera?: el cubito baja al fondo del vaso y una cruz roja")
def _(d):
    ks = [{"t": 0, "y": AGUA_Y + 10}, {"t": min(1.0, d * 0.7), "y": 1520, "rot": 20, "ease": "entrada"}]
    return P(COC, [BG("bg_cocina")] + en_vaso(ks), cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[cap(0.1, d - 0.05, "¿Y SI SE HUNDIERA?", "#141414", "#ff3df2e6", 90, y=600)], sfx=[(0.1, "burbuja", -16), (0.6, "golpe", -18)])


@v.plano(134, "muchos lagos se helarían de abajo arriba: el lago se va llenando de hielo desde el fondo")
def _(d):
    capa = {"tipo": "forma", "forma": "rect", "ancho": 1200, "alto": 1200, "relleno": "#dff6ff", "op_relleno": 0.85, "grosor": 0, "borde": "#ffffff", "x": 540, "y": 2350, "z": 0.45,
            "keys": [{"t": 0, "y": 2350}, {"t": d, "y": 1850, "ease": "suave"}]}
    return P(["#0a2a44", "#020a14"], [BG("bg_lago_invierno"), OB("pez_b", 540, 1300, 260, z=0.4, keys=[{"t": 0, "x": 420}, {"t": d, "x": 700}]), capa,
                                      flecha([[120, 1800], [120, 1150]], 0.2, min(1.0, d * 0.6), MAG, 14, z=0.7)],
             cam(1.0, 1.04, (540, 1300)), "corte", hud=[cap(0.3, d - 0.05, "DE ABAJO ARRIBA", "#141414", "#ff3df2e6", 100, y=560)], sfx=[(0.2, "brillo", -18)])


@v.plano(141, "ojo: una nevera con el congelador")
def _(d):
    return P(COC, [BG("bg_cocina"), PZ("nevera", 540, SC + 40, 1100, z=0.5, keys=aparece(0.0, 0.3))], cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[cap(0.05, d - 0.02, "OJO", "#141414", "#ff3d3de6", 130, y=560)], sfx=[(0.05, "pop", -16)])


@v.plano(142, "esa misma fuerza revienta botellas en el congelador: la botella helada se raja")
def _(d):
    t = min(1.4, d * 0.55)
    return P(NEGRO, [BG("bg_cueva_hielo"), OB("botella", 540, 1150, 380, z=0.55, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.02, "op": 0}] + tiembla(540, 1150, t - 0.5, t, 5)),
                     OB("botella_rota", 540, 1150, 380, z=0.56, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.02, "op": 1}]),
                     OB("destello", 600, 1100, 300, z=0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.05, "op": 1}, {"t": t + 0.4, "op": 0}])],
             cam(1.0, 1.08, (540, 1120)), "corte", sfx=[(t, "impacto", -14)])


@v.plano(150, "¿lo habías pensado alguna vez? (bucle): el cubito vuelve a caer al vaso")
def _(d):
    ks = [{"t": 0, "y": 420, "rot": -18}, {"t": d, "y": AGUA_Y - 120, "rot": -6, "ease": "entrada"}]
    return P(COC, [BG("bg_cocina")] + en_vaso(ks), cam(1.0, 1.04, (540, 1050)), "corte", sfx=[(0.05, "whoosh", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(31, "micro: nueve por ciento")(micro(NEGRO, lambda d: [BG("bg_cueva_hielo"), OB("cubito", 540, 1100, 700)], "9 %", cap_f="#2ff3ffe6", foco=(540, 1100)))
v.plano(80, "micro: la masa sumergida")(micro(["#0a2a44", "#020a14"], lambda d: [BG("bg_mar_iceberg")], None, sfx="burbuja", foco=(540, 1350)))
v.plano(147, "micro: grieta")(micro(NEGRO, lambda d: [BG("bg_cueva_hielo"), OB("botella_rota", 540, 1150, 600)], None, sfx="golpe", foco=(540, 1100)))

golpes(v, n=10, deja=1.0, maximo=0.7)
partir(v)
v.construir("2026-12-02-tarde-01-hielo-flota", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1202, "db": -13},
            claves=["hielo", "flotar", "hunde", "congelarse", "fondo", "contrario", "nueve", "ciento", "moléculas", "puentes", "hidrógeno",
                    "hexágonos", "huecos", "peso", "sube", "iceberg", "décimas", "mar", "vidas", "cuatro", "grados", "lago", "profundo",
                    "arriba", "tapa", "peces", "invierno", "hundiera", "abajo", "botellas", "congelador"],
            ep_extra={"sfx_bajo_voz": True})
