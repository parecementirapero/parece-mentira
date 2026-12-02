"""01 · La Luna sonó como campana (Apolo 12, 1969) — método denso, estilo del vídeo largo. Lote 2026-12-01-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1201t as C  # noqa: E402
from comun_1201t import *  # noqa: E402,F401,F403
import ilus_1201t  # noqa: E402

SVG = ilus_1201t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
NEGRO = ["#02030a", "#0a1030"]
ORO = "#ffd23f"
CIAN, MAG, LIMA, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ff3d3d"
S = SUELO["bg_luna_superficie_estrellas"]


def luna_sup(els, cielo=True):
    return [BG("bg_luna_superficie_estrellas" if cielo else "bg_luna_superficie")] + els


def impacto_en(x, y, t, d, r=380, color=ORO):
    return [brillo(x, y, 260, "#fff4d0", 0.9, 0.75, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.05, "op": 1}, {"t": t + 0.6, "op": 0.2}]),
            OB("destello", x, y, 420, z=0.76, keys=[{"t": 0, "op": 0, "escala": 0.2}, {"t": t, "op": 0, "escala": 0.2}, {"t": t + 0.06, "op": 1, "escala": 1.1},
                                                     {"t": t + 0.5, "op": 0, "escala": 1.4}])] + ondas(x, y, t + 0.05, d, 0.5, r1=r, color=color, ey=0.35)


@v.plano(0, "gancho: el módulo lunar cae enorme hacia la Luna, choca y la Luna suena: ondas doradas")
def _(d):
    t = min(0.85, d * 0.6)
    return P(NEGRO, luna_sup([OB("modulo_ascenso", 540, 900, 620, z=0.6, keys=[{"t": 0, "x": 760, "y": 520, "rot": 14, "escala": 1.1, "op": 1},
                                                                             {"t": t, "x": 520, "y": S - 40, "rot": 24, "escala": 0.7, "ease": "entrada", "op": 1},
                                                                             {"t": t + 0.05, "op": 0}]),
                              ] + lineas_vel(640, 700, 3) + impacto_en(520, S - 20, t, d)),
             cam(1.0, 1.1, (540, 950), temblor=0), vineta=0.35, sfx=[(0.0, "meteoro", -16), (t, "impacto", -12), (t + 0.1, "ding", -16)])


@v.plano(4, "campana: la campana de bronce se balancea y suena")
def _(d):
    return P(["#1a1206", "#05030a"], [BG("bg_via_lactea"), OB("campana", 540, 980, 760, z=0.5, keys=[{"t": 0, "rot": -12}, {"t": d * 0.5, "rot": 12, "ease": "suave"}, {"t": d, "rot": -8, "ease": "suave"}])]
             + ondas(540, 1100, 0.05, d, 0.4, r1=460, color=ORO), cam(1.0, 1.08, (540, 1000)), "corte", sfx=[(0.05, "ding", -14)])


@v.plano(5, "la NASA la golpeó adrede: la Luna entera y un trazo que baja hasta ella")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), luna(540, 1150, 900), flecha([[980, 300], [640, 900]], 0.1, min(0.7, d * 0.5), ORO, 10, z=0.7)]
             + impacto_en(630, 900, min(0.7, d * 0.5), d, 260), cam(1.0, 1.06, (540, 1050)), "corte",
             hud=[cap(0.3, d - 0.05, "A PROPÓSITO", "#141414", "#ffd23fe6", 110, y=560)], sfx=[(0.1, "meteoro", -18), (min(0.7, d * 0.5), "impacto", -16)])


@v.plano(10, "fue en 1969: la Luna llena gira despacio")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("luna_llena", 540, 1050, 820, z=0.5, keys=[{"t": 0, "rot": -6}, {"t": d, "rot": 6}])],
             cam(1.0, 1.06, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 1950, 1969, max(0.5, d * 0.6), "", miles=False, tam=150, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.1, "tic", -20)])


@v.plano(17, "tras pisarla: huellas de bota en el polvo lunar")
def _(d):
    return P(NEGRO, luna_sup([OB("huellas", 540, 1250, 900, z=0.5, keys=aparece(0.0))]), cam(1.15, 1.3, (540, 1250)), "corte", sfx=[(0.05, "roce", -18)])


@v.plano(19, "los astronautas del Apolo 12: astronauta junto al módulo sobre la Luna")
def _(d):
    return P(NEGRO, luna_sup([PZ("aterrizador", 700, S + 60, 520, z=0.45), PZ("astronauta", 300, S + 220, 720, z=0.55, keys=[{"t": 0, "x": 260}, {"t": d, "x": 340, "ease": "suave"}])]),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "APOLO 12", "#141414", "#ffffffe6", 120, y=560)], sfx=[(0.2, "pop", -18)])


@v.plano(24, "volvieron a su nave: la cápsula orbita sobre la Luna")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), luna(540, 1700, 1500),
                     OB("capsula_apolo", 200, 800, 420, z=0.6, keys=[{"t": 0, "x": 160, "y": 820, "rot": -8}, {"t": d, "x": 920, "y": 760, "rot": -4, "ease": "lineal"}])],
             cam(1.0, 1.04, (540, 1000)), "corte", sfx=[(0.05, "whoosh", -20)])


@v.plano(28, "y dejaron caer la parte de arriba de su módulo lunar: el módulo se suelta y cae hacia la Luna")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), luna(540, 1750, 1500), OB("capsula_apolo", 760, 560, 360, z=0.55, keys=[{"t": 0, "x": 760}, {"t": d, "x": 860}]),
                     OB("modulo_ascenso", 560, 620, 300, z=0.6, keys=[{"t": 0, "x": 640, "y": 600, "rot": 0}, {"t": d, "x": 420, "y": 1100, "rot": 40, "ease": "entrada"}])],
             cam(1.0, 1.05, (540, 900)), "corte", hud=[cap(0.0, d - 0.05, "SE SUELTA", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.2, "zap", -20)])


@v.plano(32, "micro: la parte de arriba del módulo, señalada")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("modulo_ascenso", 540, 1000, 760, z=0.6, keys=[{"t": 0, "rot": 10}, {"t": d, "rot": 22}]), senala(540, 1000, 0.05, d - 0.05, 330, ORO)],
             cam(1.0, 1.08, (540, 1000)), "corte", sfx=[(0.05, "pop", -18)])


@v.plano(39, "chocó a unos seis mil kilómetros por hora: el módulo cruza veloz en diagonal")
def _(d):
    return P(NEGRO, luna_sup([OB("modulo_ascenso", 540, 900, 380, z=0.6, keys=[{"t": 0, "x": 1100, "y": 360, "rot": 30}, {"t": d, "x": 200, "y": S - 60, "rot": 40, "ease": "lineal"}]),
                              ] + lineas_vel(700, 650, 5)),
             cam(1.0, 1.05, (540, 900)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 6000, max(0.5, d * 0.7), " KM/H", tam=120, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.05, "meteoro", -16)])


@v.plano(44, "micro: el impacto en el suelo, destello y ondas")
def _(d):
    return P(NEGRO, luna_sup(impacto_en(540, S + 40, 0.02, d, 520)), cam(1.2, 1.3, (540, S), temblor=6), "corte", sfx=[(0.02, "impacto", -12)])


@v.plano(47, "a unos setenta kilómetros de un sismómetro: impacto lejos a la izquierda, sismómetro a la derecha y la distancia")
def _(d):
    return P(NEGRO, luna_sup([PZ("sismometro", 820, S + 260, 220, z=0.55, pie=40)] + impacto_en(160, S + 40, 0.1, d, 200)
                             + [flecha([[200, S + 120], [760, S + 200]], 0.3, max(0.6, d * 0.6), CIAN, 10, disc=[20, 14], z=0.7)]),
             cam(1.0, 1.04, (540, 1200)), "corte", hud=[cap(0.4, d - 0.05, "70 KM", "#141414", "#2ff3ffe6", 130, y=560)], sfx=[(0.1, "impacto", -20), (0.3, "tic", -20)])


@v.plano(53, "sismómetro que ellos mismos habían dejado: el astronauta junto al sismómetro")
def _(d):
    return P(NEGRO, luna_sup([PZ("astronauta", 330, S + 260, 760, z=0.5), PZ("sismometro", 780, S + 300, 420, z=0.55, pie=40, keys=aparece(0.0)),
                              senala(780, S + 210, 0.4, d - 0.05, 190, CIAN)]),
             cam(1.0, 1.05, (560, 1150)), "corte", hud=[cap(0.3, d - 0.05, "SISMÓMETRO", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.3, "senal", -20)])


@v.plano(59, "en la Tierra un golpe así se apaga en minutos: la Tierra y su registro que muere pronto")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), tierra(540, 760, 560), OB("sismograma_corto", 540, 1250, 1500, z=0.6, keys=[{"t": 0, "x": 900}, {"t": d, "x": 300, "ease": "lineal"}])],
             cam(1.0, 1.04, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "MINUTOS", "#ffffff", "#141414e6", 120, y=600)], sfx=[(0.2, "tic", -20)])


@v.plano(65, "micro: el registro de la Tierra ya plano")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("sismograma_corto", 240, 1000, 2200, z=0.6)], cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[cap(0.0, d - 0.02, "SE APAGA", "#ffffff", "#141414e6", 120, y=560)], sfx=[(0.02, "pop", -20)])


@v.plano(69, "pero la Luna siguió vibrando: la Luna tiembla con ondas cian")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("luna_llena", 540, 1050, 820, z=0.5, keys=tiembla(540, 1050, 0.05, d, 8))] + ondas(540, 1050, 0.1, d, 0.35, r1=560, color=CIAN),
             cam(1.0, 1.06, (540, 1050)), "corte", sfx=[(0.05, "rumor", -16)])


@v.plano(74, "casi una hora: el registro de la Luna, larguísimo")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("sismograma", 540, 1150, 1900, z=0.6, keys=[{"t": 0, "x": 1300}, {"t": d, "x": 200, "ease": "lineal"}])],
             cam(1.0, 1.03, (540, 1100)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 55, max(0.5, d * 0.8), " MIN", miles=False, tam=140, color="#141414", capsula="#2ff3ffe6", y=600)], sfx=[(0.05, "rumor", -18)])


@v.plano(77, "un científico lo comparó: el físico de pie mira el registro")
def _(d):
    return P(OSC, [BG("bg_oficina_gris"), PZ("fisico", 280, 1720, 820, z=0.5),
                   OB("sismograma", 760, 660, 1100, z=0.45, keys=[{"t": 0, "x": 820}, {"t": d, "x": 700}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.3, d - 0.05, "UN CIENTÍFICO", "#141414", "#ffffffe6", 100, y=600)], sfx=[(0.3, "pop", -20)])


@v.plano(82, "dar un solo golpe a la campana de una iglesia: el badajo golpea, ding")
def _(d):
    return P(["#2a1606", "#05030a"], [BG("bg_amanecer"), OB("campana", 540, 1000, 820, z=0.5, keys=[{"t": 0, "rot": -16}, {"t": 0.35, "rot": 6, "ease": "entrada"}, {"t": d, "rot": 0, "ease": "elastico"}])]
             + ondas(540, 1150, 0.35, d, 0.5, r1=520, color=ORO), cam(1.0, 1.06, (540, 1000)), "corte",
             hud=[cap(0.4, d - 0.05, "UN GOLPE", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.35, "ding", -12)])


@v.plano(92, "y oírla resonar media hora: la campana quieta y las ondas siguen")
def _(d):
    return P(["#2a1606", "#05030a"], [BG("bg_amanecer"), OB("campana", 540, 1000, 700, z=0.5, keys=tiembla(540, 1000, 0.0, d, 3, 0.06))]
             + ondas(540, 1150, 0.0, d, 0.3, r1=560, color=ORO), cam(1.05, 1.0, (540, 1000)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 30, max(0.5, d * 0.8), " MIN", miles=False, tam=140, color="#141414", capsula="#ffd23fe6", y=600)], sfx=[(0.05, "ding", -20)])


@v.plano(97, "¿por qué?: la Luna enorme")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("luna_llena", 540, 1050, 980, z=0.5, keys=late(0.05, 2, 0.06, 0.4))], cam(1.0, 1.08, (540, 1050)), "corte",
             hud=[cap(0.05, d - 0.05, "¿POR QUÉ?", "#141414", "#ffd23fe6", 140, y=600)], sfx=[(0.05, "impacto", -18)])


@v.plano(99, "la Luna está seca: el corte de la Luna aparece; una gota tachada")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("luna_corte", 540, 1150, 1000, z=0.5, keys=aparece(0.0)), OB("gota", 880, 650, 160, z=0.7, keys=aparece(0.3))]
             + tacha(880, 660, 0.6, 110), cam(1.0, 1.04, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "SECA", "#141414", "#ffd23fe6", 140, y=600)], sfx=[(0.3, "pop", -18), (0.6, "zap", -20)])


@v.plano(104, "y su corteza, rota en pedazos: zoom a los bloques de la corteza")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("luna_corte", 540, 1150, 1000, z=0.5), senala(260, 960, 0.3, d - 0.05, 120, ROJO)],
             cam(1.3, 1.7, (420, 1000), (300, 980)), "corte", hud=[cap(0.3, d - 0.05, "ROTA EN PEDAZOS", "#ffffff", "#c0392be6", 100, y=600)], sfx=[(0.3, "golpe", -18)])


@v.plano(109, "las ondas rebotan una y otra vez: zigzag de rebotes dentro de la corteza")
def _(d):
    pts = [[120, 1080], [260, 900], [380, 1060], [520, 760], [660, 1060], [780, 900], [900, 1080]]
    return P(NEGRO, [BG("bg_via_lactea"), OB("luna_corte", 540, 1150, 1000, z=0.5), flecha(pts, 0.1, max(0.6, d * 0.8), CIAN, 10, z=0.7)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.3, d - 0.05, "REBOTAN", "#141414", "#2ff3ffe6", 130, y=600)],
             sfx=[(0.3, "tic", -20), (0.7, "tic", -20), (1.1, "tic", -20)])


@v.plano(116, "y casi no pierden fuerza: la Luna entera sigue con ondas")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("luna_corte", 540, 1150, 1000, z=0.5, keys=tiembla(540, 1150, 0.0, d, 4))] + ondas(540, 1100, 0.0, d, 0.3, r1=500, color=CIAN, ey=0.6),
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "NO SE APAGAN", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.1, "rumor", -18)])


@v.plano(121, "al año siguiente estrellaron un cohete: la etapa del cohete cae hacia la Luna")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), luna(540, 1700, 1500),
                     OB("cohete_s4b", 700, 500, 220, z=0.6, keys=[{"t": 0, "x": 800, "y": 340, "rot": 200}, {"t": d, "x": 520, "y": 1050, "rot": 210, "ease": "entrada"}])],
             cam(1.0, 1.05, (540, 900)), "corte", hud=[cap(0.3, d - 0.05, "1970", "#141414", "#ffffffe6", 120, y=600)], sfx=[(0.1, "meteoro", -18)])


@v.plano(127, "del Apolo 13: el cohete de cerca")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("cohete_s4b", 540, 1000, 360, z=0.6, keys=[{"t": 0, "rot": 196}, {"t": d, "rot": 214}])], cam(1.0, 1.08, (540, 1000)), "corte",
             hud=[cap(0.05, d - 0.05, "APOLO 13", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.05, "pop", -18)])


@v.plano(130, "más de tres horas temblando: la Luna tiembla fuerte")
def _(d):
    return P(NEGRO, [BG("bg_via_lactea"), OB("luna_llena", 540, 1050, 860, z=0.5, keys=tiembla(540, 1050, 0.0, d, 12))] + ondas(540, 1050, 0.05, d, 0.3, r1=600, color=MAG),
             cam(1.0, 1.06, (540, 1050), temblor=4), "corte",
             hud=[contador(0.05, d - 0.05, 0, 3, max(0.5, d * 0.6), " HORAS", miles=False, tam=130, color="#141414", capsula="#ff3df2e6", y=600)], sfx=[(0.05, "rumor", -14)])


@v.plano(135, "¿te lo imaginabas? (bucle): el módulo vuelve a caer")
def _(d):
    return P(NEGRO, luna_sup([OB("modulo_ascenso", 540, 900, 620, z=0.6, keys=[{"t": 0, "x": 900, "y": 300, "rot": 8, "escala": 1.2}, {"t": d, "x": 700, "y": 640, "rot": 14, "escala": 1.1}])]),
             cam(1.0, 1.05, (540, 950)), "corte", sfx=[(0.05, "meteoro", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(14, "micro: sesenta y nueve")(micro(NEGRO, lambda d: [BG("bg_via_lactea"), OB("luna_llena", 540, 1050, 1200)], "1969", foco=(540, 1050), y=600))
v.plano(88, "micro: la campana")(micro(["#2a1606", "#05030a"], lambda d: [BG("bg_amanecer"), OB("campana", 540, 1000, 1000, keys=[{"t": 0, "rot": 4}])] + ondas(540, 1150, 0.0, d, 0.25, r1=500, color=ORO), sfx="ding", foco=(540, 1000)))
v.plano(114, "micro: rebote")(micro(NEGRO, lambda d: [BG("bg_via_lactea"), OB("luna_corte", 540, 1150, 1600), flecha([[100, 1100], [400, 800], [700, 1100]], 0.0, 0.25, CIAN, 12, z=0.7)], sfx="tic", foco=(400, 950)))

golpes(v, n=12, deja=1.0, maximo=0.7)
partir(v)
v.construir("2026-12-01-tarde-01-luna-campana", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1201, "db": -13},
            claves=["Luna", "campana", "NASA", "adrede", "mil", "novecientos", "Apolo", "doce", "módulo", "seis", "kilómetros", "setenta", "sismómetro",
                    "Tierra", "minutos", "vibrando", "hora", "científico", "iglesia", "media", "seca", "corteza", "pedazos", "ondas", "rebotan", "fuerza",
                    "cohete", "trece", "tres", "horas"],
            ep_extra={"sfx_bajo_voz": True})
