"""01 · Nunca se vieron: el T. rex está más cerca de ti que del estegosaurio — método denso, estilo del vídeo largo.
Lote 2026-12-04-tarde (Agente 20:00 (Jorge)).
Uso: python3 gen_01.py DIR_SALIDA [01-locucion.mp3 01-alineacion.json]   (sin voz: tiempos provisionales, 2,85 palabras/s)"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1204t as C  # noqa: E402
from comun_1204t import *  # noqa: E402,F401,F403
import ilus_1204t  # noqa: E402

SVG = ilus_1204t.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "01-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
JUR = ["#3a6a9a", "#4a3a20"]
CRE = ["#2a2a5a", "#3a2a18"]
CINE = ["#0a0812", "#1a1020"]
NOCHE = ["#060814", "#141a34"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SJ = SUELO["bg_jurasico"]
SC = SUELO["bg_cretacico"]


def corre(nombres, x0, x1, suelo, alto, d, fps=7.0, z=0.5, t0=0.0, t1=None, pie=30, ex=1.0, extra=None):
    """Pieza con fotogramas alternos (zancada) que se desplaza de x0 a x1 entre t0 y t1."""
    t1 = d if t1 is None else t1
    ks = [{"t": 0, "x": x0}, {"t": t0, "x": x0}, {"t": t1, "x": x1, "ease": "lineal"}] + ([{"t": 0, "ex": ex}] if ex != 1.0 else []) + (extra or [])
    return flip(nombres, d, fps, base=lambda n: PZ(n, x0, suelo, alto, z=z, keys=list(ks), pie=pie))


def trex_corre(x0, x1, suelo, alto, d, **k):
    return corre(["trex_a", "trex_b"], x0, x1, suelo, alto, d, 7.5, **k)


def estego_anda(x0, x1, suelo, alto, d, **k):
    return corre(["estego_a", "estego_b"], x0, x1, suelo, alto, d, 3.0, **k)


def jur(*els):
    return [BG("bg_jurasico"), *els, polvo("#fff1c8", 24, sem=3)]


def cre(*els):
    return [BG("bg_cretacico"), *els, polvo("#ffd8a0", 24, sem=4)]


def cine(*els):
    """Sala de cine: lo que va en la pantalla (x 60..1020, y 420..1060) se pasa en `els`."""
    return [BG("bg_cine"), *els, brillo(540, 740, 520, "#cfe0ff", 0.18, 0.6)]


def regla(y=1080, x0=110, x1=970, t0=0.0, dur=0.5, marcas=(), color=ORO):
    """Línea del tiempo horizontal que se dibuja, con marcas verticales en las x de `marcas`."""
    els = [flecha([[x0, y], [x1, y]], t0, t0 + dur, color, 12, z=0.5)]
    for i, x in enumerate(marcas):
        ti = t0 + dur * (x - x0) / (x1 - x0)
        els.append({"tipo": "forma", "forma": "rect", "ancho": 12, "alto": 70, "relleno": color, "x": x, "y": y, "z": 0.52,
                    "keys": [{"t": 0, "op": 0, "ey": 0}, {"t": ti, "op": 0, "ey": 0}, {"t": ti + 0.12, "op": 1, "ey": 1, "ease": "salida"}]})
    return els


# ------------------------------------------------------------------ gancho
@v.plano(0, "gancho: el tiranosaurio enorme entra corriendo de derecha a izquierda; detrás, el estegosaurio gris se desvanece")
def _(d):
    return P(CRE, cre(PZ("estego_gris", 300, SC - 40, 420, z=0.3, keys=[{"t": 0, "op": 0.75}, {"t": min(1.2, d * 0.6), "op": 0.0}]),
                      *trex_corre(1250, 420, SC + 60, 900, d, z=0.6, t1=d, extra=[{"t": 0, "escala": 0.94}, {"t": 0.4, "escala": 1.0, "ease": "elastico"}]),
                      brillo(540, 1250, 500, "#ffb070", 0.25, 0.4)),
             cam(1.1, 1.0, (560, 1150), temblor=3), vineta=0.4,
             sfx=[(0.0, "whoosh", -14), (0.05, "golpe", -14), (0.35, "golpe", -18), (0.7, "golpe", -16), (1.05, "golpe", -18)])


@v.plano(3, "les separan ochenta millones de años: estegosaurio a la izquierda, tiranosaurio a la derecha y una flecha larga entre los dos")
def _(d):
    return P(NOCHE, [BG("bg_via_lactea"), PZ("estego_a", 240, 1250, 230, z=0.5, keys=aparece(0.05, 0.35)),
                     PZ("trex_a", 850, 1250, 260, z=0.5, keys=aparece(0.2, 0.35) + [{"t": 0, "ex": 1.0}]),
                     flecha([[430, 1180], [650, 1180]], 0.3, 0.7, ORO, 12, z=0.55), flecha([[650, 1180], [430, 1180]], 0.4, 0.8, ORO, 12, z=0.55),
                     *regla(1290, 110, 970, 0.1, 0.5, (240, 850))],
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.15, d - 0.05, 0, 80, max(0.6, d * 0.45), " MILLONES DE AÑOS", miles=False, tam=84, color="#141414", capsula="#ffd23fe6", y=620)],
             sfx=[(0.3, "trazo", -18)])


@v.plano(9, "más que a ti del tiranosaurio: una persona pequeña mira hacia arriba al tiranosaurio gigante")
def _(d):
    return P(CRE, cre(PZ("trex_a", 760, SC + 30, 800, z=0.5, keys=[{"t": 0, "x": 800}, {"t": d, "x": 740, "ease": "suave"}]),
                      PZ("mira_arriba", 210, SC + 20, 420, z=0.6, keys=late(0.6, 1, 0.04)),
                      flecha([[210, 830], [210, 990]], 0.3, 0.6, CIAN, 10, z=0.7)),
             cam(1.0, 1.05, (500, 1100)), "corte", hud=[cap(0.25, d - 0.05, "TÚ", "#141414", "#2ff3ffe6", 120, y=700, x=230)],
             sfx=[(0.3, "pop", -18), (0.9, "golpe", -20)])


@v.plano(15, "¿cómo puede ser?: primer plano del tiranosaurio que ruge")
def _(d):
    return P(CRE, cre(PZ("trex_ruge", 700, SC + 30, 800, z=0.5, keys=[{"t": 0, "escala": 1.0}, {"t": 0.2, "escala": 1.05, "ease": "salida"}, {"t": d, "escala": 1.08}])),
             cam(1.55, 1.7, (420, 1000), temblor=4), "corte", hud=[cap(0.1, d - 0.05, "¿CÓMO?", "#ffffff", "#ff3d3de6", 130, y=1120, x=600)],
             sfx=[(0.05, "rumor", -12), (0.1, "impacto", -16)])


# ------------------------------------------------------------------ películas
@v.plano(18, "salen juntos en las películas: en la pantalla del cine, los dos frente a frente; la claqueta golpea delante")
def _(d):
    return P(CINE, cine(PZ("estego_a", 330, 1010, 330, z=0.45, keys=[{"t": 0, "x": 300}, {"t": d, "x": 340}]),
                        PZ("trex_a", 760, 1010, 380, z=0.45, keys=[{"t": 0, "x": 800}, {"t": d, "x": 740}]),
                        *flip(["claqueta_a", "claqueta_b"], min(0.9, d), 3.5, base=lambda n: OB(n, 540, 1300, 420, z=0.7, keys=[{"t": 0, "y": 1380}, {"t": 0.25, "y": 1290, "ease": "salida"}]))),
             cam(1.0, 1.05, (540, 900)), "corte", hud=[cap(0.4, d - 0.05, "PELÍCULAS", "#141414", "#ffd23fe6", 110, y=600)],
             sfx=[(0.28, "golpe", -16), (0.55, "golpe", -18)])


@v.plano(23, "pero no vivieron a la vez: una cruz roja tacha la escena de los dos juntos")
def _(d):
    t = min(0.5, d * 0.35)
    return P(CINE, cine(PZ("estego_a", 330, 1010, 330, z=0.45), PZ("trex_ruge", 760, 1010, 380, z=0.45), *tacha(540, 760, t, 260)),
             cam(1.05, 1.1, (540, 800)), "corte", hud=[cap(t, d - 0.05, "NO A LA VEZ", "#ffffff", "#ff3d3de6", 100, y=600)],
             sfx=[(t, "zap", -14)])


# ------------------------------------------------------------------ el estegosaurio
@v.plano(29, "el estegosaurio caminaba: el estegosaurio cruza el bosque del Jurásico")
def _(d):
    return P(JUR, jur(*estego_anda(160, 640, SJ + 20, 520, d, z=0.5), PZ("estego_a", 1000, SJ - 40, 200, z=0.3, keys=[{"t": 0, "op": 0.7, "x": 1000}, {"t": d, "x": 940}])),
             cam(1.0, 1.05, (500, 1150)), "corte", hud=[cap(0.2, d - 0.05, "ESTEGOSAURIO", "#141414", "#5dff8ae6", 96, y=600)],
             sfx=[(0.2, "golpe", -22), (0.9, "golpe", -22), (1.6, "golpe", -22)])


@v.plano(33, "por Norteamérica: el mapa de Norteamérica y una chincheta que late en el oeste")
def _(d):
    return P(["#2a1e10", "#120a04"], [BG("bg_estudio_1800"), OB("mapa_america", 540, 1000, 760, z=0.5, keys=aparece(0.0, 0.3)),
                                      senala(420, 960, 0.1, d - 0.05, 90, ROJO), brillo(420, 960, 90, ROJO, 0.5, 0.55, pulso=[0.15, 0.6])],
             cam(1.0, 1.06, (500, 1000)), "corte", sfx=[(0.1, "pop", -18)])


@v.plano(34, "hace unos ciento cincuenta millones de años: el estegosaurio come helechos y el contador sube")
def _(d):
    return P(JUR, jur(PZ("estego_b", 520, SJ + 20, 560, z=0.5, keys=[{"t": 0, "x": 500}, {"t": d, "x": 560, "ease": "suave"}] + late(0.8, 2, 0.02, 0.6)),
                      brillo(860, 520, 260, "#fff0c0", 0.3, 0.2, pulso=[0.1, 2.0])),
             cam(1.0, 1.05, (520, 1150)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 150, max(0.6, d * 0.45), " MILLONES DE AÑOS", miles=False, tam=80, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.05, "subida", -20)])


@v.plano(41, "en el Jurásico: el bosque de araucarias y el volcán que humea; la cámara sube")
def _(d):
    return P(JUR, jur(PZ("estego_gris", 700, SJ - 30, 220, z=0.4, keys=[{"t": 0, "x": 760, "op": 0.8}, {"t": d, "x": 700}]),
                      brillo(860, 700, 200, "#fff4d8", 0.35, 0.2, pulso=[0.2, 1.2])),
             cam(1.05, 1.15, (540, 1100), (700, 900)), "corte", hud=[cap(0.1, d - 0.05, "JURÁSICO", "#141414", "#5dff8ae6", 120, y=600)],
             sfx=[(0.1, "rumor", -20)])


# ------------------------------------------------------------------ el tiranosaurio
@v.plano(44, "el tiranosaurio no apareció hasta: el tiranosaurio sale de entre los árboles del Cretácico")
def _(d):
    return P(CRE, cre(PZ("trex_a", 600, SC + 30, 640, z=0.5, keys=[{"t": 0, "x": 900, "op": 0}, {"t": 0.1, "op": 1}, {"t": 0.6, "x": 600, "ease": "salida"}, {"t": d, "x": 560}])),
             cam(1.0, 1.06, (560, 1150)), "corte", hud=[cap(0.4, d - 0.05, "TIRANOSAURIO", "#ffffff", "#ff3d3de6", 96, y=600)],
             sfx=[(0.2, "golpe", -16), (0.55, "golpe", -18)])


@v.plano(50, "unos sesenta y siete millones: el tiranosaurio olfatea y el contador sube")
def _(d):
    return P(CRE, cre(PZ("trex_a", 620, SC + 30, 700, z=0.5, keys=[{"t": 0, "x": 640, "rot": 0}, {"t": d, "x": 600, "rot": -3, "ease": "suave"}])),
             cam(1.25, 1.35, (420, 1050)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 67, max(0.6, d * 0.45), " MILLONES DE AÑOS", miles=False, tam=80, color="#141414", capsula="#ffd23fe6", y=600)],
             sfx=[(0.05, "subida", -20)])


@v.plano(55, "casi al final del Cretácico: el tiranosaurio camina al atardecer")
def _(d):
    return P(CRE, cre(*trex_corre(900, 300, SC + 20, 460, d, z=0.5)), cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[cap(0.15, d - 0.05, "CRETÁCICO", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.2, "golpe", -22), (0.8, "golpe", -22)])


# ------------------------------------------------------------------ y tú
@v.plano(60, "¿y entre el tiranosaurio y tú?: línea del tiempo con el tiranosaurio a un lado y tú al otro")
def _(d):
    return P(NOCHE, [BG("bg_via_lactea"), *regla(1290, 110, 970, 0.05, 0.4, (300, 860), CIAN),
                     PZ("trex_a", 300, 1250, 300, z=0.5, keys=aparece(0.1, 0.35)),
                     PZ("chica_saluda", 860, 1250, 360, z=0.5, keys=aparece(0.35, 0.35)),
                     flecha([[460, 1180], [740, 1180]], 0.5, 0.9, CIAN, 10, z=0.55)],
             cam(1.0, 1.05, (560, 1150)), "corte", hud=[cap(0.4, d - 0.05, "¿Y TÚ?", "#141414", "#2ff3ffe6", 120, y=620)], sfx=[(0.1, "trazo", -18), (0.35, "pop", -18)])


@v.plano(66, "unos sesenta y seis: el contador marca sesenta y seis y la flecha corta late")
def _(d):
    return P(NOCHE, [BG("bg_via_lactea"), *regla(1290, 110, 970, 0.0, 0.01, (300, 860), CIAN),
                     PZ("trex_a", 300, 1250, 300, z=0.5), PZ("chica_saluda", 860, 1250, 360, z=0.5),
                     flecha([[460, 1180], [740, 1180]], 0.0, 0.01, LIMA, 12, z=0.55), senala(600, 1180, 0.1, d - 0.05, 170, LIMA)],
             cam(1.05, 1.12, (600, 1150)), "corte",
             hud=[contador(0.05, d - 0.05, 0, 66, max(0.5, d * 0.4), " MILLONES", miles=False, tam=96, color="#141414", capsula="#5dff8ae6", y=620)],
             sfx=[(0.05, "ding", -18)])


@v.plano(70, "cuando él nació: el tiranosaurio ruge en el Cretácico")
def _(d):
    return P(CRE, cre(PZ("trex_ruge", 560, SC + 30, 700, z=0.5, keys=late(0.15, 2, 0.04, 0.4))), cam(1.0, 1.08, (480, 1100), temblor=2), "corte",
             sfx=[(0.1, "rumor", -14)])


@v.plano(73, "el estegosaurio llevaba: el estegosaurio, gris, se desvanece en el bosque")
def _(d):
    return P(JUR, jur(PZ("estego_gris", 540, SJ + 10, 560, z=0.5, keys=[{"t": 0, "op": 1.0, "x": 520}, {"t": d, "op": 0.2, "x": 600, "ease": "suave"}])),
             cam(1.0, 1.05, (540, 1150)), "corte", sfx=[(0.1, "fugaz", -20)])


@v.plano(76, "muchísimo tiempo: el reloj de arena se vacía")
def _(d):
    return P(["#2a1e10", "#120a04"], [BG("bg_estudio_1800"), *flip(["reloj_arena_a", "reloj_arena_b"], d, 4, base=lambda n: OB(n, 540, 1050, 520, z=0.5, keys=[{"t": 0, "rot": -4}, {"t": d, "rot": 4}]))],
             cam(1.1, 1.2, (540, 1050)), "corte", hud=[cap(0.04, d - 0.05, "MUCHÍSIMO", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.05, "tictac", -20)])


@v.plano(78, "extinguido: el esqueleto fósil del estegosaurio en la roca")
def _(d):
    return P(["#2a1e10", "#120a04"], [BG("bg_corte_tierra"), OB("estego_fosil", 540, 1050, 960, z=0.5, keys=aparece(0.0, 0.3) + [{"t": 0.3, "rot": -2}, {"t": d, "rot": 0}]),
                                      polvo("#e8d8b0", 40, (100, 800, 980, 1300), 7)],
             cam(1.0, 1.06, (540, 1050)), "corte", hud=[cap(0.05, d - 0.05, "EXTINGUIDO", "#ffffff", "#ff3d3de6", 110, y=600)], sfx=[(0.05, "golpe", -16)])


# ------------------------------------------------------------------ las flores
@v.plano(79, "la era de los dinosaurios duró tanto que, entre uno y otro: una línea del tiempo larguísima con los dos en los extremos y una flecha que va y vuelve")
def _(d):
    return P(NOCHE, [BG("bg_via_lactea"), *regla(1200, 80, 1000, 0.05, max(0.6, d * 0.5), (200, 880), ORO),
                     PZ("estego_a", 200, 1160, 200, z=0.5, keys=aparece(0.1, 0.3)), PZ("trex_a", 880, 1160, 220, z=0.5, keys=aparece(max(0.5, d * 0.45), 0.3)),
                     flecha([[310, 1080], [760, 1080]], d * 0.6, d * 0.75, MAG, 10, z=0.55), flecha([[760, 1000], [310, 1000]], d * 0.75, d * 0.9, CIAN, 10, z=0.55)],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.3, d - 0.05, "DINOSAURIOS", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.05, "trazo", -18)])


@v.plano(91, "dio tiempo: entre los dos aparece un capullo de flor en el bosque")
def _(d):
    return P(JUR, jur(PZ("flor_capullo", 540, SJ + 20, 640, z=0.5, keys=[{"t": 0, "ey": 0.2, "op": 0}, {"t": 0.05, "op": 1}, {"t": min(0.8, d * 0.7), "ey": 1.0, "ease": "salida"}])),
             cam(1.0, 1.06, (540, 1150)), "corte", sfx=[(0.1, "brillo", -20)])


@v.plano(95, "a que salieran las primeras flores: la flor se abre y brilla")
def _(d):
    return P(JUR, jur(PZ("flor_capullo", 540, SJ + 20, 640, z=0.5, keys=[{"t": 0, "op": 1}, {"t": 0.3, "op": 0}]),
                      PZ("flor_magnolia", 540, SJ + 20, 640, z=0.51, keys=[{"t": 0, "op": 0, "escala": 0.9}, {"t": 0.3, "op": 1}, {"t": 0.6, "escala": 1.0, "ease": "elastico"}]),
                      brillo(540, 1080, 260, "#fff4f8", 0.4, 0.52, keys=[{"t": 0.3, "op": 0}, {"t": 0.6, "op": 1}])),
             cam(1.05, 1.15, (540, 1150), (540, 1080)), "corte", hud=[cap(0.35, d - 0.05, "PRIMERAS FLORES", "#141414", "#ff3df2e6", 96, y=600)],
             sfx=[(0.3, "brillo", -16)])


# ------------------------------------------------------------------ la película
@v.plano(99, "si ves una película con los dos peleando: en la pantalla, el tiranosaurio ruge y el estegosaurio levanta la cola; palomitas delante")
def _(d):
    return P(CINE, cine(PZ("estego_a", 330, 1010, 330, z=0.45, keys=[{"t": 0, "rot": 0}, {"t": d * 0.5, "rot": -4}, {"t": d, "rot": 0}]),
                        PZ("trex_ruge", 740, 1010, 380, z=0.45, keys=[{"t": 0, "x": 800}, {"t": d, "x": 700, "ease": "suave"}]),
                        OB("palomitas", 860, 1420, 380, z=0.75, keys=[{"t": 0, "y": 1460}, {"t": d, "y": 1430}]),
                        OB("palomitas", 200, 1460, 320, z=0.74, keys=[{"t": 0, "y": 1480}, {"t": d, "y": 1460}])),
             cam(1.0, 1.06, (540, 900)), "corte", hud=[cap(0.5, d - 0.05, "PELEANDO", "#ffffff", "#ff3d3de6", 110, y=600)],
             sfx=[(0.2, "rumor", -18), (1.0, "golpe", -18)])


@v.plano(109, "piensa en esto: la claqueta se cierra de golpe delante de la pantalla")
def _(d):
    return P(CINE, cine(*flip(["claqueta_a", "claqueta_b"], d, 2.0, base=lambda n: OB(n, 540, 1050, 760, z=0.6, keys=[{"t": 0, "rot": -6}, {"t": d, "rot": 3}]))),
             cam(1.05, 1.15, (540, 1050)), "corte", hud=[cap(0.1, d - 0.05, "PIENSA", "#141414", "#ffd23fe6", 120, y=600)], sfx=[(0.5, "golpe", -14)])


@v.plano(112, "es como juntar a un caballero medieval: en la pantalla aparece un caballero con armadura")
def _(d):
    return P(CINE, cine(PZ("caballero", 330, 1050, 560, z=0.45, keys=aparece(0.05, 0.35)), brillo(330, 760, 200, "#e0e8ff", 0.3, 0.44)),
             cam(1.0, 1.05, (540, 900)), "corte", hud=[cap(0.3, d - 0.05, "CABALLERO", "#141414", "#ffd23fe6", 110, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(119, "con un astronauta: el astronauta aparece al lado del caballero")
def _(d):
    return P(CINE, cine(PZ("caballero", 330, 1050, 560, z=0.45), PZ("astronauta", 750, 1050, 560, z=0.45, keys=aparece(0.05, 0.35))),
             cam(1.05, 1.1, (540, 880)), "corte", hud=[cap(0.18, d - 0.05, "ASTRONAUTA", "#141414", "#2ff3ffe6", 100, y=600)], sfx=[(0.1, "pop", -18)])


@v.plano(122, "pero mucho peor: los dos se encogen y detrás aparecen, enormes, el estegosaurio y el tiranosaurio")
def _(d):
    return P(CINE, cine(PZ("estego_a", 300, 1060, 420, z=0.4, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 1}]),
                        PZ("trex_ruge", 770, 1060, 470, z=0.4, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 1}]),
                        PZ("caballero", 430, 1060, 560, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": 0.35, "escala": 0.45, "ease": "salida"}]),
                        PZ("astronauta", 640, 1060, 560, z=0.45, keys=[{"t": 0, "escala": 1.0}, {"t": 0.35, "escala": 0.45, "ease": "salida"}])),
             cam(1.0, 1.06, (540, 880)), "corte", hud=[cap(0.3, d - 0.05, "MUCHO PEOR", "#ffffff", "#ff3d3de6", 110, y=600)], sfx=[(0.3, "golpe", -14)])


@v.plano(125, "¿con qué dinosaurio te quedas? (bucle): el tiranosaurio vuelve a entrar corriendo y el estegosaurio planta cara")
def _(d):
    return P(CRE, cre(PZ("estego_a", 240, SC + 10, 420, z=0.45, keys=late(0.6, 2, 0.04, 0.4)),
                      *trex_corre(1200, 700, SC + 60, 860, d, z=0.6)),
             cam(1.0, 1.08, (560, 1150)), "corte", hud=[cap(0.25, d - 0.05, "¿CUÁL?", "#141414", "#ff3df2e6", 130, y=600)],
             sfx=[(0.05, "golpe", -16), (0.4, "golpe", -18)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1000), y=600):
    def fn(d):
        return P(fondo, els(d), cam(1.2, 1.35, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


golpes(v, n=7, deja=1.0, maximo=0.7)
v.construir("2026-12-04-tarde-01-dino-nunca-se-vieron", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1401, "db": -13},
            claves=["Nunca", "vieron", "ochenta", "millones", "ti", "tiranosaurio", "películas", "vez", "estegosaurio", "Norteamérica",
                    "ciento", "cincuenta", "Jurásico", "sesenta", "siete", "Cretácico", "tú", "seis", "extinguido", "flores",
                    "peleando", "caballero", "astronauta", "peor", "dinosaurio"],
            ep_extra={"sfx_bajo_voz": True})
