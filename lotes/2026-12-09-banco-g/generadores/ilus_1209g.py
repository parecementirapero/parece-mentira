"""Ilustraciones del lote 2026-12-09-banco-g (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12)
y añade solo las piezas nuevas: 01 Valles Marineris · 02 el estornudo al mirar al sol · 03 las líneas de Nazca.
Las figuras de Nazca son dibujo propio (trazos inventados con el estilo de las figuras, no calcos de fotos); sus trazos
están en FIGURAS para que el generador los dibuje con `flecha` (la figura se va trazando en pantalla).
Uso: python3 ilus_1209g.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL3, PIEL4, mix, CONTORNO  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T03 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T03)
T25 = T03.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
MARTE = dict(luz=(-0.7, -0.6), rim="#ffd8b0")
DESIERTO = dict(luz=(-0.8, -0.6), rim="#fff0c8")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _encima(src, dst, svg):
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


def _pl(pts):
    return "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts)


# =========================================================================== 01 · Valles Marineris
VALLES = [(250, 372), (300, 380), (350, 392), (400, 398), (450, 402), (500, 410), (545, 422), (590, 440), (630, 462)]


def marte(n, canon=True):
    """Marte (800×800, radio 330): óxido con manchas oscuras, casquete polar, tres volcanes pequeños a la izquierda
    y, si canon, la gran grieta de Valles Marineris cruzando el ecuador."""
    z = Lz(n, 800, 800, **MARTE)
    R = 330
    cl = z.clip(f"M{400 - R} 400 A{R} {R} 0 1 0 {400 + R} 400 A{R} {R} 0 1 0 {400 - R} 400 Z")
    z(f'<circle cx="400" cy="400" r="{R + 36}" fill="{z.rad((400, 400), R + 36, [(0.8, "#ff9a5a", 0.35), (1, "#ff9a5a", 0)])}"/>',
      f'<circle cx="400" cy="400" r="{R}" fill="{z.rad((320, 300), R * 1.2, [(0, "#f0a070"), (0.45, "#cf6a3a"), (1, "#8a3a1a")])}"/>',
      f'<g clip-path="{cl}">')
    r = random.Random(21)
    for _ in range(26):   # manchas oscuras de albedo
        x, y = r.uniform(120, 700), r.uniform(200, 650)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(30, 90))}" ry="{F(r.uniform(12, 34))}" fill="#6a2a14" opacity="{r.uniform(0.15, 0.35):.2f}" transform="rotate({F(r.uniform(-20, 20))} {F(x)} {F(y)})"/>')
    for _ in range(40):   # cráteres
        x, y, rr = r.uniform(120, 700), r.uniform(120, 700), r.uniform(4, 14)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="#7a3418" opacity="0.35"/><circle cx="{F(x - rr * 0.3)}" cy="{F(y - rr * 0.3)}" r="{F(rr * 0.7)}" fill="#f4b88a" opacity="0.25"/>')
    for x, y, rr in ((150, 300, 20), (185, 345, 18), (215, 395, 18)):   # volcanes de Tharsis (pequeños, sin protagonismo)
        z(f'<circle cx="{x}" cy="{y}" r="{rr + 10}" fill="#d88a5a" opacity="0.7"/><circle cx="{x}" cy="{y}" r="{rr * 0.45}" fill="#6a2a14" opacity="0.8"/>')
    if canon:
        d = _pl(VALLES)
        z(f'<path d="{d}" stroke="#f6c49a" stroke-width="44" fill="none" stroke-linecap="round" opacity="0.55"/>',
          f'<path d="{d}" stroke="#5a1a0c" stroke-width="30" fill="none" stroke-linecap="round"/>',
          f'<path d="{d}" stroke="#2a0a04" stroke-width="12" fill="none" stroke-linecap="round"/>')
        for (x0, y0), dx, dy in (((330, 386), 20, -40), ((420, 400), 30, -36), ((470, 405), -10, 38), ((560, 428), 30, 34)):   # cañones laterales
            z(f'<path d="M{x0} {y0} l{dx} {dy}" stroke="#4a1608" stroke-width="12" stroke-linecap="round"/>')
        z(f'<path d="{_pl([(x, y - 14) for x, y in VALLES])}" stroke="#ffd8b8" stroke-width="4" fill="none" opacity="0.7"/>')
    z('<ellipse cx="400" cy="92" rx="150" ry="40" fill="#fff6f0" opacity="0.9"/><ellipse cx="380" cy="84" rx="90" ry="20" fill="#ffffff"/>',
      f'<circle cx="400" cy="400" r="{R}" fill="{z.rad((310, 300), R * 1.3, [(0, "#ffffff", 0.16), (0.55, "#000000", 0.0), (0.85, "#1a0500", 0.4), (1, "#100200", 0.8)])}"/></g>',
      '<path d="M140 300 Q190 160 330 100" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.3" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def _canon_arriba(z, x0, x1, ym, ancho, sem, tierra=False):
    """Cañón visto desde arriba: banda serpenteante oscura con paredes claras y cañones laterales."""
    r = random.Random(sem)
    n = 14
    pts = [(x0 + (x1 - x0) * k / n, ym + ancho * 0.35 * math.sin(k * 0.9 + sem) + r.uniform(-ancho * 0.08, ancho * 0.08)) for k in range(n + 1)]
    pared, fondo, borde = (("#e8905a", "#5a1e0c", "#ffd0a8") if not tierra else ("#e07a40", "#3a5a8a", "#ffe0b0"))
    d = _pl(pts)
    z(f'<path d="{d}" stroke="{borde}" stroke-width="{F(ancho * 1.6)}" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="0.5"/>',
      f'<path d="{d}" stroke="{pared}" stroke-width="{F(ancho * 1.2)}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<path d="{d}" stroke="{mix(pared, "#000", 0.35)}" stroke-width="{F(ancho * 0.7)}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<path d="{d}" stroke="{fondo}" stroke-width="{F(ancho * 0.3)}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    for k in range(1, n, 2):
        x, y = pts[k]
        s = r.choice((-1, 1))
        z(f'<path d="M{F(x)} {F(y)} q{F(ancho * 0.4)} {F(s * ancho * 0.6)} {F(ancho * 0.2)} {F(s * ancho * 1.3)}" stroke="{mix(pared, "#000", 0.4)}" stroke-width="{F(ancho * 0.22)}" fill="none" stroke-linecap="round"/>')
    z(f'<path d="{_pl([(x, y - ancho * 0.55) for x, y in pts])}" stroke="#ffffff" stroke-width="{F(max(2, ancho * 0.05))}" fill="none" opacity="0.5"/>')


def valles_arriba(n="valles_arriba"):
    """Valles Marineris visto desde arriba (1600×420): llanura rojiza y el cañón a lo largo, de punta a punta."""
    w, h = 1600, 420
    z = Lz(n, w, h, **MARTE)
    z(f'<rect x="0" y="0" width="{w}" height="{h}" rx="40" fill="{z.lin((0, 0), (0, h), [(0, "#d88a58"), (1, "#b0582c")])}"/>')
    r = random.Random(3)
    for _ in range(80):
        x, y, rr = r.uniform(20, w - 20), r.uniform(20, h - 20), r.uniform(3, 12)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="#7a3418" opacity="0.3"/>')
    _canon_arriba(z, 60, w - 60, h / 2, 110, 8)
    z.guardar(textura=True)
    return _a(n)


def gran_canon_arriba(n="gran_canon_arriba"):
    """El Gran Cañón de la Tierra visto desde arriba, a la misma escala que `valles_arriba` (160×70)."""
    w, h = 160, 70
    z = Lz(n, w, h, **SOL)
    z(f'<rect x="0" y="0" width="{w}" height="{h}" rx="12" fill="#c89a5a"/>')
    _canon_arriba(z, 10, w - 10, h / 2, 20, 4, tierra=True)
    z(f'<rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="12" fill="none" stroke="#ffffff" stroke-width="4"/>')
    z.guardar(textura=False)
    return _a(n)


EEUU = [(40, 170), (70, 110), (150, 80), (330, 82), (460, 90), (520, 120), (560, 150), (610, 140), (640, 170), (700, 150), (760, 120),
        (830, 100), (900, 70), (950, 90), (920, 150), (870, 190), (850, 250), (820, 320), (780, 370), (800, 440), (790, 500), (740, 450),
        (680, 400), (600, 410), (540, 450), (470, 470), (430, 520), (380, 470), (300, 430), (240, 420), (190, 380), (120, 340), (70, 280), (40, 220)]


def mapa_eeuu(n="mapa_eeuu"):
    """Silueta sencilla de Estados Unidos (sin Alaska ni banderas), 1000×560, tierra verde-ocre con relieve suave."""
    w, h = 1000, 560
    z = Lz(n, w, h, **SOL)
    d = _pl(EEUU) + " Z"
    z(f'<path d="{d}" fill="#000" opacity="0.25" transform="translate(10 14)"/>',
      f'<path d="{d}" fill="{z.lin((0, 80), (0, 520), [(0, "#9ab86a"), (0.5, "#c8b070"), (1, "#a8804a")])}"/>')
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">', '<path d="M240 80 L300 470" stroke="#8a6a40" stroke-width="60" opacity="0.35"/>',
      '<path d="M720 120 L700 420" stroke="#6a8a4a" stroke-width="40" opacity="0.35"/>',
      f'<path d="{d}" fill="{z.lin((0, 0), (w, h), [(0, "#ffffff", 0.2), (0.5, "#ffffff", 0), (1, "#000000", 0.25)])}"/></g>',
      f'<path d="{d}" fill="none" stroke="#fff6e0" stroke-width="5" opacity="0.8"/>')
    z.guardar(textura=True)
    return _a(n)


def corte_canon(n, marte_=True):
    """Corte de un cañón a escala (1000×1400, la roca sigue hacia abajo hasta el borde del lienzo): Valles Marineris (hondo, rojizo) o el Gran Cañón (poco hondo, mismo ancho de lienzo).
    El hueco se pinta con el color del cielo/aire para que se lea la profundidad. Escala: 7 km ≈ 560 px."""
    w, h = 1000, 1400
    z = Lz(n, w, h, **(MARTE if marte_ else SOL))
    prof = 560 if marte_ else 145
    cols = (["#c86a3a", "#a8502a", "#d47a48", "#8a3e1e", "#b85e32", "#7a3418", "#a04a24"] if marte_ else
            ["#d8804a", "#f0b070", "#c0603a", "#e8a060", "#a8502e", "#c87048"])
    y0 = 90
    cx = w / 2
    sup, fon = (760, 160) if marte_ else (300, 60)
    yb = y0 + prof
    nb = len(cols)
    alto = (h - y0) / nb
    izq = f"M0 {y0} L{F(cx - sup / 2)} {y0} L{F(cx - fon / 2 - 60)} {F(y0 + prof * 0.5)} L{F(cx - fon / 2)} {F(yb)} L{F(cx - fon / 2)} {h} L0 {h} Z"
    der = f"M{w} {y0} L{F(cx + sup / 2)} {y0} L{F(cx + fon / 2 + 70)} {F(y0 + prof * 0.55)} L{F(cx + fon / 2)} {F(yb)} L{F(cx + fon / 2)} {h} L{w} {h} Z"
    fondo = f"M{F(cx - fon / 2 - 2)} {F(yb)} L{F(cx + fon / 2 + 2)} {F(yb)} L{F(cx + fon / 2 + 2)} {h} L{F(cx - fon / 2 - 2)} {h} Z"
    cols = cols * 2
    nb = len(cols)
    alto = (h - y0) / nb
    for p in (izq, der, fondo):
        cl = z.clip(p)
        z(f'<g clip-path="{cl}">')
        for k, c in enumerate(cols):
            z(f'<rect x="0" y="{F(y0 + k * alto)}" width="{w}" height="{F(alto + 1)}" fill="{c}"/>')
        z(f'<rect x="0" y="0" width="{w}" height="{h}" fill="{z.lin((0, 0), (w, 0), [(0, "#ffffff", 0.12), (0.45, "#000000", 0.0), (0.55, "#000000", 0.3), (1, "#000000", 0.1)])}"/>',
          '</g>')
    z(f'<path d="M0 {y0} L{F(cx - sup / 2)} {y0}" stroke="#ffe0c0" stroke-width="5"/><path d="M{F(cx + sup / 2)} {y0} L{w} {y0}" stroke="#ffe0c0" stroke-width="5"/>')
    r = random.Random(2 if marte_ else 4)
    for _ in range(14):   # piedras caídas en el fondo
        x = r.uniform(cx - fon / 2 + 10, cx + fon / 2 - 10)
        z(f'<ellipse cx="{F(x)}" cy="{F(yb - 6)}" rx="{F(r.uniform(6, 14))}" ry="{F(r.uniform(4, 8))}" fill="{mix(cols[-1], "#000", 0.3)}"/>')
    z.guardar(textura=True)
    return _a(n)


def corteza(n, fase):
    """La corteza de Marte en corte (1000×1000; el magma llena la mitad de abajo). fase 0: plana, con el magma que empuja debajo de los volcanes; 1: se hincha y
    se estira, con grietas; 2: un bloque se hunde entre dos fallas: nace el cañón."""
    w, h = 1000, 1000
    z = Lz(n, w, h, **MARTE)
    z(f'<rect x="0" y="420" width="{w}" height="580" fill="{z.lin((0, 420), (0, 1000), [(0, "#ff8a2a"), (0.25, "#c8401a"), (1, "#3a0a04")])}"/>')
    z(f'<ellipse cx="200" cy="470" rx="260" ry="{90 + 40 * min(fase, 1)}" fill="{z.rad((200, 470), 260, [(0, "#ffe08a"), (0.5, "#ff9a3a", 0.8), (1, "#ff6a1a", 0)])}"/>')
    hinch = [0, 70, 80][fase]
    def sup(x):
        return 250 - hinch * math.exp(-((x - 260) / 300) ** 2)
    cols = ["#d4804a", "#b05a30", "#c87040", "#8a4020", "#a85a32"]
    xs = [k * 20 for k in range(51)]
    hueco = (560, 700) if fase else None
    gap = [0, 26, 10][fase]
    hund = [0, 0, 120][fase]
    if fase:   # hueco oscuro entre los bloques (grietas y, en la fase 2, el cañón)
        z(f'<path d="{_pl([(x, sup(x) - 2) for x in xs if 520 <= x <= 740])} L740 432 L520 432 Z" fill="#2a0c04"/>')
    for k, c in enumerate(cols):
        t0, t1 = k / len(cols), (k + 1) / len(cols)
        def yy(x, t): return sup(x) + (430 - sup(x)) * t
        for bloque in ((0, 560), (560, 700), (700, 1000)) if fase else ((0, 1000),):
            a, b = bloque
            dx = (-gap if a == 0 else gap if a == 700 else 0)
            dy = hund if a == 560 else 0
            top = [(x + dx, yy(x, t0) + dy) for x in xs if a <= x <= b]
            bot = [(x + dx, yy(x, t1) + dy) for x in reversed(xs) if a <= x <= b]
            z(f'<path d="{_pl(top + bot)} Z" fill="{c}"/>')
    if fase:
        for xg in (560 - gap / 2, 700 + gap / 2):
            z(f'<path d="M{F(xg)} {F(sup(xg) - 4)} L{F(xg + (gap if xg > 600 else -gap) * 0.2)} 430" stroke="#2a0a04" stroke-width="{F(max(4, gap * 0.8))}" opacity="0.85"/>')
    if fase == 2:   # el hueco del cañón con sombra
        z(f'<path d="M{F(560)} {F(sup(560))} L{F(560)} {F(sup(560) + hund)} L700 {F(sup(700) + hund)} L700 {F(sup(700))} Z" fill="#000" opacity="0.18"/>')
    for x in (130, 230):   # volcanes encima
        y = sup(x)
        z(f'<path d="M{x - 70} {F(y + 4)} L{x - 10} {F(y - 70)} L{x + 10} {F(y - 70)} L{x + 70} {F(y + 4)} Z" fill="{z.lin((x - 70, 0), (x + 70, 0), [(0, "#e8a070"), (1, "#8a4020")])}"/>')
    z(f'<path d="{_pl([(x, sup(x)) for x in xs if x < 560 - gap])}" stroke="#ffd8b0" stroke-width="5" fill="none" opacity="0.8"/>')
    z.guardar(textura=True)
    return _a(n)


def pedrusco(n="pedrusco"):
    w, h = 260, 200
    z = Lz(n, w, h, **MARTE)
    z(f'<path d="M30 150 L50 70 L120 30 L200 50 L235 120 L210 175 L90 185 Z" fill="{z.lin((40, 40), (220, 180), [(0, "#e8a070"), (0.5, "#a8542a"), (1, "#5a2410")])}"/>',
      '<path d="M50 70 L120 30 L200 50 L130 80 Z" fill="#f4c49a" opacity="0.6"/><path d="M130 80 L210 175" stroke="#4a1a08" stroke-width="4" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def mariner(n="mariner"):
    """Sonda genérica de los años setenta (inspirada en las Mariner, sin marcas): cuerpo octogonal, cuatro paneles en cruz y antena."""
    w, h = 900, 620
    z = Lz(n, w, h, **SOL)
    panel = z.lin((0, 0), (0, 1), [(0, "#3a5aa8"), (1, "#1a2a5a")])
    for ang in (-28, 28, 152, 208):
        z(f'<g transform="rotate({ang} 450 330)"><rect x="520" y="300" width="330" height="60" rx="6" fill="{panel}"/>'
          + "".join(f'<path d="M{x} 302 L{x} 358" stroke="#8aa0d8" stroke-width="2" opacity="0.6"/>' for x in range(560, 850, 40))
          + '<path d="M450 330 L520 330" stroke="#c8ccd2" stroke-width="10"/></g>')
    oct_ = _pl([(450 + 95 * math.cos(math.radians(22.5 + 45 * k)), 330 + 70 * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]) + " Z"
    z(f'<path d="{oct_}" fill="{z.lin((360, 260), (540, 400), [(0, "#f6e2a8"), (0.5, "#d8b860"), (1, "#8a6a2a")])}"/>',
      f'<path d="{oct_}" fill="none" stroke="#6a5020" stroke-width="3"/>',
      '<path d="M450 260 L450 170" stroke="#c8ccd2" stroke-width="8"/>',
      f'<ellipse cx="450" cy="160" rx="110" ry="34" fill="{z.lin((340, 0), (560, 0), [(0, "#ffffff"), (1, "#9aa0a8")])}"/><ellipse cx="450" cy="152" rx="80" ry="20" fill="#c8ccd2"/>',
      '<rect x="420" y="395" width="60" height="70" rx="8" fill="#3a3e44"/><circle cx="450" cy="440" r="16" fill="#1a1c20"/><circle cx="445" cy="435" r="5" fill="#8ab0ff"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_valles(L, sem=1221):
    """Desde el borde de Valles Marineris: cielo de Marte, la pared de enfrente por capas, el fondo en sombra y el borde
    rocoso donde se pisa (suelo a y≈1500)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#c8a07a"), (0.18, "#e8c49a"), (0.32, "#f0d2aa")), h=760))
    L.add(L.luz(780, 260, 300, 260, "#fff4e0", 0.6), '<circle cx="780" cy="260" r="26" fill="#fff8ec" opacity="0.9"/>')
    # pared de enfrente (lejos): capas horizontales con espolones
    for k, (y, c) in enumerate(((560, "#d8a888"), (640, "#c88a68"), (730, "#b0704e"), (830, "#9a5a3e"))):
        pts = [(-20, y)]
        x = -20
        while x < w + 40:
            x += r.uniform(40, 110)
            pts.append((x, y + r.uniform(-30, 30) - (40 if r.random() < 0.3 else 0)))
        L.add(f'<path d="{_pl(pts)} L{w + 40} 1300 L-20 1300 Z" fill="{c}"/>')
        for _ in range(14):
            xx = r.uniform(0, w)
            L.add(f'<path d="M{xx:.0f} {y + 20:.0f} l{r.uniform(-20, 20):.0f} {r.uniform(60, 120):.0f}" stroke="{mix(c, "#000", 0.25)}" stroke-width="{r.uniform(6, 14):.0f}" opacity="0.5" stroke-linecap="round"/>')
    L.add(L.bruma(600, 300, "#f0d0a8", 0.45))
    # el fondo del cañón, hondo y en sombra
    L.add(L.rect(L.lg((0, "#6a2e1a"), (0.5, "#3a160a"), (1, "#1a0804")), y=930, h=600))
    L.add(L.bruma(930, 200, "#c88a60", 0.35))
    for _ in range(20):
        x = r.uniform(0, w)
        L.add(f'<ellipse cx="{x:.0f}" cy="{r.uniform(1050, 1250):.0f}" rx="{r.uniform(30, 90):.0f}" ry="{r.uniform(8, 18):.0f}" fill="#7a3a20" opacity="0.5"/>')
    # borde cercano (donde se pisa): roca rojiza con piedras
    borde = "M-20 1420 Q200 1380 420 1410 Q640 1440 820 1400 Q960 1380 1100 1420 L1100 1940 L-20 1940 Z"
    L.add(f'<path d="{borde}" fill="{L.lg((0, "#c8703e"), (0.3, "#9a4a24"), (1, "#4a1a0a"))}"/>',
          '<path d="M-20 1420 Q200 1380 420 1410 Q640 1440 820 1400 Q960 1380 1100 1420" stroke="#ffc89a" stroke-width="6" fill="none" opacity="0.7"/>')
    for _ in range(40):
        x, y = r.uniform(0, w), r.uniform(1450, h)
        rr = r.uniform(6, 26)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr:.0f}" ry="{rr * 0.55:.0f}" fill="#5a200c" opacity="0.6"/><ellipse cx="{x - rr * 0.2:.0f}" cy="{y - rr * 0.2:.0f}" rx="{rr * 0.6:.0f}" ry="{rr * 0.3:.0f}" fill="#e89a68" opacity="0.4"/>')
    L.add(L.polvo(40, 0, 500, w, 1400, "#ffe0c0", 2.4, 0.4, sem))
    return {}


