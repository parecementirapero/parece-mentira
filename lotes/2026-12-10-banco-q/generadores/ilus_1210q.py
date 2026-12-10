"""Ilustraciones del lote 2026-12-10-banco-q (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
algunas piezas de los bancos del 2026-12-09 y 2026-12-10 (cargadas por ruta) y añade solo las piezas nuevas:
01 los círculos de hadas de Namibia · 02 el Salar de Uyuni, el espejo más grande del mundo.
Uso: python3 ilus_1210q.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
import ilus_personajes as IP  # noqa: E402
from ilus_personajes import Lz, _pj, mat, F, sombra_suelo, PIEL2, PIEL3  # noqa: E402


def _carga(nombre, lote):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(RAIZ, "lotes", lote, "generadores", nombre + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


T03 = _carga("ilus_1203t", "2026-12-03-tarde")

SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
DESIERTO = dict(luz=(-0.8, -0.6), rim="#ffe2b0")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


# =========================================================================== comunes
def _mata(x, y, alto, r, n=5, abre=0.55, seca=False):
    """Mata de hierba de lado (un solo path de trazos): base en (x, y)."""
    d = ""
    for k in range(n):
        a = (k / max(1, n - 1) - 0.5) * abre * 2 + r.uniform(-0.12, 0.12)
        h = alto * r.uniform(0.7, 1.05)
        cx, cy = x + math.sin(a) * h * 0.35, y - h * 0.55
        ex, ey = x + math.sin(a) * h * (0.75 if not seca else 0.95), y - h * (1 if not seca else 0.8)
        d += f"M{x + r.uniform(-alto * 0.04, alto * 0.04):.1f} {y:.1f} Q{cx:.1f} {cy:.1f} {ex:.1f} {ey:.1f} "
    return d


def _trazos(paths_por_color, ancho):
    return "".join(f'<path d="{d}" stroke="{c}" stroke-width="{ancho}" fill="none" stroke-linecap="round" opacity="{op}"/>'
                   for (c, op), d in paths_por_color.items() if d)


# =========================================================================== 01 · círculos de hadas
HZ_N = 835           # horizonte del fondo del Namib
KY, KX = 2400, 1100  # proyección: y = HZ + KY/Z ; x = 540 + X*KX/Z


def _proy(X, Zd):
    return 540 + X * KX / Zd, HZ_N + KY / Zd


def _circulos_perspectiva():
    """Centros (X, Z) de los círculos del fondo (red hexagonal con algo de azar), del más lejano al más cercano."""
    r = random.Random(77)
    out = []
    S, dz = 4.4, 3.8
    k = 0
    Zd = 3.6
    while Zd < 70:
        off = (k % 2) * S / 2
        for j in range(-12, 13):
            X = j * S + off + r.uniform(-0.5, 0.5)
            x, _ = _proy(X, Zd)
            if -300 < x < 1380:
                out.append((X, Zd + r.uniform(-0.3, 0.3), 1.15 * r.uniform(0.8, 1.15)))
        Zd += dz
        k += 1
    out.sort(key=lambda c: -c[1])
    return out


CIRC_LADO = _circulos_perspectiva()


def bg_namib(L, sem=1401, noche=False, ocaso=False):
    """El Namib a media tarde (o de noche): dunas rojas al fondo y la llanura de hierba amarilla salpicada de círculos
    sin hierba, en red, hasta el horizonte. Sin personas."""
    w, h = L.w, L.h
    r = random.Random(sem)
    if noche:
        L.add(L.rect(L.lg((0, "#04061a"), (0.3, "#141a46"), (0.44, "#3a2e5e"))))
        L.add(L.polvo(260, 0, 0, w, 780, "#ffffff", 2.4, 0.9, sem + 1))
        L.add(L.brillo(820, 300, 60, 60, "#fff6dc", 1.0, nucleo=0.5), L.brillo(820, 300, 240, 240, "#9fb8ff", 0.25))
    elif ocaso:
        L.add(L.rect(L.lg((0, "#241c4a"), (0.2, "#7a3a6a"), (0.36, "#f07a48"), (0.44, "#ffc878"))))
        L.add(L.brillo(820, 770, 120, 120, "#fff0c0", 1.0, nucleo=0.55), L.luz(820, 770, 900, 520, "#ff9a50", 0.6))
        for _ in range(6):
            x, y = r.uniform(0, w), r.uniform(200, 560)
            L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(90, 190):.0f}" ry="{r.uniform(12, 24):.0f}" fill="#ffb0a0" opacity="0.5"/>')
    else:
        L.add(L.rect(L.lg((0, "#2a66aa"), (0.26, "#76ace0"), (0.42, "#f4d29a"), (0.45, "#f8dcac"))))
        L.add(L.brillo(170, 690, 90, 90, "#fff8e0", 1.0, nucleo=0.55), L.luz(170, 690, 700, 420, "#ffcf8a", 0.55))
        for _ in range(5):
            x, y = r.uniform(0, w), r.uniform(180, 520)
            L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(80, 170):.0f}" ry="{r.uniform(14, 30):.0f}" fill="#ffffff" opacity="0.55"/>')
    # inselbergs lejanos
    lej = "#9a7a9a" if not noche else "#2a2448"
    L.add(f'<path d="M-20 800 L60 770 Q120 720 170 760 L260 780 L330 740 Q400 690 470 750 L560 785 L700 772 Q790 700 860 745 L960 790 L1100 770 L1100 840 L-20 840 Z" fill="{lej}" opacity="0.75"/>')
    L.add(L.bruma(800, 70, "#ffe6c0" if not noche else "#3a3060", 0.45))
    # dunas rojas
    dun_l, dun_s = ("#ee9860", "#b8562e") if not noche else ("#5a3a4a", "#2a1a2a")
    for k in range(3):
        y0 = 790 + k * 16
        pts = [(-40 + i * 140 + r.uniform(-30, 30), y0 + r.uniform(-28, 6)) for i in range(10)]
        d = f"M-40 850 " + " ".join(f"Q{px - 50:.0f} {py - 18:.0f} {px:.0f} {py:.0f}" for px, py in pts) + " L1120 850 Z"
        L.add(f'<path d="{d}" fill="{dun_s if k % 2 else dun_l}" opacity="{0.8 + k * 0.07:.2f}"/>')
    # llanura de hierba
    if noche:
        L.add(L.rect(L.lg((0, "#3a3a4a"), (0.4, "#2a2a38"), (1, "#141420")), y=835, h=h - 835))
    else:
        L.add(L.rect(L.lg((0, "#d8c080"), (0.25, "#c4a85e"), (1, "#8a7438")), y=835, h=h - 835))
    L.add(L.bruma(850, 60, "#fff0d0" if not noche else "#4a4070", 0.5))
    tufts = {}
    arena_c, arena_b = ("#eaa070", "#c47448") if not noche else ("#6a5060", "#4a3448")
    anillo = "#7a8a36" if not noche else "#28302a"
    for X, Zd, R in CIRC_LADO:
        x, y = _proy(X, Zd)
        rx, ry = R * KX / Zd, R * KY / Zd ** 2
        L.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx * 1.32:.1f}" ry="{ry * 1.32:.1f}" fill="{anillo}" opacity="0.55"/>')
        L.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{L.rgu(x - rx * 0.2, y - ry * 0.2, rx * 1.1, ry * 1.1, (0, arena_c, 1), (0.8, arena_c, 1), (1, arena_b, 1))}"/>')
        if Zd < 24:   # matas del anillo, más altas
            n = int(40 * 10 / Zd)
            for i in range(n):
                a = i / n * 2 * math.pi
                px, py = x + math.cos(a) * rx * 1.08, y + math.sin(a) * ry * 1.08
                key = ("#5e6a24" if not noche else "#1a201a", 0.9) if i % 2 else ("#a0a848" if not noche else "#3a4234", 0.9)
                tufts[key] = tufts.get(key, "") + _mata(px, py, 260 / Zd, r, 4, 0.4)
    # hierba suelta por toda la llanura (fuera de los círculos)
    for _ in range(1400):
        Zd = 2.2 + r.random() ** 1.6 * 50
        X = r.uniform(-0.5 * Zd, 0.5 * Zd) * 1.05
        dentro = any((X - cx) ** 2 + (Zd - cz) ** 2 < (cr * 1.05) ** 2 for cx, cz, cr in CIRC_LADO if abs(cz - Zd) < 2)
        if dentro:
            continue
        x, y = _proy(X, Zd)
        key = r.choice([("#e8d08a", 0.8), ("#b8984e", 0.8), ("#8a7a3a", 0.7)]) if not noche else r.choice([("#4a4a5a", 0.7), ("#2a2a36", 0.7)])
        tufts[key] = tufts.get(key, "") + _mata(x, y, 150 / Zd, r, 4, 0.5)
    for (c, op), d in tufts.items():
        L.add(f'<path d="{d}" stroke="{c}" stroke-width="2.6" fill="none" stroke-linecap="round" opacity="{op}"/>')
    if ocaso:
        L.add(L.luz(820, 900, 1100, 700, "#ff8a40", 0.45))
    elif not noche:
        L.add(L.luz(170, 760, 900, 500, "#ffcf8a", 0.3))
    L.add(L.oscuridad(540, 1100, 900, 1300, "#1a0a04" if not noche else "#02030a", 0.5, 0.0, 0.12))
    return {}


# red hexagonal de la vista desde arriba (centros en px del fondo 1080×1920)
def _circulos_arriba():
    r = random.Random(91)
    s, hf = 250, 216
    out = []
    for fila in range(-1, 11):
        for col in range(-1, 6):
            x = 40 + col * s + (fila % 2) * s / 2 + r.uniform(-12, 12)
            y = 60 + fila * hf + r.uniform(-12, 12)
            out.append((x, y, r.uniform(70, 96)))
    return out


CIRC_ARRIBA = _circulos_arriba()


def bg_namib_arriba(L, sem=1402):
    """La llanura vista desde el cielo (como un dron): hierba amarilla y círculos de arena rojiza en red de panal."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#c8ac64"), (0.5, "#b89a54"), (1, "#a88a48"))))
    L.add(f'<rect width="{w}" height="{h}" filter="{L.ruido("#6a5a2a", sem, 0.01, 2.2, 1.0, 3)}" opacity="0.45"/>')
    tufts = {}
    for _ in range(3800):
        x, y = r.uniform(-10, w + 10), r.uniform(-10, h + 10)
        if any((x - cx) ** 2 + (y - cy) ** 2 < (cr + 6) ** 2 for cx, cy, cr in CIRC_ARRIBA if abs(cy - y) < 110):
            continue
        a = r.uniform(0, 2 * math.pi)
        l = r.uniform(5, 11)
        key = r.choice([("#e8d490", 0.8), ("#8a7434", 0.7), ("#6a6a2a", 0.55)])
        tufts[key] = tufts.get(key, "") + f"M{x:.0f} {y:.0f} l{math.cos(a) * l:.1f} {math.sin(a) * l:.1f} "
    for cx, cy, cr in CIRC_ARRIBA:
        # anillo de hierba más espesa
        L.add(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{cr + 26:.0f}" fill="none" stroke="#6e7a2e" stroke-width="24" opacity="0.75"/>')
        for i in range(70):
            a = i / 70 * 2 * math.pi + r.uniform(-0.03, 0.03)
            rr = cr + r.uniform(2, 34)
            x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
            key = r.choice([("#4e5a1e", 0.9), ("#9aa040", 0.9)])
            tufts[key] = tufts.get(key, "") + f"M{x:.0f} {y:.0f} l{math.cos(a) * 9:.1f} {math.sin(a) * 9:.1f} "
        L.add(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{cr:.0f}" fill="{L.rgu(cx, cy, cr, cr, (0, "#eca472", 1), (0.75, "#de8e5c", 1), (1, "#b86a40", 1))}"/>',
              f'<path d="M{cx - cr * 0.7:.0f} {cy - cr * 0.7:.0f} A{cr:.0f} {cr:.0f} 0 0 1 {cx + cr * 0.7:.0f} {cy - cr * 0.7:.0f}" stroke="#7a4424" stroke-width="10" fill="none" opacity="0.35"/>')
        for k in range(4):   # ondas de arena
            yy = cy - cr * 0.5 + k * cr * 0.32
            L.add(f'<path d="M{cx - cr * 0.6:.0f} {yy:.0f} q{cr * 0.3:.0f} -8 {cr * 0.6:.0f} 0 t{cr * 0.6:.0f} 0" stroke="#f6c49a" stroke-width="3" fill="none" opacity="0.5"/>')
    for (c, op), d in tufts.items():
        L.add(f'<path d="{d}" stroke="{c}" stroke-width="3" fill="none" stroke-linecap="round" opacity="{op}"/>')
    L.add(L.luz(200, 300, 900, 900, "#fff0c8", 0.25))
    L.add(L.oscuridad(540, 960, 800, 1200, "#1a0e04", 0.45, 0.0, 0.1))
    return {}


def circulo_arriba(n="circulo_arriba"):
    """Un círculo de hadas visto desde arriba (900×900): arena rojiza con ondas, anillo de hierba espesa y la hierba de
    alrededor que se funde en transparente."""
    w = h = 900
    z = Lz(n, w, h, **DESIERTO)
    r = random.Random(5)
    cx = cy = 450
    R = 270
    m = z.id()
    z.defs.append(f'<radialGradient id="{m}g" cx="450" cy="450" r="450" gradientUnits="userSpaceOnUse"><stop offset="0.8" stop-color="#fff"/>'
                  f'<stop offset="1" stop-color="#000"/></radialGradient><mask id="{m}"><rect width="900" height="900" fill="url(#{m}g)"/></mask>')
    s = f'<circle cx="450" cy="450" r="445" fill="{z.rad((450, 450), 445, [(0, "#c4a660"), (1, "#a88c48")])}"/>'
    tufts = {}
    for _ in range(1300):
        a, rr = r.uniform(0, 2 * math.pi), r.uniform(R + 10, 450)
        x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        b = r.uniform(0, 2 * math.pi)
        l = r.uniform(8, 18)
        key = r.choice([("#ead48e", 0.85), ("#8a7434", 0.75), ("#6a6a2a", 0.6)])
        tufts[key] = tufts.get(key, "") + f"M{x:.0f} {y:.0f} l{math.cos(b) * l:.1f} {math.sin(b) * l:.1f} "
    for i in range(420):   # anillo espeso: matas radiales verdes
        a = i / 420 * 2 * math.pi + r.uniform(-0.01, 0.01)
        rr = R + r.uniform(-4, 70)
        x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        l = r.uniform(14, 30)
        b = a + r.uniform(-0.6, 0.6)
        key = r.choice([("#4e5e1e", 0.95), ("#8a9a36", 0.95), ("#b4b852", 0.9)])
        tufts[key] = tufts.get(key, "") + f"M{x:.0f} {y:.0f} l{math.cos(b) * l:.1f} {math.sin(b) * l:.1f} "
    s += _trazos(tufts, 3.2)
    s += (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((cx - 40, cy - 40), R * 1.1, [(0, "#f2b07c"), (0.7, "#e2925e"), (1, "#b8683c")])}"/>'
          f'<path d="M{cx - R * 0.8} {cy - R * 0.55} A{R} {R} 0 0 1 {cx + R * 0.55} {cy - R * 0.8}" stroke="#6a381c" stroke-width="22" fill="none" opacity="0.3"/>')
    for k in range(9):   # ondas de arena
        yy = cy - R * 0.8 + k * R * 0.2
        half = math.sqrt(max(0, R ** 2 - (yy - cy) ** 2)) * 0.85
        s += f'<path d="M{cx - half:.0f} {yy:.0f} Q{cx - half / 2:.0f} {yy - 10:.0f} {cx:.0f} {yy:.0f} T{cx + half:.0f} {yy:.0f}" stroke="#ffd2a8" stroke-width="5" fill="none" opacity="0.45"/>'
    for _ in range(60):
        a, rr = r.uniform(0, 2 * math.pi), r.uniform(0, R * 0.9)
        s += f'<circle cx="{cx + math.cos(a) * rr:.0f}" cy="{cy + math.sin(a) * rr:.0f}" r="{r.uniform(2, 5):.1f}" fill="#9a5a34" opacity="0.4"/>'
    z(f'<g mask="url(#{m})">{s}</g>')
    z.guardar(textura=True)
    return _a(n)


