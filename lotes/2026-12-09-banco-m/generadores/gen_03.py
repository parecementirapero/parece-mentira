"""03 · Aún no está terminada (la Sagrada Familia, 1882–hoy) — método denso, estilo del vídeo largo. Lote 2026-12-09-banco-m.
EXPERIMENTO del lote: gancho de negación («Aún no está terminada.»). Basílica dibujada a mano y simplificada; el arquitecto
es genérico (no es un retrato).
Uso: python3 gen_03.py DIR_SALIDA [03-locucion.mp3 03-alineacion.json]"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import comun_1209m as C  # noqa: E402
from comun_1209m import *  # noqa: E402,F401,F403
import ilus_1209m  # noqa: E402

SVG = ilus_1209m.generar(os.path.join(sys.argv[1], "_svg_lote"))
C.SVG_DIR = SVG
VOZ = sys.argv[2:4]
v = Video(sys.argv[1], os.path.join(AQUI, "03-guion.txt"), *(VOZ if len(VOZ) == 2 else ()), svg_extra=SVG)
CIELO = ["#2f7ac8", "#e8dcc0"]
SEPIA = ["#a8b8c0", "#c8a878"]
TARDE = ["#3a2a5a", "#f0a060"]
CIAN, MAG, LIMA, ORO, ROJO = "#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f", "#ff3d3d"
SB = C.SUELO["bg_barcelona"]
SC = C.SUELO["bg_campo_1882"]


def bas(fase, x=540, alto=1250, suelo=SB, z=0.45, keys=None, **k):
    """La basílica posada en el suelo (lienzo 1000×1400, base a 1370)."""
    return PZ("basilica_" + fase, x, suelo, alto, z=z, keys=keys or [], pie=30, **k)


def ybas(alto, suelo=SB):
    return suelo - alto / 2 + 30 / 1400 * alto


def pto(px, py, x=540, alto=1250, suelo=SB):
    """Punto (px, py) del lienzo de la basílica → pantalla."""
    s = alto / 1400
    return (x + (px - 500) * s, ybas(alto, suelo) + (py - 700) * s)


def grua_carga(x, d, z=0.55, alto=1500, y=None, giro=True):
    """Grúa (en espejo) con la pluma girando un poco y un bloque de piedra que cuelga y se balancea."""
    y = y or 860
    s = alto / 1500
    gx = x - (600 - 360) * s     # en espejo: el mástil a la derecha y la pluma sobre la basílica
    gy = y + (930 - 750) * s
    return [OB("grua", x, y, 720 * s, z=z, keys=[{"t": 0, "ex": -1.0}, {"t": d, "ex": -0.95 if giro else -1.0, "ease": "suave"}]),
            {"tipo": "forma", "forma": "rect", "ancho": 110 * s, "alto": 80 * s, "relleno": ["#e8d0a4", "#a8865a"], "x": gx, "y": gy + 50 * s, "z": z + 0.01,
             "keys": [{"t": 0, "rot": -6}, {"t": d * 0.5, "rot": 6, "ease": "suave"}, {"t": d, "rot": -4, "ease": "suave"}]}]


def bcn(d):
    """Fondo de la ciudad con detalles que duran: dos vencejos que cruzan el cielo durante todo el vídeo y polvo de luz."""
    return [BG("bg_barcelona"), brillo(860, 300, 260, "#fff6d8", 0.35, 0.08, pulso=[0.1, 3]),
            OB("vencejo_a", 0, 0, 90, z=0.12, keys=recorrido(0.0, v.FIN, (-80, 520), (1160, 380), d)),
            OB("vencejo_b", 0, 0, 70, z=0.12, keys=recorrido(0.0, v.FIN, (1160, 640), (-80, 560), d)),
            polvo("#ffffff", 18, (0, 400, 1080, 1350), 11)]


def piedras(n, t0, d, y, x0=200, x1=880, z=0.55):
    out = []
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(1, n - 1)
        ti = t0 + i * min(0.12, d / (n * 2))
        out.append({"tipo": "forma", "forma": "rect", "ancho": 120, "alto": 70, "relleno": ["#ecd8b0", "#a8865a"], "x": x, "y": y, "z": z,
                    "keys": [{"t": 0, "op": 0}, {"t": ti, "op": 1}] + cae(ti, ti + 0.35, y - 700, y)})
    return out


@v.plano(0, "gancho: la basílica enorme sube a pantalla y una grúa balancea un bloque de piedra junto a la torre más alta")
def _(d):
    al = 1300
    yb = ybas(al)
    return P(CIELO, [*bcn(d), bas("2026", 540, al, keys=[{"t": 0, "y": yb + 260, "escala": 0.95}, {"t": 0.45, "y": yb, "escala": 1.0, "ease": "elastico"}, {"t": d, "escala": 1.03}])]
             + grua_carga(800, d, 0.5, 1500, 900),
             cam(1.18, 1.0, (540, 960)), vineta=0.4, sfx=[(0.0, "whoosh", -16), (0.35, "golpe", -12), (0.6, "rumor", -20)])


@v.plano(4, "lleva ciento cuarenta y cuatro años: la basílica con la grúa, el sol cruza el cielo deprisa")
def _(d):
    return P(CIELO, [*bcn(d), OB("sol_dibujo", 160, 400, 160, z=0.1, keys=[{"t": 0, "x": 120, "y": 520}, {"t": d, "x": 960, "y": 420, "ease": "lineal"}]),
                     bas("grua", 500, 1150)] + grua_carga(780, d, 0.5, 1400, 950),
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 144, max(0.6, d * 0.6), " AÑOS", tam=130, color="#141414", capsula="#ffd23fe6", y=560)], sfx=[(0.1, "tictac", -20)])


@v.plano(10, "la Sagrada Familia de Barcelona: la basílica en la ciudad, con el mar al fondo")
def _(d):
    return P(CIELO, [*bcn(d), bas("2026", 540, 900, keys=[{"t": 0, "escala": 1.06}, {"t": d, "escala": 1.0, "ease": "suave"}]),
                     polvo("#ffffff", 20, (0, 400, 1080, 1300), 5)],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.05, d - 0.05, "BARCELONA", "#ffffff", "#c8301ee6", 120, y=560)], sfx=[(0.1, "rumor", -20)])


@v.plano(15, "se empezó en mil ochocientos ochenta y dos: en el campo vacío caen las primeras piedras")
def _(d):
    return P(SEPIA, [BG("bg_campo_1882")] + piedras(5, 0.1, d, SC - 60),
             cam(1.0, 1.05, (540, 1150)), "corte",
             hud=[contador(0.1, d - 0.05, 1800, 1882, max(0.6, d * 0.5), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.3, "golpe", -18), (0.5, "golpe", -18), (0.7, "golpe", -18)], energia=0.4)


@v.plano(23, "un año después la tomó un arquitecto joven: el arquitecto llega a la obra con los planos")
def _(d):
    return P(SEPIA, [BG("bg_campo_1882")] + piedras(4, -1, d, SC - 60, 560, 960) +
             [PZ("arquitecto", 300, SC, 900, z=0.5, keys=arranque(300, SC - 450 + 25 / 940 * 900, d, "izquierda", 160, 10)),
              OB("planos_basilica", 760, 1050, 380, z=0.6, keys=aparece(0.4, 0.35) + [{"t": d, "rot": 3}])],
             cam(1.0, 1.05, (520, 1050)), "corte", hud=[cap(0.15, d - 0.05, "ARQUITECTO", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.4, "pop", -18)])


@v.plano(31, "Antoni Gaudí: el plano se despliega enorme y se ilumina")
def _(d):
    return P(SEPIA, [BG("bg_campo_1882"), brillo(540, 1050, 520, "#cfe0ff", 0.4, 0.3),
                     OB("planos_basilica", 540, 1050, 900, z=0.5, keys=[{"t": 0, "ey": 0.05}, {"t": min(0.4, d * 0.4), "ey": 1.0, "ease": "salida"}, {"t": d, "escala": 1.04}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "GAUDÍ", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(33, "y la cambió entera: sobre el campo se levanta, en fantasma, la basílica que dibujó")
def _(d):
    t = max(0.6, d * 0.6)
    yb = ybas(1150, SC)
    return P(SEPIA, [BG("bg_campo_1882"), bas("completa", 540, 1150, suelo=SC, z=0.45, keys=[{"t": 0, "op": 0, "y": yb + 300}, {"t": t, "op": 0.6, "y": yb, "ease": "salida"}]),
                     OB("planos_basilica", 820, 1300, 300, z=0.6)],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "CAMBIO TOTAL", "#141414", "#2ff3ffe6", 110, y=560)], sfx=[(0.1, "subida", -16)])


@v.plano(37, "le dedicó más de cuarenta años: el arquitecto junto a la obra, que crece poco a poco")
def _(d):
    return P(SEPIA, [BG("bg_campo_1882"), bas("1926", 640, 1100, suelo=SC, keys=[{"t": 0, "ey": 0.4}, {"t": d, "ey": 1.0, "ease": "suave"}]),
                     PZ("arquitecto", 230, SC, 820, z=0.55)],
             cam(1.0, 1.05, (540, 1050)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 40, max(0.6, d * 0.6), " AÑOS", contar_prefijo="+", tam=130, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.1, "rumor", -20)])


@v.plano(43, "cuando murió, en mil novecientos veintiséis: la obra a medias, al atardecer, sin nadie")
def _(d):
    return P(TARDE, [BG("bg_amanecer"), bas("1926", 540, 1300, suelo=C.SUELO["bg_amanecer"] + 40, keys=[{"t": 0, "escala": 1.03}, {"t": d, "escala": 1.0}]),
                     {"tipo": "forma", "forma": "rect", "ancho": 1300, "alto": 2100, "relleno": "#2a1810", "x": 540, "y": 960, "z": 0.7, "op_relleno": 0.25}],
             cam(1.0, 1.04, (540, 1100)), "corte",
             hud=[contador(0.1, d - 0.05, 1883, 1926, max(0.6, d * 0.5), "", miles=False, tam=130, color="#ffffff", capsula="#141414e6", y=560)],
             sfx=[(0.1, "rumor", -18)], energia=0.3)


@v.plano(49, "solo había una torre acabada: un anillo marca la única torre terminada")
def _(d):
    al = 1300
    s0 = C.SUELO["bg_amanecer"] + 40
    x, y = pto(70, 1000, 540, al, s0)
    return P(TARDE, [BG("bg_amanecer"), bas("1926", 540, al, suelo=s0), senala(x, y, 0.2, d - 0.05, 90, ORO)],
             cam(1.3, 1.45, (x + 120, y + 60)), "corte", hud=[cap(0.15, d - 0.05, "1 TORRE", "#141414", "#ffd23fe6", 130, y=560)], sfx=[(0.2, "senal", -16)], energia=0.3)


@v.plano(54, "¿por qué tarda tanto?: un reloj de arena delante de la basílica en obras")
def _(d):
    return P(CIELO, [*bcn(d), bas("grua", 540, 1000, z=0.35), OB("reloj_arena_a", 540, 1050, 380, z=0.55, keys=[{"t": 0, "rot": 0}, {"t": min(0.6, d * 0.5), "rot": 180, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "¿POR QUÉ?", "#ffffff", "#ff3df2e6", 120, y=560)], sfx=[(0.1, "tictac", -18)])


@v.plano(58, "se paga solo con donativos: monedas que caen y se apilan delante de la basílica")
def _(d):
    els = [*bcn(d), bas("grua", 540, 1000, z=0.35)]
    for i, x in enumerate((360, 540, 720)):
        ti = 0.05 + i * min(0.18, d / 7)
        els.append(OB("monedas_oro", x, SB - 80, 260, z=0.6, keys=[{"t": 0, "op": 0}, {"t": ti, "op": 1}] + cae(ti, ti + 0.35, SB - 800, SB - 80)))
    return P(CIELO, els, cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "DONATIVOS", "#141414", "#ffd23fe6", 120, y=560)],
             sfx=[(0.3, "ding", -18), (0.5, "ding", -20), (0.7, "ding", -20)])


@v.plano(63, "y con las entradas de los visitantes: una visitante mira hacia arriba y las entradas vuelan")
def _(d):
    els = [*bcn(d), bas("2026", 700, 1100, z=0.35), PZ("visitante", 300, SB + 60, 900, z=0.55)]
    for i, (x0, y0, x1, y1) in enumerate(((100, 1400, 560, 800), (200, 1500, 760, 900), (60, 1300, 900, 1000))):
        ti = 0.05 + i * 0.15
        els.append(OB("entrada", x0, y0, 240, z=0.65, keys=lanza(ti, ti + 0.6, (x0, y0), (x1, y1)) + [{"t": ti, "rot": -20}, {"t": ti + 0.6, "rot": 15}]))
    return P(CIELO, els, cam(1.0, 1.05, (540, 1050)), "corte", hud=[cap(0.15, d - 0.05, "ENTRADAS", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "whoosh", -18)])


@v.plano(70, "en febrero de dos mil veintiséis: la torre más alta de cerca y la cruz que baja colgada de la grúa")
def _(d):
    t = max(0.8, d * 0.8)
    return P(CIELO, [BG("bg_cielo_dubai"), OB("torre_jesus", 540, 1500, 560, z=0.45),
                     OB("cruz", 540, 820, 340, z=0.5, keys=[{"t": 0, "y": 420, "rot": -4}, {"t": t, "y": 820, "rot": 0, "ease": "suave"}])],
             cam(1.0, 1.05, (540, 950)), "corte",
             hud=[contador(0.1, d - 0.05, 2000, 2026, max(0.6, d * 0.5), "", miles=False, tam=130, color="#141414", capsula="#ffd23fe6", y=1180)],
             sfx=[(0.1, "rumor", -18)])


@v.plano(78, "colocaron la cruz de la torre de Jesucristo: la cruz encaja en la punta y destella")
def _(d):
    return P(CIELO, [BG("bg_cielo_dubai"), OB("torre_jesus", 540, 1500, 560, z=0.45),
                     OB("cruz", 540, 856, 340, z=0.5, keys=[{"t": 0, "y": 820}, {"t": 0.3, "y": 856, "ease": "rebote"}]),
                     brillo(540, 820, 300, "#fff6d0", 0.8, 0.55, keys=[{"t": 0, "op": 0}, {"t": 0.3, "op": 1}, {"t": d, "op": 0.4}]),
                     {"tipo": "rayos", "x": 540, "y": 820, "n": 12, "longitud": 500, "apertura": 6, "intensidad": 0.3, "z": 0.3, "anim": {"girar": 10}}],
             cam(1.0, 1.06, (540, 950)), "corte", hud=[cap(0.3, d - 0.05, "LA CRUZ", "#141414", "#ffd23fe6", 130, y=1180)], sfx=[(0.3, "ding", -12), (0.35, "brillo", -14)])


@v.plano(86, "la más alta: ciento setenta y dos metros y medio: una flecha mide la basílica de la base a la cruz")
def _(d):
    al = 1250
    top = pto(500, 0, 540, al)[1]
    return P(CIELO, [*bcn(d), bas("2026", 480, al),
                     flecha([[980, SB - 10], [980, top]], 0.1, max(0.5, d * 0.5), ORO, 10, z=0.6), flecha([[980, top], [980, SB - 10]], 0.1, max(0.5, d * 0.5), ORO, 10, z=0.6)],
             cam(1.0, 1.04, (540, 950)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 172.5, max(0.6, d * 0.5), " M", decimales=1, tam=130, color="#141414", capsula="#ffd23fe6", y=1180)], sfx=[(0.1, "trazo", -18)])


@v.plano(96, "ya es la iglesia más alta del mundo: a su lado sube una catedral gótica y se queda más baja")
def _(d):
    al = 1200
    t = max(0.6, d * 0.5)
    ac = al * 0.93
    top = pto(500, 0, 400, al)[1]
    return P(CIELO, [*bcn(d), bas("2026", 400, al),
                     PZ("catedral", 880, SB, ac, z=0.5, pie=20, keys=[{"t": 0, "y": SB + 600}, {"t": t, "y": SB - ac / 2 + 20 / 1300 * ac, "ease": "salida"}]),
                     flecha([[60, top], [1040, top]], t, t + 0.4, "#ffffffcc", 5, disc=[20, 14], punta=False, z=0.6)],
             cam(1.0, 1.04, (560, 950)), "corte", hud=[cap(0.2, d - 0.05, "LA MÁS ALTA", "#141414", "#ffd23fe6", 120, y=1180)], sfx=[(0.1, "subida", -18), (t, "ding", -16)])


@v.plano(104, "pero todavía faltan cuatro torres: delante aparecen en fantasma las cuatro torres que faltan")
def _(d):
    t = min(0.6, d * 0.4)
    return P(CIELO, [*bcn(d), bas("2026", 540, 1250),
                     bas("completa", 540, 1250, z=0.46, keys=[{"t": 0, "op": 0}, {"t": t, "op": 0.55, "ease": "suave"}, {"t": d, "op": 0.45}])],
             cam(1.0, 1.05, (540, 1000)), "corte", hud=[cap(0.15, d - 0.05, "FALTAN 4", "#ffffff", "#c8301ee6", 120, y=1180)], sfx=[(t, "senal", -16)])


@v.plano(110, "y la fachada principal: un anillo marca la fachada que falta, en el centro")
def _(d):
    x, y = pto(500, 1250)
    return P(CIELO, [*bcn(d), bas("2026", 540, 1250), bas("completa", 540, 1250, z=0.46, keys=[{"t": 0, "op": 0.5}]), senala(x, y, 0.15, d - 0.05, 160, ORO)],
             cam(1.3, 1.4, (x, y - 150)), "corte", hud=[cap(0.15, d - 0.05, "FACHADA", "#141414", "#ffd23fe6", 120, y=560)], sfx=[(0.15, "senal", -18)])


@v.plano(113, "con una escalinata enorme: la escalinata sube peldaño a peldaño hacia la basílica")
def _(d):
    t = max(0.6, d * 0.6)
    return P(CIELO, [*bcn(d), bas("completa", 540, 800, suelo=1000, z=0.4, keys=[{"t": 0, "op": 0.7}]),
                     OB("escalinata", 540, 1240, 1100, z=0.55, keys=[{"t": 0, "ey": 0.1, "y": 1500}, {"t": t, "ey": 1.0, "y": 1240, "ease": "salida"}])],
             cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "ESCALINATA", "#141414", "#2ff3ffe6", 120, y=560)], sfx=[(0.1, "trazo", -18)])


@v.plano(117, "para hacerla habría que derribar edificios de viviendas: los bloques delante de la obra se hunden en una nube de polvo")
def _(d):
    t = max(0.7, d * 0.6)
    els = [*bcn(d), bas("2026", 540, 1100, z=0.35)]
    for i, x in enumerate((250, 830)):
        al = 760
        y0 = SB - al / 2 + 10
        els.append(PZ("viviendas", x, SB + 40, al, z=0.5, pie=10, keys=[{"t": 0, "y": y0 + 40}, {"t": 0.3 + i * 0.1, "y": y0 + 40}, {"t": t + i * 0.1, "y": y0 + 500, "ey": 0.4, "op": 0.6, "ease": "entrada"}]))
    els.append(polvo("#e8d8c0", 60, (60, SB - 300, 1020, SB + 60), 9))
    return P(CIELO, els, cam(1.0, 1.05, (540, 1150)), "corte", hud=[cap(0.15, d - 0.05, "VIVIENDAS", "#ffffff", "#c8301ee6", 120, y=560)],
             sfx=[(0.3, "rumor", -14), (0.6, "golpe", -16)])


@v.plano(125, "la previsión es terminar dentro de unos diez años: la basílica completa, con su fachada y la escalinata, al atardecer")
def _(d):
    return P(TARDE, [BG("bg_cielo_naranja"), bas("completa", 540, 1300, suelo=C.SUELO["bg_cielo_naranja"] + 40, keys=[{"t": 0, "escala": 1.0}, {"t": d, "escala": 1.04}]),
                     OB("sol_dibujo", 900, 500, 200, z=0.1, keys=[{"t": 0, "y": 480}, {"t": d, "y": 560}])],
             cam(1.0, 1.05, (540, 1000)), "corte",
             hud=[contador(0.1, d - 0.05, 0, 10, max(0.6, d * 0.5), " AÑOS", contar_prefijo="≈", tam=130, color="#141414", capsula="#ffd23fe6", y=560)],
             sfx=[(0.1, "subida", -18)], energia=0.7)


@v.plano(134, "¿llegaremos a verla terminada? (bucle): la basílica sube otra vez con la grúa que balancea el bloque")
def _(d):
    al = 1300
    yb = ybas(al)
    return P(CIELO, [*bcn(d), bas("2026", 540, al, keys=[{"t": 0, "y": yb + 260}, {"t": 0.5, "y": yb, "ease": "elastico"}])] + grua_carga(800, d, 0.5, 1500, 900),
             cam(1.0, 1.15, (540, 960)), "corte", sfx=[(0.4, "golpe", -12)])


def micro(fondo, els, txt=None, col="#141414", cap_f="#ffd23fe6", sfx="pop", foco=(540, 1050), y=560):
    def fn(d):
        extra = [brillo(foco[0], foco[1], 380, "#fff0d8", 0.25, 0.3, pulso=[0.1, 0.6]), polvo("#ffffff", 16, (0, 500, 1080, 1400), 13)]
        return P(fondo, els(d) + extra, cam(1.25, 1.4, foco), "corte", hud=[cap(0.0, d - 0.02, txt, col, cap_f, 130, y=y)] if txt else [], sfx=[(0.01, sfx, -18)])
    return fn


v.plano(8, "micro: 144 años, la grúa de cerca")(micro(CIELO, lambda d: [BG("bg_barcelona")] + grua_carga(600, d, 0.5, 1700, 900), "144", sfx="golpe", foco=(700, 900)))
v.plano(20, "micro: la primera piedra de cerca")(micro(SEPIA, lambda d: [BG("bg_campo_1882")] + piedras(1, 0.0, d, 1200, 540, 540), "1882", sfx="golpe", foco=(540, 1150)))
v.plano(92, "micro: la cruz de cerca, brillando")(micro(CIELO, lambda d: [BG("bg_cielo_dubai"), OB("cruz", 540, 900, 700, z=0.5, keys=[{"t": 0, "rot": -2}, {"t": d, "rot": 2}])],
                                                         "172,5 M", sfx="brillo", foco=(540, 950)))
v.plano(108, "micro: cuatro torres")(micro(CIELO, lambda d: [*bcn(d), bas("completa", 540, 1250)], "4", cap_f="#ff3d3de6", col="#ffffff", sfx="golpe", foco=(540, 800)))

golpes(v, n=7, deja=1.0, maximo=0.7)
partir(v, n=2)
v.construir("2026-12-09-banco-m-03-sagrada-familia", version=1, bucle=0.35, musica={"generar": "curiosidad", "semilla": 1271, "db": -13},
            claves=["terminada", "ciento", "cuarenta", "Sagrada", "Familia", "Barcelona", "ochenta", "arquitecto", "Gaudí", "entera", "murió",
                    "veintiséis", "torre", "tanto", "donativos", "entradas", "febrero", "cruz", "Jesucristo", "setenta", "metros", "iglesia",
                    "mundo", "cuatro", "fachada", "escalinata", "derribar", "viviendas", "diez", "años"],
            ep_extra={"sfx_bajo_voz": True})
