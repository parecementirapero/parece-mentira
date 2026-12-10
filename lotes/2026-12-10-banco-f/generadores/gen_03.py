"""03 · Pon la lengua arriba (el dolor de cabeza del helado) — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-f.
EXPERIMENTO del lote: gancho de orden («Pon la lengua arriba.»).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210f as C  # noqa: E402
from comun_1210f import *  # noqa: E402,F401,F403
import ilus_1210f  # noqa: E402

SVG = ilus_1210f.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
FRIO = ["#0a2a4a", "#04101e"]
CUERPO = ["#3a0a1a", "#14040a"]
CASA = ["#f0e0c8", "#a08060"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
HIELO = "#9ae0ffe6"
NIÑOS = ("hija", "hijo", "nino_foto", "nino2_foto", "hija", "hijo", "nino2_foto", "nino_foto", "hijo", "hija")

# cabeza en corte (900×960) centrada en (CX, CY) con ancho 900: punto de la pieza (px, py) → pantalla
CX, CY = 540, 1120


def pc(px, py, ancho=900):
    s = ancho / 900
    return CX + (px - 450) * s, CY + (py - 480) * s


def cabeza(d, arriba=None, ancho=900, keys=None, z=0.45):
    """La cabeza en corte. `arriba` = instante en que la lengua sube al paladar (alterna a → b)."""
    if arriba is None:
        return [OB("cabeza_corte_a", CX, CY, ancho, z=z, keys=list(keys or []))]
    return [OB("cabeza_corte_a", CX, CY, ancho, z=z, keys=list(keys or []) + [{"t": 0, "op": 1}, {"t": arriba, "op": 1}, {"t": arriba + 0.12, "op": 0}]),
            OB("cabeza_corte_b", CX, CY, ancho, z=z + 0.01, keys=list(keys or []) + [{"t": 0, "op": 0}, {"t": arriba, "op": 0}, {"t": arriba + 0.12, "op": 1}])]


def nervio(t0, t1, color=ORO, g=12):
    """El nervio trigémino: del paladar sube hacia atrás y se abre hacia la frente."""
    pts = [pc(560, 575), pc(470, 520), pc(430, 450), pc(500, 340), pc(600, 260), pc(660, 210)]
    return flecha([list(p) for p in pts], t0, t1, color, g, z=0.7)


def vaso(d, ey0, ey1, t, z=0.5, frio=False):
    els = [OB("vaso_sangre", 540, 1080, 1060, z=z, keys=[{"t": 0, "ey": ey0}, {"t": t, "ey": ey1, "ease": "elastico" if ey1 > ey0 else "suave"}])]
    if frio:
        els.append(brillo(540, 1080, 520, "#9ae0ff", 0.5, z + 0.1, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}]))
    return els


def ninos(n_on, t0, color=ROJO):
    return gente(10, n_on, t0, y=1150, ancho=185, color=color, piezas=NIÑOS)


@v.plano(0, "gancho: un helado enorme cae de golpe y estalla un cristal de escarcha detrás")
def _(d):
    t = min(0.45, d * 0.3)
    return P(FRIO, [BG("bg_cocina"), {**OB("escarcha", 540, 1050, 980, z=0.3), "keys": [{"t": 0, "escala": 0.3, "op": 0.9}, {"t": t, "escala": 1.0, "op": 1, "ease": "salida"}, {"t": d, "rot": 25}]},
                    OB("helado", 540, 1080, 460, z=0.55, keys=arranque(540, 1080, d, "arriba", 320, 30) + [{"t": 0.4, "rot": -4}, {"t": d, "rot": 5}]),
                    polvo("#e8fbff", 40, (100, 500, 980, 1600), 3)],
             cam(1.12, 1.0, (540, 1080)), vineta=0.4, sfx=[(0.0, "whoosh", -14), (t, "golpe", -12), (t, "brillo", -16)])


@v.plano(4, "así se quita el dolor del helado: la chica con el helado aprieta los ojos")
def _(d):
    return P(CASA, [BG("bg_cocina"), OB("chica_dolor", 540, 1150, 900, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                    OB("helado", 820, 1350, 220, z=0.55, keys=[{"t": 0, "rot": 10}, {"t": d, "rot": 16}]),
                    {**OB("escarcha", 540, 860, 260, z=0.56), "keys": [{"t": 0, "op": 0}, {"t": 0.3, "op": 0.9}], "anim": {"pulso": [0.12, 0.35]}}],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.1, d - 0.05, "DOLOR DE HELADO", "#141414", HIELO, 96, y=560)], sfx=[(0.3, "zap", -16)])


@v.plano(11, "¿por qué duele?: la cara de cerca, rayos de dolor en la frente")
def _(d):
    return P(CASA, [BG("bg_cocina"), OB("chica_dolor", 540, 1200, 1300, z=0.5, keys=vibra(0.1, d, 540, 4, 0.05)),
                    flecha([[300, 1000], [350, 950], [320, 900], [380, 840]], 0.1, 0.4, ROJO, 10, z=0.6),
                    flecha([[780, 1000], [730, 950], [760, 900], [700, 840]], 0.2, 0.5, ROJO, 10, z=0.6)],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.05, d - 0.05, "¿POR QUÉ?", "#141414", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "zap", -16)])


@v.plano(14, "cuando algo muy frío te toca el paladar: la cabeza en corte; el helado entra en la boca y el paladar se hiela")
def _(d):
    t = min(0.8, d * 0.4)
    px, py = pc(600, 590)
    mx, my = pc(790, 660)
    return P(CUERPO, [BG("bg_cuerpo")] + cabeza(d)
             + [OB("helado", mx, my, 160, z=0.6, keys=[{"t": 0, "x": mx + 300, "rot": -70}, {"t": t, "x": mx + 40, "ease": "salida"}]),
                {**OB("escarcha", px, py, 240, z=0.62), "keys": [{"t": 0, "op": 0, "escala": 0.2}, {"t": t, "op": 0}, {"t": t + 0.3, "op": 1, "escala": 1.0, "ease": "salida"}]},
                senala(px, py, t, d - 0.05, 110, CIAN)],
             cam(1.0, 1.05, (620, 1150)), "corte", hud=[cap(0.3, d - 0.05, "PALADAR", "#141414", HIELO, 120, y=560)], sfx=[(t, "brillo", -15)])


@v.plano(22, "los vasos sanguíneos de ahí se cierran: un vaso con su sangre se estrecha y se enfría")
def _(d):
    return P(CUERPO, [BG("bg_sangre")] + vaso(d, 1.0, 0.35, min(0.9, d * 0.5), frio=True)
             + [flecha([[540, 760], [540, 960]], 0.2, 0.6, CIAN, 12, z=0.7), flecha([[540, 1400], [540, 1200]], 0.2, 0.6, CIAN, 12, z=0.7)],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "SE CIERRAN", "#141414", HIELO, 120, y=560)], sfx=[(0.2, "zap", -18)])


@v.plano(29, "para guardar el calor: dentro de la cabeza brilla un calor naranja que no se escapa")
def _(d):
    bx, by = pc(440, 300)
    return P(CUERPO, [BG("bg_cuerpo")] + cabeza(d, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}])
             + [brillo(bx, by, 380, "#ff9a3a", 0.55, 0.6, keys=[{"t": 0, "op": 0}, {"t": 0.4, "op": 1}], pulso=[0.1, 0.6])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "GUARDA EL CALOR", "#141414", "#ffb03ae6", 96, y=560)], sfx=[(0.2, "brillo", -18)])


@v.plano(33, "¿y al templarse?: un termómetro sube despacio")
def _(d):
    return P(CUERPO, [BG("bg_cuerpo"), OB("termometro", 540, 1150, 220, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": 0}, {"t": d, "rot": 4}]),
                      brillo(540, 1400, 160, "#ff7a3a", 0.6, 0.55, keys=[{"t": 0, "op": 0.2}, {"t": d, "op": 1}])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "¿Y AL TEMPLARSE?", "#141414", "#ff3df2e6", 92, y=560)], sfx=[(0.1, "subida", -20)])


@v.plano(36, "se abren de golpe: el vaso se ensancha de un golpe y salta una onda")
def _(d):
    return P(CUERPO, [BG("bg_sangre")] + vaso(d, 0.35, 1.25, 0.25) + [onda(540, 1080, 0.2, 520, ROJO, 0.8, z=0.7, ey=0.5)],
             cam(1.1, 1.0, (540, 1080), temblor=4), "corte", hud=[cap(0.1, d - 0.05, "¡DE GOLPE!", "#ffffff", "#ff3d3de6", 120, y=560)],
             sfx=[(0.2, "golpe", -12)], energia=0.85)


@v.plano(40, "ese cambio lo capta el nervio trigémino: una línea amarilla sale del paladar y sube por la cabeza")
def _(d):
    return P(CUERPO, [BG("bg_cuerpo")] + cabeza(d) + [nervio(0.1, max(0.8, d * 0.6))],
             cam(1.0, 1.05, (560, 1050)), "corte", hud=[cap(0.2, d - 0.05, "NERVIO TRIGÉMINO", "#141414", "#ffd23fe6", 90, y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(47, "que también llega a la frente: la línea acaba en la frente, que se enciende")
def _(d):
    fx_, fy = pc(660, 210)
    return P(CUERPO, [BG("bg_cuerpo")] + cabeza(d) + [nervio(0.0, 0.05), brillo(fx_, fy, 160, ROJO, 0.7, 0.72, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 1}], pulso=[0.15, 0.4]),
                                                        senala(fx_, fy, 0.25, d - 0.05, 110, ROJO)],
             cam(1.15, 1.25, (640, 900)), "corte", hud=[cap(0.2, d - 0.05, "FRENTE", "#ffffff", "#ff3d3de6", 130, y=560)], sfx=[(0.25, "zap", -16)])


@v.plano(53, "¿y qué hace el cerebro?: el cerebro gira despacio en la oscuridad")
def _(d):
    return P(NEGRO, [BG("bg_cerebro"), OB("cerebro", 540, 1100, 760, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": -4}, {"t": d, "rot": 4}]),
                     brillo(540, 1100, 400, MAG, 0.3, 0.4, pulso=[0.1, 0.8])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿Y EL CEREBRO?", "#141414", "#ff3df2e6", 104, y=560)], sfx=[(0.1, "senal", -18)])


@v.plano(58, "cree que el dolor está ahí: la frente de la chica late en rojo")
def _(d):
    return P(CASA, [BG("bg_cocina"), OB("chica_dolor", 540, 1150, 1000, z=0.5),
                    brillo(540, 960, 200, ROJO, 0.7, 0.6, keys=[{"t": 0, "op": 0}, {"t": 0.2, "op": 1}], pulso=[0.2, 0.35]), senala(540, 960, 0.2, d - 0.05, 150, ROJO)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "AQUÍ DUELE", "#ffffff", "#ff3d3de6", 110, y=520)], sfx=[(0.2, "zap", -16)])


@v.plano(64, "y no en la boca: la boca se marca y se tacha")
def _(d):
    return P(CASA, [BG("bg_cocina"), OB("chica_dolor", 540, 1000, 1500, z=0.5)] + tacha(540, 975, 0.15, 110),
             cam(1.0, 1.04, (540, 1100)), "corte", sfx=[(0.15, "golpe", -16)])


@v.plano(69, "el cerebro no se congela: el cerebro se cubre de escarcha y se tacha")
def _(d):
    return P(FRIO, [BG("bg_cerebro"), OB("cerebro", 540, 1100, 760, z=0.5), {**OB("escarcha", 540, 1100, 700, z=0.55), "keys": [{"t": 0, "op": 0}, {"t": 0.3, "op": 0.7}]}]
             + tacha(540, 1100, min(0.7, d * 0.5), 200),
             cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "NO SE CONGELA", "#141414", HIELO, 104, y=560)], sfx=[(min(0.7, d * 0.5), "golpe", -16)])


@v.plano(74, "se confunde: el cerebro se tambalea con interrogaciones")
def _(d):
    return P(NEGRO, [BG("bg_cerebro"), OB("cerebro", 540, 1100, 760, z=0.5, keys=[{"t": 0, "rot": -8}, {"t": d * 0.5, "rot": 8, "ease": "suave"}, {"t": d, "rot": -6, "ease": "suave"}])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.05, d - 0.05, "SE CONFUNDE", "#141414", "#ff3df2e6", 110, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(76, "dura de unos segundos a dos minutos: el cronómetro corre")
def _(d):
    return P(NEGRO, [BG("bg_seccion_cabeza")] + cronometro(0, 360, 0.1, d),
             cam(1.0, 1.04, (540, 1060)), "corte",
             hud=[cap(0.1, d - 0.05, "HASTA 2 MIN", "#141414", "#ffd23fe6", 92, y=560)], sfx=[(0.1, "tictac", -20, {"dur": 1.2})])


@v.plano(83, "en 2002, en Canadá: una ventana de invierno nevado; el año corre")
def _(d):
    return P(["#3a2a1a", "#1a120c"], [BG("bg_ventana_invierno"), polvo("#ffffff", 40, (300, 700, 800, 1200), 5, "nieve")],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.05, d - 0.05, 1990, 2002, max(0.5, d * 0.4), "", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=560),
                  cap(min(0.8, d * 0.45), d - 0.05, "CANADÁ", "#ffffff", "#c0392be6", 80, y=720)],
             sfx=[(0.1, "tic", -18)])


@v.plano(89, "145 estudiantes comieron helado: diez chicos en dos filas, todos con su helado")
def _(d):
    els = [BG("bg_salon")] + ninos(10, 0.1, CIAN)
    return P(CASA, els, cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 145, max(0.6, d * 0.5), " ESTUDIANTES", tam=96, color="#141414", capsula="#2ff3ffe6", y=560)],
             sfx=[(0.2, "pop", -18)])


@v.plano(96, "de los que lo terminaron en menos de cinco segundos: el helado desaparece a toda prisa mientras corre el cronómetro")
def _(d):
    return P(FRIO, [BG("bg_cocina")] + cronometro(0, 150, 0.05, max(0.6, d * 0.7))
             + [OB("helado", 860, 1360, 240, z=0.7, keys=[{"t": 0, "escala": 1.0}, {"t": max(0.6, d * 0.7), "escala": 0.05, "op": 0.2, "ease": "entrada"}])],
             cam(1.0, 1.05, (600, 1100)), "corte", hud=[cap(0.1, d - 0.05, "MENOS DE 5 S", "#141414", "#ffd23fe6", 104, y=560)], sfx=[(0.1, "tictac", -18, {"dur": 0.8})])


@v.plano(106, "a casi tres de cada diez les dolió: de los diez chicos, tres se encienden en rojo")
def _(d):
    return P(CASA, [BG("bg_salon")] + ninos(3, 0.15, ROJO), cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[cap(0.02, d - 0.03, "3 DE CADA 10", "#ffffff", "#ff3d3de6", 104, y=560)], sfx=[(0.2, "zap", -18), (0.3, "zap", -18)])


@v.plano(114, "despacio, a la mitad: dos barras, la de despacio se queda a la mitad que la de deprisa")
def _(d):
    t = max(0.6, d * 0.5)
    b1 = {"tipo": "barra", "ancho": 180, "alto": 620, "progreso": 0, "color": "#ff3d3d", "fondo": "#ffffff30", "vertical": True, "x": 360, "y": 1200, "z": 0.6,
          "keys": [{"t": 0, "progreso": 0}, {"t": t, "progreso": 0.9, "ease": "salida"}]}
    b2 = {**b1, "color": "#5dff8a", "x": 720, "keys": [{"t": 0, "progreso": 0}, {"t": t, "progreso": 0.45, "ease": "salida"}]}
    return P(CASA, [BG("bg_salon"), b1, b2, OB("helado", 360, 1620, 120, z=0.6), OB("helado", 720, 1620, 120, z=0.6, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 8}])],
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[cap(0.1, d - 0.05, "DESPACIO: LA MITAD", "#141414", "#5dff8ae6", 88, y=560)], sfx=[(0.2, "subida", -20)])


@v.plano(118, "así que la próxima vez, lengua contra el paladar: en la cabeza en corte la lengua sube y el paladar se calienta")
def _(d):
    t = min(0.9, d * 0.4)
    px, py = pc(600, 595)
    return P(CUERPO, [BG("bg_cuerpo")] + cabeza(d, arriba=t)
             + [brillo(px, py, 200, "#ffa04a", 0.6, 0.62, keys=[{"t": 0, "op": 0}, {"t": t + 0.1, "op": 0}, {"t": t + 0.5, "op": 1}]),
                flecha([list(pc(560, 760)), list(pc(560, 640))], t - 0.3, t, LIMA, 12, z=0.7)],
             cam(1.0, 1.06, (600, 1150)), "corte", hud=[cap(0.15, d - 0.05, "LENGUA ARRIBA", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(t, "pop", -16), (t + 0.3, "brillo", -18)])


@v.plano(127, "o un trago de agua tibia: un vaso de agua llega con vapor suave")
def _(d):
    s = C.SUELO["bg_cocina"]
    return P(CASA, [BG("bg_cocina"), PZ("vaso", 540, s, 560, z=0.5, keys=[{"t": 0, "x": 900}, {"t": 0.4, "x": 540, "ease": "salida"}]),
                    brillo(540, s - 300, 220, "#ffb060", 0.4, 0.55, pulso=[0.1, 0.8])],
             cam(1.0, 1.05, (540, s - 300)), "corte", hud=[cap(0.2, d - 0.05, "AGUA TIBIA", "#141414", "#ffb03ae6", 120, y=560)], sfx=[(0.15, "agua", -16)])


@v.plano(133, "¿a ti también te pasa? (bucle): el helado enorme y la escarcha, como al principio")
def _(d):
    return P(FRIO, [BG("bg_cocina"), {**OB("escarcha", 540, 1050, 980, z=0.3), "keys": [{"t": 0, "rot": 0}, {"t": d, "rot": 20}]},
                    OB("helado", 540, 1080, 460, z=0.55, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 5, "escala": 1.05}]), polvo("#e8fbff", 40, (100, 500, 980, 1600), 3)],
             cam(1.0, 1.1, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "¿A TI TAMBIÉN?", "#141414", HIELO, 104, y=560)], sfx=[(0.1, "whoosh", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=560):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(52, "micro: la frente que arde, de cerca")(micro(CASA, lambda d: [BG("bg_cocina"), OB("chica_dolor", 540, 1400, 1800, z=0.5, keys=vibra(0.0, d, 540, 5, 0.04)),
                                                          brillo(540, 1060, 260, ROJO, 0.7, 0.6, pulso=[0.2, 0.3])], sfx="zap", foco=(540, 1060)))
v.plano(113, "micro: los tres a los que les dolió, de cerca")(micro(CASA, lambda d: [BG("bg_salon")] + ninos(3, 0.0, ROJO), foco=(400, 1000), sfx="zap"))
v.plano(105, "micro: el helado que se acaba")(micro(FRIO, lambda d: [BG("bg_cocina"), OB("helado", 540, 1100, 500, z=0.6, keys=[{"t": 0, "escala": 0.6}, {"t": d, "escala": 0.1, "op": 0}])],
                                                    sfx="whoosh"))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-f-03-dolor-helado", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1212, "db": -13},
            claves=["lengua", "arriba", "helado", "duele", "frío", "paladar", "vasos", "cierran", "calor", "templarse", "golpe", "nervio", "trigémino",
                    "frente", "cerebro", "boca", "congela", "confunde", "minutos", "Canadá", "estudiantes", "cinco", "tres", "diez", "mitad", "tibia"],
            ep_extra={"sfx_bajo_voz": True})
