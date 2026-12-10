"""Ilustraciones del lote 2026-12-10-banco-e (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
algunas piezas de los bancos del 2026-12-09 (cargados por ruta: el Sol de cerca, el núcleo del Sol, el espacio hondo,
el mar, la calle y el patio de 1839, el laboratorio, el fondo del cuerpo, el mapa de EE. UU.) y añade solo las piezas nuevas:
01 el Sol, la esfera más redonda · 02 el corazón de la gamba en la cabeza · 03 el «OK» de 1839.
Personas genéricas (no son retratos de nadie real) y sin marcas.
Uso: python3 ilus_1210e.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL4  # noqa: E402


def _carga(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _banco(letra):
    return _carga(f"ilus_1209{letra}", os.path.join(RAIZ, "lotes", f"2026-12-09-banco-{letra}", "generadores", f"ilus_1209{letra}.py"))


T03 = _carga("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T25 = T03.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
NOCHE = dict(luz=(-0.4, -0.9), rim="#9fc4ff")
MAR = dict(luz=(-0.6, -0.8), rim="#dbeeff")
CALIDA = dict(luz=(-0.5, -0.85), rim="#ffcf8a")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


# =========================================================================== 01 · el Sol
def sdo(n="sdo"):
    """Observatorio solar en órbita, genérico (900×560): cuerpo plateado con lámina dorada, dos alas de paneles y cuatro
    telescopios que apuntan a la izquierda (hacia el Sol)."""
    w, h = 900, 560
    z = Lz(n, w, h, **SOL)
    for sx in (-1, 1):   # paneles
        x0 = 450 + sx * 150
        x1 = 450 + sx * 430
        g = z.lin((0, 180), (0, 380), [(0, "#4a7ad0"), (0.5, "#1e3a80"), (1, "#0c1a40")])
        z(f'<path d="M{x0} 200 L{x1} 170 L{x1} 390 L{x0} 360 Z" fill="{g}" stroke="#c8d4e8" stroke-width="5"/>')
        for k in range(1, 6):
            xx = x0 + (x1 - x0) * k / 6
            yt = 200 + (170 - 200) * k / 6
            yb = 360 + (390 - 360) * k / 6
            z(f'<path d="M{F(xx)} {F(yt)} L{F(xx)} {F(yb)}" stroke="#9ab4e0" stroke-width="2" opacity="0.7"/>')
        for k in range(1, 4):
            z(f'<path d="M{x0} {200 + 160 * k / 4:.0f} L{x1} {170 + 220 * k / 4:.0f}" stroke="#9ab4e0" stroke-width="2" opacity="0.7"/>')
        z(f'<path d="M{x0} 205 L{(x0 + x1) / 2:.0f} 190" stroke="#ffffff" stroke-width="6" opacity="0.35"/>')
        z(f'<rect x="{min(x0, 450 + sx * 110)}" y="272" width="40" height="16" fill="#9aa4b0"/>')
    cu = z.lin((330, 150), (570, 420), [(0, "#ffffff"), (0.4, "#d8dce4"), (1, "#7a828e")])
    z(f'<rect x="330" y="140" width="240" height="210" rx="10" fill="{cu}"/>')
    au = z.lin((330, 330), (570, 440), [(0, "#ffe08a"), (0.5, "#d8a030"), (1, "#7a4a10")])
    z(f'<path d="M330 330 L570 330 L560 440 Q450 460 340 440 Z" fill="{au}"/>',
      '<path d="M350 360 Q400 350 440 372 Q500 352 550 368 M360 410 Q430 396 520 414" stroke="#fff2b0" stroke-width="4" fill="none" opacity="0.6"/>')
    for k, (y, r) in enumerate(((165, 34), (215, 30), (262, 30), (305, 26))):
        g = z.lin((0, y - r), (0, y + r), [(0, "#f4f6fa"), (0.5, "#aab2be"), (1, "#4a525e")])
        z(f'<rect x="150" y="{y - r}" width="220" height="{2 * r}" rx="{r}" fill="{g}"/>',
          f'<ellipse cx="150" cy="{y}" rx="12" ry="{r}" fill="#1a2030"/><ellipse cx="148" cy="{y - r * 0.3:.0f}" rx="4" ry="{r * 0.35:.0f}" fill="#7ab0ff" opacity="0.8"/>')
    z('<path d="M450 140 L450 70" stroke="#c8ccd4" stroke-width="8"/><ellipse cx="450" cy="62" rx="44" ry="14" fill="#e8ecf2" stroke="#8a929e" stroke-width="3"/>',
      '<path d="M340 150 L560 150" stroke="#ffffff" stroke-width="6" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def observatorio(n="observatorio"):
    """Observatorio de montaña de noche (700×620): cúpula blanca con la rendija abierta y el telescopio asomando,
    sobre un tambor y un zócalo de roca volcánica. Apoyo: abajo del todo (fracción 0,96)."""
    w, h = 700, 620
    z = Lz(n, w, h, **NOCHE)
    sombra_suelo(z, 350, 595, 300)
    roca = z.lin((0, 470), (0, 600), [(0, "#6a4038"), (1, "#2a1614")])
    z(f'<path d="M40 600 Q90 500 200 480 L520 478 Q620 500 670 600 Z" fill="{roca}"/>',
      '<path d="M90 560 Q150 520 220 512 M460 512 Q560 520 620 570" stroke="#8a5a4a" stroke-width="5" fill="none" opacity="0.6"/>')
    tb = z.lin((140, 0), (560, 0), [(0, "#f4f6fa"), (0.5, "#cfd6e0"), (1, "#6a7486")])
    z(f'<rect x="150" y="330" width="400" height="160" fill="{tb}"/>',
      '<rect x="320" y="390" width="56" height="100" rx="6" fill="#2a3040"/><rect x="330" y="400" width="36" height="40" fill="#ffd88a" opacity="0.85"/>',
      '<path d="M150 336 L550 336" stroke="#8a94a6" stroke-width="6"/>')
    cu = z.rad((260, 180), 300, [(0, "#ffffff"), (0.5, "#dfe6ee"), (1, "#5a6478")])
    z(f'<path d="M130 340 A220 220 0 0 1 570 340 Z" fill="{cu}"/>')
    cl = z.clip("M130 340 A220 220 0 0 1 570 340 Z")
    z(f'<g clip-path="{cl}"><path d="M330 100 L400 100 L420 340 L310 340 Z" fill="#0e1424"/>',
      '<path d="M350 330 L392 170" stroke="#c8ccd4" stroke-width="30" stroke-linecap="round"/><ellipse cx="392" cy="168" rx="18" ry="10" fill="#1a2030"/>',
      '<path d="M200 200 A220 220 0 0 1 300 128" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.5"/></g>')
    z.guardar(textura=True)
    return _a(n)


def pelo_zoom(n="pelo_zoom"):
    """Un pelo visto al microscopio (1200×300): cilindro castaño con las escamas de la cutícula."""
    w, h = 1200, 300
    z = Lz(n, w, h, **SALA)
    d = "M0 120 Q600 96 1200 150 L1200 210 Q600 156 0 180 Z"
    g = z.lin((0, 100), (0, 200), [(0, "#e0a878"), (0.35, "#9a5a30"), (0.8, "#4a2410"), (1, "#2a1206")])
    z(f'<path d="{d}" fill="{g}"/>')
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">')
    for k in range(-1, 30):
        x = k * 44
        z(f'<path d="M{x} 90 Q{x + 26} 150 {x} 220" stroke="#2a1206" stroke-width="3" fill="none" opacity="0.45"/>'
          f'<path d="M{x + 4} 100 Q{x + 28} 150 {x + 4} 200" stroke="#ffd8b0" stroke-width="2" fill="none" opacity="0.35"/>')
    z('</g><path d="M0 128 Q600 104 1200 158" stroke="#fff0dc" stroke-width="6" fill="none" opacity="0.55"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_cumbre_noche(L, sem=1271):
    """Cumbre volcánica de noche por encima de las nubes: cielo estrellado, mar de nubes a y≈1250 y conos rojizos delante.
    Suelo (cresta donde se posa el observatorio) a y≈1400."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#02040e"), (0.35, "#0a1440"), (0.6, "#24306a"), (0.66, "#6a5a8a"), (1, "#1a0e10"))))
    r = random.Random(sem)
    for _ in range(260):
        x, y = r.uniform(0, w), r.uniform(0, 1150)
        rr = r.choice((1.2, 1.6, 2.2, 3.0))
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr}" fill="#ffffff" opacity="{r.uniform(0.35, 0.95):.2f}"/>')
    L.add(f'<path d="M-40 700 Q300 520 600 640 Q860 740 1120 560 L1120 820 Q800 900 500 820 Q200 760 -40 900 Z" fill="#b0a8ff" opacity="0.08"/>')
    for k in range(5):   # mar de nubes
        y = 1180 + k * 40
        L.add(f'<path d="M-40 {y} ' + " ".join(f"Q{x + 60} {y - r.uniform(20, 60):.0f} {x + 120} {y}" for x in range(-40, 1120, 120)) +
              f' L1120 {y + 200} L-40 {y + 200} Z" fill="{["#3a4478", "#4a5288", "#5a6098", "#6a6aa0", "#7a74a8"][k]}" opacity="0.9"/>')
    L.add(f'<path d="M-40 1460 Q120 1330 300 1380 Q420 1300 560 1360 Q700 1400 820 1330 Q960 1290 1120 1380 L1120 1920 L-40 1920 Z" fill="{L.lg((0, "#6a3a30"), (1, "#1a0a08"))}"/>',
          f'<path d="M-40 1520 Q200 1420 420 1440 Q640 1460 900 1420 Q1020 1410 1120 1460 L1120 1920 L-40 1920 Z" fill="{L.lg((0, "#4a2620"), (1, "#0e0604"))}"/>')
    for _ in range(60):
        x, y = r.uniform(0, w), r.uniform(1460, 1900)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(6, 20):.0f}" ry="{r.uniform(3, 8):.0f}" fill="#8a5040" opacity="0.5"/>')
    L.add(L.oscuridad(540, 1700, 900, 500, "#000000", 0.5, 0.0, 0.2))
    return {}


