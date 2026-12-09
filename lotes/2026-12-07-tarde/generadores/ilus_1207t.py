"""Ilustraciones del lote 2026-12-07-tarde (Agente 20:00 (Jorge)), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, que trae el del vídeo largo y los lotes 25-11..03-12) y añade solo
las piezas nuevas: 01 el Chimborazo · 02 el baile de las abejas · 03 el despertador humano (Revolución Industrial británica:
ropa de época y personas inventadas, sin parecido con fotos reales).
Uso: python3 ilus_1207t.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_personajes as IP  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, figura, busto, _pj, mat, F, sombra_suelo, pie_suelo, PIEL2, PIEL4, mix, suave  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T03 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T03)

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
NOCHE = dict(luz=(-0.4, -0.9), rim="#9fc4ff")
CALIDA = dict(luz=(0.6, -0.7), rim="#ffcf8a")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _encima(src, dst, svg):
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


# =========================================================================== 01 · el Chimborazo
def chimborazo(n="chimborazo", w=760, h=440, funde=False):
    """Volcán ancho y redondeado con un gran casquete de nieve (cumbre de varias jorobas), laderas de ceniza y páramo."""
    z = Lz(n, w, h, **SOL)
    b = h - 10
    r = random.Random(7)
    perfil = [(0, b), (120, b - 120), (230, b - 250), (310, b - 330), (360, b - 372), (400, b - 380), (440, b - 386), (480, b - 372),
              (520, b - 340), (600, b - 250), (690, b - 130), (w, b)]
    d = "M" + " L".join(f"{x} {y}" for x, y in perfil) + " Z"
    z(f'<path d="{d}" fill="{z.lin((0, 0), (w, 0), [(0, "#a08a70"), (0.45, "#7a6650"), (1, "#3e3228")])}"/>')
    # páramo dorado en la base
    z(f'<path d="M0 {b} L120 {b - 120} Q300 {b - 150} 690 {b - 130} L{w} {b} Z" fill="{z.lin((0, b - 140), (0, b), [(0, "#b8a058"), (1, "#7a6a3a")])}" opacity="0.9"/>')
    # casquete de nieve con lenguas que bajan
    nieve = [(232, b - 248)]
    for k in range(1, 12):
        x = 232 + k * (600 - 232) / 12
        y0 = max(yy for xx, yy in perfil if xx <= x + 1) if False else None
        lengua = 50 + r.uniform(0, 70) if k % 2 else 10
        yb = b - 248 + (abs(x - 420) / 190) ** 2 * 10 + lengua
        nieve.append((x, yb))
    nieve += [(600, b - 250), (520, b - 340), (480, b - 372), (440, b - 386), (400, b - 380), (360, b - 372), (310, b - 330)]
    dn = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in nieve) + " Z"
    z(f'<path d="{dn}" fill="{z.lin((230, 0), (600, 0), [(0, "#ffffff"), (0.55, "#eef4fb"), (1, "#a8bcd4")])}"/>')
    for k in range(6):
        x = 280 + k * 55
        z(f'<path d="M{x} {b - 300 + abs(x - 420) * 0.4} L{x + 10} {b - 200}" stroke="#9ab0c8" stroke-width="5" opacity="0.5"/>')
    z(f'<path d="M310 {b - 330} L360 {b - 372} L400 {b - 380} L440 {b - 386}" stroke="#ffffff" stroke-width="7" fill="none" opacity="0.9"/>')
    # arista y sombras
    z(f'<path d="M440 {b - 386} Q470 {b - 200} 520 {b}" stroke="#2a221c" stroke-width="5" fill="none" opacity="0.35"/>')
    for k in range(8):
        x = 140 + k * 70
        z(f'<path d="M{x} {b - 60 - r.uniform(0, 60)} L{x + r.uniform(-20, 20)} {b}" stroke="#2a221c" stroke-width="3" opacity="0.25"/>')
    if funde:   # la base se funde (para posarlo sobre el páramo del fondo sin borde recto)
        z.defs.append(f'<linearGradient id="chf{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0.72" stop-color="#fff"/><stop offset="0.98" stop-color="#000"/></linearGradient>'
                      f'<mask id="chm{n}" maskUnits="userSpaceOnUse" x="0" y="0" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="url(#chf{n})"/></mask>')
        z.b = [f'<g mask="url(#chm{n})">'] + z.b + ["</g>"]
    z.guardar()
    return _a(n)


def bg_andes(L, sem=1701):
    """Páramo de los Andes de Ecuador: cielo azul alto, el volcán nevado al fondo, paja dorada y rocas delante."""
    w, h = L.w, L.h
    r = random.Random(sem)
    ys = 1400
    yh = 1080
    L.add(L.rect(L.lg((0, "#1f5aa8"), (0.5, "#5a9ad8"), (0.85, "#bfe0f6"), (1, "#f4ecd8")), h=yh + 120))
    L.add(L.luz(w * 0.85, 300, 500, 400, "#fff6dc", 0.4))
    for k in range(4):
        L.add(f'<ellipse cx="{r.uniform(0, w):.0f}" cy="{r.uniform(300, 700):.0f}" rx="{r.uniform(140, 280):.0f}" ry="{r.uniform(20, 40):.0f}" fill="#ffffff" opacity="0.55" filter="url(#blur20)"/>')
    # cordillera lejana azulada
    for k in range(7):
        xp = -100 + k * 200 + r.uniform(-40, 40)
        L.add(IE._pico(L, xp, yh - r.uniform(90, 180), xp - 260, xp + 260, yh + 20, r, ("#c8d8ea", "#8aa4c4", "#6a86a8", "#b4c8de"), luz=-1, nieve_hasta=0.85, amp=10, rocas=4))
    L.add(L.bruma(yh - 40, 160, "#e8f2fb", 0.5))
    # lomas lejanas del páramo (el volcán es una pieza aparte)
    for k in range(4):
        xp = -150 + k * 400 + r.uniform(-60, 60)
        L.add(IE._pico(L, xp, yh - r.uniform(160, 260), xp - 380, xp + 380, yh + 60, r, ("#b8c4d0", "#7a8ca4", "#5a6a7a", "#a8b8cc"), luz=-1, nieve_hasta=0.9, amp=14, rocas=8))
    L.add(L.bruma(yh + 20, 140, "#eef4fb", 0.45))
    # páramo: colinas de paja dorada
    for k, (y0, c1, c2) in enumerate(((yh + 40, "#a89a68", "#8a7a48"), (yh + 160, "#b8a058", "#8a7438"), (ys - 60, "#c8a850", "#7a6228"))):
        pts = IE.linea_ruido(r, -40, y0, w + 40, y0 + r.uniform(-30, 30), 10, 30, 0.6)
        L.add(f'<path d="{IE.suave(pts, cerrado=False)} L{w + 40} {h + 40} L-40 {h + 40} Z" fill="{L.lg((0, c1), (1, c2))}"/>')
    # matas de paja (pajonal)
    for _ in range(90):
        x, y = r.uniform(-20, w + 20), r.uniform(ys - 40, h)
        s = 0.6 + (y - ys) / (h - ys) * 1.4
        for j in range(7):
            a = -60 + j * 20 + r.uniform(-8, 8)
            L.add(f'<path d="M{x:.0f} {y:.0f} q{math.sin(math.radians(a)) * 20 * s:.1f} {-30 * s:.1f} {math.sin(math.radians(a)) * 50 * s:.1f} {-60 * s:.1f}" stroke="{r.choice(["#e0c070", "#c8a050", "#a07a30", "#f0d890"])}" stroke-width="{2.2 * s:.1f}" fill="none" opacity="0.85"/>')
    for _ in range(9):
        x, y = r.uniform(0, w), r.uniform(ys, h - 100)
        s = 40 + (y - ys) * 0.15
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{s * 1.4:.0f}" ry="{s * 0.7:.0f}" fill="{L.lg((0, "#8a8478"), (1, "#3a342c"))}"/>'
              f'<ellipse cx="{x - s * 0.4:.0f}" cy="{y - s * 0.3:.0f}" rx="{s * 0.6:.0f}" ry="{s * 0.2:.0f}" fill="#d8d0c0" opacity="0.4"/>')
    return {}


def tierra_seccion(n="tierra_seccion"):
    """La Tierra cortada por la mitad, un poco aplastada (exagerado para que se vea): corteza, manto, núcleo; eje y ecuador."""
    w, h = 1000, 880
    z = Lz(n, w, h, **SOL)
    cx, cy, rx, ry = 500, 440, 470, 400
    capas = ((1.0, "#2a7ad0", "#0a2a6a"), (0.965, "#7a4a2a", "#4a2a14"), (0.93, "#e0602a", "#8a2a0a"), (0.55, "#ffa030", "#c85a10"), (0.26, "#fff0a0", "#ffb030"))
    for f, c1, c2 in capas:
        z(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx * f}" ry="{ry * f}" fill="{z.rad((cx - rx * f * 0.3, cy - ry * f * 0.3), rx * f * 1.2, [(0, c1), (1, c2)])}"/>')
    # continentes en el borde
    for a0, a1 in ((100, 140), (200, 235), (300, 330), (20, 50)):
        pts = []
        for a in range(a0, a1 + 1, 3):
            t = math.radians(a)
            pts.append((cx + rx * math.cos(t), cy + ry * math.sin(t)))
        for a in range(a1, a0 - 1, -3):
            t = math.radians(a)
            pts.append((cx + rx * 0.965 * math.cos(t), cy + ry * 0.965 * math.sin(t)))
        z('<path d="M' + " L".join(f"{F(x)} {F(y)}" for x, y in pts) + ' Z" fill="#4a9a4a"/>')
    z(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#bfe6ff" stroke-width="10" opacity="0.6"/>',
      f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{z.lin((0, 0), (w, h), [(0, "#ffffff", 0.18), (0.5, "#000000", 0), (1, "#000010", 0.4)])}"/>')
    z(f'<circle cx="{cx}" cy="{cy}" r="12" fill="#ffffff"/>')
    z.guardar(textura=False)
    return _a(n)


def banderin(n="banderin"):
    """Banderín de cumbre (triangular, sin símbolos) en un mástil."""
    z = Lz(n, 220, 320, **SOL)
    z('<rect x="20" y="20" width="10" height="290" rx="4" fill="#6a5a48"/>',
      f'<path d="M30 30 Q120 50 200 80 Q120 110 30 140 Z" fill="{z.lin((30, 0), (200, 0), [(0, "#ff5a3a"), (1, "#c8201a")])}"/>',
      '<path d="M30 40 Q110 58 180 80" stroke="#ffb0a0" stroke-width="5" fill="none" opacity="0.6"/>')
    z.guardar()
    return _a(n)


MONTANERO = _pj(nombre="mont", fem=True, peinado="coleta", pelo="#2a1a10", top=mat("#e0602a", "#ff9a5a", "#8a2a0a"), prenda="parka",
                pant=mat("#2e3440", "#525b6b", "#191d25"), calzado="bota", bota=mat("#5a3a24", "#8a5a3a", "#2a1a10"), edad=34, piel=PIEL2,
                gorro="#2a5a9a")


def montanero(n="montanero"):
    """Montañera de frente en la cumbre, señalando el cielo con el brazo en alto (parka naranja y gorro de lana)."""
    pj = dict(MONTANERO)
    return T03.T02.T25.p_de_pie(n, pj, 3, "sorpresa", 0, luz=SOL)


# =========================================================================== 02 · las abejas
ABEJA_ORO, ABEJA_OSC = "#f0b02a", "#2a1a0a"


def _abeja_cuerpo(z, cx, cy, s, meneo=0.0, alas=0.0):
    """Abeja vista desde arriba con la cabeza hacia arriba. meneo: desplazamiento lateral del abdomen; alas: ángulo extra."""
    # patas
    for lado in (-1, 1):
        for k, (dy, a) in enumerate(((-10, 30), (15, 0), (40, -30))):
            x0, y0 = cx + lado * 22 * s, cy + dy * s
            z(f'<path d="M{F(x0)} {F(y0)} l{F(lado * 40 * s)} {F(-a * 0.6 * s)} l{F(lado * 18 * s)} {F(28 * s)}" stroke="#2a1a0a" stroke-width="{F(6 * s)}" fill="none" stroke-linecap="round"/>')
    # abdomen (rayas)
    ax, ay = cx + meneo * s, cy + 95 * s
    cl = z.clip(f"M{F(ax - 52 * s)} {F(ay)} A{F(52 * s)} {F(80 * s)} 0 1 0 {F(ax + 52 * s)} {F(ay)} A{F(52 * s)} {F(80 * s)} 0 1 0 {F(ax - 52 * s)} {F(ay)} Z")
    z(f'<ellipse cx="{F(ax)}" cy="{F(ay)}" rx="{F(52 * s)}" ry="{F(80 * s)}" fill="{z.rad((ax - 20 * s, ay - 30 * s), 100 * s, [(0, "#ffd860"), (0.6, ABEJA_ORO), (1, "#8a5a10")])}"/>', f'<g clip-path="{cl}">')
    for k in range(4):
        yy = ay - 30 * s + k * 34 * s
        z(f'<path d="M{F(ax - 60 * s)} {F(yy)} Q{F(ax)} {F(yy + 12 * s)} {F(ax + 60 * s)} {F(yy)} L{F(ax + 60 * s)} {F(yy + 16 * s)} Q{F(ax)} {F(yy + 28 * s)} {F(ax - 60 * s)} {F(yy + 16 * s)} Z" fill="{ABEJA_OSC}" opacity="0.92"/>')
    z(f'<ellipse cx="{F(ax - 18 * s)}" cy="{F(ay - 30 * s)}" rx="{F(12 * s)}" ry="{F(40 * s)}" fill="#ffffff" opacity="0.25"/></g>')
    # tórax peludo
    z(f'<ellipse cx="{F(cx)}" cy="{F(cy)}" rx="{F(44 * s)}" ry="{F(42 * s)}" fill="{z.rad((cx - 15 * s, cy - 15 * s), 60 * s, [(0, "#d89a40"), (0.7, "#8a5a20"), (1, "#4a2a0a")])}"/>')
    r = random.Random(3)
    for _ in range(40):
        a = r.uniform(0, 6.28)
        rr = r.uniform(20, 46) * s
        x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        z(f'<path d="M{F(x)} {F(y)} l{F(math.cos(a) * 9 * s)} {F(math.sin(a) * 9 * s)}" stroke="{r.choice(["#f0c070", "#c88a30", "#ffe0a0"])}" stroke-width="{F(2.4 * s)}" opacity="0.85"/>')
    # cabeza, ojos y antenas
    hx, hy = cx, cy - 58 * s
    z(f'<path d="M{F(hx - 8 * s)} {F(hy - 20 * s)} Q{F(hx - 30 * s)} {F(hy - 60 * s)} {F(hx - 46 * s)} {F(hy - 70 * s)} M{F(hx + 8 * s)} {F(hy - 20 * s)} Q{F(hx + 30 * s)} {F(hy - 60 * s)} {F(hx + 46 * s)} {F(hy - 70 * s)}" stroke="#2a1a0a" stroke-width="{F(5 * s)}" fill="none" stroke-linecap="round"/>',
      f'<ellipse cx="{F(hx)}" cy="{F(hy)}" rx="{F(32 * s)}" ry="{F(26 * s)}" fill="{z.rad((hx - 8 * s, hy - 8 * s), 36 * s, [(0, "#5a3a1a"), (1, "#1a0e04")])}"/>')
    for lado in (-1, 1):
        z(f'<ellipse cx="{F(hx + lado * 24 * s)}" cy="{F(hy)}" rx="{F(12 * s)}" ry="{F(20 * s)}" fill="#120a04"/>',
          f'<ellipse cx="{F(hx + lado * 22 * s)}" cy="{F(hy - 8 * s)}" rx="{F(4 * s)}" ry="{F(6 * s)}" fill="#ffffff" opacity="0.7"/>')
    # alas translúcidas
    for lado in (-1, 1):
        a = (28 + alas) * lado
        wx, wy = cx + lado * 30 * s, cy - 6 * s
        z(f'<g transform="rotate({F(a)} {F(wx)} {F(wy)})"><ellipse cx="{F(wx + lado * 10 * s)}" cy="{F(wy + 70 * s)}" rx="{F(32 * s)}" ry="{F(78 * s)}" fill="#e8f6ff" opacity="0.45" stroke="#ffffff" stroke-width="{F(2.5 * s)}"/>'
          f'<path d="M{F(wx)} {F(wy)} L{F(wx + lado * 12 * s)} {F(wy + 130 * s)} M{F(wx + lado * 4 * s)} {F(wy + 50 * s)} L{F(wx + lado * 30 * s)} {F(wy + 90 * s)}" stroke="#ffffff" stroke-width="{F(1.6 * s)}" opacity="0.6"/></g>')


def abeja(n, meneo=0.0, alas=0.0):
    w, h = 420, 560
    z = Lz(n, w, h, **SALA)
    _abeja_cuerpo(z, 210, 210, 1.55 if False else 1.45, meneo, alas)
    z.guardar(textura=False)
    return _a(n)


def abeja_vuela(n, arriba=True):
    """Abeja de lado volando hacia la derecha, alas arriba o abajo."""
    w, h = 560, 420
    z = Lz(n, w, h, **SOL)
    cx, cy = 300, 250
    # alas de atrás
    aw = -40 if arriba else 30
    z(f'<ellipse cx="{cx - 10}" cy="{cy - 90 - aw * 0.5}" rx="60" ry="110" fill="#e8f6ff" opacity="0.4" stroke="#ffffff" stroke-width="3" transform="rotate({-30 + aw} {cx} {cy - 30})"/>')
    # patas
    for k in range(3):
        z(f'<path d="M{cx - 20 + k * 30} {cy + 30} l{-10 + k * 6} 40 l-14 22" stroke="#2a1a0a" stroke-width="6" fill="none" stroke-linecap="round"/>')
    # abdomen
    ax, ay = cx - 120, cy + 20
    cl = z.clip(f"M{ax - 110} {ay} A110 70 0 1 0 {ax + 110} {ay} A110 70 0 1 0 {ax - 110} {ay} Z")
    z(f'<ellipse cx="{ax}" cy="{ay}" rx="110" ry="70" transform="rotate(-12 {ax} {ay})" fill="{z.rad((ax + 20, ay - 30), 140, [(0, "#ffd860"), (0.6, ABEJA_ORO), (1, "#8a5a10")])}"/>', f'<g clip-path="{cl}">')
    for k in range(4):
        xx = ax + 60 - k * 42
        z(f'<path d="M{xx} {ay - 90} Q{xx - 14} {ay} {xx} {ay + 90} L{xx - 18} {ay + 90} Q{xx - 32} {ay} {xx - 18} {ay - 90} Z" fill="{ABEJA_OSC}" opacity="0.92"/>')
    z(f'<ellipse cx="{ax}" cy="{ay - 40}" rx="70" ry="14" fill="#ffffff" opacity="0.3"/></g>',
      f'<path d="M{ax - 110} {ay + 10} l-24 6 l22 6 Z" fill="#2a1a0a"/>')
    # tórax
    z(f'<ellipse cx="{cx}" cy="{cy}" rx="62" ry="58" fill="{z.rad((cx - 15, cy - 20), 80, [(0, "#d89a40"), (0.7, "#8a5a20"), (1, "#4a2a0a")])}"/>')
    r = random.Random(5)
    for _ in range(36):
        a = r.uniform(0, 6.28)
        x, y = cx + math.cos(a) * r.uniform(30, 62), cy + math.sin(a) * r.uniform(30, 58)
        z(f'<path d="M{F(x)} {F(y)} l{F(math.cos(a) * 11)} {F(math.sin(a) * 11)}" stroke="{r.choice(["#f0c070", "#c88a30", "#ffe0a0"])}" stroke-width="3" opacity="0.85"/>')
    # cabeza
    hx, hy = cx + 80, cy + 10
    z(f'<path d="M{hx + 10} {hy - 30} Q{hx + 40} {hy - 90} {hx + 80} {hy - 100}" stroke="#2a1a0a" stroke-width="6" fill="none" stroke-linecap="round"/>',
      f'<ellipse cx="{hx}" cy="{hy}" rx="42" ry="46" fill="{z.rad((hx - 10, hy - 14), 50, [(0, "#5a3a1a"), (1, "#1a0e04")])}"/>',
      f'<ellipse cx="{hx + 8}" cy="{hy - 8}" rx="20" ry="30" fill="#120a04"/><ellipse cx="{hx + 4}" cy="{hy - 20}" rx="6" ry="9" fill="#ffffff" opacity="0.7"/>')
    # ala de delante
    z(f'<ellipse cx="{cx - 10}" cy="{cy - 100 - aw * 0.5}" rx="64" ry="120" fill="#f0faff" opacity="0.5" stroke="#ffffff" stroke-width="3" transform="rotate({-20 + aw} {cx} {cy - 30})"/>',
      f'<path d="M{cx} {cy - 30} L{cx - 20} {cy - 210 - aw}" stroke="#ffffff" stroke-width="2" opacity="0.6" transform="rotate({-20 + aw} {cx} {cy - 30})"/>')
    z.guardar(textura=False)
    return _a(n)


def bg_panal(L, sem=1702):
    """Panal vertical a pantalla completa: celdas hexagonales de cera, miel que brilla, celdas operculadas y luz cálida."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#3a1e06"), (1, "#1a0c02"))))
    R = 62
    dx, dy = R * math.sqrt(3), R * 1.5
    for j in range(-1, int(h / dy) + 2):
        for i in range(-1, int(w / dx) + 2):
            x = i * dx + (dx / 2 if j % 2 else 0)
            y = j * dy
            pts = " ".join(f"{x + (R - 5) * math.cos(math.radians(a)):.1f},{y + (R - 5) * math.sin(math.radians(a)):.1f}" for a in range(30, 390, 60))
            inner = " ".join(f"{x + (R - 14) * math.cos(math.radians(a)):.1f},{y + (R - 14) * math.sin(math.radians(a)):.1f}" for a in range(30, 390, 60))
            tipo = r.random()
            L.add(f'<polygon points="{pts}" fill="#b0741e"/>')
            if tipo < 0.3:   # operculada (tapa de cera clara)
                L.add(f'<polygon points="{inner}" fill="#c89a48"/><ellipse cx="{x - 10:.0f}" cy="{y - 12:.0f}" rx="18" ry="10" fill="#f0d8a0" opacity="0.45"/>')
            elif tipo < 0.75:  # con miel
                L.add(f'<polygon points="{inner}" fill="#7a4006"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{R - 22}" fill="#c87810" opacity="0.55"/>'
                      f'<ellipse cx="{x - 12:.0f}" cy="{y - 14:.0f}" rx="12" ry="7" fill="#fff2b0" opacity="0.8"/>')
            else:   # vacía (honda y oscura)
                L.add(f'<polygon points="{inner}" fill="#5a3008"/><circle cx="{x + 6:.0f}" cy="{y + 6:.0f}" r="{R - 26}" fill="#2a1404" opacity="0.8"/>')
    L.add(f'<rect width="{w}" height="{h}" fill="#1a0a00" opacity="0.3"/>')
    L.add(L.luz(w * 0.35, h * 0.4, 700, 800, "#ffc870", 0.22))
    L.add(f'<rect width="{w}" height="{h}" fill="{L.rgu(w / 2, h / 2, w * 0.9, h * 0.7, (0.45, "#000000", 0), (1, "#1a0800", 0.8))}"/>')
    return {}


