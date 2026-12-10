"""01 · Tu estómago no se digiere a sí mismo (moco con bicarbonato y células que se cambian cada 3–6 días; Marshall 1984, Nobel 2005)
— método denso, estilo del vídeo largo. Lote 2026-12-10-banco-m. Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210m as C  # noqa: E402
from comun_1210m import *  # noqa: E402,F401,F403
import ilus_1210m  # noqa: E402

SVG = ilus_1210m.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
ROJO_OSC = ["#2a0612", "#12020a"]
LAB = ["#0e1426", "#0a0e1a"]
CLARO = ["#e8e0d0", "#c8bca8"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
ACIDO = "#c8f03a"
SC = C.SUELO["bg_cocina"]
SO = C.SUELO["bg_oficina_gris"]
SL = C.SUELO["bg_laboratorio"]

# pared del estómago al microscopio (`pared_corte`, 1080×1300) a ancho PW centrada en (540, PY)
PW, PY = 1500, 1000
PS = PW / 1080
P_TOP = PY - 1300 * PS / 2


def py(y):
    """y del lienzo de `pared_corte` → y en pantalla."""
    return P_TOP + y * PS


def px(x):
    return 540 + (x - 540) * PS


def pared(keys=None, z=0.4):
    return [BG("bg_cuerpo"), OB("pared_corte", 540, PY, PW, z=z, keys=keys or [])]


def celula_en(k, nombre="celula", keys=None, z=0.45):
    """Una célula suelta exactamente encima de la célula k de la pared."""
    return OB(nombre, px(60 + 120 * k), py(760 + 125), 140 * PS, z=z, keys=keys or [])


def burbujas(x, y, t0, d, n=6, r=60, color=ACIDO, z=0.55):
    """Burbujitas de ácido que suben y se apagan."""
    out = []
    for i in range(n):
        ti = t0 + i * 0.12
        xx = x + ((i * 37) % (2 * r)) - r
        out.append({"tipo": "forma", "forma": "elipse", "ancho": 26 + (i % 3) * 10, "alto": 26 + (i % 3) * 10, "relleno": "#ffffff", "op_relleno": 0,
                    "grosor": 5, "borde": color, "x": xx, "y": y, "z": z,
                    "keys": [{"t": 0, "op": 0}, {"t": ti, "op": 0, "y": y}, {"t": ti + 0.05, "op": 0.9}, {"t": min(d, ti + 0.9), "op": 0, "y": y - 180, "ease": "salida"}]})
    return out


def est(n="estomago_acido", x=540, y=1080, ancho=1000, keys=None, z=0.45):
    return OB(n, x, y, ancho, z=z, keys=keys or [])


@v.plano(0, "gancho: el estómago enorme entra temblando, una gota de ácido cae dentro y el ácido burbujea")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), {**est(keys=arranque(540, 1100, d, "abajo", 260, 30) + [{"t": 0, "rot": -6}, {"t": d, "rot": 4}])},
                        OB("gota_acido", 560, 500, 170, z=0.55, keys=cae(0.1, 0.75, 420, 1080) + [{"t": 0, "op": 1}, {"t": 0.72, "op": 1}, {"t": 0.8, "op": 0}]),
                        brillo(540, 1200, 300, ACIDO, 0.6, 0.5, pulso=[0.3, 0.6], keys=[{"t": 0, "op": 0.3}, {"t": 0.75, "op": 1}])]
             + burbujas(540, 1240, 0.75, d, 7, 200),
             cam(1.1, 1.0, (540, 1150)), vineta=0.5, sfx=[(0.0, "whoosh", -14), (0.7, "agua", -14), (0.8, "burbuja", -16)])


@v.plano(4, "y no se digiere: la pared del estómago sigue entera, un anillo la recorre")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), est("estomago_acido", 540, 1100, 1080, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                        senala(340, 1080, 0.15, d - 0.05, 160, LIMA)] + burbujas(560, 1240, 0.0, d, 5, 180),
             cam(1.0, 1.05, (500, 1100)), "corte", hud=[cap(0.1, d - 0.05, "INTACTO", "#141414", "#5dff8ae6", 120, y=600)],
             sfx=[(0.15, "ding", -18)])


@v.plano(8, "es ácido clorhídrico: la gota de ácido gira, enorme, sobre el fondo del cuerpo")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("gota_acido", 540, 1000, 420, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": -8}, {"t": d, "rot": 8}]),
                        brillo(540, 1150, 320, ACIDO, 0.6, 0.4, pulso=[0.3, 0.5])] + burbujas(540, 1350, 0.3, d, 5, 160),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[amarillo(0.05, d - 0.05, "ÁCIDO CLORHÍDRICO", tam=90, color="#5dff8a", y=1180)],
             sfx=[(0.05, "pop", -16), (0.3, "burbuja", -20)])


@v.plano(11, "más ácido que el limón: el limón pequeño a un lado, la gota grande al otro; la gota pesa más")
def _(d):
    return P(CLARO, [BG("bg_cocina"), PZ("mesa_cocina", 540, SC, 700, z=0.35),
                     OB("limon", 330, 1020, 380, z=0.5, keys=aparece(0.0, 0.3)),
                     OB("gota_acido", 760, 960, 260, z=0.5, keys=aparece(0.25, 0.35) + late(0.6, 2, 0.08, 0.3)),
                     flecha([[460, 880], [640, 880]], 0.4, 0.75, ROJO, 10, z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "MÁS QUE EL LIMÓN", "#141414", "#ffd23fe6", 100, y=600)],
             sfx=[(0.05, "pop", -18), (0.3, "pop", -18), (0.45, "trazo", -20)])


@v.plano(16, "tan fuerte que ataca el metal: una tuerca cae en el ácido y se va comiendo")
def _(d):
    t = max(0.5, d * 0.45)
    return P(ROJO_OSC, [BG("bg_cuerpo"),
                        est("estomago_acido", 540, 880, 2000, z=0.4),
                        OB("tuerca", 540, 1250, 380, z=0.5, keys=cae(0.0, 0.45, 500, 1250) + [{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.3, "op": 0}]),
                        OB("tuerca_corroida", 540, 1250, 380, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.3, "op": 1}, {"t": d, "rot": 10}])]
             + burbujas(540, 1260, 0.4, d, 8, 220),
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "ATACA EL METAL", "#141414", "#5dff8ae6", 104, y=600)],
             sfx=[(0.3, "agua", -16), (t, "burbuja", -16)])


@v.plano(23, "con él y con sus enzimas: un filete cae dentro del estómago lleno de ácido")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), est("estomago_acido", 540, 1100, 1040),
                        OB("filete", 520, 1180, 300, z=0.5, keys=cae(0.0, 0.55, 560, 1180) + [{"t": 0.6, "rot": 0}, {"t": d, "rot": 18}])]
             + burbujas(520, 1230, 0.5, d, 6, 150),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "ENZIMAS", "#141414", "#2ff3ffe6", 110, y=600)],
             sfx=[(0.4, "agua", -16), (0.6, "burbuja", -18)])


@v.plano(29, "deshace la carne que comes: el filete se encoge y se deshace entre burbujas")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), est("estomago_acido", 540, 880, 2000, z=0.4),
                        OB("filete", 540, 1250, 560, z=0.5, keys=[{"t": 0, "escala": 1.0, "op": 1, "rot": 0}, {"t": d, "escala": 0.35, "op": 0.25, "rot": 30, "ease": "entrada"}])]
             + burbujas(540, 1250, 0.0, d, 10, 260),
             cam(1.0, 1.08, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "DESHACE LA CARNE", "#141414", "#ffd23fe6", 100, y=600)],
             sfx=[(0.1, "burbuja", -16), (0.5, "burbuja", -18)])


@v.plano(34, "¿y por qué no deshace la tuya?: una mujer se toca la barriga; su estómago brilla por dentro")
def _(d):
    return P(CLARO, [BG("bg_cocina"), PZ("persona_ruge", 540, SC, 1150, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.03}]),
                     brillo(540, 1060, 130, ACIDO, 0.8, 0.5, pulso=[0.3, 0.6], keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 1}])],
             cam(1.0, 1.08, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "¿Y LA TUYA?", "#141414", "#ff3df2e6", 110, y=560)],
             sfx=[(0.3, "brillo", -18)])


@v.plano(41, "porque la pared está tapizada de moco: la capa brillante aparece por dentro del estómago")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), est("estomago_acido", 540, 1100, 1060),
                        est("estomago_moco", 540, 1100, 1060, keys=[{"t": 0, "op": 0}, {"t": 0.25, "op": 0}, {"t": 0.6, "op": 1}], z=0.46),
                        senala(345, 1000, 0.5, d - 0.05, 120, CIAN)],
             cam(1.0, 1.06, (460, 1080)), "corte", hud=[cap(0.4, d - 0.05, "MOCO", "#141414", "#5dff8ae6", 130, y=600)],
             sfx=[(0.3, "brillo", -18), (0.5, "ding", -20)])


@v.plano(48, "espeso y pegajoso: la pared al microscopio; la capa de moco tiembla como gelatina")
def _(d):
    return P(ROJO_OSC, pared(keys=[{"t": 0, "ey": 1.0}, {"t": 0.15, "ey": 1.02}, {"t": 0.3, "ey": 0.99}, {"t": 0.45, "ey": 1.0}]),
             cam(1.0, 1.06, (540, py(660))), "corte", hud=[cap(0.15, d - 0.05, "ESPESO Y PEGAJOSO", "#141414", "#ffd23fe6", 92, y=600)],
             sfx=[(0.1, "roce", -18)])


@v.plano(52, "cargado de bicarbonato: los puntos cian del moco se encienden uno tras otro")
def _(d):
    els = pared()
    for i, (x, y) in enumerate(((180, 640), (420, 700), (640, 620), (880, 690), (300, 730), (760, 650))):
        els.append(brillo(px(x), py(y), 70, CIAN, 0.9, 0.55, keys=[{"t": 0, "op": 0}, {"t": 0.1 + i * 0.1, "op": 0}, {"t": 0.2 + i * 0.1, "op": 1}]))
    return P(ROJO_OSC, els, cam(1.2, 1.3, (540, py(670))), "corte", hud=[amarillo(0.2, d - 0.05, "BICARBONATO", tam=110, color="#2ff3ff", y=1150)],
             sfx=[(0.1, "brillo", -18), (0.4, "brillo", -20)])


@v.plano(55, "junto a la pared, el ácido se neutraliza: las gotas caen sobre el moco y se apagan con un chispazo")
def _(d):
    els = pared()
    for i, x in enumerate((300, 560, 800)):
        ti = 0.1 + i * 0.25
        els += [OB("gota_acido", px(x), 600, 110, z=0.55, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 1, "y": 560}, {"t": ti + 0.4, "y": py(590), "ease": "entrada"}, {"t": ti + 0.45, "op": 0}]),
                brillo(px(x), py(600), 90, CIAN, 0.9, 0.6, keys=[{"t": 0, "op": 0}, {"t": ti + 0.4, "op": 0}, {"t": ti + 0.45, "op": 1}, {"t": ti + 0.9, "op": 0}])]
    return P(ROJO_OSC, els, cam(1.05, 1.1, (540, py(560))), "corte", hud=[cap(0.15, d - 0.05, "SE NEUTRALIZA", "#141414", "#2ff3ffe6", 104, y=600)],
             sfx=[(0.5, "zap", -18), (0.75, "zap", -20), (1.0, "zap", -20)])


@v.plano(63, "y debajo hay otro truco: la cámara baja del moco a la fila de células")
def _(d):
    return P(ROJO_OSC, pared(keys=[{"t": 0, "y": PY + 150}, {"t": d, "y": PY - 120, "ease": "suave"}]),
             cam(1.1, 1.15, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "OTRO TRUCO", "#141414", "#ff3df2e6", 110, y=600)],
             sfx=[(0.05, "whoosh", -18)])


@v.plano(68, "las células de la superficie se gastan: una célula se arruga y se apaga")
def _(d):
    t = max(0.4, d * 0.4)
    return P(ROJO_OSC, pared() + [celula_en(4, "celula_gastada", keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}]),
                        senala(px(540), py(885), t, d - 0.05, 170, ROJO)],
             cam(1.25, 1.35, (540, py(860))), "corte", hud=[cap(0.15, d - 0.05, "SE GASTAN", "#ffffff", "#ff3d3de6", 120, y=600)],
             sfx=[(t, "roce", -18)])


@v.plano(77, "y se cambian por otras nuevas: la vieja sale volando y una nueva sube desde abajo, brillando")
def _(d):
    t = max(0.35, d * 0.35)
    return P(ROJO_OSC, pared() + [celula_en(4, "celula_gastada", keys=[{"t": 0, "y": py(885), "op": 1, "rot": 0}, {"t": t, "y": py(560), "op": 0, "rot": -25, "ease": "entrada"}]),
                        {"tipo": "forma", "forma": "rect", "ancho": 120 * PS, "alto": 250 * PS, "relleno": "#3a0a1a", "x": px(540), "y": py(885), "z": 0.44, "keys": [{"t": 0, "op": 0}, {"t": t * 0.4, "op": 1}]},
                        celula_en(4, "celula", keys=[{"t": 0, "op": 0, "y": py(1150)}, {"t": t * 0.8, "op": 1}, {"t": t + 0.35, "y": py(885), "ease": "elastico"}]),
                        brillo(px(540), py(885), 160, "#ffffff", 0.7, 0.5, keys=[{"t": 0, "op": 0}, {"t": t + 0.3, "op": 0}, {"t": t + 0.4, "op": 1}, {"t": d, "op": 0.3}])],
             cam(1.25, 1.3, (540, py(860))), "corte", hud=[cap(0.1, d - 0.05, "¡NUEVAS!", "#141414", "#5dff8ae6", 120, y=600)],
             sfx=[(0.05, "whoosh", -16), (t + 0.3, "pop", -14)])


@v.plano(81, "cada tres a seis días: hojas del calendario que caen y el contador de días")
def _(d):
    els = [BG("bg_dormitorio")]
    for i in range(3):
        ti = 0.1 + i * min(0.25, d / 8)
        els.append(OB("calendario_hoja", 540, 1100, 420, z=0.5 + i * 0.01, keys=[{"t": 0, "op": 1 if i == 0 else 0}, {"t": ti, "op": 1}, {"t": ti + 0.35, "y": 1500, "rot": 30 - i * 25, "op": 0, "ease": "entrada"}]))
    els.append(OB("calendario_hoja", 540, 1100, 420, z=0.49))
    return P(ROJO_OSC, els, cam(1.0, 1.05, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 3, 6, max(0.5, d * 0.5), " DÍAS", contar_prefijo="3 A ", tam=120, color="#141414", capsula="#ffd23fe6", y=600, miles=False)],
             sfx=[(0.1, "roce", -18), (0.35, "roce", -20)])


@v.plano(86, "en menos de una semana, estrenas capa: toda la fila de células se enciende, de una en una")
def _(d):
    els = pared()
    for k in range(9):
        els.append(celula_en(k, "celula", keys=[{"t": 0, "op": 0}, {"t": 0.1 + k * 0.08, "op": 0}, {"t": 0.18 + k * 0.08, "op": 1}]))
    els.append(brillo(540, py(885), 500, "#ffd0e0", 0.4, 0.5, keys=[{"t": 0, "op": 0}, {"t": 0.9, "op": 1}]))
    return P(ROJO_OSC, els, cam(1.0, 1.06, (540, py(800))), "corte",
             hud=[cap(0.15, d - 0.05, "CAPA NUEVA", "#141414", "#5dff8ae6", 120, y=600)],
             sfx=[(0.1, "brillo", -18), (0.6, "ding", -18)])


@v.plano(93, "cuando la barrera falla: el moco se abre y una gota de ácido lo atraviesa hasta las células")
def _(d):
    return P(ROJO_OSC, pared() + [OB("gota_acido", px(540), 600, 140, z=0.55, keys=[{"t": 0, "y": 560}, {"t": d * 0.8, "y": py(760), "ease": "entrada"}]),
                        flecha([[px(540), 640], [px(540), py(720)]], 0.1, d * 0.7, ROJO, 10, z=0.6),
                        brillo(px(540), py(780), 140, ROJO, 0.8, 0.5, keys=[{"t": 0, "op": 0}, {"t": d * 0.75, "op": 0}, {"t": d * 0.8, "op": 1}])],
             cam(1.1, 1.18, (540, py(650))), "corte", hud=[cap(0.15, d - 0.05, "SI FALLA…", "#ffffff", "#ff3d3de6", 120, y=600)],
             sfx=[(0.1, "subida", -18)])


@v.plano(97, "aparece la úlcera: la llaga roja en la pared del estómago, señalada y latiendo")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), est("estomago_ulcera", 600, 1100, 1100),
                        brillo(600 + (232 - 400) * 1100 / 800, 1100 + (430 - 380) * 1100 / 800, 120, ROJO, 0.9, 0.5, pulso=[0.3, 0.7]),
                        senala(600 + (232 - 400) * 1100 / 800, 1100 + (430 - 380) * 1100 / 800, 0.15, d - 0.05, 120, ROJO)],
             cam(1.0, 1.08, (440, 1120)), "corte", hud=[cap(0.15, d - 0.05, "ÚLCERA", "#ffffff", "#ff3d3de6", 130, y=600)],
             sfx=[(0.1, "impacto", -14)], energia=0.8)


@v.plano(100, "durante años se culpó al estrés: un oficinista agobiado se agarra la barriga, el teléfono vibra")
def _(d):
    return P(CLARO, [BG("bg_oficina_gris"), PZ("persona_estres", 540, SO, 1050, z=0.45, keys=vibra(0.2, d, 540, 6, 0.06)),
                     OB("ondas_vibra", 540, 620, 600, z=0.5, keys=late(0.2, 3, 0.1, 0.3))],
             cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.2, d - 0.05, "¿ESTRÉS?", "#141414", "#ffd23fe6", 120, y=560)],
             sfx=[(0.2, "rumor", -20)])


@v.plano(106, "hasta que, en mil novecientos ochenta y cuatro, un médico australiano: el médico entra en el laboratorio junto al vaso turbio")
def _(d):
    tm = max(0.5, v.w(114) - v.w(106))
    return P(LAB, [BG("bg_laboratorio"), PZ("vaso_caldo", 760, SL, 460, z=0.55, keys=aparece(0.1, 0.4)),
                   OB("medico_rie", 400, 1150, 900, z=0.5, keys=[{"t": 0, "x": -400, "op": 0}, {"t": tm - 0.3, "x": -400, "op": 0}, {"t": tm, "x": 400, "op": 1, "ease": "salida"}]),
                   brillo(760, 1250, 220, "#9fd8ff", 0.4, 0.3)],
             cam(1.0, 1.06, (540, 1150)), "corte",
             hud=[contador(0.1, tm - 0.1, 1950, 1984, max(0.6, tm * 0.6), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600),
                  contexto(tm, d - 0.05, "AUSTRALIA")],
             sfx=[(0.1, "subida", -20), (0.4, "pop", -18), (max(0.5, v.w(114) - v.w(106)) - 0.3, "whoosh", -18)])


@v.plano(117, "se bebió un caldo de bacterias: el médico se bebe el vaso de un trago; bacterias alrededor")
def _(d):
    els = [BG("bg_laboratorio"), OB("medico_bebe", 540, 1150, 1000, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -3}])]
    for i, (x, y) in enumerate(((220, 800), (860, 900), (180, 1300), (900, 1350))):
        els.append(OB("bacteria", x, y, 220, z=0.55, keys=[{"t": 0, "op": 0}, {"t": 0.1 + i * 0.1, "op": 1, "rot": 0}, {"t": d, "rot": 40 if i % 2 else -40, "x": x + (40 if i % 2 else -40)}]))
    return P(LAB, els, cam(1.0, 1.06, (540, 1000)), "corte", hud=[cap(0.1, d - 0.05, "¡SE LO BEBIÓ!", "#141414", "#5dff8ae6", 110, y=560)],
             sfx=[(0.2, "agua", -16)])


@v.plano(123, "para demostrar que eran ellas: la bacteria en espiral, enorme, señalada")
def _(d):
    return P(["#02030a", "#0a1030"], [BG("bg_esp_petroleo"), OB("bacteria", 540, 1100, 900, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": -6}, {"t": d, "rot": 6}]),
                        senala(540, 1100, 0.3, d - 0.05, 260, LIMA)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "ERAN ELLAS", "#141414", "#5dff8ae6", 120, y=600)],
             sfx=[(0.1, "pop", -16), (0.35, "ding", -18)])


@v.plano(128, "enfermó en pocos días: el médico, pálido y agobiado, tiembla")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("medico_mal", 540, 1150, 1000, z=0.5, keys=vibra(0.1, d, 540, 5, 0.07)),
                   brillo(540, 1250, 200, LIMA, 0.4, 0.55, pulso=[0.4, 0.5])],
             cam(1.05, 1.12, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "ENFERMÓ", "#ffffff", "#ff3d3de6", 120, y=560)],
             sfx=[(0.1, "rumor", -18)])


@v.plano(132, "y en dos mil cinco ganó el Nobel: la medalla de oro cae delante del médico que ríe")
def _(d):
    return P(LAB, [BG("bg_laboratorio"), OB("medico_rie", 420, 1200, 900, z=0.45),
                   OB("medalla_oro", 820, 1300, 300, z=0.55, keys=cae(0.1, 0.6, 700, 1300) + [{"t": 0.6, "rot": -8}, {"t": d, "rot": 8}]),
                   brillo(820, 1300, 240, ORO, 0.8, 0.5, keys=[{"t": 0, "op": 0}, {"t": 0.55, "op": 1}])],
             cam(1.0, 1.06, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 1984, 2005, max(0.5, d * 0.45), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=600),
                  amarillo(0.5, d - 0.05, "NOBEL", tam=100, color="#ffd23f", y=1080, x=800)],
             sfx=[(0.45, "golpe", -16), (0.6, "ding", -14)], energia=0.85)


@v.plano(140, "¿tú te lo habrías bebido? (bucle): el vaso turbio delante y el estómago de ácido que burbujea detrás")
def _(d):
    return P(ROJO_OSC, [BG("bg_cuerpo"), est("estomago_acido", 540, 1000, 900, z=0.4, keys=[{"t": 0, "escala": 0.95}, {"t": d, "escala": 1.05}]),
                        OB("vaso_caldo", 540, 1260, 420, z=0.55, keys=aparece(0.05, 0.35) + vibra(0.5, d, 540, 4, 0.08))]
             + burbujas(540, 1100, 0.2, d, 7, 180),
             cam(1.0, 1.08, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "¿TE LO BEBERÍAS?", "#141414", "#ff3df2e6", 100, y=560)],
             sfx=[(0.1, "burbuja", -16), (0.4, "pop", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(22, "micro: la tuerca comida por el ácido, de cerca")(micro(ROJO_OSC, lambda d: [BG("bg_cuerpo"), OB("tuerca_corroida", 540, 1100, 700, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 12}])]
                                                                 + burbujas(540, 1250, 0.0, d, 5, 200), None, sfx="burbuja", foco=(540, 1100)))
v.plano(60, "micro: la gota que se apaga sobre el moco")(micro(ROJO_OSC, lambda d: pared() + [brillo(px(560), py(600), 160, CIAN, 0.9, 0.6, pulso=[0.2, 0.8])],
                                                                None, sfx="zap", foco=(px(560), py(620))))

golpes(v, n=11, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-m-01-estomago-no-se-digiere", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1301, "db": -13},
            claves=["estómago", "ácido", "digiere", "clorhídrico", "limón", "metal", "enzimas", "carne", "tuya", "pared", "moco", "pegajoso",
                    "bicarbonato", "neutraliza", "truco", "células", "gastan", "nuevas", "seis", "días", "semana", "capa", "barrera",
                    "úlcera", "estrés", "ochenta", "médico", "australiano", "bebió", "bacterias", "Enfermó", "Nobel", "bebido"],
            ep_extra={"sfx_bajo_voz": True})
