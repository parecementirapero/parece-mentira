"""03 · El tenedor fue un escándalo en Europa — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-i.
EXPERIMENTO del lote: gancho de pregunta («¿Escándalo por un tenedor?»).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210i as C  # noqa: E402
from comun_1210i import *  # noqa: E402,F401,F403
import ilus_1210i  # noqa: E402

SVG = ilus_1210i.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
SALON = ["#2a1a12", "#1a100a"]
TARDE = ["#3a5a9a", "#f6d0a0"]
VERDE = ["#3a5a4a", "#22382e"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"


def pincha(x, y, ancho, t0, t1, z=0.6, oro=True, rot=-20):
    """El tenedor baja en diagonal y se clava (con un rebote) en `t1`; sube un poco después."""
    n = "tenedor_oro" if oro else "tenedor_moderno"
    return OB(n, x, y, ancho, z=z, keys=[{"t": 0, "x": x + 160, "y": y - 420, "rot": rot}, {"t": t0, "x": x + 160, "y": y - 420, "rot": rot},
                                         {"t": t1, "x": x, "y": y, "rot": rot + 180 * 0, "ease": "entrada"}, {"t": t1 + 0.12, "y": y - 12, "ease": "salida"},
                                         {"t": t1 + 0.3, "y": y, "ease": "rebote"}])


@v.plano(0, "gancho: un tenedor de oro enorme baja y se clava en un muslo asado en el salón medieval, con un destello")
def _(d):
    t1 = min(0.55, d * 0.35)
    return P(SALON, [BG("bg_salon"), polvo("#ffcf8a", 36, sem=3), brillo(360, 600, 160, "#ffb060", 0.35, 0.08, pulso=[0.2, 0.5]), OB("mesa_banquete", 540, 1500, 1300, z=0.4),
                     OB("muslo", 520, 1330, 620, z=0.5, keys=arranque(520, 1330, d, "abajo", 120, 10)),
                     {**OB("tenedor_oro", 560, 900, 260, z=0.6, keys=[{"t": 0, "y": 640, "rot": -25, "escala": 1.1}, {"t": t1, "y": 900, "rot": -18, "escala": 1.0, "ease": "entrada"},
                                                                   {"t": t1 + 0.12, "y": 890, "ease": "salida"}, {"t": t1 + 0.3, "y": 900, "ease": "rebote"}, {"t": d, "rot": -12}])},
                     brillo(600, 1200, 220, "#ffe08a", 0.6, 0.61, keys=[{"t": 0, "op": 0.3}, {"t": t1, "op": 1}, {"t": t1 + 0.4, "op": 0.5}])],
             cam(1.12, 1.0, (540, 1150)), vineta=0.5, sfx=[(0.0, "whoosh", -14), (t1, "golpe", -12), (t1 + 0.05, "brillo", -18)])


@v.plano(4, "pues sí: un religioso del siglo XI frunce el ceño")
def _(d):
    return P(SALON, [BG("bg_salon"), polvo("#ffcf8a", 36, sem=3), brillo(360, 600, 160, "#ffb060", 0.35, 0.08, pulso=[0.2, 0.5]), OB("religioso", 540, 1250, 1100, z=0.5, keys=[{"t": 0, "escala": 1.06}, {"t": d, "escala": 1.0}] + tiembla(540, 1250, 0.1, 0.4, 6))],
             cam(1.0, 1.08, (540, 1100)), "corte", hud=[cap(0.0, d - 0.02, "SÍ", "#ffffff", "#ff3d3de6", 150, y=560)], sfx=[(0.05, "impacto", -16)])


@v.plano(6, "hace unos mil años, en Europa casi todos comían: el banquete medieval con las antorchas y la mesa llena")
def _(d):
    s = C.SUELO["bg_salon"]
    return P(SALON, [BG("bg_salon"), polvo("#ffcf8a", 36, sem=3), brillo(360, 600, 160, "#ffb060", 0.35, 0.08, pulso=[0.2, 0.5]), OB("mesa_banquete", 540, s - 180, 1150, z=0.5, keys=aparece(0.0, 0.35)),
                     brillo(360, 600, 200, "#ffb060", 0.5, 0.1, pulso=[0.2, 0.5]), brillo(720, 600, 200, "#ffb060", 0.5, 0.1, pulso=[0.2, 0.6])],
             cam(1.0, 1.06, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 1000, max(0.6, d * 0.5), " AÑOS", contar_prefijo="≈", tam=110, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.1, "tictac", -22, {"dur": 0.8})])


@v.plano(14, "con los dedos: una mano agarra el muslo y lo levanta")
def _(d):
    return P(SALON, [BG("bg_salon"), polvo("#ffcf8a", 36, sem=3), brillo(360, 600, 160, "#ffb060", 0.35, 0.08, pulso=[0.2, 0.5]), OB("mano_dedos", 540, 1200, 620, z=0.55, keys=[{"t": 0, "y": 1500}, {"t": max(0.3, d * 0.4), "y": 1200, "ease": "salida"}, {"t": d, "y": 1170}]),
                     OB("muslo", 560, 1040, 520, z=0.6, keys=[{"t": 0, "y": 1350}, {"t": max(0.3, d * 0.4), "y": 1040, "ease": "salida"}, {"t": d, "y": 1010, "rot": -8}])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "CON LOS DEDOS", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.1, "mordisco", -18)])


@v.plano(18, "y un cuchillo: el cuchillo cae y se clava en la mesa")
def _(d):
    s = C.SUELO["bg_salon"]
    return P(SALON, [BG("bg_salon"), polvo("#ffcf8a", 36, sem=3), brillo(360, 600, 160, "#ffb060", 0.35, 0.08, pulso=[0.2, 0.5]), OB("mesa_banquete", 540, s - 180, 1150, z=0.45),
                     OB("cuchillo", 560, 1120, 220, z=0.6, keys=[{"t": 0, "y": 600, "rot": 180}, {"t": max(0.3, d * 0.4), "y": 1120, "rot": 190, "ease": "entrada"}] + tiembla(560, 1120, max(0.3, d * 0.4), max(0.3, d * 0.4) + 0.3, 4))],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "CUCHILLO", "#ffffff", "#c0392be6", 110, y=560)], sfx=[(max(0.3, d * 0.4), "golpe", -14)])


@v.plano(21, "hacia el año mil cuatro: un canal de Venecia al atardecer y el año que corre")
def _(d):
    return P(TARDE, [BG("bg_venecia"), polvo("#fff0c8", 30, sem=5), brillo(540, 900, 300, "#fff0c8", 0.5, 0.1, pulso=[0.1, 1.0])],
             cam(1.0, 1.08, (540, 1100), (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 900, 1004, max(0.5, d * 0.6), "", miles=False, contar_prefijo="≈", tam=130, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.1, "agua", -22)])


@v.plano(26, "una noble bizantina: la noble con su corona de perlas aparece en el canal")
def _(d):
    return P(TARDE, [BG("bg_venecia"), polvo("#fff0c8", 30, sem=5), OB("noble", 540, 1260, 1100, z=0.5, keys=arranque(540, 1260, d, "abajo", 200, 20)),
                     brillo(540, 900, 200, "#ffe08a", 0.4, 0.49, pulso=[0.15, 0.6])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.0, d - 0.05, "NOBLE BIZANTINA", "#141414", "#ffd23fe6", 96, y=560)], sfx=[(0.1, "brillo", -18)])


@v.plano(29, "se casó con el hijo del gobernante de Venecia: flecha desde el este hasta el canal y anillo dorado")
def _(d):
    return P(TARDE, [BG("bg_venecia"), polvo("#fff0c8", 30, sem=5), OB("noble", 380, 1300, 760, z=0.5, keys=[{"t": 0, "x": 460}, {"t": d, "x": 380, "ease": "suave"}]),
                     flecha([[1040, 760], [860, 900], [700, 1000]], 0.15, max(0.5, d * 0.5), ORO, 10, disc=[20, 14], z=0.6), senala(720, 1020, 0.5, d - 0.05, 90, ORO)],
             cam(1.0, 1.05, (560, 1100)), "corte",
             hud=[cap(0.1, d - 0.05, "VENECIA", "#141414", "#ffd23fe6", 120, y=560), rotulo(0.4, d - 0.05, "BODA", tam=60, color="#ffffff", capsula="#c0392be6", y=690)],
             sfx=[(0.1, "trazo", -20), (0.5, "ding", -18)])


@v.plano(38, "y allí comía con algo nunca visto: la noble come en la mesa, y algo brilla en su mano")
def _(d):
    return P(SALON, [BG("bg_salon"), polvo("#ffcf8a", 36, sem=3), brillo(360, 600, 160, "#ffb060", 0.35, 0.08, pulso=[0.2, 0.5]), OB("noble_come", 540, 1230, 1050, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                     OB("mesa_banquete", 540, 1560, 1300, z=0.55), brillo(820, 1320, 160, "#fff2a8", 0.7, 0.6, pulso=[0.3, 0.4])],
             cam(1.0, 1.06, (540, 1200)), "corte", hud=[cap(0.1, d - 0.05, "¿QUÉ ES ESO?", "#141414", "#ff3df2e6", 110, y=560)], sfx=[(0.2, "brillo", -18)])


@v.plano(45, "un tenedor de oro de dos dientes: el tenedor gira despacio con destellos sobre fondo oscuro")
def _(d):
    return P(SALON, [BG("bg_salon"), polvo("#ffcf8a", 36, sem=3), brillo(360, 600, 160, "#ffb060", 0.35, 0.08, pulso=[0.2, 0.5]), brillo(540, 1150, 420, "#ffe08a", 0.5, 0.3, pulso=[0.15, 0.6]),
                     OB("tenedor_oro", 540, 1150, 300, z=0.55, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": -15}, {"t": d, "rot": 15, "ease": "suave"}]),
                     OB("destello", 470, 760, 220, z=0.6, keys=[{"t": 0, "op": 0}, {"t": 0.4, "op": 1, "rot": 0}, {"t": d, "op": 0.4, "rot": 90}])],
             cam(1.0, 1.08, (540, 1100)), "corte", hud=[cap(0.0, d - 0.05, "TENEDOR DE ORO", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.1, "brillo", -16), (0.4, "ding", -18)])


@v.plano(52, "los religiosos lo vieron como un lujo vanidoso: el religioso frunce el ceño y el tenedor brilla delante")
def _(d):
    return P(SALON, [BG("bg_taller_roma"), polvo("#ffcf8a", 36, sem=3), brillo(360, 600, 160, "#ffb060", 0.35, 0.08, pulso=[0.2, 0.5]), OB("religioso", 540, 1250, 1100, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.05}]),
                     OB("tenedor_oro", 860, 1250, 170, z=0.6, keys=[{"t": 0, "rot": 20}, {"t": d, "rot": -10}]), brillo(860, 1100, 120, "#fff2a8", 0.5, 0.59, pulso=[0.2, 0.4])],
             cam(1.0, 1.06, (600, 1150)), "corte", hud=[cap(0.1, d - 0.05, "LUJO VANIDOSO", "#ffffff", "#c0392be6", 100, y=560)], sfx=[(0.1, "senal", -20)])


@v.plano(60, "uno llegó a decir que Dios ya nos había dado tenedores: el religioso habla con el dedo de la vela encendida detrás")
def _(d):
    return P(SALON, [BG("bg_taller_roma"), polvo("#ffcf8a", 36, sem=3), brillo(360, 600, 160, "#ffb060", 0.35, 0.08, pulso=[0.2, 0.5]), OB("religioso_habla", 540, 1250, 1100, z=0.5, keys=[{"t": 0, "rot": -2}, {"t": d * 0.5, "rot": 2, "ease": "suave"}, {"t": d, "rot": -1, "ease": "suave"}]),
                     OB("vela_a", 870, 1150, 220, z=0.45), brillo(870, 1000, 160, "#ffb060", 0.6, 0.44, pulso=[0.2, 0.5])],
             cam(1.0, 1.06, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "DIOS NOS DIO TENEDORES", "#141414", "#ffd23fe6", 76, y=560)],
             sfx=[(0.1, "pop", -20)])


@v.plano(70, "los dedos: una mano abierta sube con los dedos hacia arriba")
def _(d):
    return P(SALON, [BG("bg_salon"), polvo("#ffcf8a", 36, sem=3), brillo(360, 600, 160, "#ffb060", 0.35, 0.08, pulso=[0.2, 0.5]), OB("mano_dedos", 540, 1150, 760, z=0.55, keys=[{"t": 0, "y": 1500, "rot": -10}, {"t": max(0.3, d * 0.4), "y": 1150, "rot": 0, "ease": "elastico"}]),
                     brillo(540, 1000, 300, "#ffe08a", 0.4, 0.5)],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.05, d - 0.05, "LOS DEDOS", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.1, "pop", -16)])


@v.plano(73, "ella murió de peste pocos años después: la vela se consume y se apaga en el salón oscuro")
def _(d):
    t = max(0.6, d * 0.6)
    return P(SALON, [BG("bg_salon"), polvo("#ffcf8a", 36, sem=3)] + flip(["vela_a", "vela_b"], t, 8, base=lambda n: OB(n, 540, 1200, 360, z=0.5, keys=[{"t": 0, "op": 1}]))
             + [brillo(540, 960, 260, "#ffb060", 0.6, 0.45, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.1, d - 0.05, "PESTE", "#ffffff", "#2a2a40e6", 120, y=560)], sfx=[(t, "roce", -20)], energia=0.3)


@v.plano(80, "y medio siglo más tarde un santo lo contó: el religioso escribe en un pergamino")
def _(d):
    return P(SALON, [BG("bg_taller_roma"), polvo("#ffcf8a", 36, sem=3), brillo(360, 600, 160, "#ffb060", 0.35, 0.08, pulso=[0.2, 0.5]), OB("religioso", 360, 1250, 900, z=0.45),
                     OB("pergamino", 760, 1220, 480, z=0.55, keys=aparece(0.1, 0.3) + [{"t": 0.4, "rot": 4}, {"t": d, "rot": 0}])],
             cam(1.0, 1.05, (560, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 50, max(0.5, d * 0.5), " AÑOS", contar_prefijo="+", tam=110, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.2, "roce", -20), (0.6, "trazo", -22)])


@v.plano(89, "como un castigo por sus caprichos: el tenedor de oro se tacha en rojo")
def _(d):
    return P(SALON, [BG("bg_salon"), polvo("#ffcf8a", 36, sem=3), brillo(360, 600, 160, "#ffb060", 0.35, 0.08, pulso=[0.2, 0.5]), OB("tenedor_oro", 540, 1150, 300, z=0.5, keys=[{"t": 0, "rot": 10}, {"t": d, "rot": -6}])] + tacha(540, 1150, 0.3, 260),
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "¿CASTIGO?", "#ffffff", "#ff3d3de6", 120, y=560)], sfx=[(0.3, "golpe", -16)], energia=0.6)


@v.plano(95, "¿y cuánto tardó en llegar a tu mesa?: una mesa de hoy con su tenedor; el tenedor de oro entra volando")
def _(d):
    s = C.SUELO["bg_cocina"]
    return P(["#f6eee0", "#d8c8a8"], [BG("bg_cocina"), OB("mesa_moderna", 540, s - 160, 1080, z=0.45),
                                      OB("tenedor_oro", 560, 1100, 200, z=0.55, keys=lanza(0.1, max(0.5, d * 0.5), (-200, 800), (560, 1100)) + [{"t": 0, "rot": 60}, {"t": max(0.5, d * 0.5), "rot": 0}])],
             cam(1.0, 1.05, (540, 1200)), "corte", hud=[cap(0.1, d - 0.05, "¿CUÁNTO TARDÓ?", "#141414", "#ff3df2e6", 100, y=560)], sfx=[(0.1, "whoosh", -16)])


@v.plano(104, "en Italia se extendió poco a poco: una calle italiana y tenedores que van apareciendo")
def _(d):
    els = [BG("bg_calle_roma")]
    for i in range(7):
        x = 160 + i * 127
        ti = -0.2 if i < 2 else 0.1 + (i - 2) * min(0.18, d / 9)
        els.append(OB("tenedor_oro" if i < 3 else "tenedor_moderno", x, 1180, 150, z=0.5, keys=[{"t": 0, "op": 1 if ti < 0 else 0, "y": 1180 if ti < 0 else 1300}] + ([] if ti < 0 else [{"t": ti, "op": 0, "y": 1300}, {"t": ti + 0.2, "op": 1, "y": 1180, "ease": "salida"}])))
    return P(["#5aa8e0", "#d8b890"], els, cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.1, d - 0.05, "ITALIA", "#141414", "#5dff8ae6", 120, y=560)],
             sfx=[(0.2, "pop", -22), (0.5, "pop", -22), (0.8, "pop", -22)])


@v.plano(111, "en Inglaterra, en mil seiscientos ocho, un viajero lo trajo de Italia: el viajero con gorguera enseña el tenedor")
def _(d):
    return P(OSC, [BG("bg_estudio_1800"), polvo("#fff1c8", 30, sem=7), OB("viajero", 480, 1260, 1050, z=0.5, keys=arranque(480, 1260, d, "izquierda", 160, 20)),
                   OB("tenedor_moderno", 860, 1150, 170, z=0.6, keys=[{"t": 0, "rot": 25}, {"t": d * 0.5, "rot": -10, "ease": "suave"}, {"t": d, "rot": 10, "ease": "suave"}]),
                   brillo(860, 900, 120, "#ffffff", 0.5, 0.59, pulso=[0.2, 0.5])],
             cam(1.0, 1.05, (560, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 1500, 1608, max(0.6, d * 0.4), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=560),
                  rotulo(0.3, d - 0.05, "INGLATERRA", tam=60, color="#ffffff", capsula="#c0392be6", y=690)],
             sfx=[(0.1, "tic", -20), (0.4, "brillo", -20)])


@v.plano(123, "y se burlaron de él: dos vecinos de 1600 se ríen a carcajadas")
def _(d):
    return P(OSC, [BG("bg_estudio_1800"), polvo("#fff1c8", 30, sem=7), OB("burlon_1", 300, 1280, 820, z=0.5, keys=tiembla(300, 1280, 0.1, d, 6, 0.09)),
                   OB("burlon_2", 790, 1300, 820, z=0.52, keys=tiembla(790, 1300, 0.15, d, 6, 0.1))],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.05, d - 0.05, "SE BURLARON", "#141414", "#ff3df2e6", 110, y=560)], sfx=[(0.1, "pop", -18)])


@v.plano(128, "no se volvió normal en casi toda Europa hasta el siglo XVIII: un comedor elegante con la mesa puesta y el tenedor de cuatro dientes")
def _(d):
    s = C.SUELO["bg_comedor"]
    return P(VERDE, [BG("bg_comedor"), polvo("#fff4dc", 30, sem=9), OB("mesa_moderna", 540, s - 120, 1150, z=0.5, keys=aparece(0.0, 0.35)),
                     OB("tenedor_moderno", 300, 1180, 160, z=0.6, keys=cae(0.3, 0.8, 700, 1180)), brillo(540, 680, 300, "#fff4dc", 0.4, 0.1, pulso=[0.1, 1.0])],
             cam(1.0, 1.06, (540, 1200)), "corte",
             hud=[cap(0.1, d - 0.05, "SIGLO XVIII", "#141414", "#ffd23fe6", 120, y=560), rotulo(0.4, d - 0.05, "CASI TODA EUROPA", tam=58, color="#ffffff", capsula="#c0392be6", y=690)],
             sfx=[(0.6, "ding", -18)])


@v.plano(140, "¿tú lo habrías usado? (bucle): el tenedor de oro vuelve a clavarse en el muslo")
def _(d):
    t1 = min(0.5, d * 0.35)
    return P(SALON, [BG("bg_salon"), polvo("#ffcf8a", 36, sem=3), brillo(360, 600, 160, "#ffb060", 0.35, 0.08, pulso=[0.2, 0.5]), OB("mesa_banquete", 540, 1500, 1300, z=0.4), OB("muslo", 520, 1330, 620, z=0.5),
                     OB("tenedor_oro", 560, 900, 260, z=0.6, keys=[{"t": 0, "y": 640, "rot": -25}, {"t": t1, "y": 900, "rot": -18, "ease": "entrada"}, {"t": d, "rot": -12}]),
                     brillo(600, 1200, 220, "#ffe08a", 0.6, 0.61, keys=[{"t": 0, "op": 0.3}, {"t": t1, "op": 1}])],
             cam(1.0, 1.1, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "¿Y TÚ?", "#141414", "#ff3df2e6", 130, y=560)], sfx=[(t1, "golpe", -14)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(50, "micro: los dos dientes de oro de cerca")(micro(SALON, lambda d: [BG("bg_salon"), polvo("#ffcf8a", 36, sem=3), brillo(360, 600, 160, "#ffb060", 0.35, 0.08, pulso=[0.2, 0.5]), OB("tenedor_oro", 540, 1500, 700, z=0.5, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 4}]),
                                                                             brillo(540, 900, 200, "#ffe08a", 0.6, 0.55, pulso=[0.2, 0.3])], "2 DIENTES", sfx="ding", foco=(540, 1000)))
v.plano(103, "micro: siglos (el reloj de arena gira)")(micro(OSC, lambda d: [BG("bg_estudio_1800"), polvo("#fff1c8", 30, sem=7), OB("reloj_arena_a", 540, 1150, 480, z=0.5, keys=[{"t": 0, "rot": 180}, {"t": min(0.4, d * 0.8), "rot": 0, "ease": "rebote"}]),
                                                                            brillo(540, 1150, 200, "#fff0c8", 0.4, 0.45)], "SIGLOS", sfx="tictac", foco=(540, 1150)))

golpes(v, n=8, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-i-03-tenedor-escandalo", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1212, "db": -13},
            claves=["Escándalo", "tenedor", "mil", "Europa", "dedos", "cuchillo", "cuatro", "noble", "bizantina", "Venecia", "nunca", "visto",
                    "oro", "dos", "dientes", "religiosos", "lujo", "vanidoso", "Dios", "tenedores", "peste", "medio", "siglo", "santo", "castigo",
                    "mesa", "Siglos", "Italia", "Inglaterra", "seiscientos", "burlaron", "normal", "dieciocho", "usado"],
            ep_extra={"sfx_bajo_voz": True})