# =========================================================================== 02 · la gamba (camarón)
GW, GH = 1100, 560
CARAPAZON = ("M40 198 L170 212 Q250 158 380 163 Q490 166 532 205 L540 302 Q470 338 330 340 Q210 337 165 302 "
             "Q148 272 166 240 L40 198 Z")
# órganos (en px del lienzo de 1100×560; para colocar brillos en el montaje)
ORG = {"cerebro": (205, 232), "estomago": (290, 215), "corazon": (470, 205), "branquias": (370, 312), "rinon": (196, 292),
       "higado": (385, 262), "cola": (760, 250), "antenas": (150, 250)}
VIVA = dict(b="#f0b49a", l="#ffe6d6", s="#b0604a", banda="#e0603a", pata="#f6c6ae")
COCIDA = dict(b="#ff7a3a", l="#ffc8a0", s="#b83a14", banda="#fff0e0", pata="#ff9a60")


def _abdomen(k):
    """Segmentos del abdomen: lista de (centro0, centro1, normal0, normal1, semialto0, semialto1). k: curvaturas por segmento."""
    largos = [72, 70, 68, 66, 62, 66]
    hh = [90, 84, 76, 66, 54, 40, 30]
    x, y, a = 528.0, 252.0, 4.0
    out = []
    for i, L in enumerate(largos):
        a0 = a
        a += k[i]
        am = math.radians((a0 + a) / 2)
        x1, y1 = x + L * math.cos(am), y + L * math.sin(am)
        n0 = (-math.sin(math.radians(a0)), math.cos(math.radians(a0)))
        n1 = (-math.sin(math.radians(a)), math.cos(math.radians(a)))
        out.append(((x, y), (x1, y1), n0, n1, hh[i], hh[i + 1], a))
        x, y = x1, y1
    return out


def _seg_path(c0, c1, n0, n1, h0, h1, panza=1.18, solape=10):
    def P(c, n, s, d=0.0):
        return (c[0] + n[0] * s, c[1] + n[1] * s)
    t0, t1 = P(c0, n0, -h0), P(c1, n1, -h1)
    b0, b1 = P(c0, n0, h0 * panza), P(c1, n1, h1 * panza)
    m = ((c0[0] + c1[0]) / 2, (c0[1] + c1[1]) / 2)
    nm = ((n0[0] + n1[0]) / 2, (n0[1] + n1[1]) / 2)
    tq = (m[0] - nm[0] * (h0 + h1) / 2 * 1.08, m[1] - nm[1] * (h0 + h1) / 2 * 1.08)
    bq = (m[0] + nm[0] * (h0 + h1) / 2 * panza * 1.12, m[1] + nm[1] * (h0 + h1) / 2 * panza * 1.12)
    dx, dy = c1[0] - c0[0], c1[1] - c0[1]
    L = math.hypot(dx, dy) or 1
    e = (dx / L * solape, dy / L * solape)
    t1e, b1e = (t1[0] + e[0], t1[1] + e[1]), (b1[0] + e[0], b1[1] + e[1])
    return (f"M{F(t0[0])} {F(t0[1])} Q{F(tq[0])} {F(tq[1])} {F(t1e[0])} {F(t1e[1])} L{F(b1e[0])} {F(b1e[1])} "
            f"Q{F(bq[0])} {F(bq[1])} {F(b0[0])} {F(b0[1])} Z")