def circulo_lado(n="circulo_lado", seco=False):
    """Un círculo de hadas a ras de suelo (1100×560): la arena pelada en el centro y el anillo de hierba alta alrededor.
    La hierba de los lados se funde en transparente para posarlo sobre el fondo del Namib."""
    w, h = 1100, 560
    z = Lz(n, w, h, **DESIERTO)
    r = random.Random(8)
    cx, cy, rx, ry = 550, 330, 360, 118
    z(f'<ellipse cx="{cx}" cy="{cy + 10}" rx="540" ry="230" fill="{z.rad((cx, cy + 10), 540, [(0, "#b49a54", 1), (0.6, "#b49a54", 0.85), (1, "#b49a54", 0)])}" '
      f'transform="translate(0 {cy + 10}) scale(1 0.426) translate(0 {-(cy + 10)})"/>')
    back, front = {}, {}
    for i in range(170):
        a = i / 170 * 2 * math.pi
        rr = r.uniform(1.0, 1.22)
        px, py = cx + math.cos(a) * rx * rr, cy + math.sin(a) * ry * rr
        verde = ("#5e6e22", 1) if i % 3 else ("#a8b04a", 1)
        alto = r.uniform(70, 120) * (0.85 + 0.25 * (py - cy + ry) / (2 * ry))
        dic = back if math.sin(a) < 0 else front
        dic[verde] = dic.get(verde, "") + _mata(px, py, alto, r, 6, 0.5)
    for _ in range(160):   # hierba suelta de fuera
        a = r.uniform(0, 2 * math.pi)
        rr = r.uniform(1.3, 1.5)
        px, py = cx + math.cos(a) * rx * rr, cy + math.sin(a) * ry * rr
        if not (20 < px < 1080 and 40 < py < 545):
            continue
        dic = back if math.sin(a) < 0 else front
        key = r.choice([("#e2c884", 0.9), ("#a88a44", 0.9)])
        dic[key] = dic.get(key, "") + _mata(px, py, r.uniform(40, 70), r, 4, 0.5)
    z(_trazos(back, 4))
    z(f'<g transform="translate({cx} {cy}) scale(1 {ry / rx:.4f})"><circle r="{rx}" fill="{z.rad((-60, -40), rx * 1.1, [(0, "#f4b27c"), (0.75, "#e2925a"), (1, "#b4643a")])}"/></g>')
    for k in range(5):
        yy = cy - ry * 0.6 + k * ry * 0.3
        half = rx * math.sqrt(max(0, 1 - ((yy - cy) / ry) ** 2)) * 0.8
        z(f'<path d="M{cx - half:.0f} {yy:.0f} Q{cx - half / 2:.0f} {yy - 6:.0f} {cx:.0f} {yy:.0f} T{cx + half:.0f} {yy:.0f}" stroke="#ffd4a8" stroke-width="4" fill="none" opacity="0.5"/>')
    z(f'<path d="M{cx - rx} {cy} A{rx} {ry} 0 0 1 {cx + rx} {cy}" stroke="#6a381c" stroke-width="16" fill="none" opacity="0.25"/>')
    z(_trazos(front, 4))
    z.guardar(textura=True)
    return _a(n)