# =========================================================================== 02 · el estornudo al mirar al sol
CHICA = _pj(nombre="ach", fem=True, peinado="melena", pelo="#2a1a10", top=mat("#e8762a", "#ffa860", "#9a4210"), prenda="polar",
            pant=mat("#2e3440"), calzado="zapato", bota=mat("#3a2a1e"), edad=28, piel=PIEL2, iris="#4a2a14")
BACON = _pj(nombre="bacon", peinado="corto", pelo="#4a3020", barba="#4a3020", top=mat("#26222a", "#4a4452", "#100e12"), prenda="abrigo",
            pant=mat("#26222a"), edad=55, piel=PIEL4, iris="#4a3a2a")
PADRE = _pj(nombre="padre", peinado="corto", pelo="#1e1612", barba="#2a1d14", top=mat("#2f6fb0", "#5f9ae0", "#173a66"), prenda="camisa",
            pant=mat("#3a3f4a"), calzado="zapato", bota=mat("#3a2a1e"), edad=40, piel=PIEL3, labio="#8a4a40")
MADRE = _pj(nombre="madre", fem=True, peinado="coleta", pelo="#2a1a10", top=mat("#e8762a", "#ffa860", "#9a4210"), prenda="polar",
            pant=mat("#2e3440"), calzado="zapato", bota=mat("#3a2a1e"), edad=38, piel=PIEL2, iris="#4a2a14")
