"""Ilustraciones del lote 2026-12-04-tarde (Agente 20:00 (Jorge)), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, que trae el del vídeo largo y los lotes 25-11..03-12) y añade solo
las piezas nuevas: 01 el T. rex y el estegosaurio nunca se vieron · 02 una nube pesa como cien elefantes ·
03 nadie miraba la Gioconda hasta que la robaron (el cuadro es una versión propia, dibujada).
Uso: python3 ilus_1204t.py DIR_SVG"""
import importlib.util, math, os, random, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
import ilus_personajes as IP  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, P as PT, suave, forma, tubo, sombra_suelo, pie_suelo, PIEL2, PIEL4, mix  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T03 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T03)
T25 = T03.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
SELVA = dict(luz=(-0.6, -0.8), rim="#ffd89a")
NOCHE = dict(luz=(-0.4, -0.9), rim="#9fc4ff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _lee(n):
    t = open(os.path.join(ilus.OUT, n + ".svg")).read()
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', t)
    i0 = t.index(">") + 1
    return t[i0:t.rfind("</svg>")], float(m.group(1)), float(m.group(2))


def componer(dst, w, h, capas, extra_defs="", encima=""):
    """Pieza hecha de otras piezas: capas = [(nombre, x, y, ancho[, extra_atributos_g])] (x, y = esquina superior izquierda).
    Cada pieza va en un <svg> anidado: se mueve como un solo objeto (cuadros, armario con persona dentro...)."""
    cuerpo = ""
    for c in capas:
        n, x, y, ancho = c[:4]
        g = c[4] if len(c) > 4 else ""
        s, pw, ph = _lee(n)
        alto = ancho * ph / pw
        cuerpo += f'<g {g}><svg x="{F(x)}" y="{F(y)}" width="{F(ancho)}" height="{F(alto)}" viewBox="0 0 {pw:.0f} {ph:.0f}">{s}</svg></g>'
    ilus.guardar(dst, cuerpo + encima, w, h, extra_defs)
    return _a(dst)


def _escamas(z, clip, caja, color, r=(5, 11), n=160, sem=1, op=(0.12, 0.3)):
    rr = random.Random(sem)
    x0, y0, x1, y1 = caja
    s = f'<g clip-path="{clip}">'
    for _ in range(n):
        x, y, rad = rr.uniform(x0, x1), rr.uniform(y0, y1), rr.uniform(*r)
        s += f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(rad)}" ry="{F(rad * 0.75)}" fill="{color}" opacity="{rr.uniform(*op):.2f}"/>'
    z(s + "</g>")


def _ojo_animal(z, x, y, r, iris="#e0a020", mira=(-0.3, 0)):
    z(f'<ellipse cx="{F(x)}" cy="{F(y + r * 0.15)}" rx="{F(r * 1.5)}" ry="{F(r * 1.15)}" fill="#000" opacity="0.35"/>',
      f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r)}" fill="{z.rad((x - r * 0.3, y - r * 0.3), r * 1.3, [(0, "#fff4b0"), (0.5, iris), (1, mix(iris, "#000000", 0.5))])}"/>',
      f'<ellipse cx="{F(x + mira[0] * r * 0.3)}" cy="{F(y)}" rx="{F(r * 0.28)}" ry="{F(r * 0.8)}" fill="#120a04"/>',
      f'<circle cx="{F(x - r * 0.35)}" cy="{F(y - r * 0.4)}" r="{F(r * 0.28)}" fill="#ffffff"/>',
      f'<path d="M{F(x - r * 1.3)} {F(y - r * 0.6)} Q{F(x)} {F(y - r * 1.5)} {F(x + r * 1.3)} {F(y - r * 0.5)}" stroke="#000" stroke-width="{F(r * 0.35)}" fill="none" opacity="0.45" stroke-linecap="round"/>')


# =========================================================================== 01 · el tiranosaurio y el estegosaurio
TREX = dict(b="#6a6a3a", l="#a8a060", s="#2e2e1a")
TREX_PANZA = "#d8c48a"


def _pierna_trex(z, cad, rod, tob, pie, m, lejos=False):
    """Pata de terópodo: muslo musculoso (gran óvalo), espinilla, metatarso largo y pie de tres dedos con garras."""
    mm = IP.oscuro(m, 0.32) if lejos else m
    cad = (cad[0] + (rod[0] - cad[0]) * -0.25, cad[1] - 70)
    ang = math.degrees(math.atan2(rod[1] - cad[1], rod[0] - cad[0]))
    mx, my = (cad[0] + rod[0]) / 2, (cad[1] + rod[1]) / 2
    L = math.hypot(rod[0] - cad[0], rod[1] - cad[1])
    d = (f"M{F(mx - L * 0.75)} {F(my)} a{F(L * 0.75)} {F(L * 0.42)} 0 1 0 {F(L * 1.5)} 0 a{F(L * 0.75)} {F(L * 0.42)} 0 1 0 {F(-L * 1.5)} 0 Z")
    g = f'transform="rotate({F(ang)} {F(mx)} {F(my)})"'
    gr = z.lin((mx - 60, my - 140), (mx + 80, my + 140), [(0, mm["l"]), (0.4, mm["b"]), (0.85, mm["s"]), (1, z.rimc(mm))])
    tubo(z, rod, tob, 52, 34, mm, bul=0.1)
    tubo(z, tob, pie, 32, 26, mm)
    z(f'<path d="{d}" fill="{gr}" {g}/>')
    z(f'<path d="M{F(mx - L * 0.4)} {F(my - L * 0.25)} Q{F(mx)} {F(my - L * 0.38)} {F(mx + L * 0.3)} {F(my - L * 0.2)}" stroke="#ffffff" stroke-width="8" fill="none" opacity="0.1" {g} stroke-linecap="round"/>')
    for k, (dx, dy, LL) in enumerate(((-95, 6, 0.85), (-120, 18, 1.0), (-70, 26, 0.7))):
        p2 = (pie[0] + dx * LL, pie[1] + dy)
        tubo(z, pie, p2, 22, 15, mm, borde=False)
        z(f'<path d="M{PT(p2)} q-18 -6 -30 10 q14 2 26 4 Z" fill="#efe4c8" stroke="#6a5a40" stroke-width="2"/>')


def trex(n="trex_a", fot="a", ruge=False, w=1500, h=900):
    """Tiranosaurio de perfil corriendo hacia la IZQUIERDA (cabeza grande a la izquierda). fot a/b = zancada alterna.
    Pies sobre y = h - 30 (fracción 0,967 del alto)."""
    z = Lz(n, w, h, **SELVA)
    suelo = h - 30
    by = 0 if fot == "a" else 12
    sombra_suelo(z, 800, suelo - 4, 520, 40, 0.45)
    cad = (860, 420 + by)
    if fot == "a":
        near = (cad, (720, 610 + by), (650, 770), (575, suelo - 14))
        far = ((cad[0] + 30, cad[1] - 10), (990, 590 + by), (1090, 700), (1190, suelo - 80))
    else:
        near = (cad, (960, 610 + by), (1060, 750), (1150, suelo - 26))
        far = ((cad[0] - 20, cad[1] - 10), (730, 600 + by), (660, 760), (585, suelo - 14))
    _pierna_trex(z, *far, TREX, lejos=True)
    tubo(z, (590, 400 + by), (548, 462 + by), 17, 14, IP.oscuro(TREX, 0.32))
    jaw = [(32, 232), (70, 300), (220, 330), (360, 320)] if ruge else [(30, 222), (60, 262), (210, 288), (350, 300)]
    pts = [(1495, 318), (1300, 292), (1100, 262), (960, 236), (800, 228), (640, 250), (520, 250), (440, 205),
           (395, 120), (300, 84), (160, 80), (60, 98), (18, 140), (22, 196)] + jaw + \
          [(430, 340), (490, 400), (560, 470), (690, 535), (870, 525), (1010, 445), (1200, 372), (1400, 334)]
    pts = [(x, y + by) for x, y in pts]
    if ruge:
        # la mandíbula de arriba sube un poco y la de abajo se abre
        pts[13] = (24, 190 + by)
    d = suave(pts)
    cl = z.clip(d)
    forma(z, d, TREX, (500, 90 + by), (560, 560 + by))
    z(f'<g clip-path="{cl}"><path d="M120 {300 + by} Q420 {380 + by} 700 {470 + by} Q980 {440 + by} 1400 {330 + by} L1400 {700 + by} L120 {700 + by} Z" '
      f'fill="{z.lin((0, 380 + by), (0, 540 + by), [(0, TREX_PANZA, 0), (0.45, TREX_PANZA, 0.55), (1, mix(TREX_PANZA, "#6a5a30", 0.35), 0.85)])}"/></g>')
    rr = random.Random(4)
    for k in range(10):
        x = 470 + k * 100
        z(f'<g clip-path="{cl}"><path d="M{x} {200 + by} q{rr.randint(-20, 20)} 60 {-30 + rr.randint(-10, 10)} {110 + rr.randint(0, 40)}" stroke="#262612" stroke-width="{rr.randint(16, 26)}" '
          f'fill="none" opacity="0.32" stroke-linecap="round"/></g>')
    _escamas(z, cl, (10, 60 + by, 1500, 600 + by), "#1e1e0e", sem=3, n=300)
    _escamas(z, cl, (10, 60 + by, 1500, 600 + by), "#fff4c0", r=(3, 6), n=140, sem=5, op=(0.08, 0.2))
    # pliegues del cuello y mejilla
    for k in range(4):
        z(f'<g clip-path="{cl}"><path d="M{430 + k * 26} {300 + by + k * 18} q-30 30 -20 70" stroke="#2a2a14" stroke-width="5" fill="none" opacity="0.35"/></g>')
    z(f'<g clip-path="{cl}"><path d="{d}" fill="none" stroke="{z.rim}" stroke-width="16" opacity="0.32" transform="translate(-8 -10)"/>'
      f'<path d="M60 {100 + by} Q220 {74 + by} 390 {128 + by} Q470 {225 + by} 640 {245 + by} Q900 {226 + by} 1480 {312 + by}" stroke="#f4eab0" stroke-width="10" fill="none" opacity="0.4"/></g>')
    if ruge:
        z(f'<path d="M26 {196 + by} Q180 {222 + by} 330 {262 + by} Q220 {320 + by} 60 {296 + by} Z" fill="#4a1410"/>',
          f'<path d="M80 {290 + by} Q190 {280 + by} 300 {275 + by}" stroke="#b03a32" stroke-width="22" fill="none" stroke-linecap="round"/>')
        for k in range(10):
            x = 36 + k * 27
            z(f'<path d="M{x} {200 + by + k * 5} l9 26 l9 -24 Z" fill="#f4ecd8" stroke="#8a7a5a" stroke-width="1"/>')
            if k < 9:
                z(f'<path d="M{x + 18} {300 + by - k * 3} l9 -24 l9 22 Z" fill="#f4ecd8" stroke="#8a7a5a" stroke-width="1"/>')
    else:
        z(f'<path d="M28 {214 + by} Q170 {238 + by} 340 {282 + by}" stroke="#2a1a10" stroke-width="7" fill="none" stroke-linecap="round"/>')
        for k in range(11):
            x = 40 + k * 25
            z(f'<path d="M{x} {216 + by + k * 5} l7 18 l7 -17 Z" fill="#f4ecd8"/>')
    z(f'<ellipse cx="44" cy="{122 + by}" rx="14" ry="8" fill="#1a1208" opacity="0.8"/>')
    z(f'<path d="M150 {150 + by} Q230 {170 + by} 330 {150 + by}" stroke="#3a3a1e" stroke-width="6" fill="none" opacity="0.4"/>')
    _ojo_animal(z, 300, 128 + by, 19)
    z(f'<path d="M262 {104 + by} Q300 {84 + by} 346 {108 + by}" stroke="#30301a" stroke-width="15" fill="none" stroke-linecap="round"/>')
    # brazo cercano (pequeño, con dos garras)
    tubo(z, (600, 410 + by), (560, 470 + by), 20, 16, TREX)
    tubo(z, (560, 470 + by), (520, 452 + by), 15, 10, TREX)
    z(f'<path d="M520 {452 + by} l-16 -6 M520 {452 + by} l-12 12" stroke="#e8dcc0" stroke-width="6" stroke-linecap="round"/>')
    _pierna_trex(z, *near, TREX)
    z.guardar()
    return _a(n)


ESTEGO = dict(b="#7a8a4a", l="#b8c27a", s="#3a4424")
PLACA = dict(b="#c0603a", l="#f0a060", s="#6a2a1a")