def bg_corte_namib(L, sem=1403):
    """El suelo del Namib cortado como un pastel: cielo y dunas arriba, la superficie con hierba a los lados y el
    círculo pelado en el centro (x 330–750), y abajo capas de arena con las raíces de la hierba de los bordes."""
    w, h = L.w, L.h
    r = random.Random(sem)
    S = 720
    L.add(L.rect(L.lg((0, "#3a78ba"), (0.25, "#8cc0e8"), (0.36, "#f4d8a6"))))
    L.add(L.brillo(880, 420, 70, 70, "#fff8e0", 1.0, nucleo=0.5), L.luz(880, 420, 600, 400, "#ffcf8a", 0.45))
    L.add(f'<path d="M-20 640 Q160 560 320 620 Q480 560 640 610 Q820 540 1100 620 L1100 {S} L-20 {S} Z" fill="#d87a44" opacity="0.85"/>')
    L.add(f'<path d="M-20 670 Q200 620 420 660 Q640 620 860 664 Q980 640 1100 660 L1100 {S} L-20 {S} Z" fill="#c8a868"/>')
    # sección de arena
    L.add(f'<rect x="0" y="{S}" width="{w}" height="{h - S}" fill="{L.lg((0, "#e0aa70"), (0.3, "#c48a52"), (0.7, "#9a6638"), (1, "#5e3a1e"))}"/>')
    for k in range(14):
        y = S + 60 + k * 85 + r.uniform(-15, 15)
        L.add(f'<path d="M0 {y:.0f} Q270 {y + r.uniform(-20, 20):.0f} 540 {y:.0f} T1080 {y + r.uniform(-12, 12):.0f}" stroke="#7a4e2a" stroke-width="{r.uniform(2, 5):.1f}" fill="none" opacity="0.35"/>')
    L.add(L.polvo(500, 0, S + 10, w, h, "#fff0d0", 2.4, 0.45, sem + 3), L.polvo(200, 0, S + 10, w, h, "#4a2a14", 3.5, 0.4, sem + 4))
    # borde cortado (luz)
    L.add(f'<rect x="0" y="{S - 4}" width="{w}" height="10" fill="#f6d0a0" opacity="0.8"/>')
    # raíces de las matas de los bordes (hacia abajo y hacia el centro)
    raices = ""
    for x0 in list(range(20, 330, 34)) + list(range(760, 1080, 34)):
        x = x0 + r.uniform(-8, 8)
        for _ in range(3):
            px, py = x, S + 4
            hacia = 1 if x < 540 else -1
            dd = f"M{px:.0f} {py:.0f}"
            for s in range(6):
                px += r.uniform(-14, 14) + hacia * r.uniform(0, 10) * (s > 2)
                py += r.uniform(40, 80)
                dd += f" L{px:.0f} {py:.0f}"
            raices += dd + " "
    L.add(f'<path d="{raices}" stroke="#f4e4c0" stroke-width="3" fill="none" opacity="0.65"/>')
    # hierba en la superficie a los lados; el centro, pelado
    tufts = {}
    for x in range(0, 1100, 9):
        if 320 < x < 760:
            continue
        borde = x < 320 and x > 250 or x > 760 and x < 830
        alto = r.uniform(110, 190) if borde else r.uniform(70, 130)
        key = ("#4e5e1a", 1) if borde and r.random() < 0.6 else r.choice([("#e0c878", 1), ("#8a7434", 1), ("#9aa040", 1), ("#6a7a28", 1)])
        tufts[key] = tufts.get(key, "") + _mata(x + r.uniform(-4, 4), S, alto, r, 6, 0.55)
    for (c, op), d in tufts.items():
        L.add(f'<path d="{d}" stroke="{c}" stroke-width="4" fill="none" stroke-linecap="round" opacity="{op}"/>')
    L.add(f'<path d="M330 {S} Q540 {S - 14} 750 {S}" stroke="#f2b07c" stroke-width="10" fill="none"/>')
    L.add(L.oscuridad(540, 1050, 900, 1200, "#140a04", 0.55, 0.0, 0.15))
    return {}


