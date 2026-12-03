"""03 · Napoleón no era bajito — método denso, estilo del vídeo largo. Lote 2026-12-02-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1202t as C  # noqa: E402
from comun_1202t import *  # noqa: E402,F401,F403
import ilus_1202t  # noqa: E402

SVG = ilus_1202t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
EST = ["#2a1e14", "#0a0604"]
CAMPO = ["#3a2a1a", "#0e0804"]
NEGRO = ["#141428", "#06060e"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SE = SUELO["bg_estudio_1800"]
SA = SUELO["bg_amanecer"]
SG = SUELO["bg_galeria"]
NAP_ALTO = 900          # altura en pantalla del lienzo de una persona de 1,68 m
TOPE = lambda alto: alto * (116 / 940)   # la cabeza empieza ≈ a 116/940 del lienzo


def barra(x, y, ancho, color=ROJO, keys=None, z=0.7):
    return {"tipo": "forma", "forma": "rect", "ancho": ancho, "alto": 14, "relleno": color, "op_relleno": 1, "grosor": 0, "borde": color, "x": x, "y": y, "z": z, "keys": keys or []}


def medida(xp, suelo, alto, t0, d, xc=860):
    """Tallímetro a la derecha y una barra roja que baja hasta la cabeza de la persona."""
    cabeza = suelo - alto + TOPE(alto) + 10
    return [OB("cinta_altura", xc, suelo - 700, 160, z=0.45),
            barra((xp + xc) / 2, cabeza, abs(xc - xp) + 200, ROJO,
                  keys=[{"t": 0, "y": cabeza}] if t0 < 0 else [{"t": 0, "y": cabeza - 420}, {"t": t0, "y": cabeza - 420}, {"t": t0 + 0.5, "y": cabeza, "ease": "golpe"}])]


@v.plano(0, "gancho: Napoleón de cuerpo entero y una barra roja de medir que cae sobre su cabeza junto al tallímetro")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), PZ("nap_pie", 420, SE + 20, NAP_ALTO * 1.15, z=0.5, keys=[{"t": 0, "escala": 1.04}, {"t": d, "escala": 1.0}])]
             + medida(420, SE + 20, NAP_ALTO * 1.15, 0.0, d), cam(1.0, 1.05, (540, 1050)), vineta=0.4, sfx=[(0.0, "whoosh", -18), (0.45, "golpe", -14)])


@v.plano(4, "al morir, en Santa Elena: la isla al atardecer con su casa arriba")
def _(d):
    return P(["#2a3050", "#0a1424"], [BG("bg_santa_elena"), polvo("#ffd8a0", 20, (0, 700, 1080, 1100), 4)], cam(1.0, 1.08, (420, 900)), "corte",
             hud=[cap(0.08, d - 0.05, "SANTA ELENA", "#141414", "#ffffffe6", 110, y=560)], sfx=[(0.1, "ola", -16)])


@v.plano(9, "lo midieron: la barra baja sobre Napoleón de frente")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), PZ("nap_pie", 420, SE + 20, NAP_ALTO, z=0.5)] + medida(420, SE + 20, NAP_ALTO, 0.05, d), cam(1.0, 1.04, (540, 1000)), "corte",
             sfx=[(0.4, "golpe", -16)])


@v.plano(11, "cinco pies y dos pulgadas: la cifra antigua en grande sobre el tallímetro")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), PZ("nap_pie", 420, SE + 20, NAP_ALTO, z=0.5)] + medida(420, SE + 20, NAP_ALTO, -1, d), cam(1.08, 1.12, (600, 900)), "corte",
             hud=[cap(0.1, d - 0.05, "5 PIES 2 PULGADAS", "#141414", "#ffd23fe6", 84, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(16, "pero eran pies y pulgadas franceses: aparece la regla francesa")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), OB("regla_fr", 540, 1050, 900, z=0.55, keys=[{"t": 0, "x": -200}, {"t": 0.4, "x": 540, "ease": "salida"}])],
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "FRANCESES", "#ffffff", "#1e3a8ae6", 110, y=560)], sfx=[(0.05, "whoosh", -18)])


@v.plano(22, "más largos que los ingleses: la regla francesa sobre la inglesa, con lo que sobra marcado")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), OB("regla_fr", 540, 950, 900, z=0.55), OB("regla_en", 515, 1200, 850, z=0.55, keys=[{"t": 0, "x": 1300}, {"t": 0.4, "x": 515, "ease": "salida"}]),
                   brillo(960, 1100, 120, LIMA, 0.5, 0.5)],
             cam(1.0, 1.04, (540, 1080)), "corte",
             hud=[rotulo(0.3, d - 0.05, "FR", tam=80, color="#ffffff", capsula="#1e3a8ae6", x=170, y=820), rotulo(0.5, d - 0.05, "EN", tam=80, color="#141414", capsula="#ffffffe6", x=170, y=1330),
                  cap(0.6, d - 0.05, "MÁS LARGOS", "#141414", "#5dff8ae6", 100, y=560)], sfx=[(0.1, "whoosh", -18), (0.6, "pop", -18)])


@v.plano(27, "en metros, alrededor de un metro sesenta y ocho: Napoleón junto al tallímetro con la cifra")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), PZ("nap_pie", 420, SE + 20, NAP_ALTO, z=0.5)] + medida(420, SE + 20, NAP_ALTO, -1, d)
             + [senala(860, SE + 20 - NAP_ALTO + TOPE(NAP_ALTO) + 10, 0.6, d - 0.05, 90, ORO)], cam(1.0, 1.05, (560, 1000)), "corte",
             hud=[cap(0.5, d - 0.05, "≈ 1,68 M", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.5, "ding", -16)])


@v.plano(36, "¿y un francés de su época?: un francés de la época entra andando")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), PZ("frances_0", 540, SE + 20, NAP_ALTO * 0.98, z=0.5, keys=[{"t": 0, "x": 1200}, {"t": min(0.7, d * 0.5), "x": 540, "ease": "salida"}])],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "¿Y LOS DEMÁS?", "#141414", "#ffffffe6", 100, y=560)], sfx=[(0.05, "roce", -18)])


@v.plano(42, "de media, un metro sesenta y cuatro: tres franceses en fila con la barra a su altura")
def _(d):
    a = NAP_ALTO * 0.975
    cab = SE + 20 - a + TOPE(a) + 10
    return P(EST, [BG("bg_estudio_1800")] + [PZ(f"frances_{i}", 220 + i * 320, SE + 20, a, z=0.5 + i * 0.01, keys=aparece(0.1 * i)) for i in range(3)]
             + [barra(540, cab, 1100, CIAN, keys=[{"t": 0, "op": 0}, {"t": 0.4, "op": 1}])], cam(1.0, 1.03, (540, 1000)), "corte",
             hud=[cap(0.4, d - 0.05, "1,64 M", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.1, "pop", -18), (0.4, "tic", -18)])


@v.plano(49, "estaba en la media o algo por encima: Napoleón en la fila con los demás, señalado")
def _(d):
    a = NAP_ALTO * 0.975
    return P(EST, [BG("bg_estudio_1800"), PZ("frances_0", 150, SE + 20, a, z=0.5), PZ("nap_pie", 410, SE + 20, NAP_ALTO, z=0.52), PZ("frances_1", 670, SE + 20, a, z=0.5),
                   PZ("frances_2", 930, SE + 20, a * 0.98, z=0.5), senala(410, SE + 20 - NAP_ALTO + 160, 0.3, d - 0.05, 120, ORO)],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "EN LA MEDIA", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(0.3, "pop", -18)])


@v.plano(57, "entonces, ¿de dónde sale el mito?: la cara de Napoleón, seria, de cerca")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), OB("nap_cara_seria", 540, 1250, 1050, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.08, "ease": "suave"}])],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.5, d - 0.05, "¿EL MITO?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.5, "senal", -18)])


@v.plano(63, "primera pista: los ingleses: la caricatura entra deslizándose")
def _(d):
    return P(EST, [BG("bg_galeria"), OB("caricatura", 540, 1100, 760, z=0.5, keys=[{"t": 0, "y": 1900, "rot": 8}, {"t": 0.45, "y": 1100, "rot": -2, "ease": "salida"}])],
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "PISTA 1", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.05, "whoosh", -18)])


@v.plano(67, "las caricaturas de James Gillray lo dibujaban diminuto: la cámara se acerca al grabado")
def _(d):
    return P(EST, [BG("bg_galeria"), OB("caricatura", 540, 1100, 900, z=0.5)], cam(1.0, 1.2, (540, 1100)), "corte",
             hud=[cap(0.3, d - 0.05, "GILLRAY", "#141414", "#ffffffe6", 120, y=560)], sfx=[(0.2, "trazo", -18)])


@v.plano(75, "con rabietas de niño: el Napoleón dibujado patalea (el grabado tiembla de cerca)")
def _(d):
    return P(EST, [BG("bg_galeria"), OB("caricatura", 540, 1100, 1300, z=0.5, keys=tiembla(540, 1100, 0.0, d, 8, 0.07))], cam(1.2, 1.3, (540, 1000)), "corte",
             hud=[cap(0.2, d - 0.05, "RABIETAS", "#141414", "#ff3d3de6", 120, y=560)], sfx=[(0.1, "golpe", -18), (0.4, "golpe", -18)])


@v.plano(79, "y lo llamaban el pequeño Boney: la caricatura con el apodo")
def _(d):
    return P(EST, [BG("bg_galeria"), OB("caricatura", 540, 1150, 800, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d, "rot": 2}])], cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[cap(0.3, d - 0.05, "«PEQUEÑO BONEY»", "#141414", "#ffd23fe6", 96, y=560)], sfx=[(0.3, "pop", -18)])


@v.plano(85, "segunda pista: su apodo: Napoleón de cerca, con su bicornio")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), OB("nap_cara", 540, 1250, 1000, z=0.5, keys=[{"t": 0, "x": 600}, {"t": d, "x": 520, "ease": "suave"}])],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "PISTA 2", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.05, "whoosh", -18)])


@v.plano(89, "sus soldados le decían el pequeño cabo: tres soldados lo vitorean con el brazo en alto")
def _(d):
    sol_ = [PZ("soldado_vitorea", 160 + i * 380, SA + 40, 760, z=0.5 + i * 0.01, keys=flota(d, 10, 0, 0.6)) for i in range(3)]
    for i, s in enumerate(sol_):
        y0 = s["y"]
        s["keys"] = [{**k, "y": y0 + k["y"]} for k in s["keys"]]
    return P(CAMPO, [BG("bg_amanecer")] + sol_, cam(1.0, 1.04, (540, 1050)), "corte",
             hud=[cap(0.4, d - 0.05, "«EL PEQUEÑO CABO»", "#141414", "#ffffffe6", 90, y=560)], sfx=[(0.2, "rumor", -16)])


@v.plano(96, "pero era de cariño, tras sus victorias en Italia: Napoleón en el centro entre sus soldados al amanecer")
def _(d):
    return P(CAMPO, [BG("bg_amanecer"), PZ("soldado_vitorea", 180, SA + 40, 700, z=0.5), PZ("soldado_vitorea", 900, SA + 40, 700, z=0.5),
                     PZ("nap_pie", 540, SA + 60, 820, z=0.55, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}]), brillo(540, 900, 300, ORO, 0.4, 0.4)],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(0.2, d * 0.55, "DE CARIÑO", "#141414", "#5dff8ae6", 110, y=560), cap(d * 0.55 + 0.05, d - 0.05, "ITALIA", "#ffffff", "#2a8a3ae6", 110, y=560)],
             sfx=[(0.2, "ding", -18)])


@v.plano(105, "¿y la tercera?: cartel PISTA 3 sobre el estudio")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), OB("nap_cara_seria", 540, 1250, 900, z=0.5)], cam(1.15, 1.25, (540, 1050)), "corte",
             hud=[cap(0.05, d - 0.05, "PISTA 3", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.05, "pop", -16)])


@v.plano(108, "su escolta: un granadero de la Guardia entra en plano")
def _(d):
    return P(EST, [BG("bg_galeria"), PZ("granadero", 540, SG + 20, NAP_ALTO * 1.13, z=0.5, keys=[{"t": 0, "x": 1250}, {"t": min(0.6, d * 0.5), "x": 540, "ease": "salida"}])],
             cam(1.0, 1.04, (540, 950)), "corte", sfx=[(0.05, "roce", -16)])


@v.plano(110, "iba rodeado de la Guardia Imperial: Napoleón entre cuatro granaderos más altos")
def _(d):
    g = NAP_ALTO * 1.13
    return P(EST, [BG("bg_galeria")] + [PZ("granadero", x, SG + 20, g, z=0.5 + k * 0.01, keys=aparece(0.08 * k)) for k, x in enumerate((110, 320, 760, 970))]
             + [PZ("nap_pie", 540, SG + 20, NAP_ALTO, z=0.55)], cam(1.0, 1.04, (540, 950)), "corte",
             hud=[cap(0.3, d - 0.05, "GUARDIA IMPERIAL", "#ffffff", "#1e3a8ae6", 92, y=1560)], sfx=[(0.05, "tic", -18), (0.2, "tic", -18), (0.35, "tic", -18)])


@v.plano(116, "soldados escogidos por su gran estatura: un granadero junto al tallímetro, la barra muy arriba")
def _(d):
    g = NAP_ALTO * 1.13
    return P(EST, [BG("bg_estudio_1800"), PZ("granadero", 420, SE + 20, g, z=0.5)] + medida(420, SE + 20, g, 0.1, d), cam(1.0, 1.04, (540, 950)), "corte",
             hud=[cap(0.12, d - 0.05, "MUY ALTOS", "#141414", "#2ff3ffe6", 110, y=1560)], sfx=[(0.5, "golpe", -16)])


@v.plano(122, "a su lado, cualquiera parece bajito: la cámara se acerca a Napoleón, que queda por debajo de los gorros")
def _(d):
    g = NAP_ALTO * 1.13
    return P(EST, [BG("bg_galeria"), PZ("granadero", 290, SG + 20, g, z=0.5), PZ("granadero", 790, SG + 20, g, z=0.5), PZ("nap_pie", 540, SG + 20, NAP_ALTO, z=0.55),
                   flecha([[540, 420], [540, 560]], 0.2, 0.5, MAG, 12, z=0.7)],
             cam(1.0, 1.15, (540, 800)), "corte", hud=[cap(0.4, d - 0.05, "¿BAJITO?", "#141414", "#ff3df2e6", 110, y=1500)], sfx=[(0.2, "pop", -18)])


@v.plano(128, "y la confusión de pulgadas hizo el resto: la regla inglesa y la francesa se cruzan y se tachan")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), OB("regla_fr", 540, 950, 900, z=0.55, keys=[{"t": 0, "rot": -8}, {"t": d, "rot": 6}]),
                   OB("regla_en", 540, 1200, 850, z=0.56, keys=[{"t": 0, "rot": 8}, {"t": d, "rot": -6}])] + tacha(540, 1080, min(1.0, d * 0.5), 200),
             cam(1.0, 1.04, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "PULGADAS", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(min(1.0, d * 0.5), "zap", -16)])


@v.plano(136, "¿tú también creías que era bajito? (bucle): Napoleón y la barra que vuelve a bajar")
def _(d):
    return P(EST, [BG("bg_estudio_1800"), PZ("nap_pie", 420, SE + 20, NAP_ALTO * 1.15, z=0.5)] + medida(420, SE + 20, NAP_ALTO * 1.15, max(0.1, d - 0.6), d),
             cam(1.0, 1.05, (540, 1050)), "corte", sfx=[(0.1, "roce", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(33, "micro: sesenta y ocho")(micro(EST, lambda d: [BG("bg_estudio_1800"), OB("cinta_altura", 540, 1100, 260)], "1,68", foco=(540, 900)))
v.plano(74, "micro: diminuto")(micro(EST, lambda d: [BG("bg_galeria"), OB("caricatura", 540, 1300, 1500)], None, sfx="pop", foco=(540, 1150)))
v.plano(121, "micro: el gorro alto")(micro(EST, lambda d: [BG("bg_galeria"), PZ("granadero", 540, SG + 20, 1250, z=0.5)], None, sfx="tic", foco=(540, 820)))

golpes(v, n=10, deja=1.0, maximo=0.7)
partir(v)
v.construir("2026-12-02-tarde-03-napoleon-bajito", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1222, "db": -13},
            claves=["Napoleón", "bajito", "Santa", "Elena", "midieron", "cinco", "pies", "pulgadas", "franceses", "ingleses", "metro", "sesenta",
                    "ocho", "francés", "cuatro", "media", "mito", "Primera", "pista", "caricaturas", "Gillray", "diminuto", "Boney", "Segunda",
                    "apodo", "soldados", "cabo", "cariño", "Italia", "tercera", "escolta", "Guardia", "Imperial", "estatura", "confusión"],
            ep_extra={"sfx_bajo_voz": True})