HIJA = _pj(nombre="hija", fem=True, peinado="melena", pelo="#2a1a10", top=mat("#e0a92e", "#ffd060", "#8a6010"), prenda="camiseta", manga="corta",
           pantalon="corto", pant=mat("#3a76b8"), calzado="zapato", bota=mat("#e8e4dc"), edad=9, piel=PIEL2, iris="#4a2a14")
HIJO = _pj(nombre="hijo", peinado="nino", pelo="#1e1612", top=mat("#4f9a5a", "#80c88a", "#2a5a30"), prenda="camiseta", manga="corta",
           pantalon="corto", pant=mat("#3a3f4a"), calzado="zapato", bota=mat("#e8e4dc"), edad=8, piel=PIEL3)


def _spray(cx, cy, s=1.0, sem=5, dirx=1):
    """Gotitas y vaho de un estornudo saliendo hacia delante (dirx=1 → derecha; dirx=0 → hacia la cámara, en abanico)."""
    r = random.Random(sem)
    out = ""
    for _ in range(70):
        if dirx:
            d = r.uniform(20, 360) * s
            a = math.radians(r.uniform(-28, 28))
            x, y = cx + dirx * d * math.cos(a), cy + d * math.sin(a)
        else:
            a = math.radians(r.uniform(0, 360))
            d = r.uniform(30, 330) * s
            x, y = cx + d * math.cos(a), cy + d * math.sin(a) * 0.75 + 40 * s
        rr = r.uniform(3, 11) * s
        out += f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="#e8f6ff" opacity="{r.uniform(0.55, 0.95):.2f}"/>'
        out += f'<circle cx="{F(x - rr * 0.3)}" cy="{F(y - rr * 0.3)}" r="{F(rr * 0.35)}" fill="#ffffff"/>'
    for k in range(4):
        rr = (60 + k * 50) * s
        out += f'<ellipse cx="{F(cx + (dirx * rr * 0.8 if dirx else 0))}" cy="{F(cy + (0 if dirx else 50 * s))}" rx="{F(rr)}" ry="{F(rr * 0.55)}" fill="#ffffff" opacity="{0.16 - k * 0.03:.2f}"/>'
    return out