def _gamba(z, c, k, fase=0, rx=False):
    """Gamba de perfil mirando a la izquierda. c: colores; k: curvaturas del abdomen; fase 0/1: patas nadadoras y antenas."""
    segs = _abdomen(k)
    op = 0.28 if rx else 1.0
    linea = "#7af4ff" if rx else c["s"]
    # antenas (detrás)
    ang = 0 if fase == 0 else 1
    z(f'<path d="M176 250 Q40 {120 + ang * 18} 300 {58 + ang * 10} Q700 {8 + ang * 14} 1060 {96 + ang * 20}" stroke="{c["s"] if not rx else "#7af4ff"}" stroke-width="5" fill="none" opacity="{0.9 if not rx else 0.6}"/>',
      f'<path d="M180 258 Q30 {206 - ang * 10} 210 {124 + ang * 8} Q520 {64 + ang * 12} 930 {150 + ang * 12}" stroke="{c["s"] if not rx else "#7af4ff"}" stroke-width="4" fill="none" opacity="{0.8 if not rx else 0.5}"/>',
      f'<path d="M168 244 Q90 236 30 {256 + ang * 6} M168 250 Q100 258 36 {282 + ang * 6}" stroke="{c["s"] if not rx else "#7af4ff"}" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.85"/>')
    # patas andadoras (5 pares, la de atrás más oscura)
    for i in range(5):
        x = 240 + i * 58
        kx = x + (12 if i % 2 else -8)
        col = c["pata"] if not rx else "#7af4ff"
        z(f'<path d="M{x} 326 L{kx} {410 + i * 4} L{kx - 26} {476 + i * 3}" stroke="{col}" stroke-width="8" fill="none" stroke-linejoin="round" stroke-linecap="round" opacity="{0.95 if not rx else 0.55}"/>',
          f'<path d="M{x + 20} 326 L{kx + 26} {404 + i * 4} L{kx + 4} {466 + i * 3}" stroke="{c["s"] if not rx else "#4ac4d8"}" stroke-width="6" fill="none" stroke-linejoin="round" stroke-linecap="round" opacity="0.6"/>')
    # patas nadadoras bajo el abdomen
    for i, (c0, c1, n0, n1, h0, h1, a) in enumerate(segs[:5]):
        m = ((c0[0] + c1[0]) / 2, (c0[1] + c1[1]) / 2)
        b = (m[0] + n0[0] * h0 * 1.1, m[1] + n0[1] * h0 * 1.1)
        sw = (18 if fase == 0 else -14) + i * 2
        tip = (b[0] + math.sin(math.radians(sw)) * 70 + n0[0] * 10, b[1] + math.cos(math.radians(sw)) * 70)
        col = c["pata"] if not rx else "#7af4ff"
        z(f'<path d="M{F(b[0])} {F(b[1])} Q{F(b[0] + 6)} {F(b[1] + 40)} {F(tip[0])} {F(tip[1])}" stroke="{col}" stroke-width="9" fill="none" stroke-linecap="round" opacity="{0.9 if not rx else 0.5}"/>',
          f'<path d="M{F(tip[0])} {F(tip[1])} l-12 18 M{F(tip[0])} {F(tip[1])} l10 18" stroke="{col}" stroke-width="4" opacity="0.7"/>')
    # cola: telson y urópodos
    c0, c1, n0, n1, h0, h1, a = segs[-1]
    ar = math.radians(a)
    dvec = (math.cos(ar), math.sin(ar))
    tip = (c1[0] + dvec[0] * 120, c1[1] + dvec[1] * 120)
    for s in (-1, 1):
        aa = ar + s * math.radians(24)
        uend = (c1[0] + math.cos(aa) * 130, c1[1] + math.sin(aa) * 130)
        g = z.lin(c1, uend, [(0, c["b"]), (1, c["s"])]) if not rx else "#7af4ff"
        z(f'<path d="M{F(c1[0])} {F(c1[1])} Q{F((c1[0] + uend[0]) / 2 - s * dvec[1] * 34)} {F((c1[1] + uend[1]) / 2 + s * dvec[0] * 34)} {F(uend[0])} {F(uend[1])} '
          f'Q{F((c1[0] + uend[0]) / 2 + s * dvec[1] * 10)} {F((c1[1] + uend[1]) / 2 - s * dvec[0] * 10)} {F(c1[0])} {F(c1[1])} Z" fill="{g}" opacity="{0.95 if not rx else 0.25}" stroke="{linea}" stroke-width="2"/>')
    nn = (-dvec[1], dvec[0])
    z(f'<path d="M{F(c1[0] + nn[0] * 18)} {F(c1[1] + nn[1] * 18)} L{F(tip[0])} {F(tip[1])} L{F(c1[0] - nn[0] * 18)} {F(c1[1] - nn[1] * 18)} Z" '
      f'fill="{c["b"] if not rx else "#7af4ff"}" opacity="{1 if not rx else 0.3}" stroke="{linea}" stroke-width="2"/>')
    # segmentos del abdomen (de la cola a la cabeza: el de delante solapa)
    for i in range(len(segs) - 1, -1, -1):
        c0, c1, n0, n1, h0, h1, a = segs[i]
        d = _seg_path(c0, c1, n0, n1, h0, h1)
        if rx:
            z(f'<path d="{d}" fill="#bfe8ff" opacity="{op}" stroke="#7af4ff" stroke-width="3"/>')
            continue
        g = z.lin((c0[0] - n0[0] * h0, c0[1] - n0[1] * h0), (c0[0] + n0[0] * h0 * 1.2, c0[1] + n0[1] * h0 * 1.2),
                  [(0, c["l"]), (0.35, c["b"]), (0.85, c["s"]), (1, z.rimc(mat(c["b"])))])
        z(f'<path d="{d}" fill="{g}" stroke="{c["s"]}" stroke-width="1.5" stroke-opacity="0.6"/>')
        # banda de color en el borde de delante del segmento
        z(f'<path d="M{F(c0[0] - n0[0] * h0 * 0.9)} {F(c0[1] - n0[1] * h0 * 0.9)} L{F(c0[0] + n0[0] * h0)} {F(c0[1] + n0[1] * h0)}" stroke="{c["banda"]}" stroke-width="10" opacity="0.55"/>',
          f'<path d="M{F(c0[0] - n0[0] * h0 * 0.8 + (c1[0] - c0[0]) * 0.2)} {F(c0[1] - n0[1] * h0 * 0.8 + (c1[1] - c0[1]) * 0.2)} '
          f'L{F(c1[0] - n1[0] * h1 * 0.8)} {F(c1[1] - n1[1] * h1 * 0.8)}" stroke="#ffffff" stroke-width="6" opacity="0.45" stroke-linecap="round"/>')
    # caparazón (cabeza y pecho en una pieza)
    if rx:
        z(f'<path d="{CARAPAZON}" fill="#bfe8ff" opacity="{op}" stroke="#7af4ff" stroke-width="4"/>')
    else:
        g = z.lin((300, 160), (300, 345), [(0, c["l"]), (0.3, c["b"]), (0.85, c["s"]), (1, z.rimc(mat(c["b"])))])
        z(f'<path d="{CARAPAZON}" fill="{g}" stroke="{c["s"]}" stroke-width="1.5" stroke-opacity="0.6"/>')
        cl = z.clip(CARAPAZON)
        z(f'<g clip-path="{cl}"><path d="M200 300 Q340 270 520 280" stroke="{c["banda"]}" stroke-width="14" fill="none" opacity="0.4"/>'
          f'<path d="M250 200 Q380 175 500 200" stroke="{c["banda"]}" stroke-width="10" fill="none" opacity="0.35"/>'
          f'<ellipse cx="330" cy="200" rx="140" ry="22" fill="#ffffff" opacity="0.35"/></g>')
    # dientes del rostro
    for i in range(6):
        x = 60 + i * 20
        y = 200 + (212 - 200) * (x - 40) / 130
        z(f'<path d="M{x} {y:.0f} l8 -14 l6 14 Z" fill="{c["s"] if not rx else "#7af4ff"}" opacity="0.9"/>')
    # ojo con su pedúnculo
    z(f'<path d="M190 240 L172 232" stroke="{c["b"] if not rx else "#7af4ff"}" stroke-width="16" stroke-linecap="round"/>',
      '<circle cx="168" cy="230" r="20" fill="#14100e"/><circle cx="161" cy="223" r="6" fill="#ffffff" opacity="0.9"/>')
    if rx:
        _organos(z)


