"""02 · El Salar de Uyuni, el espejo más grande del mundo (Bolivia) — método denso, estilo del vídeo largo.
Lote 2026-12-10-banco-q. EXPERIMENTO del lote: gancho de pregunta («¿Dónde termina el cielo?»).
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210q as C  # noqa: E402
from comun_1210q import *  # noqa: E402,F401,F403
import ilus_1210q  # noqa: E402

SVG = ilus_1210q.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
CIELO = ["#1a54a0", "#dcecf8"]
ESPEJO = ["#1a54a0", "#1e5aa4"]
SAL = ["#1a54a0", "#d6dce2"]
SUB = ["#2a4a5a", "#0a1a24"]
ESP = ["#02030a", "#0a1030"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SU = C.SUELO["bg_uyuni"]
SE = C.SUELO["bg_uyuni_espejo"]
HZ = ilus_1210q.HZ_U


def bandada(i0, i1, y=560):
    """Bandada lejana que cruza el cielo del salar (detalle de fondo que dura varios planos)."""
    return lambda d: [IMG("vencejo_a", ancho=60, x=0, y=y, z=0.12, keys=recorrido(v.w(i0), v.w(i1), (1150, y), (-80, y - 140), d)),
                      IMG("vencejo_b", ancho=48, x=0, y=y + 40, z=0.12, keys=recorrido(v.w(i0) + 0.4, v.w(i1) + 0.4, (1180, y + 40), (-60, y - 90), d))]


BAN = bandada(8, 49)
BAN2 = bandada(58, 101, 500)


def coche_lejos(i0, i1, y=1010, ancho=150):
    """Un todoterreno diminuto que cruza el salar a lo lejos (escala; dura varios planos)."""
    return lambda d: [IMG("todoterreno", ancho=ancho, x=0, y=y, z=0.3, keys=recorrido(v.w(i0), v.w(i1), (-100, y), (1180, y), d))]


COCHE = coche_lejos(15, 38)


@v.plano(0, "gancho (pregunta): un todoterreno cruza a toda velocidad un espejo de agua; abajo, su reflejo boca abajo y nubes en el suelo")
def _(d):
    ks = [{"t": 0, "x": 1000}, {"t": 0.4, "x": 600, "ease": "salida"}, {"t": d, "x": 470, "ease": "suave"}]
    return P(ESPEJO, [BG("bg_uyuni_espejo")] + refleja("todoterreno", 600, SE, 460, z=0.5, keys=ks, op=0.55, pie=58)
             + [polvo("#e8f6ff", 40, (300, 1420, 1080, 1620), 2), brillo(600, SE, 380, "#ffffff", 0.3, 0.45)],
             cam(1.15, 1.25, (540, SE - 120)), vineta=0.4, sfx=[(0.0, "whoosh", -10), (0.15, "agua", -14), (0.6, "agua", -18)], energia=0.8)


@v.plano(4, "aquí no se sabe: una viajera de pie sobre el espejo, con su reflejo; la línea del horizonte se borra")
def _(d):
    return P(ESPEJO, [BG("bg_uyuni_espejo")] + refleja("viajera_0", 540, SE, 620, z=0.5, op=0.5)
             + [flecha([[0, HZ], [1080, HZ]], 0.05, 0.4, "#ffffffcc", 5, disc=[20, 14], punta=False, z=0.4) | {"keys": [{"t": 0.05, "progreso": 0}, {"t": 0.4, "progreso": 1, "ease": "salida"}, {"t": 0.7, "op": 1}, {"t": d, "op": 0}]}],
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "¿HORIZONTE?", "#141414", "#ff3df2e6", 120, y=600)], sfx=[(0.1, "brillo", -18)])


@v.plano(8, "es el Salar de Uyuni, en Bolivia: el salar blanco hasta el volcán; una llama cruza")
def _(d):
    return P(SAL, [BG("bg_uyuni"), PZ("llama", 860, SU, 420, z=0.5, keys=[{"t": 0, "x": 960}, {"t": d, "x": 760}])] + BAN(d),
             cam(1.08, 1.0, (540, 1150)), "corte",
             hud=[cap(0.15, d - 0.05, "SALAR DE UYUNI", "#141414", "#ffd23fe6", 110, y=600), contexto(0.4, d - 0.05, "BOLIVIA")], sfx=[(0.1, "whoosh", -16), (0.4, "ding", -18)])


@v.plano(15, "el desierto de sal más grande del mundo: un montón de cristales de sal crece en primer plano")
def _(d):
    return P(SAL, [BG("bg_uyuni"), PZ("cristal_sal", 540, 1560, 640, z=0.5, keys=aparece(0.0, 0.4) + late(0.6, 2, 0.06, 0.3)),
                   polvo("#ffffff", 30, (100, 1100, 1000, 1600), 3), brillo(540, 1350, 300, "#ffffff", 0.35, 0.45, pulso=[0.3, 0.5])] + COCHE(d) + BAN(d),
             cam(1.0, 1.06, (540, 1250)), "corte", hud=[cap(0.2, d - 0.05, "EL MÁS GRANDE", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.05, "brillo", -16)])


@v.plano(23, "tiene más de diez mil kilómetros cuadrados: la cámara se aleja y un cuadro cian se abre sobre el salar")
def _(d):
    return P(SAL, [BG("bg_uyuni"), flecha([[160, 1560], [920, 1560], [700, 1000], [380, 1000], [160, 1560]], 0.1, max(0.7, d * 0.5), CIAN, 9, punta=False, z=0.6),
                   brillo(540, 1300, 380, CIAN, 0.2, 0.3, pulso=[0.3, 0.5])] + COCHE(d) + BAN(d),
             cam(1.15, 1.0, (540, 1250)), "corte",
             hud=[contador(0.15, d - 0.05, 0, 10000, max(0.7, d * 0.55), " KM²", contar_prefijo="+", tam=120, color="#141414", capsula="#2ff3ffe6", y=600)],
             sfx=[(0.15, "subida", -18), (0.3, "trazo", -20)])


@v.plano(30, "a más de tres mil seiscientos metros: una flecha sube desde el nivel del mar hasta el salar")
def _(d):
    return P(SAL, [BG("bg_uyuni"), flecha([[150, 1880], [150, HZ + 40]], 0.1, max(0.6, d * 0.55), LIMA, 12, z=0.6),
                   OB("llama", 330, 1450, 260, z=0.5, keys=[{"t": 0, "x": 300}, {"t": d, "x": 360}]), polvo("#ffffff", 20, (0, 1000, 1080, 1700), 4)] + COCHE(d) + BAN(d),
             cam(1.0, 1.06, (540, 1200)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 3600, max(0.6, d * 0.55), " M", contar_prefijo="+", tam=130, color="#141414", capsula="#5dff8ae6", y=600)],
             sfx=[(0.1, "subida", -18)])


@v.plano(39, "hace unos cuarenta mil años aquí había un lago gigante: el salar es un lago azul con olas")
def _(d):
    return P(CIELO, [BG("bg_uyuni_lago"), polvo("#e8f6ff", 30, (0, 950, 1080, 1800), 5), brillo(860, 1540, 200, "#ffffff", 0.3, 0.3, pulso=[0.4, 0.5])] + BAN(d),
             cam(1.0, 1.08, (540, 1150), (600, 1200)), "corte",
             hud=[cap(0.1, d - 0.05, "HACE 40.000 AÑOS", "#141414", "#ffd23fe6", 100, y=600)],
             sfx=[(0.1, "ola", -16), (0.8, "ola", -20)], energia=0.4)


@v.plano(49, "se secó y dejó una costra de sal blanca: el lago se evapora y aparece el salar blanco")
def _(d):
    t = max(0.6, d * 0.6)
    return P(SAL, [BG("bg_uyuni"), IMG("bg_uyuni_lago", ancho=1180, x=540, y=960, z=0.07, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0, "ease": "suave"}]),
                   brillo(860, 300, 400, "#fff4d0", 0.4, 0.4, pulso=[0.3, 0.5]), polvo("#ffffff", 40, (0, 900, 1080, 1700), 6)],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.03, d - 0.02, "SE SECÓ", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "rumor", -18), (t, "brillo", -18)])


@v.plano(53, "una costra de sal: de muy cerca, los polígonos de sal de seis lados")
def _(d):
    return P(SAL, [OB("costra_hex", 540, 1000, 2000, z=0.3, keys=[{"t": 0, "rot": 0, "escala": 1.0}, {"t": d, "rot": 6, "escala": 1.08}]),
                   hexagono(540, 1000, 300, 0.2, max(0.6, d * 0.6), CIAN, 8, 0.6), polvo("#ffffff", 30, (0, 400, 1080, 1700), 7)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "COSTRA DE SAL", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.2, "trazo", -18)])


@v.plano(58, "entre diciembre y abril llueve: una nube gris descarga sobre el salar y una hoja de calendario lo marca")
def _(d):
    return P(SAL, [BG("bg_uyuni")] + flip(["nube_lluvia_a", "nube_lluvia_b"], d, 8, base=lambda n: OB(n, 480, 900, 1000, z=0.5, keys=[{"t": 0, "x": 380}, {"t": d, "x": 540}]))
             + [OB("calendario_hoja", 840, 1350, 300, z=0.55, keys=aparece(0.2, 0.35) + late(0.7, 2, 0.08, 0.3)), polvo("#cfe8ff", 40, (100, 1000, 900, 1700), 8)] + BAN2(d),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "DIC → ABR", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.05, "agua", -14), (0.4, "agua", -18)])


@v.plano(63, "y una capa fina de agua lo cubre todo: el agua avanza sobre la sal y el suelo se vuelve espejo")
def _(d):
    t = max(0.6, d * 0.65)
    return P(ESPEJO, [BG("bg_uyuni"), IMG("bg_uyuni_espejo", ancho=1180, x=540, y=960, z=0.07, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1, "ease": "suave"}]),
                      flecha([[540, 1800], [540, 1100]], 0.1, t, CIAN, 10, z=0.6), polvo("#e8f6ff", 30, (0, 1000, 1080, 1800), 9)] + BAN2(d),
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.15, d - 0.05, "CAPA FINA", "#141414", "#2ff3ffe6", 120, y=600)], sfx=[(0.1, "agua", -14), (0.6, "agua", -20)])


@v.plano(72, "como está quieta, refleja el cielo: la viajera saluda y su reflejo también; flechas de la nube a su reflejo")
def _(d):
    return P(ESPEJO, [BG("bg_uyuni_espejo")] + refleja("viajera_2", 400, SE, 620, z=0.5, op=0.5)
             + [flecha([[820, 560], [820, 1220]], 0.2, 0.7, "#ffffffcc", 6, disc=[18, 12], z=0.6), brillo(820, 2 * HZ - 560, 160, CIAN, 0.35, 0.45, pulso=[0.3, 0.6])] + BAN2(d),
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "REFLEJA EL CIELO", "#141414", "#2ff3ffe6", 100, y=600)], sfx=[(0.2, "brillo", -18)])


@v.plano(78, "el espejo más grande del planeta: la cámara se aleja y el todoterreno con su reflejo parece flotar entre nubes")
def _(d):
    ks = [{"t": 0, "x": 300}, {"t": d, "x": 700}]
    return P(ESPEJO, [BG("bg_uyuni_espejo")] + refleja("todoterreno", 500, SE - 280, 260, z=0.5, keys=ks, op=0.55, pie=58) + [polvo("#ffffff", 20, (0, 900, 1080, 1800), 10)] + BAN2(d),
             cam(1.3, 1.0, (540, 1220)), "corte", hud=[cap(0.15, d - 0.05, "ESPEJO GIGANTE", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "whoosh", -16), (0.5, "ding", -18)])


@v.plano(84, "¿y por qué funciona tan bien?: la viajera de cerca sobre su reflejo, con una interrogación")
def _(d):
    return P(ESPEJO, [BG("bg_uyuni_espejo")] + refleja("viajera_0", 540, SE, 760, z=0.5, op=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}])
             + [brillo(540, SE + 200, 300, MAG, 0.2, 0.45, pulso=[0.3, 0.6])] + BAN2(d),
             cam(1.05, 1.12, (540, 1300)), "corte", hud=[cap(0.05, d - 0.05, "¿POR QUÉ?", "#141414", "#ff3df2e6", 130, y=600)], sfx=[(0.05, "pop", -16)])


@v.plano(90, "porque es casi perfectamente plano: un nivel de burbuja sobre la sal, la burbuja se para justo en el centro")
def _(d):
    return P(SAL, [BG("bg_uyuni"), OB("nivel", 540, 1300, 900, z=0.5, keys=aparece(0.0, 0.3)),
                   OB("burbuja", 540, 1294, 74, z=0.52, keys=[{"t": 0, "x": 470}, {"t": 0.3, "x": 470}, {"t": 0.6, "x": 575, "ease": "salida"}, {"t": 0.9, "x": 525, "ease": "suave"}, {"t": 1.2, "x": 540, "ease": "suave"}]),
                   brillo(540, 1300, 160, LIMA, 0.0, 0.55, keys=[{"t": 0, "intensidad": 0}, {"t": 1.2, "intensidad": 0}, {"t": 1.35, "intensidad": 0.5}]),
                   polvo("#ffffff", 20, (0, 1000, 1080, 1700), 11)] + BAN2(d),
             cam(1.0, 1.06, (540, 1250)), "corte", hud=[cap(0.15, d - 0.05, "PLANO", "#141414", "#5dff8ae6", 140, y=600)], sfx=[(0.1, "roce", -18), (1.2, "ding", -16)])


@v.plano(95, "la altura cambia menos de un metro: una viajera de 1,6 m al lado de una flecha que mide menos de su cintura")
def _(d):
    return P(SAL, [BG("bg_uyuni"), PZ("viajera_0", 360, SU, 700, z=0.5),
                   flecha([[700, SU], [700, SU - 350]], 0.15, 0.55, ROJO, 10, z=0.6), flecha([[700, SU - 350], [700, SU]], 0.15, 0.55, ROJO, 10, z=0.6),
                   flecha([[600, SU - 350], [800, SU - 350]], 0.5, 0.7, ROJO, 6, punta=False, z=0.6), flecha([[600, SU], [800, SU]], 0.5, 0.7, ROJO, 6, punta=False, z=0.6)] + BAN2(d),
             cam(1.0, 1.06, (540, 1250)), "corte", hud=[cap(0.15, d - 0.05, "MENOS DE 1 M", "#ffffff", "#c0392be6", 110, y=600)], sfx=[(0.15, "trazo", -18)])


@v.plano(102, "por eso los científicos lo usan para calibrar satélites: un satélite pasa sobre la Tierra y lanza un pulso hacia el salar")
def _(d):
    return P(ESP, [BG("bg_estratosfera"), OB("satelite_obs", 540, 720, 520, z=0.5, keys=[{"t": 0, "x": 300, "rot": -6}, {"t": d, "x": 760, "rot": 4}]),
                   flecha([[540, 800], [540, 1600]], 0.3, 0.7, CIAN, 10, disc=[26, 16], z=0.45)] + ondas(540, 1600, 0.7, d, 0.4, r1=220, color=CIAN, ey=0.3),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.08, d - 0.04, "SATÉLITES", "#141414", "#2ff3ffe6", 130, y=560)],
             sfx=[(0.1, "senal", -18), (0.7, "zap", -20)])


@v.plano(111, "y bajo la sal hay otro tesoro: el salar cortado, la cámara baja por la costra blanca")
def _(d):
    return P(SUB, [BG("bg_corte_salar"), brillo(540, 1400, 400, ORO, 0.0, 0.3, keys=[{"t": 0, "intensidad": 0}, {"t": d, "intensidad": 0.35}]), polvo("#e8f8ff", 30, (0, 900, 1080, 1800), 12)],
             cam(1.3, 1.05, (540, 820), (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "TESORO", "#141414", "#ffd23fe6", 140, y=560)], sfx=[(0.05, "whoosh", -14), (0.4, "brillo", -18)])


@v.plano(118, "una de las mayores reservas de litio del mundo: en la salmuera se encienden puntos verdes que brillan")
def _(d):
    return P(SUB, [BG("bg_corte_salar"), polvo("#5dff8a", 90, (0, 900, 1080, 1850), 13), brillo(540, 1350, 520, LIMA, 0.3, 0.3, pulso=[0.3, 0.5]),
                   brillo(300, 1200, 120, LIMA, 0.5, 0.35, pulso=[0.6, 0.4]), brillo(780, 1500, 140, LIMA, 0.5, 0.35, pulso=[0.6, 0.45])],
             cam(1.0, 1.06, (540, 1300)), "corte", hud=[cap(0.15, d - 0.05, "LITIO", "#141414", "#5dff8ae6", 150, y=600)], sfx=[(0.1, "brillo", -16), (0.5, "senal", -20)])


@v.plano(127, "el de las baterías de tu teléfono: el teléfono aparece y su batería se llena de verde")
def _(d):
    return P(ESP, [OB("telefono_movil", 380, 1100, 420, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": -6}, {"t": d, "rot": 2}]),
                   OB("bateria", 760, 1100, 280, z=0.5, keys=aparece(0.15, 0.35)),
                   brillo(760, 1100, 260, LIMA, 0.4, 0.4, pulso=[0.3, 0.6]), flecha([[530, 1100], [620, 1100]], 0.3, 0.6, LIMA, 9, z=0.6),
                   polvo("#5dff8a", 30, (0, 600, 1080, 1600), 14)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "BATERÍAS", "#141414", "#5dff8ae6", 130, y=600)], sfx=[(0.05, "pop", -16), (0.4, "senal", -18)])


@v.plano(134, "¿te atreverías a caminar sobre el cielo? (bucle): el todoterreno vuelve a cruzar el espejo con su reflejo y la viajera saluda")
def _(d):
    ks = [{"t": 0, "x": -150}, {"t": d, "x": 400, "ease": "suave"}]
    return P(ESPEJO, [BG("bg_uyuni_espejo")] + refleja("todoterreno", 400, SE - 40, 420, z=0.5, keys=ks, op=0.55, pie=58) + refleja("viajera_2", 870, SE + 40, 600, z=0.55, op=0.5)
             + [polvo("#e8f6ff", 40, (300, 1420, 1080, 1620), 15)],
             cam(1.0, 1.1, (560, SE - 100)), "corte", hud=[cap(0.2, d - 0.05, "¿TE ATREVES?", "#141414", "#ff3df2e6", 120, y=560)],
             sfx=[(0.1, "agua", -16)], energia=0.5)


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(3, "micro: la rueda salpica el agua, de cerca")(micro(ESPEJO, lambda d: [BG("bg_uyuni_espejo")] + refleja("todoterreno", 560, SE, 900, z=0.5, keys=[{"t": 0, "x": 640}, {"t": d, "x": 500}], op=0.55, pie=58)
                                                            + [polvo("#e8f6ff", 50, (100, 1400, 1080, 1650), 16)], None, sfx="agua", foco=(700, SE)))
v.plano(28, "micro: los cristales de sal brillan, de cerca")(micro(SAL, lambda d: [BG("bg_uyuni"), PZ("cristal_sal", 540, 1500, 700, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 3}]),
                                                                    brillo(540, 1250, 260, "#ffffff", 0.45, 0.55, pulso=[0.2, 0.6])], None, sfx="brillo", foco=(540, 1250)))
v.plano(47, "micro: una ola del lago antiguo")(micro(CIELO, lambda d: [BG("bg_uyuni_lago"), polvo("#e8f6ff", 30, (0, 1100, 1080, 1800), 18), brillo(860, 1540, 220, "#ffffff", 0.35, 0.3, pulso=[0.3, 0.5])], None, sfx="ola", foco=(540, 1500)))
v.plano(108, "micro: el pulso rebota en el salar")(micro(SAL, lambda d: [BG("bg_uyuni")] + ondas(540, 1400, 0.0, d, 0.25, r1=300, color=CIAN, ey=0.25), None, sfx="zap", foco=(540, 1400)))

golpes(v, n=9, deja=0.9, maximo=0.6)
partir(v, n=3)
v.construir("2026-12-10-banco-q-02-salar-de-uyuni", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1501, "db": -13},
            claves=["termina", "cielo", "sabe", "Salar", "Uyuni", "Bolivia", "sal", "mundo", "diez", "cuadrados", "seiscientos", "altura",
                    "cuarenta", "lago", "secó", "costra", "diciembre", "abril", "llueve", "fina", "agua", "quieta", "refleja", "espejo",
                    "planeta", "funciona", "plano", "metro", "científicos", "satélites", "tesoro", "litio", "baterías", "teléfono", "caminar"],
            ep_extra={"sfx_bajo_voz": True})