def estornudo(n="estornudo"):
    """Nube de gotitas de un estornudo hacia la cámara (700×520)."""
    z = Lz(n, 700, 520, **SOL)
    z(_spray(350, 200, 1.0, 9, 0))
    z.guardar(textura=False)
    return _a(n)


GORGUERA = ('<g>' + "".join(f'<ellipse cx="{F(450 + 118 * math.cos(math.radians(a)))}" cy="{F(560 + 34 * math.sin(math.radians(a)))}" rx="30" ry="26" '
                            f'fill="#fbf8f0" stroke="#c8c0b0" stroke-width="3"/>' for a in range(0, 360, 20)) + '</g>')


def cabeza_nervios(n="cabeza_nervios"):
    """Cabeza de perfil (mira a la derecha) en corte transparente: el ojo, el nervio de la luz (óptico, cian) hasta el cerebro
    y el nervio de la nariz (trigémino, amarillo) que pasa muy cerca. 900×1000."""
    w, h = 900, 1000
    z = Lz(n, w, h, **SALA)
    s = 7.0
    cab = f'<path d="{CONTORNO["perfil"]}" transform="translate(430 430) scale({s})"/>'
    z(f'<g fill="{z.lin((0, 80), (0, 800), [(0, "#3a4a8a", 0.55), (1, "#1a2050", 0.55)])}" stroke="#9ab4ff" stroke-width="0.6">{cab}</g>',
      f'<path d="M330 700 L300 1000 L620 1000 L560 760" fill="#2a3470" opacity="0.55"/>')
    # cerebro
    z(f'<path d="M150 330 Q140 160 330 110 Q520 80 600 200 Q640 290 600 360 Q520 420 400 410 Q260 420 190 400 Q150 380 150 330 Z" '
      f'fill="{z.rad((380, 260), 300, [(0, "#f2a0c0"), (1, "#b05a80")])}" opacity="0.9"/>')
    for k in range(9):
        x = 200 + k * 45
        z(f'<path d="M{x} 150 q20 40 0 80 q-20 40 0 80 q20 30 0 60" stroke="#8a3a5a" stroke-width="4" fill="none" opacity="0.45"/>')
    # ojo
    z(f'<circle cx="610" cy="420" r="40" fill="{z.rad((600, 410), 40, [(0, "#ffffff"), (1, "#d8dce8")])}"/>',
      '<circle cx="636" cy="420" r="16" fill="#4a7a5a"/><circle cx="641" cy="420" r="7" fill="#0a0a0a"/><circle cx="644" cy="415" r="3" fill="#ffffff"/>')
    # nariz (cavidad)
    z('<path d="M650 500 Q690 540 676 576 Q640 586 622 556 Z" fill="#c86a7a" opacity="0.85"/>')
    z.guardar(textura=True)
    return _a(n)