def _organos(z):
    """Órganos dentro de la gamba transparente (rayos X)."""
    segs = _abdomen([4, 6, 8, 9, 10, 9])
    # músculo de la cola
    for c0, c1, n0, n1, h0, h1, a in segs:
        d = _seg_path(c0, c1, n0, n1, h0 * 0.7, h1 * 0.7, panza=1.0, solape=4)
        z(f'<path d="{d}" fill="#ff8aa0" opacity="0.55"/>')
        m = ((c0[0] + c1[0]) / 2, (c0[1] + c1[1]) / 2)
        z(f'<path d="M{F(m[0] - n0[0] * h0 * 0.6)} {F(m[1] - n0[1] * h0 * 0.6)} Q{F(m[0] + 10)} {F(m[1])} {F(m[0] + n0[0] * h0 * 0.6)} {F(m[1] + n0[1] * h0 * 0.6)}" stroke="#ffd0da" stroke-width="3" fill="none" opacity="0.7"/>')
    # intestino (la «vena») por arriba
    pts = [(330, 205), (430, 230), (528, 222)] + [(c1[0] - n1[0] * h1 * 0.55, c1[1] - n1[1] * h1 * 0.55) for c0, c1, n0, n1, h0, h1, a in segs]
    d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts)
    z(f'<path d="{d}" stroke="#8a5a3a" stroke-width="9" fill="none" stroke-linejoin="round" opacity="0.85"/>')
    # branquias (plumas bajo el caparazón)
    for i in range(8):
        x = 270 + i * 28
        z(f'<path d="M{x} 300 Q{x - 10} 318 {x - 4} 336" stroke="#d8f6ff" stroke-width="12" fill="none" stroke-linecap="round" opacity="0.75"/>'
          f'<path d="M{x - 8} 306 l-8 4 M{x - 8} 318 l-9 4 M{x - 6} 330 l-8 4" stroke="#ffffff" stroke-width="2" opacity="0.7"/>')
    # hígado (glándula digestiva)
    z('<ellipse cx="385" cy="262" rx="74" ry="42" fill="#ff9a3a" opacity="0.85"/><ellipse cx="365" cy="250" rx="34" ry="14" fill="#ffd09a" opacity="0.6"/>')
    # estómago con su molinillo
    z('<ellipse cx="290" cy="212" rx="60" ry="38" fill="#ffd23f" opacity="0.92"/><ellipse cx="275" cy="200" rx="26" ry="11" fill="#fff2a8" opacity="0.7"/>',
      '<path d="M270 222 l8 -18 l8 18 M292 224 l8 -18 l8 18" stroke="#ffffff" stroke-width="4" fill="none"/>')
    # corazón
    z('<path d="M440 196 Q452 178 474 182 Q500 184 506 200 Q500 222 474 226 Q450 224 440 196 Z" fill="#ff3d5a"/>',
      '<path d="M452 192 Q470 186 490 192" stroke="#ffb0bc" stroke-width="4" fill="none"/>',
      '<path d="M440 200 Q380 190 330 196 M506 206 Q560 212 600 214" stroke="#ff6a7e" stroke-width="5" fill="none" opacity="0.8"/>')
    # cerebro y «riñón» (glándula antenal)
    z('<ellipse cx="205" cy="232" rx="22" ry="15" fill="#ff9ad0"/><path d="M196 228 q8 -6 16 0" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.7"/>',
      '<circle cx="196" cy="292" r="14" fill="#7dff9a"/><path d="M190 290 q6 -6 12 0" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.7"/>')


CURVA_RECTA = [4, 6, 8, 9, 10, 9]
CURVA_COLETAZO = [24, 30, 34, 34, 32, 28]