def bg_prado(L, sem=1703):
    """Prado en flor de día, colinas y árboles lejanos con bruma; flores amarillas, blancas y moradas delante."""
    w, h = L.w, L.h
    r = random.Random(sem)
    ys = 1400
    L.add(L.rect(L.lg((0, "#3a8ae0"), (0.6, "#8ac4f0"), (1, "#e6f4fa")), h=1100))
    for k in range(4):
        L.add(f'<ellipse cx="{r.uniform(0, w):.0f}" cy="{r.uniform(250, 650):.0f}" rx="{r.uniform(120, 240):.0f}" ry="{r.uniform(30, 50):.0f}" fill="#ffffff" opacity="0.75" filter="url(#blur20)"/>')
    for k, (y0, c1, c2) in enumerate(((900, "#8ab88a", "#6a9a6a"), (1020, "#6aa84a", "#4a8a3a"), (1180, "#5aa040", "#3a7a2a"))):
        pts = IE.linea_ruido(r, -40, y0, w + 40, y0 + r.uniform(-40, 40), 8, 50, 0.4)
        L.add(f'<path d="{IE.suave(pts, cerrado=False)} L{w + 40} {h + 40} L-40 {h + 40} Z" fill="{L.lg((0, c1), (1, c2))}"/>')
        if k == 0:
            L.add(L.bruma(y0, 120, "#e6f4fa", 0.5))
        if k < 2:
            for _ in range(6):
                x = r.uniform(0, w)
                yy = y0 + r.uniform(0, 40)
                s = 30 if k == 0 else 50
                L.add(f'<rect x="{x - 4:.0f}" y="{yy - s * 0.4:.0f}" width="8" height="{s * 0.8:.0f}" fill="#4a3a2a"/>'
                      f'<ellipse cx="{x:.0f}" cy="{yy - s:.0f}" rx="{s * 0.8:.0f}" ry="{s:.0f}" fill="{"#5a8a5a" if k == 0 else "#3a7a3a"}"/>')
    L.add(L.rect(L.lg((0, "#5aa040"), (1, "#2a6a1a")), y=ys - 100, h=h - ys + 100))
    for _ in range(700):
        x, y = r.uniform(0, w), r.uniform(ys - 100, h)
        s = 0.5 + (y - ys + 100) / (h - ys + 100) * 1.6
        L.add(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(-6, 6) * s:.1f} {-22 * s:.1f}" stroke="{r.choice(["#7ac050", "#4a8a2a", "#9ad060"])}" stroke-width="{2 * s:.1f}"/>')
    for _ in range(170):
        x, y = r.uniform(0, w), r.uniform(1150, h)
        s = 0.4 + max(0, (y - 1150)) / (h - 1150) * 1.8
        c = r.choice(["#ffd23f", "#ffd23f", "#ffffff", "#c88aff", "#ff8ab0"])
        for k in range(5):
            a = k * 72
            L.add(f'<circle cx="{x + math.cos(math.radians(a)) * 6 * s:.1f}" cy="{y + math.sin(math.radians(a)) * 6 * s:.1f}" r="{5 * s:.1f}" fill="{c}"/>')
        L.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{3.5 * s:.1f}" fill="#c87a10"/>')
    return {}


