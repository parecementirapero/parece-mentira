"""03 · Mira desde arriba (las líneas de Nazca) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-g.
EXPERIMENTO del lote: gancho de orden («Mira desde arriba.»).
Las figuras son dibujo propio (ilus_1209g.FIGURAS), no calcos de fotos: se van trazando en pantalla con `flecha`.
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209g as C  # noqa: E402
from comun_1209g import *  # noqa: E402,F401,F403
import ilus_1209g  # noqa: E402

SVG = ilus_1209g.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
PAMPA = ["#9a5a3a", "#7a3e26"]
CIELO = ["#3a8ad0", "#f2e0c4"]
SALA = ["#2a3040", "#4a5060"]
CIAN, MAG, LIMA, ORO, ROJO, AMBAR, ARENA = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d", "#ffb060", "#f6e8cc"
SS = C.SUELO["bg_pampa_suelo"]


def dibuja(clave, cx, cy, ancho, t0, t1, color=ARENA, g=14, z=0.5):
    """La figura de Nazca se va trazando: cada trazo empieza cuando acaba el anterior (reparto por longitud)."""
    s = ancho / 1000
    trazos = [[[round(cx + (x - 500) * s), round(cy + (y - 500) * s)] for x, y in tr] for tr in ilus_1209g.FIGURAS[clave]]
    lon = [sum(((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5 for a, b in zip(tr, tr[1:])) or 1 for tr in trazos]
    tot, acc, out = sum(lon), 0.0, []
    for tr, l in zip(trazos, lon):
        a = t0 + (t1 - t0) * acc / tot
        acc += l
        b = t0 + (t1 - t0) * acc / tot
        out.append(flecha(tr, round(a, 3), round(max(b, a + 0.03), 3), color, g, punta=False, z=z))
    return out


def fig(clave, cx, cy, ancho, z=0.45, keys=None, **k):
    return OB(f"fig_{clave}", cx, cy, ancho, z=z, keys=list(keys or []), **k)


def pampa(lisa=False):
    return BG("bg_pampa_lisa" if lisa else "bg_pampa")


@v.plano(0, "gancho: desde muy arriba, un colibrí gigante se va trazando sobre la pampa mientras la cámara baja")
def _(d):
    return P(PAMPA, [pampa()] + dibuja("colibri", 540, 1080, 900, 0.0, max(0.9, d * 0.75), ARENA, 16)
             + [brillo(540, 1080, 500, "#fff0d8", 0.25, 0.3)],
             cam(1.35, 1.0, (540, 1080)), vineta=0.45, sfx=[(0.0, "trazo", -16), (0.3, "whoosh", -16), (0.6, "brillo", -18)])


@v.plano(3, "son animales gigantes dibujados en el desierto: la cámara se aleja y aparecen el mono y la araña al lado")
def _(d):
    return P(PAMPA, [pampa(), fig("colibri", 540, 900, 700), fig("mono", 300, 1350, 420, keys=aparece(0.2, 0.4)), fig("arana", 820, 1380, 340, keys=aparece(0.35, 0.4))],
             cam(1.3, 1.0, (540, 960), (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "GIGANTES", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.2, "pop", -20), (0.35, "pop", -20)])


@v.plano(10, "están en Nazca, en Perú: la pampa a ras de suelo, con sus colinas")
def _(d):
    return P(CIELO, [BG("bg_pampa_suelo"), polvo("#fff0d8", 30, sem=3)], cam(1.0, 1.08, (540, 1000), (600, 1050)), "corte",
             hud=[cap(0.1, d - 0.05, "NAZCA · PERÚ", "#ffffff", "#c0392be6", 110, y=600)], sfx=[(0.1, "whoosh", -16)])


@v.plano(15, "un mono: el mono se traza con su cola en espiral")
def _(d):
    return P(PAMPA, [pampa()] + dibuja("mono", 540, 1080, 860, 0.0, max(0.5, d * 0.85), ARENA, 16), cam(1.1, 1.0, (540, 1080)), "corte",
             hud=[cap(0.0, d - 0.03, "MONO", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.02, "trazo", -18)])


@v.plano(17, "un colibrí: el colibrí, de cerca")
def _(d):
    return P(PAMPA, [pampa(), fig("colibri", 540, 1080, 880, keys=[{"t": 0, "escala": 1.12, "rot": 4}, {"t": d, "escala": 1.0, "rot": 0}])], cam(1.0, 1.05, (540, 1080)), "corte",
             hud=[cap(0.0, d - 0.05, "COLIBRÍ", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.02, "pop", -18)])


@v.plano(19, "una araña: la araña se traza con sus ocho patas")
def _(d):
    return P(PAMPA, [pampa()] + dibuja("arana", 540, 1120, 880, 0.0, max(0.5, d * 0.85), ARENA, 16), cam(1.1, 1.0, (540, 1100)), "corte",
             hud=[cap(0.05, d - 0.05, "ARAÑA", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.02, "trazo", -18)])


@v.plano(21, "algunos miden cientos de metros: una persona diminuta junto al colibrí y una regla que lo mide")
def _(d):
    return P(PAMPA, [pampa(), fig("colibri", 540, 1060, 900), OB("nazca1", 860, 1370, 30, z=0.6, keys=late(0.4, 2, 0.3)),
                     senala(860, 1370, 0.35, d - 0.05, 45, CIAN), flecha([[120, 1450], [960, 1450]], 0.1, max(0.6, d * 0.5), ORO, 10, z=0.6),
                     flecha([[960, 1450], [120, 1450]], 0.1, max(0.6, d * 0.5), ORO, 10, z=0.6)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "CIENTOS DE METROS", "#141414", "#ffd23fe6", 96, y=560)], sfx=[(0.1, "trazo", -18)])


@v.plano(26, "desde el suelo casi no se distinguen: una mujer en la pampa mira el suelo y no ve ninguna figura")
def _(d):
    return P(CIELO, [BG("bg_pampa_suelo"), PZ("nazca2", 420, SS, 700, z=0.55, keys=[{"t": 0, "x": 380}, {"t": d, "x": 440, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¿DESDE EL SUELO?", "#ffffff", "#ff3df2e6", 100, y=560)], sfx=[(0.1, "senal", -20)])


@v.plano(33, "parecen caminos: las líneas claras se pierden hacia el horizonte como caminos")
def _(d):
    return P(CIELO, [BG("bg_pampa_suelo"), flecha([[560, 1900], [700, 1250], [720, 1070]], 0.05, 0.6, CIAN, 8, disc=[20, 14], z=0.6)],
             cam(1.1, 1.2, (620, 1300), (600, 1150)), "corte", hud=[cap(0.05, d - 0.05, "CAMINOS", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "pop", -20)])


@v.plano(35, "los hizo la cultura nazca hace unos dos mil años: dos personas nazcas trabajan en la pampa")
def _(d):
    return P(CIELO, [BG("bg_pampa_suelo"), PZ("nazca1", 330, SS, 760, z=0.55, keys=[{"t": 0, "x": 300}, {"t": d, "x": 340}]),
                     PZ("nazca2", 720, SS + 20, 740, z=0.56, keys=[{"t": 0, "x": 760}, {"t": d, "x": 720}]), polvo("#fff0d8", 30, sem=5)],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 2000, max(0.6, d * 0.5), " AÑOS", contar_prefijo="≈", tam=110, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "tictac", -22, {"dur": 0.8})])


@v.plano(45, "¿cómo?: el suelo de cerca, cubierto de piedras")
def _(d):
    return P(PAMPA, [OB("corte_nazca", 540, 1100, 1080, z=0.45, keys=[{"t": 0, "escala": 1.15}, {"t": d, "escala": 1.0}])], cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[cap(0.0, d - 0.05, "¿CÓMO?", "#ffffff", "#ff3df2e6", 130, y=560)], sfx=[(0.05, "pop", -18)])


@v.plano(46, "quitando las piedras rojizas de arriba: las piedras salen volando de la franja")
def _(d):
    els = [OB("corte_nazca", 540, 1100, 1080, z=0.45)]
    for i, (x, y) in enumerate(((520, 900), (560, 1050), (500, 1200), (580, 1320), (530, 980))):
        ti = 0.05 + i * min(0.15, d / 10)
        lado = -1 if i % 2 else 1
        els.append(OB("piedra_roja", x, y, 120, z=0.6, keys=lanza(ti, ti + 0.4, (x, y), (x + lado * 380, y - 120)) + [{"t": 0, "rot": 0}, {"t": ti + 0.4, "rot": lado * 120}]))
    return P(PAMPA, els, cam(1.05, 1.1, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "PIEDRAS ROJIZAS", "#ffffff", "#c0392be6", 100, y=560)],
             sfx=[(0.1, "whoosh", -18), (0.3, "pop", -22), (0.5, "pop", -22)])


@v.plano(53, "dejar a la vista la tierra clara de debajo: la franja clara brilla")
def _(d):
    return P(PAMPA, [OB("corte_nazca", 540, 1100, 1080, z=0.45), brillo(540, 1120, 260, "#fff6e0", 0.6, 0.5, pulso=[0.15, 0.8]),
                     flecha([[540, 1480], [540, 1200]], 0.1, 0.5, CIAN, 10, z=0.6)],
             cam(1.0, 1.08, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "TIERRA CLARA", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "brillo", -18)])


@v.plano(62, "allí casi nunca llueve: una gota cae sobre la pampa y se tacha")
def _(d):
    return P(CIELO, [BG("bg_pampa_suelo"), OB("gota", 540, 1000, 200, z=0.6, keys=cae(0.0, 0.4, 600, 1000))] + tacha(540, 1000, 0.45, 150),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.05, d - 0.05, "CASI NO LLUEVE", "#ffffff", "#ff3d3de6", 100, y=560)], sfx=[(0.3, "agua", -20), (0.5, "zap", -18)])


@v.plano(66, "por eso siguen ahí: el mono intacto, con el sol que pasa por encima")
def _(d):
    return P(PAMPA, [pampa(), fig("mono", 540, 1080, 900, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                     brillo(200, 600, 400, "#fff0d8", 0.35, 0.3, keys=[{"t": 0, "x": 200}, {"t": d, "x": 800}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "SIGUEN AHÍ", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.1, "pop", -20)])


@v.plano(70, "se hicieron famosos en los años treinta: una avioneta antigua cruza el cielo")
def _(d):
    return P(CIELO, [BG("bg_amanecer"), OB("avioneta", 540, 720, 620, z=0.6, keys=recorrido(v.w(70), v.w(77), (-300, 760), (1000, 680), d))],
             cam(1.0, 1.04, (540, 900)), "corte",
             hud=[contador(0.1, d - 0.05, 1900, 1930, max(0.6, d * 0.5), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=1150)], sfx=[(0.05, "whoosh", -16), (0.3, "rumor", -20)])


@v.plano(77, "cuando los vieron pilotos desde los aviones: desde la avioneta se ve el colibrí entero; su sombra cruza")
def _(d):
    return P(PAMPA, [pampa(), fig("colibri", 540, 1100, 760), OB("avioneta_arriba", 540, 900, 340, z=0.7, keys=[{"t": 0, "x": 1250, "y": 500, "rot": -120}, {"t": d, "x": -150, "y": 1400, "rot": -120, "ease": "lineal"}])],
             cam(1.1, 1.0, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "DESDE EL AVIÓN", "#141414", "#2ff3ffe6", 104, y=560)], sfx=[(0.1, "whoosh", -16)])


@v.plano(84, "¿y crees que ya estaban todos?: la pampa con las tres figuras y una interrogación")
def _(d):
    return P(PAMPA, [pampa(), fig("colibri", 330, 950, 500), fig("mono", 760, 1200, 420), fig("arana", 380, 1400, 300)],
             cam(1.0, 1.08, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "¿ESTABAN TODOS?", "#ffffff", "#ff3df2e6", 100, y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(90, "en dos mil veinticuatro, un equipo japonés publicó su hallazgo: dos investigadores en su laboratorio")
def _(d):
    s = C.SUELO["bg_oficina_gris"]
    return P(SALA, [BG("bg_oficina_gris"), PZ("investigador", 380, s, 780, z=0.55), PZ("investigadora", 700, s, 760, z=0.55, keys=[{"t": 0, "x": 740}, {"t": d, "x": 700}])],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2024, max(0.6, d * 0.4), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "tic", -18)])


@v.plano(100, "con inteligencia artificial y fotos aéreas: la pantalla analiza la foto y marca figuras")
def _(d):
    els = [BG("bg_oficina_gris"), OB("pantalla_ia", 540, 1080, 980, z=0.5, keys=[{"t": 0, "escala": 0.9}, {"t": d, "escala": 1.0}])]
    for i, (x, y) in enumerate(((345, 900), (685, 1080), (810, 870))):
        els.append(senala(x, y, 0.2 + i * 0.25, d - 0.05, 110, LIMA))
    return P(SALA, els, cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "IA + FOTOS AÉREAS", "#141414", "#5dff8ae6", 92, y=560)],
             sfx=[(0.2, "senal", -20), (0.45, "senal", -20), (0.7, "senal", -20)])


@v.plano(106, "encontró trescientas tres figuras nuevas: decenas de figuras pequeñas brotan por la pampa")
def _(d):
    els = [pampa(True)]
    for i in range(24):
        fila, col = divmod(i, 4)
        ti = 0.05 + i * min(0.05, d / 40)
        els.append(fig("llama" if (fila + col) % 2 else "humanoide", 170 + col * 250, 720 + fila * 150, 150, z=0.5,
                       keys=[{"t": 0, "op": 0, "escala": 0.1}, {"t": ti, "op": 0, "escala": 0.1}, {"t": ti + 0.03, "op": 1}, {"t": ti + 0.25, "escala": 1.0, "ease": "elastico"}]))
    return P(PAMPA, els, cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 303, max(0.6, d * 0.6), "", tam=160, color="#141414", capsula="#5dff8ae6", y=560)], sfx=[(0.1, "pop", -22), (0.4, "pop", -22), (0.7, "pop", -22)])


@v.plano(111, "en seis meses: una hoja de calendario cae")
def _(d):
    return P(SALA, [BG("bg_oficina_gris"), OB("calendario_hoja", 540, 1050, 520, z=0.55, keys=cae(0.0, min(0.5, d * 0.5), 600, 1050))],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "6 MESES", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.3, "golpe", -18)])


@v.plano(114, "casi el doble de las que se conocían: dos barras, la de antes y la de ahora, casi el doble de alta")
def _(d):
    t = max(0.6, d * 0.5)
    return P(PAMPA, [pampa(True),
                     {"tipo": "barra", "x": 330, "y": 900, "ancho": 200, "alto": 480, "vertical": True, "color": "#ffb060", "fondo": "#ffffff30", "z": 0.5,
                      "keys": [{"t": 0, "progreso": 0}, {"t": 0.4, "progreso": 0.55, "ease": "salida"}]},
                     {"tipo": "barra", "x": 750, "y": 900, "ancho": 200, "alto": 480, "vertical": True, "color": "#5dff8a", "fondo": "#ffffff30", "z": 0.5,
                      "keys": [{"t": 0, "progreso": 0}, {"t": 0.4, "progreso": 0.55}, {"t": t, "progreso": 0.95, "ease": "salida"}]}],
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[cap(0.1, d - 0.05, "430", "#141414", "#ffb060e6", 100, y=1175, x=330),
                  contador(0.4, d - 0.05, 430, 733, t - 0.4, "", tam=100, color="#141414", capsula="#5dff8ae6", y=1175, x=750),
                  cap(0.2, d - 0.05, "CASI ×2", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.4, "subida", -18)])


@v.plano(122, "son más pequeñas: una llama pequeña al lado del colibrí enorme")
def _(d):
    return P(PAMPA, [pampa(), fig("colibri", 400, 1000, 900, z=0.4, op=0.6), fig("llama", 840, 1300, 180, z=0.55, keys=aparece(0.05, 0.35)),
                     senala(840, 1300, 0.2, d - 0.05, 110, LIMA)],
             cam(1.0, 1.1, (640, 1150), (800, 1250)), "corte", hud=[cap(0.0, d - 0.05, "PEQUEÑAS", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(126, "y están junto a antiguos senderos: un camino por la pampa y una llama dibujada en la ladera, al lado")
def _(d):
    return P(CIELO, [BG("bg_pampa_suelo"), fig("llama", 300, 1250, 300, z=0.5, ey=0.45), fig("humanoide", 860, 1300, 260, z=0.5, ey=0.45),
                     flecha([[560, 1900], [620, 1450], [700, 1100]], 0.05, 0.7, CIAN, 8, disc=[20, 14], z=0.6)],
             cam(1.0, 1.06, (540, 1250)), "corte", hud=[cap(0.1, d - 0.05, "SENDEROS", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "trazo", -20)])


@v.plano(131, "quizá eran para verlas caminando: una persona camina por el sendero y mira la figura")
def _(d):
    return P(CIELO, [BG("bg_pampa_suelo"), fig("llama", 300, 1250, 300, z=0.5, ey=0.45),
                     PZ("nazca1", 640, SS, 620, z=0.6, keys=[{"t": 0, "x": 760}, {"t": d, "x": 600, "ease": "lineal"}], anim={"balanceo": [3, 0.5]})],
             cam(1.0, 1.05, (540, 1250)), "corte", hud=[cap(0.1, d - 0.05, "¿PARA VERLAS?", "#ffffff", "#ff3df2e6", 104, y=560)], sfx=[(0.1, "pop", -20)])


@v.plano(136, "¿para qué crees que hicieron las grandes?: desde arriba otra vez, el colibrí gigante se vuelve a trazar (bucle)")
def _(d):
    return P(PAMPA, [pampa()] + dibuja("colibri", 540, 1080, 900, 0.0, max(0.9, d * 0.7), ARENA, 16),
             cam(1.0, 1.2, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "¿PARA QUÉ?", "#ffffff", "#ff3df2e6", 120, y=560)], sfx=[(0.05, "trazo", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=560):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(42, "micro: 2.000 años")(micro(CIELO, lambda d: [BG("bg_pampa_suelo"), PZ("nazca1", 540, SS, 900, z=0.55)], "2.000", sfx="tic", foco=(540, 1000)))
v.plano(108, "micro: 303")(micro(PAMPA, lambda d: [pampa(True), fig("llama", 540, 1080, 700, z=0.5, keys=late(0.0, 1, 0.08, 0.3))], "303", cap_f="#5dff8ae6", sfx="golpe"))

golpes(v, n=6, deja=1.3, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-g-03-lineas-nazca", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1221, "db": -13},
            claves=["arriba", "gigantes", "Nazca", "Perú", "mono", "colibrí", "araña", "metros", "suelo", "caminos", "nazca", "mil", "piedras",
                    "clara", "llueve", "famosos", "treinta", "pilotos", "todos", "japonés", "inteligencia", "artificial", "trescientas", "seis",
                    "doble", "pequeñas", "senderos", "caminando", "grandes"],
            ep_extra={"sfx_bajo_voz": True})
