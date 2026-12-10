"""01 · Los «mares» de la Luna son de lava (Riccioli 1651, cuencas de impacto, basalto, Apolo 11) — método denso, estilo del vídeo largo.
Lote 2026-12-10-banco-j. Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210j as C  # noqa: E402
from comun_1210j import *  # noqa: E402,F401,F403
import ilus_1210j  # noqa: E402

SVG = ilus_1210j.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
CIAN, MAG, LIMA, ORO, ROJO, LAVA = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d", "#ff8a2a"
NOCHE = C.SUELO["bg_cielo_1651"]
LUNA = C.SUELO["bg_luna_superficie"]


def cielo(k=0):
    """Espacio sin suelo (nebulosas que se alternan de un plano al siguiente)."""
    return [BG(("bg_esp_violeta", "bg_esp_petroleo", "bg_espacio")[k % 3]), estrellas(40, 7 + k)]


def luna_gira(n, x, y, ancho, d, r0=-6, r1=6, z=0.45, extra=None):
    return OB(n, x, y, ancho, z=z, keys=[{"t": 0, "rot": r0}, {"t": d, "rot": r1}] + (extra or []))


def lava_late(x, y, r, t0=0.0, z=0.5):
    return brillo(x, y, r, LAVA, 0.7, z, pulso=[0.25, 0.6], keys=[{"t": 0, "op": 0}, {"t": t0, "op": 0}, {"t": t0 + 0.15, "op": 1}])


# ------------------------------------------------------------------ gancho
@v.plano(0, "gancho: la Luna enorme entra girando con sus mares al rojo, la lava late")
def _(d):
    k = arranque(540, 1080, d, "abajo", 260, 30)
    return P(NEGRO, cielo(1) + [brillo(540, 1080, 620, LAVA, 0.35, 0.3, keys=k),
                               {**OB("luna_lava", 540, 1080, 1020, z=0.45, keys=k + [{"t": 0, "rot": -12}, {"t": d, "rot": 6}])},
                               lava_late(420, 1010, 230, 0.0), lava_late(640, 980, 170, 0.25)],
             cam(1.12, 1.0, (540, 1080)), vineta=0.45, sfx=[(0.0, "whoosh", -14), (0.3, "rumor", -14), (0.6, "brillo", -18)], energia=0.8)


@v.plano(5, "nunca fueron de agua: la Luna con océanos azules y una cruz roja encima")
def _(d):
    return P(NEGRO, cielo(2) + [luna_gira("luna_oceanos", 540, 1080, 880, d, 4, -4, extra=aparece(0.0, 0.3))] + tacha(540, 1080, max(0.35, d * 0.4), 260),
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "SIN AGUA", "#ffffff", "#ff3d3de6", 120, y=600)],
             sfx=[(max(0.35, d * 0.4), "zap", -16)])


@v.plano(9, "son las manchas oscuras de la Luna: la Luna gris y un anillo en una mancha")
def _(d):
    return P(NEGRO, cielo(3) + [luna_gira("luna_mares", 540, 1080, 900, d, -3, 5),
                               senala(400, 950, 0.3, d - 0.05, 150, ORO), senala(660, 1060, 0.55, d - 0.05, 110, ORO)],
             cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.02, d - 0.02, "MANCHAS", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.3, "ding", -18), (0.55, "ding", -20)])


@v.plano(16, "los primeros astrónomos con telescopio: noche del siglo XVII, el telescopio apunta a la Luna")
def _(d):
    return P(NEGRO, [BG("bg_cielo_1651"), OB("luna_llena", 820, 620, 300, z=0.3, keys=[{"t": 0, "y": 640}, {"t": d, "y": 600}]),
                     brillo(820, 620, 260, "#e8f0ff", 0.4, 0.29),
                     PZ("telescopio", 380, NOCHE, 700, z=0.5, keys=[{"t": 0, "rot": 4}, {"t": min(0.6, d * 0.4), "rot": 0, "ease": "suave"}]),
                     flecha([[560, 900], [760, 690]], 0.3, 0.8, CIAN, 6, disc=[18, 10], z=0.55)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[contexto(0.15, d - 0.05, "SIGLO XVII")], sfx=[(0.2, "whoosh", -18)], energia=0.4)


@v.plano(21, "creyeron que eran océanos: la Luna se vuelve azul en el cielo")
def _(d):
    t = max(0.3, d * 0.35)
    return P(NEGRO, [BG("bg_cielo_1651"), OB("luna_mares", 540, 900, 720, z=0.4, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                     OB("luna_oceanos", 540, 900, 720, z=0.41, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}, {"t": d, "escala": 1.05}]),
                     brillo(540, 900, 460, "#7fd8ff", 0.4, 0.3, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}])],
             cam(1.0, 1.05, (540, 950)), "corte", hud=[cap(0.15, d - 0.05, "¿OCÉANOS?", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(t, "agua", -18)])


@v.plano(25, "en mil seiscientos cincuenta y uno: el astrónomo levanta la vista; el año corre")
def _(d):
    return P(NEGRO, [BG("bg_cielo_1651"), OB("luna_llena", 860, 560, 260, z=0.3), brillo(860, 560, 220, "#e8f0ff", 0.4, 0.29),
                     OB("astronomo", 520, 1180, 880, z=0.5, keys=[{"t": 0, "y": 1240}, {"t": 0.4, "y": 1180, "ease": "elastico"}, {"t": d, "y": 1165}])],
             cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 1500, 1651, max(0.6, d * 0.5), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "whoosh", -18)])


@v.plano(32, "el jesuita italiano Giovanni Riccioli: primer plano del astrónomo")
def _(d):
    return P(NEGRO, [BG("bg_cielo_1651"), OB("astronomo", 540, 1160, 1250, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                     brillo(760, 700, 260, "#cfe0ff", 0.35, 0.55)],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "RICCIOLI", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.15, "pop", -18)])


@v.plano(36, "las bautizó en su mapa: el mapa de la Luna cae sobre la mesa y se dibujan las manchas")
def _(d):
    return P(OSC, [BG("bg_estudio_1800"), OB("mapa_luna", 540, 1060, 760, z=0.5, keys=cae(0.0, 0.35, 860, 1060) + [{"t": 0, "rot": -8}, {"t": 0.35, "rot": -2}]),
                   flecha([[300, 760], [430, 900], [560, 880]], 0.4, 0.9, ORO, 6, z=0.6),
                   flecha([[820, 1380], [690, 1200], [620, 1180]], 0.6, 1.1, ORO, 6, z=0.6)],
             cam(1.0, 1.05, (540, 1060)), "corte", hud=[cap(0.2, d - 0.05, "SU MAPA", "#141414", "#ffd23fe6", 120, y=560)],
             sfx=[(0.35, "golpe", -20), (0.5, "trazo", -18)])


@v.plano(41, "aún usamos sus nombres: los mares se iluminan uno tras otro")
def _(d):
    els = cielo(4) + [luna_gira("luna_mares", 540, 1080, 900, d, 2, -4)]
    s = 900 / 800
    for i, (mx, my, rx, ry, _) in enumerate(ilus_1210j.MARES[:6]):
        els.append(brillo(540 + (mx - 400) * s, 1080 + (my - 400) * s, max(rx, ry) * s * 0.9, CIAN, 0.55, 0.5,
                          keys=[{"t": 0, "op": 0}, {"t": 0.15 + i * min(0.16, d / 9), "op": 0}, {"t": 0.25 + i * min(0.16, d / 9), "op": 1}]))
    return P(NEGRO, els, cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "AÚN HOY", "#141414", "#2ff3ffe6", 120, y=600)],
             sfx=[(0.2, "brillo", -20), (0.6, "brillo", -22)])


@v.plano(45, "como el Mar de la Tranquilidad: la cámara se acerca al mar resaltado")
def _(d):
    return P(NEGRO, cielo(5) + [luna_gira("luna_tranquilidad", 540, 1080, 1000, d, 0, 3), senala(668, 1092, 0.3, d - 0.05, 140, CIAN)],
             cam(1.0, 1.25, (540, 1080), (640, 1080)), "corte", hud=[cap(0.1, d - 0.05, "MAR DE LA TRANQUILIDAD", "#141414", "#2ff3ffe6", 80, y=600)],
             sfx=[(0.3, "ding", -18)])


@v.plano(51, "¿y qué son de verdad?: la Luna gira y una lupa pasa sobre un mar")
def _(d):
    return P(NEGRO, cielo(6) + [luna_gira("luna_mares", 540, 1080, 880, d, -8, 8),
                               OB("lupa", 300, 900, 380, z=0.6, keys=[{"t": 0, "x": 200, "y": 1300}, {"t": d, "x": 460, "y": 980, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "¿QUÉ SON?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(56, "hace miles de millones de años: la Luna joven, sin manchas, y un asteroide que se acerca")
def _(d):
    return P(NEGRO, cielo(7) + [luna_gira("luna_joven", 600, 1150, 820, d, 0, 6),
                               OB("impacto_luna", 240, 520, 420, z=0.55, keys=[{"t": 0, "x": 160, "y": 420}, {"t": d, "x": 360, "y": 720, "ease": "entrada"}]),
                               flecha([[120, 320], [330, 690]], 0.1, d * 0.8, ORO, 6, disc=[18, 10], z=0.5)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[],
             sfx=[(0.1, "meteoro", -16)], energia=0.6)


@v.plano(62, "impactos gigantes: el asteroide choca contra la Luna y estalla un destello")
def _(d):
    t = max(0.25, d * 0.3)
    return P(NEGRO, cielo(8) + [OB("luna_joven", 540, 1180, 1000, z=0.45, keys=tiembla(540, 1180, t, t + 0.4, 12)),
                               OB("impacto_luna", 300, 600, 500, z=0.55, keys=[{"t": 0, "x": 240, "y": 520, "op": 1}, {"t": t, "x": 420, "y": 860, "ease": "entrada"}, {"t": t + 0.02, "op": 0}]),
                               brillo(440, 880, 420, "#fff4d8", 0.95, 0.6, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.05, "op": 1}, {"t": d, "op": 0.2}])]
             + ondas(440, 880, t, d, 0.4, r1=380, color=LAVA),
             cam(1.0, 1.06, (540, 1000), temblor=3), "corte", hud=[cap(0.02, d - 0.02, "¡IMPACTO!", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(t, "impacto", -9), (t + 0.05, "golpe", -12)], energia=0.9)


@v.plano(65, "abrieron enormes cuencas: corte del suelo, la cuenca vacía con grietas")
def _(d):
    return P(NEGRO, cielo(9) + [OB("cuenca_vacia", 540, 1340, 1400, z=0.45, keys=[{"t": 0, "escala": 1.08}, {"t": d, "escala": 1.0}]),
                               flecha([[260, 1060], [520, 1230]], 0.2, 0.6, ORO, 7, z=0.6), flecha([[820, 1060], [560, 1230]], 0.3, 0.7, ORO, 7, z=0.6)],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "CUENCAS", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.2, "trazo", -18)])


@v.plano(67, "después, la lava subió desde dentro: las grietas se encienden y la lava sube")
def _(d):
    return P(NEGRO, cielo(10) + [OB("cuenca_vacia", 540, 1340, 1400, z=0.45),
                                OB("cuenca_sube", 540, 1340, 1400, z=0.46, keys=[{"t": 0, "op": 0}, {"t": min(0.5, d * 0.3), "op": 1}]),
                                flecha([[540, 1680], [540, 1320]], 0.2, 0.8, LAVA, 10, z=0.6), flecha([[380, 1680], [400, 1360]], 0.35, 0.95, LAVA, 8, z=0.6),
                                flecha([[700, 1680], [680, 1360]], 0.45, 1.05, LAVA, 8, z=0.6), lava_late(540, 1600, 300, 0.2)],
             cam(1.0, 1.06, (540, 1300)), "corte", hud=[cap(0.15, d - 0.05, "LAVA", "#141414", "#ff8a2ae6", 130, y=600)],
             sfx=[(0.2, "rumor", -14), (0.5, "subida", -20)], energia=0.8)


@v.plano(73, "y las inundó: el cuenco se llena de lava al rojo")
def _(d):
    return P(NEGRO, cielo(11) + [OB("cuenca_sube", 540, 1340, 1400, z=0.45),
                                OB("cuenca_llena", 540, 1340, 1400, z=0.46, keys=[{"t": 0, "op": 0}, {"t": min(0.45, d * 0.4), "op": 1}]),
                                lava_late(540, 1060, 360, 0.3)],
             cam(1.05, 1.15, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¡INUNDADA!", "#141414", "#ff8a2ae6", 110, y=600)], sfx=[(0.2, "agua", -16)])


@v.plano(76, "al enfriarse: la lava se apaga y queda roca negra; caen copos de frío")
def _(d):
    t = max(0.4, d * 0.55)
    return P(NEGRO, cielo(12) + [OB("cuenca_llena", 540, 1340, 1400, z=0.45, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                                OB("cuenca_basalto", 540, 1340, 1400, z=0.44),
                                OB("copo_nieve", 300, 800, 160, z=0.6, keys=[{"t": 0, "y": 700, "rot": 0}, {"t": d, "y": 960, "rot": 90}]),
                                OB("copo_nieve", 780, 760, 120, z=0.6, keys=[{"t": 0, "y": 640, "rot": 0}, {"t": d, "y": 900, "rot": -90}])],
             cam(1.05, 1.12, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "SE ENFRÍA", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.2, "brillo", -20)])


@v.plano(80, "una roca oscura y rica en hierro: la roca de basalto gira y brillan sus cristales")
def _(d):
    return P(NEGRO, [BG("bg_luna_superficie"), PZ("roca_basalto", 540, LUNA + 80, 620, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": -4}, {"t": d, "rot": 4}]),
                     brillo(470, 1120, 90, "#cfe8ff", 0.8, 0.55, pulso=[0.3, 0.4])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.05, d - 0.05, "HIERRO", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.1, "golpe", -20), (0.4, "brillo", -20)])


@v.plano(88, "por eso se ven como manchas: la cuenca negra encaja en la mancha de la Luna")
def _(d):
    return P(NEGRO, cielo(13) + [luna_gira("luna_mares", 540, 1080, 900, d, -4, 3), senala(668, 1092, 0.2, d - 0.05, 120, CIAN),
                                OB("roca_basalto", 860, 1500, 260, z=0.6, keys=[{"t": 0, "x": 960}, {"t": d * 0.7, "x": 860, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "OSCURAS", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.2, "ding", -18)])


@v.plano(94, "casi todas en la cara que vemos: la Tierra mira a la Luna, que enseña sus manchas")
def _(d):
    return P(NEGRO, cielo(14) + [OB("tierra_azul", 260, 1450, 360, z=0.4, anim={"girar": 4}),
                                luna_gira("luna_mares", 720, 900, 520, d, 0, 4),
                                flecha([[360, 1330], [620, 1060]], 0.2, 0.8, CIAN, 7, disc=[20, 12], z=0.6)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "LA CARA QUE VEMOS", "#141414", "#2ff3ffe6", 90, y=600)], sfx=[(0.2, "whoosh", -18)])


@v.plano(101, "en mil novecientos sesenta y nueve: el módulo baja hacia la superficie")
def _(d):
    return P(NEGRO, [BG("bg_luna_superficie"), OB("tierra_azul", 880, 820, 170, z=0.2),
                     PZ("modulo_ascenso", 540, LUNA + 30, 520, z=0.5, keys=[{"t": 0, "y": 900}, {"t": d, "y": 1000, "ease": "salida"}]),
                     brillo(540, 1100, 140, "#ffe9a8", 0.6, 0.45, pulso=[0.3, 0.2])],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 1900, 1969, max(0.6, d * 0.5), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "rumor", -18)], energia=0.6)


@v.plano(107, "el Apolo once se posó: el módulo toca el suelo y levanta polvo")
def _(d):
    return P(NEGRO, [BG("bg_luna_superficie"), OB("tierra_azul", 880, 820, 170, z=0.2),
                     PZ("modulo_ascenso", 540, LUNA + 30, 600, z=0.5, keys=cae(0.0, 0.35, 900, 1000)),
                     polvo("#d8d6ce", 30, (300, 1100, 780, 1250), 4), brillo(540, 1200, 300, "#d8d6ce", 0.5, 0.55, keys=[{"t": 0, "op": 0}, {"t": 0.35, "op": 1}, {"t": d, "op": 0.2}])],
             cam(1.0, 1.05, (540, 1050), temblor=1), "corte", hud=[cap(0.0, d, "APOLO 11", "#141414", "#ffd23fe6", 120, y=600)],
             sfx=[(0.35, "golpe", -16)])


@v.plano(112, "en el Mar de la Tranquilidad: un punto cian late en el mar de la Luna")
def _(d):
    return P(NEGRO, cielo(15) + [luna_gira("luna_tranquilidad", 540, 1080, 1000, d, 2, -2),
                                brillo(668, 1092, 60, CIAN, 1.0, 0.55, pulso=[0.3, 0.5]), senala(668, 1092, 0.2, d - 0.05, 90, CIAN)],
             cam(1.1, 1.35, (600, 1080), (660, 1090)), "corte", hud=[cap(0.15, d - 0.05, "TRANQUILIDAD", "#141414", "#2ff3ffe6", 110, y=600)],
             sfx=[(0.2, "senal", -18)])


@v.plano(118, "trajo unos veintidós kilos de rocas: la caja de muestras se llena; el peso corre")
def _(d):
    return P(NEGRO, [BG("bg_luna_tierra"), PZ("caja_muestras", 540, C.SUELO["bg_luna_tierra"] + 220, 560, z=0.5, keys=aparece(0.0, 0.3)),
                     OB("roca_basalto", 420, 700, 160, z=0.55, keys=cae(0.2, 0.55, 700, 1110)), OB("roca_basalto", 660, 650, 130, z=0.55, keys=cae(0.45, 0.8, 650, 1110))],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 22, max(0.6, d * 0.5), " KG", tam=130, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.55, "golpe", -20), (0.8, "golpe", -20)])


@v.plano(124, "eran basalto: la lupa sobre la roca, con sus burbujas")
def _(d):
    return P(NEGRO, [BG("bg_luna_tierra"), OB("roca_basalto", 540, 1150, 900, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                     OB("lupa", 560, 1080, 520, z=0.6, keys=[{"t": 0, "x": 760, "y": 1300}, {"t": d * 0.6, "x": 600, "y": 1100, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "BASALTO", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(126, "lava solidificada: la cuenca pasa de lava a roca negra")
def _(d):
    t = max(0.35, d * 0.45)
    return P(NEGRO, cielo(16) + [OB("cuenca_basalto", 540, 1340, 1400, z=0.44),
                                OB("cuenca_llena", 540, 1340, 1400, z=0.45, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}])],
             cam(1.08, 1.18, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "LAVA SÓLIDA", "#141414", "#ff8a2ae6", 110, y=600)], sfx=[(t, "brillo", -20)])


@v.plano(128, "¿qué dibujo ves tú en las manchas? (bucle): la Luna grande gira y sus mares vuelven a brillar")
def _(d):
    t = max(0.6, d * 0.6)
    return P(NEGRO, cielo(1) + [luna_gira("luna_mares", 540, 1080, 980, d, -6, -12),
                               OB("luna_lava", 540, 1080, 980, z=0.46, keys=[{"t": 0, "op": 0, "rot": -6}, {"t": t, "op": 0}, {"t": d, "op": 1, "rot": -12}])],
             cam(1.0, 1.1, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "¿QUÉ VES TÚ?", "#141414", "#5dff8ae6", 110, y=600)], sfx=[(0.2, "ding", -18), (t, "rumor", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(64, "micro: el destello del impacto")(micro(NEGRO, lambda d: cielo(18) + [OB("impacto_luna", 540, 1000, 900, z=0.5, keys=[{"t": 0, "escala": 0.8}, {"t": d, "escala": 1.2}])], None, sfx="golpe", foco=(540, 1000)))
v.plano(70, "micro: la grieta al rojo")(micro(NEGRO, lambda d: cielo(19) + [OB("cuenca_sube", 540, 1340, 1400, z=0.45), lava_late(540, 1450, 200)], None, sfx="zap", foco=(540, 1450)))
v.plano(85, "micro: los cristales de la roca")(micro(NEGRO, lambda d: [BG("bg_luna_superficie"), OB("roca_basalto", 540, 1080, 1400, z=0.5), brillo(520, 1000, 120, "#cfe8ff", 0.9, 0.55, pulso=[0.2, 0.2])], None, sfx="brillo", foco=(520, 1040)))
v.plano(110, "micro: la pata del módulo pisa el polvo")(micro(NEGRO, lambda d: [BG("bg_luna_superficie"), PZ("modulo_ascenso", 540, LUNA + 30, 600, z=0.5), polvo("#d8d6ce", 30, (300, 1100, 780, 1250), 5)], None, sfx="golpe", foco=(420, 1150)))
v.plano(121, "micro: una roca cae en la caja")(micro(NEGRO, lambda d: [BG("bg_luna_tierra"), PZ("caja_muestras", 540, C.SUELO["bg_luna_tierra"] + 220, 560, z=0.5),
                                                                       OB("roca_basalto", 540, 800, 180, z=0.55, keys=cae(0.0, max(0.2, d * 0.6), 800, 1110))], None, sfx="golpe", foco=(540, 1100)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=0)
v.construir("2026-12-10-banco-j-01-mares-de-lava", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1211, "db": -13},
            claves=["mares", "lava", "agua", "manchas", "oscuras", "Luna", "astrónomos", "telescopio", "océanos", "seiscientos", "cincuenta",
                    "Riccioli", "mapa", "nombres", "Tranquilidad", "verdad", "millones", "impactos", "cuencas", "subió", "inundó", "enfriarse",
                    "roca", "hierro", "basalto", "cara", "sesenta", "Apolo", "once", "veintidós", "kilos", "solidificada", "dibujo"],
            ep_extra={"sfx_bajo_voz": True})