def colmena(n="colmena"):
    """Colmena de cajas de madera (dos alzas y tejado), piquera con abejitas, sobre un soporte."""
    w, h = 620, 860
    z = Lz(n, w, h, **SOL)
    sombra_suelo(z, 310, 840, 260)
    z('<rect x="120" y="740" width="30" height="100" fill="#5a3a20"/><rect x="470" y="740" width="30" height="100" fill="#3a2410"/>')
    madera = z.lin((80, 0), (540, 0), [(0, "#e8c890"), (0.5, "#c8985a"), (1, "#8a5a2a")])
    for k, (y0, hh) in enumerate(((460, 280), (210, 250))):
        z(f'<rect x="80" y="{y0}" width="460" height="{hh}" fill="{madera}"/>')
        for j in range(5):
            z(f'<path d="M80 {y0 + 20 + j * hh / 5:.0f} L540 {y0 + 26 + j * hh / 5:.0f}" stroke="#8a5a2a" stroke-width="3" opacity="0.35"/>')
        z(f'<rect x="80" y="{y0}" width="460" height="10" fill="#fff0c8" opacity="0.5"/>',
          f'<rect x="250" y="{y0 + hh * 0.35:.0f}" width="120" height="26" rx="10" fill="#6a4a2a" opacity="0.7"/>')
    z(f'<path d="M50 215 L310 120 L570 215 Z" fill="{z.lin((0, 120), (0, 215), [(0, "#a8b0b8"), (1, "#5a6068")])}"/>',
      '<path d="M50 215 L310 120" stroke="#e8f0f8" stroke-width="6" opacity="0.6"/>')
    z('<rect x="200" y="700" width="220" height="24" rx="6" fill="#1a0e04"/>')
    for x in (230, 290, 360):
        z(f'<ellipse cx="{x}" cy="708" rx="9" ry="6" fill="#f0b02a"/><path d="M{x - 6} 708 l12 0" stroke="#2a1a0a" stroke-width="3"/>')
    z('<rect x="60" y="740" width="500" height="20" fill="#6a4a2a"/>')
    z.guardar()
    return _a(n)


