"""03 · Las zanahorias eran moradas y amarillas (Afganistán; año mil en el Mediterráneo; la naranja se populariza en los Países Bajos en el
siglo XVII; Hoorn; la «casa de Orange», sin pruebas; betacaroteno) — método denso, estilo del vídeo largo. EXPERIMENTO: gancho de contraste.
Lote 2026-12-10-banco-k. Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210k as C  # noqa: E402
from comun_1210k import *  # noqa: E402,F401,F403
import ilus_1210k  # noqa: E402

AMB = ("#fff1c8", (300, 600))

_P = P


def P(fondo, els, *a, **k):
    """P con ambiente: polvo de luz que deriva y una luz suave (capas de fondo que se mueven en todos los planos)."""
    return _P(fondo, list(els) + [polvo(AMB[0], 22, sem=len(els) + 3), brillo(AMB[1][0], AMB[1][1], 520, AMB[0], 0.18, 0.08, pulso=[0.1, 3.0])], *a, **k)

SVG = ilus_1210k.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
CALIDO = ["#2a1a10", "#120a06"]
NEGRO = ["#0b0f24", "#1b1340"]
CIELO = ["#5a8ac8", "#2a4a1a"]
CIAN, MAG, LIMA, ORO, ROJO, NAR = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d", "#ff8a1e"
PO = C.SUELO["bg_polder"]
VA = C.SUELO["bg_valle_seco"]


def zan(col, x, y, ancho=300, z=0.5, keys=None, **k):
    """Zanahoria (lienzo 340×1100): (x, y) = centro del lienzo."""
    return OB(f"zanahoria_{col}", x, y, ancho, z=z, keys=keys, **k)


def molino(x, suelo, alto, z=0.4, giro=40):
    s = alto / 1100
    top = suelo - alto + 25 * s
    return [PZ("molino_torre", x, suelo, alto, z=z), OB("molino_aspas", x, top + 300 * s, 900 * s * 1.05, z=z + 0.01, anim={"girar": giro})]


def cambia(a, b, t, x, y, ancho, z=0.5, keys=None):
    """Zanahoria de color `a` que en seco pasa a `b` en el instante t (con destello)."""
    k = keys or []
    return [zan(a, x, y, ancho, z, list(k) + [{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.01, "op": 0}]),
            zan(b, x, y, ancho, z + 0.01, list(k) + [{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.01, "op": 1}]),
            brillo(x, y + ancho * 0.3, ancho * 1.4, "#ffffff", 0.9, z + 0.02, keys=[{"t": 0, "op": 0}, {"t": t - 0.02, "op": 0}, {"t": t, "op": 1}, {"t": t + 0.25, "op": 0}])]


@v.plano(0, "gancho de contraste: una zanahoria naranja enorme cae girando y, de golpe, se vuelve morada")
def _(d):
    t = min(0.55, d * 0.35)
    return P(CALIDO, [BG("bg_cocina"), brillo(540, 1100, 520, "#fff1d8", 0.35, 0.1)] +
             cambia("naranja", "morada", t, 540, 1000, 500, 0.5, keys=arranque(540, 1000, d, "arriba", 320, 20) + [{"t": 0, "rot": -30}, {"t": 0.4, "rot": -12}, {"t": d, "rot": -4}]),
             cam(1.05, 1.12, (540, 1100)), vineta=0.5, hud=[BANDA()], sfx=[(0.0, "whoosh", -14), (t, "zap", -12), (t + 0.05, "brillo", -16)])


@v.plano(3, "la zanahoria naranja que conoces es bastante nueva: la naranja de hoy, sobre la mesa, junto a la morada que se desvanece")
def _(d):
    return P(CALIDO, [BG("bg_cocina"), OB("mesa_cocina", 540, 1500, 1000, z=0.35),
                      zan("morada", 560, 1010, 260, 0.45, keys=[{"t": 0, "op": 1, "rot": -84}, {"t": d, "op": 0.35, "rot": -84}]),
                      zan("naranja", 520, 1050, 280, 0.5, keys=cae(0.0, 0.4, 700, 1050) + [{"t": 0, "rot": -96}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[BANDA(), contexto(0.2, d - 0.05, "HOY"), cap(0.15, d - 0.05, "BASTANTE NUEVA", "#141414", "#ffd23fe6", 100, y=600)],
             sfx=[(0.35, "golpe", -18)])


@v.plano(11, "las primeras zanahorias de cultivo: en un valle seco de montaña, un manojo morado y amarillo brota de la tierra")
def _(d):
    return P(CIELO, [BG("bg_valle_seco"), OB("manojo_viejo", 540, 1250, 620, z=0.5, keys=[{"t": 0, "y": 1500, "op": 0}, {"t": 0.1, "op": 1}, {"t": max(0.5, d * 0.5), "y": 1250, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.2, d - 0.05, "LAS PRIMERAS", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "whoosh", -20)])


@v.plano(16, "salieron de la zona de Afganistán: la cámara sube a las montañas y un anillo marca el valle")
def _(d):
    return P(CIELO, [BG("bg_valle_seco"), senala(560, 900, 0.2, d - 0.05, 200, ORO)],
             cam(1.0, 1.1, (540, 900)), "corte", hud=[contexto(0.1, d - 0.05, "ASIA CENTRAL"), cap(0.3, d - 0.05, "AFGANISTÁN", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.2, "ding", -18)])


@v.plano(22, "y eran moradas o amarillas: una morada y una amarilla saltan al primer plano")
def _(d):
    return P(CIELO, [BG("bg_valle_seco"), zan("morada", 340, 1000, 300, 0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": -8}, {"t": d, "rot": -12}]),
                     zan("amarilla", 740, 1000, 300, 0.5, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 0}] + aparece(0.3, 0.3) + [{"t": 0.6, "rot": 8}, {"t": d, "rot": 12}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "MORADAS O AMARILLAS", "#141414", "#ff3df2e6", 84, y=600)], sfx=[(0.05, "pop", -18), (0.35, "pop", -18)])


@v.plano(27, "hacia el año mil: un barco de vela cruza el mar con su carga")
def _(d):
    return P(CIELO, [BG("bg_mar_abierto"), OB("barco_griego", 540, 1000, 760, z=0.5, keys=[{"t": 0, "x": 760}, {"t": d, "x": 440}] + flota(d, 10, 1000, 1.4)),
                     OB("manojo_viejo", 560, 940, 160, z=0.51, keys=[{"t": 0, "x": 780}, {"t": d, "x": 460}] + flota(d, 10, 940, 1.4))],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 800, 1000, max(0.5, d * 0.5), "", contar_prefijo="AÑO ", miles=False, tam=120, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.1, "agua", -20), (0.4, "ola", -22)])


@v.plano(33, "llegaban al Mediterráneo: el barco de cerca, la ola y las zanahorias a bordo")
def _(d):
    return P(CIELO, [BG("bg_mar_abierto"), OB("barco_griego", 540, 1050, 1100, z=0.5, keys=flota(d, 14, 1050, 1.2) + [{"t": 0, "rot": -3}, {"t": d, "rot": 3}]),
                     OB("manojo_viejo", 520, 940, 240, z=0.51, keys=flota(d, 14, 940, 1.2))],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.03, d - 0.02, "MEDITERRÁNEO", "#141414", "#2ff3ffe6", 100, y=600)], sfx=[(0.2, "ola", -20)])


@v.plano(35, "y siglos después: el reloj de arena da la vuelta")
def _(d):
    return P(NEGRO, [BG("bg_cerebro"), OB("reloj_arena_a", 540, 1050, 380, z=0.55, keys=[{"t": 0, "rot": 180}, {"t": min(0.5, d * 0.5), "rot": 0, "ease": "rebote"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.05, d - 0.03, "SIGLOS", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(0.1, "whoosh", -18), (0.45, "tic", -16)])


@v.plano(38, "a Europa: un campo con su granja y zanahorias en fila")
def _(d):
    els = [BG("bg_granja")]
    for i, (x, c) in enumerate(((220, "morada"), (440, "amarilla"), (660, "morada"), (880, "amarilla"))):
        els.append(zan(c, x, 1150, 200, 0.5 + i * 0.01, keys=[{"t": 0, "y": 1350, "op": 0}, {"t": 0.05 + i * 0.08, "op": 1}, {"t": 0.35 + i * 0.08, "y": 1150, "ease": "rebote"}]))
    return P(CIELO, els, cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.03, d - 0.02, "EUROPA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.1, "pop", -20), (0.3, "pop", -20)])


@v.plano(42, "y a China: amanecer de montañas y un manojo que asoma")
def _(d):
    return P(CIELO, [BG("bg_amanecer"), OB("manojo_viejo", 540, 1200, 560, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": 0}, {"t": d, "rot": 5}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.03, d - 0.02, "CHINA", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(43, "¿y la naranja?: una zanahoria naranja gira sola en la oscuridad")
def _(d):
    return P(NEGRO, [BG("bg_cerebro"), brillo(540, 1100, 400, NAR, 0.6, 0.4, pulso=[0.3, 0.6]),
                     zan("naranja", 540, 1000, 340, 0.5, keys=[{"t": 0, "rot": -40, "escala": 0.9}, {"t": d, "rot": 20, "escala": 1.05}])],
             cam(1.0, 1.06, (540, 1100)), "corte", hud=[cap(0.04, d - 0.03, "¿LA NARANJA?", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(46, "se hizo popular en los Países Bajos: llanura con canales y un molino que gira")
def _(d):
    return P(CIELO, [BG("bg_polder")] + molino(760, PO + 60, 900, 0.45) + [zan("naranja", 280, 1150, 220, 0.5, keys=aparece(0.3, 0.3))],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "PAÍSES BAJOS", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "whoosh", -20), (0.3, "rumor", -22)])


@v.plano(53, "en el siglo diecisiete: el molino de cerca y una caja de zanahorias naranjas que cae")
def _(d):
    return P(CIELO, [BG("bg_polder")] + molino(300, PO + 100, 1100, 0.4, 60) + [OB("caja_zanahorias", 700, 1350, 620, z=0.55, keys=cae(0.05, 0.45, 900, 1350))],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "SIGLO XVII", "#141414", "#ff8a1ee6", 120, y=600)], sfx=[(0.4, "golpe", -16)])


@v.plano(57, "los agricultores fueron eligiendo las zanahorias amarillas: un agricultor levanta una amarilla y la mira")
def _(d):
    return P(CIELO, [BG("bg_polder"), PZ("agricultor_a", 540, PO + 260, 950, z=0.5, keys=aparece(0.0, 0.3))] + molino(170, PO - 40, 520, 0.3),
             cam(1.0, 1.05, (600, 1050)), "corte", hud=[cap(0.15, d - 0.05, "ELIGEN", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.2, "pop", -20)])


@v.plano(63, "más anaranjadas: la zanahoria que levanta pasa a naranja")
def _(d):
    t = max(0.3, d * 0.3)
    return P(CIELO, [BG("bg_polder")] + molino(170, PO - 40, 520, 0.3) +
             [PZ("agricultor_a", 540, PO + 260, 950, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 1}, {"t": t + 0.01, "op": 0}]),
              PZ("agricultor_b", 540, PO + 260, 950, z=0.51, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0}, {"t": t + 0.01, "op": 1}]),
              brillo(735, 900, 200, NAR, 0.8, 0.55, keys=[{"t": 0, "op": 0}, {"t": t, "op": 1}, {"t": d, "op": 0.4}])],
             cam(1.12, 1.2, (640, 1050)), "corte", hud=[cap(0.15, d - 0.05, "MÁS NARANJAS", "#141414", "#ff8a1ee6", 110, y=600)], sfx=[(t, "brillo", -16)])


@v.plano(66, "cosecha tras cosecha: tres zanahorias en fila, cada una más naranja")
def _(d):
    els = [BG("bg_polder")]
    for i, x in enumerate((220, 540, 860)):
        ti = 0.1 + i * min(0.3, d / 5)
        els += [zan("amarilla", x, 1050, 260, 0.5, keys=aparece(ti, 0.25)),
                zan("naranja", x, 1050, 260, 0.51, keys=[{"t": 0, "op": 0}, {"t": ti + 0.2, "op": 0}, {"t": ti + 0.5, "op": 0.35 + i * 0.32}])]
    els.append(flecha([[200, 1560], [880, 1560]], 0.2, max(0.6, d * 0.8), NAR, 10, z=0.6))
    return P(CIELO, els, cam(1.0, 1.04, (540, 1100)), "corte", hud=[cap(0.02, d - 0.02, "COSECHA TRAS COSECHA", "#141414", "#ffd23fe6", 84, y=600)],
             sfx=[(0.1, "pop", -20), (0.4, "pop", -20), (0.7, "pop", -20)])


@v.plano(69, "una de las más famosas: una caja de zanahorias naranjas brilla en el centro")
def _(d):
    return P(CIELO, [BG("bg_granja"), OB("caja_zanahorias", 540, 1200, 840, z=0.5, keys=cae(0.0, 0.4, 900, 1200)), brillo(540, 1050, 420, ORO, 0.5, 0.45, pulso=[0.3, 0.6])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "LA MÁS FAMOSA", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.35, "golpe", -18)])


@v.plano(77, "salió de la ciudad holandesa de Hoorn: molinos y canales al atardecer, un anillo marca la ciudad")
def _(d):
    return P(CIELO, [BG("bg_polder")] + molino(300, PO - 200, 600, 0.4) + molino(760, PO - 120, 760, 0.42, 30) + [senala(540, 1060, 0.2, d - 0.05, 150, ORO)],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[contexto(0.1, d - 0.05, "CIUDAD HOLANDESA"), cap(0.3, d - 0.05, "HOORN", "#141414", "#ff8a1ee6", 130, y=600)],
             sfx=[(0.3, "ding", -18)])


@v.plano(81, "y de ahí vienen casi todas las de hoy: llueven zanahorias naranjas")
def _(d):
    els = [BG("bg_cocina"), OB("mesa_cocina", 540, 1500, 1000, z=0.35)]
    for i, (x, r) in enumerate(((200, -30), (380, 20), (560, -10), (740, 30), (900, -20), (300, 60), (650, -50))):
        ti = 0.05 + i * min(0.15, d / 10)
        els.append(zan("naranja", x, 1060 - (i % 3) * 30, 200, 0.5 + i * 0.01, keys=cae(ti, ti + 0.4, 300, 1060 - (i % 3) * 30) + [{"t": 0, "op": 0, "rot": 90 + r * 0.3 if i % 2 else -90 + r * 0.3}, {"t": ti, "op": 1}]))
    return P(CALIDO, els, cam(1.0, 1.04, (540, 1050)), "corte", hud=[BANDA(), cap(0.2, d - 0.05, "CASI TODAS", "#141414", "#ff8a1ee6", 120, y=600)],
             sfx=[(0.3, "golpe", -20), (0.6, "golpe", -20), (0.9, "golpe", -20)])


@v.plano(90, "¿fue un homenaje a la familia real de Orange?: una corona dorada baja sobre una zanahoria naranja")
def _(d):
    t = max(0.6, d * 0.5)
    return P(NEGRO, [BG("bg_cerebro"), brillo(540, 1000, 420, ORO, 0.5, 0.4, pulso=[0.3, 0.6]), zan("naranja", 540, 1100, 320, 0.5),
                     OB("corona", 540, 700, 360, z=0.55, keys=[{"t": 0, "y": 300}, {"t": t, "y": 720, "ease": "bote"}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "¿UN HOMENAJE?", "#141414", "#ffd23fe6", 100, y=560), contexto(0.6, d - 0.05, "CASA DE ORANGE")],
             sfx=[(0.1, "whoosh", -18), (t, "ding", -16)])


@v.plano(99, "es la historia que más se cuenta: el pergamino se abre y la corona flota encima")
def _(d):
    return P(CALIDO, [BG("bg_estudio_1800"), OB("pergamino", 540, 1100, 560, z=0.5, keys=aparece(0.0, 0.3)),
                      OB("corona", 540, 720, 240, z=0.55, keys=flota(d, 12, 720, 1.4))],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "LA MÁS CONTADA", "#141414", "#ffd23fe6", 100, y=600)], sfx=[(0.1, "trazo", -18)])


@v.plano(106, "pero no hay ningún documento que lo pruebe: dos rayas rojas tachan el pergamino")
def _(d):
    return P(CALIDO, [BG("bg_estudio_1800"), OB("pergamino", 540, 1100, 620, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}])] + C.tacha(540, 1100, 0.3, 230),
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "SIN PRUEBAS", "#ffffff", "#ff3d3de6", 120, y=600)], sfx=[(0.3, "trazo", -14), (0.4, "golpe", -18)])


@v.plano(114, "y ese naranja tiene premio: una medalla de oro cae junto a la zanahoria")
def _(d):
    return P(CALIDO, [BG("bg_cocina"), OB("mesa_cocina", 540, 1500, 1000, z=0.35), zan("naranja", 470, 1050, 280, 0.5, keys=late(0.3, 2, 0.05, 0.4) + [{"t": 0, "rot": -92}]),
                      OB("medalla_oro", 820, 990, 260, z=0.55, keys=cae(0.05, 0.45, 500, 990))],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[BANDA(), cap(0.2, d - 0.05, "PREMIO", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.4, "ding", -14)])


@v.plano(119, "el betacaroteno: la molécula naranja aparece y gira")
def _(d):
    return P(NEGRO, [BG("bg_cerebro"), OB("mol_caroteno", 540, 1080, 1000, z=0.5, keys=aparece(0.0, 0.35) + [{"t": 0.35, "rot": -6}, {"t": d, "rot": 6}]),
                     brillo(540, 1080, 400, NAR, 0.4, 0.4)],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "BETACAROTENO", "#141414", "#ff8a1ee6", 100, y=600)], sfx=[(0.2, "brillo", -18)])


@v.plano(124, "que tu cuerpo convierte en vitamina A: la molécula se encoge y se vuelve una cápsula")
def _(d):
    t = max(0.4, d * 0.45)
    return P(NEGRO, [BG("bg_seccion_cabeza"), OB("mol_caroteno", 540, 1100, 900, z=0.5, keys=[{"t": 0, "op": 1, "escala": 1.0}, {"t": t, "op": 0, "escala": 0.3}]),
                     OB("capsula_vit", 540, 1100, 600, z=0.55, keys=[{"t": 0, "op": 0, "escala": 0.3}, {"t": t * 0.8, "op": 0}, {"t": t, "op": 1, "escala": 1.0, "ease": "elastico"}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "VITAMINA A", "#141414", "#5dff8ae6", 120, y=600)], sfx=[(t, "pop", -16)])


@v.plano(128, "¿tú has probado alguna vez una zanahoria morada? (bucle): la morada vuelve a caer girando, como al principio")
def _(d):
    return P(CALIDO, [BG("bg_cocina"), brillo(540, 1100, 520, "#fff1d8", 0.35, 0.1),
                      zan("morada", 540, 1000, 500, 0.5, keys=[{"t": 0, "y": 600, "rot": -30}, {"t": 0.5, "y": 1000, "rot": -12, "ease": "elastico"}, {"t": d, "rot": -4}])],
             cam(1.0, 1.08, (540, 1100)), "corte", hud=[BANDA(), cap(0.5, d - 0.05, "¿LA HAS PROBADO?", "#141414", "#ff3df2e6", 96, y=600)], sfx=[(0.1, "whoosh", -16)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1080), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(9, "micro: la punta morada de cerca")(micro(CIELO, lambda d: [BG("bg_valle_seco"), brillo(540, 1100, 400, MAG, 0.4, 0.4), zan("morada", 540, 900, 700, 0.5, keys=[{"t": 0, "rot": -5}, {"t": d, "rot": 3}])], None, sfx="tic", foco=(540, 1200)))
v.plano(75, "micro: las zanahorias de la caja, de cerca")(micro(CIELO, lambda d: [BG("bg_polder"), OB("caja_zanahorias", 540, 1150, 1500, z=0.5)], None, sfx="tic", foco=(540, 950)))
v.plano(122, "micro: un anillo de la molécula")(micro(NEGRO, lambda d: [BG("bg_cerebro"), OB("mol_caroteno", 800, 1080, 2000, z=0.5, keys=[{"t": 0, "rot": 0}, {"t": d, "rot": 8}])], None, sfx="brillo", foco=(540, 1080)))

golpes(v, n=6, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-k-03-zanahorias-moradas", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1213, "db": -13},
            claves=["morada", "naranja", "nueva", "primeras", "cultivo", "Afganistán", "moradas", "amarillas", "mil", "Mediterráneo", "siglos",
                    "Europa", "China", "popular", "Países", "Bajos", "diecisiete", "agricultores", "eligiendo", "anaranjadas", "cosecha", "famosas",
                    "Hoorn", "todas", "homenaje", "Orange", "historia", "documento", "premio", "betacaroteno", "vitamina", "probado"],
            ep_extra={"sfx_bajo_voz": True})
