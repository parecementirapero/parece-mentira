"""03 · El primer selfie de la historia (Robert Cornelius, 1839) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-k.
EXPERIMENTO del lote: gancho de historia (empieza contando una escena: «Destapa la cámara y corre.»).
Cornelius es una figura genérica de 1839 (no se parece al daguerrotipo real: peinado, pose y ropa distintos).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209k as C  # noqa: E402
from comun_1209k import *  # noqa: E402,F401,F403
import ilus_1209k  # noqa: E402

SVG = ilus_1209k.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
DIA = ["#6aa8d8", "#7a6a52"]
CALLE = ["#7ab4e0", "#6a645a"]
SALA = ["#3a2c20", "#1a120a"]
OSCURO = ["#141428", "#06060e"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SP = C.SUELO["bg_patio_1839"]


_P = P


def P(fondo, els, *a, **k):
    """Plano con ambiente según el fondo: luz de sol y polvo en el aire (exterior) o motas doradas y foco (interior)."""
    bg = els[0].get("archivo", "") if els and isinstance(els[0], dict) else ""
    extra = []
    if "patio" in bg or "calle" in bg:
        extra = [brillo(900, 160, 260, "#fff6d8", 0.5, 0.12, pulso=[0.08, 2.0]), polvo("#fff4d8", 26, (0, 500, 1080, 1400), 11),
                 polvo("#ffffff", 10, (0, 200, 1080, 600), 12)]
    elif "estudio" in bg or "galeria" in bg:
        extra = [polvo("#ffe6a0", 30, (100, 400, 980, 1500), 13), brillo(540, 700, 520, "#fff2c8", 0.25, 0.1, pulso=[0.1, 1.6])]
    elif "cerebro" in bg:
        extra = [estrellas(40, 14)]
    return _P(fondo, list(els) + extra, *a, **k)


def lente(x, y, ancho):
    """Centro del objetivo de `camara_1839` dibujada en (x, y) con ese ancho."""
    s = ancho / 720
    return x - ancho / 2 + 305 * s, y - 900 * s / 2 + 405 * s


def camara(x, y, ancho, z=0.5, keys=None, tapa_vuela=None, tapa_vuelve=None):
    """Cámara de 1839 sin tapa + la tapa como pieza aparte: `tapa_vuela`=(t0, destino) la quita; `tapa_vuelve`=(t0, origen) la pone."""
    lx, ly = lente(x, y, ancho)
    s = ancho / 720
    els = [OB("camara_1839_abierta", x, y, ancho, z=z, keys=list(keys or []))]
    tw = 200 * s
    if tapa_vuela:
        t0, (dx, dy) = tapa_vuela
        els.append(OB("tapa_lente", lx, ly, tw, z=z + 0.02, keys=[{"t": 0, "x": lx, "y": ly, "rot": 0}, {"t": t0, "x": lx, "y": ly, "rot": 0},
                                                                   {"t": t0 + 0.5, "x": dx, "y": dy, "rot": 260, "escala": 1.3, "ease": "salida"}]))
    elif tapa_vuelve:
        t0, (ox, oy) = tapa_vuelve
        els.append(OB("tapa_lente", ox, oy, tw, z=z + 0.02, keys=[{"t": 0, "x": ox, "y": oy, "rot": -200, "escala": 1.3}, {"t": t0, "x": ox, "y": oy, "rot": -200, "escala": 1.3},
                                                                   {"t": t0 + 0.4, "x": lx, "y": ly, "rot": 0, "escala": 1.0, "ease": "entrada"}]))
    return els


def placa_brilla(x, y, ancho, z=0.5, keys=None):
    return [OB("placa_vacia", x, y, ancho, z=z, keys=list(keys or [])), brillo(x + ancho * 0.24, y, ancho * 0.35, "#ffffff", 0.5, z + 0.02, pulso=[0.15, 0.7])]


@v.plano(0, "gancho: la cámara de madera de 1839, enorme, y la tapa del objetivo que sale volando")
def _(d):
    t = 0.12
    return P(DIA, [BG("bg_patio_1839")] + camara(540, 1060, 940, keys=arranque(540, 1060, d, "abajo", 160, 20), tapa_vuela=(t, (920, 420)))
             + [brillo(*lente(540, 1060, 940), 160, "#fff6d8", 0.6, 0.52, keys=[{"t": 0, "op": 0}, {"t": t + 0.2, "op": 1}])],
             cam(1.08, 1.0, (540, 1000)), vineta=0.4, sfx=[(0.0, "whoosh", -14), (t, "pop", -12)])


@v.plano(5, "va a hacerse el primer selfie: un joven de 1839 corre desde la cámara hasta ponerse delante")
def _(d):
    return P(DIA, [BG("bg_patio_1839"), PZ("cornelius_corre", 300, SP, 720, z=0.5, keys=[{"t": 0, "x": 120}, {"t": d, "x": 640, "ease": "lineal"}] + late(0, int(d / 0.3) + 1, 0.03, 0.3)),
                   OB("camara_1839_abierta", 900, 1180, 420, z=0.6), polvo("#e8dcc8", 20, (0, SP - 80, 1080, SP + 20), 4)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "PRIMER SELFIE", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(11, "es octubre de mil ochocientos treinta y nueve: la calle de casas de ladrillo, la cifra corre")
def _(d):
    return P(CALLE, [BG("bg_calle_1839"), brillo(780, 220, 300, "#fff6d8", 0.5, 0.3, pulso=[0.1, 2])]
             + [OB("hoja_otono", 200 + i * 300, 500, 90, z=0.6, keys=[{"t": 0, "y": 400 + i * 60, "rot": 0}, {"t": d, "y": 1300, "x": 260 + i * 300, "rot": 200}]) for i in range(3)],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 1800, 1839, max(0.5, d * 0.5), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "tic", -18)])


@v.plano(19, "en Filadelfia: la calle de cerca, una farola y las casas")
def _(d):
    return P(CALLE, [BG("bg_calle_1839"), polvo("#fff4d8", 30, (0, 700, 1080, 1400), 6)],
             cam(1.15, 1.25, (420, 1000)), "corte", hud=[cap(0.1, d - 0.05, "FILADELFIA", "#ffffff", "#c8301ee6", 116, y=560)], sfx=[(0.1, "rumor", -22)])


@v.plano(21, "Robert Cornelius: su cara, con lazo negro y chaqueta de la época")
def _(d):
    return P(DIA, [BG("bg_patio_1839"), OB("cornelius_cara", 540, 1050, 1000, z=0.5, keys=arranque(540, 1050, d, "abajo", 160, 20))],
             cam(1.0, 1.05, (540, 900)), "corte", hud=[cap(0.15, d - 0.05, "CORNELIUS", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(26, "se ha fabricado su propia cámara con una caja: la caja de madera cae sobre la mesita")
def _(d):
    t = min(0.45, d * 0.35)
    return P(SALA, [BG("bg_estudio_1800"), OB("camara_1839_abierta", 540, 1050, 760, z=0.5, keys=cae(0.0, t, 500, 1050))],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "CÁMARA CASERA", "#141414", "#ffd23fe6", 106, y=560)], sfx=[(t, "golpe", -14)])


@v.plano(36, "y la lente de unos prismáticos de teatro: los prismáticos dorados giran y brillan")
def _(d):
    return P(SALA, [BG("bg_estudio_1800"), OB("prismaticos", 540, 1050, 760, z=0.5, keys=arranque(540, 1050, d, "derecha", 200, 30) + [{"t": 0, "rot": -10}, {"t": d, "rot": 6}]),
                    brillo(380, 900, 120, "#ffffff", 0.6, 0.55, pulso=[0.3, 0.5])],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "PRISMÁTICOS", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "brillo", -16)])


@v.plano(43, "hace apenas dos meses: dos hojas de calendario se arrancan y salen volando")
def _(d):
    els = [BG("bg_estudio_1800")]
    for i in range(2):
        ti = 0.1 + i * min(0.4, d / 4)
        els.append(OB("calendario_hoja", 540, 1050, 560, z=0.5 - i * 0.01, keys=[{"t": 0, "x": 540, "y": 1050, "rot": 0}, {"t": ti, "x": 540, "y": 1050, "rot": 0},
                                                                               {"t": ti + 0.45, "x": 1300, "y": 600, "rot": 50, "ease": "entrada"}]))
    els.append(OB("calendario_hoja", 540, 1050, 560, z=0.45))
    return P(SALA, els, cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "2 MESES ANTES", "#141414", "#ffd23fe6", 106, y=560)],
             sfx=[(0.1, "whoosh", -18), (0.5, "whoosh", -20)])


@v.plano(48, "en París presentaron el daguerrotipo: la cámara en un escenario con telones y un foco")
def _(d):
    return P(SALA, [BG("bg_estudio_1800"), OB("camara_1839", 540, 1100, 700, z=0.5, keys=aparece(0.05, 0.4)), brillo(540, 900, 400, "#fff2c8", 0.5, 0.45, pulso=[0.1, 1])],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(0.1, min(0.9, d * 0.4), "PARÍS", "#ffffff", "#c8301ee6", 120, y=560), amarillo(min(0.95, d * 0.42), d - 0.05, "DAGUERROTIPO", y=1300, tam=96)],
             sfx=[(0.1, "ding", -16)])


@v.plano(53, "la primera forma práctica de hacer fotos: la placa de plata reluce en su estuche")
def _(d):
    return P(SALA, [BG("bg_estudio_1800")] + placa_brilla(540, 1050, 960, keys=[{"t": 0, "escala": 0.9}, {"t": d, "escala": 1.0, "ease": "suave"}]),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "PRIMERAS FOTOS", "#141414", "#ffffffe6", 104, y=560)], sfx=[(0.1, "brillo", -16)])


@v.plano(60, "Cornelius se planta delante, en el patio: llega andando y se queda frente a la cámara")
def _(d):
    return P(DIA, [BG("bg_patio_1839"), PZ("cornelius_pie", 520, SP, 780, z=0.5, keys=[{"t": 0, "x": 300}, {"t": min(0.6, d * 0.4), "x": 520, "ease": "salida"}]),
                   OB("camara_1839_abierta", 920, 1250, 380, z=0.6, keys=[{"t": 0, "ex": -1}])],
             cam(1.0, 1.05, (600, 1050)), "corte", hud=[cap(0.15, d - 0.05, "EL PATIO", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "tic", -20)])


@v.plano(68, "de la tienda de lámparas de su familia: tres lámparas de aceite se encienden en fila")
def _(d):
    els = [BG("bg_estudio_1800")]
    for i, x in enumerate((240, 540, 840)):
        ti = 0.05 + i * 0.2
        els.append(PZ("quinque", x, 1420, 640, z=0.5, keys=aparece(ti, 0.35)))
        els.append(brillo(x, 1080, 200, "#ffd88a", 0.6, 0.52, keys=[{"t": 0, "op": 0}, {"t": ti + 0.2, "op": 1}], pulso=[0.1, 0.8]))
    return P(SALA, els, cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "LÁMPARAS", "#141414", "#ffd23fe6", 120, y=560)],
             sfx=[(0.1, "pop", -18), (0.3, "pop", -18), (0.5, "pop", -18)])


@v.plano(75, "y no se mueve: Cornelius quieto delante de la cámara; solo se mueve la sombra del sol")
def _(d):
    return P(DIA, [BG("bg_patio_1839"), PZ("cornelius_pie", 540, SP, 900, z=0.5),
                   {"tipo": "forma", "forma": "elipse", "ancho": 300, "alto": 40, "relleno": "#000000", "op_relleno": 0.25, "x": 620, "y": SP, "z": 0.45, "desenfoque": 6,
                    "keys": [{"t": 0, "x": 600, "ex": 1.0}, {"t": d, "x": 700, "ex": 1.4}]},
                   brillo(900, 160, 200, "#fff6d8", 0.6, 0.3, pulso=[0.1, 1.2])],
             cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "QUIETO", "#141414", "#ffffffe6", 130, y=560)], sfx=[(0.1, "tic", -20)], energia=0.4)


@v.plano(80, "durante varios minutos: un reloj de arena cae y la arena corre")
def _(d):
    return P(SALA, [BG("bg_estudio_1800")] + flip(["reloj_arena_a", "reloj_arena_b"], d, 3.0, base=lambda n: OB(n, 540, 1080, 520, z=0.5, keys=[{"t": 0, "rot": 180}, {"t": 0.35, "rot": 0, "ease": "salida"}])),
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "MINUTOS", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.1, "tictac", -20, {"dur": 1.2})])


@v.plano(83, "¿por qué tanto tiempo?: la cara de Cornelius, aguantando sin parpadear")
def _(d):
    return P(DIA, [BG("bg_patio_1839"), OB("cornelius_aguanta", 540, 1060, 1000, z=0.5, keys=tiembla(540, 1060, 0.1, d, 2, 0.08))],
             cam(1.05, 1.2, (540, 880)), "corte", hud=[cap(0.15, d - 0.05, "¿POR QUÉ?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "tic", -20)])


@v.plano(87, "porque la placa de plata necesitaba muchísima luz: la luz del sol baja en haces sobre la placa")
def _(d):
    els = [BG("bg_patio_1839")] + placa_brilla(540, 1150, 880)
    els += [flecha([[860 - k * 120, 200], [700 - k * 120, 1000]], 0.1 + k * 0.12, 0.5 + k * 0.12, "#fff2b0", 8, z=0.6) for k in range(4)]
    els.append(brillo(700, 1150, 500, "#fff6d8", 0.3, 0.55, keys=[{"t": 0, "op": 0.2}, {"t": d, "op": 1.0}]))
    return P(DIA, els, cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "PLACA DE PLATA", "#141414", "#ffffffe6", 104, y=560)], sfx=[(0.1, "brillo", -16)])


@v.plano(95, "luego vuelve a tapar la lente: la tapa vuela de vuelta al objetivo")
def _(d):
    t = min(0.3, d * 0.3)
    return P(DIA, [BG("bg_patio_1839")] + camara(540, 1060, 900, tapa_vuelve=(t, (900, 400))),
             cam(1.0, 1.06, (500, 1000)), "corte", hud=[cap(0.15, d - 0.05, "TAPADA", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(t + 0.4, "golpe", -14)])


@v.plano(101, "en la placa aparece él, mirando a la cámara: su retrato surge despacio en la plata")
def _(d):
    t = min(0.4, d * 0.2)
    return P(SALA, [BG("bg_estudio_1800"), OB("placa_vacia", 540, 1050, 980, z=0.5),
                    OB("placa_retrato", 540, 1050, 980, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + max(0.6, d * 0.5), "op": 1, "ease": "suave"}])],
             cam(1.0, 1.25, (760, 1050)), "corte", hud=[cap(0.15, d - 0.05, "APARECE ÉL", "#141414", "#ffffffe6", 112, y=560)], sfx=[(0.2, "brillo", -16)])


@v.plano(110, "es el retrato fotográfico más antiguo que se conserva: la placa en una vitrina de museo con su foco")
def _(d):
    return P(SALA, [BG("bg_galeria"), OB("placa_retrato", 540, 1000, 820, z=0.5, keys=[{"t": 0, "escala": 1.1}, {"t": d, "escala": 1.0, "ease": "suave"}]),
                    brillo(540, 800, 500, "#fff2c8", 0.4, 0.45)],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "EL MÁS ANTIGUO", "#141414", "#ffd23fe6", 104, y=560)], sfx=[(0.1, "ding", -16)])


@v.plano(119, "tiene ciento ochenta y siete años: una línea del tiempo de 1839 a hoy, con un móvil al final")
def _(d):
    t = max(0.6, d * 0.6)
    return P(OSCURO, [BG("bg_cerebro"), OB("placa_retrato", 230, 1150, 360, z=0.5),
                      flecha([[430, 1150], [700, 1150]], 0.1, t, ORO, 10, z=0.55),
                      OB("telefono_movil", 860, 1150, 220, z=0.5, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.1, "op": 1}] + aparece(t, 0.3))],
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 187, max(0.6, d * 0.55), " AÑOS", tam=120, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "trazo", -18), (t, "pop", -16)])


@v.plano(125, "por detrás escribió: la placa gira y por detrás hay un papel escrito a pluma")
def _(d):
    t = min(0.4, d * 0.3)
    return P(SALA, [BG("bg_estudio_1800"), OB("placa_retrato", 540, 1050, 900, z=0.5, keys=[{"t": 0, "ex": 1.0}, {"t": t, "ex": 0.02, "ease": "entrada"}, {"t": t + 0.01, "op": 0}]),
                    OB("pergamino", 540, 1050, 640, z=0.51, keys=[{"t": 0, "op": 0, "ex": 0.02}, {"t": t, "op": 0, "ex": 0.02}, {"t": t + 0.01, "op": 1}, {"t": t + 0.3, "ex": 1.0, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "POR DETRÁS", "#141414", "#ffd23fe6", 116, y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(128, "«la primera imagen de luz jamás tomada»: el papel de cerca y la frase en pantalla")
def _(d):
    return P(SALA, [BG("bg_estudio_1800"), OB("pergamino", 540, 1100, 760, z=0.5, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 2, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[rotulo(0.1, d - 0.05, "«LA PRIMERA IMAGEN", tam=74, color="#141414", capsula="#ffffffe6", x=540, y=540),
                  rotulo(0.3, d - 0.05, "DE LUZ JAMÁS TOMADA»", tam=74, color="#141414", capsula="#ffffffe6", x=540, y=650)],
             sfx=[(0.1, "trazo", -20)])


@v.plano(135, "¿tú cuánto tiempo aguantarías sin moverte? (bucle): la cámara enorme y la tapa que vuelve a saltar")
def _(d):
    t = max(0.5, d * 0.55)
    return P(DIA, [BG("bg_patio_1839")] + camara(540, 1060, 940, keys=[{"t": 0, "escala": 0.9}, {"t": d, "escala": 1.0, "ease": "suave"}], tapa_vuela=(t, (920, 420))),
             cam(1.0, 1.08, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "¿Y TÚ?", "#141414", "#ff3df2e6", 130, y=560)], sfx=[(t, "pop", -14)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1050), y=560):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 140, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(24, "micro: 30 años")(micro(DIA, lambda d: [BG("bg_patio_1839"), OB("cornelius_cara", 540, 1050, 1000, z=0.5)], "30 AÑOS", foco=(540, 880)))
v.plano(79, "micro: nada (la cara aguantando)")(micro(DIA, lambda d: [BG("bg_patio_1839"), OB("cornelius_aguanta", 540, 1060, 1000, z=0.5)], None, sfx="tic", foco=(540, 840)))
v.plano(92, "micro: muchísima luz")(micro(DIA, lambda d: [BG("bg_patio_1839")] + placa_brilla(540, 1150, 880) + [brillo(760, 1150, 600, "#ffffff", 0.9, 0.6)], "LUZ", sfx="brillo", foco=(700, 1100)))

golpes(v, n=8, deja=0.9, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-k-03-primer-selfie", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1293, "db": -13},
            claves=["Destapa", "corre", "selfie", "octubre", "treinta", "Filadelfia", "Robert", "Cornelius", "cámara", "caja", "prismáticos",
                    "meses", "París", "daguerrotipo", "fotos", "patio", "lámparas", "mueve", "minutos", "placa", "plata", "luz", "tapar",
                    "aparece", "retrato", "antiguo", "ochenta", "siete", "primera", "imagen", "moverte"],
            ep_extra={"sfx_bajo_voz": True})