def _pata_estego(z, top, pie, r1, r2, m):
    tubo(z, top, pie, r1, r2, m, bul=0.08)
    z(f'<ellipse cx="{F(pie[0])}" cy="{F(pie[1] + r2 * 0.4)}" rx="{F(r2 * 1.35)}" ry="{F(r2 * 0.55)}" fill="{m["s"]}"/>')
    for k in (-1, 0, 1):
        z(f'<ellipse cx="{F(pie[0] + k * r2 * 0.7)}" cy="{F(pie[1] + r2 * 0.65)}" rx="{F(r2 * 0.28)}" ry="{F(r2 * 0.18)}" fill="#e8dcc0"/>')


def estego(n="estego_a", fot="a", w=1500, h=850, gris=False):
    """Estegosaurio de perfil caminando hacia la DERECHA (cabeza pequeña a la derecha), con placas y cola de pinchos.
    Pies sobre y = h - 30 (fracción 0,965)."""
    z = Lz(n, w, h, **SELVA)
    m = ESTEGO if not gris else dict(b="#7a7c80", l="#aeb0b4", s="#3a3c40")
    pl = PLACA if not gris else dict(b="#8a8c90", l="#c4c6ca", s="#4a4c50")
    suelo = h - 30
    sombra_suelo(z, 760, suelo - 4, 560, 40, 0.45)
    s = 1 if fot == "a" else -1
    lejos = IP.oscuro(m, 0.3)
    _pata_estego(z, (520, 520), (520 + 40 * s, suelo - 20), 60, 42, lejos)
    _pata_estego(z, (1020, 500), (1020 - 40 * s, suelo - 20), 50, 36, lejos)
    # placas (detrás del lomo): dos filas alternas
    perfil = [(330, 430), (450, 300), (600, 230), (760, 210), (900, 240), (1030, 320), (1130, 420)]
    def y_lomo(x):
        for (x0, y0), (x1, y1) in zip(perfil, perfil[1:]):
            if x0 <= x <= x1:
                return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
        return 430
    for fila, dx, esc in ((0, 0, 1.0), (1, 55, 0.85)):
        for k in range(9):
            x = 300 + dx + k * 100
            if x > 1150:
                continue
            yb = y_lomo(x) + 25
            hh = (70 + 150 * math.sin(math.pi * (x - 280) / 900) ** 1.2) * esc
            ww = hh * 0.62
            d = f"M{F(x - ww / 2)} {F(yb)} Q{F(x - ww * 0.55)} {F(yb - hh * 0.6)} {F(x)} {F(yb - hh)} Q{F(x + ww * 0.55)} {F(yb - hh * 0.6)} {F(x + ww / 2)} {F(yb)} Z"
            mm = pl if fila == 0 else IP.oscuro(pl, 0.25)
            forma(z, d, mm, (x - ww / 2, yb - hh), (x + ww / 2, yb))
            z(f'<path d="M{F(x)} {F(yb - hh * 0.92)} L{F(x)} {F(yb - 6)}" stroke="{mm["s"]}" stroke-width="3" opacity="0.5"/>')
    # cuerpo: lomo arqueado, cabeza pequeña baja a la derecha, cola a la izquierda
    pts = [(20, 360), (150, 390), (330, 420), (450, 320), (600, 250), (760, 230), (900, 260), (1030, 330), (1150, 420),
           (1260, 470), (1360, 480), (1440, 500), (1470, 530), (1430, 555), (1330, 550), (1220, 540), (1120, 560), (1000, 610),
           (800, 640), (600, 630), (430, 580), (300, 500), (150, 440), (30, 390)]
    d = suave(pts)
    cl = z.clip(d)
    forma(z, d, m, (700, 220), (700, 660))
    z(f'<g clip-path="{cl}"><path d="M300 520 Q700 700 1150 560 L1150 700 L300 700 Z" fill="{z.lin((0, 520), (0, 660), [(0, "#e8dca0", 0), (1, "#e8dca0", 0.6)])}"/></g>')
    _escamas(z, cl, (20, 220, 1480, 660), m["s"], r=(6, 14), n=220, sem=7, op=(0.15, 0.35))
    _escamas(z, cl, (20, 220, 1480, 660), "#fff8d0", r=(3, 7), n=100, sem=8, op=(0.08, 0.2))
    z(f'<g clip-path="{cl}"><path d="{d}" fill="none" stroke="{z.rim}" stroke-width="14" opacity="0.3" transform="translate(-7 -9)"/></g>')
    _ojo_animal(z, 1400, 500, 9, "#c89030", (0.4, 0))
    z('<path d="M1440 532 Q1400 540 1360 532" stroke="#2a2a14" stroke-width="4" fill="none"/>')
    # pinchos de la cola
    for (x, y, a) in ((70, 360, -150), (110, 360, -120), (60, 400, 160), (100, 410, 130)):
        L = 110
        x2, y2 = x + L * math.cos(math.radians(a)), y + L * math.sin(math.radians(a))
        z(f'<path d="M{F(x - 10)} {F(y)} L{F(x2)} {F(y2)} L{F(x + 12)} {F(y + 4)} Z" fill="{z.lin((x, y), (x2, y2), [(0, "#d8ccb0"), (1, "#fff8e8")])}" stroke="#6a5a40" stroke-width="2"/>')
    _pata_estego(z, (600, 560), (600 - 50 * s, suelo), 72, 48, m)
    _pata_estego(z, (1080, 530), (1080 + 50 * s, suelo), 58, 40, m)
    z.guardar()
    return _a(n)


def estego_fosil(n="estego_fosil", w=1400, h=760):
    """Esqueleto fósil del estegosaurio en una losa de roca (extinguido)."""
    z = Lz(n, w, h, **SALA)
    losa = "M40 120 Q200 40 700 60 Q1200 30 1370 130 Q1400 400 1360 640 Q900 740 500 720 Q120 730 50 620 Q20 380 40 120 Z"
    forma(z, losa, dict(b="#a8885e", l="#d8bc8a", s="#5a4428"), (300, 60), (1100, 740))
    cl = z.clip(losa)
    _escamas(z, cl, (0, 0, w, h), "#4a3420", r=(4, 18), n=180, sem=21, op=(0.08, 0.25))
    for k in range(6):
        y = 160 + k * 95
        z(f'<g clip-path="{cl}"><path d="M0 {y} Q700 {y - 30 + k * 8} 1400 {y + 10}" stroke="#6a4e30" stroke-width="5" fill="none" opacity="0.35"/></g>')
    hueso = "#f2e6c8"
    sh = "#8a7048"
    # columna arqueada con vértebras
    col = [(160, 400), (300, 360), (450, 290), (600, 250), (760, 240), (900, 270), (1030, 330), (1150, 400), (1260, 440)]
    for (x0, y0), (x1, y1) in zip(col, col[1:]):
        for t in (0.0, 0.33, 0.66):
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            z(f'<ellipse cx="{F(x + 3)}" cy="{F(y + 4)}" rx="22" ry="15" fill="{sh}"/><ellipse cx="{F(x)}" cy="{F(y)}" rx="22" ry="15" fill="{hueso}"/>')
    # placas (huesos planos) y costillas
    for k, (x, y) in enumerate(col[1:-1]):
        hh = 60 + 60 * math.sin(math.pi * k / 6)
        z(f'<path d="M{x - 26} {y - 14} Q{x} {y - hh - 30} {x + 26} {y - 14} Z" fill="{hueso}" stroke="{sh}" stroke-width="4" opacity="0.95"/>')
    for k in range(9):
        x = 420 + k * 70
        y = 300 - 40 * math.sin(math.pi * k / 8)
        z(f'<path d="M{x} {y} Q{x + 30} {y + 140} {x - 10} {y + 230}" stroke="{sh}" stroke-width="16" fill="none" stroke-linecap="round"/>'
          f'<path d="M{x} {y} Q{x + 30} {y + 140} {x - 10} {y + 230}" stroke="{hueso}" stroke-width="11" fill="none" stroke-linecap="round"/>')
    # cráneo pequeño a la derecha, cola con pinchos a la izquierda, patas
    z(f'<path d="M1250 430 Q1330 420 1370 470 Q1330 500 1250 480 Z" fill="{hueso}" stroke="{sh}" stroke-width="5"/>',
      f'<circle cx="1320" cy="455" r="9" fill="{sh}"/>')
    for (x, y, a) in ((150, 400, -150), (150, 400, 160), (180, 395, -120), (180, 400, 135)):
        x2, y2 = x + 90 * math.cos(math.radians(a)), y + 90 * math.sin(math.radians(a))
        z(f'<path d="M{x} {y - 8} L{F(x2)} {F(y2)} L{x + 8} {y + 8} Z" fill="{hueso}" stroke="{sh}" stroke-width="4"/>')
    for (x0, y0, x1, y1) in ((560, 470, 520, 640), (620, 470, 640, 650), (1040, 430, 1010, 620), (1100, 430, 1120, 630)):
        z(f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{sh}" stroke-width="30" stroke-linecap="round"/><path d="M{x0} {y0} L{x1} {y1}" stroke="{hueso}" stroke-width="22" stroke-linecap="round"/>')
    z(f'<path d="{losa}" fill="none" stroke="{z.rim}" stroke-width="10" opacity="0.4" transform="translate(-5 -6)"/>')
    z.guardar()
    return _a(n)


def flor_magnolia(n="flor_magnolia", abierta=True):
    """Primera flor (tipo magnolia, de las plantas con flor más antiguas): pétalos blancos y rosados, rama con hojas.
    `abierta=False`: el capullo cerrado (misma caja: alternar o fundir para que se abra)."""
    w, h = 700, 800
    z = Lz(n, w, h, **SOL)
    tallo = dict(b="#6a4a2a", l="#a07a4a", s="#3a2414")
    tubo(z, (350, 790), (350, 470), 16, 12, tallo)
    for (x, y, a, L) in ((350, 650, -40, 210), (350, 590, 210, 190)):
        x2, y2 = x + L * math.cos(math.radians(a)), y + L * math.sin(math.radians(a))
        mx, my = (x + x2) / 2, (y + y2) / 2
        nx, ny = -(y2 - y) * 0.22, (x2 - x) * 0.22
        d = f"M{x} {y} Q{F(mx + nx)} {F(my + ny)} {F(x2)} {F(y2)} Q{F(mx - nx)} {F(my - ny)} {x} {y} Z"
        forma(z, d, dict(b="#4a8a3a", l="#8ac860", s="#1e4a1a"), (mx + nx, my + ny), (mx - nx, my - ny))
        z(f'<path d="M{x} {y} L{F(x2)} {F(y2)}" stroke="#cfe8a0" stroke-width="3" opacity="0.6"/>')
    cx, cy = 350, 400
    pet = dict(b="#f6e8ee", l="#ffffff", s="#c890a8")
    if abierta:
        for a, L, ww in ((-160, 250, 120), (-20, 250, 120), (-125, 270, 125), (-55, 270, 125), (-90, 280, 120), (180 - 200, 0, 0)):
            if not L:
                continue
            x2, y2 = cx + L * math.cos(math.radians(a)), cy + L * math.sin(math.radians(a))
            nx, ny = -math.sin(math.radians(a)) * ww * 0.5, math.cos(math.radians(a)) * ww * 0.5
            mx, my = cx + (x2 - cx) * 0.55, cy + (y2 - cy) * 0.55
            d = f"M{cx} {cy} Q{F(mx + nx)} {F(my + ny)} {F(x2)} {F(y2)} Q{F(mx - nx)} {F(my - ny)} {cx} {cy} Z"
            forma(z, d, pet, (x2, y2), (cx, cy))
            z(f'<path d="M{cx} {cy} Q{F(mx + nx * 0.2)} {F(my + ny * 0.2)} {F(cx + (x2 - cx) * 0.8)} {F(cy + (y2 - cy) * 0.8)}" stroke="#d8a0b8" stroke-width="3" fill="none" opacity="0.5"/>')
        z(f'<ellipse cx="{cx}" cy="{cy - 40}" rx="30" ry="60" fill="{z.lin((cx - 30, 0), (cx + 30, 0), [(0, "#f0e080"), (1, "#b0a030")])}"/>')
        rr = random.Random(2)
        for _ in range(26):
            a = rr.uniform(0, 2 * math.pi)
            z(f'<circle cx="{F(cx + 34 * math.cos(a))}" cy="{F(cy - 30 + 50 * math.sin(a))}" r="5" fill="#d89a3a"/>')
    else:
        d = f"M{cx} {cy + 40} Q{cx - 90} {cy - 60} {cx} {cy - 230} Q{cx + 90} {cy - 60} {cx} {cy + 40} Z"
        forma(z, d, pet, (cx - 60, cy - 160), (cx + 60, cy))
        z(f'<path d="M{cx} {cy + 30} Q{cx - 30} {cy - 80} {cx} {cy - 220}" stroke="#c890a8" stroke-width="4" fill="none" opacity="0.6"/>',
          f'<path d="M{cx - 40} {cy + 40} Q{cx - 60} {cy - 30} {cx - 20} {cy - 90} L{cx} {cy + 40} Z" fill="#6a9a4a"/>')
    z.guardar()
    return _a(n)


def claqueta(n="claqueta_a", abierta=True):
    """Claqueta de cine (sin letras): pizarra negra y barra de rayas blancas, abierta (a) o cerrada (b)."""
    w, h = 800, 700
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 400, 680, 330, 24)
    forma(z, "M80 260 L720 260 L720 660 L80 660 Z", dict(b="#222428", l="#4a4e56", s="#0c0d10"), (80, 260), (720, 660))
    for k in range(3):
        z(f'<path d="M120 {360 + k * 95} L680 {360 + k * 95}" stroke="#ffffff" stroke-width="5" opacity="0.55"/>')
    z('<path d="M400 300 L400 640" stroke="#ffffff" stroke-width="5" opacity="0.4"/>')

    def barra(y0):
        s = f'<rect x="80" y="{y0}" width="640" height="70" fill="#f4f4f0"/>'
        for k in range(6):
            x = 80 + k * 110
            s += f'<path d="M{x} {y0 + 70} L{x + 55} {y0} L{x + 110} {y0} L{x + 55} {y0 + 70} Z" fill="#141414"/>'
        return s + f'<rect x="80" y="{y0}" width="640" height="70" fill="none" stroke="#000" stroke-width="3"/>'
    z(barra(190))
    if abierta:
        z(f'<g transform="rotate(-24 80 190)">{barra(120)}</g>')
    else:
        z(f'<g>{barra(120)}</g>')
    z('<circle cx="92" cy="190" r="16" fill="#8a8a8a"/>')
    z.guardar(textura=True)
    return _a(n)