def gamba(n, c=VIVA, fase=0, k=None, rx=False, parte=None):
    """Gamba (camarón) de perfil (1100×560), cabeza a la izquierda. parte: None, «cabeza» (x < 534) o «cola» (resto).
    Órganos en px del lienzo: ORG. Las piezas con la misma `k` encajan una encima de otra (mismo lienzo)."""
    z = Lz(n, GW, GH, **MAR)
    if parte:
        cl = z.clip("M0 0 L534 0 L534 560 L0 560 Z" if parte == "cabeza" else "M534 0 L1100 0 L1100 560 L534 560 Z")
        z(f'<g clip-path="{cl}">')
    _gamba(z, c, k or CURVA_RECTA, fase, rx)
    if parte:
        z('</g>')
    z.guardar(textura=not rx)
    return _a(n)


def corazon_gamba(n="corazon_gamba"):
    """Corazón de gamba (600×420): saco pálido y rosado con tres pares de agujeros (ostiolos) y arterias que salen."""
    w, h = 600, 420
    z = Lz(n, w, h, **SALA)
    for d, wd in (("M150 200 Q80 180 20 200", 26), ("M450 210 Q520 220 590 200", 24), ("M300 290 Q300 350 280 410", 22),
                  ("M220 120 Q200 60 160 20", 18), ("M380 120 Q410 60 460 30", 18)):
        z(f'<path d="{d}" stroke="#e86a7a" stroke-width="{wd}" fill="none" stroke-linecap="round"/>'
          f'<path d="{d}" stroke="#ffc0c8" stroke-width="{wd // 3}" fill="none" stroke-linecap="round" opacity="0.6"/>')
    cuerpo = "M150 200 Q160 110 300 100 Q440 108 455 205 Q450 290 300 300 Q160 292 150 200 Z"
    z(f'<path d="{cuerpo}" fill="{z.rad((260, 170), 230, [(0, "#ffd6dc"), (0.5, "#f08a9a"), (1, "#a23a4e")])}"/>')
    for sx in (-1, 1):
        for k, (dx, dy) in enumerate(((95, -40), (115, 20), (85, 70))):
            x, y = 300 + sx * dx, 200 + dy
            z(f'<ellipse cx="{x}" cy="{y}" rx="18" ry="11" fill="#5a1426" transform="rotate({sx * 20} {x} {y})"/>'
              f'<ellipse cx="{x - 3}" cy="{y - 3}" rx="8" ry="4" fill="#ff9aaa" opacity="0.6" transform="rotate({sx * 20} {x} {y})"/>')
    z('<path d="M190 160 Q240 120 310 118" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.5" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def molinillo(n, cerrado=False):
    """Estómago de gamba abierto (700×600) con el molinillo gástrico: un diente central y dos laterales.
    Fotograma abierto / cerrado (mismo lienzo); migas de comida entre los dientes."""
    w, h = 700, 600
    z = Lz(n, w, h, **SALA)
    z('<path d="M130 540 Q170 470 220 440" stroke="#e0a860" stroke-width="60" fill="none" stroke-linecap="round"/>')
    saco = "M110 300 Q110 90 350 80 Q600 90 600 300 Q600 500 350 520 Q110 500 110 300 Z"
    z(f'<path d="{saco}" fill="{z.rad((300, 220), 360, [(0, "#fff0b0"), (0.55, "#f0c050"), (1, "#a06a10")])}"/>')
    z(f'<path d="M150 300 Q150 130 350 122 Q560 130 560 300 Q560 470 350 480 Q150 470 150 300 Z" fill="#5a2a10" opacity="0.75"/>')
    rr = random.Random(5)
    for _ in range(26):
        x, y = rr.uniform(240, 460), rr.uniform(260, 420)
        s = rr.uniform(6, 16) * (0.6 if cerrado else 1)
        z(f'<rect x="{x:.0f}" y="{y:.0f}" width="{s:.0f}" height="{s * 0.8:.0f}" rx="3" fill="#c88a4a" transform="rotate({rr.uniform(0, 90):.0f} {x:.0f} {y:.0f})" opacity="0.9"/>')
    dc = 0 if not cerrado else 70
    dl = 0 if not cerrado else 75

    def diente(pts, eje1, eje2):
        d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts) + " Z"
        g = z.lin(eje1, eje2, [(0, "#ffffff"), (0.4, "#e8e0c8"), (1, "#8a7a5a")])
        z(f'<path d="{d}" fill="{g}" stroke="#5a4a30" stroke-width="3" stroke-linejoin="round"/>')
    # diente central (baja desde arriba)
    diente([(310, 130), (390, 130), (380, 230 + dc), (365, 262 + dc), (350, 240 + dc), (335, 262 + dc), (320, 230 + dc)], (300, 130), (400, 260))
    # laterales (entran desde los lados)
    for s in (-1, 1):
        x0 = 350 + s * 200
        xt = 350 + s * (120 - dl)
        diente([(x0, 270), (x0, 360), (xt + s * 10, 350), (xt, 335), (xt + s * 14, 318), (xt, 300), (xt + s * 10, 284)], (x0, 270), (xt, 360))
    z('<path d="M170 200 Q240 110 360 104" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.5" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def plato(n="plato"):
    """Plato blanco visto desde arriba en tres cuartos (800×300)."""
    w, h = 800, 300
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 400, 240, 360, 50)
    z(f'<ellipse cx="400" cy="150" rx="380" ry="120" fill="{z.lin((0, 30), (0, 270), [(0, "#ffffff"), (1, "#b8bcc4")])}"/>',
      f'<ellipse cx="400" cy="150" rx="280" ry="82" fill="{z.lin((0, 70), (0, 230), [(0, "#d8dce2"), (1, "#ffffff")])}"/>',
      '<ellipse cx="400" cy="150" rx="380" ry="120" fill="none" stroke="#8a90a0" stroke-width="3" opacity="0.6"/>',
      '<path d="M120 110 Q260 50 420 46" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.8" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


# =========================================================================== 03 · el OK
def _letra(cual):
    """Letra O o K en un cuadrado de 100 (y hacia arriba), como trazos gruesos."""
    if cual == "O":
        return '<ellipse cx="50" cy="50" rx="34" ry="40" fill="none" stroke="{c}" stroke-width="{w}"/>'
    return ('<path d="M22 8 L22 92 M26 50 L80 92 M26 50 L80 8" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="square" stroke-linejoin="miter"/>')


def tipo(n, cual):
    """Tipo de imprenta de plomo en tres cuartos (520×640) con la letra en relieve y entintada en la cara de arriba."""
    w, h = 520, 640
    z = Lz(n, w, h, **CALIDA)
    sombra_suelo(z, 260, 612, 230)
    fr = z.lin((70, 0), (340, 0), [(0, "#c8ccd4"), (0.5, "#8a909c"), (1, "#4a505a")])
    z(f'<path d="M70 270 L340 270 L340 600 L70 600 Z" fill="{fr}"/>',
      f'<path d="M340 270 L470 120 L470 450 L340 600 Z" fill="{z.lin((340, 0), (470, 0), [(0, "#5a606a"), (1, "#2a2e36")])}"/>',
      '<path d="M70 470 L340 470 L470 320" stroke="#3a3e46" stroke-width="10" fill="none" opacity="0.6"/>',
      '<path d="M80 280 L80 590" stroke="#ffffff" stroke-width="6" opacity="0.4"/>')
    z(f'<path d="M70 270 L340 270 L470 120 L200 120 Z" fill="{z.lin((70, 270), (470, 120), [(0, "#e8ecf2"), (1, "#9aa0aa")])}"/>')
    tr = "matrix(2.7 0 1.3 -1.5 70 270)"
    le = _letra(cual)
    z(f'<g transform="{tr}">' + le.format(c="#3a3e46", w=22) + '</g>',
      f'<g transform="translate(0 -14) {tr}">' + le.format(c="#121214", w=18) + '</g>',
      f'<g transform="translate(-3 -17) {tr}" opacity="0.5">' + le.format(c="#8a90a0", w=5) + '</g>')
    z.guardar(textura=True)
    return _a(n)


def imprenta(n, baja=False):
    """Prensa de mano de madera de hacia 1830 (820×960): dos postes, cabezal, husillo de hierro, platina, mesa con el
    pliego y la barra. Fotograma arriba / abajo (la platina baja y la barra gira). Apoyo: y≈940."""
    w, h = 820, 960
    z = Lz(n, w, h, **CALIDA)
    sombra_suelo(z, 410, 930, 380)
    m = mat("#7a4a26", "#b07a46", "#3a200e")
    for x in (120, 640):
        g = z.lin((x, 0), (x + 60, 0), [(0, m["l"]), (0.4, m["b"]), (1, m["s"])])
        z(f'<rect x="{x}" y="80" width="60" height="850" fill="{g}"/>')
    g = z.lin((0, 100), (0, 230), [(0, m["l"]), (0.5, m["b"]), (1, m["s"])])
    z(f'<rect x="90" y="100" width="640" height="120" rx="8" fill="{g}"/>',
      f'<rect x="100" y="640" width="620" height="70" fill="{z.lin((0, 640), (0, 710), [(0, m["l"]), (1, m["s"])])}"/>',
      '<rect x="230" y="616" width="360" height="24" fill="#2a2e36"/>',
      '<path d="M250 600 L570 600 L580 616 L240 616 Z" fill="#f4ecd6"/>',
      '<path d="M270 606 L540 606 M270 610 L520 610" stroke="#8a8070" stroke-width="2"/>')
    yp = 440 if not baja else 560
    hi = z.lin((390, 0), (430, 0), [(0, "#9aa0aa"), (0.5, "#4a505a"), (1, "#1a1c20")])
    z(f'<rect x="392" y="220" width="36" height="{yp - 220}" fill="{hi}"/>')
    for y in range(240, yp - 10, 22):
        z(f'<path d="M392 {y} L428 {y + 10}" stroke="#c8ccd4" stroke-width="3" opacity="0.6"/>')
    z(f'<rect x="250" y="{yp}" width="320" height="40" rx="4" fill="{z.lin((0, yp), (0, yp + 40), [(0, "#c8ccd4"), (1, "#3a3e46")])}"/>',
      f'<rect x="380" y="{yp - 60}" width="60" height="60" rx="6" fill="#2a2e36"/>')
    a = math.radians(-18 if not baja else 28)
    cx, cy = 410, yp - 30
    ex, ey = cx + 330 * math.cos(a), cy + 330 * math.sin(a)
    z(f'<path d="M{cx} {cy} L{F(ex)} {F(ey)}" stroke="#2a2e36" stroke-width="18" stroke-linecap="round"/>',
      f'<circle cx="{F(ex)}" cy="{F(ey)}" r="20" fill="{z.rad((ex - 6, ey - 6), 22, [(0, "#b07a46"), (1, "#3a200e")])}"/>')
    z('<path d="M130 110 L130 900" stroke="#ffe0b0" stroke-width="6" opacity="0.35"/>')
    z.guardar(textura=True)
    return _a(n)


def periodico_1839(n="periodico_1839"):
    """Periódico de 1839 inventado (700×920): papel amarillento, cabecera sin nombre (filetes y adorno), cuatro columnas de
    texto gris y un recuadro resaltado en la segunda columna (centro ≈ (262, 540)) donde va la broma."""
    w, h = 700, 920
    z = Lz(n, w, h, **CALIDA)
    sombra_suelo(z, 350, 900, 320, 30)
    pap = "M30 30 L670 24 L676 890 Q350 902 24 892 Z"
    z(f'<path d="{pap}" fill="{z.lin((0, 0), (700, 900), [(0, "#fbf2d6"), (0.6, "#efe0b4"), (1, "#c8b07a")])}"/>')
    z('<path d="M60 70 L640 66 M60 160 L640 156 M60 166 L640 162" stroke="#3a3024" stroke-width="3"/>',
      '<path d="M300 100 Q350 80 400 100 Q350 120 300 100 Z" fill="#3a3024" opacity="0.8"/>',
      '<path d="M110 112 L270 112 M430 112 L590 112" stroke="#3a3024" stroke-width="10" opacity="0.55"/>')
    r = random.Random(39)
    for col in range(4):
        x0 = 60 + col * 148
        z(f'<path d="M{x0 + 140} 180 L{x0 + 140} 860" stroke="#3a3024" stroke-width="1.5" opacity="0.5"/>' if col < 3 else "")
        y = 190
        while y < 860:
            if col == 1 and 490 <= y <= 590:
                y += 12
                continue
            ln = r.uniform(0.7, 1.0) * 128
            z(f'<path d="M{x0} {y} L{x0 + ln:.0f} {y}" stroke="#5a5040" stroke-width="4" opacity="0.55"/>')
            y += 12 if r.random() > 0.08 else 26
    z('<rect x="204" y="490" width="128" height="100" fill="#ffe680" opacity="0.65"/><rect x="204" y="490" width="128" height="100" fill="none" stroke="#c0392b" stroke-width="5"/>')
    z('<path d="M30 30 L676 890" stroke="#ffffff" stroke-width="0" />')
    z.guardar(textura=True)
    return _a(n)


def pluma_tintero(n="pluma_tintero"):
    """Pluma de ave en un tintero de cristal oscuro (440×600). Apoyo: y≈580."""
    w, h = 440, 600
    z = Lz(n, w, h, **CALIDA)
    sombra_suelo(z, 200, 575, 150)
    z(f'<path d="M90 420 Q90 380 130 372 L270 372 Q310 380 310 420 L310 540 Q300 572 200 576 Q100 572 90 540 Z" fill="{z.lin((90, 0), (310, 0), [(0, "#3a4a6a"), (0.4, "#1a2234"), (1, "#06080e")])}"/>',
      '<rect x="160" y="340" width="80" height="40" rx="8" fill="#141824"/><path d="M110 420 L110 530" stroke="#ffffff" stroke-width="8" opacity="0.35"/>')
    pl = "M206 350 Q260 200 400 30 Q380 140 300 230 Q250 290 214 352 Z"
    z(f'<path d="{pl}" fill="{z.lin((210, 350), (400, 30), [(0, "#e8e0d0"), (1, "#ffffff")])}"/>',
      '<path d="M210 350 Q300 190 398 34" stroke="#a89a80" stroke-width="3" fill="none"/>')
    for k in range(10):
        t = 0.2 + k * 0.075
        x, y = 210 + (398 - 210) * t, 350 + (34 - 350) * t
        z(f'<path d="M{F(x)} {F(y)} l{-18 + k} {-6}" stroke="#c8bca0" stroke-width="2" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def pancarta_ok(n="pancarta_ok"):
    """Pancarta de campaña de 1840 (900×720) en dos varas: tela crema con franjas rojas y azules y «OK» grande en azul.
    Apoyo de las varas: y≈700."""
    w, h = 900, 720
    z = Lz(n, w, h, **SOL)
    for x in (90, 810):
        z(f'<rect x="{x - 10}" y="60" width="20" height="640" fill="{z.lin((x - 10, 0), (x + 10, 0), [(0, "#c89a60"), (1, "#5a3a1a")])}"/>',
          f'<circle cx="{x}" cy="56" r="16" fill="#d8b040"/>')
    tela = "M100 90 Q450 130 800 90 L800 420 Q450 460 100 420 Z"
    z(f'<path d="{tela}" fill="{z.lin((0, 90), (0, 460), [(0, "#fff6e0"), (1, "#e0caa0")])}"/>')
    cl = z.clip(tela)
    z(f'<g clip-path="{cl}"><path d="M90 116 Q450 156 810 116" stroke="#c0392b" stroke-width="24" fill="none"/>'
      f'<path d="M90 400 Q450 440 810 400" stroke="#2a4a8a" stroke-width="24" fill="none"/>'
      f'<path d="M300 140 Q340 300 290 420 M560 150 Q600 300 560 430" stroke="#b89a6a" stroke-width="6" fill="none" opacity="0.5"/></g>')
    z('<g transform="matrix(2.4 0 0 -2.2 200 380)">' + _letra("O").format(c="#1e3a7a", w=22) + '</g>',
      '<g transform="matrix(2.4 0 0 -2.2 460 380)">' + _letra("K").format(c="#1e3a7a", w=22) + '</g>')
    z.guardar(textura=True)
    return _a(n)


def guirnalda(n="guirnalda"):
    """Guirnalda de banderines lisos rojos, blancos y azules colgada de lado a lado (1080×240)."""
    w, h = 1080, 240
    z = Lz(n, w, h, **SOL)
    z('<path d="M0 30 Q540 150 1080 30" stroke="#3a2a1a" stroke-width="4" fill="none"/>')
    cols = ["#c0392b", "#f4ecd6", "#2a4a8a"]
    for i in range(15):
        t = (i + 0.5) / 15
        x = 1080 * t
        y = 30 + 4 * 120 * t * (1 - t)
        c = cols[i % 3]
        z(f'<path d="M{F(x - 30)} {F(y)} L{F(x + 30)} {F(y)} L{F(x)} {F(y + 80)} Z" fill="{c}"/>'
          f'<path d="M{F(x - 30)} {F(y)} L{F(x)} {F(y + 80)}" stroke="#ffffff" stroke-width="3" opacity="0.3"/>')
    z.guardar(textura=False)
    return _a(n)


def bg_imprenta(L, sem=1281):
    """Taller de imprenta de 1839: paredes de tablas, ventana con luz de día arriba a la izquierda, cajas de tipos en
    estanterías, pliegos colgados a secar y suelo de tablas (suelo a y≈1460)."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#5a3a22"), (0.7, "#3a2414"), (1, "#1a0e06"))))
    r = random.Random(sem)
    for k in range(14):
        x = k * 80 + r.uniform(-6, 6)
        L.add(f'<path d="M{x:.0f} 0 L{x:.0f} 1460" stroke="#2a1608" stroke-width="4" opacity="0.6"/>')
    L.add(f'<rect x="80" y="260" width="330" height="440" fill="{L.lg((0, "#fff4d0"), (1, "#e0c890"))}"/>',
          '<path d="M245 260 L245 700 M80 480 L410 480" stroke="#3a2414" stroke-width="16"/>',
          '<rect x="80" y="260" width="330" height="440" fill="none" stroke="#2a1608" stroke-width="20"/>')
    L.add(L.luz(260, 520, 700, 900, "#ffd890", 0.45))
    L.add(f'<path d="M410 300 L1080 760 L1080 1460 L410 1460 Z" fill="#ffe0a0" opacity="0.06"/>')
    for fila in range(3):   # cajas de tipos
        y = 330 + fila * 170
        L.add(f'<rect x="520" y="{y}" width="500" height="130" fill="#6a4426"/><rect x="520" y="{y + 126}" width="500" height="14" fill="#2a1608"/>')
        for cx in range(10):
            for cy in range(3):
                L.add(f'<rect x="{528 + cx * 49}" y="{y + 8 + cy * 39}" width="43" height="33" fill="#2a1a0e"/>'
                      f'<rect x="{530 + cx * 49}" y="{y + 30 + cy * 39}" width="39" height="8" fill="#8a909c" opacity="0.5"/>')
    L.add('<path d="M0 150 Q540 210 1080 150" stroke="#2a1608" stroke-width="4" fill="none"/>')
    for i in range(6):
        x = 100 + i * 170
        y = 150 + 4 * 60 * (x / 1080) * (1 - x / 1080)
        L.add(f'<rect x="{x}" y="{y:.0f}" width="120" height="150" fill="#f4ecd6" opacity="0.92"/>'
              f'<path d="M{x + 14} {y + 30:.0f} l90 0 M{x + 14} {y + 50:.0f} l80 0 M{x + 14} {y + 70:.0f} l92 0 M{x + 14} {y + 90:.0f} l70 0" stroke="#7a7060" stroke-width="5" opacity="0.5"/>')
    L.add(f'<rect x="0" y="1460" width="{w}" height="460" fill="{L.lg((0, "#7a4e2a"), (1, "#2a1608"))}"/>')
    for k in range(9):
        y = 1470 + k * k * 6
        L.add(f'<path d="M0 {y} L{w} {y}" stroke="#2a1608" stroke-width="3" opacity="0.6"/>')
    L.add(L.oscuridad(540, 900, 1000, 1500, "#0a0502", 0.55, 0.0, 0.25))
    return {}


PER1 = _pj(nombre="per1", peinado="corto", pelo="#2a1a10", top=mat("#3a2a22", "#6a5040", "#1a120c"), prenda="chaqueta",
           pant=mat("#4a4038"), edad=25, calzado="zapato", bota=mat("#1a1410"))
PER2 = _pj(nombre="per2", peinado="rizado", pelo="#6a3a1a", top=mat("#2e4a3a", "#4e7a5e", "#142a1e"), prenda="abrigo",
           pant=mat("#3a3a40"), edad=27, calzado="zapato", bota=mat("#1a1410"), piel=PIEL4, iris="#3d5a7a")
PER3 = _pj(nombre="per3", peinado="peinado60", pelo="#a8783a", top=mat("#5a2a2a", "#8a4a4a", "#2a1010"), prenda="chaqueta",
           pant=mat("#2e3440"), edad=24, calzado="zapato", bota=mat("#2a1d14"), piel=PIEL2)
CANDIDATO = _pj(nombre="cand", peinado="peinado60", pelo="#d8d4cc", top=mat("#1e2028", "#3a3e4a", "#0a0a10"), prenda="abrigo",
                pant=mat("#2a2a30"), edad=57, calzado="zapato", bota=mat("#1a1410"))


def personas():
    _a(busto("per1_rie", PER1, "rie", ang=4, luz=CALIDA))
    _a(busto("per2_rie", PER2, "rie", ang=-4, luz=CALIDA))
    _a(busto("per3_sonrie", PER3, "sonrisa_d", ang=3, luz=CALIDA))
    T25.p_de_pie("per1_pie", PER1, 0, "sonrisa", 0, luz=CALIDA)
    T25.p_de_pie("per2_pie", PER2, 0, "rie", 0, luz=CALIDA)
    T25.p_de_pie("per3_pie", PER3, 1, "sonrisa_d", 0, luz=CALIDA)
    T25.p_de_pie("per1_vitorea", PER1, 3, "rie", 0, luz=SOL)
    T25.p_de_pie("per3_vitorea", PER3, 3, "rie", 0, luz=SOL)
    T25.p_de_pie("cand_saluda", CANDIDATO, 3, "sonrisa", 0, luz=SOL)
    _a(busto("cand_cara", CANDIDATO, "sonrisa", ang=-3, luz=SOL))
    _a(busto("cand_triste", CANDIDATO, "cansado", ang=4, luz=SALA))


# =========================================================================== generar
def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    hechas = os.path.exists(os.path.join(dirsvg, "bg_cuerpo.svg"))
    if not hechas:
        # piezas de los bancos del 2026-12-09 (cargadas por ruta)
        B = _banco("b"); ilus.OUT = dirsvg; B.sol_grande()
        Fm = _banco("f"); ilus.OUT = dirsvg; Fm.sol_disco()
        A = _banco("a"); ilus.OUT = dirsvg
        G = _banco("g"); ilus.OUT = dirsvg; G.mapa_eeuu()
        K = _banco("k"); ilus.OUT = dirsvg; K.quinque()
        Ee = _banco("e")
        J = _banco("j")
        Lb = _banco("l")
        M = _banco("m")
        fondos_ajenos = ((B.bg_nucleo_sol, "bg_nucleo_sol", 1211), (Ee.bg_espacio_hondo, "bg_espacio_hondo", 1251), (A.bg_oceano, "bg_oceano", 1211),
                         (J.bg_rocas_marea, "bg_rocas_marea", 1232), (K.bg_calle_1839, "bg_calle_1839", 1305), (K.bg_patio_1839, "bg_patio_1839", 1304),
                         (Lb.bg_laboratorio, "bg_laboratorio", 1302), (M.bg_cuerpo, "bg_cuerpo", 1261))
        for f, nombre, sem in fondos_ajenos:
            L = IE.Lienzo(nombre, 1080, 1920, sem)
            f(L)
            L.guardar(dirsvg, nombre)
    ilus.OUT = dirsvg
    # 01
    sdo(); observatorio(); pelo_zoom()
    # 02
    gamba("gamba_a", VIVA, 0); gamba("gamba_b", VIVA, 1); gamba("gamba_rx", VIVA, 0, rx=True)
    gamba("gamba_coletazo", VIVA, 1, k=CURVA_COLETAZO)
    gamba("gamba_cocida", COCIDA, 0); gamba("cabeza_cocida", COCIDA, 0, parte="cabeza"); gamba("cola_cocida", COCIDA, 0, parte="cola")
    gamba("cabeza_viva", VIVA, 0, parte="cabeza"); gamba("cola_viva", VIVA, 0, parte="cola")
    corazon_gamba(); molinillo("molinillo_a"); molinillo("molinillo_b", True); plato()
    # 03
    tipo("tipo_o", "O"); tipo("tipo_k", "K"); imprenta("imprenta_a"); imprenta("imprenta_b", True)
    periodico_1839(); pluma_tintero(); pancarta_ok(); guirnalda()
    personas()
    for i, (f, nombre) in enumerate(((bg_cumbre_noche, "bg_cumbre_noche"), (bg_imprenta, "bg_imprenta"))):
        L = IE.Lienzo(nombre, 1080, 1920, 10050 + i * 13)
        f(L)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