# trazos de los nervios (en coordenadas de la pieza `cabeza_nervios`, 900×1000) para dibujarlos con `flecha`
NERVIO_OPTICO = [(575, 425), (520, 420), (460, 395), (400, 350)]
NERVIO_NARIZ = [(400, 470), (470, 470), (540, 480), (600, 510), (640, 540)]


def adn(n="adn"):
    """Doble hélice de ADN (300×900), azul y naranja."""
    w, h = 300, 900
    z = Lz(n, w, h, **SALA)
    p1, p2 = [], []
    for k in range(61):
        y = 30 + k * 14
        a = k * 0.35
        p1.append((150 + 100 * math.sin(a), y))
        p2.append((150 - 100 * math.sin(a), y))
    for k in range(0, 61, 3):
        z(f'<path d="M{F(p1[k][0])} {F(p1[k][1])} L{F(p2[k][0])} {F(p2[k][1])}" stroke="{("#ff3df2", "#2ff3ff", "#5dff8a", "#ffd23f")[k // 3 % 4]}" stroke-width="7" stroke-linecap="round" opacity="0.85"/>')
    z(f'<path d="{_pl(p1)}" stroke="#4a8aff" stroke-width="16" fill="none" stroke-linecap="round"/>',
      f'<path d="{_pl(p2)}" stroke="#ff8a3a" stroke-width="16" fill="none" stroke-linecap="round"/>',
      f'<path d="{_pl([(x - 4, y - 4) for x, y in p1])}" stroke="#cfe0ff" stroke-width="4" fill="none" opacity="0.6"/>')
    z.guardar(textura=False)
    return _a(n)


# =========================================================================== 03 · las líneas de Nazca (dibujo propio)
def _circ(cx, cy, r, n=14, a0=0):
    return [(cx + r * math.cos(math.radians(a0 + 360 * k / n)), cy + r * math.sin(math.radians(a0 + 360 * k / n))) for k in range(n + 1)]


def _espiral_pts(cx, cy, r0, r1, vueltas, n=40, a0=0):
    return [(cx + (r0 + (r1 - r0) * k / n) * math.cos(a0 + vueltas * 2 * math.pi * k / n),
             cy + (r0 + (r1 - r0) * k / n) * math.sin(a0 + vueltas * 2 * math.pi * k / n)) for k in range(n + 1)]


def _espejo(pts):
    return [(1000 - x, y) for x, y in pts]