def palomitas(n="palomitas"):
    """Cubo de palomitas de rayas rojas (sin marca)."""
    w, h = 600, 760
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 300, 740, 220, 20)
    cubo = "M110 300 L490 300 L440 730 L160 730 Z"
    z(f'<path d="{cubo}" fill="#f6f0e6"/>')
    cl = z.clip(cubo)
    for k in range(5):
        x = 110 + k * 90
        z(f'<g clip-path="{cl}"><path d="M{x + 10} 300 L{x + 55} 300 L{x + 45} 730 L{x + 10} 730 Z" fill="#d03a30"/></g>')
    z(f'<path d="{cubo}" fill="{z.lin((110, 0), (490, 0), [(0, "#000", 0.0), (0.7, "#000", 0.1), (1, "#000", 0.45)])}"/>')
    rr = random.Random(5)
    for _ in range(60):
        x, y = rr.uniform(110, 490), rr.uniform(180, 320) - 60 * math.sin(math.pi * (rr.uniform(0, 1)))
        r = rr.uniform(22, 34)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r)}" fill="{z.rad((x - r * 0.3, y - r * 0.4), r * 1.3, [(0, "#fffbe8"), (0.6, "#f6e2a8"), (1, "#c89a4a")])}"/>')
    z.guardar()
    return _a(n)


def mapa_america(n="mapa_america"):
    """Mapa dibujado de Norteamérica (silueta simplificada, sin letras) sobre papel viejo, con el oeste marcado."""
    w, h = 900, 1000
    z = Lz(n, w, h, **SALA)
    z(f'<rect x="20" y="20" width="860" height="960" rx="18" fill="{z.lin((0, 0), (900, 1000), [(0, "#f2e2b8"), (1, "#c8a868")])}"/>',
      '<rect x="20" y="20" width="860" height="960" rx="18" filter="url(#papel)"/>')
    z('<rect x="50" y="50" width="800" height="900" fill="#5a8ab0" opacity="0.35"/>')
    def pr(lon, lat):
        return ((lon + 170) * 6.9 + 75, (75 - lat) * 11.2 + 90)
    costa = [(-168, 66), (-162, 70), (-150, 71), (-140, 70), (-128, 70), (-115, 68), (-100, 68), (-94, 72), (-82, 72), (-80, 66),
             (-65, 62), (-62, 57), (-56, 52), (-60, 47), (-66, 44), (-70, 42), (-74, 40), (-76, 36), (-80, 32), (-81, 28), (-80, 25),
             (-82, 26), (-83, 29), (-88, 30), (-94, 29.5), (-97, 27), (-97, 22), (-95, 19), (-91, 19), (-90, 21), (-87, 21.5),
             (-88, 16), (-84, 15), (-83, 10), (-78, 8.5), (-80, 7.5), (-85, 10), (-88, 13), (-92, 14.5), (-96, 16), (-105, 20),
             (-109, 26), (-114, 31), (-112, 28), (-110, 23), (-114, 28), (-117, 32.5), (-120, 34.5), (-122, 37), (-124, 40),
             (-124, 46), (-123, 48), (-127, 51), (-131, 55), (-136, 58), (-140, 60), (-147, 61), (-152, 59), (-158, 57), (-162, 55),
             (-158, 58), (-164, 60), (-166, 62)]
    bahia = [(-95, 59), (-94, 64), (-88, 64), (-82, 63), (-80, 56), (-82, 52), (-88, 56), (-93, 58)]
    tierra = suave([pr(*p) for p in costa], t=0.3)
    hueco = suave([pr(*p) for p in bahia], t=0.4)
    forma(z, tierra, dict(b="#8aa860", l="#bcd088", s="#4a6a30"), (200, 150), (600, 800), borde=False)
    z(f'<path d="{hueco}" fill="#9ab4c4"/>')
    cl = z.clip(tierra)
    x0, y0 = pr(-110, 48)
    x1, y1 = pr(-104, 32)
    z(f'<g clip-path="{cl}"><path d="M{F(x0)} {F(y0)} L{F(x1)} {F(y1)}" stroke="#b8946a" stroke-width="80" fill="none" opacity="0.55" stroke-linecap="round"/></g>')
    z(f'<path d="{tierra}" fill="none" stroke="#3a4a24" stroke-width="5" opacity="0.7"/>')
    z.guardar()
    return _a(n)


def caballero(n="caballero"):
    """Caballero medieval de pie, de frente, con armadura, yelmo con penacho, espada y escudo (sin escudo de armas)."""
    MET = _pj(nombre="cab", peinado="corto", pelo="#3a2a1a", top=mat("#9aa4b0", "#eef2f6", "#3e4650"), prenda="chaqueta",
              pant=mat("#8a94a0", "#dfe4ea", "#3a424c"), calzado="bota", bota=mat("#6a727c", "#b8c0ca", "#2a3038"), edad=32, piel=PIEL2)
    T25.p_de_pie(n + "0", MET, 0, "concentrada", 0, luz=SALA)
    w, h, u = 520, 940, 108
    hx, hy = 260, 145
    met = f'<defs><linearGradient id="cbm" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a626c"/><stop offset="0.35" stop-color="#f4f8fc"/><stop offset="1" stop-color="#3a424c"/></linearGradient></defs>'
    yelmo = (f'<path d="M{hx - 62} {hy + 40} Q{hx - 66} {hy - 70} {hx} {hy - 80} Q{hx + 66} {hy - 70} {hx + 62} {hy + 40} '
             f'Q{hx + 60} {hy + 80} {hx} {hy + 84} Q{hx - 60} {hy + 80} {hx - 62} {hy + 40} Z" fill="url(#cbm)" stroke="#2a3038" stroke-width="3"/>'
             f'<path d="M{hx - 44} {hy + 6} L{hx + 44} {hy + 6}" stroke="#141820" stroke-width="12" stroke-linecap="round"/>'
             f'<path d="M{hx} {hy - 78} L{hx} {hy + 82}" stroke="#ffffff" stroke-width="4" opacity="0.5"/>'
             f'<path d="M{hx} {hy - 78} Q{hx + 40} {hy - 150} {hx + 120} {hy - 120} Q{hx + 60} {hy - 100} {hx + 20} {hy - 60} Z" fill="#c0302a"/>')
    escudo = (f'<path d="M60 430 L220 430 L220 560 Q200 660 140 690 Q80 660 60 560 Z" fill="#2a4a8a" stroke="#c8ccd4" stroke-width="10"/>'
              f'<path d="M140 440 L140 680 M70 520 L210 520" stroke="#d8b040" stroke-width="16"/>')
    espada = (f'<path d="M405 330 L425 330 L425 700 L415 730 L405 700 Z" fill="url(#cbm)" stroke="#2a3038" stroke-width="2"/>'
              f'<rect x="370" y="700" width="80" height="16" rx="6" fill="#8a6a2a"/>'
              f'<rect x="406" y="716" width="18" height="60" fill="#4a2a14"/><circle cx="415" cy="782" r="12" fill="#c8a040"/>')
    T03._encima(n + "0", n, met + espada + yelmo + escudo)
    return n


def bg_jurasico(L, sem=1401, paleta="jurasico"):
    """Paisaje del Jurásico (o del Cretácico): helechos, coníferas altas tipo araucaria, volcán lejano con humo, bruma
    entre capas y suelo de tierra con hierba baja. Suelo de las piezas: y = 1400."""
    w, h = L.w, L.h
    r = random.Random(sem)
    ys = 1400
    if paleta == "jurasico":
        cielo = ((0, "#3a6a9a"), (0.5, "#8ab8d0"), (0.8, "#f0d8a0"), (1, "#f8e8c0"))
        lej, med, cer, tierra = "#8aa8b0", "#5a7a5a", "#2a4a2a", ("#8a6a3a", "#4a3a20")
        bru = "#f4e4c0"
    else:   # cretácico: tarde naranja
        cielo = ((0, "#2a2a5a"), (0.45, "#a85a5a"), (0.75, "#f09a50"), (1, "#ffd090"))
        lej, med, cer, tierra = "#a87a7a", "#6a5a4a", "#2a2a1e", ("#7a5a3a", "#3a2a18")
        bru = "#ffc890"
    L.add(L.rect(L.lg(*cielo)))
    L.add(L.brillo(w * 0.7, 820, 500, 300, "#fff0c0", 0.5))
    for k in range(4):
        L.add(IE._nube(L, r.uniform(100, 980), r.uniform(300, 650), r.uniform(1.2, 2.2), r, c_luz="#fff8ec", c_sombra=bru, op=0.7))
    # volcán lejano con humo
    L.add(f'<path d="M520 1000 L760 700 Q800 680 840 700 L1120 1000 Z" fill="{L.lg((0, lej), (1, mix(lej, "#ffffff", 0.3)))}"/>')
    for k in range(6):
        L.add(f'<circle cx="{800 + k * 25}" cy="{640 - k * 60}" r="{50 + k * 16}" fill="#d0c8c0" opacity="{0.5 - k * 0.06:.2f}" filter="url(#blur8)"/>')
    L.add(f'<path d="M-40 1080 Q200 900 420 980 Q600 1040 720 960 Q900 880 1120 1000 L1120 1200 L-40 1200 Z" fill="{lej}" opacity="0.9"/>')
    L.add(L.bruma(1060, 200, bru, 0.55))

    def arauc(x, yb, H, col, s=1.0):
        luz = mix(col, "#e8f0b0", 0.3)
        out = f'<path d="M{x - 9 * s} {yb} L{x - 4 * s} {yb - H} L{x + 4 * s} {yb - H} L{x + 9 * s} {yb} Z" fill="{col}"/>'
        for k in range(6):
            y = yb - H + 40 * s + k * H * 0.08
            L_ = (40 + k * 22) * s
            for sg in (-1, 1):
                ex, ey = x + sg * L_, y + 18 * s
                out += (f'<path d="M{x} {y} Q{x + sg * L_ * 0.5} {y - 10 * s} {ex} {ey}" stroke="{col}" stroke-width="{7 * s}" fill="none"/>'
                        f'<ellipse cx="{ex}" cy="{ey - 4 * s}" rx="{(26 + k * 4) * s}" ry="{12 * s}" fill="{col}"/>'
                        f'<ellipse cx="{ex - sg * 4 * s}" cy="{ey - 9 * s}" rx="{(18 + k * 3) * s}" ry="{5 * s}" fill="{luz}" opacity="0.5"/>')
        out += f'<ellipse cx="{x}" cy="{yb - H + 14 * s}" rx="{110 * s}" ry="{34 * s}" fill="{col}"/><ellipse cx="{x - 10 * s}" cy="{yb - H + 4 * s}" rx="{80 * s}" ry="{12 * s}" fill="{luz}" opacity="0.5"/>'
        return out

    def copas(yb, n, rmin, rmax, c_osc, c_luz, sem_):
        rr = random.Random(sem_)
        g = L.lg((0, c_luz), (0.45, c_osc), (1, mix(c_osc, "#000000", 0.35)))
        s = ""
        for k in range(n):
            x = -60 + k * (1200 / n) + rr.uniform(-30, 30)
            rad = rr.uniform(rmin, rmax)
            s += f'<circle cx="{x:.0f}" cy="{yb - rad * 0.6:.0f}" r="{rad:.0f}" fill="{g}"/>'
            for j in range(3):
                a = rr.uniform(-2.6, -0.5)
                s += f'<circle cx="{x + math.cos(a) * rad * 0.6:.0f}" cy="{yb - rad * 0.6 + math.sin(a) * rad * 0.6:.0f}" r="{rad * 0.42:.0f}" fill="{c_luz}" opacity="0.3"/>'
        return s + f'<rect x="-40" y="{yb - 10}" width="1200" height="400" fill="{c_osc}"/>'
    for k in range(6):
        L.add(arauc(r.uniform(-20, 1100), 1120, r.uniform(420, 600), mix(med, lej, 0.4), 0.9))
    L.add(copas(1150, 11, 70, 120, mix(med, lej, 0.25), mix(med, "#d8e8a0", 0.35), sem + 1))
    L.add(L.bruma(1150, 140, bru, 0.45))
    for k in range(4):
        L.add(ilus.palmera(r.uniform(0, 1080), 1330, r.uniform(1.0, 1.4), med, "#d8e0a0"))
    L.add(copas(1300, 9, 80, 140, mix(med, cer, 0.45), mix(med, "#c8e090", 0.3), sem + 2))
    L.add(L.bruma(1300, 100, bru, 0.25))
    # suelo
    L.add(f'<rect x="0" y="{ys - 30}" width="{w}" height="{h - ys + 30}" fill="{L.lg((0, tierra[0]), (1, tierra[1]))}"/>')
    L.add(L.textura([f"M0 {ys - 30} L{w} {ys - 30} L{w} {h} L0 {h} Z"], sem, oscuro="#1a120a", freq=0.03, fuerza=0.8))
    for k in range(80):
        x = r.uniform(0, w)
        y = ys - 30 + r.uniform(0, 20)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{r.uniform(-8, 8):.0f} -24 {r.uniform(-14, 14):.0f} -36" stroke="{mix(cer, "#8ac060", 0.4)}" stroke-width="4" fill="none" opacity="0.8"/>')

    def helecho(x, yb, s, col):
        out = ""
        for a in (-70, -45, -20, 20, 45, 70, -90, 90, 0):
            L_ = 150 * s * (1 - abs(a) / 200)
            x2, y2 = x + L_ * math.sin(math.radians(a)), yb - L_ * math.cos(math.radians(a))
            out += f'<path d="M{x} {yb} Q{(x + x2) / 2 + 10 * s:.0f} {(yb + y2) / 2 - 20 * s:.0f} {x2:.0f} {y2:.0f}" stroke="{col}" stroke-width="{4 * s:.1f}" fill="none"/>'
            for t in range(1, 9):
                px, py = x + (x2 - x) * t / 9, yb + (y2 - yb) * t / 9
                hl = 26 * s * (1 - t / 10)
                out += f'<path d="M{px:.0f} {py:.0f} l{-hl * 0.7:.0f} {-hl * 0.3:.0f} M{px:.0f} {py:.0f} l{hl * 0.7:.0f} {-hl * 0.3:.0f}" stroke="{col}" stroke-width="{5 * s:.1f}" stroke-linecap="round"/>'
        return out
    for k in range(7):
        x = r.uniform(-40, 1120)
        L.add(helecho(x, h - r.uniform(40, 260), r.uniform(1.6, 2.4), mix(cer, "#000000", 0.3)))
    L.add(L.oscuridad(w / 2, 1000, w * 0.95, h * 0.75, color="#0a0a06", op=0.55, medio=0.12))
    return {"suelo": ys}


