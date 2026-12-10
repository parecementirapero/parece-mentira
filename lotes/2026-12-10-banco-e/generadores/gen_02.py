"""02 · Su corazón está aquí (el corazón de la gamba / camarón está en la cabeza) — método denso, estilo del vídeo largo. Lote 2026-12-10-banco-e.
Uso: python3 gen_02.py DIR_SALIDA [02-locucion.mp3 02-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1210e as C  # noqa: E402
from comun_1210e import *  # noqa: E402,F401,F403
import ilus_1210e  # noqa: E402

SVG = ilus_1210e.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "02-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
MARF = ["#062448", "#020a18"]
LAB = ["#0b1424", "#04070e"]
COC = ["#e8dcc8", "#b8a888"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
ORG = ilus_1210e.ORG
GW = ilus_1210e.GW
SC = C.SUELO["bg_cocina"]


def px(org, X, Y, A):
    """Posición en pantalla de un punto del lienzo de la gamba (1100×560) dibujada con centro (X, Y) y ancho A."""
    ox, oy = ORG[org] if isinstance(org, str) else org
    return X + (ox - 550) * A / GW, Y + (oy - 280) * A / GW


def centrada(org, A, x=540, y=1080):
    """Centro de la gamba para que el órgano `org` caiga en (x, y) con ancho A."""
    ox, oy = ORG[org]
    return x - (ox - 550) * A / GW, y - (oy - 280) * A / GW


def nada(X, Y, A, d, keys=(), z=0.5, fps=3.0):
    """Gamba viva nadando: las patas nadadoras y las antenas alternan (dos fotogramas, cambio en seco)."""
    return flip(["gamba_a", "gamba_b"], d, fps, base=lambda n: OB(n, X, Y, A, z=z, keys=list(keys)))


def latido(t0, d, periodo=0.55, amp=0.12):
    ks, t = [{"t": 0, "escala": 1.0}], t0
    while t < d:
        ks += [{"t": round(t, 3), "escala": 1.0}, {"t": round(t + 0.1, 3), "escala": 1 + amp, "ease": "salida"}, {"t": round(t + 0.3, 3), "escala": 1.0, "ease": "suave"}]
        t += periodo
    return ks


def luz_corazon(x, y, r, z=0.56):
    return brillo(x, y, r, "#ff3d5a", 0.8, z, pulso=[0.15, 0.55])


def burbujas(x, y, t0, d, n=6, z=0.6):
    out = []
    for i in range(n):
        tt = t0 + i * 0.18
        out.append({"tipo": "forma", "forma": "elipse", "ancho": 22, "alto": 22, "relleno": "#ffffff", "op_relleno": 0.15, "grosor": 3, "borde": "#cfefff",
                    "x": x + (i % 3 - 1) * 26, "y": y, "z": z,
                    "keys": [{"t": 0, "op": 0}, {"t": tt, "op": 0, "y": y}, {"t": tt + 0.05, "op": 1}, {"t": tt + 0.9, "op": 0, "y": y - 260, "ease": "lineal"}]})
    return out


def rx(X, Y, A, z=0.5, keys=()):
    """La gamba en rayos X (transparente, con los órganos de colores) y un halo cian."""
    return [brillo(X, Y, A * 0.4, "#2ff3ff", 0.25, z - 0.02), OB("gamba_rx", X, Y, A, z=z, keys=list(keys))]


@v.plano(0, "gancho: una gamba enorme nada y su corazón late, rojo, dentro de la cabeza; una flecha lo señala")
def _(d):
    A = 1250
    X, Y = 620, 1080
    hx, hy = px("corazon", X, Y, A)
    k = arranque(X, Y, d, "derecha", 260, 20)
    return P(MARF, [BG("bg_oceano")] + nada(X, Y, A, d, k)
             + [{**luz_corazon(hx, hy, 120), "keys": [{"t": 0, "x": hx + 260}, {"t": 0.5, "x": hx, "ease": "salida"}]},
                flecha([[hx - 40, 640], [hx - 10, hy - 80]], 0.15, 0.6, ORO, 12, z=0.7)],
             cam(1.12, 1.0, (540, 1080)), vineta=0.45, sfx=[(0.0, "agua", -16), (0.05, "whoosh", -16), (0.3, "golpe", -14), (0.85, "golpe", -16)])


@v.plano(4, "en la cabeza de la gamba: la cámara se acerca a la cabeza; el corazón brilla dentro")
def _(d):
    A = 1800
    X, Y = centrada("corazon", A, 600, 1100)
    hx, hy = px("corazon", X, Y, A)
    return P(MARF, [BG("bg_oceano")] + nada(X, Y, A, d, [{"t": 0, "x": X + 40}, {"t": d, "x": X - 20, "ease": "suave"}], fps=2.5) + [luz_corazon(hx, hy, 140), senala(hx, hy, 0.2, d - 0.05, 130, ORO)],
             cam(1.0, 1.06, (600, 1100)), "corte", hud=[cap(0.05, d - 0.05, "EN LA CABEZA", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.2, "golpe", -16)])


@v.plano(10, "o del camarón, como tú lo llames: dos gambas iguales, una con cada nombre")
def _(d):
    return P(["#5aa8e0", "#031226"], [BG("bg_rocas_marea"),
                                     OB("gamba_a", 330, 980, 680, z=0.5, keys=aparece(0.0, 0.3) + flota(d, 10, 1000)),
                                     OB("gamba_b", 740, 1220, 680, z=0.5, keys=aparece(0.15, 0.3) + flota(d, 10, 1210, 1.6))],
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[rotulo(0.1, d - 0.05, "GAMBA", tam=80, color="#141414", capsula="#ffd23fe6", y=840, x=330),
                  rotulo(0.3, d - 0.05, "CAMARÓN", tam=80, color="#141414", capsula="#2ff3ffe6", y=1050, x=760)], sfx=[(0.1, "pop", -18), (0.3, "pop", -18)])


@v.plano(17, "bueno, en lo que llamamos cabeza: la cabeza y la cola se separan un poco")
def _(d):
    A = 1000
    t = min(0.6, d * 0.4)
    return P(MARF, [BG("bg_oceano"),
                    OB("cabeza_viva", 540, 1080, A, z=0.5, keys=[{"t": 0, "x": 540}, {"t": t, "x": 470, "rot": -4, "ease": "salida"}]),
                    OB("cola_viva", 540, 1080, A, z=0.49, keys=[{"t": 0, "x": 540}, {"t": t, "x": 610, "rot": 4, "ease": "salida"}]),
                    flecha([[300, 1400], [300, 1270]], t, t + 0.3, ORO, 10, z=0.7)],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.2, d - 0.05, "¿LA CABEZA?", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(t * 0.6, "whoosh", -18)])


@v.plano(23, "en realidad es cabeza y pecho soldados en una sola pieza: dos etiquetas y una costura que se cierra")
def _(d):
    A = 1700
    X, Y = centrada("estomago", A, 640, 1100)
    c1 = px((190, 250), X, Y, A)
    c2 = px((480, 250), X, Y, A)
    return P(MARF, [BG("bg_oceano"), OB("cabeza_viva", X, Y, A, z=0.5),
                    flecha([[c1[0], 880], [c1[0], c1[1] - 40]], 0.05, 0.35, CIAN, 8, z=0.7),
                    flecha([[c2[0], 880], [c2[0], c2[1] - 40]], 0.25, 0.55, MAG, 8, z=0.7),
                    brillo((c1[0] + c2[0]) / 2, c1[1], 200, "#ffffff", 0.0, 0.55, keys=[{"t": 0, "op": 0}, {"t": 0.8, "op": 0}, {"t": 1.0, "op": 0.7}, {"t": d, "op": 0.3}])],
             cam(1.0, 1.04, (600, 1100)), "corte",
             hud=[rotulo(0.05, d - 0.05, "CABEZA", tam=60, color="#141414", capsula="#2ff3ffe6", y=830, x=int(c1[0])),
                  rotulo(0.3, d - 0.05, "PECHO", tam=60, color="#ffffff", capsula="#ff3df2e6", y=830, x=int(c2[0])),
                  cap(0.6, d - 0.05, "UNA SOLA PIEZA", "#141414", "#ffd23fe6", 100, y=580)], sfx=[(0.1, "pop", -18), (0.35, "pop", -18), (0.9, "ding", -16)])


@v.plano(34, "bajo una coraza dura: un golpecito suena en el caparazón y brilla el borde")
def _(d):
    A = 1500
    X, Y = 600, 1080
    t = min(0.4, d * 0.3)
    return P(MARF, [BG("bg_oceano"), OB("gamba_a", X, Y, A, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": t, "escala": 0.98}, {"t": t + 0.15, "escala": 1.0, "ease": "rebote"}]),
                    onda(px((330, 220), X, Y, A)[0], px((330, 220), X, Y, A)[1], t, 260, ORO, 0.6)],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, "CORAZA DURA", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(t, "golpe", -12), (t + 0.05, "tic", -14)])


@v.plano(38, "y ahí dentro va casi todo: la gamba se vuelve transparente (rayos X) y aparecen los órganos")
def _(d):
    A = 1100
    t = min(0.7, d * 0.45)
    return P(LAB, [BG("bg_laboratorio"), OB("gamba_a", 540, 1080, A, z=0.5, keys=[{"t": 0, "op": 1}, {"t": t, "op": 0}]),
                   {**rx(540, 1080, A, 0.51)[1], "keys": [{"t": 0, "op": 0}, {"t": t, "op": 1}]},
                   brillo(540, 1080, 450, "#2ff3ff", 0.0, 0.45, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0.3}]),
                   flecha([[-40, 1080], [1120, 1080]], 0.0, t, "#7af4ffaa", 6, punta=False, z=0.7)],
             cam(1.0, 1.05, (540, 1080)), "corte", hud=[cap(t, d - 0.05, "CASI TODO", "#141414", "#2ff3ffe6", 110, y=600)], sfx=[(0.05, "zap", -16), (t, "brillo", -16)])


def organo(nombre, txt, color, A=2000, extra=None, sfx="pop", fondo="bg_laboratorio", col=LAB):
    def fn(d):
        X, Y = centrada(nombre, A)
        els = [BG(fondo)] + rx(X, Y, A, 0.5, [{"t": 0, "x": X + 60}, {"t": d, "x": X - 20, "ease": "suave"}])
        els.append(senala(540 - 20, 1080, 0.15, d - 0.05, 150, color))
        if extra:
            els += extra(d, X, Y, A)
        return P(col, els, cam(1.0, 1.06, (540, 1080)), "corte", hud=[cap(0.15, d - 0.05, txt, "#141414", color + "e6", 120, y=600)], sfx=[(0.15, sfx, -16)])
    return fn


v.plano(44, "el cerebro, entre los ojos: se acerca a la cabeza y se señala el cerebro rosa")(organo("cerebro", "CEREBRO", "#ff9ad0"))
v.plano(49, "las branquias, para respirar bajo el agua: plumas bajo el caparazón y burbujas")(
    organo("branquias", "BRANQUIAS", "#2ff3ff", extra=lambda d, X, Y, A: burbujas(540, 1180, 0.2, d, 7), sfx="agua", fondo="bg_oceano", col=MARF))
v.plano(56, "el corazón, justo detrás: el corazón rojo late")(
    organo("corazon", "CORAZÓN", "#ff3d5a", extra=lambda d, X, Y, A: [luz_corazon(540, 1080, 160)], sfx="golpe", fondo="bg_cuerpo", col=["#3a1a0a", "#140804"]))
v.plano(60, "y también el estómago: el saco amarillo se ilumina")(
    organo("estomago", "ESTÓMAGO", "#ffd23f", extra=lambda d, X, Y, A: [brillo(540, 1080, 220, "#ffd23f", 0.4, 0.49, pulso=[0.2, 0.8])]))


@v.plano(64, "¿sabes qué tiene dentro?: el estómago abierto en grande, todavía quieto")
def _(d):
    return P(["#3a1a0a", "#140804"], [BG("bg_cuerpo"), OB("molinillo_a", 540, 1100, 820, z=0.5, keys=[{"t": 0, "escala": 0.6}, {"t": 0.4, "escala": 1.0, "ease": "rebote"}, {"t": d, "escala": 1.03}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.2, d - 0.05, "¿QUÉ HAY DENTRO?", "#141414", "#ffd23fe6", 100, y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(68, "dientes: los dientes del molinillo se cierran de golpe")
def _(d):
    return P(["#3a1a0a", "#140804"], [BG("bg_cuerpo")] + flip(["molinillo_a", "molinillo_b"], d, 5, base=lambda n: OB(n, 540, 1100, 900, z=0.5, keys=tiembla(540, 1100, 0.0, d, 4))),
             cam(1.05, 1.15, (540, 1050)), "corte", hud=[cap(0.0, d - 0.02, "¡DIENTES!", "#ffffff", "#ff3d3de6", 140, y=600)], sfx=[(0.05, "golpe", -12), (0.25, "mordisco", -14)], energia=0.8)


@v.plano(69, "un molinillo de piezas duras que tritura la comida: los dientes van y vienen y las migas se hacen pequeñas")
def _(d):
    return P(["#3a1a0a", "#140804"], [BG("bg_cuerpo")] + flip(["molinillo_a", "molinillo_b"], d, 3.2, base=lambda n: OB(n, 540, 1100, 760, z=0.5))
             + [flecha([[160, 1100], [260, 1100]], 0.2, 0.5, ORO, 10, z=0.6), flecha([[920, 1100], [820, 1100]], 0.2, 0.5, ORO, 10, z=0.6),
                flecha([[540, 660], [540, 760]], 0.3, 0.6, ORO, 10, z=0.6)],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.15, d - 0.05, "MOLINILLO", "#141414", "#ffd23fe6", 120, y=560)],
             sfx=[(0.3, "mordisco", -16), (0.62, "mordisco", -18), (0.94, "mordisco", -18), (1.26, "mordisco", -20)])


v.plano(78, "hasta lo que hace de riñón está ahí: la bolita verde junto a las antenas")(organo("rinon", "RIÑÓN", "#5dff8a", A=2200, fondo="bg_cerebro", col=["#0b0f24", "#1b1340"]))


@v.plano(86, "expulsa los desechos por la base de las antenas: una nubecita verde sale hacia delante")
def _(d):
    A = 1900
    X, Y = centrada("rinon", A, 760, 1080)
    hx, hy = px("rinon", X, Y, A)
    els = [BG("bg_laboratorio")] + rx(X, Y, A, 0.5)
    for i in range(6):
        tt = 0.15 + i * 0.16
        els.append({"tipo": "forma", "forma": "elipse", "ancho": 70, "alto": 52, "relleno": "#7dff9a", "op_relleno": 0.7, "x": hx, "y": hy, "z": 0.6,
                    "keys": [{"t": 0, "op": 0}, {"t": tt, "op": 0, "x": hx, "y": hy}, {"t": tt + 0.05, "op": 0.9},
                             {"t": tt + 1.0, "op": 0, "x": hx - 420, "y": hy + 60 - i * 25, "escala": 2.2, "ease": "salida"}]})
    els.append(flecha([[hx - 40, hy + 120], [hx - 300, hy + 140]], 0.2, 0.6, LIMA, 8, z=0.62))
    return P(LAB, els, cam(1.0, 1.05, (560, 1080)), "corte", hud=[cap(0.3, d - 0.05, "BASE DE LAS ANTENAS", "#141414", "#5dff8ae6", 90, y=600)], sfx=[(0.2, "burbuja", -18)])


@v.plano(95, "¿y la cola que nos comemos?: una gamba cocida en el plato, la cola destacada")
def _(d):
    return P(COC, [BG("bg_cocina"), PZ("mesa_cocina", 540, SC + 40, 700, z=0.3), OB("plato", 540, 1180, 820, z=0.45),
                   OB("gamba_cocida", 540, 1120, 640, z=0.5, keys=cae(0.0, 0.35, 900, 1120)),
                   senala(*px("cola", 540, 1120, 640), 0.4, d - 0.05, 120, MAG)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "¿Y LA COLA?", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.3, "golpe", -16)])


@v.plano(101, "es sobre todo músculo: la cola en rayos X, el músculo rosa se enciende")
def _(d):
    A = 1500
    X, Y = centrada("cola", A, 560, 1080)
    return P(LAB, [BG("bg_laboratorio")] + rx(X, Y, A, 0.5) + [brillo(560, 1080, 300, "#ff8aa0", 0.0, 0.55, keys=[{"t": 0, "op": 0}, {"t": 0.4, "op": 0.6}], pulso=[0.15, 0.6])],
             cam(1.0, 1.05, (560, 1080)), "corte", hud=[cap(0.2, d - 0.05, "MÚSCULO", "#ffffff", "#ff3df2e6", 120, y=600)], sfx=[(0.3, "brillo", -16)])


@v.plano(105, "para escapar hacia atrás de un coletazo: la gamba dobla la cola y sale disparada hacia atrás")
def _(d):
    X0 = 380
    t = min(0.5, d * 0.35)
    k = [{"t": 0, "x": X0}, {"t": t, "x": X0}, {"t": d, "x": X0 + 900, "ease": "salida"}]
    els = [BG("bg_oceano"),
           OB("gamba_a", X0, 1080, 900, z=0.5, keys=k + [{"t": 0, "op": 1}, {"t": t * 0.6, "op": 1}, {"t": t * 0.6 + 0.01, "op": 0}, {"t": t + 0.2, "op": 0}, {"t": t + 0.21, "op": 1}]),
           OB("gamba_coletazo", X0, 1080, 900, z=0.5, keys=k + [{"t": 0, "op": 0}, {"t": t * 0.6, "op": 0}, {"t": t * 0.6 + 0.01, "op": 1}, {"t": t + 0.2, "op": 1}, {"t": t + 0.21, "op": 0}])]
    els += lineas_vel(300, 1000, 2, "#ffffffaa") + lineas_vel(260, 1160, 4, "#ffffffaa") + burbujas(500, 1200, t, d, 5)
    return P(MARF, els, cam(1.0, 1.04, (540, 1080)), "corte", hud=[cap(0.05, d - 0.03, "¡COLETAZO!", "#141414", "#2ff3ffe6", 120, y=600)],
             sfx=[(t * 0.6, "whoosh", -12), (t, "agua", -14)], energia=0.85)


@v.plano(112, "así que, cuando le quitas la cabeza a una gamba: la cabeza se separa de la cola encima del plato")
def _(d):
    t = min(0.8, d * 0.5)
    return P(COC, [BG("bg_cocina"), PZ("mesa_cocina", 540, SC + 40, 700, z=0.3), OB("plato", 540, 1200, 860, z=0.45),
                   OB("cola_cocida", 560, 1140, 700, z=0.5), OB("cabeza_cocida", 560, 1140, 700, z=0.51, keys=[{"t": 0, "x": 560}, {"t": 0.3, "x": 560}, {"t": t, "x": 380, "y": 1040, "rot": -14, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(t, d - 0.05, "SIN CABEZA", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.35, "roce", -14), (t, "pop", -16)])


def sale(pieza, ancho, txt, color, i):
    def fn(d):
        hx, hy = 330, 1180
        els = [BG("bg_cocina"), PZ("mesa_cocina", 540, SC + 40, 700, z=0.3), OB("plato", 540, 1250, 860, z=0.4),
               OB("cola_cocida", 640, 1200, 640, z=0.45), OB("cabeza_cocida", 360, 1120, 640, z=0.46, keys=[{"t": 0, "rot": -14}, {"t": d, "rot": -10}]),
               OB(pieza, 640, 900, ancho, z=0.6, keys=[{"t": 0, "x": hx, "y": hy, "escala": 0.2, "op": 0}, {"t": 0.05, "op": 1}, {"t": 0.4, "x": 640, "y": 900, "escala": 1.0, "ease": "salida"}]),
               brillo(640, 900, ancho * 0.5, color, 0.4, 0.58, keys=[{"t": 0, "op": 0}, {"t": 0.4, "op": 0.4}])]
        return P(COC, els, cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.02, d - 0.02, txt, "#141414", color + "e6", 120, y=600)], sfx=[(0.1, "whoosh", -18), (0.4, "pop", -16)])
    return fn


v.plano(122, "le quitas el corazón: el corazón sale volando de la cabeza")(sale("corazon_gamba", 420, "CORAZÓN", "#ff3d5a", 0))
v.plano(126, "el estómago: sale el estómago con sus dientes")(sale("molinillo_a", 420, "ESTÓMAGO", "#ffd23f", 1))
v.plano(129, "y el cerebro de una vez: sale el cerebro")(sale("cerebro", 420, "CEREBRO", "#ff9ad0", 2))


@v.plano(134, "¿tú te comes la cabeza?: una chica mira sorprendida la cabeza de la gamba")
def _(d):
    return P(COC, [BG("bg_cocina"), OB("cara_chica_sorpresa", 560, 1250, 900, z=0.5, keys=[{"t": 0, "escala": 1.05}, {"t": d, "escala": 1.0, "ease": "suave"}]),
                   OB("cabeza_cocida", 560, 1000, 520, z=0.6, keys=[{"t": 0, "y": 1600, "rot": -20}, {"t": 0.4, "y": 1000, "rot": -8, "ease": "rebote"}, {"t": d, "rot": 4}])],
             cam(1.0, 1.05, (540, 1100)), "corte", hud=[cap(0.05, d - 0.03, "¿Y TÚ?", "#ffffff", "#ff3df2e6", 120, y=600)], sfx=[(0.3, "pop", -16)])


@v.plano(138, "(bucle): la gamba enorme nada y su corazón late dentro de la cabeza, como al principio")
def _(d):
    A = 1250
    X, Y = 620, 1080
    hx, hy = px("corazon", X, Y, A)
    return P(MARF, [BG("bg_oceano")] + nada(X, Y, A, d, [{"t": 0, "x": X + 30}, {"t": d, "x": X}]) + [luz_corazon(hx, hy, 120)],
             cam(1.0, 1.1, (540, 1080)), "corte", sfx=[(0.1, "golpe", -14)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1050), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(48, "micro: los ojos")(micro(MARF, lambda d: [BG("bg_oceano"), OB("gamba_a", *centrada("cerebro", 5200), 5200, z=0.5, keys=late(0.05, 1, 0.05))], sfx="pop"))
v.plano(59, "micro: el corazón late")(micro(LAB, lambda d: [BG("bg_laboratorio"), OB("corazon_gamba", 540, 1080, 820, z=0.5, keys=latido(0.02, d, 0.35)), luz_corazon(540, 1080, 280, 0.49)], sfx="golpe"))
v.plano(83, "micro: el riñón")(micro(LAB, lambda d: [BG("bg_laboratorio")] + rx(*centrada("rinon", 4200), 4200, 0.5), sfx="pop"))
v.plano(111, "micro: la cola se dobla")(micro(MARF, lambda d: [BG("bg_oceano"), OB("gamba_coletazo", 300, 1080, 1700, z=0.5, keys=[{"t": 0, "x": 300}, {"t": d, "x": 380}])] + burbujas(700, 1300, 0.0, d, 5), sfx="whoosh", foco=(560, 1100)))

golpes(v, n=4, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-10-banco-e-02-corazon-gamba", version=1, bucle=0.35, musica={"generar": "misterio", "semilla": 1302, "db": -13},
            claves=["corazón", "aquí", "cabeza", "gamba", "camarón", "pecho", "pieza", "coraza", "todo", "cerebro", "ojos", "branquias",
                    "respirar", "estómago", "Dientes", "molinillo", "tritura", "riñón", "antenas", "cola", "músculo", "coletazo", "vez"],
            ep_extra={"sfx_bajo_voz": True})
