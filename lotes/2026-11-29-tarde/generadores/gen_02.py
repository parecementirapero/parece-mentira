"""02 · El Everest parece pequeño aquí (Olympus Mons) — método denso, estilo del vídeo largo. Lote 2026-11-29-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1129t as C  # noqa: E402
from comun_1129t import *  # noqa: E402,F401,F403
import ilus_1129t  # noqa: E402

SVG = ilus_1129t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
MAR = ["#c89a72", "#5a2414"]
NOCHE = ["#0a0610", "#3a1c1c"]
S_M = SUELO["bg_marte"]
S_C = SUELO["bg_marte_cima"]
B = 1350  # pie del volcán: más cerca, ocupa la zona central
ROJO = "#ff3d3d"


def paisaje(alto=760, x=600, everest=True, crece=None, ev_x=170):
    els = [BG("bg_marte")]
    k = crece or []
    els.append(PZ("olympus", x, B, alto, z=0.4, pie=20, keys=k))
    if everest:
        els.append(PZ("everest", ev_x, B + 20, alto * 0.36, z=0.45, pie=10))
    return els


@v.plano(0, "gancho: el Olympus Mons sale del suelo y se alza enorme detrás del Everest, que se queda pequeño")
def _(d):
    els = paisaje()
    y1 = els[1]["y"]
    els[1]["keys"] = [{"t": 0, "y": y1 + 260}, {"t": min(0.9, d * 0.6), "y": y1, "ease": "salida"}]
    return P(MAR, els, cam(1.0, 1.06, (540, 1000)), vineta=0.35, sfx=[(0.0, "subida", -16), (min(0.9, d * 0.6), "impacto", -16)])


@v.plano(5, "este volcán de Marte es dos veces y media más alto: dos flechas de altura")
def _(d):
    top_o = B - 760 * (450 + 20) / 620
    top_e = B + 20 - 274 * 340 / 360
    return P(MAR, paisaje() + [flecha([[40, B + 10], [40, top_e]], 0.1, 0.5, "#7df9ff", 10, z=0.7),
                               flecha([[1020, B + 10], [1020, top_o]], 0.4, 1.0, "#ffd23f", 12, z=0.7)],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.6, d - 0.05, "× 2,5", "#141414", "#ffd23fe6", 140, y=520)], sfx=[(0.1, "tic", -20), (0.6, "pop", -18)])


@v.plano(16, "se llama Olympus Mons y es el más grande que se conoce: Marte gira y se señala el volcán")
def _(d):
    return P(ESP, [BG("bg_via_lactea"), OB("marte_globo", 540, 1000, 900, z=0.5, keys=[{"t": 0, "rot": -10}, {"t": d, "rot": 8, "ease": "suave"}]),
                   senala(420, 930, 0.3, d - 0.05, 90, "#ffd23f")],
             cam(1.0, 1.08, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "OLYMPUS MONS", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.3, "ding", -18)])


@v.plano(28, "unos veintidós kilómetros de alto: el volcán de cerca y la altura que sube")
def _(d):
    top_o = B - 900 * (450 + 20) / 620
    return P(MAR, paisaje(900, 560, everest=False) + [flecha([[1010, B + 10], [1010, top_o]], 0.1, max(0.4, d * 0.6), "#ffd23f", 12, z=0.7)],
             cam(1.0, 1.05, (540, 950)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 22, max(0.5, d * 0.6), " KM", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "subida", -20)])


@v.plano(33, "y es enorme a lo ancho: seiscientos kilómetros de lado a lado, flecha horizontal")
def _(d):
    return P(MAR, paisaje(380, 540, everest=False) + [flecha([[40, B + 50], [1040, B + 50]], 0.2, max(0.5, d * 0.7), "#7df9ff", 12, z=0.7)],
             cam(1.0, 1.03, (540, 1150)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 600, max(0.5, d * 0.7), " KM", miles=False, tam=130, color="#141414", capsula="#7df9ffe6", y=600)], sfx=[(0.2, "whoosh", -18)])


@v.plano(46, "por carretera, sin parar, tardarías seis horas en cruzarlo: un coche cruza la llanura")
def _(d):
    return P(MAR, paisaje(380, 540, everest=False) + [OB("coche_rojo", -150, B + 150, 300, z=0.6, keys=[{"t": 0, "x": -150}, {"t": d, "x": 1230, "ease": "lineal"}])],
             cam(1.0, 1.03, (540, 1200)), "corte",
             hud=[contador(0.2, d - 0.05, 0, 6, max(0.6, d * 0.7), " H", miles=False, tam=130, color="#141414", capsula="#ffffffe6", y=600)], sfx=[(0.1, "roce", -18)])


@v.plano(55, "su borde es un acantilado de varios kilómetros de caída: la cámara va al borde")
def _(d):
    return P(MAR, paisaje(760, 600, everest=False) + [senala(150, B - 120, 0.3, d - 0.05, 110, ROJO)],
             cam(1.3, 1.7, (300, B - 150), (180, B - 120)), "corte", hud=[cap(0.3, d - 0.05, "ACANTILADO", "#ffffff", "#c0392be6", 110, y=600)],
             sfx=[(0.3, "impacto", -18)])


@v.plano(65, "y arriba tiene seis cráteres metidos unos dentro de otros: la cima vista desde arriba")
def _(d):
    return P(MAR, [BG("bg_marte"), OB("caldera", 540, 1000, 980, z=0.5, keys=[{"t": 0, "rot": 0, "escala": 0.85}, {"t": d, "rot": 12, "escala": 1.0, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.2, d - 0.05, 1, 6, max(0.5, d * 0.6), " CRÁTERES", miles=False, tam=110, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.2, "tic", -20)])


@v.plano(75, "de hasta tres kilómetros de hondo: zoom al cráter con flecha hacia abajo")
def _(d):
    return P(MAR, [BG("bg_marte"), OB("caldera", 540, 1000, 980, z=0.5, keys=[{"t": 0, "rot": 12}]),
                   flecha([[600, 760], [600, 1040]], 0.15, 0.6, "#ffd23f", 14, z=0.7)],
             cam(1.2, 1.5, (560, 1000)), "corte", hud=[cap(0.0, d - 0.05, "3 KM DE HONDO", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.15, "whoosh", -18)])


@v.plano(81, "lo más raro: si estuvieras encima: astronauta en la cima, cielo oscuro")
def _(d):
    return P(NOCHE, [BG("bg_marte_cima"), PZ("astronauta", 540, S_C + 120, 900, keys=aparece(0.0))], cam(1.0, 1.06, (540, 1100)), "corte",
             hud=[cap(0.3, d - 0.05, "LO MÁS RARO", "#141414", "#ff9a5ae6", 100, y=600)], sfx=[(0.05, "pop", -18)])


@v.plano(87, "no lo notarías: el astronauta mira alrededor y no ve montaña")
def _(d):
    return P(NOCHE, [BG("bg_marte_cima"), PZ("astronauta_camara", 540, S_C + 120, 900, keys=[{"t": 0, "x": 520}, {"t": d, "x": 560, "ease": "suave"}])],
             cam(1.1, 1.2, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "¿MONTAÑA?", "#ffffff", "#141414e6", 120, y=600)], sfx=[(0.15, "pop", -18)])


@v.plano(90, "la pendiente es tan suave que la cima queda más allá del horizonte: línea que se curva")
def _(d):
    return P(NOCHE, [BG("bg_marte_cima"), PZ("astronauta", 260, S_C + 160, 420),
                     flecha([[300, S_C + 100], [700, S_C + 40], [1060, S_C - 10]], 0.2, max(0.5, d * 0.7), "#7df9ff", 10, disc=[20, 14], z=0.7)],
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "PENDIENTE: 5 %", "#141414", "#7df9ffe6", 100, y=600)], sfx=[(0.2, "tic", -20)])


@v.plano(103, "y parecería una llanura: el astronauta pequeño camina por el llano")
def _(d):
    return P(NOCHE, [BG("bg_marte_cima"), PZ("astronauta", 300, S_C + 200, 360, keys=[{"t": 0, "x": 300}, {"t": d, "x": 700, "ease": "lineal"}])],
             cam(1.0, 1.03, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "UNA LLANURA", "#ffffff", "#141414e6", 110, y=600)], sfx=[(0.1, "roce", -20)])


@v.plano(107, "¿por qué creció tanto?: el volcán entero con el Everest")
def _(d):
    return P(MAR, paisaje(), cam(1.05, 1.0, (540, 1000)), "corte", hud=[cap(0.05, d - 0.05, "¿POR QUÉ TANTO?", "#141414", "#ffd23fe6", 100, y=600)],
             sfx=[(0.05, "impacto", -18)])


@v.plano(111, "en la Tierra el suelo se mueve y los volcanes se apagan al desplazarse: corte de la Tierra, placa que se mueve")
def _(d):
    return P(OSC, [BG("bg_via_lactea"), OB("corte_tierra", 540, 1050, 1000, z=0.5, keys=aparece(0.0)),
                   flecha([[120, 1020], [960, 1020]], 0.3, max(0.6, d * 0.6), "#7df9ff", 12, z=0.7)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "SE MUEVE", "#141414", "#7df9ffe6", 120, y=600)], sfx=[(0.3, "roce", -18)])


@v.plano(125, "en Marte no: la lava salió durante millones de años por el mismo sitio: corte de Marte con la lava que late")
def _(d):
    return P(OSC, [BG("bg_via_lactea"), OB("corte_marte", 540, 1050, 1000, z=0.5, keys=aparece(0.0)),
                   brillo(540, 1250, 260, "#ff7a2a", 0.6, 0.55, keys=late(0.2, 4, 0.12, 0.5)),
                   flecha([[540, 1450], [540, 850]], 0.3, max(0.6, d * 0.5), "#ffd23f", 12, z=0.7)],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "MISMO SITIO", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.3, "subida", -18)])


@v.plano(139, "y se fue apilando: el volcán crece")
def _(d):
    k = [{"t": 0, "escala": 0.55}, {"t": d, "escala": 1.0, "ease": "salida"}]
    return P(MAR, paisaje(760, 600, everest=False, crece=k), cam(1.0, 1.04, (540, 1000)), "corte",
             hud=[cap(0.0, d - 0.05, "CAPAS", "#141414", "#ff9a5ae6", 130, y=600)], sfx=[(0.1, "subida", -18)])


@v.plano(143, "¿te atreverías a subir? (bucle): vuelve el volcán enorme con el Everest")
def _(d):
    return P(MAR, paisaje(), cam(1.0, 1.06, (540, 1000)), "corte", sfx=[(0.05, "whoosh", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000)):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=600)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(13, "micro: el Everest diminuto")(micro(MAR, lambda d: paisaje(), "EVEREST", "#ffffff", "#2a5ae8e6", foco=(170, B - 80)))
v.plano(40, "micro: 600 km")(micro(MAR, lambda d: paisaje(380, 540, everest=False), "600 KM", foco=(540, B - 60)))
v.plano(51, "micro: el coche de cerca")(micro(MAR, lambda d: [BG("bg_marte"), OB("coche_rojo", 540, 1250, 700)], sfx="roce", foco=(540, 1200)))
v.plano(97, "micro: el horizonte")(micro(NOCHE, lambda d: [BG("bg_marte_cima")], "¿Y LA CIMA?", "#ffffff", "#141414e6", foco=(540, S_C)))
v.plano(132, "micro: millones de años")(micro(OSC, lambda d: [BG("bg_via_lactea"), OB("corte_marte", 540, 1050, 1000)], "MILLONES DE AÑOS", "#141414", "#ffd23fe6", "tic", foco=(540, 1300)))

v.plano(11, "micro: x2,5")(micro(MAR, lambda d: paisaje(1000, 600, everest=False), foco=(540, 900)))
v.plano(38, "micro: ancho")(micro(MAR, lambda d: paisaje(380, 540, everest=False) + [flecha([[40, B + 50], [1040, B + 50]], 0.0, 0.2, "#7df9ff", 12, z=0.7)], sfx="whoosh", foco=(540, B)))
v.plano(53, "micro: el reloj del coche corre")(micro(MAR, lambda d: [BG("bg_marte"), OB("coche_rojo", 540, 1250, 900)], sfx="roce", foco=(700, 1200)))
v.plano(80, "micro: tres kilómetros")(micro(MAR, lambda d: [BG("bg_marte"), OB("caldera", 540, 1000, 1500, keys=[{"t": 0, "rot": 15}])], "3 KM", sfx="impacto", foco=(560, 1000)))
v.plano(122, "micro: volcán que se apaga")(micro(OSC, lambda d: [BG("bg_via_lactea"), OB("corte_tierra", 540, 1050, 1300)], "SE APAGAN", "#ffffff", "#141414e6", foco=(300, 900)))

v.construir("2026-11-29-tarde-02-olympus-mons", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1292, "db": -13},
            claves=["Everest", "pequeño", "Marte", "veces", "Olympus", "Mons", "veintidós", "kilómetros", "seiscientos", "seis", "horas",
                    "acantilado", "cráteres", "tres", "hondo", "raro", "horizonte", "llanura", "Tierra", "lava", "mismo", "apilando"],
            ep_extra={"sfx_bajo_voz": True})