CIENT = _pj(nombre="cient", peinado="calvo", pelo="#c8c4bc", top=mat("#3a3a44", "#5a5a68", "#1a1a20"), prenda="abrigo",
            pant=mat("#3a3a44"), edad=66, piel=dict(b="#e6b593", s="#b47c5a", l="#f6d0b0"), iris="#4a6a8a")


def cientifico():
    """Científico mayor inventado (traje oscuro, gafas): sin parecido con ninguna foto."""
    out = [busto("cient_cara", CIENT, "pensativo", gafas="vista", ang=3, luz=SALA), busto("cient_sonrie", CIENT, "sonrisa", gafas="vista", ang=-2, luz=SALA)]
    _a("cient_cara"); _a("cient_sonrie")
    return out


def mapa_plegado(n="mapa_plegado"):
    """Mapa de papel desplegado en cuatro paneles (sin letras): prado verde, río, camino discontinuo y una cruz."""
    w, h = 900, 700
    z = Lz(n, w, h, **SOL)
    for k in range(4):
        x0 = 20 + k * 215
        z(f'<path d="M{x0} {20 + (k % 2) * 14} L{x0 + 215} {20 + ((k + 1) % 2) * 14} L{x0 + 215} {680 - ((k + 1) % 2) * 14} L{x0} {680 - (k % 2) * 14} Z" '
          f'fill="{z.lin((x0, 0), (x0 + 215, 0), [(0, "#f4e8c8" if k % 2 == 0 else "#dcc8a0"), (1, "#e8d8b0" if k % 2 == 0 else "#f0e2c0")])}"/>')
    z('<path d="M40 420 Q220 300 420 380 Q640 470 860 300 L860 660 L40 660 Z" fill="#9ac080" opacity="0.6"/>',
      '<path d="M60 120 Q260 260 300 420 Q330 560 520 660" stroke="#5a9ad8" stroke-width="22" fill="none" opacity="0.8"/>',
      '<ellipse cx="700" cy="200" rx="110" ry="70" fill="#7aa860" opacity="0.6"/>',
      '<path d="M140 600 Q300 520 420 440 Q560 330 700 210" stroke="#c8202a" stroke-width="9" fill="none" stroke-dasharray="26 16"/>',
      '<path d="M670 180 L730 240 M730 180 L670 240" stroke="#c8202a" stroke-width="14" stroke-linecap="round"/>')
    for k in range(1, 4):
        z(f'<path d="M{20 + k * 215} 20 L{20 + k * 215} 680" stroke="#8a7a5a" stroke-width="3" opacity="0.6"/>')
    z.guardar()
    return _a(n)


# =========================================================================== 03 · el despertador humano
LADRILLO = ("#8a3a24", "#a84a2e", "#6a2a18")


def _ladrillos(L_add, x0, y0, x1, y1, r, alto=34, ancho=86, col=LADRILLO, op=1.0):
    for j in range(int((y1 - y0) / alto) + 1):
        y = y0 + j * alto
        off = (j % 2) * ancho / 2
        for i in range(-1, int((x1 - x0) / ancho) + 2):
            x = x0 + i * ancho + off
            c = r.choice(col)
            L_add(f'<rect x="{x:.0f}" y="{y:.0f}" width="{ancho - 5}" height="{alto - 5}" fill="{c}" opacity="{op}"/>')