def agua_suelo(n="agua_suelo"):
    """Mancha de humedad bajo el círculo (800×700): arena oscura azulada con gotitas que brillan."""
    w, h = 800, 700
    z = Lz(n, w, h, **SOL)
    r = random.Random(12)
    z(f'<ellipse cx="400" cy="350" rx="390" ry="340" fill="{z.rad((400, 330), 390, [(0, "#2a5a9a", 0.75), (0.55, "#3a6aa8", 0.5), (1, "#3a6aa8", 0)])}"/>')
    for _ in range(70):
        a, rr = r.uniform(0, 2 * math.pi), r.random() ** 0.7 * 280
        x, y = 400 + math.cos(a) * rr, 350 + math.sin(a) * rr * 0.85
        c = r.uniform(4, 10)
        z(f'<path d="M{x:.0f} {y - c * 1.6:.0f} Q{x + c:.0f} {y:.0f} {x:.0f} {y + c * 0.6:.0f} Q{x - c:.0f} {y:.0f} {x:.0f} {y - c * 1.6:.0f} Z" fill="#9fd8ff" opacity="{r.uniform(0.5, 0.95):.2f}"/>',
          f'<circle cx="{x - c * 0.25:.0f}" cy="{y - c * 0.3:.0f}" r="{c * 0.22:.1f}" fill="#ffffff" opacity="0.8"/>')
    z.guardar(textura=False)
    return _a(n)


