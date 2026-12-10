"""Ilustraciones del lote 2026-12-10-banco-b (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
dos piezas de los bancos del 2026-12-09 (`hoja` del banco-j y `estomago` del banco-m, cargadas por ruta) y añade solo
las piezas nuevas: 01 la Estación Espacial que cae · 02 el perezoso que baja una vez por semana · 03 el déjà vu.
Uso: python3 ilus_1210b.py DIR_SVG"""
import importlib.util, math, os, random, sys

sys.dont_write_bytecode = True   # no dejar __pycache__ en las carpetas de otros lotes
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, PIEL2, PIEL4, mix  # noqa: E402


def _carga(nombre, *ruta):
    s = importlib.util.spec_from_file_location(nombre, os.path.join(RAIZ, *ruta))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


T03 = _carga("ilus_1203t", "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py")
T25 = T03.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
SELVA = dict(luz=(-0.5, -0.85), rim="#e8ffd0")
NEON = dict(luz=(-0.6, -0.8), rim="#9ff8ff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _encima(src, dst, svg):
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


def _blob(cx, cy, r, rr, n=9, amp=0.3):
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        q = r * (1 + rr.uniform(-amp, amp))
        pts.append((cx + q * math.cos(a), cy + q * math.sin(a)))
    d = f"M{F((pts[0][0] + pts[-1][0]) / 2)} {F((pts[0][1] + pts[-1][1]) / 2)}"
    for k in range(n):
        a, b = pts[k], pts[(k + 1) % n]
        d += f" Q{F(a[0])} {F(a[1])} {F((a[0] + b[0]) / 2)} {F((a[1] + b[1]) / 2)}"
    return d + " Z"


# =========================================================================== 01 · la Estación Espacial que cae
def _panel_solar(z, x, y, w, h, sem):
    """Ala de paneles solares (ámbar con rejilla) centrada en x, desde y hacia abajo h (h negativa = hacia arriba)."""
    y0, y1 = (y, y + h) if h > 0 else (y + h, y)
    g = z.lin((x - w / 2, y0), (x + w / 2, y1), [(0, "#e8a446"), (0.45, "#b8742a"), (1, "#6a3c12")])
    z(f'<rect x="{F(x - w / 2)}" y="{F(y0)}" width="{F(w)}" height="{F(y1 - y0)}" fill="{g}" stroke="#3a2008" stroke-width="3"/>')
    for k in range(1, 12):
        yy = y0 + (y1 - y0) * k / 12
        z(f'<path d="M{F(x - w / 2)} {F(yy)} L{F(x + w / 2)} {F(yy)}" stroke="#4a2a0c" stroke-width="2" opacity="0.7"/>')
    z(f'<path d="M{F(x)} {F(y0)} L{F(x)} {F(y1)}" stroke="#d8d8d8" stroke-width="5"/>',
      f'<rect x="{F(x - w / 2)}" y="{F(y0)}" width="{F(w * 0.35)}" height="{F(y1 - y0)}" fill="#fff6d8" opacity="0.18"/>')


def _modulo(z, x0, y0, x1, y1, r, col="#e6e8ea"):
    """Módulo cilíndrico (visto de lado) de (x0,y0) a (x1,y1) con radio r."""
    a = math.atan2(y1 - y0, x1 - x0)
    nx, ny = -math.sin(a) * r, math.cos(a) * r
    pts = [(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)]
    g = z.lin((x0 - nx, y0 - ny), (x0 + nx, y0 + ny), [(0, "#ffffff"), (0.35, col), (0.8, "#8a9098"), (1, "#4a5058")])
    z(f'<path d="M{F(pts[0][0])} {F(pts[0][1])} L{F(pts[1][0])} {F(pts[1][1])} L{F(pts[2][0])} {F(pts[2][1])} L{F(pts[3][0])} {F(pts[3][1])} Z" fill="{g}"/>')
    L = math.hypot(x1 - x0, y1 - y0)
    for k in range(1, int(L // 40)):
        t = k * 40 / L
        cx, cy = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        z(f'<path d="M{F(cx + nx)} {F(cy + ny)} L{F(cx - nx)} {F(cy - ny)}" stroke="#7a8088" stroke-width="2" opacity="0.5"/>')
    for (cx, cy) in ((x0, y0), (x1, y1)):
        z(f'<ellipse cx="{F(cx)}" cy="{F(cy)}" rx="{F(r * 0.32)}" ry="{F(r)}" transform="rotate({F(math.degrees(a))} {F(cx)} {F(cy)})" fill="#c8ccd2" stroke="#6a7078" stroke-width="2"/>')


def estacion(n="estacion"):
    """La Estación Espacial vista desde arriba (1600×820): viga central, 8 alas de paneles ámbar, módulos blancos y radiadores.
    Genérica (no es una foto): sin banderas ni logotipos."""
    z = Lz(n, 1600, 820, **SOL)
    # viga
    z('<rect x="70" y="392" width="1460" height="36" fill="#9aa0a8"/><rect x="70" y="392" width="1460" height="10" fill="#e6e8ea"/>')
    for x in range(80, 1530, 36):
        z(f'<path d="M{x} 394 L{x + 36} 426 M{x + 36} 394 L{x} 426" stroke="#5a6068" stroke-width="2.5"/>')
    for x in (170, 400, 1200, 1430):
        _panel_solar(z, x, 380, 150, -350, x)
        _panel_solar(z, x, 440, 150, 350, x)
        z(f'<rect x="{x - 26}" y="380" width="52" height="60" fill="#5a6068"/>')
    # radiadores
    for x, s in ((640, -1), (960, 1)):
        z(f'<path d="M{x} 430 L{x + s * 60} 700 L{x + s * 140} 700 L{x + s * 80} 430 Z" fill="#f2f4f6" stroke="#9aa0a8" stroke-width="3"/>')
        for k in range(1, 6):
            yy = 430 + k * 45
            z(f'<path d="M{F(x + s * (k * 10))} {yy} L{F(x + s * (80 + k * 11))} {yy}" stroke="#b8bec6" stroke-width="2"/>')
    # módulos
    _modulo(z, 800, 120, 800, 380, 52)
    _modulo(z, 800, 440, 800, 760, 52)
    _modulo(z, 690, 230, 910, 230, 40)
    _modulo(z, 690, 610, 910, 610, 40)
    _modulo(z, 760, 700, 640, 800, 30)
    z('<circle cx="800" cy="410" r="62" fill="#d8dce2" stroke="#7a8088" stroke-width="3"/>',
      '<circle cx="800" cy="410" r="30" fill="#5a6a7a"/><circle cx="790" cy="400" r="10" fill="#cfe8ff" opacity="0.8"/>')
    # brazo robótico
    z('<path d="M860 300 L1000 220 L1060 280" stroke="#e8e8e8" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      '<path d="M860 300 L1000 220 L1060 280" stroke="#7a8088" stroke-width="3" fill="none"/>')
    z.guardar(textura=True)
    return _a(n)


def tierra_orbita(n="tierra_orbita"):
    """La Tierra entera (1200×1200, radio 520): océanos, continentes genéricos, nubes, atmósfera y lado de noche a la derecha."""
    z = Lz(n, 1200, 1200, **SOL)
    R, C = 520, 600
    cl = z.clip(f"M{C - R} {C} A{R} {R} 0 1 0 {C + R} {C} A{R} {R} 0 1 0 {C - R} {C} Z")
    z(f'<circle cx="{C}" cy="{C}" r="{R + 46}" fill="{z.rad((C, C), R + 46, [(0.88, "#6ab8ff", 0.55), (1, "#6ab8ff", 0)])}"/>',
      f'<circle cx="{C}" cy="{C}" r="{R}" fill="{z.rad((480, 460), R * 1.1, [(0, "#3a9ae0"), (0.6, "#1a5aa8"), (1, "#0a2a5a")])}"/>',
      f'<g clip-path="{cl}">')
    r = random.Random(12)
    for cx, cy, rr in ((380, 380, 170), (520, 700, 140), (820, 470, 190), (760, 860, 110), (300, 760, 90), (600, 230, 80)):
        z(f'<path d="{_blob(cx, cy, rr, r, 11, 0.35)}" fill="{z.rad((cx - 40, cy - 40), rr * 1.3, [(0, "#8ab858"), (0.6, "#4a8a3a"), (1, "#a8864a")])}"/>')
    for _ in range(26):
        x, y = r.uniform(120, 1080), r.uniform(120, 1080)
        z(f'<path d="M{F(x)} {F(y)} q{F(r.uniform(40, 90))} {F(r.uniform(-30, 30))} {F(r.uniform(90, 200))} 0" stroke="#ffffff" stroke-width="{F(r.uniform(8, 20))}" '
          f'fill="none" opacity="{r.uniform(0.5, 0.85):.2f}" stroke-linecap="round"/>')
    z(f'<circle cx="{C}" cy="{C}" r="{R}" fill="{z.lin((300, 0), (1120, 0), [(0, "#ffffff", 0.12), (0.55, "#000000", 0), (0.8, "#020818", 0.6), (1, "#020818", 0.92)])}"/></g>',
      f'<circle cx="{C}" cy="{C}" r="{R}" fill="none" stroke="#9ad8ff" stroke-width="8" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def canon(n="canon"):
    """Cañón antiguo de bronce sobre cureña de madera, apuntando a la derecha (820×460)."""
    z = Lz(n, 820, 460, **SOL)
    # cureña
    z(f'<path d="M120 300 L560 250 L600 320 L140 380 Z" fill="{z.lin((0, 250), (0, 380), [(0, "#8a5a32"), (1, "#4a2c14")])}"/>',
      '<path d="M140 304 L556 258" stroke="#c08a5a" stroke-width="5" opacity="0.6"/>')
    # cañón
    g = z.lin((0, 130), (0, 270), [(0, "#f2c070"), (0.35, "#c08a3a"), (0.8, "#6a4418"), (1, "#3a2408")])
    z(f'<path d="M150 250 Q130 200 170 170 L760 120 Q790 128 790 160 Q790 190 760 200 L180 290 Q150 285 150 250 Z" fill="{g}"/>',
      '<ellipse cx="780" cy="160" rx="18" ry="42" fill="#2a1a08"/><ellipse cx="784" cy="160" rx="10" ry="28" fill="#0a0604"/>',
      '<path d="M300 160 L310 272 M520 140 L528 236 M700 126 L704 206" stroke="#8a5a20" stroke-width="12" opacity="0.8"/>',
      '<path d="M180 180 L760 132" stroke="#ffe6a8" stroke-width="8" opacity="0.55" stroke-linecap="round"/>',
      '<circle cx="140" cy="240" r="26" fill="#a87a32"/>')
    for cx in (250, 470):
        z(f'<circle cx="{cx}" cy="350" r="92" fill="{z.rad((cx - 20, 330), 92, [(0, "#a8784a"), (0.8, "#5a3818"), (1, "#2a180a")])}"/>',
          f'<circle cx="{cx}" cy="350" r="76" fill="none" stroke="#3a2410" stroke-width="10"/>')
        for k in range(8):
            a = k * math.pi / 4
            z(f'<path d="M{cx} 350 L{F(cx + 74 * math.cos(a))} {F(350 + 74 * math.sin(a))}" stroke="#4a2c14" stroke-width="9"/>')
        z(f'<circle cx="{cx}" cy="350" r="16" fill="#2a1a0a"/>')
    z.guardar(textura=True)
    return _a(n)


def bala_canon(n="bala_canon"):
    z = Lz(n, 140, 140, **SOL)
    z(f'<circle cx="70" cy="70" r="62" fill="{z.rad((50, 48), 70, [(0, "#9aa0a8"), (0.5, "#3a3e44"), (1, "#0a0c0e")])}"/>',
      '<ellipse cx="50" cy="46" rx="16" ry="10" fill="#ffffff" opacity="0.55"/>')
    z.guardar(textura=False)
    return _a(n)


def montana(n="montana"):
    """Montaña enorme de roca y nieve con una cima casi plana (donde va el cañón), 1100×1000; la cima en (520, 90)."""
    z = Lz(n, 1100, 1000, **SOL)
    d = "M0 1000 L120 760 L230 640 L300 520 L380 360 L440 200 L490 100 L560 96 L620 190 L700 330 L780 450 L860 560 L960 700 L1100 1000 Z"
    z(f'<path d="{d}" fill="{z.lin((0, 0), (1100, 0), [(0, "#8a96a8"), (0.48, "#6a7488"), (0.52, "#3e4656"), (1, "#1e2430")])}"/>')
    cl = z.clip(d)
    r = random.Random(3)
    z(f'<g clip-path="{cl}">')
    for _ in range(40):
        x = r.uniform(100, 1000)
        y = r.uniform(300, 980)
        z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(-60, -20))} {F(r.uniform(60, 140))}" stroke="#2a303c" stroke-width="{F(r.uniform(3, 8))}" opacity="0.5"/>')
    z('<path d="M380 360 L440 200 L490 100 L560 96 L620 190 L700 330 L640 300 L600 360 L560 290 L520 340 L470 280 L430 360 Z" fill="#f4f8fc"/>',
      '<path d="M525 96 L560 96 L620 190 L700 330 L640 300 L600 360 L560 290 Z" fill="#b8c8dc"/>',
      f'<rect width="1100" height="1000" fill="{z.lin((0, 400), (0, 1000), [(0, "#000", 0), (1, "#0a0e18", 0.55)])}"/>',
      '</g>')
    z.guardar(textura=True)
    return _a(n)


def llama_motor(n="llama_motor"):
    """Llama de un motor que empuja (apunta hacia abajo; 240×560)."""
    z = Lz(n, 240, 560, **SOL)
    z('<g filter="url(#blur8)">',
      f'<path d="M40 20 Q120 0 200 20 Q180 300 120 540 Q60 300 40 20 Z" fill="{z.lin((0, 0), (0, 540), [(0, "#ffffff"), (0.2, "#ffe08a"), (0.6, "#ff8a2a", 0.8), (1, "#ff3a10", 0)])}"/>',
      '</g>',
      f'<path d="M80 20 Q120 10 160 20 Q150 160 120 300 Q90 160 80 20 Z" fill="{z.lin((0, 0), (0, 300), [(0, "#ffffff"), (1, "#9ad8ff", 0)])}"/>')
    z.guardar(textura=False)
    return _a(n)


def bg_interior_estacion(L, sem=1301):
    """Dentro de la Estación: túnel blanco en perspectiva, paneles, asideros, cables y una escotilla redonda al fondo."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#c8d0da"), (0.5, "#e6eaf0"), (1, "#9aa4b0"))))
    x0, y0, x1, y1 = 330, 700, 750, 1180   # el fondo del túnel
    for pts, col in (([(0, 0), (w, 0), (x1, y0), (x0, y0)], "#f2f4f8"), ([(0, h), (w, h), (x1, y1), (x0, y1)], "#aab4c0"),
                     ([(0, 0), (x0, y0), (x0, y1), (0, h)], "#d8dee6"), ([(w, 0), (x1, y0), (x1, y1), (w, h)], "#c4ccd6")):
        L.add(f'<path d="M{pts[0][0]} {pts[0][1]} L{pts[1][0]} {pts[1][1]} L{pts[2][0]} {pts[2][1]} L{pts[3][0]} {pts[3][1]} Z" fill="{col}"/>')
    for k in range(1, 6):   # aros del módulo
        t = k / 6
        xa, ya, xb, yb = x0 * t, y0 * t, w - (w - x1) * t, h - (h - y1) * t
        L.add(f'<rect x="{xa:.0f}" y="{ya:.0f}" width="{xb - xa:.0f}" height="{yb - ya:.0f}" fill="none" stroke="#8a96a4" stroke-width="{6 - k * 0.8:.1f}" opacity="0.7"/>')
    for _ in range(30):   # paneles, bolsas y cables
        t = r.uniform(0.1, 0.8)
        lado = r.choice((0, 1))
        x = (x0 * t) if lado == 0 else (w - (w - x1) * t)
        y = r.uniform(y0 * t + 40, h - (h - y1) * t - 40)
        c = r.choice(("#3a6ab8", "#e0a92e", "#c0392b", "#5a6068", "#2a8a7a", "#ffffff"))
        s = 1 - t * 0.8
        L.add(f'<rect x="{x - 30 * s + (lado * -40 * s):.0f}" y="{y:.0f}" width="{70 * s:.0f}" height="{50 * s:.0f}" rx="6" fill="{c}" opacity="0.85"/>')
    for k in range(6):
        xx = r.uniform(80, 1000)
        L.add(f'<path d="M{xx:.0f} 0 Q{xx + r.uniform(-80, 80):.0f} 300 {xx * 0.5 + 270:.0f} 690" stroke="#2a2e34" stroke-width="5" fill="none" opacity="0.55"/>')
    L.add(f'<ellipse cx="540" cy="940" rx="150" ry="170" fill="#7a8694"/><ellipse cx="540" cy="940" rx="118" ry="138" fill="{L.lg((0, "#1a2a4a"), (1, "#3a5a8a"))}"/>',
          '<ellipse cx="520" cy="910" rx="40" ry="50" fill="#9ad8ff" opacity="0.25"/>')
    for y in (360, 1520):
        L.add(f'<rect x="0" y="{y}" width="{w}" height="22" fill="#ffffff" opacity="0.9"/>')
    L.add(L.luz(540, 300, 700, 400, "#ffffff", 0.5))
    L.add(L.oscuridad(540, 960, 900, 1300, "#1a2230", 0.5, 0.0, 0.15))
    return {}


# =========================================================================== 02 · el perezoso
PELO = ("#8a7a62", "#b8a888", "#4a3e2e")


def _pelaje(z, d, cx, cy, rx, ry, sem, verde=False, n=260):
    """Cuerpo peludo: relleno con degradado, mechones y, si `verde`, el tinte de algas."""
    base, luz, sombra = PELO
    if verde:
        base, luz, sombra = mix(base, "#6a8a3a", 0.45), mix(luz, "#a8c070", 0.4), mix(sombra, "#2a3a18", 0.4)
    z(f'<path d="{d}" fill="{z.rad((cx - rx * 0.4, cy - ry * 0.4), max(rx, ry) * 1.4, [(0, luz), (0.55, base), (1, sombra)])}"/>')
    cl = z.clip(d)
    r = random.Random(sem)
    z(f'<g clip-path="{cl}">')
    for _ in range(n):
        x, y = r.uniform(cx - rx, cx + rx), r.uniform(cy - ry, cy + ry)
        L = r.uniform(18, 40)
        a = math.radians(r.uniform(70, 110))
        col = r.choice((luz, sombra, base, "#d8ccb0"))
        if verde and r.random() < 0.35:
            col = r.choice(("#7a9a3a", "#5a7a2a", "#9ab84a"))
        z(f'<path d="M{F(x)} {F(y)} q{F(r.uniform(-6, 6))} {F(L * 0.5)} {F(L * math.cos(a))} {F(L * math.sin(a))}" stroke="{col}" stroke-width="{F(r.uniform(2, 4))}" '
          f'fill="none" opacity="{r.uniform(0.35, 0.75):.2f}" stroke-linecap="round"/>')
    z('</g>')


def _garra(z, x, y, ang, s=1.0, col="#2a2018"):
    out = ""
    for k in (-1, 0, 1):
        a = math.radians(ang + k * 14)
        x1, y1 = x + 60 * s * math.cos(a), y + 60 * s * math.sin(a)
        xc, yc = x + 70 * s * math.cos(a - 0.5), y + 70 * s * math.sin(a - 0.5)
        out += f'<path d="M{F(x)} {F(y)} Q{F(xc)} {F(yc)} {F(x1)} {F(y1)}" stroke="{col}" stroke-width="{F(9 * s)}" fill="none" stroke-linecap="round"/>'
    z(out)


def _cara_perezoso(z, cx, cy, s=1.0, ojos="abiertos"):
    """Cara del perezoso de tres dedos: disco claro, antifaz oscuro, nariz y sonrisa."""
    z(f'<ellipse cx="{F(cx)}" cy="{F(cy)}" rx="{F(118 * s)}" ry="{F(104 * s)}" fill="{z.rad((cx - 30 * s, cy - 30 * s), 140 * s, [(0, "#b8a888"), (1, "#6a5c46")])}"/>',
      f'<ellipse cx="{F(cx)}" cy="{F(cy + 8 * s)}" rx="{F(92 * s)}" ry="{F(80 * s)}" fill="{z.rad((cx - 20 * s, cy - 10 * s), 100 * s, [(0, "#fbf2de"), (1, "#d8c8a6")])}"/>')
    for lado in (-1, 1):
        ex = cx + lado * 40 * s
        z(f'<path d="M{F(cx + lado * 12 * s)} {F(cy - 10 * s)} Q{F(ex + lado * 20 * s)} {F(cy - 26 * s)} {F(cx + lado * 84 * s)} {F(cy + 14 * s)} '
          f'Q{F(ex + lado * 26 * s)} {F(cy + 22 * s)} {F(cx + lado * 14 * s)} {F(cy + 6 * s)} Z" fill="#3a2a1a"/>')
        if ojos == "abiertos":
            z(f'<circle cx="{F(ex + lado * 6 * s)}" cy="{F(cy - 2 * s)}" r="{F(11 * s)}" fill="#0e0804"/>',
              f'<circle cx="{F(ex + lado * 6 * s - 3 * s)}" cy="{F(cy - 6 * s)}" r="{F(3.5 * s)}" fill="#ffffff"/>')
        else:
            z(f'<path d="M{F(ex - 8 * s)} {F(cy)} Q{F(ex + lado * 6 * s)} {F(cy + 8 * s)} {F(ex + 18 * s)} {F(cy)}" stroke="#0e0804" stroke-width="{F(4 * s)}" fill="none"/>')
    z(f'<ellipse cx="{F(cx)}" cy="{F(cy + 30 * s)}" rx="{F(20 * s)}" ry="{F(14 * s)}" fill="#2a1a10"/>',
      f'<ellipse cx="{F(cx - 5 * s)}" cy="{F(cy + 25 * s)}" rx="{F(6 * s)}" ry="{F(3.5 * s)}" fill="#ffffff" opacity="0.5"/>',
      f'<path d="M{F(cx - 34 * s)} {F(cy + 50 * s)} Q{F(cx)} {F(cy + 72 * s)} {F(cx + 34 * s)} {F(cy + 50 * s)}" stroke="#3a2416" stroke-width="{F(5 * s)}" fill="none" stroke-linecap="round"/>')


def perezoso_tronco(n, fase=0, verde=False):
    """Perezoso de tres dedos abrazado a un tronco vertical (visto de frente, cara hacia nosotros), 700×1000.
    El tronco NO va en la pieza: se pone detrás (`tronco`, centro en x = 350 del lienzo). fase 0/1: brazos alternos (trepa)."""
    z = Lz(n, 700, 1000, **SELVA)
    dy = (-40, 40) if fase == 0 else (40, -40)
    # brazos (detrás del cuerpo) hacia arriba
    for lado, d0 in ((-1, dy[0]), (1, dy[1])):
        hx, hy = 350 + lado * 150, 160 + d0
        d = f"M{350 + lado * 60} 420 Q{350 + lado * 170} 330 {hx} {hy} L{hx + lado * 40} {hy + 30} Q{350 + lado * 200} 360 {350 + lado * 120} 470 Z"
        _pelaje(z, d, 350 + lado * 130, 320, 90, 170, 7 + lado, verde, 70)
        _garra(z, hx + lado * 6, hy + 4, -90 - lado * 60, 1.0)
    # piernas hacia abajo
    for lado, d0 in ((-1, -dy[0] * 0.6), (1, -dy[1] * 0.6)):
        fx, fy = 350 + lado * 150, 880 + d0
        d = f"M{350 + lado * 40} 640 Q{350 + lado * 190} 700 {fx} {fy} L{fx + lado * 40} {fy - 30} Q{350 + lado * 200} 640 {350 + lado * 120} 600 Z"
        _pelaje(z, d, 350 + lado * 130, 740, 90, 160, 9 + lado, verde, 60)
        _garra(z, fx + lado * 10, fy, 90 + lado * 50, 0.9)
    # cuerpo
    cuerpo = "M350 250 Q500 270 520 440 Q540 640 440 760 Q350 820 260 760 Q160 640 180 440 Q200 270 350 250 Z"
    _pelaje(z, cuerpo, 350, 520, 180, 280, 3, verde, 300)
    z('<path d="M250 330 Q350 300 450 330" stroke="#5a4a36" stroke-width="5" fill="none" opacity="0.5"/>')
    # cabeza
    cab = "M350 110 Q480 110 490 240 Q490 350 350 360 Q210 350 210 240 Q220 110 350 110 Z"
    _pelaje(z, cab, 350, 235, 140, 125, 5, verde, 120)
    _cara_perezoso(z, 350, 250, 1.0)
    z.guardar(textura=True)
    return _a(n)


def perezoso_rama(n="perezoso_rama", verde=False):
    """Perezoso colgado bajo una rama horizontal con hojas, cara hacia nosotros (1200×760). La rama va en la pieza (y≈150)."""
    z = Lz(n, 1200, 760, **SELVA)
    # rama
    z(f'<path d="M0 140 Q300 120 600 150 Q900 175 1200 140 L1200 180 Q900 215 600 190 Q300 165 0 182 Z" fill="{z.lin((0, 130), (0, 200), [(0, "#a8845a"), (0.5, "#6a4a2a"), (1, "#3a2614")])}"/>',
      '<path d="M0 146 Q300 126 600 156" stroke="#d8b888" stroke-width="5" fill="none" opacity="0.5"/>')
    r = random.Random(8)
    for x in (80, 230, 960, 1110, 1010):
        for k in range(3):
            a = r.uniform(-60, 60)
            z(f'<g transform="translate({x + k * 30} {150 + r.uniform(-10, 10)}) rotate({a:.0f})">'
              f'<path d="M0 0 Q40 -30 100 -10 Q50 20 0 0 Z" fill="{r.choice(("#3a7a2a", "#4a8a32", "#2a6a24"))}"/>'
              '<path d="M0 0 L95 -10" stroke="#8ac060" stroke-width="2" opacity="0.6"/></g>')
    # patas hacia la rama
    for x, xa in ((360, 300), (460, 420), (740, 700), (840, 860)):
        d = f"M{x - 36} 450 Q{xa - 30} 300 {xa - 20} 170 L{xa + 30} 170 Q{xa + 40} 300 {x + 36} 450 Z"
        _pelaje(z, d, (x + xa) / 2, 300, 60, 150, x, verde, 50)
        _garra(z, xa - 10, 176, -100, 0.9)
    cuerpo = "M300 420 Q600 330 900 420 Q960 520 880 600 Q600 680 320 600 Q240 520 300 420 Z"
    _pelaje(z, cuerpo, 600, 500, 330, 150, 12, verde, 320)
    cab = "M150 400 Q160 290 270 290 Q380 300 380 410 Q370 520 260 520 Q150 510 150 400 Z"
    _pelaje(z, cab, 265, 405, 120, 120, 13, verde, 110)
    _cara_perezoso(z, 265, 415, 0.95)
    z.guardar(textura=True)
    return _a(n)


def tronco(n="tronco"):
    """Tronco de árbol de la selva, alto (440×1920), con corteza, musgo y una liana."""
    z = Lz(n, 440, 1920, **SELVA)
    d = "M100 0 L340 0 Q330 600 350 1200 Q360 1700 420 1920 L20 1920 Q80 1700 90 1200 Q110 600 100 0 Z"
    z(f'<path d="{d}" fill="{z.lin((60, 0), (380, 0), [(0, "#3a2a1c"), (0.3, "#8a6a4a"), (0.6, "#5a4230"), (1, "#1e140c")])}"/>')
    cl = z.clip(d)
    r = random.Random(21)
    z(f'<g clip-path="{cl}">')
    for _ in range(70):
        x, y = r.uniform(60, 380), r.uniform(0, 1920)
        z(f'<path d="M{F(x)} {F(y)} q{F(r.uniform(-8, 8))} {F(r.uniform(60, 160))} {F(r.uniform(-6, 6))} {F(r.uniform(140, 300))}" stroke="#1e140c" stroke-width="{F(r.uniform(2, 6))}" fill="none" opacity="0.55"/>')
    for _ in range(40):
        x, y = r.uniform(60, 260), r.uniform(0, 1920)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(12, 40))}" ry="{F(r.uniform(20, 60))}" fill="{r.choice(("#4a7a2a", "#5a8a32", "#3a6a24"))}" opacity="{r.uniform(0.4, 0.75):.2f}"/>')
    z('</g>',
      '<path d="M380 0 Q300 400 360 700 Q420 1000 330 1300 Q260 1600 320 1920" stroke="#3a5a22" stroke-width="12" fill="none"/>',
      '<path d="M380 0 Q300 400 360 700 Q420 1000 330 1300 Q260 1600 320 1920" stroke="#7aa040" stroke-width="3" fill="none" opacity="0.6"/>')
    for y in range(120, 1900, 170):
        z(f'<path d="M{F(340 + r.uniform(-20, 30))} {y} q30 -20 60 -4 q-30 14 -60 4 Z" fill="#4a8a32"/>')
    z.guardar(textura=True)
    return _a(n)


def rama_hojas(n="rama_hojas"):
    """Rama con hojas grandes y duras de la selva (900×520): lo que come el perezoso."""
    z = Lz(n, 900, 520, **SELVA)
    z(f'<path d="M0 300 Q300 260 600 280 Q760 290 900 250" stroke="{z.lin((0, 250), (0, 320), [(0, "#a8845a"), (1, "#4a2e18")])}" stroke-width="26" fill="none" stroke-linecap="round"/>')
    r = random.Random(30)
    for k in range(9):
        x = 60 + k * 95
        a = r.uniform(-150, -30) if k % 2 else r.uniform(30, 150)
        s = r.uniform(0.9, 1.3)
        g = z.lin((0, -40), (0, 40), [(0, "#7ab84a"), (0.5, "#3a7a2a"), (1, "#1e4a18")])
        z(f'<g transform="translate({x} {290 - k * 4}) rotate({a:.0f}) scale({s:.2f})">'
          f'<path d="M0 0 Q60 -60 190 -10 Q70 50 0 0 Z" fill="{g}"/>'
          '<path d="M0 0 Q90 -16 186 -10" stroke="#b8e080" stroke-width="3" fill="none" opacity="0.7"/>'
          '<path d="M60 -12 L80 -40 M110 -12 L130 -36 M60 -8 L84 14 M110 -10 L132 12" stroke="#b8e080" stroke-width="2" opacity="0.5"/></g>')
    z.guardar(textura=True)
    return _a(n)


def jaguar(n="jaguar"):
    """Jaguar acechando, de perfil hacia la izquierda (1300×620), pelaje dorado con rosetas."""
    z = Lz(n, 1300, 620, **SELVA)
    oro = z.lin((0, 120), (0, 520), [(0, "#f0c060"), (0.55, "#d89a3a"), (0.85, "#f4e2c0"), (1, "#e8d4b0")])
    # cola
    z('<path d="M1020 240 Q1180 220 1230 330 Q1260 420 1200 470" stroke="#d89a3a" stroke-width="34" fill="none" stroke-linecap="round"/>',
      '<path d="M1200 470 L1196 476" stroke="#1a120a" stroke-width="34" stroke-linecap="round"/>')
    # patas lejanas
    for x, a in ((330, 8), (900, -10)):
        z(f'<path d="M{x - 40} 380 Q{x - 30 + a} 480 {x - 40 + a} 560 L{x + 20 + a} 560 Q{x + 30} 470 {x + 40} 380 Z" fill="#b8822e"/>')
    cuerpo = "M260 250 Q300 170 480 180 Q760 170 960 200 Q1060 220 1060 320 Q1050 420 930 430 Q700 450 460 440 Q300 430 260 360 Z"
    z(f'<path d="{cuerpo}" fill="{oro}"/>')
    cl = z.clip(cuerpo)
    r = random.Random(14)
    z(f'<g clip-path="{cl}">')
    for _ in range(46):
        x, y = r.uniform(300, 1050), r.uniform(190, 420)
        rr = r.uniform(16, 26)
        z(f'<path d="{_blob(x, y, rr, r, 7, 0.25)}" fill="none" stroke="#1a120a" stroke-width="{F(r.uniform(5, 8))}" stroke-dasharray="{F(rr * 1.2)} {F(rr * 0.5)}"/>',
          f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr * 0.25)}" fill="#3a240e" opacity="0.8"/>')
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 170), (0, 450), [(0, "#ffffff", 0.2), (0.3, "#ffffff", 0), (1, "#2a1a08", 0.35)])}"/></g>')
    # patas cercanas
    for x, a in ((420, -14), (980, 12)):
        z(f'<path d="M{x - 50} 380 Q{x - 40 + a} 480 {x - 50 + a} 562 L{x + 24 + a} 562 Q{x + 40} 470 {x + 50} 380 Z" fill="{oro}"/>',
          f'<ellipse cx="{x - 14 + a}" cy="564" rx="46" ry="16" fill="#e8d4b0"/>')
    # cabeza
    z(f'<path d="M120 300 Q110 210 200 180 Q290 160 330 240 Q350 330 300 380 Q220 420 150 390 Q110 360 120 300 Z" fill="{oro}"/>',
      '<path d="M200 186 L220 130 L260 176 Z" fill="#c88a32"/><path d="M212 172 L224 144 L246 172 Z" fill="#3a240e"/>',
      '<path d="M114 320 Q100 340 120 360 Q150 372 180 360 Q160 330 114 320 Z" fill="#f4e2c0"/>',
      '<ellipse cx="116" cy="322" rx="16" ry="11" fill="#3a1a10"/>',
      '<path d="M120 360 Q150 380 190 366" stroke="#2a1408" stroke-width="4" fill="none"/>',
      '<ellipse cx="180" cy="262" rx="18" ry="12" fill="#e8c040"/><ellipse cx="182" cy="262" rx="5" ry="10" fill="#0a0604"/>',
      '<circle cx="176" cy="258" r="3" fill="#ffffff"/>',
      '<path d="M156 250 Q180 236 204 250" stroke="#1a120a" stroke-width="5" fill="none"/>')
    for k in range(4):
        z(f'<path d="M150 {340 + k * 6} L{60 - k * 4} {320 + k * 14}" stroke="#ffffff" stroke-width="2" opacity="0.7"/>')
    for x, y in ((250, 220), (280, 300), (230, 330), (300, 250)):
        z(f'<circle cx="{x}" cy="{y}" r="8" fill="#1a120a"/>')
    z.guardar(textura=True)
    return _a(n)


def polilla(n, abierta=True):
    """Polilla del perezoso vista desde arriba (360×300); abierta/cerrada = dos fotogramas del aleteo."""
    z = Lz(n, 360, 300, **SELVA)
    k = 1.0 if abierta else 0.55
    g = z.lin((0, 40), (0, 260), [(0, "#c8b494"), (0.5, "#8a7658"), (1, "#5a4a36")])
    for lado in (-1, 1):
        z(f'<path d="M180 120 Q{F(180 + lado * 170 * k)} {F(40)} {F(180 + lado * 160 * k)} {F(150)} Q{F(180 + lado * 90 * k)} 170 180 150 Z" fill="{g}"/>',
          f'<path d="M180 150 Q{F(180 + lado * 120 * k)} 170 {F(180 + lado * 100 * k)} 240 Q{F(180 + lado * 40 * k)} 230 180 170 Z" fill="#7a6648"/>',
          f'<circle cx="{F(180 + lado * 90 * k)}" cy="110" r="{F(14 * k)}" fill="#3a2a1a" opacity="0.6"/>',
          f'<path d="M180 125 Q{F(180 + lado * 100 * k)} 90 {F(180 + lado * 150 * k)} 140" stroke="#e8dcc0" stroke-width="3" fill="none" opacity="0.5"/>',
          f'<path d="M176 80 Q{F(180 + lado * 40)} 30 {F(180 + lado * 60)} 20" stroke="#5a4a36" stroke-width="3" fill="none"/>')
    z('<ellipse cx="180" cy="150" rx="18" ry="64" fill="#4a3a28"/><ellipse cx="180" cy="92" rx="16" ry="14" fill="#3a2a1a"/>',
      '<ellipse cx="176" cy="130" rx="6" ry="30" fill="#c8b494" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def huevos(n="huevos"):
    """Puesta de huevecillos claros sobre la hojarasca (300×180)."""
    z = Lz(n, 300, 180, **SELVA)
    z('<ellipse cx="150" cy="130" rx="140" ry="40" fill="#6a4a2a" opacity="0.6"/>')
    r = random.Random(4)
    for _ in range(26):
        x, y = r.gauss(150, 45), r.gauss(110, 18)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="9" ry="7" fill="{z.rad((x - 3, y - 3), 10, [(0, "#ffffff"), (1, "#d8cca8")])}"/>')
    z.guardar(textura=False)
    return _a(n)


def pelo_cerca(n, algas=True):
    """Pelo del perezoso muy de cerca (1000×1000): mechones con grietas donde crecen algas verdes."""
    z = Lz(n, 1000, 1000, **SELVA)
    z(f'<rect width="1000" height="1000" fill="{z.lin((0, 0), (0, 1000), [(0, "#3a2e22"), (1, "#1e1610")])}"/>')
    r = random.Random(40)
    for k in range(16):
        x = -40 + k * 70 + r.uniform(-10, 10)
        d = f"M{F(x)} -20 Q{F(x + 60)} 300 {F(x + 10)} 560 Q{F(x - 40)} 800 {F(x + 30)} 1020"
        z(f'<path d="{d}" stroke="#a8946e" stroke-width="44" fill="none"/>',
          f'<path d="{d}" stroke="#d8c8a0" stroke-width="10" fill="none" opacity="0.6" transform="translate(-10 0)"/>')
        for j in range(14):   # grietas transversales del pelo
            yy = 20 + j * 70 + r.uniform(-10, 10)
            xx = x + 30 * math.sin(yy / 160) + 8
            z(f'<path d="M{F(xx - 18)} {F(yy)} L{F(xx + 18)} {F(yy + 6)}" stroke="#5a4a32" stroke-width="5" opacity="0.8"/>')
            if algas and r.random() < 0.85:
                for _ in range(5):
                    rr = r.uniform(7, 13)
                    cx_, cy_ = xx + r.uniform(-22, 22), yy + r.uniform(-8, 12)
                    z(f'<circle cx="{F(cx_)}" cy="{F(cy_)}" r="{F(rr)}" fill="{r.choice(("#6ab83a", "#4a9a2a", "#8ad04a"))}"/>',
                      f'<circle cx="{F(cx_ - rr * 0.3)}" cy="{F(cy_ - rr * 0.3)}" r="{F(rr * 0.35)}" fill="#d8ff9a" opacity="0.7"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_selva(L, sem=1302, noche=False):
    """Selva tropical en capas: troncos lejanos azulados en la bruma, haces de luz, hojas grandes en primer plano y suelo de hojarasca (y≈1500)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    top = ("#0e2a1e", "#1a4a32", "#2a5a3a") if noche else ("#a8d8b0", "#5a9a6a", "#2a5a3a")
    L.add(L.rect(L.lg((0, top[0]), (0.5, top[1]), (1, top[2]))))
    for capa, (col, op, n_) in enumerate((("#8ab89a", 0.5, 9), ("#4a7a5a", 0.7, 7), ("#2a4a32", 0.9, 5))):
        if noche:
            col = mix(col, "#0a1a14", 0.6)
        for _ in range(n_):
            x = r.uniform(-50, w + 50)
            wd = 30 + capa * 30
            L.add(f'<rect x="{x:.0f}" y="0" width="{wd}" height="{h}" fill="{col}" opacity="{op}"/>')
        L.add(L.bruma(900 + capa * 200, 500, "#d8f0e0" if not noche else "#2a4a3a", 0.35))
    if not noche:
        for _ in range(5):
            x = r.uniform(100, 900)
            L.add(f'<path d="M{x:.0f} -20 L{x + 80:.0f} -20 L{x + 400:.0f} 1600 L{x + 200:.0f} 1600 Z" fill="{L.lg((0, "#fff8d0", 0.45), (1, "#fff8d0", 0))}"/>')
    # hojas del dosel arriba
    for _ in range(40):
        x, y = r.uniform(-60, w + 60), r.uniform(-60, 320)
        a = r.uniform(0, 360)
        c = r.choice(("#1e4a24", "#2a5a2a", "#123a1a")) if not noche else "#0a2014"
        L.add(f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})"><path d="M0 0 Q80 -70 220 -10 Q90 60 0 0 Z" fill="{c}"/></g>')
    # suelo
    L.add(f'<path d="M0 1480 Q300 1450 540 1490 Q800 1520 1080 1470 L1080 1920 L0 1920 Z" fill="{L.lg((0, "#5a4428" if not noche else "#2a2014"), (1, "#1e140a"))}"/>')
    for _ in range(160):
        x, y = r.uniform(0, w), r.uniform(1480, h)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(8, 22):.0f}" ry="{r.uniform(4, 9):.0f}" fill="{r.choice(("#8a5a2a", "#a8742e", "#6a4a22", "#4a6a2a"))}" opacity="0.8"/>')
    # hojas grandes en primer plano a los lados
    for lado in (-1, 1):
        for k in range(4):
            x = (0 if lado < 0 else w) + lado * r.uniform(-40, 40)
            y = 1200 + k * 160
            a = (-30 if lado < 0 else 210) + r.uniform(-25, 25)
            L.add(f'<g transform="translate({x:.0f} {y}) rotate({a:.0f})"><path d="M0 0 Q140 -110 360 -10 Q140 90 0 0 Z" fill="{"#0e2a12" if noche else "#1e4a1e"}"/>'
                  f'<path d="M0 0 Q180 -20 350 -10" stroke="{"#2a4a2a" if noche else "#5a8a3a"}" stroke-width="4" fill="none"/></g>')
    L.add(L.polvo(70, 0, 300, w, 1500, "#fff8d0" if not noche else "#c8ffd8", 2.4, 0.5, sem))
    L.add(L.oscuridad(540, 960, 900, 1300, "#020a06", 0.85 if noche else 0.55, 0.0, 0.2))
    return {}


def bg_dosel(L, sem=1304):
    """Arriba, en las copas: cielo claro entre hojas, una rama gruesa que cruza y racimos de hojas en primer plano."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#8ac8f0"), (0.45, "#cfeaf2"), (1, "#5a9a6a"))))
    L.add(L.brillo(780, 260, 420, 420, "#fff8d8", 0.9))
    for capa, col in enumerate(("#7ab07a", "#4a8a4a", "#2a6a32")):
        for _ in range(26 - capa * 6):
            x, y = r.uniform(-80, w + 80), r.choice((r.uniform(-60, 520), r.uniform(1350, h + 60)))
            a = r.uniform(0, 360)
            sc = 0.8 + capa * 0.5
            L.add(f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({sc:.2f})"><path d="M0 0 Q80 -70 220 -10 Q90 60 0 0 Z" fill="{col}"/>'
                  f'<path d="M0 0 Q110 -20 215 -10" stroke="#b8e080" stroke-width="3" fill="none" opacity="0.5"/></g>')
        L.add(L.bruma(900, 700, "#e8f6f0", 0.25))
    L.add(f'<path d="M-40 1420 Q300 1330 600 1380 Q850 1420 1120 1300 L1120 1390 Q850 1500 600 1460 Q300 1420 -40 1510 Z" fill="{L.lg((0, "#a8845a"), (1, "#3a2614"))}"/>')
    L.add(L.polvo(60, 0, 300, w, 1400, "#fff8d0", 2.4, 0.6, sem))
    L.add(L.oscuridad(540, 900, 900, 1300, "#0a1a0e", 0.45, 0.0, 0.12))
    return {}


def bg_suelo_selva(L, sem=1305):
    """Al pie del árbol: la base del tronco con raíces en el centro, hojarasca en primer plano y la selva brumosa detrás."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#6a9a78"), (0.5, "#3a6a4a"), (1, "#1e2a18"))))
    for _ in range(10):
        x = r.uniform(-50, w)
        L.add(f'<rect x="{x:.0f}" y="0" width="{r.uniform(30, 70):.0f}" height="1300" fill="#2a4a32" opacity="0.6"/>')
    L.add(L.bruma(1150, 500, "#cfe8d8", 0.4))
    L.add(f'<path d="M380 0 L700 0 Q690 900 720 1250 Q820 1400 980 1460 L100 1460 Q260 1400 360 1250 Q390 900 380 0 Z" fill="{L.lg((0, "#3a2a1c"), (0.4, "#8a6a4a"), (0.7, "#5a4230"), (1, "#1e140c"), x2=1, y2=0)}"/>')
    for k in range(5):
        x0 = 300 + k * 120
        L.add(f'<path d="M{x0} 1280 Q{x0 - 120 + k * 60} 1400 {x0 - 260 + k * 130} 1500" stroke="#4a3220" stroke-width="{30 - k * 3}" fill="none" stroke-linecap="round"/>')
    for _ in range(40):
        x, y = r.uniform(390, 700), r.uniform(0, 1250)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(10, 30):.0f}" ry="{r.uniform(18, 50):.0f}" fill="#4a7a2a" opacity="0.5"/>')
    L.add(f'<path d="M0 1420 Q540 1380 1080 1420 L1080 1920 L0 1920 Z" fill="{L.lg((0, "#6a4a28"), (1, "#1e140a"))}"/>')
    for _ in range(320):
        x, y = r.uniform(-20, w + 20), r.uniform(1420, h)
        a = r.uniform(0, 360)
        c = r.choice(("#a8742e", "#8a5a2a", "#c08a3a", "#6a4a22", "#5a7a2a", "#b8642a"))
        sc = 0.6 + (y - 1420) / 500
        L.add(f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({sc:.2f})"><path d="M0 0 Q30 -22 70 -4 Q30 16 0 0 Z" fill="{c}" opacity="0.9"/></g>')
    L.add(L.polvo(50, 0, 300, w, 1400, "#fff8d0", 2.2, 0.5, sem))
    L.add(L.oscuridad(540, 1100, 900, 1300, "#040806", 0.7, 0.0, 0.18))
    return {}


# =========================================================================== 03 · el déjà vu
ESTUD = _pj(nombre="estud", fem=True, peinado="melena", pelo="#2a1a10", top=mat("#2a8a7a", "#5fb3a6", "#155048"), prenda="polar", edad=22,
            piel=PIEL2, iris="#4a2e1a")


def gafas_rv(n="gafas_rv"):
    """Gafas de realidad virtual genéricas (520×300), de frente, con correa."""
    z = Lz(n, 520, 300, **NEON)
    z('<path d="M20 150 Q20 60 90 60 L430 60 Q500 60 500 150 Q500 240 430 240 L330 240 Q290 200 260 200 Q230 200 190 240 L90 240 Q20 240 20 150 Z" '
      f'fill="{z.lin((0, 60), (0, 240), [(0, "#4a4e58"), (0.5, "#24262e"), (1, "#0e0f14")])}"/>',
      '<path d="M60 90 Q260 70 460 90" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.35"/>',
      '<rect x="80" y="110" width="360" height="70" rx="30" fill="#0a0c12"/>',
      f'<rect x="80" y="110" width="360" height="70" rx="30" fill="{z.lin((80, 0), (440, 0), [(0, "#2ff3ff", 0.6), (1, "#ff3df2", 0.6)])}"/>',
      '<circle cx="470" cy="120" r="8" fill="#5dff8a"/>')
    z.guardar(textura=True)
    return _a(n)


def _sala(z, tipo):
    """Escena de la prueba: caja en perspectiva con el MISMO reparto (objeto central, dos laterales, alfombra) y objetos distintos."""
    pared = "#e8d8b8" if tipo == "patio" else "#3a2a4a"
    suelo = "#c8a878" if tipo == "patio" else "#6a2a2a"
    z(f'<path d="M100 120 L800 120 L800 480 L100 480 Z" fill="{pared}"/>',
      f'<path d="M100 480 L800 480 L900 800 L0 800 Z" fill="{suelo}"/>',
      '<path d="M0 0 L100 120 L100 480 L0 800 Z" fill="#000000" opacity="0.25"/><path d="M900 0 L800 120 L800 480 L900 800 Z" fill="#000000" opacity="0.35"/>')
    if tipo == "patio":
        z('<path d="M330 480 L330 270 Q450 160 570 270 L570 480 Z" fill="#8ab8e0"/><path d="M330 270 Q450 160 570 270" stroke="#b8a078" stroke-width="18" fill="none"/>')
        for k in range(6):
            z(f'<path d="M{100 + k * 140} 480 L{0 + k * 180} 800" stroke="#a88858" stroke-width="3" opacity="0.6"/>')
        z('<ellipse cx="450" cy="640" rx="230" ry="60" fill="#8a6a40" opacity="0.6"/>')   # mancha de sombra (= la alfombra)
        # maceta central con planta
        z('<path d="M400 600 L500 600 L485 680 L415 680 Z" fill="#b8562e"/>')
        for a in range(-60, 70, 20):
            z(f'<path d="M450 600 Q{450 + a} {520} {450 + a * 2.2} {440 + abs(a)}" stroke="#3a8a2a" stroke-width="12" fill="none" stroke-linecap="round"/>')
        # arbustos laterales
        for x in (190, 710):
            z(f'<ellipse cx="{x}" cy="640" rx="90" ry="70" fill="#2a6a24"/><ellipse cx="{x - 20}" cy="620" rx="50" ry="36" fill="#4a9a3a"/>')
    else:
        for x in (200, 700):
            z(f'<rect x="{x - 60}" y="200" width="120" height="160" fill="#c8a040"/><rect x="{x - 50}" y="210" width="100" height="140" fill="#5a7ab8"/>')
        z('<ellipse cx="450" cy="640" rx="230" ry="60" fill="#c0392b"/><ellipse cx="450" cy="640" rx="200" ry="48" fill="none" stroke="#e8b830" stroke-width="6"/>')
        # estatua abstracta central sobre pedestal
        z('<rect x="400" y="590" width="100" height="90" fill="#d8d4cc"/><rect x="392" y="580" width="116" height="16" fill="#f0ece4"/>',
          '<path d="M450 580 Q400 520 430 460 Q450 420 470 460 Q500 520 450 580 Z" fill="#e8e4dc"/><circle cx="450" cy="430" r="26" fill="#e8e4dc"/>')
        # bancos laterales
        for x in (190, 710):
            z(f'<rect x="{x - 90}" y="610" width="180" height="26" rx="6" fill="#6a4a2a"/><rect x="{x - 80}" y="636" width="16" height="44" fill="#3a2614"/>'
              f'<rect x="{x + 64}" y="636" width="16" height="44" fill="#3a2614"/>')
    z(f'<path d="M100 120 L800 120 L800 480 L100 480 Z M100 480 L0 800 M800 480 L900 800 M100 120 L0 0 M800 120 L900 0" stroke="#2ff3ff" stroke-width="5" fill="none" opacity="0.9"/>')


def sala(n, tipo):
    z = Lz(n, 900, 800, **NEON)
    _sala(z, tipo)
    z.guardar(textura=True)
    return _a(n)


def escaner(n="escaner"):
    """Escáner de resonancia (1300×700): anillo blanco y camilla con una persona tumbada (solo se le ven los pies con calcetines)."""
    z = Lz(n, 1300, 700, **FRIO)
    z(f'<rect x="80" y="420" width="900" height="60" rx="16" fill="{z.lin((0, 420), (0, 480), [(0, "#f4f6f8"), (1, "#9aa4b0")])}"/>',
      '<rect x="120" y="480" width="40" height="160" fill="#7a8490"/><rect x="900" y="480" width="40" height="160" fill="#7a8490"/>',
      '<path d="M160 400 Q500 360 900 400 L900 430 L160 430 Z" fill="#8ab8e0"/>',
      '<ellipse cx="150" cy="390" rx="26" ry="34" fill="#f0f0f0"/><ellipse cx="190" cy="386" rx="26" ry="34" fill="#e8e8e8"/>')
    z(f'<rect x="700" y="60" width="520" height="600" rx="80" fill="{z.lin((700, 0), (1220, 0), [(0, "#ffffff"), (0.5, "#e6eaee"), (1, "#a8b0ba")])}"/>',
      f'<ellipse cx="900" cy="380" rx="130" ry="200" fill="{z.rad((900, 380), 200, [(0, "#2a3a5a"), (1, "#0a1220")])}"/>',
      '<ellipse cx="900" cy="380" rx="150" ry="222" fill="none" stroke="#c8d0da" stroke-width="16"/>',
      '<path d="M720 120 L720 600" stroke="#ffffff" stroke-width="10" opacity="0.6"/>',
      '<rect x="1060" y="140" width="110" height="50" rx="10" fill="#1a2a3a"/><rect x="1070" y="150" width="90" height="30" rx="6" fill="#2ff3ff" opacity="0.7"/>')
    z(f'<rect x="760" y="420" width="220" height="60" fill="{z.lin((0, 420), (0, 480), [(0, "#f4f6f8"), (1, "#9aa4b0")])}"/>',
      '<path d="M760 400 L900 400 L900 430 L760 430 Z" fill="#8ab8e0"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_virtual(L, sem=1303):
    """Espacio virtual: fondo azul noche con estrellas y un suelo de rejilla neón en perspectiva (horizonte y≈1000)."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#05061a"), (0.5, "#140a3a"), (0.52, "#2a0a4a"), (1, "#05061a"))))
    L.add(L.polvo(160, 0, 0, w, 980, "#cfe8ff", 2.4, 0.7, sem))
    L.add(L.brillo(540, 1000, 700, 120, "#ff3df2", 0.45))
    for k in range(-12, 13):
        L.add(f'<path d="M540 1000 L{540 + k * 160} 1920" stroke="#2ff3ff" stroke-width="3" opacity="0.55"/>')
    y = 1000
    for k in range(1, 16):
        y = 1000 + (k ** 1.8) * 6
        if y > h:
            break
        L.add(f'<path d="M0 {y:.0f} L{w} {y:.0f}" stroke="#ff3df2" stroke-width="{1 + k * 0.25:.1f}" opacity="0.55"/>')
    L.add(f'<rect x="0" y="996" width="{w}" height="6" fill="#ffffff" opacity="0.7"/>')
    L.add(L.oscuridad(540, 900, 900, 1300, "#020212", 0.7, 0.0, 0.15))
    return {}


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    if not os.path.exists(os.path.join(dirsvg, "hoja.svg")):   # del banco-j (hoja verde) y del banco-m (estómago)
        J = _carga("ilus_1209j", "lotes", "2026-12-09-banco-j", "generadores", "ilus_1209j.py")
        ilus.OUT = dirsvg
        J.hoja("hoja", False)
        M = _carga("ilus_1209m", "lotes", "2026-12-09-banco-m", "generadores", "ilus_1209m.py")
        ilus.OUT = dirsvg
        M.estomago()
    _a("hoja"); _a("estomago")
    ilus.OUT = dirsvg
    # 01
    estacion(); tierra_orbita(); canon(); bala_canon(); montana(); llama_motor()
    # 02
    perezoso_tronco("perezoso_a", 0); perezoso_tronco("perezoso_b", 1)
    perezoso_tronco("perezoso_verde_a", 0, True); perezoso_tronco("perezoso_verde_b", 1, True)
    perezoso_rama("perezoso_rama"); perezoso_rama("perezoso_rama_verde", True)
    tronco(); rama_hojas(); jaguar(); polilla("polilla_a", True); polilla("polilla_b", False); huevos()
    pelo_cerca("pelo_algas", True); pelo_cerca("pelo_limpio", False)
    # 03
    for ex in ("neutra", "sorpresa", "concentrada"):
        _a(busto(f"estud_{ex}", ESTUD, ex, luz=NEON))
    T25.p_de_pie("estud_pie", ESTUD, 0, "neutra", 0, luz=NEON)
    _a("estud_pie")
    gafas_rv(); sala("sala_patio", "patio"); sala("sala_museo", "museo"); escaner()
    fondos = ((bg_interior_estacion, {}, "bg_interior_estacion"), (bg_selva, {}, "bg_selva"), (bg_selva, {"noche": True}, "bg_selva_noche"),
              (bg_dosel, {}, "bg_dosel"), (bg_suelo_selva, {}, "bg_suelo_selva"),
              (bg_virtual, {}, "bg_virtual"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9950 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