def bg_calle_victoriana(L, sem=1704, alba=False):
    """Calle obrera inglesa de madrugada: casas adosadas de ladrillo con chimeneas, ventanas de guillotina oscuras,
    farola de gas, adoquines mojados y cielo azul de antes del alba (alba=True: el cielo ya rosa y naranja)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    ys = 1420
    L.add(L.rect(L.lg((0, "#2a2a5a"), (0.45, "#8a5a7a"), (0.8, "#f0a070"), (1, "#ffd8a0")) if alba else L.lg((0, "#0a1030"), (0.6, "#1a2a5a"), (1, "#4a5a8a")), h=ys))
    for _ in range(0 if alba else 60):
        L.add(f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, 500):.0f}" r="{r.uniform(1, 2.5):.1f}" fill="#ffffff" opacity="{r.uniform(0.3, 0.8):.2f}"/>')
    if not alba:
        L.add(f'<circle cx="840" cy="250" r="60" fill="#f4f0d8"/><circle cx="840" cy="250" r="160" fill="#c8d8ff" opacity="0.12" filter="url(#blur40)"/>')
    # chimeneas de fábrica lejanas con humo
    for x, hh in ((140, 520), (260, 440), (980, 480)):
        L.add(f'<rect x="{x - 22}" y="{ys - 380 - hh}" width="44" height="{hh}" fill="#1a1a2a"/>')
        for k in range(5):
            L.add(f'<circle cx="{x + 30 + k * 34}" cy="{ys - 400 - hh - k * 30}" r="{30 + k * 12}" fill="#5a6080" opacity="{0.35 - k * 0.05:.2f}" filter="url(#blur20)"/>')
    # fachada continua de ladrillo
    top = 560
    L.add(f'<rect x="0" y="{top}" width="{w}" height="{ys - top}" fill="#5a2a1a"/>')
    cl = []
    _ladrillos(cl.append, 0, top, w, ys, r, col=("#6a2e1e", "#7a3624", "#5a2616", "#82402a"))
    L.add(*cl)
    # cornisa, chimeneas de las casas
    L.add(f'<rect x="0" y="{top - 20}" width="{w}" height="30" fill="#3a1a10"/>')
    for x in (120, 420, 720, 1000):
        L.add(f'<rect x="{x - 40}" y="{top - 140}" width="80" height="130" fill="#4a2216"/><rect x="{x - 50}" y="{top - 150}" width="100" height="18" fill="#2a120a"/>'
              f'<rect x="{x - 30}" y="{top - 175}" width="18" height="30" fill="#6a3a2a"/><rect x="{x + 10}" y="{top - 175}" width="18" height="30" fill="#6a3a2a"/>')
    # ventanas (dos pisos) y puertas
    for x in (180, 540, 900):
        for y, alto in ((660, 260), (1050, 240)):
            L.add(f'<rect x="{x - 95}" y="{y - 14}" width="190" height="{alto + 28}" fill="#c8b8a0"/>'
                  f'<rect x="{x - 80}" y="{y}" width="160" height="{alto}" fill="{L.lg((0, "#0e1428"), (1, "#1e2a48"))}"/>'
                  f'<path d="M{x} {y} L{x} {y + alto} M{x - 80} {y + alto / 2} L{x + 80} {y + alto / 2}" stroke="#d8ccb8" stroke-width="10"/>'
                  f'<path d="M{x - 70} {y + 10} L{x - 20} {y + 60}" stroke="#8aa0d0" stroke-width="6" opacity="0.35"/>')
    for x in (360, 720):
        L.add(f'<rect x="{x - 60}" y="1120" width="120" height="{ys - 1120}" fill="#2a1a12"/><rect x="{x - 72}" y="1108" width="144" height="16" fill="#c8b8a0"/>'
              f'<circle cx="{x + 34}" cy="1280" r="7" fill="#c8a040"/>')
    L.add(f'<rect x="0" y="{top}" width="{w}" height="{ys - top}" fill="{"#3a1a20" if alba else "#0a1030"}" opacity="{0.2 if alba else 0.38}"/>')
    # acera y adoquines mojados
    L.add(L.rect(L.lg((0, "#3a3a48"), (1, "#14141c")), y=ys, h=h - ys))
    L.add(f'<rect x="0" y="{ys}" width="{w}" height="26" fill="#6a6a78"/>')
    for j in range(10):
        y = ys + 40 + j * (j + 3) * 6
        for i in range(-1, 14):
            x = i * 90 + (j % 2) * 45
            L.add(f'<ellipse cx="{x}" cy="{y}" rx="{38 + j * 2}" ry="{10 + j * 1.5:.0f}" fill="#4a4a5a" opacity="0.6"/>'
                  f'<ellipse cx="{x - 8}" cy="{y - 4}" rx="{14 + j}" ry="3" fill="#a8b0d0" opacity="0.25"/>')
    return {}


def bg_fabrica(L, sem=1705):
    """Fábrica textil de ladrillo al amanecer: naves con ventanales, chimeneas altas humeando, cielo naranja y humo gris."""
    w, h = L.w, L.h
    r = random.Random(sem)
    ys = 1420
    L.add(L.rect(L.lg((0, "#2a2a4a"), (0.45, "#8a5a6a"), (0.75, "#f09a5a"), (1, "#ffd8a0")), h=ys))
    for x, hh in ((220, 820), (640, 900), (900, 700)):
        L.add(f'<path d="M{x - 40} {ys - 300} L{x - 28} {ys - 300 - hh} L{x + 28} {ys - 300 - hh} L{x + 40} {ys - 300} Z" fill="{L.lg((0, "#5a2a1a"), (1, "#3a1a10"), x2=1, y2=0)}"/>'
              f'<rect x="{x - 36}" y="{ys - 310 - hh}" width="72" height="20" fill="#2a120a"/>')
        for k in range(7):
            L.add(f'<circle cx="{x + 20 + k * 50}" cy="{ys - 330 - hh - k * 40}" r="{36 + k * 18}" fill="#6a6070" opacity="{0.55 - k * 0.06:.2f}" filter="url(#blur20)"/>')
    L.add(L.bruma(ys - 500, 200, "#ffc890", 0.35))
    # nave larga con ventanales
    y0 = 960
    L.add(f'<path d="M-20 {y0} L200 {y0 - 120} L420 {y0} L640 {y0 - 120} L860 {y0} L1100 {y0 - 120} L1100 {ys} L-20 {ys} Z" fill="#6a2e1e"/>')
    cl = []
    _ladrillos(cl.append, -20, y0, 1100, ys, r, col=("#7a3624", "#6a2e1e", "#8a4028"), op=0.9)
    L.add(*cl)
    for i in range(6):
        x = 40 + i * 175
        for y in (1040, 1220):
            L.add(f'<rect x="{x}" y="{y}" width="120" height="140" rx="6" fill="#ffd27a"/>'
                  f'<path d="M{x + 40} {y} L{x + 40} {y + 140} M{x + 80} {y} L{x + 80} {y + 140} M{x} {y + 70} L{x + 120} {y + 70}" stroke="#4a2a18" stroke-width="5"/>')
    L.add(f'<rect x="460" y="1250" width="160" height="{ys - 1250}" fill="#2a1a12"/><rect x="440" y="1230" width="200" height="24" fill="#c8b8a0"/>')
    L.add(L.rect(L.lg((0, "#5a4a48"), (1, "#24201e")), y=ys, h=h - ys))
    for j in range(8):
        y = ys + 40 + j * (j + 3) * 7
        L.add(f'<path d="M0 {y} L{w} {y}" stroke="#14100e" stroke-width="4" opacity="0.5"/>')
    return {}


def ventana_vic(n="ventana_vic", luz=False):
    """Ventana de guillotina en pared de ladrillo, de cerca: marco blanco, cristales con reflejo; luz=True: dentro hay luz cálida."""
    w, h = 900, 1100
    z = Lz(n, w, h, **(CALIDA if luz else NOCHE))
    r = random.Random(11)
    z(f'<rect width="{w}" height="{h}" fill="#4a2216"/>')
    cl = []
    _ladrillos(cl.append, 0, 0, w, h, r, alto=60, ancho=150, col=("#6a2e1e", "#7a3624", "#5a2616", "#82402a"))
    z(*cl)
    z(f'<rect width="{w}" height="{h}" fill="{"#ffb050" if luz else "#0a1030"}" opacity="{0.12 if luz else 0.35}"/>')
    x0, y0, x1, y1 = 150, 120, 750, 960
    z(f'<rect x="{x0 - 40}" y="{y1}" width="{x1 - x0 + 80}" height="50" fill="#d8ccb8"/><rect x="{x0 - 40}" y="{y1 + 40}" width="{x1 - x0 + 80}" height="14" fill="#2a1a10" opacity="0.6"/>',
      f'<rect x="{x0 - 30}" y="{y0 - 50}" width="{x1 - x0 + 60}" height="50" fill="#c8b8a0"/>',
      f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#eae4d8"/>')
    vid = z.lin((0, y0), (0, y1), [(0, "#ffe2a0"), (1, "#ff9a3a")]) if luz else z.lin((0, y0), (0, y1), [(0, "#1a2448"), (1, "#0a1028")])
    for (a, b, c, d) in ((x0 + 24, y0 + 24, x1 - 24, (y0 + y1) / 2 - 12), (x0 + 24, (y0 + y1) / 2 + 12, x1 - 24, y1 - 24)):
        z(f'<rect x="{F(a)}" y="{F(b)}" width="{F(c - a)}" height="{F(d - b)}" fill="{vid}"/>')
        mx = (a + c) / 2
        z(f'<rect x="{F(mx - 8)}" y="{F(b)}" width="16" height="{F(d - b)}" fill="#eae4d8"/>')
        z(f'<path d="M{F(a + 30)} {F(b + 30)} L{F(a + 150)} {F(b + 150)} M{F(a + 70)} {F(b + 20)} L{F(a + 200)} {F(b + 150)}" stroke="#ffffff" stroke-width="10" opacity="{0.35 if luz else 0.18}"/>')
    if luz:
        z(f'<rect x="{x0 + 24}" y="{y0 + 24}" width="{x1 - x0 - 48}" height="{y1 - y0 - 48}" fill="#fff4c0" opacity="0.15"/>',
          f'<ellipse cx="450" cy="540" rx="520" ry="560" fill="#ffc870" opacity="0.18" filter="url(#blur40)"/>')
    else:
        # cortina entreabierta oscura
        z(f'<path d="M{x0 + 24} {y0 + 24} L{x0 + 160} {y0 + 24} Q{x0 + 120} {y1 / 2} {x0 + 150} {y1 - 24} L{x0 + 24} {y1 - 24} Z" fill="#2a2040" opacity="0.8"/>')
    z(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="none" stroke="#bfb4a0" stroke-width="6"/>')
    z.guardar()
    return _a(n)


def palo(n="palo", bambu=False):
    """Palo largo de punta a punta (vertical): madera o bambú con nudos; punta de alambre arriba."""
    w, h = 80, 1400
    z = Lz(n, w, h, **SOL)
    col = z.lin((20, 0), (60, 0), [(0, "#e8d890" if bambu else "#c89a5a"), (0.5, "#c8b060" if bambu else "#8a6030"), (1, "#7a6a2a" if bambu else "#4a3016")])
    z(f'<rect x="28" y="40" width="24" height="{h - 50}" rx="10" fill="{col}"/>')
    if bambu:
        for y in range(160, h - 20, 190):
            z(f'<rect x="24" y="{y}" width="32" height="12" rx="5" fill="#8a7a30"/><rect x="26" y="{y - 4}" width="28" height="4" fill="#f4eab0" opacity="0.6"/>')
    else:
        z(f'<path d="M34 60 L34 {h - 30}" stroke="#e8c890" stroke-width="3" opacity="0.5"/>')
    z('<path d="M40 40 Q20 20 30 8 Q46 0 52 14 Q54 30 40 40" stroke="#6a6a70" stroke-width="5" fill="none"/>')
    z.guardar()
    return _a(n)


LLAMADOR = _pj(nombre="llam", peinado="corto", pelo="#3a2a1e", barba="#3a2a1e", top=mat("#3a3430", "#5a524a", "#1a1614"), prenda="abrigo",
               pant=mat("#4a4038", "#6e6052", "#2a241e"), calzado="bota", bota=mat("#2a1d14", "#4a3424", "#120c08"), edad=46, piel=PIEL2)
OBRERO = _pj(nombre="obr", peinado="corto", pelo="#5a3a20", top=mat("#e8e0cc", "#ffffff", "#a89e88"), prenda="camisa",
             pant=mat("#4a4038", "#6e6052", "#2a241e"), calzado="bota", bota=mat("#2a1d14"), edad=28, piel=PIEL4, iris="#4a6a8a")
MARY = _pj(nombre="mary", fem=True, peinado="mono", pelo="#9a948c", top=mat("#3a2a3a", "#5a4a5a", "#1a121a"), prenda="abrigo",
           pant=mat("#2a2228"), calzado="zapato", bota=mat("#1a1414"), edad=70, piel=dict(b="#e6b593", s="#b47c5a", l="#f6d0b0"), iris="#4a5a6a")


def _gorra(z, J, u, color=("#4a4440", "#6a625a", "#24201c")):
    """Gorra plana de obrero (de tela, con visera) sobre la cabeza de la figura (de frente o de perfil hacia la derecha)."""
    C = J["C"]
    x, y = C[0], C[1] - 0.36 * u
    z(f'<path d="M{F(x - 0.52 * u)} {F(y + 0.08 * u)} Q{F(x - 0.5 * u)} {F(y - 0.34 * u)} {F(x + 0.05 * u)} {F(y - 0.3 * u)} Q{F(x + 0.5 * u)} {F(y - 0.26 * u)} {F(x + 0.6 * u)} {F(y + 0.04 * u)} Z" '
      f'fill="{z.lin((x - 0.5 * u, 0), (x + 0.6 * u, 0), [(0, color[1]), (0.6, color[0]), (1, color[2])])}"/>',
      f'<path d="M{F(x + 0.2 * u)} {F(y + 0.02 * u)} Q{F(x + 0.6 * u)} {F(y - 0.02 * u)} {F(x + 0.82 * u)} {F(y + 0.12 * u)} Q{F(x + 0.5 * u)} {F(y + 0.14 * u)} {F(x + 0.2 * u)} {F(y + 0.1 * u)} Z" fill="{color[2]}"/>',
      f'<path d="M{F(x - 0.4 * u)} {F(y - 0.12 * u)} Q{F(x)} {F(y - 0.3 * u)} {F(x + 0.4 * u)} {F(y - 0.1 * u)}" stroke="{color[1]}" stroke-width="{F(0.03 * u)}" fill="none" opacity="0.7"/>')


def _bufanda(z, J, u):
    N = J["N"]
    z(f'<path d="M{F(N[0] - 0.3 * u)} {F(N[1] - 0.05 * u)} Q{F(N[0])} {F(N[1] + 0.18 * u)} {F(N[0] + 0.32 * u)} {F(N[1] - 0.05 * u)} L{F(N[0] + 0.3 * u)} {F(N[1] + 0.12 * u)} Q{F(N[0])} {F(N[1] + 0.34 * u)} {F(N[0] - 0.3 * u)} {F(N[1] + 0.12 * u)} Z" fill="#8a2a2a"/>',
      f'<path d="M{F(N[0] + 0.1 * u)} {F(N[1] + 0.2 * u)} L{F(N[0] + 0.2 * u)} {F(N[1] + 0.8 * u)} L{F(N[0] + 0.36 * u)} {F(N[1] + 0.78 * u)} L{F(N[0] + 0.26 * u)} {F(N[1] + 0.18 * u)} Z" fill="#6a1a1a"/>')


def llamador(n, fase=0, u=96):
    """El despertador humano de perfil (mira a la derecha), con abrigo, bufanda y gorra, alzando un palo largo hacia una
    ventana alta (arriba a la derecha). fase 0/1: el palo un poco más atrás o ya tocando (dos fotogramas)."""
    w, h = 900, 1700
    z = IP._cuadro(n, w, h, NOCHE)
    suelo = h - 25
    Pv = (300, suelo - pie_suelo(u))
    sombra_suelo(z, 300, suelo - 6, 1.6 * u)
    ang = math.radians(28 + (4 if fase == 0 else 0))  # inclinación del palo desde la vertical, hacia la derecha
    ux, uy = math.sin(ang), -math.cos(ang)
    base = (Pv[0] - 0.1 * u, Pv[1] - 0.6 * u)

    def punto(t):
        return (base[0] + ux * t * u, base[1] + uy * t * u)
    m1, m2 = punto(2.2), punto(3.4)
    fin = punto(15.0)

    def dib_palo(z, J):
        z(f'<path d="M{F(base[0] - ux * 0.6 * u)} {F(base[1] - uy * 0.6 * u)} L{F(fin[0])} {F(fin[1])}" stroke="#8a6030" stroke-width="{F(0.16 * u)}" stroke-linecap="round"/>',
          f'<path d="M{F(base[0] - ux * 0.6 * u - 4)} {F(base[1] - uy * 0.6 * u)} L{F(fin[0] - 4)} {F(fin[1])}" stroke="#d8b078" stroke-width="{F(0.05 * u)}" stroke-linecap="round" opacity="0.7"/>')

    figura(z, Pv, u, LLAMADOR, "perfil", tronco=176, cab=dict(ex="concentrada", ang=24),
           brazos=[dict(lado="near", obj=m1, flex=1, ah=int(math.degrees(ang)) - 180 + 90, mano=dict(t="lado", c=0.7, pal=1), z=31),
                   dict(lado="far", obj=m2, flex=1, ah=int(math.degrees(ang)) - 180 + 90, mano=dict(t="lado", c=0.7, pal=1))],
           piernas=[dict(lado="near", a1=8, a2=2, pie=dict(ang=0)), dict(lado="far", a1=-10, a2=-4, pie=dict(ang=0))],
           capas=[(30, dib_palo), (60, lambda z, J: _gorra(z, J, u)), (40, lambda z, J: _bufanda(z, J, u))])
    z.guardar()
    return _a(n)


def llamador_camina(n, fase=0, u=100):
    """El despertador humano andando hacia la derecha con el palo al hombro (dos fotogramas de paso)."""
    w, h = 1100, 1000
    z = IP._cuadro(n, w, h, NOCHE)
    suelo = h - 25
    Pv = (520, suelo - pie_suelo(u) + 0.12 * u)
    sombra_suelo(z, 520, suelo - 6, 1.6 * u)
    a = 22 if fase == 0 else -22

    def dib_palo(z, J):
        S = J.get("hombro_near", (Pv[0], Pv[1] - 2 * u))
        z(f'<path d="M{F(S[0] - 4.5 * u)} {F(S[1] + 0.55 * u)} L{F(S[0] + 4.6 * u)} {F(S[1] - 0.9 * u)}" stroke="#8a6030" stroke-width="{F(0.16 * u)}" stroke-linecap="round"/>',
          f'<path d="M{F(S[0] - 4.5 * u)} {F(S[1] + 0.5 * u)} L{F(S[0] + 4.6 * u)} {F(S[1] - 0.95 * u)}" stroke="#d8b078" stroke-width="{F(0.05 * u)}" stroke-linecap="round" opacity="0.7"/>')
    figura(z, Pv, u, LLAMADOR, "perfil", tronco=178, cab=dict(ex="neutra", ang=4),
           brazos=[dict(lado="near", a1=-150, a2=-60, ah=-40, mano=dict(t="lado", c=0.7, pal=1), z=31),
                   dict(lado="far", a1=a * 0.8, a2=a * 0.5 - 10, mano=dict(t="lado", c=0.45, pal=1))],
           piernas=[dict(lado="near", a1=a, a2=a - (12 if fase == 0 else -2), pie=dict(ang=0)), dict(lado="far", a1=-a, a2=-a - (2 if fase == 0 else -12), pie=dict(ang=0))],
           capas=[(25, dib_palo), (60, lambda z, J: _gorra(z, J, u)), (40, lambda z, J: _bufanda(z, J, u))])
    z.guardar()
    return _a(n)


def _gorro_dormir(cx, cy, s, gid):
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f4f0e4"/><stop offset="1" stop-color="#b8b0a0"/></linearGradient></defs>'
            f'<path d="M{F(cx - 170 * s)} {F(cy + 40 * s)} Q{F(cx - 150 * s)} {F(cy - 140 * s)} {F(cx + 40 * s)} {F(cy - 130 * s)} Q{F(cx + 200 * s)} {F(cy - 110 * s)} {F(cx + 280 * s)} {F(cy + 60 * s)} '
            f'L{F(cx + 240 * s)} {F(cy + 80 * s)} Q{F(cx + 150 * s)} {F(cy - 40 * s)} {F(cx + 170 * s)} {F(cy + 40 * s)} Z" fill="url(#{gid})"/>'
            f'<path d="M{F(cx - 175 * s)} {F(cy + 30 * s)} Q{F(cx)} {F(cy - 10 * s)} {F(cx + 175 * s)} {F(cy + 34 * s)}" stroke="#d8d0c0" stroke-width="{F(36 * s)}" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{F(cx + 265 * s)}" cy="{F(cy + 80 * s)}" r="{F(28 * s)}" fill="#f4f0e4"/>')


def obrero_asoma():
    """Obrero recién despertado con gorro de dormir y camisón: dormido (ojos cerrados) y despierto (bosteza)."""
    out = [busto("obr_duerme0", OBRERO, "cerrados", ang=-6, luz=CALIDA), busto("obr_despierto0", OBRERO, "sorpresa", ang=4, luz=CALIDA)]
    _encima("obr_duerme0", "obr_duerme", _gorro_dormir(450, 250, 1.0, "gdo1"))
    _encima("obr_despierto0", "obr_despierto", _gorro_dormir(450, 250, 1.0, "gdo2"))
    return out


def obrero_pie(n="obrero_pie"):
    """Obrero de época de pie, de frente (camisa, chaleco, gorra plana), para la calle de la fábrica."""
    T03.T02.T25.p_de_pie(n + "0", OBRERO, 0, "neutra", 0, luz=SALA)
    u, w, h = 108, 520, 940
    Pv = (w / 2, h - 25 - pie_suelo(u))
    C = (Pv[0], Pv[1] - (2.12 + 0.76 * 1.07 + 0.35) * u)
    chaleco = (f'<path d="M{F(Pv[0] - 0.62 * u)} {F(Pv[1] - 2.05 * u)} L{F(Pv[0] - 0.1 * u)} {F(Pv[1] - 1.9 * u)} L{F(Pv[0] - 0.06 * u)} {F(Pv[1] - 0.25 * u)} L{F(Pv[0] - 0.6 * u)} {F(Pv[1] - 0.3 * u)} Z" fill="#3a3430"/>'
               f'<path d="M{F(Pv[0] + 0.62 * u)} {F(Pv[1] - 2.05 * u)} L{F(Pv[0] + 0.1 * u)} {F(Pv[1] - 1.9 * u)} L{F(Pv[0] + 0.06 * u)} {F(Pv[1] - 0.25 * u)} L{F(Pv[0] + 0.6 * u)} {F(Pv[1] - 0.3 * u)} Z" fill="#2a2420"/>'
               + "".join(f'<circle cx="{F(Pv[0] + 0.14 * u)}" cy="{F(Pv[1] - (1.6 - k * 0.35) * u)}" r="{F(0.04 * u)}" fill="#c8a040"/>' for k in range(4)))
    gz = Lz("tmp", 10, 10)
    gz.b, gz.defs = [], []
    _gorra(gz, {"C": C}, u)
    gorra = "<defs>" + "".join(gz.defs) + "</defs>" + "".join(gz.b)
    return _encima(n + "0", n, chaleco + gorra)


def mary():
    """Mujer mayor inventada de 1930 (abrigo oscuro, chal, sombrero de fieltro): de frente sonriendo y de perfil soplando
    un tubo largo (dibujo propio, sin parecido con la foto)."""
    out = [busto("mary_cara0", MARY, "sonrisa", ang=-3, luz=SALA)]
    sombrero = ('<defs><linearGradient id="sbm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a3a4a"/><stop offset="1" stop-color="#1a121a"/></linearGradient></defs>'
                '<ellipse cx="450" cy="250" rx="230" ry="40" fill="#1a121a"/>'
                '<path d="M300 250 Q300 110 450 105 Q600 110 600 250 Z" fill="url(#sbm)"/>'
                '<path d="M302 225 Q450 250 598 225 L600 248 Q450 272 300 248 Z" fill="#6a2a3a"/>'
                '<path d="M340 160 Q420 120 500 130" stroke="#7a6a7a" stroke-width="8" fill="none" opacity="0.5"/>')
    chal = ('<path d="M200 760 Q450 640 700 760 L760 900 L140 900 Z" fill="#5a4a3a"/>'
            + "".join(f'<path d="M{230 + k * 50} {760 - (k % 2) * 8} Q{250 + k * 50} 830 {240 + k * 50} 900" stroke="#3a2e24" stroke-width="6" fill="none" opacity="0.6"/>' for k in range(10)))
    _encima("mary_cara0", "mary_cara", sombrero)
    # de perfil soplando: tubo hacia la derecha, sujeto con la mano
    u = 300
    busto("mary_sopla0", MARY, "beber", vista="perfil", ang=6, luz=SALA,
          brazos=[dict(lado="near", obj=(712, 388), flex=-1, ah=125, mano=dict(t="lado", c=0.75, pal=1), z=40),
                  dict(lado="far", a1=6, a2=4, mano=dict(t="nada"))])
    tubo = ('<defs><linearGradient id="tbm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8d8d0"/><stop offset="0.5" stop-color="#8a8a84"/><stop offset="1" stop-color="#3a3a36"/></linearGradient></defs>'
            '<rect x="535" y="425" width="365" height="28" rx="12" fill="url(#tbm)" transform="rotate(-25 535 439)"/>')
    sombrero_p = ('<ellipse cx="440" cy="235" rx="215" ry="36" fill="#1a121a" transform="rotate(6 440 235)"/>'
                  '<path d="M300 235 Q305 100 445 95 Q585 105 585 250 Z" fill="#2e222e"/>'
                  '<path d="M302 212 Q445 240 588 228 L588 250 Q445 262 300 236 Z" fill="#6a2a3a"/>')
    _encima("mary_sopla0", "mary_sopla", tubo + sombrero_p)
    return out


def guisante(n="guisante"):
    z = Lz(n, 120, 120, **SOL)
    z(f'<circle cx="60" cy="60" r="50" fill="{z.rad((44, 40), 64, [(0, "#d0e890"), (0.6, "#7aa83a"), (1, "#3a5a14")])}"/>',
      '<ellipse cx="44" cy="40" rx="14" ry="9" fill="#ffffff" opacity="0.5"/><path d="M30 80 Q60 95 90 76" stroke="#3a5a14" stroke-width="3" fill="none" opacity="0.4"/>')
    z.guardar(textura=False)
    return _a(n)


def penique(n="penique"):
    """Moneda grande de cobre inventada (sin la cara de ningún rey: una rama de laurel y una estrella)."""
    z = Lz(n, 500, 500, **SOL)
    z(f'<circle cx="250" cy="250" r="235" fill="{z.rad((180, 160), 320, [(0, "#f0a870"), (0.5, "#b86a30"), (1, "#5a2a10")])}"/>',
      '<circle cx="250" cy="250" r="200" fill="none" stroke="#5a2a10" stroke-width="6" opacity="0.6"/>',
      '<circle cx="250" cy="250" r="214" fill="none" stroke="#ffd0a0" stroke-width="5" opacity="0.4" stroke-dasharray="4 10"/>')
    for lado in (-1, 1):
        for k in range(6):
            a = math.radians(110 + k * 18) if lado < 0 else math.radians(70 - k * 18)
            x, y = 250 + 130 * math.cos(a), 270 + 130 * math.sin(a)
            z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="26" ry="11" fill="#8a4a1a" transform="rotate({F(math.degrees(a) + 90)} {F(x)} {F(y)})"/>')
    pts = " ".join(f"{250 + (60 if i % 2 == 0 else 24) * math.cos(math.radians(-90 + i * 36)):.1f},{230 + (60 if i % 2 == 0 else 24) * math.sin(math.radians(-90 + i * 36)):.1f}" for i in range(10))
    z(f'<polygon points="{pts}" fill="#8a4a1a"/><polygon points="{pts}" fill="none" stroke="#ffd0a0" stroke-width="3" opacity="0.5"/>',
      '<ellipse cx="170" cy="140" rx="70" ry="30" fill="#ffffff" opacity="0.25" transform="rotate(-35 170 140)"/>')
    z.guardar()
    return _a(n)


def etiqueta(n="etiqueta"):
    """Etiqueta de precio de cartón colgada de un cordel (el precio lo pone el rótulo)."""
    z = Lz(n, 360, 260, **SALA)
    z('<path d="M10 40 Q60 10 110 60" stroke="#8a6a4a" stroke-width="5" fill="none"/>',
      f'<path d="M110 60 L170 20 L340 20 L340 240 L170 240 L110 200 Z" fill="{z.lin((110, 0), (340, 0), [(0, "#f4e6c8"), (1, "#d8c49a")])}"/>',
      '<circle cx="150" cy="130" r="14" fill="#8a6a4a"/><path d="M190 80 L310 80 M190 180 L300 180" stroke="#b8a078" stroke-width="5" opacity="0.6"/>')
    z.guardar()
    return _a(n)


def estante(n="estante"):
    """Estante de madera de tienda (dos baldas) para llenarlo de despertadores baratos."""
    w, h = 1000, 760
    z = Lz(n, w, h, **SALA)
    mad = z.lin((0, 0), (0, 40), [(0, "#c8985a"), (1, "#6a4020")])
    z(f'<rect x="20" y="0" width="40" height="{h}" fill="#5a3418"/><rect x="{w - 60}" y="0" width="40" height="{h}" fill="#4a2a12"/>',
      f'<rect x="60" y="0" width="{w - 120}" height="{h}" fill="#2a1a0e" opacity="0.6"/>')
    for y in (330, 700):
        z(f'<rect x="0" y="{y}" width="{w}" height="40" fill="{mad}"/><rect x="0" y="{y + 40}" width="{w}" height="12" fill="#000000" opacity="0.35"/>')
    z.guardar()
    return _a(n)


# =========================================================================== GENERAR
def generar(dirsvg):
    T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # 01
    chimborazo(); chimborazo("chimborazo_paramo", funde=True); tierra_seccion(); banderin(); montanero()
    # 02
    abeja("abeja_a", -14, 0); abeja("abeja_b", 14, 10); abeja_vuela("abeja_vuela_a", True); abeja_vuela("abeja_vuela_b", False)
    colmena(); cientifico(); mapa_plegado()
    # 03
    ventana_vic("ventana_vic"); ventana_vic("ventana_vic_luz", True); palo("palo"); palo("bambu", True)
    llamador("llamador_a", 0); llamador("llamador_b", 1); llamador_camina("llamador_camina_a", 0); llamador_camina("llamador_camina_b", 1)
    obrero_asoma(); obrero_pie(); mary(); guisante(); penique(); etiqueta(); estante()
    fondos = ((bg_andes, "bg_andes"), (bg_panal, "bg_panal"), (bg_prado, "bg_prado"), (bg_calle_victoriana, "bg_calle_victoriana"), (bg_fabrica, "bg_fabrica"))
    for i, (f, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9700 + i * 13)
        f(L)
        L.guardar(dirsvg, nombre)
    L = IE.Lienzo("bg_calle_victoriana_alba", 1080, 1920, 9800)
    bg_calle_victoriana(L, alba=True)
    L.guardar(dirsvg, "bg_calle_victoriana_alba")
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