_ALA = [(455, 430), (250, 380), (90, 330), (130, 380), (70, 400), (130, 430), (80, 460), (160, 480), (120, 510), (220, 515), (455, 500)]
FIGURAS = {
    # colibrí con las alas abiertas: pico hacia arriba, cola en abanico (trazo continuo por partes)
    "colibri": [
        [(500, 60), (500, 290)],
        _circ(500, 330, 42, 16, -90),
        [(470, 368), (455, 430)] + _ALA[1:] + [(445, 560), (450, 640), (470, 700)],
        [(530, 368), (545, 430)] + _espejo(_ALA)[1:] + [(555, 560), (550, 640), (530, 700)],
        [(470, 700), (380, 900), (430, 880), (450, 940), (490, 890), (510, 890), (550, 940), (570, 880), (620, 900), (530, 700)],
    ],
    # mono con la cola en espiral y manos grandes
    "mono": [
        _circ(300, 230, 62, 16),
        [(270, 290), (240, 420), (250, 560), (300, 620), (360, 600), (380, 460), (340, 292)],
        [(250, 360), (140, 430), (90, 540), (60, 560), (75, 590), (95, 565), (100, 600), (120, 572), (130, 600), (140, 560)],
        [(370, 360), (480, 400), (540, 480), (520, 520), (560, 520), (550, 560), (580, 550), (570, 590), (600, 570)],
        [(270, 600), (200, 720), (160, 800), (210, 820)],
        [(340, 610), (400, 730), (420, 810), (470, 820)],
        [(360, 570), (520, 640), (660, 640)] + _espiral_pts(760, 560, 110, 6, 2.2, 48, math.pi * 0.7),
    ],
    # araña: cuerpo ovalado, cabeza y ocho patas dobladas
    "arana": [
        [(500 + 110 * math.cos(math.radians(a)), 560 + 170 * math.sin(math.radians(a))) for a in range(0, 361, 20)],
        _circ(500, 340, 55, 16),
    ] + [[(500 + s * 100, 470 + k * 60), (500 + s * (250 + 20 * k), 380 + k * 90 - 120), (500 + s * (380 + 30 * k), 470 + k * 150 - 60)]
         for k in range(4) for s in (-1, 1)],
    # llama (figura pequeña de ladera): cuerpo, cuello largo, orejas y cuatro patas
    "llama": [
        [(250, 520), (250, 300), (230, 220), (270, 180), (290, 230), (310, 180), (340, 240), (380, 270), (320, 300), (310, 470), (700, 470),
         (760, 430), (780, 470), (740, 520), (740, 760), (700, 760), (690, 560), (600, 560), (590, 760), (550, 760), (540, 560), (400, 560),
         (390, 760), (350, 760), (340, 560), (300, 560), (290, 760), (250, 760), (250, 520)],
        _circ(285, 260, 8, 8),
    ],
    # humanoide con cabeza de rayos (figura pequeña de ladera)
    "humanoide": [
        _circ(500, 280, 110, 18),
        _circ(460, 270, 16, 8), _circ(540, 270, 16, 8), [(470, 330), (500, 345), (530, 330)],
    ] + [[(500 + 125 * math.cos(math.radians(a)), 280 + 125 * math.sin(math.radians(a))), (500 + 185 * math.cos(math.radians(a)), 280 + 185 * math.sin(math.radians(a)))]
         for a in range(-160, 0, 30)] + [
        [(430, 400), (380, 700), (620, 700), (570, 400)],
        [(420, 470), (280, 560), (250, 640)], [(580, 470), (720, 560), (750, 640)],
        [(440, 700), (430, 900)], [(560, 700), (570, 900)],
    ],
}


def figura_nazca(n, clave, color="#f6e8cc", g=22):
    """Una figura de Nazca dibujada con trazos claros sobre transparente (1000×1000)."""
    z = Lz(n, 1000, 1000, **DESIERTO)
    for tr in FIGURAS[clave]:
        z(f'<path d="{_pl(tr)}" stroke="#5a2a12" stroke-width="{g + 10}" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="0.25"/>')
    for tr in FIGURAS[clave]:
        z(f'<path d="{_pl(tr)}" stroke="{color}" stroke-width="{g}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_pampa(L, sem=1231, lineas=True):
    """La pampa de Nazca vista desde arriba: grava rojiza oscura con motas, quebradas secas y líneas rectas y trapecios claros."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#9a5a3a"), (0.5, "#8a4a2e"), (1, "#7a3e26"))))
    for _ in range(900):
        x, y = r.uniform(0, w), r.uniform(0, h)
        rr = r.uniform(1.5, 5)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.1f}" fill="{r.choice(("#5a2a18", "#6a3420", "#b07050", "#3a1a10"))}" opacity="{r.uniform(0.3, 0.7):.2f}"/>')
    for _ in range(6):   # manchas de grava más clara/oscura
        L.add(f'<ellipse cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, h):.0f}" rx="{r.uniform(150, 400):.0f}" ry="{r.uniform(80, 200):.0f}" fill="{r.choice(("#b07a54", "#6a3420"))}" opacity="0.25" filter="url(#blur40)"/>')
    for k in range(3):   # quebradas secas
        x = r.uniform(100, 980)
        pts = [(x, -20)]
        y = -20
        while y < h + 20:
            y += r.uniform(60, 140)
            x += r.uniform(-60, 60)
            pts.append((x, y))
        L.add(f'<path d="{_pl(pts)}" stroke="#d8b494" stroke-width="{r.uniform(14, 26):.0f}" fill="none" opacity="0.35" stroke-linejoin="round"/>',
              f'<path d="{_pl(pts)}" stroke="#4a2414" stroke-width="5" fill="none" opacity="0.4"/>')
    if lineas:
        for _ in range(7):   # líneas rectas larguísimas
            x0, y0 = r.uniform(-200, w + 200), -50
            x1, y1 = x0 + r.uniform(-900, 900), h + 50
            L.add(f'<path d="M{x0:.0f} {y0} L{x1:.0f} {y1}" stroke="#e8cfae" stroke-width="{r.uniform(6, 14):.0f}" opacity="0.55"/>')
        for _ in range(2):   # trapecios
            cx, cy = r.uniform(150, 900), r.uniform(200, 1700)
            a = r.uniform(-40, 40)
            L.add(f'<path d="M{cx - 60:.0f} {cy - 260:.0f} L{cx + 60:.0f} {cy - 260:.0f} L{cx + 150:.0f} {cy + 260:.0f} L{cx - 150:.0f} {cy + 260:.0f} Z" fill="#d8b896" opacity="0.45" transform="rotate({a:.0f} {cx:.0f} {cy:.0f})"/>')
    L.add(L.luz(300, 300, 700, 600, "#fff0d8", 0.25))
    return {}


def bg_pampa_suelo(L, sem=1232):
    """La pampa a ras de suelo: llanura rojiza hasta las colinas, cielo limpio y caminos claros que se pierden (suelo y≈1300)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    ys = 1060
    L.add(L.rect(L.lg((0, "#3a8ad0"), (0.6, "#a8d2ee"), (1, "#f2e0c4")), h=ys + 10))
    L.add(L.luz(220, 360, 380, 360, "#fff4d8", 0.8), '<circle cx="220" cy="360" r="60" fill="#fffbe8"/>')
    L.add(f'<path d="M-20 {ys} L-20 930 Q150 880 300 920 Q450 860 620 910 Q800 850 1100 920 L1100 {ys} Z" fill="#c89a7a" opacity="0.8"/>',
          f'<path d="M-20 {ys} L-20 990 Q300 960 560 990 Q820 960 1100 990 L1100 {ys} Z" fill="#a8704e"/>')
    L.add(L.bruma(ys - 120, 160, "#f6e2c8", 0.5))
    L.add(L.rect(L.lg((0, "#a8623e"), (0.4, "#8a4a2e"), (1, "#5a2a18")), y=ys, h=h - ys))
    for _ in range(500):
        y = r.uniform(ys, h)
        k = (y - ys) / (h - ys)
        x = r.uniform(-20, w + 20)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{1.5 + 9 * k:.1f}" ry="{0.8 + 4 * k:.1f}" fill="{r.choice(("#4a2010", "#5a2a18", "#c08060"))}" opacity="{r.uniform(0.4, 0.8):.2f}"/>')
    for x0, x1 in ((420, 260), (560, 900), (700, 1500)):   # caminos claros en perspectiva (la línea vista desde el suelo)
        L.add(f'<path d="M{x0 - 4} {ys} L{x0 + 4} {ys} L{x1 + 50} {h} L{x1 - 50} {h} Z" fill="#e0c2a0" opacity="0.55"/>')
    return {}


def corte_nazca(n="corte_nazca"):
    """Cómo se hacían, de cerca y desde arriba en diagonal (1000×700): el suelo cubierto de piedras rojizas oscuras y una franja
    ya despejada por el centro que deja ver la tierra clara; las piedras quitadas, amontonadas en los bordes."""
    w, h = 1000, 700
    z = Lz(n, w, h, **DESIERTO)
    suelo = "M80 60 L920 60 L1000 680 L0 680 Z"
    z(f'<path d="{suelo}" fill="{z.lin((0, 60), (0, 680), [(0, "#8a4a2e"), (1, "#6a3420")])}"/>')
    franja = "M440 60 L560 60 L640 680 L360 680 Z"
    z(f'<path d="{franja}" fill="{z.lin((0, 60), (0, 680), [(0, "#e8d2b2"), (1, "#f6e6cc")])}"/>')
    r = random.Random(11)
    for _ in range(700):
        y = r.uniform(70, 670)
        k = (y - 60) / 620
        xl, xr = 80 - 80 * k, 920 + 80 * k
        fl, fr = 440 - 80 * k, 560 + 80 * k
        x = r.uniform(xl, xr)
        borde = abs(x - fl) < 26 + 14 * k or abs(x - fr) < 26 + 14 * k
        if fl + 6 < x < fr - 6 and not borde:
            continue
        rr = (5 + 13 * k) * r.uniform(0.7, 1.3) * (1.25 if borde else 1)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(rr)}" ry="{F(rr * 0.65)}" fill="{r.choice(("#7a3418", "#6a2a12", "#8a4020", "#5a2410", "#9a4a28"))}"/>'
          f'<ellipse cx="{F(x - rr * 0.25)}" cy="{F(y - rr * 0.25)}" rx="{F(rr * 0.5)}" ry="{F(rr * 0.25)}" fill="#d08a60" opacity="0.55"/>')
    z(f'<path d="{suelo}" fill="{z.lin((0, 60), (0, 680), [(0, "#fff0d8", 0.25), (0.3, "#000000", 0), (1, "#000000", 0.15)])}"/>')
    z.guardar(textura=True)
    return _a(n)


