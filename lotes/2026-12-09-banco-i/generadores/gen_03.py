"""03 · ¿De dónde salió esta piedra? (la piedra del altar de Stonehenge vino de Escocia) — método denso, estilo del vídeo largo.
Lote 2026-12-09-banco-i. EXPERIMENTO del lote: gancho de pregunta.
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209i as C  # noqa: E402
from comun_1209i import *  # noqa: E402,F401,F403
import ilus_1209i  # noqa: E402
from ilus_1209i import mapa_xy, PUNTOS  # noqa: E402

SVG = ilus_1209i.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
CIELO = ["#3a7ac8", "#3e6a2a"]
TARDE = ["#2a2a6a", "#1a2a16"]
MAR = ["#0a2440", "#0a2440"]
LAB = ["#0c1626", "#0a1220"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SLL = C.SUELO["bg_llanura"]
SL = C.SUELO["bg_laboratorio"]
MX, MY, MW = 540, 1000, 860   # mapa entero en pantalla


def mxy(lugar, x=MX, y=MY, ancho=MW):
    """Punto del mapa (nombre de PUNTOS o (lon, lat)) en pantalla, con el mapa centrado en (x, y) y de ancho `ancho`."""
    lon, lat = PUNTOS[lugar] if isinstance(lugar, str) else lugar
    px, py = mapa_xy(lon, lat)
    s = ancho / 1080
    return x + (px - 540) * s, y + (py - 750) * s


def mapa(x=MX, y=MY, ancho=MW, keys=None):
    return OB("mapa_gb", x, y, ancho, z=0.4, keys=keys or [])


def mancha(lugar, t0, color, r=50, **k):
    x, y = mxy(lugar, **k)
    return [brillo(x, y, r * 2, color, 0.7, 0.45, keys=[{"t": 0, "op": 0}, {"t": t0, "op": 0}, {"t": t0 + 0.2, "op": 1}], pulso=[0.2, 0.6]),
            {"tipo": "forma", "forma": "circulo", "radio": 14, "relleno": color, "x": x, "y": y, "z": 0.6, "keys": aparece(t0, 0.3)}]


def ruta(a, b, t0, t1, color, curva=0.0, disc=None, g=10, **k):
    x0, y0 = mxy(a, **k)
    x1, y1 = mxy(b, **k)
    mx_, my_ = (x0 + x1) / 2 + curva, (y0 + y1) / 2
    return flecha([[x0, y0], [mx_, my_], [x1, y1]], t0, t1, color, g, disc=disc, z=0.6)


def altar(x, y, ancho, keys=None, z=0.5):
    return OB("piedra_altar", x, y, ancho, z=z, keys=keys or [])


def llanura(tarde=False):
    return BG("bg_llanura_tarde" if tarde else "bg_llanura")


def monumento(x=540, ancho=1300, z=0.4, keys=None, tarde=False):
    return PZ("stonehenge", x, SLL + 40, ancho * 760 / 1400, z=z, pie=30, keys=keys or [])


@v.plano(0, "gancho: la losa enorme del altar cae del cielo sobre la hierba y levanta polvo")
def _(d):
    t = 0.45
    return P(CIELO, [llanura(), altar(540, 1120, 1000, keys=cae(0.0, t, 700, 1120, 0.12) + [{"t": 0, "rot": -5}, {"t": t, "rot": 0}, {"t": d, "escala": 1.05}]),
                     {**polvo("#e8dcc0", 60, (100, 1100, 980, 1300), 3), "keys": [{"t": 0, "op": 0}, {"t": t * 0.4, "op": 0}, {"t": t * 0.5, "op": 1}, {"t": d, "op": 0.3}]}],
             cam(1.15, 1.0, (540, 1080), temblor=0), vineta=0.4, sfx=[(0.0, "whoosh", -14), (t * 0.4, "golpe", -10), (t * 0.4, "rumor", -18)])


@v.plano(5, "es el altar de Stonehenge: la cámara se aleja y aparece el monumento entero")
def _(d):
    return P(CIELO, [llanura(), monumento(keys=[{"t": 0, "escala": 1.3}, {"t": 0.5, "escala": 1.0, "ease": "salida"}, {"t": d, "escala": 1.03}]),
                     senala(540, SLL - 60, 0.4, d - 0.05, 90, ORO)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "STONEHENGE", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.05, "whoosh", -16), (0.4, "ding", -18)])


@v.plano(10, "pesa unas seis toneladas: la losa aprieta el suelo y la hierba tiembla")
def _(d):
    return P(CIELO, [llanura(), altar(540, 1150, 1000, keys=[{"t": 0, "y": 1100}, {"t": 0.25, "y": 1160, "ease": "bote"}, {"t": d, "escala": 1.04}]),
                     PZ("voluntario_3", 930, SLL + 120, 420, z=0.55)],
             cam(1.0, 1.05, (600, 1100), temblor=2), "corte",
             hud=[contador(0.1, d - 0.05, 0, 6, max(0.5, d * 0.5), " T", tam=140, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.2, "golpe", -14)])


@v.plano(14, "durante un siglo se creyó que venía de Gales: en el mapa, una flecha discontinua de Gales a Stonehenge con interrogación")
def _(d):
    return P(MAR, [mapa(keys=[{"t": 0, "escala": 0.95}, {"t": d, "escala": 1.0}])] + mancha("preseli", 0.1, LIMA) + mancha("stonehenge", 0.3, ORO)
             + [ruta("preseli", "stonehenge", 0.3, max(0.8, d * 0.6), "#ffffffcc", curva=0, disc=[18, 14], g=8)],
             cam(1.4, 1.5, mxy((-3.3, 51.8))), "corte", hud=[cap(0.05, d - 0.05, "¿DE GALES?", "#141414", "#5dff8ae6", 120, y=600)])


@v.plano(24, "tenía sentido: el círculo de cerca, con las piedras azules bajas en el centro")
def _(d):
    return P(CIELO, [llanura(), monumento(ancho=2000, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                     brillo(540, SLL - 80, 260, "#8aa0ff", 0.4, 0.45, pulso=[0.15, 0.7]), polvo("#fff4d8", 30, (0, 900, 1080, 1400), 8)],
             cam(1.3, 1.4, (540, SLL - 100)), "corte", sfx=[(0.1, "rumor", -22)])


@v.plano(27, "las piedras azules del círculo sí vienen de Gales: dos piedras azules se levantan en primer plano")
def _(d):
    return P(CIELO, [llanura(), monumento(z=0.3, ancho=1100), PZ("piedra_azul", 380, SLL + 220, 720, z=0.5, pie=20, keys=[{"t": 0, "ey": 0.0}, {"t": 0.4, "ey": 1.0, "ease": "elastico"}]),
                     PZ("piedra_azul", 720, SLL + 260, 620, z=0.52, pie=20, keys=[{"t": 0, "ey": 0.0}, {"t": 0.2, "ey": 0.0}, {"t": 0.6, "ey": 1.0, "ease": "elastico"}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "PIEDRAS AZULES", "#ffffff", "#3a5a9ae6", 100, y=600)], sfx=[(0.3, "golpe", -18), (0.5, "golpe", -18)])


@v.plano(35, "de unas colinas a más de doscientos kilómetros: la ruta de Gales a Stonehenge se dibuja")
def _(d):
    t = max(0.8, d * 0.6)
    return P(MAR, [mapa()] + mancha("preseli", 0.0, "#6a9aff") + mancha("stonehenge", 0.0, ORO)
             + [ruta("preseli", "stonehenge", 0.1, t, "#6a9aff", curva=-40, g=12)],
             cam(1.4, 1.5, mxy((-3.3, 51.8))), "corte",
             hud=[contador(0.1, d - 0.05, 0, 200, t, " KM", contar_prefijo="+", tam=120, color="#ffffff", capsula="#3a5a9ae6", y=600)], sfx=[(0.1, "trazo", -18)])


@v.plano(43, "pero en 2024: la geóloga en su laboratorio, y el año")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), PZ("geologa", 330, SL + 160, 980, z=0.55, keys=[{"t": 0, "x": 280}, {"t": d, "x": 330, "ease": "suave"}]),
                   PZ("microscopio", 760, SL, 640, z=0.5, pie=20)],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2024, max(0.5, d * 0.5), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(48, "un equipo analizó granos minúsculos de esta piedra: un trocito de la losa bajo el microscopio")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), PZ("microscopio", 540, SL, 900, z=0.5, pie=20),
                   altar(300, 1450, 260, z=0.55, keys=aparece(0.1, 0.3)), flecha([[380, 1400], [520, 1270]], 0.3, 0.8, CIAN, 8, z=0.6),
                   brillo(560, 1100, 140, "#fff0c0", 0.6, 0.45, pulso=[0.2, 0.6])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "GRANOS", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.3, "tic", -18)])


@v.plano(57, "y les midió la edad: un cristal de circón gira y sus bandas brillan")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("circon", 540, 1050, 380, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": -8}, {"t": d, "rot": 8}]),
                   brillo(540, 1050, 320, MAG, 0.4, 0.45, pulso=[0.15, 0.5])],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "SU EDAD", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "brillo", -16)])


@v.plano(61, "su química no encajaba con Gales: Gales se tacha en el mapa")
def _(d):
    x, y = mxy("preseli")
    return P(MAR, [mapa()] + mancha("preseli", 0.0, LIMA) + tacha(x, y, 0.3, 90, 0.7),
             cam(1.5, 1.6, (x, y)), "corte", hud=[cap(0.2, d - 0.05, "NO ES DE GALES", "#ffffff", "#c8301ee6", 100, y=600)], sfx=[(0.3, "zap", -16)])


@v.plano(67, "¿y dónde encajaba?: la geóloga, sorprendida")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("cara_geologa", 540, 1180, 900, z=0.5, keys=[{"t": 0, "escala": 0.95}, {"t": d, "escala": 1.03}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿DÓNDE?", "#141414", "#ff3df2e6", 130, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(70, "en el norte de Escocia: el mapa sube hasta el norte y se enciende un punto")
def _(d):
    x, y = mxy("orcadiana")
    return P(MAR, [mapa(keys=[{"t": 0, "y": MY - 300}, {"t": 0.45, "y": MY, "ease": "salida"}])] + mancha("orcadiana", 0.4, CIAN, 70),
             cam(1.4, 1.5, (x, y + 300)), "corte", hud=[cap(0.3, d - 0.05, "ESCOCIA", "#141414", "#2ff3ffe6", 120, y=1150)], sfx=[(0.05, "whoosh", -16), (0.4, "ding", -16)])


@v.plano(75, "a más de setecientos kilómetros: la ruta larga de Escocia a Stonehenge se dibuja")
def _(d):
    t = max(0.8, d * 0.65)
    return P(MAR, [mapa()] + mancha("orcadiana", 0.0, CIAN, 60) + mancha("stonehenge", 0.0, ORO)
             + [ruta("orcadiana", "stonehenge", 0.05, t, CIAN, curva=60, g=12)],
             cam(1.0, 1.04, (MX, MY)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 700, t, " KM", contar_prefijo="+", tam=110, color="#141414", capsula="#2ff3ffe6", y=1140, x=330)],
             sfx=[(0.1, "trazo", -16)], energia=0.8)


@v.plano(80, "el viaje más largo que se conoce: un trofeo brilla sobre Stonehenge al atardecer")
def _(d):
    return P(TARDE, [llanura(True), monumento(), OB("trofeo", 540, 760, 300, z=0.6, keys=aparece(0.2, 0.4) + [{"t": 0.6, "rot": 0}, {"t": d, "rot": 4}]),
                     brillo(540, 760, 260, ORO, 0.5, 0.55, pulso=[0.15, 0.6])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "RÉCORD", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.3, "ding", -14)])


@v.plano(92, "para un monumento de esa época: la losa en el centro del círculo")
def _(d):
    return P(TARDE, [llanura(True), monumento(ancho=2200, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                     brillo(540, 900, 400, "#ffb070", 0.4, 0.3), polvo("#ffe0b0", 40, (0, 700, 1080, 1400), 9)],
             cam(1.3, 1.4, (540, SLL - 120)), "corte", sfx=[(0.1, "rumor", -22)])


@v.plano(97, "y lo hicieron hace más de cuatro mil quinientos años: los años corren al atardecer")
def _(d):
    t = max(0.8, d * 0.55)
    return P(TARDE, [llanura(True), monumento(keys=[{"t": 0, "escala": 1.05}, {"t": d, "escala": 1.0}]),
                     flecha([[160, 1450], [920, 1450]], 0.1, t, ORO, 8, z=0.6)],
             cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 4500, t, " AÑOS", contar_prefijo="+", tam=120, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "subida", -18), (t, "impacto", -16)])


@v.plano(107, "¿cómo?: la losa sola, enorme, en la hierba")
def _(d):
    return P(CIELO, [llanura(), altar(540, 1150, 1050, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 1}])],
             cam(1.1, 1.2, (540, 1120)), "corte", hud=[cap(0.05, d - 0.05, "¿CÓMO?", "#141414", "#ff3df2e6", 140, y=600)], sfx=[(0.05, "pop", -16)])


@v.plano(108, "todavía no se sabe seguro: en el mapa, dos caminos posibles con interrogaciones")
def _(d):
    return P(MAR, [mapa()] + mancha("orcadiana", 0.0, CIAN, 50) + mancha("stonehenge", 0.0, ORO)
             + [ruta("orcadiana", "stonehenge", 0.05, max(0.6, d * 0.5), "#ffffffaa", curva=40, disc=[16, 14], g=7),
                ruta("orcadiana", "stonehenge", 0.25, max(0.7, d * 0.6), "#ffffffaa", curva=330, disc=[16, 14], g=7)],
             cam(1.0, 1.04, (MX, MY)), "corte", hud=[cap(0.2, d - 0.05, "NO SE SABE", "#141414", "#ffffffe6", 110, y=1150, x=540)])


@v.plano(113, "por tierra había montañas y bosques: la losa en su trineo de troncos se atasca entre montañas y pinos")
def _(d):
    s = C.SUELO["bg_tierras_altas"]
    return P(["#5a7a9a", "#22301e"], [BG("bg_tierras_altas"), PZ("trineo", 540, s, 420, z=0.55, pie=15, keys=[{"t": 0, "x": 420}, {"t": d * 0.5, "x": 520, "ease": "salida"}, {"t": d, "x": 525}])]
             + tacha(540, 1200, max(0.5, d * 0.6), 120, 0.7),
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.2, d - 0.05, "POR TIERRA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "rumor", -18), (max(0.5, d * 0.6), "zap", -18)])


@v.plano(119, "así que quizá la llevaron en barco: la barca con la losa avanza por el mar")
def _(d):
    s = C.SUELO["bg_costa_neo"]
    return P(["#4a5a8a", "#1a2a4a"], [BG("bg_costa_neo"), OB("barco_neo", 540, s + 40, 900, z=0.5, keys=[{"t": 0, "x": 380, "rot": -2}, {"t": d, "x": 620, "rot": 2, "ease": "lineal"}]),
                                     polvo("#ffffff", 30, (0, 1050, 1080, 1400), 5)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "¿EN BARCO?", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "ola", -16)])


@v.plano(125, "bordeando la costa: en el mapa, la ruta sigue la orilla de Escocia a Inglaterra")
def _(d):
    t = max(0.8, d * 0.7)
    pts = [mxy(p) for p in ((-3.5, 58.25), (-2.4, 57.6), (-2.0, 57.1), (-2.6, 56.3), (-1.6, 55.4), (-0.6, 54.2), (0.6, 53.1), (1.5, 52.4),
                            (1.2, 51.4), (0.2, 50.6), (-1.6, 50.6), (-1.83, 51.18))]
    return P(MAR, [mapa()] + mancha("orcadiana", 0.0, CIAN, 50) + mancha("stonehenge", 0.0, ORO)
             + [flecha([list(p) for p in pts], 0.05, t, CIAN, 10, z=0.6)],
             cam(1.0, 1.04, (MX, MY)), "corte", hud=[cap(0.2, d - 0.05, "POR LA COSTA", "#141414", "#2ff3ffe6", 100, y=1180, x=540)], sfx=[(0.1, "ola", -20)])


@v.plano(129, "¿tú cómo la habrías movido? (bucle): la losa vuelve a caer sobre la hierba")
def _(d):
    t = 0.4
    return P(CIELO, [llanura(), altar(540, 1120, 1000, keys=cae(0.0, t, 800, 1120, 0.12) + [{"t": d, "escala": 1.05}]),
                     {**polvo("#e8dcc0", 60, (100, 1100, 980, 1300), 3), "keys": [{"t": 0, "op": 0}, {"t": t * 0.5, "op": 1}]}],
             cam(1.0, 1.1, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "¿Y TÚ?", "#141414", "#ff3df2e6", 130, y=600)], sfx=[(t * 0.4, "golpe", -12)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(20, "micro: un siglo")(micro(CIELO, lambda d: [llanura(), altar(540, 1150, 1000)], "100 AÑOS", sfx="tic", foco=(540, 1120)))
v.plano(40, "micro: las colinas de Gales")(micro(MAR, lambda d: [mapa()] + mancha("preseli", 0.0, "#6a9aff", 60), "GALES", cap_f="#5dff8ae6", sfx="tic", foco=mxy("preseli")))
v.plano(79, "micro: 700 km")(micro(MAR, lambda d: [mapa()] + mancha("orcadiana", 0.0, CIAN, 60) + [ruta("orcadiana", "stonehenge", 0.0, 0.01, CIAN, curva=60, g=12)],
                                  "700 KM", cap_f="#2ff3ffe6", sfx="golpe", foco=(MX, MY), y=1120))
v.plano(88, "micro: la losa de cerca")(micro(TARDE, lambda d: [llanura(True), altar(540, 1100, 1300, keys=[{"t": 0, "x": 520}, {"t": d, "x": 560}]),
                                                              brillo(300, 1000, 300, "#ffb070", 0.4, 0.4), polvo("#ffe0b0", 40, (0, 800, 1080, 1400), 10)], None, sfx="tic"))
v.plano(103, "micro: 4.500 años")(micro(TARDE, lambda d: [llanura(True), monumento(ancho=1500), brillo(540, 1000, 400, "#ffb070", 0.4, 0.3)], "4.500", sfx="tic", foco=(540, 1050)))

golpes(v, n=8, deja=1.0, maximo=0.55)
partir(v, n=2)
v.construir("2026-12-09-banco-i-03-piedra-altar-stonehenge", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 12093, "db": -13},
            claves=["piedra", "altar", "Stonehenge", "seis", "toneladas", "siglo", "Gales", "azules", "doscientos", "kilómetros", "veinticuatro",
                    "granos", "edad", "química", "Escocia", "setecientos", "largo", "monumento", "cuatro", "quinientos", "años", "Cómo",
                    "tierra", "montañas", "bosques", "barco", "costa", "movido"],
            ep_extra={"sfx_bajo_voz": True})