def bg_cine(L, sem=1402):
    """Sala de cine a oscuras: pantalla grande iluminada (vacía, se rellena encima), haz del proyector y butacas en silueta.
    La pantalla ocupa x 60..1020, y 420..1060."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#0a0812"), (1, "#1a1020"))))
    L.add(f'<rect x="20" y="380" width="1040" height="720" fill="#3a1a1a"/>')
    for k in range(14):
        x = 20 + k * 75
        L.add(f'<path d="M{x} 380 L{x} 1100" stroke="#1a0a0a" stroke-width="14" opacity="0.6"/>')
    L.add(f'<rect x="60" y="420" width="960" height="640" fill="{L.lg((0, "#e8f0f4"), (1, "#b8c4cc"))}"/>')
    L.add(L.luz(540, 740, 700, 500, "#ffffff", 0.35))
    L.add(f'<path d="M540 -40 L60 420 L1020 420 Z" fill="#cfe0ff" opacity="0.08"/>')
    L.add(L.polvo(60, 200, 0, 880, 400, "#e0ecff", 2.0, 0.5, sem))
    for fila in range(4):
        y = 1180 + fila * 170
        L.add(f'<rect x="0" y="{y + 60}" width="{w}" height="{h - y}" fill="{mix("#1a0a10", "#050308", fila / 4)}"/>')
        for k in range(-1, 9):
            x = k * 140 + (fila % 2) * 70 + 40
            s = 1 + fila * 0.22
            L.add(f'<path d="M{x - 55 * s:.0f} {y + 90 * s:.0f} L{x - 55 * s:.0f} {y:.0f} Q{x:.0f} {y - 30 * s:.0f} {x + 55 * s:.0f} {y:.0f} L{x + 55 * s:.0f} {y + 90 * s:.0f} Z" '
                  f'fill="{mix("#5a1a24", "#0a0408", fila / 4)}"/>'
                  f'<path d="M{x - 50 * s:.0f} {y + 2:.0f} Q{x:.0f} {y - 26 * s:.0f} {x + 50 * s:.0f} {y + 2:.0f}" stroke="#ff9aa8" stroke-width="3" fill="none" opacity="{0.35 - fila * 0.07:.2f}"/>')
    L.add(L.oscuridad(540, 740, 900, 1100, color="#050308", op=0.8, medio=0.2))
    return {"suelo": 1060}


# =========================================================================== 02 · una nube pesa como cien elefantes
def nube_grande(n="nube_grande", gris=False, sem=11, w=1400, h=900):
    """Cúmulo grande de algodón: bolas por capas, luz del sol arriba-izquierda, base plana en sombra azulada y borde luminoso.
    `gris=True`: nube de lluvia, más oscura."""
    z = Lz(n, w, h, **SOL)
    rr = random.Random(sem)
    if gris:
        cl_, cm, cs = "#e8ecf2", "#a8b0bc", "#5a6270"
    else:
        cl_, cm, cs = "#ffffff", "#e6eef8", "#9ab0cc"
    base = h * 0.78
    bolas = []
    for capa in range(3):
        nb = 9 - capa * 2
        for k in range(nb):
            t = (k + 0.5) / nb
            x = w * 0.08 + w * 0.84 * t + rr.uniform(-30, 30)
            rad = (110 + 170 * math.sin(math.pi * t) ** 1.3) * (1 - capa * 0.18) * rr.uniform(0.85, 1.1)
            y = base - rad * 0.55 - capa * 120 * math.sin(math.pi * t)
            bolas.append((x, y, rad))
    for x, y, rad in bolas:
        g = z.rad((x - rad * 0.35, y - rad * 0.45), rad * 1.25, [(0, cl_), (0.55, cm), (1, cs)])
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rad)}" fill="{g}"/>')
    # base plana en sombra y bruma inferior
    z(f'<ellipse cx="{w / 2}" cy="{F(base)}" rx="{w * 0.44}" ry="60" fill="{cs}" opacity="0.85"/>',
      f'<rect x="0" y="{F(base)}" width="{w}" height="{F(h - base)}" fill="none"/>')
    for _ in range(40):
        x, y, rad = rr.choice(bolas)
        a = rr.uniform(3.4, 5.4)
        z(f'<circle cx="{F(x + math.cos(a) * rad * 0.7)}" cy="{F(y + math.sin(a) * rad * 0.7)}" r="{F(rad * rr.uniform(0.2, 0.35))}" fill="#ffffff" opacity="{0.25 if not gris else 0.12}"/>')
    z(f'<ellipse cx="{w / 2}" cy="{F(base + 30)}" rx="{w * 0.4}" ry="40" fill="{cs}" opacity="0.5" filter="url(#blur20)"/>')
    z.guardar(textura=False)
    return _a(n)


ELE = dict(b="#8a8a90", l="#c4c4c8", s="#45454c")


def elefante(n="elefante", fot="a"):
    """Elefante africano de perfil caminando hacia la DERECHA: orejas grandes, trompa, colmillo y arrugas.
    Pies sobre y = h - 25 (fracción 0,965). fot a/b = paso alterno."""
    w, h = 1000, 720
    z = Lz(n, w, h, **SOL)
    suelo = h - 25
    sombra_suelo(z, 470, suelo - 4, 360, 30, 0.45)
    s = 1 if fot == "a" else -1
    lej = IP.oscuro(ELE, 0.3)
    for (x, dx) in ((300, -30 * s), (640, 30 * s)):
        tubo(z, (x, 380), (x + dx, suelo - 10), 52, 46, lej, bul=0.05)
        z(f'<ellipse cx="{x + dx}" cy="{suelo - 6}" rx="50" ry="15" fill="{lej["s"]}"/>')
    # cola
    z(f'<path d="M140 300 Q100 380 112 470" stroke="{ELE["s"]}" stroke-width="12" fill="none" stroke-linecap="round"/>'
      f'<path d="M112 470 l-10 30 l22 0 Z" fill="#3a3a40"/>')
    cuerpo = suave([(140, 300), (220, 200), (380, 150), (560, 160), (700, 210), (760, 300), (740, 450), (640, 520), (420, 540), (230, 510), (150, 420)])
    clc = z.clip(cuerpo)
    forma(z, cuerpo, ELE, (380, 160), (450, 540))
    # cabeza, trompa y oreja
    cab = suave([(640, 230), (700, 150), (800, 120), (880, 150), (920, 230), (915, 330), (880, 400), (800, 430), (700, 410), (650, 330)])
    forma(z, cab, ELE, (760, 130), (820, 430))
    trompa = ("M860 360 Q920 380 925 450 Q930 540 945 600 Q955 640 990 650 Q1000 675 970 680 Q920 680 905 630 "
              "Q885 560 870 480 Q860 430 820 410 Z")
    forma(z, trompa, ELE, (880, 400), (960, 640))
    for k in range(9):
        y = 440 + k * 24
        z(f'<path d="M{874 + k * 3} {y} q28 2 44 -8" stroke="{ELE["s"]}" stroke-width="4" fill="none" opacity="0.55"/>')
    z(f'<path d="M850 400 Q920 420 975 380 Q965 405 860 430 Z" fill="#f4ecd8" stroke="#a89a7a" stroke-width="3"/>')
    oreja = suave([(700, 160), (770, 150), (790, 230), (780, 340), (740, 450), (670, 500), (600, 470), (580, 360), (610, 240)])
    forma(z, oreja, dict(b="#868690", l="#babac2", s="#45454e"), (620, 200), (780, 480))
    z(f'<path d="M640 250 Q700 360 650 460" stroke="#a08890" stroke-width="10" fill="none" opacity="0.35"/>'
      f'<path d="M700 180 Q740 300 700 430" stroke="#5a5a62" stroke-width="4" fill="none" opacity="0.5"/>')
    _ojo_animal(z, 855, 250, 10, "#5a3a20", (0.3, 0))
    rr = random.Random(9)
    for _ in range(40):
        x, y = rr.uniform(200, 720), rr.uniform(200, 520)
        z(f'<g clip-path="{clc}"><path d="M{F(x)} {F(y)} q{rr.uniform(10, 30):.0f} {rr.uniform(-8, 8):.0f} {rr.uniform(30, 60):.0f} {rr.uniform(-4, 4):.0f}" stroke="{ELE["s"]}" stroke-width="3" fill="none" opacity="0.4"/></g>')
    z(f'<g clip-path="{clc}"><path d="{cuerpo}" fill="none" stroke="{z.rim}" stroke-width="14" opacity="0.35" transform="translate(-6 -8)"/></g>')
    for (x, dx) in ((250, 30 * s), (590, -30 * s)):
        tubo(z, (x, 420), (x + dx, suelo - 10), 58, 50, ELE, bul=0.05)
        z(f'<ellipse cx="{x + dx}" cy="{suelo - 6}" rx="55" ry="16" fill="{ELE["s"]}"/>')
        for k in (-1, 0, 1):
            z(f'<ellipse cx="{x + dx + k * 24}" cy="{suelo - 4}" rx="10" ry="6" fill="#e8e0d0"/>')
    z.guardar()
    return _a(n)


def bascula_plat(n="bascula_plat"):
    """Báscula de plataforma enorme con esfera (SIN aguja: va aparte, `bascula_aguja`, para que gire).
    La esfera tiene el centro en (450, 330) de un lienzo de 900×1000; la plataforma apoya en y = 975."""
    w, h = 900, 1000
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 450, 975, 420, 30)
    hierro = dict(b="#3a6a8a", l="#7ab0d0", s="#1a3a50")
    forma(z, "M40 860 L860 860 L840 970 L60 970 Z", hierro, (40, 860), (860, 970))
    forma(z, "M30 820 L870 820 L870 870 L30 870 Z", dict(b="#b8bcc4", l="#f0f4f8", s="#6a7078"), (30, 820), (870, 870))
    tubo(z, (450, 820), (450, 560), 46, 40, hierro)
    cx, cy, R = 450, 330, 260
    z(f'<circle cx="{cx}" cy="{cy + 10}" r="{R + 30}" fill="#000" opacity="0.3"/>',
      f'<circle cx="{cx}" cy="{cy}" r="{R + 30}" fill="{z.lin((cx - R, cy - R), (cx + R, cy + R), [(0, "#f0f4f8"), (0.5, "#9aa0a8"), (1, "#4a5058")])}"/>',
      f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((cx - 80, cy - 100), R * 1.3, [(0, "#ffffff"), (0.7, "#f4efe2"), (1, "#d8d0bc")])}"/>')
    for k in range(41):
        a = math.radians(-135 + k * 270 / 40)
        r1 = R - (40 if k % 5 == 0 else 22)
        col = "#c03028" if k > 32 else "#2a2a2a"
        z(f'<path d="M{F(cx + math.sin(a) * r1)} {F(cy - math.cos(a) * r1)} L{F(cx + math.sin(a) * (R - 8))} {F(cy - math.cos(a) * (R - 8))}" stroke="{col}" stroke-width="{7 if k % 5 == 0 else 4}"/>')
    a0, a1 = math.radians(-135 + 270 * 33 / 40), math.radians(135)
    z(f'<path d="M{F(cx + math.sin(a0) * (R - 30))} {F(cy - math.cos(a0) * (R - 30))} A{R - 30} {R - 30} 0 0 1 {F(cx + math.sin(a1) * (R - 30))} {F(cy - math.cos(a1) * (R - 30))}" stroke="#e04030" stroke-width="16" fill="none" opacity="0.6"/>')
    z(f'<path d="M{cx - 170} {cy - 150} A{R - 20} {R - 20} 0 0 1 {cx + 60} {cy - R + 30}" stroke="#ffffff" stroke-width="22" fill="none" opacity="0.6" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def bascula_aguja(n="bascula_aguja"):
    """Aguja de la báscula: lienzo 600×600 con el eje en el CENTRO; en rot 0 apunta hacia arriba (gírala con `rot`)."""
    w = h = 600
    z = Lz(n, w, h, **SALA)
    z('<path d="M300 70 L316 300 L300 330 L284 300 Z" fill="#000" opacity="0.25" transform="translate(6 8)"/>',
      f'<path d="M300 70 L316 300 L300 340 L284 300 Z" fill="{z.lin((284, 0), (316, 0), [(0, "#e04030"), (1, "#8a1a14")])}"/>',
      f'<circle cx="300" cy="300" r="34" fill="{z.rad((290, 290), 40, [(0, "#f0f0f0"), (1, "#3a3a3a")])}"/>')
    z.guardar(textura=False)
    return _a(n)


def cubo_km(n="cubo_km", color="#2ff3ff"):
    """Cubo de alambre en perspectiva caballera (aristas neón, caras muy translúcidas) para encerrar la nube: 1 km por lado."""
    w = h = 1000
    z = Lz(n, w, h, **SALA)
    a, b = (150, 330), (730, 330)
    c, d = (730, 910), (150, 910)
    o = (190, -190)
    A, B, C, D = [(p[0] + o[0], p[1] + o[1]) for p in (a, b, c, d)]
    z(f'<path d="M{PT(a)} L{PT(b)} L{PT(c)} L{PT(d)} Z" fill="{color}" opacity="0.08"/>',
      f'<path d="M{PT(a)} L{PT(A)} L{PT(B)} L{PT(b)} Z" fill="{color}" opacity="0.12"/>',
      f'<path d="M{PT(b)} L{PT(B)} L{PT(C)} L{PT(c)} Z" fill="{color}" opacity="0.06"/>')
    for p, q, dash in ((D, A, True), (D, C, True), (D, d, True)):
        z(f'<path d="M{PT(p)} L{PT(q)}" stroke="{color}" stroke-width="7" stroke-dasharray="26 18" opacity="0.6"/>')
    for p, q in ((a, b), (b, c), (c, d), (d, a), (a, A), (b, B), (c, C), (A, B), (B, C)):
        z(f'<path d="M{PT(p)} L{PT(q)}" stroke="{color}" stroke-width="22" opacity="0.25" stroke-linecap="round"/>'
          f'<path d="M{PT(p)} L{PT(q)}" stroke="{color}" stroke-width="9" stroke-linecap="round"/>'
          f'<path d="M{PT(p)} L{PT(q)}" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity="0.8"/>')
    z.guardar(textura=False)
    return _a(n)


def cubo_metro(n="cubo_metro"):
    """Un metro cúbico de nube: caja de cristal con unas pocas gotitas flotando (casi vacía)."""
    w = h = 700
    z = Lz(n, w, h, **SOL)
    a, b, c, d = (120, 240), (500, 240), (500, 620), (120, 620)
    o = (120, -120)
    A, B, C = [(p[0] + o[0], p[1] + o[1]) for p in (a, b, c)]
    z(f'<path d="M{PT(a)} L{PT(A)} L{PT(B)} L{PT(C)} L{PT(c)} L{PT(d)} Z" fill="{z.lin((120, 120), (620, 620), [(0, "#e8f6ff", 0.35), (1, "#7ab8e0", 0.25)])}"/>')
    rr = random.Random(4)
    for _ in range(26):
        x, y, r = rr.uniform(150, 580), rr.uniform(160, 600), rr.uniform(4, 9)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r)}" fill="{z.rad((x - r * 0.3, y - r * 0.3), r * 1.4, [(0, "#ffffff"), (0.6, "#8ad0f8"), (1, "#2a7ab0")])}"/>')
    for p, q in ((a, b), (b, c), (c, d), (d, a), (a, A), (b, B), (c, C), (A, B), (B, C)):
        z(f'<path d="M{PT(p)} L{PT(q)}" stroke="#ffffff" stroke-width="6" opacity="0.85" stroke-linecap="round"/>')
    z(f'<path d="M150 270 L300 270 L150 420 Z" fill="#ffffff" opacity="0.18"/>')
    z.guardar(textura=False)
    return _a(n)


def cucharilla(n="cucharilla"):
    """Cucharilla de café de acero con medio gramo de agua (una gotita en el cuenco), vista desde arriba en diagonal."""
    w, h = 900, 500
    z = Lz(n, w, h, **SALA)
    acero = dict(b="#b8bec8", l="#f6f8fc", s="#5a606a")
    z('<g transform="translate(8 12)" opacity="0.3"><path d="M80 300 L560 220 Q580 215 600 222 L600 250 Q580 258 560 254 L90 330 Z" fill="#000"/>'
      '<ellipse cx="710" cy="240" rx="160" ry="110" fill="#000"/></g>')
    forma(z, "M80 300 L560 220 Q580 215 600 222 L600 250 Q580 258 560 254 L90 330 Q60 320 80 300 Z", acero, (300, 220), (300, 330))
    z(f'<ellipse cx="710" cy="240" rx="160" ry="110" fill="{z.lin((560, 130), (860, 350), [(0, "#fafcff"), (0.5, "#9aa2ae"), (1, "#e0e6ee")])}"/>',
      f'<ellipse cx="715" cy="245" rx="130" ry="86" fill="{z.lin((590, 160), (840, 330), [(0, "#7a828e"), (0.6, "#d0d6de"), (1, "#ffffff")])}"/>')
    z(f'<ellipse cx="735" cy="262" rx="54" ry="34" fill="{z.rad((720, 250), 60, [(0, "#ffffff", 0.95), (0.5, "#9ad8ff", 0.75), (1, "#2a8ad0", 0.8)])}"/>',
      '<ellipse cx="720" cy="250" rx="16" ry="8" fill="#ffffff"/>')
    z.guardar(textura=False)
    return _a(n)


def lupa_gotitas(n="lupa_gotitas"):
    """Vista al microscopio de la nube: círculo con gotitas diminutas de muchos tamaños (sin letras)."""
    w = h = 800
    z = Lz(n, w, h, **SOL)
    cl = z.clip("M400 40 A360 360 0 1 0 400.1 40 Z")
    z(f'<circle cx="400" cy="400" r="360" fill="{z.rad((300, 300), 500, [(0, "#e8f6ff"), (1, "#7ab0d8")])}"/>')
    rr = random.Random(12)
    s = f'<g clip-path="{cl}">'
    for _ in range(70):
        x, y, r = rr.uniform(40, 760), rr.uniform(40, 760), rr.uniform(8, 30)
        s += (f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r)}" fill="{z.rad((x - r * 0.3, y - r * 0.35), r * 1.3, [(0, "#ffffff"), (0.55, "#8acff5"), (1, "#1f6aa8")])}"/>'
              f'<circle cx="{F(x - r * 0.35)}" cy="{F(y - r * 0.4)}" r="{F(r * 0.25)}" fill="#ffffff"/>')
    z(s + "</g>")
    z('<circle cx="400" cy="400" r="360" fill="none" stroke="#2a3038" stroke-width="40"/>',
      '<circle cx="400" cy="400" r="360" fill="none" stroke="#8a929c" stroke-width="12"/>',
      '<path d="M170 180 A300 300 0 0 1 400 90" stroke="#ffffff" stroke-width="20" fill="none" opacity="0.6" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def vaso_aceite(n="vaso_aceite"):
    """Vaso de cristal con agua abajo (azul) y una capa de aceite encima (amarilla): el aceite flota."""
    w, h = 520, 760
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 260, 740, 200, 20)
    vaso = "M70 80 L450 80 L410 720 L110 720 Z"
    cl = z.clip(vaso)
    z(f'<path d="{vaso}" fill="#e8f4ff" opacity="0.25"/>')
    z(f'<g clip-path="{cl}"><rect x="0" y="420" width="520" height="320" fill="{z.lin((0, 420), (0, 740), [(0, "#5ab0f0"), (1, "#1a5aa0")])}"/>'
      f'<rect x="0" y="250" width="520" height="175" fill="{z.lin((0, 250), (0, 425), [(0, "#ffe070"), (1, "#e0a020")])}"/>'
      f'<rect x="0" y="414" width="520" height="12" fill="#fff4c0" opacity="0.7"/>'
      f'<ellipse cx="260" cy="252" rx="200" ry="12" fill="#fff6c0"/></g>')
    z(f'<path d="{vaso}" fill="none" stroke="#ffffff" stroke-width="8" opacity="0.8"/>',
      '<path d="M110 110 L140 690" stroke="#ffffff" stroke-width="18" opacity="0.4" stroke-linecap="round"/>',
      '<ellipse cx="260" cy="80" rx="190" ry="16" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.8"/>')
    z.guardar(textura=False)
    return _a(n)


def avion(n="avion"):
    """Avión de pasajeros gigante de cuatro motores, de perfil hacia la DERECHA, sin logotipos."""
    w, h = 1600, 560
    z = Lz(n, w, h, **SOL)
    blanco = dict(b="#e8ecf2", l="#ffffff", s="#8a94a4")
    # ala lejana y motores lejanos
    z('<path d="M700 300 L560 150 L620 150 L860 300 Z" fill="#9aa4b4"/>')
    fus = ("M60 250 Q70 200 160 190 L1300 190 Q1430 192 1500 230 Q1560 262 1540 290 Q1500 320 1300 320 L160 320 Q70 316 60 250 Z")
    forma(z, fus, blanco, (800, 190), (800, 320))
    # joroba de la cabina
    forma(z, "M1150 195 Q1260 130 1400 190 L1300 196 Z", blanco, (1250, 140), (1250, 200))
    cl = z.clip(fus)
    z(f'<g clip-path="{cl}"><rect x="0" y="278" width="1600" height="18" fill="#2a5aa0"/><rect x="0" y="296" width="1600" height="40" fill="#c8d0dc"/></g>')
    for k in range(34):
        z(f'<rect x="{220 + k * 33}" y="226" width="14" height="18" rx="5" fill="#3a4a64"/>')
    z('<path d="M1440 214 Q1490 222 1515 245 L1470 245 Z" fill="#2a3a54"/>')
    # cola
    forma(z, "M60 250 L40 40 L110 40 L260 200 Z", blanco, (60, 40), (200, 250))
    z('<path d="M50 70 L105 70 L230 200" stroke="#2a5aa0" stroke-width="14" fill="none" opacity="0.8"/>')
    z('<path d="M140 250 L40 290 L90 300 L240 270 Z" fill="#c8d0dc"/>')
    # ala cercana y motores
    forma(z, "M620 300 L900 300 L700 420 L590 420 Z", dict(b="#c8d0dc", l="#f0f4f8", s="#6a7484"), (640, 290), (700, 500))
    for (x, y) in ((760, 350), (650, 400)):
        tubo(z, (x - 80, y), (x + 80, y), 28, 25, dict(b="#d0d6e0", l="#ffffff", s="#6a7484"))
        z(f'<ellipse cx="{x + 80}" cy="{y}" rx="10" ry="25" fill="#2a3038"/>')
    z(f'<g clip-path="{cl}"><path d="{fus}" fill="none" stroke="#ffffff" stroke-width="10" opacity="0.5" transform="translate(-4 -5)"/></g>')
    z.guardar()
    return _a(n)


def bg_cielo_campo(L, sem=1411, hora="dia"):
    """Cielo enorme de verano sobre un campo: horizonte bajo (y≈1500), colinas lejanas azuladas, campos con hileras y árboles.
    Arriba solo cielo para las nubes. Suelo de las piezas: y = 1600. `hora="tarde"`: cielo dorado."""
    w, h = L.w, L.h
    r = random.Random(sem)
    if hora == "dia":
        cielo = ((0, "#2a6ab8"), (0.5, "#6aaee6"), (0.78, "#bfe0f6"), (1, "#eef6fa"))
    else:
        cielo = ((0, "#3a4a8a"), (0.5, "#c08a8a"), (0.78, "#f8c890"), (1, "#fff0c8"))
    L.add(L.rect(L.lg(*cielo)))
    L.add(L.brillo(160, 260, 420, 420, "#fffbe8", 0.55))
    for k in range(5):
        L.add(IE._nube(L, r.uniform(0, 1080), r.uniform(1150, 1400), r.uniform(0.6, 1.0), r, op=0.6))
    L.add(f'<path d="M-40 1480 Q200 1400 420 1450 Q640 1490 820 1420 Q960 1380 1120 1440 L1120 1560 L-40 1560 Z" fill="#8aa8c0"/>')
    L.add(L.bruma(1480, 120, "#e8f0f6", 0.5))
    L.add(f'<path d="M-40 1520 Q300 1480 560 1510 Q820 1540 1120 1500 L1120 {h} L-40 {h} Z" fill="{L.lg((0, "#8ab860"), (1, "#4a7a30"))}"/>')
    for k in range(14):
        y = 1540 + k * k * 2.2
        L.add(f'<path d="M-40 {y:.0f} Q540 {y - 12:.0f} 1120 {y + 6:.0f}" stroke="#3a6a24" stroke-width="{2 + k * 0.6:.1f}" fill="none" opacity="0.5"/>')
    for k in range(10):
        x = r.uniform(-20, 1100)
        y = 1515 + r.uniform(0, 30)
        s = r.uniform(0.5, 1.0)
        L.add(f'<rect x="{x - 4 * s:.0f}" y="{y - 30 * s:.0f}" width="{8 * s:.0f}" height="{30 * s:.0f}" fill="#4a3a2a"/>'
              f'<circle cx="{x:.0f}" cy="{y - 50 * s:.0f}" r="{32 * s:.0f}" fill="#3a6a2a"/><circle cx="{x - 8 * s:.0f}" cy="{y - 58 * s:.0f}" r="{16 * s:.0f}" fill="#6a9a4a"/>')
    L.add(L.textura([f"M0 1520 L{w} 1500 L{w} {h} L0 {h} Z"], sem, oscuro="#1a2a0a", freq=0.03, fuerza=0.6))
    return {"suelo": 1600}


# =========================================================================== 03 · nadie miraba la Gioconda (versión propia)
DAMA = _pj(nombre="dama", fem=True, peinado="melena", pelo="#2a1a10", top=mat("#3a3424", "#6a6040", "#1a160e"), prenda="camiseta",
           pant=mat("#2a2a20"), edad=26, piel=dict(b="#e0b890", s="#a8805a", l="#f4d8b4"), iris="#3a2414", labio="#a86a58")
PERU = _pj(nombre="peru", peinado="corto", pelo="#2a1a10", top=mat("#ecebe4", "#ffffff", "#a8a498"), prenda="abrigo",
           pant=mat("#3a3a44", "#5a5a66", "#1e1e26"), calzado="zapato", bota=mat("#2a1d14"), edad=30, piel=PIEL2, iris="#3a2414")
PICA = _pj(nombre="pica", peinado="corto", pelo="#1a1410", top=mat("#3a4a6a"), prenda="chaqueta", edad=30, piel=PIEL2)
VIS1 = _pj(nombre="vis1", fem=True, peinado="mono", pelo="#4a2e1c", top=mat("#5a2a3a", "#8a4a5a", "#2a1018"), prenda="abrigo",
           pant=mat("#2a2028"), calzado="zapato", bota=mat("#1a1414"), edad=34, piel=PIEL4, iris="#3d6a5a")
VIS2 = _pj(nombre="vis2", fem=True, peinado="mono", pelo="#c8a070", top=mat("#2a4a5a", "#4a7a8a", "#14262e"), prenda="abrigo",
           pant=mat("#1e262e"), calzado="zapato", bota=mat("#1a1414"), edad=45, piel=PIEL4, iris="#4a6a8a")
VIS3 = _pj(nombre="vis3", peinado="peinado60", pelo="#6a5a4a", barba="#6a5a4a", top=mat("#3a3226", "#5a5040", "#1a160e"), prenda="abrigo",
           pant=mat("#3a3226"), calzado="zapato", bota=mat("#141414"), edad=55, piel=PIEL2)


def fondo_paisaje(n="fondo_paisaje"):
    """Paisaje brumoso de cuadro antiguo (tono propio, inventado): cielo verdoso, montañas azuladas, camino que serpentea y río."""
    w, h = 700, 900
    z = Lz(n, w, h, **SALA)
    z(f'<rect width="{w}" height="{h}" fill="{z.lin((0, 0), (0, h), [(0, "#a8b89a"), (0.45, "#c8c49a"), (1, "#6a6a44")])}"/>')
    for k, (y, col) in enumerate(((420, "#8aa0a0"), (500, "#7a8a7a"), (590, "#6a7458"))):
        z(f'<path d="M0 {y} Q120 {y - 90 + k * 20} 220 {y - 30} Q320 {y - 130 + k * 30} 440 {y - 40} Q560 {y - 100} 700 {y - 20} L700 {h} L0 {h} Z" fill="{col}" opacity="0.9"/>')
    z('<path d="M80 900 Q120 760 220 700 Q320 640 260 580 Q220 540 300 500" stroke="#c8a870" stroke-width="18" fill="none" opacity="0.7"/>',
      '<path d="M700 640 Q560 600 520 540 Q480 480 560 440" stroke="#b8c8c0" stroke-width="14" fill="none" opacity="0.7"/>')
    z(f'<rect width="{w}" height="{h}" fill="{z.lin((0, 0), (0, h), [(0, "#e8d8a0", 0.25), (1, "#3a2a10", 0.35)])}"/>')
    z.guardar()
    return _a(n)


def cuadro_dama(n="cuadro_dama"):
    """El cuadro (versión propia, dibujada, no copia): retrato de una dama de melena oscura y vestido oscuro sobre un paisaje
    brumoso, con barniz amarillento y marco dorado. Lienzo 800×1000 (el del `marco_cuadro`)."""
    defs = '<clipPath id="cdv"><rect x="82" y="82" width="636" height="836"/></clipPath>'
    barniz = ('<rect x="82" y="82" width="636" height="836" fill="#c8a040" opacity="0.18"/>'
              '<rect x="82" y="82" width="636" height="836" fill="url(#cdvig)"/>')
    defs += ('<radialGradient id="cdvig" cx="0.5" cy="0.45" r="0.7"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>'
             '<stop offset="1" stop-color="#1a1004" stop-opacity="0.55"/></radialGradient>')
    capas = [("fondo_paisaje", 82, 82, 636, 'clip-path="url(#cdv)"'), ("dama0", -60, 110, 920, 'clip-path="url(#cdv)"')]
    cuerpo = ""
    for nm, x, y, an, g in capas:
        s, pw, ph = _lee(nm)
        cuerpo += f'<g {g}><svg x="{x}" y="{y}" width="{an}" height="{an * ph / pw:.0f}" viewBox="0 0 {pw:.0f} {ph:.0f}">{s}</svg></g>'
    s, pw, ph = _lee("marco_cuadro")
    cuerpo += barniz + f'<svg x="0" y="0" width="800" height="1000" viewBox="0 0 {pw:.0f} {ph:.0f}">{s}</svg>'
    ilus.guardar(n, cuerpo, 800, 1000, defs)
    return _a(n)


def pared_ganchos(n="pared_ganchos"):
    """Hueco en la pared donde estaba el cuadro: rectángulo de papel más claro (sin descolorir) y cuatro ganchos de hierro."""
    w, h = 700, 860
    z = Lz(n, w, h, **SALA)
    z(f'<rect x="60" y="60" width="580" height="740" fill="#d8a888" opacity="0.32"/>',
      f'<rect x="60" y="60" width="580" height="740" fill="none" stroke="#3a1a10" stroke-width="6" opacity="0.35"/>')
    for (x, y) in ((140, 90), (560, 90), (140, 770), (560, 770)):
        z(f'<circle cx="{x + 4}" cy="{y + 6}" r="16" fill="#000" opacity="0.35"/>',
          f'<path d="M{x} {y - 10} L{x} {y + 18} Q{x} {y + 34} {x + 16} {y + 30}" stroke="{z.lin((x - 10, y), (x + 10, y), [(0, "#9aa0a8"), (1, "#2a2e34")])}" stroke-width="10" fill="none" stroke-linecap="round"/>',
          f'<circle cx="{x}" cy="{y - 10}" r="9" fill="#4a4e54"/>')
    z.guardar(textura=False)
    return _a(n)


def armario(n="armario", abierto=False):
    """Armario de servicio de madera, de dos puertas. Abierto: interior oscuro (la persona se añade aparte con `componer`).
    Apoya en y = h - 20 (fracción 0,982)."""
    w, h = 760, 1100
    z = Lz(n, w, h, **SALA)
    mad = dict(b="#6a4428", l="#a8784a", s="#2e1a0c")
    sombra_suelo(z, 380, 1080, 360, 26)
    forma(z, "M60 60 L700 60 L700 1080 L60 1080 Z", mad, (60, 60), (700, 1080))
    z('<rect x="40" y="30" width="680" height="50" fill="#5a3820"/><rect x="40" y="30" width="680" height="10" fill="#b8885a" opacity="0.6"/>')
    if abierto:
        z(f'<rect x="90" y="100" width="580" height="950" fill="{z.lin((0, 100), (0, 1050), [(0, "#0a0604"), (1, "#1a0e06")])}"/>')
    else:
        for x0 in (90, 385):
            z(f'<rect x="{x0}" y="100" width="285" height="950" fill="{mad["b"]}" stroke="#2e1a0c" stroke-width="5"/>')
            for (y0, hh) in ((140, 400), (580, 430)):
                z(f'<rect x="{x0 + 35}" y="{y0}" width="215" height="{hh}" fill="none" stroke="#3a2210" stroke-width="8"/>'
                  f'<rect x="{x0 + 41}" y="{y0 + 6}" width="203" height="{hh - 12}" fill="none" stroke="#c8986a" stroke-width="3" opacity="0.5"/>')
        z('<circle cx="365" cy="560" r="12" fill="#c8a040"/><circle cx="405" cy="560" r="12" fill="#c8a040"/>')
    rr = random.Random(3)
    for _ in range(14):
        x = rr.uniform(70, 690)
        z(f'<path d="M{x:.0f} 70 q{rr.uniform(-6, 6):.0f} 500 {rr.uniform(-6, 6):.0f} 1000" stroke="#2e1a0c" stroke-width="2" opacity="0.25" fill="none"/>')
    z.guardar()
    return _a(n)


def baul(n="baul", abierto=False):
    """Baúl de viaje de madera con cantoneras. Abierto: la tapa levantada y el DOBLE FONDO alzado; debajo asoma el cuadro.
    Apoya en y = h - 20."""
    w, h = 900, 800
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 450, 780, 420, 28)
    mad = dict(b="#7a4a28", l="#b8804a", s="#3a1e0c")
    lat = dict(b="#a8a090", l="#e8e0d0", s="#5a5448")
    if abierto:
        forma(z, "M90 160 L810 160 L780 420 L120 420 Z", IP.oscuro(mad, 0.2), (90, 160), (810, 420))
        z('<path d="M120 400 L780 400" stroke="#2a1608" stroke-width="10"/>')
    if abierto:
        z(f'<path d="M110 300 L790 300 L790 520 L110 520 Z" fill="#1a0e06"/>')
        # el cuadro escondido asoma por encima del frente
        s, pw, ph = _lee("cuadro_dama")
        z(f'<svg x="330" y="250" width="240" height="300" viewBox="0 0 {pw:.0f} {ph:.0f}">{s}</svg>')
    forma(z, "M80 420 L820 420 L820 770 L80 770 Z", mad, (80, 420), (820, 770))
    if abierto:
        forma(z, "M90 300 L300 250 L330 270 L110 330 Z", dict(b="#a87a4a", l="#d8aa78", s="#5a3a1e"), (90, 250), (330, 330))
    for x in (80, 780):
        z(f'<rect x="{x}" y="420" width="40" height="350" fill="{z.lin((x, 0), (x + 40, 0), [(0, lat["s"]), (0.5, lat["l"]), (1, lat["s"])])}"/>')
    for y in (420, 590, 730):
        z(f'<rect x="80" y="{y}" width="740" height="30" fill="{z.lin((0, y), (0, y + 30), [(0, lat["l"]), (1, lat["s"])])}"/>')
    z('<rect x="420" y="560" width="60" height="80" rx="8" fill="#c8a040" stroke="#5a4010" stroke-width="4"/>')
    if not abierto:
        forma(z, "M80 420 Q80 250 450 240 Q820 250 820 420 Z", mad, (200, 240), (700, 420))
        for x in (250, 650):
            z(f'<path d="M{x} 250 Q{x} 330 {x} 420" stroke="{lat["s"]}" stroke-width="30"/><path d="M{x - 6} 255 L{x - 6} 415" stroke="{lat["l"]}" stroke-width="6" opacity="0.6"/>')
    z.guardar()
    return _a(n)


def puerta_cadena(n="puerta_cadena"):
    """Puertas del museo cerradas con una cadena y un candado. Apoya en y = h - 10."""
    w, h = 900, 1200
    z = Lz(n, w, h, **SALA)
    piedra = dict(b="#c8bca4", l="#eee4cc", s="#7a6e58")
    forma(z, "M20 1190 L20 160 Q450 -40 880 160 L880 1190 Z", piedra, (100, 60), (800, 1190))
    mad = dict(b="#3a2a1c", l="#6a4e34", s="#160e08")
    forma(z, "M120 1190 L120 260 Q450 90 780 260 L780 1190 Z", mad, (120, 200), (780, 1190))
    z('<path d="M450 160 L450 1190" stroke="#0a0604" stroke-width="10"/>')
    for x0 in (150, 470):
        for y0 in (330, 760):
            z(f'<rect x="{x0}" y="{y0}" width="280" height="380" fill="none" stroke="#120a04" stroke-width="10"/>'
              f'<rect x="{x0 + 8}" y="{y0 + 8}" width="264" height="364" fill="none" stroke="#7a5a3a" stroke-width="3" opacity="0.6"/>')
    # cadena en X y candado
    for (x0, y0, x1, y1) in ((300, 620, 600, 760), (600, 620, 300, 760)):
        L = math.hypot(x1 - x0, y1 - y0)
        nn = int(L / 34)
        for k in range(nn + 1):
            t = k / nn
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + 30 * math.sin(math.pi * t)
            rot = math.degrees(math.atan2(y1 - y0, x1 - x0)) + (90 if k % 2 else 0)
            z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="22" ry="12" fill="none" stroke="{z.lin((x - 20, y - 10), (x + 20, y + 10), [(0, "#e8ecf0"), (1, "#5a6068")])}" stroke-width="8" transform="rotate({F(rot)} {F(x)} {F(y)})"/>')
    z('<path d="M420 740 Q420 690 450 690 Q480 690 480 740" stroke="#9aa0a8" stroke-width="12" fill="none"/>')
    z(f'<rect x="400" y="735" width="100" height="90" rx="12" fill="{z.lin((400, 735), (500, 825), [(0, "#f0d070"), (1, "#8a6010")])}"/>'
      '<circle cx="450" cy="770" r="9" fill="#2a1a04"/><path d="M450 775 L450 800" stroke="#2a1a04" stroke-width="7"/>')
    z.guardar()
    return _a(n)


def tren(n="tren"):
    """Tren de vapor de principios del siglo XX (locomotora y un vagón), de perfil hacia la DERECHA. Ruedas sobre y = h - 30."""
    w, h = 1800, 620
    z = Lz(n, w, h, **SOL)
    suelo = h - 30
    z(f'<rect x="0" y="{suelo}" width="{w}" height="12" fill="#5a5048"/>')
    verde = dict(b="#2a4a3a", l="#4a7a5a", s="#0e1e16")
    negro = dict(b="#26262a", l="#5a5a62", s="#0a0a0c")
    # vagón
    forma(z, f"M40 180 Q40 150 80 150 L760 150 Q800 150 800 180 L800 {suelo - 90} L40 {suelo - 90} Z", verde, (40, 150), (800, suelo - 90))
    z(f'<path d="M30 150 Q420 100 810 150 L810 170 L30 170 Z" fill="#3a3a3a"/>')
    for k in range(6):
        z(f'<rect x="{80 + k * 115}" y="210" width="80" height="110" rx="10" fill="{z.lin((0, 210), (0, 320), [(0, "#fff0c0"), (1, "#c8a060")])}"/>')
    z(f'<rect x="40" y="{suelo - 150}" width="760" height="14" fill="#c8a040" opacity="0.8"/>')
    for x in (150, 650):
        z(f'<circle cx="{x}" cy="{suelo - 45}" r="45" fill="#7a1a14" stroke="#1a1a1a" stroke-width="10"/><circle cx="{x}" cy="{suelo - 45}" r="10" fill="#d8b040"/>')
    z(f'<rect x="800" y="{suelo - 120}" width="80" height="14" fill="#1a1a1a"/>')
    # locomotora: caldera, cabina, chimenea
    forma(z, f"M880 160 L1120 160 L1120 {suelo - 90} L880 {suelo - 90} Z", negro, (880, 160), (1120, suelo - 90))
    z(f'<rect x="900" y="200" width="90" height="100" rx="8" fill="#ffd890" opacity="0.85"/>')
    forma(z, f"M1100 {suelo - 330} L1680 {suelo - 330} Q1720 {suelo - 330} 1720 {suelo - 260} L1720 {suelo - 160} Q1720 {suelo - 110} 1680 {suelo - 110} L1100 {suelo - 110} Z",
          negro, (1300, suelo - 330), (1300, suelo - 110))
    for x in (1250, 1420, 1590):
        z(f'<rect x="{x}" y="{suelo - 335}" width="16" height="230" fill="#c8a040" opacity="0.8"/>')
    forma(z, f"M1560 {suelo - 330} L1550 {suelo - 470} L1650 {suelo - 470} L1640 {suelo - 330} Z", negro, (1550, suelo - 470), (1650, suelo - 330))
    z(f'<ellipse cx="1600" cy="{suelo - 475}" rx="60" ry="14" fill="#3a3a3a"/>',
      f'<path d="M1720 {suelo - 100} L1790 {suelo - 20} L1700 {suelo - 20} Z" fill="#5a5a5a"/>',
      f'<circle cx="1722" cy="{suelo - 230}" r="26" fill="#fff4c0"/>')
    for x, r in ((1200, 80), (1380, 80), (1560, 80)):
        z(f'<circle cx="{x}" cy="{suelo - r}" r="{r}" fill="#8a1a14" stroke="#1a1a1a" stroke-width="12"/>'
          f'<circle cx="{x}" cy="{suelo - r}" r="14" fill="#d8b040"/>')
        for k in range(8):
            a = math.radians(k * 45)
            z(f'<path d="M{x} {suelo - r} L{F(x + math.cos(a) * (r - 8))} {F(suelo - r + math.sin(a) * (r - 8))}" stroke="#1a1a1a" stroke-width="6"/>')
    z(f'<path d="M1200 {suelo - 80} L1560 {suelo - 80}" stroke="#c8c8c8" stroke-width="14" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def lampara_interrogatorio(n="silueta_interrogado"):
    """Interrogatorio: lámpara colgante con su cono de luz sobre una silueta oscura y genérica (sin parecido con nadie),
    sentada a una mesa. Lienzo 900×1200."""
    s, pw, ph = _lee("pica0")
    defs = ('<filter id="silf" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="0 0 0 0 0.04  0 0 0 0 0.05  0 0 0 0 0.09  0 0 0 1 0"/></filter>'
            '<linearGradient id="conol" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff2c0" stop-opacity="0.75"/><stop offset="1" stop-color="#fff2c0" stop-opacity="0.08"/></linearGradient>')
    cuerpo = ('<path d="M450 0 L450 150" stroke="#1a1a1a" stroke-width="6"/>'
              '<path d="M330 260 L570 260 L500 150 L400 150 Z" fill="#2a3a2a"/><ellipse cx="450" cy="262" rx="70" ry="14" fill="#fffbe0"/>'
              '<path d="M380 262 L520 262 L880 1150 L20 1150 Z" fill="url(#conol)"/>'
              f'<g filter="url(#silf)"><svg x="130" y="380" width="640" height="{640 * ph / pw:.0f}" viewBox="0 0 {pw:.0f} {ph:.0f}">{s}</svg></g>'
              '<rect x="40" y="980" width="820" height="60" fill="#4a3220"/><rect x="40" y="980" width="820" height="10" fill="#a8784a"/>'
              '<path d="M80 1040 L80 1190 M820 1040 L820 1190" stroke="#2a1a10" stroke-width="22"/>')
    ilus.guardar(n, cuerpo, 900, 1200, defs)
    return _a(n)


def peru_camina(fot="a"):
    """El hombre de la bata blanca caminando de perfil hacia la DERECHA, con un bulto plano escondido bajo la bata."""
    n = f"peru_camina_{fot}"
    w, h, u = 760, 980, 108
    z = IP._cuadro(n, w, h, SALA)
    suelo = h - 25
    Pv = (330, suelo - pie_suelo(u) + 0.07 * u)
    sombra_suelo(z, 340, suelo - 6, 1.6 * u)
    pj = dict(PERU, largo=0.9)
    J = IP._camina(z, Pv, u, pj, fot, dict(ex="concentrada", ang=4))
    T = J["T"]
    a, b, c, d = T(1.9, 0.62), T(0.75, 0.72), T(0.75, 0.3), T(1.9, 0.3)
    z(f'<path d="M{PT(a)} Q{PT(T(1.3, 0.9))} {PT(b)} L{PT(c)} L{PT(d)} Z" fill="{z.lin(a, c, [(0, "#ffffff"), (0.6, "#e4e2da"), (1, "#a8a498")])}"/>',
      f'<path d="M{PT(T(1.8, 0.66))} L{PT(T(0.85, 0.72))}" stroke="#8a867a" stroke-width="3" opacity="0.6"/>')
    z.guardar()
    return _a(n)


def bg_louvre(L, sem=1421, noche=False):
    """Sala de un museo de 1911: paredes rojo oscuro llenas de cuadros (sin letras) en marcos dorados, lucernario arriba,
    banco y parqué. Hueco libre en el centro de la pared (x 360..720, y 720..1180) para el cuadro o la pared vacía.
    Suelo de las personas: y = 1420. `noche=True`: a oscuras, luz azul de luna por el lucernario."""
    w, h = L.w, L.h
    r = random.Random(sem)
    ys = 1400
    L.add(L.rect(L.lg((0, "#5a1a18"), (1, "#3a0e0c")), h=ys))
    L.add(f'<rect x="0" y="0" width="{w}" height="300" fill="{L.lg((0, "#e8e0c8"), (1, "#a89a7a"))}"/>')
    for k in range(6):
        L.add(f'<path d="M{k * 216} 0 L{k * 216 + 60} 300" stroke="#6a5a40" stroke-width="10" opacity="0.6"/>')
    L.add(L.luz(540, 120, 700, 220, "#ffffff", 0.5))
    L.add(f'<rect x="0" y="290" width="{w}" height="40" fill="{L.lg((0, "#e8c870"), (1, "#8a6a20"))}"/>')

    def cuadro(x, y, cw, ch):
        pal = r.choice([("#2a3a2a", "#8a9a6a"), ("#3a2a1a", "#c8a060"), ("#1a2a3a", "#7a9ab0"), ("#4a2a1a", "#d8a070")])
        s = (f'<rect x="{x - 14}" y="{y - 14}" width="{cw + 28}" height="{ch + 28}" fill="{L.lg((0, "#f0d070"), (0.5, "#a87a20"), (1, "#5a3a08"))}"/>'
             f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{L.lg((0, pal[1]), (1, pal[0]))}"/>')
        if r.random() < 0.5:
            s += f'<path d="M{x} {y + ch * 0.6} Q{x + cw * 0.4} {y + ch * 0.4} {x + cw} {y + ch * 0.65} L{x + cw} {y + ch} L{x} {y + ch} Z" fill="{pal[0]}" opacity="0.8"/>'
        else:
            s += f'<ellipse cx="{x + cw / 2}" cy="{y + ch * 0.42}" rx="{cw * 0.2}" ry="{ch * 0.22}" fill="{pal[1]}" opacity="0.7"/><rect x="{x + cw * 0.2}" y="{y + ch * 0.62}" width="{cw * 0.6}" height="{ch * 0.38}" fill="{pal[0]}" opacity="0.8"/>'
        return s + f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="#000" opacity="0.15"/>'
    huecos = [(40, 380, 280, 200), (370, 380, 340, 220), (760, 370, 280, 260), (40, 640, 260, 330), (790, 680, 250, 300),
              (40, 1040, 280, 220), (790, 1040, 250, 230), (360, 1240, 130, 80), (590, 1240, 130, 80)]
    for c in huecos:
        L.add(cuadro(*c))
    L.add(f'<rect x="0" y="{ys - 50}" width="{w}" height="50" fill="#2a0a08"/>')
    L.add(f'<rect x="0" y="{ys}" width="{w}" height="{h - ys}" fill="{L.lg((0, "#8a5a30"), (1, "#3a2410"))}"/>')
    for k in range(16):
        y = ys + 10 + k * k * 2.2
        L.add(f'<path d="M0 {y:.0f} L{w} {y:.0f}" stroke="#2a1608" stroke-width="2" opacity="0.5"/>')
    for k in range(-8, 9):
        L.add(f'<path d="M{540 + k * 50} {ys} L{540 + k * 170} {h}" stroke="#2a1608" stroke-width="2" opacity="0.35"/>')
    L.add(L.luz(540, ys + 120, 500, 120, "#ffe0a0", 0.25))
    L.add(L.polvo(50, 100, 300, 980, 1300, "#fff4d0", 2.2, 0.45, sem))
    if noche:
        L.add(L.rect("#0a1430", 0.72))
        L.add(L.luz(540, 200, 500, 900, "#7a9ad8", 0.5))
    L.add(L.oscuridad(540, 900, 950, 1300, color="#0a0404", op=0.6, medio=0.15))
    return {"suelo": 1420}


def bg_buhardilla(L, sem=1422):
    """Cuarto pobre de una buhardilla de París, de noche: techo inclinado, papel pintado gastado, ventanuco con tejados y
    luz cálida de una lámpara. Suelo: y = 1450."""
    w, h = L.w, L.h
    r = random.Random(sem)
    ys = 1450
    L.add(L.rect(L.lg((0, "#5a4a3a"), (1, "#3a2e24")), h=ys))
    for k in range(12):
        x = k * 95
        L.add(f'<path d="M{x} 300 L{x} {ys}" stroke="#2a1e14" stroke-width="3" opacity="0.4"/>')
        for j in range(10):
            L.add(f'<circle cx="{x + 47}" cy="{360 + j * 110}" r="8" fill="#8a7458" opacity="0.4"/>')
    L.add(f'<path d="M-20 -20 L1100 -20 L1100 120 L-20 560 Z" fill="{L.lg((0, "#2a2018"), (1, "#4a3a2a"))}"/>')
    L.add('<path d="M-20 560 L1100 120" stroke="#1a120a" stroke-width="30"/>')
    # ventanuco con tejados y luna
    L.add('<rect x="660" y="420" width="300" height="360" fill="#0e1830"/>')
    L.add(L.luz(860, 500, 160, 160, "#c8d8ff", 0.5))
    L.add('<circle cx="860" cy="500" r="30" fill="#f4f0e0"/>')
    for k in range(5):
        x = 660 + k * 70
        L.add(f'<path d="M{x - 20} 780 L{x + 30} {680 + r.randint(0, 40)} L{x + 80} 780 Z" fill="#1a2238"/>'
              f'<rect x="{x + 22}" y="{650 + r.randint(0, 30)}" width="14" height="40" fill="#1a2238"/>')
    L.add('<rect x="660" y="420" width="300" height="360" fill="none" stroke="#3a2a1c" stroke-width="22"/>'
          '<path d="M810 420 L810 780 M660 600 L960 600" stroke="#3a2a1c" stroke-width="14"/>')
    # cama de hierro
    L.add(f'<rect x="40" y="1180" width="520" height="140" fill="#d8d0c0"/><rect x="40" y="1160" width="520" height="40" fill="#e8e0d0"/>'
          f'<path d="M50 1000 L50 1400 M550 1100 L550 1400" stroke="#2a2a2a" stroke-width="16"/>'
          f'<path d="M50 1060 Q120 1000 200 1060" stroke="#2a2a2a" stroke-width="10" fill="none"/>')
    L.add(f'<rect x="0" y="{ys}" width="{w}" height="{h - ys}" fill="{L.lg((0, "#5a3e24"), (1, "#2a1a0c"))}"/>')
    for k in range(10):
        L.add(f'<path d="M0 {ys + 12 + k * k * 4} L{w} {ys + 12 + k * k * 4}" stroke="#1a0e04" stroke-width="3" opacity="0.5"/>')
    L.add(L.luz(300, 1000, 600, 600, "#ffc070", 0.45))
    L.add(L.oscuridad(400, 1000, 900, 1200, color="#0a0604", op=0.75, medio=0.2))
    return {"suelo": ys}


def bg_florencia(L, sem=1423):
    """Ciudad italiana de tejados rojos (genérica, inventada): una cúpula grande, un campanario, colinas con cipreses
    y una calle con un escaparate de antigüedades al frente. Suelo: y = 1430."""
    w, h = L.w, L.h
    r = random.Random(sem)
    ys = 1430
    L.add(L.rect(L.lg((0, "#5a9ad8"), (0.6, "#bfe0f0"), (1, "#f8e8c8"))))
    L.add(L.brillo(820, 300, 400, 300, "#fff4d0", 0.5))
    L.add(f'<path d="M-40 900 Q200 760 420 840 Q700 760 1120 860 L1120 1000 L-40 1000 Z" fill="#8aa080"/>')
    for k in range(8):
        x = r.uniform(0, 1080)
        L.add(f'<path d="M{x:.0f} 900 Q{x - 14:.0f} 850 {x:.0f} 790 Q{x + 14:.0f} 850 {x:.0f} 900 Z" fill="#3a5a3a"/>')
    L.add(L.bruma(900, 120, "#f0f0e0", 0.5))
    # tejados
    for fila in range(3):
        y0 = 920 + fila * 60
        for k in range(14):
            x = -40 + k * 85 + fila * 30 + r.uniform(-10, 10)
            hh = r.uniform(80, 160)
            col = mix("#c8a080", "#a8806a", r.random())
            L.add(f'<rect x="{x:.0f}" y="{y0:.0f}" width="90" height="{hh + 200:.0f}" fill="{col}"/>'
                  f'<path d="M{x - 6:.0f} {y0:.0f} L{x + 45:.0f} {y0 - 30:.0f} L{x + 96:.0f} {y0:.0f} Z" fill="#b8502a"/>')
            for j in range(2):
                L.add(f'<rect x="{x + 15 + j * 40:.0f}" y="{y0 + 30:.0f}" width="16" height="28" fill="#4a3424" opacity="0.7"/>')
    # cúpula y campanario
    L.add(f'<rect x="380" y="760" width="300" height="200" fill="#e8dcc0"/>'
          f'<path d="M380 760 Q380 560 530 520 Q680 560 680 760 Z" fill="{L.lg((0, "#e0703a"), (1, "#a8401a"), x2=1, y2=0)}"/>')
    for k in range(1, 6):
        L.add(f'<path d="M530 520 Q{380 + k * 50} 600 {380 + k * 50} 760" stroke="#f4f0e0" stroke-width="6" fill="none"/>')
    L.add('<rect x="505" y="470" width="50" height="60" fill="#f4f0e0"/><path d="M505 470 L530 430 L555 470 Z" fill="#c8b890"/>')
    L.add('<rect x="760" y="560" width="80" height="420" fill="#e8dcc0"/><rect x="760" y="560" width="80" height="420" fill="#c8b8a0" opacity="0.3"/>'
          '<rect x="775" y="600" width="50" height="60" fill="#4a3424"/><path d="M750 560 L800 520 L850 560 Z" fill="#b8502a"/>')
    # calle y escaparate
    L.add(f'<rect x="0" y="1100" width="{w}" height="{ys - 1100}" fill="{L.lg((0, "#d8c4a0"), (1, "#b8a07a"))}"/>')
    L.add('<rect x="180" y="1130" width="720" height="300" fill="#4a2e1a"/><rect x="220" y="1160" width="300" height="240" fill="#2a3a44"/>'
          '<rect x="560" y="1160" width="300" height="240" fill="#2a3a44"/>'
          '<path d="M160 1110 L920 1110 L880 1150 L200 1150 Z" fill="#2a5a3a"/>')
    for k in range(3):
        L.add(f'<rect x="{250 + k * 85}" y="{1290 - k * 20}" width="60" height="{80 + k * 20}" fill="#c8a040" opacity="0.6"/>')
    L.add(L.luz(540, 1280, 400, 160, "#ffe0a0", 0.3))
    L.add(f'<rect x="0" y="{ys}" width="{w}" height="{h - ys}" fill="{L.lg((0, "#9a8a70"), (1, "#5a4e3c"))}"/>')
    for k in range(9):
        L.add(f'<path d="M0 {ys + 10 + k * k * 6} L{w} {ys + 10 + k * k * 6}" stroke="#3a3024" stroke-width="3" opacity="0.4"/>')
    return {"suelo": ys}


# =========================================================================== GENERAR
def generar(dirsvg):
    T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # 01
    trex("trex_a", "a"); trex("trex_b", "b"); trex("trex_ruge", "a", ruge=True)
    estego("estego_a", "a"); estego("estego_b", "b"); estego("estego_gris", "a", gris=True); estego_fosil()
    flor_magnolia(); flor_magnolia("flor_capullo", False); claqueta("claqueta_a"); claqueta("claqueta_b", False)
    palomitas(); mapa_america(); caballero()
    # 02
    nube_grande(); nube_grande("nube_gris", True, 12); elefante("elefante_a", "a"); elefante("elefante_b", "b")
    bascula_plat(); bascula_aguja(); cubo_km(); cubo_metro(); cucharilla(); lupa_gotitas(); vaso_aceite(); avion()
    # 03
    fondo_paisaje(); _a(busto("dama0", DAMA, "sonrisa", luz=SALA)); cuadro_dama(); pared_ganchos()
    armario(); armario("armario_abierto0", True)
    _a(busto("peru_miedo", PERU, "miedo", luz=SALA, ang=-6)); _a(busto("peru_cara", PERU, "concentrada", luz=SALA))
    _a(busto("peru_pillado", PERU, "sorpresa", luz=SALA))
    componer("armario_abierto", 760, 1100, [("armario_abierto0", 0, 0, 760), ("peru_miedo", 150, 140, 460, 'opacity="0.85"')],
             encima='<rect x="90" y="100" width="580" height="950" fill="#0a0604" opacity="0.45"/>')
    baul(); baul("baul_abierto", True); puerta_cadena(); tren()
    _a(busto("pica0", PICA, "neutra", luz=SALA)); lampara_interrogatorio()
    peru_camina("a"); peru_camina("b")
    T25.p_de_pie("peru_pie", PERU, 3, "concentrada", 0, luz=SALA)
    for nm, pj, pose in (("visit_1", VIS1, 0), ("visit_2", VIS2, 1), ("visit_3", VIS3, 0)):
        T25.p_de_pie(nm, pj, pose, "sorpresa", 0, luz=SALA)
    fondos = ((bg_jurasico, {}, "bg_jurasico"), (bg_jurasico, {"paleta": "cretacico"}, "bg_cretacico"), (bg_cine, {}, "bg_cine"),
              (bg_cielo_campo, {}, "bg_cielo_campo"), (bg_cielo_campo, {"hora": "tarde"}, "bg_cielo_tarde"),
              (bg_louvre, {}, "bg_louvre"), (bg_louvre, {"noche": True}, "bg_louvre_noche"), (bg_buhardilla, {}, "bg_buhardilla"),
              (bg_florencia, {}, "bg_florencia"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9400 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
