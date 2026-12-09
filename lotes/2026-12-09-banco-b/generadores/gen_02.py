"""02 · En los países tropicales las naranjas maduras son verdes — método denso, estilo del vídeo largo.
Banco 2026-12-09-banco-b (Jorge con el agente). Estructura: comparación.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209b as C  # noqa: E402
from comun_1209b import *  # noqa: E402,F401,F403
import ilus_1209b  # noqa: E402

SVG = ilus_1209b.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
DIA = ["#3a8ad8", "#7a4a2a"]
FRIA = ["#020818", "#0e1626"]
CALIDA = ["#0a0a2a", "#1a1018"]
COCINA = ["#f4ead8", "#c8b8a0"]
LUPA = ["#0e2a12", "#04120a"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SN = C.SUELO["bg_naranjal"]
SC = C.SUELO["bg_cocina"]


def cambia(a, b, x, y, ancho, t0, t1, z=0.5, keys=None):
    """La pieza `a` se funde en la `b` entre t0 y t1 (misma posición y movimiento)."""
    k = keys or []
    return [OB(a, x, y, ancho, z=z, keys=list(k) + [{"t": 0, "op": 1}, {"t": t0, "op": 1}, {"t": t1, "op": 0}]),
            OB(b, x, y, ancho, z=z + 0.01, keys=list(k) + [{"t": 0, "op": 0}, {"t": t0, "op": 0}, {"t": t1, "op": 1}])]


def rueda(x0, x1, y, d, vueltas=1.2):
    return [{"t": 0, "x": x0, "y": y - 40, "rot": 0}, {"t": 0.35, "x": x0 + (x1 - x0) * 0.45, "y": y, "ease": "bote"},
            {"t": d, "x": x1, "y": y, "rot": 360 * vueltas, "ease": "salida"}]


def huerto(fondo="bg_naranjal", *els):
    return [BG(fondo)] + list(els) + [polvo("#fff4dc" if fondo == "bg_naranjal" else "#cfe8ff", 16, None, 6)]


def lupa_fondo(*els):
    return [brillo(540, 1100, 700, "#3a8a2a", 0.5, 0.05)] + list(els) + [polvo("#e8ffd8", 24, None, 8)]


@v.plano(0, "gancho: una naranja verde enorme entra rodando y bota en el huerto tropical")
def _(d):
    return P(DIA, huerto("bg_naranjal", OB("naranja_verde_sola", 540, 1150, 820, z=0.5, keys=rueda(820, 520, 1150, d, -0.6)),
                         brillo(540, 1150, 500, "#fff4c0", 0.25, 0.45)),
             cam(1.05, 1.3, (560, 1150)), vineta=0.4, sfx=[(0.0, "whoosh", -16), (0.3, "golpe", -16)])


@v.plano(5, "y es dulce por dentro: la naranja verde se abre y por dentro es naranja y jugosa")
def _(d):
    t = min(0.4, d * 0.3)
    return P(COCINA, [BG("bg_cocina"), PZ("mesa_cocina", 540, SC, 600, z=0.4),
                      *cambia("naranja_verde_sola", "naranja_verde_corte", 540, 1120, 560, t, t + 0.15, 0.5, keys=late(t + 0.15, 1, 0.08)),
                      brillo(540, 1120, 320, "#ffd27a", 0.4, 0.49, keys=[{"t": 0, "op": 0}, {"t": t + 0.15, "op": 1}])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(t + 0.1, d - 0.05, "DULCE", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(t, "mordisco", -14)])


@v.plano(10, "en los países tropicales: el huerto bajo un sol que aprieta, con palmeras")
def _(d):
    return P(DIA, huerto("bg_naranjal", PZ("naranjo_verde", 300, SN + 60, 700, z=0.45), PZ("naranjo_verde", 830, SN + 120, 620, z=0.46),
                         brillo(780, 260, 400, "#fff4c0", 0.4, 0.3, pulso=[0.1, 1.2])),
             cam(1.0, 1.06, (540, 1100), (540, 1000)), "corte", hud=[contexto(0.1, d - 0.05, "TRÓPICOS")], sfx=[(0.1, "brillo", -18)])


@v.plano(14, "cerca del ecuador: la Tierra gira y se dibuja la línea del ecuador")
def _(d):
    return P(["#02030a", "#0a1030"], [BG("bg_via_lactea"), OB("tierra_azul", 540, 1150, 760, z=0.45, keys=[{"t": 0, "rot": -6}, {"t": d, "rot": 6}]),
                                      flecha([[180, 1150], [900, 1150]], 0.1, min(0.6, d * 0.5), ORO, 12, punta=False, z=0.55)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "ECUADOR", "#141414", "#ffd23fe6", 130, y=600)], sfx=[(0.1, "trazo", -18)])


@v.plano(17, "muchas naranjas maduran verdes: el naranjo cargado de frutos verdes")
def _(d):
    return P(DIA, huerto("bg_naranjal", PZ("naranjo_verde", 540, SN + 80, 1000, z=0.45, keys=[{"t": 0, "rot": -1}, {"t": d, "rot": 1}]),
                         *[OB("naranja_verde_sola", x, y, 130, z=0.5, keys=aparece(0.1 + i * 0.1, 0.3)) for i, (x, y) in enumerate(((330, 1000), (720, 960), (520, 1180)))]),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "VERDES", "#141414", "#5dff8ae6", 130, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(21, "¿por qué?: el chico mira la naranja verde con cara de duda")
def _(d):
    return P(DIA, huerto("bg_naranjal", OB("cara_naranja_duda", 540, 1250, 900, z=0.5, keys=aparece(0.0, 0.3)),
                         OB("naranja_verde_sola", 840, 1300, 260, z=0.55, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 20}])),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.0, d - 0.02, "¿POR QUÉ?", "#ffffff", "#ff3df2e6", 130, y=560)], sfx=[(0.05, "pop", -16)])


@v.plano(23, "mientras crece: la naranja verde crece en la rama")
def _(d):
    return P(DIA, huerto("bg_naranjal", PZ("naranjo_verde", 540, SN + 300, 1500, z=0.4),
                         OB("naranja_verde", 560, 1150, 520, z=0.5, keys=[{"t": 0, "escala": 0.25}, {"t": d, "escala": 1.0, "ease": "salida"}])),
             cam(1.0, 1.05, (540, 1100)), "corte", sfx=[(0.1, "subida", -20)])


@v.plano(25, "la cáscara está llena de clorofila: la lupa enseña las células llenas de granitos verdes")
def _(d):
    return P(LUPA, lupa_fondo(OB("naranja_verde_sola", 260, 1500, 360, z=0.4), OB("cascara_verde", 580, 1080, 760, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": 0}, {"t": d, "rot": 6}]),
                              flecha([[330, 1380], [400, 1290]], 0.2, 0.5, LIMA, 8, z=0.55)),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.4, d - 0.05, "CLOROFILA", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.1, "brillo", -16)])


@v.plano(31, "el mismo pigmento verde de las hojas: hojas del naranjo de cerca con un anillo")
def _(d):
    return P(DIA, huerto("bg_naranjal", PZ("naranjo_verde", 540, SN + 520, 1900, z=0.45), senala(420, 1050, 0.2, d - 0.05, 180, LIMA)),
             cam(1.0, 1.06, (500, 1050)), "corte", hud=[cap(0.3, d - 0.05, "= HOJAS", "#141414", "#5dff8ae6", 130, y=560)], sfx=[(0.2, "ding", -18)])


@v.plano(38, "debajo ya hay otros pigmentos, naranjas y amarillos: la lupa se acerca a los granitos naranjas")
def _(d):
    return P(LUPA, lupa_fondo(OB("cascara_verde", 540, 1120, 980, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.1}]),
                              senala(470, 1090, 0.3, d - 0.05, 90, ORO), senala(700, 1240, 0.5, d - 0.05, 90, ORO)),
             cam(1.0, 1.06, (540, 1120)), "corte", hud=[cap(0.4, d - 0.05, "NARANJA Y AMARILLO", "#141414", "#ffd23fe6", 90, y=560)], sfx=[(0.3, "brillo", -18)])


@v.plano(49, "para que la clorofila se rompa: los granitos verdes desaparecen y la lupa se vuelve naranja")
def _(d):
    t0, t1 = min(0.3, d * 0.2), min(1.2, d * 0.7)
    return P(LUPA, lupa_fondo(*cambia("cascara_verde", "cascara_naranja", 540, 1120, 860, t0, t1, 0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": -6}])),
             cam(1.0, 1.05, (540, 1120)), "corte", hud=[cap(0.2, d - 0.05, "SE ROMPE", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(t0, "zap", -18)])


@v.plano(57, "hacen falta noches frescas: el huerto de noche, azul y con bruma, bajo la luna")
def _(d):
    return P(FRIA, huerto("bg_naranjal_fria", PZ("naranjo_verde", 540, SN + 80, 900, z=0.45),
                          {**brillo(240, 330, 220, "#e8eeff", 0.4, 0.2), "anim": {"pulso": [0.1, 1.5]}}),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[contexto(0.0, d - 0.03, "NOCHE FRESCA")], sfx=[(0.1, "brillo", -20)])


@v.plano(62, "de menos de unos quince grados: el termómetro baja")
def _(d):
    return P(FRIA, huerto("bg_naranjal_fria", OB("termometro", 540, 1150, 300, z=0.55, keys=aparece(0.0, 0.3)),
                          brillo(540, 1430, 160, "#4aa8ff", 0.5, 0.56)),
             cam(1.0, 1.04, (540, 1150)), "corte",
             hud=[contador(0.05, d - 0.03, 30, 15, max(0.4, d * 0.5), " °C", contar_prefijo="< ", miles=False, tam=130, color="#141414", capsula="#2ff3ffe6", y=560)],
             sfx=[(0.05, "tic", -18)])


@v.plano(65, "con el frío, el verde se apaga: la naranja verde se va volviendo naranja en la noche fresca")
def _(d):
    return P(FRIA, huerto("bg_naranjal_fria", *cambia("naranja_verde", "naranja", 540, 1150, 700, min(0.2, d * 0.15), d * 0.95, 0.5, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 4}]),
                          OB("copo_nieve", 860, 820, 110, z=0.35, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 45}])),
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "SE APAGA", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "brillo", -18)])


@v.plano(72, "y aparece el naranja: la naranja brilla, ya naranja")
def _(d):
    return P(FRIA, huerto("bg_naranjal_fria", OB("naranja", 540, 1150, 760, z=0.5, keys=late(0.1, 2, 0.08)), brillo(540, 1150, 480, "#ffb040", 0.45, 0.45)),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "¡NARANJA!", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.1, "ding", -16)])


@v.plano(76, "pero donde las noches siguen calurosas: huerto de noche cálida y el termómetro alto")
def _(d):
    return P(CALIDA, huerto("bg_naranjal_calida", PZ("naranjo_verde", 330, SN + 60, 760, z=0.45), OB("termometro", 820, 1150, 260, z=0.55, keys=late(0.3, 2, 0.06)),
                            brillo(820, 1400, 160, "#ff5a2a", 0.6, 0.56, pulso=[0.15, 0.5])),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[contexto(0.1, d - 0.05, "NOCHES CALUROSAS")], sfx=[(0.1, "subida", -20)])


@v.plano(82, "la cáscara se queda verde: la naranja intenta cambiar y sigue verde")
def _(d):
    return P(CALIDA, huerto("bg_naranjal_calida", OB("naranja_verde", 540, 1150, 720, z=0.5, keys=[{"t": 0, "rot": -3}, {"t": d * 0.5, "rot": 3}, {"t": d, "rot": -3}]),
                            OB("naranja", 540, 1150, 720, z=0.51, keys=[{"t": 0, "op": 0}, {"t": d * 0.3, "op": 0.35}, {"t": d * 0.6, "op": 0}])),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "SIGUE VERDE", "#141414", "#5dff8ae6", 120, y=560)], sfx=[(0.2, "zap", -20)])


@v.plano(87, "aunque el jugo ya esté listo: un vaso de jugo se llena junto a la media naranja verde")
def _(d):
    return P(COCINA, [BG("bg_cocina"), PZ("mesa_cocina", 540, SC, 600, z=0.4), OB("naranja_verde_corte", 330, 1180, 440, z=0.5),
                      PZ("vaso_jugo", 760, SC - 120, 520, z=0.52, keys=aparece(0.15, 0.35))],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "JUGO LISTO", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.15, "agua", -16)])


@v.plano(93, "¿y si se quedan en el árbol?: el naranjo con naranjas maduras")
def _(d):
    return P(DIA, huerto("bg_naranjal", PZ("naranjo_naranja", 540, SN + 80, 1000, z=0.45, keys=[{"t": 0, "rot": -1}, {"t": d, "rot": 1}])),
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "¿EN EL ÁRBOL?", "#ffffff", "#ff3df2e6", 110, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(100, "algunas naranjas maduras que siguen colgadas hasta el verano: el sol de verano cae sobre el naranjo")
def _(d):
    return P(DIA, huerto("bg_naranjal", PZ("naranjo_naranja", 540, SN + 300, 1500, z=0.45), OB("sol_verano", 820, 560, 300, z=0.3, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 25}]),
                         OB("calendario_hoja", 220, 640, 220, z=0.5, keys=aparece(0.2, 0.35))),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[contexto(0.2, d - 0.05, "VERANO")], sfx=[(0.2, "pop", -18)])


@v.plano(109, "vuelven a ponerse verdes: las naranjas del árbol pasan otra vez a verde")
def _(d):
    return P(DIA, huerto("bg_naranjal", *cambia("naranjo_naranja", "naranjo_verde", 540, 1050, 1300, min(0.2, d * 0.15), d * 0.85, 0.45)),
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.2, d - 0.05, "OTRA VEZ VERDES", "#141414", "#5dff8ae6", 100, y=560)], sfx=[(0.2, "brillo", -18)])


@v.plano(113, "para venderlas: un puesto de mercado con montones de naranjas verdes")
def _(d):
    return P(DIA, huerto("bg_naranjal", PZ("puesto_mercado", 540, SN + 60, 960, z=0.5, keys=aparece(0.0, 0.3))),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[contexto(0.1, d - 0.05, "MERCADO")], sfx=[(0.05, "pop", -18)])


@v.plano(117, "a veces las tratan con etileno: nubes de gas envuelven la caja de naranjas verdes")
def _(d):
    gas = [OB("gas_etileno", x, y, 560, z=0.55 + i * 0.01, keys=[{"t": 0, "op": 0, "x": x - 60}, {"t": 0.15 + i * 0.15, "op": 0}, {"t": 0.5 + i * 0.15, "op": 0.9}, {"t": d, "x": x + 60, "op": 0.9}])
           for i, (x, y) in enumerate(((330, 1050), (760, 1000), (540, 1250)))]
    return P(COCINA, [BG("bg_cocina"), PZ("caja_verdes", 540, SC, 520, z=0.5)] + gas,
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "ETILENO", "#141414", "#ffffffe6", 130, y=560)], sfx=[(0.15, "rumor", -18)])


@v.plano(121, "un gas que fabrican las propias plantas: del naranjo y de un plátano sale el mismo gas")
def _(d):
    return P(DIA, huerto("bg_naranjal", PZ("naranjo_verde", 330, SN + 60, 760, z=0.45), OB("platano", 800, 1250, 360, z=0.5, keys=aparece(0.1, 0.35)),
                         OB("gas_etileno", 360, 760, 420, z=0.55, keys=[{"t": 0, "op": 0, "y": 800}, {"t": 0.4, "op": 0.8}, {"t": d, "y": 700}]),
                         OB("gas_etileno", 800, 1080, 360, z=0.55, keys=[{"t": 0, "op": 0, "y": 1120}, {"t": 0.5, "op": 0.8}, {"t": d, "y": 1030}])),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.3, d - 0.05, "DE LAS PLANTAS", "#141414", "#5dff8ae6", 110, y=560)], sfx=[(0.2, "brillo", -18)])


@v.plano(128, "y el verde se va: la caja de naranjas verdes se vuelve naranja")
def _(d):
    return P(COCINA, [BG("bg_cocina"), *cambia("caja_verdes", "caja_naranjas", 540, 1250, 760, min(0.15, d * 0.1), d * 0.85, 0.5),
                      OB("gas_etileno", 540, 1000, 600, z=0.56, keys=[{"t": 0, "op": 0.8}, {"t": d, "op": 0, "y": 900}])],
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.2, d - 0.05, "SE VA", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.1, "brillo", -16)])


@v.plano(133, "el color no dice si está madura: la naranja verde y la naranja, lado a lado, con un igual")
def _(d):
    return P(DIA, huerto("bg_naranjal", OB("naranja_verde", 290, 1150, 460, z=0.5, keys=aparece(0.0, 0.3)), OB("naranja", 790, 1150, 460, z=0.5, keys=aparece(0.15, 0.3)),
                         flecha([[490, 1130], [590, 1130]], 0.4, 0.55, "#ffffff", 14, punta=False, z=0.55), flecha([[490, 1180], [590, 1180]], 0.45, 0.6, "#ffffff", 14, punta=False, z=0.55)),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "LAS DOS MADURAS", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.4, "ding", -16)])


@v.plano(140, "¿lo sabías? (bucle): la naranja verde rueda como al principio")
def _(d):
    return P(DIA, huerto("bg_naranjal", OB("naranja_verde_sola", 540, 1150, 820, z=0.5, keys=rueda(760, 560, 1150, d, -0.4)),
                         brillo(540, 1150, 500, "#fff4c0", 0.25, 0.45)),
             cam(1.25, 1.1, (600, 1150), (560, 1150)), "corte", hud=[cap(0.1, d - 0.05, "¿LO SABÍAS?", "#ffffff", "#ff3df2e6", 110, y=560)], sfx=[(0.1, "whoosh", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(46, "micro: los granitos naranjas esperan")(micro(LUPA, lambda d: lupa_fondo(OB("cascara_verde", 540, 1100, 1300, z=0.5, keys=late(0.0, 1, 0.05))), None, sfx="tic", foco=(520, 1100)))
v.plano(92, "micro: el jugo cae en el vaso")(micro(COCINA, lambda d: [BG("bg_cocina"), OB("vaso_jugo", 540, 1150, 520, z=0.5), OB("gota", 560, 820, 90, z=0.55, keys=cae(0.0, max(0.3, d * 0.8), 700, 980))], None, sfx="agua", foco=(540, 1100)))

v.plano(20, "micro: la naranja verde madura de cerca")(micro(DIA, lambda d: huerto("bg_naranjal", OB("naranja_verde", 540, 1150, 900, z=0.5, keys=late(0.0, 1, 0.06))), None, sfx="pop", foco=(540, 1150)))
# v.plano(63, "micro: quince grados")(micro(FRIA, lambda d: huerto("bg_naranjal_fria", OB("termometro", 540, 1150, 380, z=0.55)), "15 °C", cap_f="#2ff3ffe6", sfx="tic", foco=(540, 1150)))
v.plano(108, "micro: el sol de verano")(micro(DIA, lambda d: huerto("bg_naranjal", OB("sol_verano", 540, 1100, 600, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 20}])), None, sfx="brillo", foco=(540, 1100)))
golpes(v, n=2, deja=1.0, maximo=0.7)
partir(v, n=3)
v.construir("2026-12-09-banco-b-02-naranjas-verdes", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1292, "db": -13},
            claves=["naranja", "verde", "madura.", "dulce", "tropicales,", "ecuador,", "verdes.", "¿Por", "clorofila,", "hojas.", "naranjas", "amarillos,",
                    "rompa", "frescas,", "quince", "frío,", "apaga", "naranja.", "calurosas,", "jugo", "árbol?", "verano", "etileno,", "gas", "plantas,",
                    "color", "madura."],
            ep_extra={"sfx_bajo_voz": True})