def piedra_roja(n="piedra_roja"):
    w, h = 160, 110
    z = Lz(n, w, h, **DESIERTO)
    z(f'<path d="M15 70 Q20 25 70 18 Q130 15 145 55 Q150 90 100 98 Q35 100 15 70 Z" fill="{z.lin((20, 20), (140, 100), [(0, "#b0603a"), (0.5, "#7a3418"), (1, "#4a1a08")])}"/>',
      '<path d="M40 40 Q70 25 110 30" stroke="#e0a07a" stroke-width="7" fill="none" opacity="0.6" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def avioneta(n="avioneta"):
    """Avioneta de hélice de los años treinta, de perfil (1000×460, mira a la derecha), ala alta, motor redondo y tren fijo; sin marcas."""
    w, h = 1000, 460
    z = Lz(n, w, h, **SOL)
    cuerpo = "M90 215 Q140 185 330 170 L760 160 Q840 160 850 230 Q840 290 760 290 L330 270 Q150 255 90 235 Z"
    z('<path d="M150 210 L95 90 L175 90 L245 200 Z" fill="#b8302a"/><path d="M110 220 L40 225 L60 245 L150 240 Z" fill="#9a2420"/>',
      f'<path d="{cuerpo}" fill="{z.lin((0, 160), (0, 290), [(0, "#f6ecd4"), (0.5, "#d8c8a0"), (1, "#7a6a4a")])}"/>',
      '<path d="M100 232 L330 262 L770 280" stroke="#b8302a" stroke-width="12" fill="none"/>',
      '<path d="M560 170 Q600 120 680 128 L700 165 Z" fill="#9ac0e0" opacity="0.95"/><path d="M590 160 L640 128" stroke="#5a6a7a" stroke-width="4"/>',
      f'<path d="M400 118 L760 112 Q790 118 760 134 L400 140 Q380 130 400 118 Z" fill="{z.lin((0, 112), (0, 140), [(0, "#e0483a"), (1, "#8a2018")])}"/>',
      '<path d="M500 140 L470 175 M700 134 L720 165" stroke="#5a4a3a" stroke-width="7"/>',
      f'<ellipse cx="850" cy="225" rx="40" ry="68" fill="{z.lin((810, 0), (890, 0), [(0, "#9a9aa0"), (1, "#3a3a40")])}"/>',
      '<path d="M890 225 L912 225" stroke="#2a2a2a" stroke-width="16"/><ellipse cx="918" cy="225" rx="12" ry="170" fill="#d8d8d8" opacity="0.35"/>',
      '<path d="M915 60 L921 390" stroke="#4a4a4a" stroke-width="6" opacity="0.7"/>',
      '<path d="M620 285 L590 370 M690 285 L720 370 M590 370 L720 370" stroke="#3a3a3a" stroke-width="8"/>',
      '<circle cx="590" cy="380" r="28" fill="#2a2a2a"/><circle cx="590" cy="380" r="10" fill="#8a8a8a"/><circle cx="720" cy="380" r="28" fill="#2a2a2a"/><circle cx="720" cy="380" r="10" fill="#8a8a8a"/>',
      '<path d="M150 205 L760 170" stroke="#ffffff" stroke-width="6" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def avioneta_arriba(n="avioneta_arriba"):
    """Avioneta vista desde arriba (800×700, morro arriba), para cruzar sobre la pampa."""
    w, h = 800, 700
    z = Lz(n, w, h, **SOL)
    z(f'<path d="M400 40 Q440 60 440 160 L440 560 Q430 640 400 660 Q370 640 360 560 L360 160 Q360 60 400 40 Z" fill="{z.lin((360, 0), (440, 0), [(0, "#f2e8d0"), (1, "#a8987a")])}"/>',
      f'<path d="M40 230 L760 230 Q770 290 740 300 L60 300 Q30 290 40 230 Z" fill="{z.lin((0, 230), (0, 300), [(0, "#c83a30"), (1, "#8a2018")])}"/>',
      '<path d="M260 580 L540 580 L520 620 L280 620 Z" fill="#b8302a"/>',
      '<ellipse cx="400" cy="200" rx="26" ry="40" fill="#9ac0e0"/>',
      '<ellipse cx="400" cy="34" rx="150" ry="10" fill="#c8c8c8" opacity="0.45"/>',
      '<path d="M60 240 L740 240" stroke="#ffffff" stroke-width="5" opacity="0.4"/>')
    z.guardar(textura=True)
    return _a(n)


def pantalla_ia(n="pantalla_ia"):
    """Monitor genérico con una foto aérea de la pampa y recuadros verdes donde la máquina ve figuras (900×760, sin marcas)."""
    w, h = 900, 760
    z = Lz(n, w, h, **SALA)
    z('<rect x="40" y="30" width="820" height="540" rx="22" fill="#1a1c22"/>',
      f'<rect x="66" y="56" width="768" height="488" fill="{z.lin((0, 56), (0, 544), [(0, "#9a5a3a"), (1, "#7a3e26")])}"/>')
    r = random.Random(4)
    for _ in range(300):
        z(f'<circle cx="{F(r.uniform(70, 830))}" cy="{F(r.uniform(60, 540))}" r="{F(r.uniform(1, 3))}" fill="#4a2010" opacity="0.5"/>')
    z('<path d="M70 500 L830 120" stroke="#e8cfae" stroke-width="6" opacity="0.6"/><path d="M300 60 L500 540" stroke="#e8cfae" stroke-width="4" opacity="0.5"/>')
    for cx, cy, s, clave in ((230, 220, 0.14, "llama"), (560, 380, 0.13, "humanoide"), (700, 190, 0.11, "llama")):
        for tr in FIGURAS[clave]:
            z(f'<path d="{_pl([(cx + (x - 500) * s, cy + (y - 500) * s) for x, y in tr])}" stroke="#f2e0c4" stroke-width="4" fill="none" opacity="0.8"/>')
        z(f'<rect x="{F(cx - 85)}" y="{F(cy - 85)}" width="170" height="170" fill="none" stroke="#5dff8a" stroke-width="6"/>'
          f'<rect x="{F(cx - 85)}" y="{F(cy - 112)}" width="80" height="26" fill="#5dff8a"/>')
    z('<path d="M420 570 L480 570 L500 680 L400 680 Z" fill="#8a8e96"/><rect x="320" y="680" width="260" height="26" rx="10" fill="#6a6e76"/>',
      '<path d="M90 70 L380 70" stroke="#ffffff" stroke-width="10" opacity="0.08"/>')
    z.guardar(textura=True)
    return _a(n)


NAZCA1 = _pj(nombre="naz1", peinado="corto", pelo="#140e0a", top=mat("#b8462a", "#e07a50", "#6a2010"), prenda="camiseta", manga="corta",
             pantalon="corto", pant=mat("#e8d4b0", "#fff0d0", "#a8906a"), calzado="zapato", bota=mat("#8a6a4a"), edad=30, piel=PIEL3, labio="#8a4a40")
NAZCA2 = _pj(nombre="naz2", fem=True, peinado="coleta", pelo="#140e0a", top=mat("#e8d4b0", "#fff0d0", "#a8906a"), prenda="camiseta", manga="corta",
             pantalon="corto", pant=mat("#2a6a7a", "#4a9aaa", "#123a44"), calzado="zapato", bota=mat("#8a6a4a"), edad=26, piel=PIEL3, labio="#8a4a40")
INVEST = _pj(nombre="inv", peinado="corto", pelo="#141010", top=mat("#e8ecf2", "#ffffff", "#9aa4b2"), prenda="camisa",
             pant=mat("#2e3440"), calzado="zapato", bota=mat("#2a1d14"), edad=45, piel=PIEL4, iris="#2a1a10")


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # 01
    marte("marte_valles", True); marte("marte_liso", False)
    valles_arriba(); gran_canon_arriba(); mapa_eeuu()
    corte_canon("corte_valles", True); corte_canon("corte_gran_canon", False)
    for f in range(3):
        corteza(f"corteza_{'abc'[f]}", f)
    pedrusco(); mariner()
    # 02
    _a(busto("ach_mira", CHICA, "entrecierra", ang=-4, luz=SOL))
    _a(busto("ach_aguanta", CHICA, "agobio", ang=-2, luz=SOL))
    _encima("ach_aguanta", "ach_estornuda", _spray(450, 470, 0.9, 3, 0))
    _a(busto("bacon0", BACON, "neutra", ang=3, luz=SALA))
    _encima("bacon0", "bacon", GORGUERA)
    _a(busto("bacon_cerrados0", BACON, "cerrados", ang=-6, luz=SOL))
    _encima("bacon_cerrados0", "bacon_cerrados", GORGUERA)
    T25.p_de_pie("ach_pie", CHICA, 0, "entrecierra", 0, luz=SOL)
    T25.p_de_pie("padre", PADRE, 0, "sonrisa", 0, luz=SOL)
    T25.p_de_pie("madre", MADRE, 0, "sonrisa", 0, luz=SOL)
    T25.p_de_pie("hija", HIJA, 0, "sonrisa", 0, luz=SOL, u=78, h=720)
    T25.p_de_pie("hijo", HIJO, 0, "agobio", 0, luz=SOL, u=78, h=720)
    estornudo(); cabeza_nervios(); adn()
    # 03
    for clave in FIGURAS:
        figura_nazca(f"fig_{clave}", clave)
    corte_nazca(); piedra_roja(); avioneta(); avioneta_arriba(); pantalla_ia()
    T25.p_de_pie("nazca1", NAZCA1, 0, "concentrada", 0, luz=DESIERTO)
    T25.p_de_pie("nazca2", NAZCA2, 0, "neutra", 0, luz=DESIERTO)
    T25.p_de_pie("investigador", INVEST, 1, "concentrada", 0, luz=SALA)
    fondos = ((bg_valles, {}, "bg_valles"), (bg_pampa, {}, "bg_pampa"), (bg_pampa, {"lineas": False, "sem": 1233}, "bg_pampa_lisa"),
              (bg_pampa_suelo, {}, "bg_pampa_suelo"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9950 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