def nido_termitas(n="nido_termitas"):
    """Galerías de termitas bajo el círculo (900×760): túneles ramificados con cámaras, oscuros con borde claro."""
    w, h = 900, 760
    z = Lz(n, w, h, **DESIERTO)
    r = random.Random(21)
    tun = ""
    nodos = []
    for k in range(5):   # tronco que baja en zigzag y ramas a los lados
        x0, y0 = 450 + (k % 2) * 40 - 20, 40 + k * 140
        x1, y1 = 450 - (k % 2) * 40 + 20, 40 + (k + 1) * 140
        tun += f"M{x0} {y0} Q{(x0 + x1) / 2 + 30} {(y0 + y1) / 2} {x1} {y1} "
        for lado in (-1, 1):
            L_ = r.uniform(180, 380)
            ex, ey = x1 + lado * L_, y1 + r.uniform(-60, 80)
            ex, ey = min(860, max(40, ex)), min(720, max(40, ey))
            tun += f"M{x1} {y1} Q{(x1 + ex) / 2} {y1 - r.uniform(20, 60):.0f} {ex:.0f} {ey:.0f} "
            nodos.append((ex, ey))
            if r.random() < 0.6:
                fx, fy = ex + lado * r.uniform(-60, 40), ey + r.uniform(60, 120)
                fx, fy = min(860, max(40, fx)), min(720, max(40, fy))
                tun += f"M{ex:.0f} {ey:.0f} L{fx:.0f} {fy:.0f} "
                nodos.append((fx, fy))
    z(f'<path d="{tun}" stroke="#f0c894" stroke-width="26" fill="none" stroke-linecap="round" opacity="0.7"/>',
      f'<path d="{tun}" stroke="#3a1e0c" stroke-width="18" fill="none" stroke-linecap="round"/>')
    for x, y in nodos[::2]:
        z(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="40" ry="24" fill="#f0c894" opacity="0.7"/><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="34" ry="19" fill="#2a1408"/>')
        for _ in range(3):
            z(f'<ellipse cx="{x + r.uniform(-18, 18):.0f}" cy="{y + r.uniform(-6, 6):.0f}" rx="7" ry="4" fill="#f4e6c8" transform="rotate({r.uniform(-40, 40):.0f} {x:.0f} {y:.0f})"/>')
    z.guardar(textura=True)
    return _a(n)


def termita(n="termita_a", fot="a"):
    """Termita de arena vista desde arriba (600×420), cabeza a la derecha: abdomen claro y blando, cabeza anaranjada con
    mandíbulas oscuras, antenas de cuentas y seis patas. `b`: patas y mandíbulas en la otra posición."""
    w, h = 600, 420
    z = Lz(n, w, h, **SOL)
    sombra_suelo(z, 290, 300, 240, 40, op=0.3)
    sg = 1 if fot == "a" else -1
    patas = ""
    for k, (x, ab) in enumerate(((330, 0.0), (370, 0.0), (405, 0.0))):
        for lado in (-1, 1):
            a1 = (k - 1) * 0.5 + sg * lado * (0.25 if k % 2 else -0.25)
            px, py = x, 210 + lado * 30
            kx, ky = px + math.sin(a1) * 70, py + lado * 80
            ex, ey = kx + math.sin(a1) * 60 - 20, ky + lado * 70
            patas += f"M{px} {py} L{kx:.0f} {ky:.0f} L{ex:.0f} {ey:.0f} "
    z(f'<path d="{patas}" stroke="#b08a5a" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<path d="{patas}" stroke="#e8cfa4" stroke-width="4" fill="none" stroke-linecap="round" opacity="0.7"/>')
    # abdomen
    z(f'<ellipse cx="200" cy="210" rx="165" ry="105" fill="{z.rad((170, 170), 190, [(0, "#fff6e4"), (0.6, "#eedcb8"), (1, "#c8ac80")])}"/>')
    for k in range(6):
        x = 90 + k * 40
        z(f'<path d="M{x} 130 Q{x - 14} 210 {x} 292" stroke="#b89868" stroke-width="4" fill="none" opacity="0.6"/>')
    z('<ellipse cx="160" cy="160" rx="70" ry="22" fill="#ffffff" opacity="0.55"/>')
    # tórax
    z(f'<ellipse cx="365" cy="210" rx="55" ry="48" fill="{z.rad((350, 190), 70, [(0, "#f6e8cc"), (1, "#c8a878")])}"/>')
    # cabeza
    z(f'<ellipse cx="455" cy="210" rx="62" ry="58" fill="{z.rad((440, 190), 80, [(0, "#f0a85a"), (0.7, "#c8742a"), (1, "#8a4614")])}"/>',
      '<ellipse cx="440" cy="186" rx="22" ry="10" fill="#ffffff" opacity="0.45"/>')
    ab = 18 if fot == "a" else 34
    for lado in (-1, 1):
        z(f'<path d="M500 {210 + lado * 20} Q{560} {210 + lado * (ab + 30)} {585} {210 + lado * 6} Q{555} {210 + lado * (ab + 10)} {505} {210 + lado * 34} Z" fill="#3a1a08"/>')
        ant = f"M470 {210 + lado * 50}"
        pts = []
        for k in range(9):
            pts.append((470 + k * 14, 210 + lado * (50 + k * 12 - (k * k) * (0.6 if fot == "a" else 0.9))))
        for x, y in pts:
            z(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="#b87a3a"/>')
    z.guardar(textura=True)
    return _a(n)


def mata_raiz(n="mata_raiz_verde", seca=False):
    """Una mata de hierba con sus raíces (500×900): encima del suelo (y=330) las hojas; debajo, un bloque de arena
    cortado con las raíces largas. `seca`: hojas amarillas y caídas (las raíces, enteras: sin mordiscos)."""
    w, h = 500, 900
    z = Lz(n, w, h, **DESIERTO)
    r = random.Random(31)
    S = 330
    z(f'<rect x="40" y="{S}" width="420" height="540" rx="18" fill="{z.lin((0, S), (0, 870), [(0, "#e2ac72"), (1, "#9a6638")])}"/>',
      f'<rect x="40" y="{S}" width="420" height="10" fill="#f6d0a0"/>')
    for k in range(6):
        y = S + 60 + k * 85
        z(f'<path d="M40 {y} Q250 {y + r.uniform(-14, 14):.0f} 460 {y}" stroke="#7a4e2a" stroke-width="3" fill="none" opacity="0.35"/>')
    raiz = ""
    for k in range(9):
        px, py = 250 + r.uniform(-20, 20), S + 6
        dd = f"M{px:.0f} {py:.0f}"
        for s in range(7):
            px += r.uniform(-26, 26)
            px = min(440, max(60, px))
            py += r.uniform(50, 75)
            dd += f" L{px:.0f} {py:.0f}"
        raiz += dd + " "
    z(f'<path d="{raiz}" stroke="#6a4424" stroke-width="7" fill="none" opacity="0.4" stroke-linejoin="round"/>',
      f'<path d="{raiz}" stroke="#f6e6c2" stroke-width="4" fill="none" stroke-linejoin="round"/>')
    hojas = {}
    for k in range(26):
        a = (k / 25 - 0.5) * (1.6 if not seca else 2.6)
        alto = r.uniform(200, 310) * (1 if not seca else 0.8)
        if seca:
            ex, ey = 250 + math.sin(a) * alto * 0.9, S - alto * 0.45 + abs(a) * 60
            cx, cy = 250 + math.sin(a) * alto * 0.5, S - alto * 0.75
        else:
            ex, ey = 250 + math.sin(a) * alto * 0.6, S - alto
            cx, cy = 250 + math.sin(a) * alto * 0.2, S - alto * 0.6
        key = (r.choice(["#c8a24a", "#a8823a", "#e2c47a"]) if seca else r.choice(["#4e6a1e", "#7a9a2e", "#a8c04a"]), 1)
        hojas[key] = hojas.get(key, "") + f"M{250 + r.uniform(-14, 14):.0f} {S} Q{cx:.0f} {cy:.0f} {ex:.0f} {ey:.0f} "
    z(_trazos(hojas, 7))
    z.guardar(textura=True)
    return _a(n)


def raiz(n="raiz_mordida", mordida=True):
    """Raíz de hierba muy de cerca (900×420), horizontal. `mordida`: con muescas de mordisco y migas; si no, entera."""
    w, h = 900, 420
    z = Lz(n, w, h, **DESIERTO)
    r = random.Random(41)
    top = [(40 + i * 41, 170 + r.uniform(-8, 8) + math.sin(i * 0.5) * 14) for i in range(21)]
    bot = [(x, y + 80 + r.uniform(-6, 6)) for x, y in top]
    if mordida:
        for c in (5, 11, 16):
            for d in (-1, 0, 1):
                x, y = top[c + d]
                top[c + d] = (x, y + (38 if d == 0 else 22))
        for c in (8, 14):
            x, y = bot[c]
            bot[c] = (x, y - 34)
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in top) + " L" + " L".join(f"{x:.0f} {y:.0f}" for x, y in reversed(bot)) + " Z"
    z(f'<path d="{d}" fill="{z.lin((0, 160), (0, 260), [(0, "#fff4d8"), (0.5, "#e8d0a0"), (1, "#a88050")])}" stroke="#8a6438" stroke-width="3"/>')
    for k in range(12):
        x = 60 + k * 70
        z(f'<path d="M{x} 190 q20 20 40 0" stroke="#c8a878" stroke-width="3" fill="none" opacity="0.6"/>')
    for k in range(8):   # pelos de la raíz
        x = 80 + k * 100
        z(f'<path d="M{x} 250 q10 50 -6 90 M{x + 30} 250 q-6 40 10 70" stroke="#e8d4a8" stroke-width="3" fill="none" opacity="0.8"/>')
    if mordida:
        for _ in range(26):
            z(f'<ellipse cx="{r.uniform(200, 720):.0f}" cy="{r.uniform(300, 380):.0f}" rx="{r.uniform(4, 9):.0f}" ry="{r.uniform(3, 6):.0f}" fill="#d8b888"/>')
    z.guardar(textura=True)
    return _a(n)


def hada(n="hada"):
    """Lucecita de cuento (360×360): un punto de luz con cuatro alas transparentes, sin cara (no es ningún personaje)."""
    z = Lz(n, 360, 360, **SOL)
    z(f'<circle cx="180" cy="180" r="175" fill="{z.rad((180, 180), 175, [(0, "#fff6c8", 0.9), (0.3, "#ffd8f0", 0.4), (1, "#ffd8f0", 0)])}"/>')
    for a, s in ((-35, 1), (35, 1), (-150, 0.75), (150, 0.75)):
        z(f'<g transform="rotate({a} 180 180)"><ellipse cx="{180 + 70 * s:.0f}" cy="180" rx="{70 * s:.0f}" ry="{32 * s:.0f}" fill="#dff8ff" opacity="0.55" stroke="#ffffff" stroke-width="2"/></g>')
    z('<ellipse cx="180" cy="186" rx="14" ry="30" fill="#fffbe6"/><circle cx="180" cy="148" r="14" fill="#ffffff"/>')
    z.guardar(textura=False)
    return _a(n)


BIOLOGO = _pj(nombre="biol", peinado="corto", pelo="#6a5a4a", barba="#6a5a4a", top=mat("#b8a878", "#dccca0", "#7a6a44"), prenda="camisa",
              pant=mat("#5a5040"), edad=55, piel=PIEL2, iris="#3a5a7a", bota=mat("#6a4a2a"))
CIENTIFICA = _pj(nombre="cienti", fem=True, peinado="coleta", pelo="#1e140c", top=mat("#2a7f9e", "#5fb3cf", "#174a5e"), prenda="camisa",
                 pant=mat("#4a4a52"), edad=38, piel=PIEL3, iris="#2a1a10", bota=mat("#5a3a20"))
VIAJERA = _pj(nombre="viaj", fem=True, peinado="coleta", pelo="#2a1a10", top=mat("#d8392c", "#f26a58", "#7a1c14"), prenda="polar",
              pant=mat("#2e3440"), edad=30, piel=PIEL3, iris="#2a1a10", bota=mat("#4a3020"))


# =========================================================================== 02 · Salar de Uyuni
HZ_U = 900


def _montes_uyuni(L, y, col, op=1.0, nieve=True, espejo=False):
    """Cordillera lejana y un volcán; `espejo`: dibujada boca abajo bajo la línea y."""
    s = -1 if espejo else 1
    pts = [(-20, 0), (60, 24), (150, 40), (230, 30), (300, 52), (360, 86), (420, 64), (470, 40), (540, 20), (620, 30), (700, 22), (760, 38),
           (820, 70), (880, 132), (930, 150), (990, 120), (1040, 60), (1100, 40)]
    d = f"M-20 {y} " + " ".join(f"L{x} {y - s * hh:.0f}" for x, hh in pts) + f" L1100 {y} Z"
    out = f'<path d="{d}" fill="{col}" opacity="{op}"/>'
    if nieve:
        out += f'<path d="M880 {y - s * 132} L930 {y - s * 150} L975 {y - s * 128} L950 {y - s * 120} L925 {y - s * 132} L900 {y - s * 118} Z" fill="#f4f8ff" opacity="{op * 0.9:.2f}"/>'
    L.add(out)


def _nubes(L, r, y0, y1, espejo_y=None, op=0.9, n=7):
    out = []
    for _ in range(n):
        x, y = r.uniform(-50, 1130), r.uniform(y0, y1)
        s = r.uniform(0.6, 1.3)
        blob = "".join(f'<ellipse cx="{x + dx * s:.0f}" cy="{y + dy * s:.0f}" rx="{rx * s:.0f}" ry="{ry * s:.0f}" fill="{c}"/>'
                       for dx, dy, rx, ry, c in ((0, 0, 120, 44, "#ffffff"), (-90, 14, 80, 32, "#f4f8fc"), (90, 12, 90, 34, "#f4f8fc"),
                                                 (-30, -26, 70, 36, "#ffffff"), (40, -20, 60, 30, "#ffffff"), (0, 30, 150, 20, "#d8e4f0")))
        out.append((x, y, blob))
        L.add(f'<g opacity="{op}">{blob}</g>')
        if espejo_y is not None:
            L.add(f'<g opacity="{op * 0.8:.2f}" transform="translate(0 {2 * espejo_y}) scale(1 -1)">{blob}</g>')
    return out


def bg_uyuni(L, sem=1501, modo="seco"):
    """El Salar de Uyuni. `seco`: llanura blanca de sal con polígonos hasta el horizonte, cielo azul y un volcán lejano.
    `espejo`: en lluvias, el agua quieta refleja el cielo y no se ve dónde acaba. `lago`: hace miles de años, un lago."""
    w, h = L.w, L.h
    r = random.Random(sem)
    cielo = L.lg((0, "#1a54a0"), (0.25, "#3f86cc"), (0.44, "#a8d2f0"), (0.47, "#dcecf8"))
    L.add(L.rect(cielo))
    L.add(L.brillo(860, 260, 80, 80, "#fffef4", 1.0, nucleo=0.6), L.luz(860, 260, 600, 500, "#fff6dc", 0.35))
    if modo == "espejo":
        L.add(L.rect(L.lg((0, "#dcecf8"), (0.04, "#b0d4f0"), (0.5, "#4a8ccc"), (1, "#1e5aa4")), y=HZ_U, h=h - HZ_U))
        _nubes(L, r, 300, 760, espejo_y=HZ_U, n=8)
        _montes_uyuni(L, HZ_U, "#8a90a8", 0.8)
        _montes_uyuni(L, HZ_U, "#8a90a8", 0.55, espejo=True)
        L.add(L.brillo(860, 2 * HZ_U - 260, 70, 70, "#fffef4", 0.8, nucleo=0.5))
        for _ in range(26):   # ondas finas del agua
            y = r.uniform(HZ_U + 30, h)
            x = r.uniform(0, w)
            ln = r.uniform(40, 200) * (y - HZ_U) / 600
            L.add(f'<path d="M{x:.0f} {y:.0f} l{ln:.0f} 0" stroke="#ffffff" stroke-width="{1 + (y - HZ_U) / 400:.1f}" opacity="0.35"/>')
        L.add(L.bruma(HZ_U, 40, "#eef6fc", 0.6))
    elif modo == "lago":
        _nubes(L, r, 300, 760, n=6)
        _montes_uyuni(L, HZ_U, "#7a7a9a", 0.85)
        L.add(L.rect(L.lg((0, "#6aa8d0"), (0.3, "#2a6a9a"), (1, "#0e2e4a")), y=HZ_U, h=h - HZ_U))
        for _ in range(60):
            y = HZ_U + (r.random() ** 1.5) * (h - HZ_U)
            x = r.uniform(-40, w)
            ln = 20 + (y - HZ_U) * 0.25
            L.add(f'<path d="M{x:.0f} {y:.0f} q{ln / 2:.0f} -{2 + (y - HZ_U) / 120:.0f} {ln:.0f} 0" stroke="#cfe8f8" stroke-width="{1 + (y - HZ_U) / 300:.1f}" fill="none" opacity="0.45"/>')
        L.add(L.brillo(860, 2 * HZ_U - 260, 60, 220, "#fff6dc", 0.4))
        L.add(L.bruma(HZ_U, 40, "#dcecf8", 0.5))
    else:
        _nubes(L, r, 300, 700, n=5)
        _montes_uyuni(L, HZ_U, "#8a8aa8", 0.85)
        L.add(L.rect(L.lg((0, "#e6eef4"), (0.2, "#f4f6f8"), (1, "#d6dce2")), y=HZ_U, h=h - HZ_U))
        # polígonos de sal en perspectiva (red hexagonal proyectada)
        lineas = ""
        sombras = ""
        S = 0.9
        for fila in range(-2, 90):
            for col in range(-45, 46):
                X = col * S * 1.5
                Zc = 2.0 + fila * S * 1.732 + (col % 2) * S * 0.866
                if Zc < 1.6:
                    continue
                hexa = []
                for k in range(6):
                    a = math.radians(60 * k)
                    Xp, Zp = X + S * math.cos(a), Zc + S * math.sin(a) * 1.0
                    if Zp < 1.2:
                        break
                    hexa.append((540 + Xp * 1000 / Zp, HZ_U + 1900 / Zp))
                    if Zp > 40:
                        break
                if len(hexa) < 6 or all(not (-50 < x < 1130) for x, _ in hexa):
                    continue
                lineas += "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in hexa) + " Z "
                sombras += f"M{hexa[0][0]:.0f} {hexa[0][1] + 2:.0f} L{hexa[1][0]:.0f} {hexa[1][1] + 2:.0f} "
        L.add(f'<path d="{lineas}" stroke="#9aa8b8" stroke-width="9" fill="none" opacity="0.55" stroke-linejoin="round" transform="translate(0 4)"/>',
              f'<path d="{lineas}" stroke="#ffffff" stroke-width="6" fill="none" opacity="1" stroke-linejoin="round"/>')
        L.add(L.bruma(HZ_U + 20, 60, "#ffffff", 0.7))
        L.add(L.polvo(400, 0, HZ_U + 40, w, h, "#ffffff", 3, 0.9, sem + 5))
    L.add(L.oscuridad(540, 960, 900, 1300, "#04102a", 0.4, 0.0, 0.08))
    return {}


def costra_hex(n="costra_hex"):
    """La costra de sal muy de cerca, desde arriba (1000×1000): polígonos de seis lados con los bordes levantados y cristales."""
    w = h = 1000
    z = Lz(n, w, h, **SOL)
    r = random.Random(61)
    z(f'<rect width="{w}" height="{h}" fill="{z.lin((0, 0), (0, h), [(0, "#f2f5f8"), (1, "#dfe5ea")])}"/>')
    s = 190
    for fila in range(-1, 8):
        for col in range(-1, 6):
            cx = col * s * 1.5 + r.uniform(-10, 10)
            cy = fila * s * 1.732 + (col % 2) * s * 0.866 + r.uniform(-10, 10)
            pts = [(cx + s * 0.98 * math.cos(math.radians(60 * k)) + r.uniform(-8, 8), cy + s * 0.98 * math.sin(math.radians(60 * k)) + r.uniform(-8, 8)) for k in range(6)]
            d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z"
            z(f'<path d="{d}" fill="{z.rad((cx - 40, cy - 40), s, [(0, "#ffffff"), (1, "#e4eaf0")])}" stroke="#b8c4d0" stroke-width="16" stroke-linejoin="round"/>',
              f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="7" stroke-linejoin="round" transform="translate(-3 -3)"/>')
    for _ in range(140):
        x, y, c = r.uniform(0, w), r.uniform(0, h), r.uniform(3, 9)
        z(f'<rect x="{x:.0f}" y="{y:.0f}" width="{c:.1f}" height="{c:.1f}" fill="#ffffff" transform="rotate({r.uniform(0, 90):.0f} {x:.0f} {y:.0f})" opacity="0.9"/>',
          f'<rect x="{x + 1:.0f}" y="{y + c * 0.6:.0f}" width="{c:.1f}" height="{c * 0.4:.1f}" fill="#b8c4d0" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_corte_salar(L, sem=1502):
    """El salar cortado: cielo y volcán arriba, la costra blanca de sal y, debajo, capas de sal y barro empapadas de
    salmuera (agua muy salada, donde está disuelto el litio)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    S = 760
    L.add(L.rect(L.lg((0, "#1a54a0"), (0.3, "#6aaee0"), (0.39, "#dcecf8"))))
    _montes_uyuni(L, 700, "#8a8aa8", 0.85)
    L.add(L.rect(L.lg((0, "#eef2f6"), (1, "#f8fafc")), y=700, h=60))
    # costra de sal
    L.add(f'<rect x="0" y="{S}" width="{w}" height="120" fill="{L.lg((0, "#ffffff"), (1, "#dfe6ee"))}"/>')
    for _ in range(200):
        x, y, c = r.uniform(0, w), r.uniform(S + 6, S + 112), r.uniform(4, 12)
        L.add(f'<rect x="{x:.0f}" y="{y:.0f}" width="{c:.0f}" height="{c:.0f}" fill="#ffffff" stroke="#c8d2dc" stroke-width="1.5" transform="rotate({r.uniform(0, 45):.0f} {x:.0f} {y:.0f})"/>')
    # capas de sal y barro con salmuera
    y = S + 120
    k = 0
    while y < h:
        alto = r.uniform(90, 170)
        col = ("#7aa8b8", "#5a8898") if k % 2 == 0 else ("#b8a890", "#8a7a64")
        L.add(f'<rect x="0" y="{y:.0f}" width="{w}" height="{alto:.0f}" fill="{L.lg((0, col[0]), (1, col[1]))}"/>',
              f'<path d="M0 {y:.0f} Q270 {y + r.uniform(-10, 10):.0f} 540 {y:.0f} T1080 {y:.0f}" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.4"/>')
        y += alto
        k += 1
    L.add(L.polvo(400, 0, S + 130, w, h, "#e8f8ff", 3, 0.5, sem + 2))
    L.add(f'<rect x="0" y="{S - 4}" width="{w}" height="8" fill="#ffffff"/>')
    L.add(L.oscuridad(540, 1100, 900, 1200, "#04101a", 0.55, 0.0, 0.15))
    return {}


def todoterreno(n="todoterreno"):
    """Todoterreno genérico de lado (1000×560) mirando a la derecha, blanco con baca y equipaje; sin letras ni marcas."""
    w, h = 1000, 560
    z = Lz(n, w, h, **SOL)
    cuerpo = "M70 400 L70 270 Q72 240 110 236 L250 232 L330 120 Q340 104 370 104 L760 104 Q790 104 800 130 L840 236 L930 250 Q962 256 964 290 L964 400 Z"
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 104), (0, 400), [(0, "#ffffff"), (0.45, "#e8e6e0"), (1, "#a8a6a0")])}" stroke="#7a7a78" stroke-width="3"/>')
    for x0, x1 in ((350, 540), (560, 770)):   # ventanas
        z(f'<path d="M{x0} 128 L{x1} 128 L{x1 + (40 if x1 > 700 else 0)} 228 L{x0 - (70 if x0 < 400 else 0)} 228 Z" fill="{z.lin((0, 128), (0, 228), [(0, "#2a3a4e"), (1, "#5a7a9a")])}"/>',
          f'<path d="M{x0 + 20} 140 L{x0 + 70} 140 L{x0 + 20} 210 Z" fill="#ffffff" opacity="0.25"/>')
    z('<path d="M80 300 L960 300" stroke="#8a8a88" stroke-width="3"/>',
      '<rect x="540" y="250" width="40" height="10" rx="4" fill="#6a6a6a"/><rect x="760" y="250" width="40" height="10" rx="4" fill="#6a6a6a"/>',
      '<rect x="930" y="270" width="34" height="30" rx="6" fill="#fff2b0"/><rect x="70" y="270" width="20" height="40" rx="4" fill="#c83a2a"/>',
      '<rect x="40" y="380" width="940" height="30" rx="10" fill="#3a3a3e"/>')
    # baca y equipaje
    z('<path d="M360 104 L360 84 M760 104 L760 84 M340 84 L780 84" stroke="#3a3a3e" stroke-width="8" fill="none"/>')
    for x, ww, c in ((380, 120, "#2a6a9a"), (510, 140, "#d8722a"), (660, 100, "#5a8a3a")):
        z(f'<rect x="{x}" y="34" width="{ww}" height="50" rx="10" fill="{c}"/><path d="M{x + 10} 46 L{x + ww - 10} 46" stroke="#ffffff" stroke-width="3" opacity="0.4"/>')
    for cx in (230, 800):   # ruedas
        z(f'<circle cx="{cx}" cy="410" r="92" fill="#1a1a1e"/>',
          f'<circle cx="{cx}" cy="410" r="56" fill="{z.rad((cx - 15, 395), 60, [(0, "#e0e2e6"), (1, "#7a7e86")])}"/>',
          f'<circle cx="{cx}" cy="410" r="16" fill="#4a4e56"/>',
          f'<path d="M{cx - 92} 410 A92 92 0 0 1 {cx + 92} 410" stroke="#f0f4f8" stroke-width="4" fill="none" opacity="0.5"/>',
          f'<path d="M{cx - 110} 330 Q{cx} 280 {cx + 110} 330" stroke="#5a5a5c" stroke-width="16" fill="none"/>')
    z.guardar(textura=True)
    return _a(n)


def nivel(n="nivel"):
    """Nivel de burbuja de obra (1000×220) sin burbuja: la burbuja va aparte (`burbuja`) para moverla."""
    z = Lz(n, 1000, 220, **SOL)
    z(f'<rect x="20" y="50" width="960" height="120" rx="14" fill="{z.lin((0, 50), (0, 170), [(0, "#f0f2f6"), (0.4, "#c0c6ce"), (1, "#6a707a")])}"/>',
      '<rect x="20" y="50" width="960" height="14" rx="7" fill="#ffffff" opacity="0.5"/>',
      f'<rect x="380" y="78" width="240" height="64" rx="30" fill="{z.lin((0, 78), (0, 142), [(0, "#e8ff8a"), (1, "#9ac81a")])}" stroke="#4a5a14" stroke-width="5"/>',
      '<path d="M470 76 L470 144 M530 76 L530 144" stroke="#2a3a0a" stroke-width="5"/>')
    z.guardar(textura=False)
    return _a(n)


def burbuja(n="burbuja"):
    z = Lz(n, 80, 50, **SOL)
    z('<ellipse cx="40" cy="25" rx="36" ry="20" fill="#fbffe8" opacity="0.9"/><ellipse cx="30" cy="18" rx="12" ry="6" fill="#ffffff"/>')
    z.guardar(textura=False)
    return _a(n)


def nube_lluvia(n="nube_lluvia_a", fot="a"):
    """Nube gris con lluvia (800×800). `a`/`b`: las gotas en dos posiciones (se alternan)."""
    z = Lz(n, 800, 800, **SOL)
    r = random.Random(71 if fot == "a" else 72)
    gotas = ""
    for _ in range(70):
        x, y = r.uniform(120, 700), r.uniform(330, 780)
        gotas += f"M{x:.0f} {y:.0f} l-10 40 "
    z(f'<path d="{gotas}" stroke="#bfe0ff" stroke-width="5" stroke-linecap="round" opacity="0.85"/>')
    for dx, dy, rx, ry, c in ((400, 250, 260, 110, "#8a96a8"), (260, 230, 150, 110, "#9aa6b8"), (540, 220, 170, 120, "#a8b4c4"),
                              (390, 160, 160, 120, "#c0cad6"), (400, 310, 280, 50, "#6a7688")):
        z(f'<ellipse cx="{dx}" cy="{dy}" rx="{rx}" ry="{ry}" fill="{c}"/>')
    z('<ellipse cx="360" cy="130" rx="90" ry="40" fill="#ffffff" opacity="0.35"/>')
    z.guardar(textura=True)
    return _a(n)


def bateria(n="bateria"):
    """Batería plana de teléfono (420×640), plateada, con las rayas de carga verdes; sin letras."""
    z = Lz(n, 420, 640, **SOL)
    z(f'<rect x="30" y="30" width="360" height="580" rx="30" fill="{z.lin((30, 0), (390, 0), [(0, "#f4f6f8"), (0.5, "#b8c0ca"), (1, "#6a7280")])}" stroke="#4a505a" stroke-width="6"/>',
      '<rect x="160" y="10" width="100" height="30" rx="8" fill="#4a505a"/>')
    for k in range(4):
        z(f'<rect x="80" y="{470 - k * 110}" width="260" height="80" rx="12" fill="#5dff8a" opacity="{0.95 - k * 0.12:.2f}"/>')
    z('<rect x="50" y="50" width="40" height="540" rx="20" fill="#ffffff" opacity="0.35"/>')
    z.guardar(textura=True)
    return _a(n)


def cristal_sal(n="cristal_sal"):
    """Cristales de sal cúbicos amontonados (600×560), blancos con brillos."""
    z = Lz(n, 600, 560, **SOL)
    r = random.Random(81)
    sombra_suelo(z, 300, 520, 260, 30, op=0.3)
    for k in range(9):
        s = r.uniform(110, 190)
        x, y = r.uniform(90, 400), r.uniform(200, 380)
        a = r.uniform(-20, 20)
        z(f'<g transform="rotate({a:.0f} {x + s / 2:.0f} {y + s / 2:.0f})">'
          f'<path d="M{x:.0f} {y:.0f} L{x + s:.0f} {y:.0f} L{x + s * 1.3:.0f} {y - s * 0.3:.0f} L{x + s * 0.3:.0f} {y - s * 0.3:.0f} Z" fill="#ffffff"/>'
          f'<path d="M{x + s:.0f} {y:.0f} L{x + s * 1.3:.0f} {y - s * 0.3:.0f} L{x + s * 1.3:.0f} {y + s * 0.7:.0f} L{x + s:.0f} {y + s:.0f} Z" fill="#b8c6d4"/>'
          f'<rect x="{x:.0f}" y="{y:.0f}" width="{s:.0f}" height="{s:.0f}" fill="{z.lin((x, y), (x + s, y + s), [(0, "#f8fbff"), (1, "#d4dee8")])}"/>'
          f'<path d="M{x + s * 0.15:.0f} {y + s * 0.15:.0f} L{x + s * 0.85:.0f} {y + s * 0.15:.0f} L{x + s * 0.85:.0f} {y + s * 0.85:.0f} L{x + s * 0.15:.0f} {y + s * 0.85:.0f} Z" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.8"/></g>')
    z.guardar(textura=True)
    return _a(n)


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # piezas de los bancos del 2026-12-09 y 2026-12-10 (cargadas por ruta)
    if not os.path.exists(os.path.join(dirsvg, "llama.svg")):
        E = _carga("ilus_1209e", "2026-12-09-banco-e")
        A10 = _carga("ilus_1210a", "2026-12-10-banco-a")
        I10 = _carga("ilus_1210i", "2026-12-10-banco-i")
        Fm = _carga("ilus_1209f", "2026-12-09-banco-f")
        ilus.OUT = dirsvg
        I10.lupa()
        A10.llama()
        for k, pose in ((0, 0), (2, 2)):
            E._de_pie_sombrero(f"biologo_{k}", BIOLOGO, pose, "neutra" if pose < 2 else "sonrisa_d", False, col=("#c8b48a", "#e8d8b0", "#8a7a5a"))
            E._de_pie_sombrero(f"cientifica_{k}", CIENTIFICA, pose, "neutra" if pose < 2 else "sorpresa", False, col=("#e8e0d0", "#ffffff", "#a8a090"))
            E._de_pie_sombrero(f"viajera_{k}", VIAJERA, pose, "sonrisa_d" if pose else "neutra", True, col=("#e0a92e", "#ffd060", "#8a6010"))
        L = IE.Lienzo("bg_andes_noche", 1080, 1920, 9900 + 3 * 13)
        Fm.bg_andes_noche(L)
        L.guardar(dirsvg, "bg_andes_noche")
    ilus.OUT = dirsvg
    # 01
    circulo_arriba(); circulo_lado(); agua_suelo(); nido_termitas()
    termita("termita_a", "a"); termita("termita_b", "b")
    mata_raiz("mata_raiz_verde"); mata_raiz("mata_raiz_seca", True); raiz("raiz_mordida"); raiz("raiz_sana", False); hada()
    # 02
    costra_hex(); todoterreno(); nivel(); burbuja(); nube_lluvia("nube_lluvia_a", "a"); nube_lluvia("nube_lluvia_b", "b"); bateria(); cristal_sal()
    fondos = ((bg_namib, {}, "bg_namib"), (bg_namib, {"noche": True}, "bg_namib_noche"), (bg_namib, {"ocaso": True}, "bg_namib_ocaso"), (bg_namib_arriba, {}, "bg_namib_arriba"),
              (bg_corte_namib, {}, "bg_corte_namib"), (bg_uyuni, {}, "bg_uyuni"), (bg_uyuni, {"modo": "espejo"}, "bg_uyuni_espejo"),
              (bg_uyuni, {"modo": "lago"}, "bg_uyuni_lago"), (bg_corte_salar, {}, "bg_corte_salar"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9970 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
