"""Ilustraciones del lote 2026-12-10-banco-i (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
el fondo `bg_laboratorio` del banco 2026-12-09-l (cargado por ruta) y añade solo las piezas nuevas:
01 más estrellas que granos de arena · 02 el búho no puede mover los ojos · 03 el tenedor fue un escándalo.
Uso: python3 ilus_1210i.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL3, PIEL4, mix, mano_plana, VOLS  # noqa: E402


def _carga(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(RAIZ, *ruta))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


T03 = _carga("ilus_1203t", ("lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T25 = T03.T25
L09 = _carga("ilus_1209l", ("lotes", "2026-12-09-banco-l", "generadores", "ilus_1209l.py"))

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
NOCHE = dict(luz=(-0.4, -0.9), rim="#9fc4ff")
LUNA = dict(luz=(0.6, -0.8), rim="#cfe4ff")
VELA = dict(luz=(-0.5, -0.85), rim="#ffcf8a")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _encima(src, dst, svg):
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


# =========================================================================== 01 · estrellas y arena
ARENA = ["#f3dca6", "#e8c98a", "#d9b06a", "#f8e8c2", "#c99a58", "#fff2d4"]


def chorro_arena(n, sem):
    """Chorro de arena que cae (300×1100): columna de granos que se abre abajo; dos fotogramas con los granos movidos."""
    w, h = 300, 1100
    z = Lz(n, w, h, **SOL)
    r = random.Random(sem)
    z(f'<path d="M128 0 L172 0 Q176 600 210 1100 L90 1100 Q124 600 128 0 Z" fill="{z.lin((90, 0), (210, 0), [(0, "#c99a58"), (0.45, "#f3dca6"), (1, "#b8884a")])}" opacity="0.85"/>',
      '<path d="M140 0 L148 0 Q150 600 160 1100 L140 1100 Q142 600 140 0 Z" fill="#fff6e0" opacity="0.55"/>')
    for _ in range(420):
        y = r.uniform(0, h)
        k = y / h
        x = 150 + r.gauss(0, 10 + 55 * k)
        rr = r.uniform(2.5, 5.5)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="{r.choice(ARENA)}"/>')
        if r.random() < 0.2:
            z(f'<circle cx="{F(x - rr * 0.3)}" cy="{F(y - rr * 0.3)}" r="{F(rr * 0.35)}" fill="#ffffff" opacity="0.8"/>')
    z.guardar(textura=False)
    return _a(n)


def monton_arena(n="monton_arena"):
    """Montón de arena (1000×440) con luz arriba a la izquierda, granos sueltos y sombra; base a y≈420."""
    w, h = 1000, 440
    z = Lz(n, w, h, **SOL)
    sombra_suelo(z, 500, 415, 470, 26, op=0.35)
    d = "M20 420 Q160 380 300 250 Q420 120 500 105 Q590 115 700 240 Q840 380 980 420 Z"
    z(f'<path d="{d}" fill="{z.lin((300, 100), (760, 420), [(0, "#fbe8bc"), (0.45, "#e8c98a"), (1, "#a87a3e")])}"/>')
    cl = z.clip(d)
    r = random.Random(11)
    z(f'<g clip-path="{cl}">')
    for _ in range(900):
        x, y = r.uniform(20, 980), r.uniform(100, 420)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(1.5, 4))}" fill="{r.choice(ARENA + ["#a87a3e", "#8a6430"])}" opacity="{r.uniform(0.4, 0.9):.2f}"/>')
    z('<path d="M300 250 Q420 120 500 105 Q450 160 380 260 Q320 340 200 400 Q260 330 300 250 Z" fill="#ffffff" opacity="0.25"/>',
      f'<path d="{d}" fill="{z.lin((500, 100), (900, 420), [(0, "#000000", 0), (0.6, "#3a2410", 0.15), (1, "#3a2410", 0.45)])}"/></g>')
    z.guardar(textura=True)
    return _a(n)


def grano_arena(n="grano_arena"):
    """Un grano de arena visto con lupa (520×460): cuarzo translúcido con facetas, brillos y alguna mota."""
    w, h = 520, 460
    z = Lz(n, w, h, **SOL)
    d = "M70 250 L120 120 L250 60 L400 90 L470 210 L430 350 L300 410 L150 390 Z"
    z(f'<path d="{d}" fill="{z.rad((210, 170), 330, [(0, "#fff6dc"), (0.45, "#f0d49a"), (0.8, "#c89a5a"), (1, "#8a6030")])}"/>')
    for p, c, o in (("M120 120 L250 60 L260 200 Z", "#ffffff", 0.45), ("M250 60 L400 90 L260 200 Z", "#fff4d8", 0.35),
                    ("M400 90 L470 210 L260 200 Z", "#d8b070", 0.4), ("M470 210 L430 350 L260 200 Z", "#a87a3e", 0.45),
                    ("M430 350 L300 410 L260 200 Z", "#8a6030", 0.4), ("M70 250 L120 120 L260 200 Z", "#fff0cc", 0.3),
                    ("M150 390 L70 250 L260 200 Z", "#d0a868", 0.3)):
        z(f'<path d="{p}" fill="{c}" opacity="{o}"/>')
    z('<path d="M140 130 L240 80" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity="0.85"/>',
      '<circle cx="180" cy="150" r="14" fill="#ffffff" opacity="0.9"/>',
      '<circle cx="330" cy="300" r="7" fill="#6a4a2a" opacity="0.5"/><circle cx="360" cy="330" r="4" fill="#6a4a2a" opacity="0.4"/>')
    z.guardar(textura=True)
    return _a(n)


def lupa(n="lupa"):
    """Lupa con mango de madera (640×640): lente arriba a la izquierda, mango abajo a la derecha. La lente es transparente."""
    z = Lz(n, 640, 640, **SOL)
    z(f'<path d="M380 380 L590 590" stroke="{z.lin((380, 380), (600, 600), [(0, "#8a5a2a"), (1, "#4a2e14")])}" stroke-width="56" stroke-linecap="round"/>',
      '<path d="M392 372 L590 570" stroke="#c08a50" stroke-width="12" stroke-linecap="round" opacity="0.6"/>',
      '<circle cx="250" cy="250" r="200" fill="#cfefff" opacity="0.12"/>',
      f'<circle cx="250" cy="250" r="200" fill="none" stroke="{z.lin((50, 50), (450, 450), [(0, "#f0f2f6"), (0.5, "#9aa2ae"), (1, "#4a505a")])}" stroke-width="30"/>',
      '<path d="M110 170 Q150 90 240 70" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.7" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def galaxia(n="galaxia", sem=7, brazos=2, nucleo="#fff2c8", tinte="#9fc4ff"):
    """Galaxia espiral de frente (900×900): núcleo dorado, brazos azulados con estrellas y polvo; se gira con anim girar."""
    w = h = 900
    z = Lz(n, w, h, **NOCHE)
    r = random.Random(sem)
    z(f'<circle cx="450" cy="450" r="440" fill="{z.rad((450, 450), 440, [(0, "#ffe8b0", 0.35), (0.35, tinte, 0.18), (1, tinte, 0)])}"/>')
    for b in range(brazos):
        for capa, (ancho, op, col) in enumerate(((110, 0.14, tinte), (60, 0.22, "#cfe4ff"), (26, 0.4, "#ffffff"))):
            pts = []
            for k in range(60):
                t = k / 59
                a = math.radians(b * 360 / brazos + t * 420)
                rr = 40 + t * 380
                pts.append((450 + rr * math.cos(a), 450 + rr * math.sin(a) * 0.92))
            d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts)
            z(f'<path d="{d}" stroke="{col}" stroke-width="{ancho}" fill="none" opacity="{op}" stroke-linecap="round" filter="url(#blur8)"/>')
        for k in range(40):   # polvo oscuro en el borde interior del brazo
            t = r.uniform(0.15, 0.9)
            a = math.radians(b * 360 / brazos + t * 420 - 8)
            rr = 40 + t * 380
            z(f'<ellipse cx="{F(450 + rr * math.cos(a))}" cy="{F(450 + rr * math.sin(a) * 0.92)}" rx="{F(r.uniform(4, 9))}" ry="{F(r.uniform(2, 4))}" fill="#5a2a3a" opacity="0.18"/>')
    for _ in range(900):
        t = r.random() ** 0.8
        b = r.randrange(brazos)
        a = math.radians(b * 360 / brazos + t * 420 + r.gauss(0, 10))
        rr = 40 + t * 380 + r.gauss(0, 18)
        col = r.choice(("#ffffff", "#cfe4ff", "#ffe0b0", "#ffc8e0", "#9fc4ff"))
        z(f'<circle cx="{F(450 + rr * math.cos(a))}" cy="{F(450 + rr * math.sin(a) * 0.92)}" r="{F(r.uniform(0.8, 3.2))}" fill="{col}" opacity="{r.uniform(0.5, 1):.2f}"/>')
    for _ in range(14):   # nebulosas rosas
        t = r.uniform(0.3, 0.9)
        b = r.randrange(brazos)
        a = math.radians(b * 360 / brazos + t * 420)
        rr = 40 + t * 380
        z(f'<circle cx="{F(450 + rr * math.cos(a))}" cy="{F(450 + rr * math.sin(a) * 0.92)}" r="{F(r.uniform(5, 10))}" fill="#ff7ab8" opacity="0.6"/>')
    z(f'<ellipse cx="450" cy="450" rx="120" ry="110" fill="{z.rad((450, 450), 120, [(0, "#ffffff"), (0.25, nucleo), (0.6, "#ffb860", 0.5), (1, "#ffb860", 0)])}"/>')
    z.guardar(textura=False)
    return _a(n)


def galaxia_eliptica(n, col="#ffd8a0", sem=3):
    """Galaxia elíptica pequeña (400×300): óvalo dorado difuso con estrellitas."""
    z = Lz(n, 400, 300, **NOCHE)
    r = random.Random(sem)
    z(f'<ellipse cx="200" cy="150" rx="190" ry="130" fill="{z.rad((200, 150), 190, [(0, "#ffffff"), (0.15, col), (0.55, col, 0.35), (1, col, 0)])}"/>')
    for _ in range(60):
        a, rr = r.uniform(0, 6.3), r.uniform(10, 150)
        z(f'<circle cx="{F(200 + rr * math.cos(a))}" cy="{F(150 + rr * math.sin(a) * 0.68)}" r="{F(r.uniform(0.6, 1.8))}" fill="#fff4dc" opacity="0.8"/>')
    z.guardar(textura=False)
    return _a(n)


def bg_campo_profundo(L, sem=1301):
    """Campo profundo: negro azulado lleno de galaxias diminutas de colores (espirales, óvalos, manchas) y estrellas."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#03040c"), (0.5, "#070a1c"), (1, "#03040a"))))
    L.add(L.luz(300, 600, 600, 500, "#3a2a6a", 0.35), L.luz(800, 1400, 600, 600, "#1a3a6a", 0.35))
    for _ in range(320):
        x, y = r.uniform(0, w), r.uniform(0, h)
        s = r.uniform(4, 26)
        col = r.choice(("#ffd8a0", "#ffe8c8", "#9fc4ff", "#ffb0c8", "#ffffff", "#f8c080"))
        rot = r.uniform(0, 180)
        k = r.random()
        if k < 0.6:
            L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{s:.1f}" ry="{s * r.uniform(0.3, 0.9):.1f}" transform="rotate({rot:.0f} {x:.0f} {y:.0f})" fill="{col}" opacity="{r.uniform(0.35, 0.8):.2f}" filter="url(#{L.p}b2)"/>')
            L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s * 0.18:.1f}" fill="#ffffff" opacity="0.9"/>')
        else:
            L.add(f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f})" opacity="{r.uniform(0.5, 0.9):.2f}">'
                  f'<path d="M{-s:.1f} 0 Q0 {-s * 0.9:.1f} {s * 0.2:.1f} 0 Q0 {s * 0.9:.1f} {-s:.1f} 0 M{s:.1f} 0 Q0 {s * 0.9:.1f} {-s * 0.2:.1f} 0 Q0 {-s * 0.9:.1f} {s:.1f} 0" fill="{col}" opacity="0.6"/>'
                  f'<circle r="{s * 0.22:.1f}" fill="#ffffff"/></g>')
    for _ in range(260):
        L.add(f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, h):.0f}" r="{r.uniform(0.6, 2.2):.1f}" fill="#ffffff" opacity="{r.uniform(0.4, 1):.2f}"/>')
    L.defs.append(f'<filter id="{L.p}b2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.5"/></filter>')
    return {}


def bg_desierto(L, sem=1302):
    """Desierto de dunas a pleno sol: cielo pálido, dunas por capas con cresta iluminada y sombra; suelo a y≈1400."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#5aa0d8"), (0.35, "#a8d0ec"), (0.6, "#f6e2bc"), (1, "#f0d8a8"))))
    L.add(L.luz(260, 380, 420, 420, "#fff6d8", 0.85), '<circle cx="260" cy="380" r="64" fill="#fffbe8"/>')
    capas = [(900, "#f2d8a8", "#e0b878", 0.8), (1060, "#ecc890", "#c8985a", 0.9), (1240, "#e8bc78", "#b07a40", 1.0), (1420, "#e0ac62", "#9a6430", 1.0)]
    for i, (y0, cl, cs, op) in enumerate(capas):
        pts = [(-40, y0 + 60)]
        x = -40
        while x < w + 80:
            x += r.uniform(180, 320)
            pts.append((x, y0 + r.uniform(-90, 40)))
        d = f"M{pts[0][0]:.0f} {pts[0][1]:.0f}"
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            d += f" Q{(xa + xb) / 2:.0f} {min(ya, yb) - 60:.0f} {xb:.0f} {yb:.0f}"
        d += f" L{w + 80} {h} L-40 {h} Z"
        L.add(f'<path d="{d}" fill="{L.lg((0, cl), (1, cs))}" opacity="{op}"/>')
        L.add(f'<path d="{d}" fill="{L.lg((0, "#ffffff", 0.0), (0.04, "#fff4dc", 0.5), (0.12, cs, 0.0))}" opacity="0.8"/>')
        L.add(L.bruma(y0 - 20, 80, "#fff0d0", 0.25))
    for _ in range(70):
        x, y = r.uniform(-40, w), r.uniform(1450, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} q40 -10 80 0" stroke="#f6d8a0" stroke-width="3" fill="none" opacity="{r.uniform(0.3, 0.7):.2f}"/>')
    L.add(L.polvo(50, 0, 700, w, 1500, "#fff4d8", 2.4, 0.5, sem))
    return {}


def bg_playa_noche(L, sem=1303):
    """Playa de noche bajo un cielo lleno de estrellas con la Vía Láctea; el mar refleja la luz y la arena a y≈1420."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#03040e"), (0.45, "#0a1430"), (0.62, "#1a2a50"), (1, "#0a0e18"))))
    L.add(f'<path d="M-100 1000 Q300 500 700 200 Q900 60 1200 -80 L1300 80 Q1000 300 800 450 Q450 750 40 1150 Z" fill="{L.lg((0, "#cfd8ff", 0.0), (0.5, "#f0e4ff", 0.45), (1, "#cfd8ff", 0.0), x1=0, y1=0, x2=1, y2=0)}" filter="url(#{L.p}bb)"/>')
    L.defs.append(f'<filter id="{L.p}bb" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="40"/></filter>')
    for _ in range(700):
        x, y = r.uniform(0, w), r.uniform(0, 1150)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice((0.7, 1, 1.3, 1.8, 2.4)):.1f}" fill="{r.choice(("#ffffff", "#ffffff", "#cfe4ff", "#ffe8c8"))}" opacity="{r.uniform(0.4, 1):.2f}"/>')
    for _ in range(16):
        x, y = r.uniform(0, w), r.uniform(0, 1000)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#ffffff" opacity="0.18"/><circle cx="{x:.0f}" cy="{y:.0f}" r="2.8" fill="#ffffff"/>')
    L.add(L.rect(L.lg((0, "#1a2a50"), (1, "#0a1428")), y=1180, h=260))
    for _ in range(50):
        x, y = r.uniform(-40, w), r.uniform(1190, 1420)
        L.add(f'<path d="M{x:.0f} {y:.0f} q30 -5 60 0" stroke="#8aa8e0" stroke-width="2.5" fill="none" opacity="{r.uniform(0.2, 0.5):.2f}"/>')
    L.add(f'<path d="M-20 1440 Q300 1400 600 1430 Q860 1405 1100 1425 L1100 {h} L-20 {h} Z" fill="{L.lg((0, "#8a7a68"), (0.3, "#5a4e42"), (1, "#1a1610"))}"/>',
          '<path d="M-20 1440 Q300 1400 600 1430 Q860 1405 1100 1425" stroke="#cfe4ff" stroke-width="5" fill="none" opacity="0.5"/>')
    L.add(L.oscuridad(540, 1700, 900, 400, "#05060a", 0.6, 0.0, 0.3))
    return {}


# =========================================================================== 02 · el búho
PLUMA = ("#8a6440", "#b8915e", "#4a321c")


def _plumas(z, cx, cy, rx, ry, r, n, col=("#5a3e22", "#e8d4b0"), op=0.55):
    for _ in range(n):
        a, k = r.uniform(0, 6.283), r.random() ** 0.6
        x, y = cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)
        s = r.uniform(7, 14)
        z(f'<path d="M{F(x - s)} {F(y)} Q{F(x)} {F(y + s * 0.9)} {F(x + s)} {F(y)}" stroke="{r.choice(col)}" stroke-width="3" fill="none" opacity="{op}" stroke-linecap="round"/>')


def buho_cuerpo(n="buho_cuerpo", espalda=False):
    """Cuerpo del búho real posado (700×820), de frente o de espaldas; el cuello (donde va la cabeza) en (350, 150).
    Patas sobre la rama a y≈790."""
    w, h = 700, 820
    z = Lz(n, w, h, **LUNA)
    r = random.Random(21)
    cuerpo = "M350 110 Q520 120 560 330 Q590 520 520 680 Q460 790 350 800 Q240 790 180 680 Q110 520 140 330 Q180 120 350 110 Z"
    z(f'<path d="{cuerpo}" fill="{z.lin((140, 110), (560, 800), [(0, "#c8a070"), (0.5, "#9a7246"), (1, "#4a321c")])}"/>')
    cl = z.clip(cuerpo)
    z(f'<g clip-path="{cl}">')
    if not espalda:   # pecho claro con barras finas
        z(f'<ellipse cx="350" cy="520" rx="150" ry="260" fill="{z.lin((0, 300), (0, 800), [(0, "#f0dcb4"), (1, "#c8a474")])}"/>')
        for k in range(16):
            y = 330 + k * 28
            for j in range(-3, 4):
                x = 350 + j * 40 + (k % 2) * 20
                z(f'<path d="M{F(x - 14)} {F(y)} L{F(x + 14)} {F(y + 3)}" stroke="#5a3e22" stroke-width="3.5" opacity="0.6" stroke-linecap="round"/>')
    else:
        _plumas(z, 350, 450, 200, 330, r, 200, ("#3a2412", "#e8d0a8", "#6a4a28"), 0.6)
    # alas plegadas a los lados (dentro de la silueta), con filas de plumas
    for s in (-1, 1):
        x0 = 350 + s * 150
        d = f"M{x0 - s * 20} 200 Q{x0 + s * 75} 300 {x0 + s * 62} 520 Q{x0 + s * 40} 700 {x0 - s * 30} 780 Q{x0 - s * 70} 560 {x0 - s * 60} 330 Z"
        z(f'<path d="{d}" fill="{z.lin((x0, 200), (x0, 780), [(0, "#a87e50"), (1, "#3a2412")])}"/>')
        for k in range(7):
            y = 300 + k * 64
            z(f'<path d="M{x0 - s * 55} {y} Q{x0} {y + 26} {x0 + s * 58} {y + 4}" stroke="#f0dcb4" stroke-width="5" fill="none" opacity="0.45" stroke-linecap="round"/>',
              f'<path d="M{x0 - s * 50} {y + 14} Q{x0} {y + 40} {x0 + s * 55} {y + 18}" stroke="#2a180a" stroke-width="4" fill="none" opacity="0.4" stroke-linecap="round"/>')
    z(f'<path d="{cuerpo}" fill="{z.lin((140, 0), (560, 0), [(0, "#ffffff", 0.12), (0.5, "#000000", 0), (1, "#000000", 0.3)])}"/></g>')
    # patas con garras sobre la rama
    for x in (300, 400):
        z(f'<path d="M{x - 30} 760 Q{x} 740 {x + 30} 760 L{x + 26} 790 L{x - 26} 790 Z" fill="#e8d4b0"/>')
        for dx in (-22, -6, 10, 26):
            z(f'<path d="M{x + dx} 786 q4 18 -4 26" stroke="#2a2420" stroke-width="7" fill="none" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def buho_cabeza(n="buho_cabeza", ojos="abiertos", espalda=False):
    """Cabeza del búho (640×560) con disco facial, cuernecillos de plumas y ojos naranjas grandes mirando al frente.
    ojos: abiertos | cerrados. espalda=True: la nuca (sin cara). El cuello abajo en (320, 540)."""
    w, h = 640, 560
    z = Lz(n, w, h, **LUNA)
    r = random.Random(33)
    # cuernecillos (penachos)
    for s in (-1, 1):
        z(f'<path d="M{320 + s * 150} 150 Q{320 + s * 200} 40 {320 + s * 250} 10 Q{320 + s * 230} 110 {320 + s * 215} 200 Z" fill="{z.lin((0, 10), (0, 200), [(0, "#3a2412"), (1, "#8a6440")])}"/>')
    cab = "M320 90 Q520 90 560 260 Q590 420 470 520 Q400 560 320 560 Q240 560 170 520 Q50 420 80 260 Q120 90 320 90 Z"
    z(f'<path d="{cab}" fill="{z.lin((80, 90), (560, 560), [(0, "#c8a070"), (0.55, "#9a7246"), (1, "#4a321c")])}"/>')
    cl = z.clip(cab)
    z(f'<g clip-path="{cl}">')
    _plumas(z, 320, 320, 260, 230, r, 140, ("#3a2412", "#f0dcb4", "#6a4a28"), 0.5)
    if not espalda:
        for s in (-1, 1):   # disco facial
            cx = 320 + s * 110
            z(f'<ellipse cx="{cx}" cy="300" rx="135" ry="150" fill="{z.rad((cx, 300), 150, [(0, "#f6e6c4"), (0.7, "#d8b884"), (1, "#8a6440")])}"/>')
            for k in range(14):   # rayas del disco
                a = math.radians(k * 360 / 14)
                z(f'<path d="M{F(cx + 60 * math.cos(a))} {F(300 + 66 * math.sin(a))} L{F(cx + 128 * math.cos(a))} {F(300 + 140 * math.sin(a))}" stroke="#a88058" stroke-width="3" opacity="0.5"/>')
            z(f'<ellipse cx="{cx}" cy="300" rx="138" ry="152" fill="none" stroke="#3a2412" stroke-width="10" opacity="0.7"/>')
        z('<path d="M320 150 L300 300 L340 300 Z" fill="#f6e6c4" opacity="0.8"/>')
    z(f'<path d="{cab}" fill="{z.lin((80, 0), (560, 0), [(0, "#ffffff", 0.12), (0.5, "#000000", 0), (1, "#000000", 0.35)])}"/></g>')
    if not espalda:
        for s in (-1, 1):
            cx = 320 + s * 110
            if ojos == "abiertos":
                z(f'<circle cx="{cx}" cy="300" r="62" fill="#1a1208"/>',
                  f'<circle cx="{cx}" cy="300" r="56" fill="{z.rad((cx - 12, 288), 60, [(0, "#ffd860"), (0.6, "#ff9a1e"), (1, "#c85a08")])}"/>',
                  f'<circle cx="{cx}" cy="300" r="30" fill="#0a0604"/>',
                  f'<circle cx="{cx - 16}" cy="282" r="11" fill="#ffffff"/><circle cx="{cx + 14}" cy="316" r="5" fill="#ffffff" opacity="0.7"/>',
                  f'<path d="M{cx - 64} 280 Q{cx} 226 {cx + 64} 280" stroke="#3a2412" stroke-width="8" fill="none" opacity="0.6"/>')
            else:
                z(f'<path d="M{cx - 60} 300 Q{cx} 330 {cx + 60} 300" stroke="#3a2412" stroke-width="9" fill="none" stroke-linecap="round"/>',
                  f'<path d="M{cx - 60} 296 Q{cx} 250 {cx + 60} 296 Q{cx} 326 {cx - 60} 296 Z" fill="#b08a5a"/>')
        z('<path d="M300 330 Q320 300 340 330 L328 400 Q320 412 312 400 Z" fill="#2a2420"/>',
          '<path d="M306 335 Q320 318 330 334" stroke="#8a8078" stroke-width="4" fill="none"/>')
    z.guardar(textura=True)
    return _a(n)


def rama(n="rama"):
    """Rama gruesa horizontal (1200×220) con corteza y musgo; la parte de arriba a y≈60."""
    z = Lz(n, 1200, 220, **LUNA)
    d = "M0 70 Q300 50 600 62 Q900 70 1200 52 L1200 150 Q900 170 600 156 Q300 150 0 170 Z"
    z(f'<path d="{d}" fill="{z.lin((0, 50), (0, 170), [(0, "#8a6a4a"), (0.5, "#5a3e28"), (1, "#2a1c10")])}"/>')
    r = random.Random(4)
    for _ in range(40):
        x = r.uniform(0, 1200)
        z(f'<path d="M{F(x)} {F(r.uniform(70, 90))} q{F(r.uniform(30, 80))} {F(r.uniform(-4, 4))} {F(r.uniform(60, 140))} {F(r.uniform(-3, 3))}" stroke="#2a1c10" stroke-width="3" fill="none" opacity="0.5"/>')
    for _ in range(14):
        x = r.uniform(0, 1200)
        z(f'<ellipse cx="{F(x)}" cy="62" rx="{F(r.uniform(20, 50))}" ry="10" fill="#5a7a3a" opacity="0.7"/>')
    z('<path d="M0 72 Q300 52 600 64 Q900 72 1200 54" stroke="#cfe4ff" stroke-width="5" fill="none" opacity="0.4"/>')
    z.guardar(textura=True)
    return _a(n)


def ojo_buho_corte(n="ojo_buho_corte"):
    """Ojo de búho en corte (760×520), mismo dibujo que `corte_ojo` pero alargado como un tubo y con el anillo de hueso
    (anillo esclerótico) alrededor. La córnea a la izquierda."""
    w, h = 760, 520
    z = Lz(n, w, h, **SALA)
    tubo = "M120 150 Q120 120 160 118 L330 130 Q420 60 560 60 Q700 80 720 260 Q700 440 560 460 Q420 460 330 390 L160 402 Q120 400 120 370 Z"
    z(f'<path d="{tubo}" fill="#f6eee6"/>')
    z(f'<path d="M140 165 L330 152 Q420 90 560 88 Q680 104 694 260 Q680 416 560 432 Q420 430 330 368 L140 355 Z" fill="{z.rad((480, 260), 300, [(0, "#1a1a30"), (1, "#2a2440")])}"/>')
    # retina rosa al fondo
    z('<path d="M560 92 Q680 108 692 260 Q680 412 560 428" stroke="#ff6a90" stroke-width="16" fill="none"/>')
    for k in range(22):
        a = math.radians(-70 + k * 140 / 21)
        x, y = 560 + 128 * math.cos(a), 260 + 168 * math.sin(a)
        z(f'<path d="M{F(x)} {F(y)} l{F(-14 * math.cos(a))} {F(-14 * math.sin(a))}" stroke="#ff9ab4" stroke-width="3"/>')
    # anillo de hueso (placas)
    for s in (-1, 1):
        for k in range(5):
            x0 = 170 + k * 34
            y0 = 260 + s * (118 + k * 4)
            z(f'<rect x="{x0}" y="{F(y0 - 13)}" width="30" height="26" rx="5" fill="{z.lin((0, y0 - 13), (0, y0 + 13), [(0, "#fffaf0"), (1, "#d8c8a8")])}" stroke="#b8a888" stroke-width="2"/>')
    # cristalino, córnea, nervio
    z(f'<ellipse cx="190" cy="260" rx="44" ry="96" fill="{z.rad((180, 240), 100, [(0, "#ffffff"), (0.6, "#cfe4f0"), (1, "#8ab0c8")])}"/>',
      '<path d="M120 170 Q70 260 120 350" stroke="#bfe4f6" stroke-width="12" fill="none" opacity="0.8"/>',
      '<path d="M128 190 L128 330" stroke="#3a8a5a" stroke-width="14"/>',
      f'<path d="M700 240 L760 236 L760 284 L700 280 Z" fill="{z.lin((700, 0), (760, 0), [(0, "#e8b830"), (1, "#c89a20")])}"/>')
    z.guardar(textura=True)
    return _a(n)


def buho_rayos(n="buho_rayos"):
    """Rayos X de la cabeza del búho (640×560): cráneo en azul hielo y los dos ojos-tubo dentro, con su anillo de hueso."""
    w, h = 640, 560
    z = Lz(n, w, h, **NOCHE)
    cab = "M320 90 Q520 90 560 260 Q590 420 470 520 Q400 560 320 560 Q240 560 170 520 Q50 420 80 260 Q120 90 320 90 Z"
    z(f'<path d="{cab}" fill="#0e2a4a" opacity="0.85"/>',
      f'<path d="{cab}" fill="none" stroke="#7fd8ff" stroke-width="6" opacity="0.6"/>')
    craneo = "M320 150 Q470 150 500 280 Q510 380 420 440 Q370 470 320 470 Q270 470 220 440 Q130 380 140 280 Q170 150 320 150 Z"
    z(f'<path d="{craneo}" fill="#cfefff" opacity="0.25"/>', f'<path d="{craneo}" fill="none" stroke="#e8f8ff" stroke-width="8" opacity="0.8"/>')
    for s in (-1, 1):
        cx = 320 + s * 105
        z(f'<path d="M{cx - 70} 240 L{cx + 70} 240 L{cx + 50} 380 L{cx - 50} 380 Z" fill="#2ff3ff" opacity="0.18"/>',
          f'<ellipse cx="{cx}" cy="240" rx="70" ry="22" fill="none" stroke="#2ff3ff" stroke-width="7"/>',
          f'<path d="M{cx - 70} 240 L{cx - 50} 380 M{cx + 70} 240 L{cx + 50} 380" stroke="#2ff3ff" stroke-width="7"/>',
          f'<ellipse cx="{cx}" cy="380" rx="50" ry="16" fill="#2ff3ff" opacity="0.6"/>')
        for k in range(8):
            a = math.radians(k * 45)
            z(f'<circle cx="{F(cx + 72 * math.cos(a))}" cy="{F(240 + 24 * math.sin(a))}" r="7" fill="#ffffff" opacity="0.9"/>')
    z('<path d="M320 300 L300 420 L340 420 Z" fill="#e8f8ff" opacity="0.4"/>')
    z.guardar(textura=False)
    return _a(n)


def vertebra(n, hueco):
    """Corte del hueso del cuello por donde pasa la arteria (640×560): bloque de hueso con un túnel; dentro, la arteria roja
    (radio 46). hueco = radio del túnel / radio de la arteria (búho ≈3,2: unas diez veces más área; humano ≈1,05).
    En el búho el hueco lleva burbujas de aire alrededor de la arteria."""
    w, h = 640, 560
    z = Lz(n, w, h, **SALA)
    r = random.Random(8)
    sombra_suelo(z, 320, 530, 260, 18, op=0.3)
    z(f'<rect x="40" y="40" width="560" height="470" rx="70" fill="{z.lin((40, 40), (600, 510), [(0, "#fffaf0"), (0.55, "#ece0c8"), (1, "#b8a888")])}"/>')
    for _ in range(90):   # hueso esponjoso
        x, y = r.uniform(70, 570), r.uniform(70, 480)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(3, 9))}" fill="#c8b898" opacity="0.45"/>')
    R = 46 * hueco
    z(f'<circle cx="320" cy="275" r="{F(R + 10)}" fill="#d8c8a8"/>',
      f'<circle cx="320" cy="275" r="{F(R)}" fill="{z.rad((320, 275), R, [(0, "#3a2a2a"), (1, "#1a1010")])}"/>')
    if hueco > 1.5:
        z(f'<circle cx="320" cy="275" r="{F(R * 0.95)}" fill="#bfe8ff" opacity="0.22"/>')
        for _ in range(16):
            a = r.uniform(0, 6.283)
            rr = r.uniform(60, R - 18)
            s = r.uniform(10, 20)
            z(f'<circle cx="{F(320 + rr * math.cos(a))}" cy="{F(275 + rr * math.sin(a))}" r="{F(s)}" fill="#cfefff" opacity="0.45"/>'
              f'<circle cx="{F(320 + rr * math.cos(a) - s * 0.3)}" cy="{F(275 + rr * math.sin(a) - s * 0.3)}" r="{F(s * 0.3)}" fill="#ffffff" opacity="0.8"/>')
    z(f'<circle cx="320" cy="275" r="46" fill="{z.rad((305, 260), 50, [(0, "#ff7a7a"), (0.6, "#d8262a"), (1, "#7a0e12")])}"/>',
      '<circle cx="320" cy="275" r="20" fill="#5a080c"/><path d="M290 250 Q305 236 325 236" stroke="#ffc0c0" stroke-width="6" fill="none" stroke-linecap="round"/>',
      '<path d="M90 70 L550 70" stroke="#ffffff" stroke-width="10" opacity="0.6" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def cuello(n, num, alto):
    """Columna del cuello de perfil (380×alto): `num` vértebras apiladas en S, con la arteria roja que baja por su lado."""
    w, h = 380, alto
    z = Lz(n, w, h, **SALA)
    paso = (h - 60) / num
    pts = []
    for k in range(num):
        t = k / max(1, num - 1)
        x = 190 + 60 * math.sin(t * math.pi * 1.6)
        y = 40 + k * paso + paso / 2
        pts.append((x, y))
    d = "M" + " L".join(f"{F(x + 52)} {F(y)}" for x, y in pts)
    z(f'<path d="{d}" stroke="#c8262a" stroke-width="12" fill="none" stroke-linecap="round"/>')
    for x, y in pts:
        hh = paso * 0.78
        z(f'<rect x="{F(x - 55)}" y="{F(y - hh / 2)}" width="110" height="{F(hh)}" rx="{F(hh * 0.3)}" fill="{z.lin((x - 55, 0), (x + 55, 0), [(0, "#fffaf0"), (0.6, "#e8dcc4"), (1, "#b8a888")])}"/>',
          f'<path d="M{F(x - 45)} {F(y - hh / 2 + 6)} L{F(x + 30)} {F(y - hh / 2 + 6)}" stroke="#ffffff" stroke-width="4" opacity="0.7"/>',
          f'<path d="M{F(x - 55)} {F(y)} l-34 -8" stroke="#e8dcc4" stroke-width="16" stroke-linecap="round"/>')
    z(f'<path d="{d}" stroke="#ff5a5a" stroke-width="4" fill="none" opacity="0.7" transform="translate(-3 -2)"/>')
    z.guardar(textura=True)
    return _a(n)


def arteria_deposito(n="arteria_deposito"):
    """Arteria que sube y se ensancha en un depósito de sangre bajo la cabeza (520×1000); arriba, más fina, sigue al cerebro."""
    w, h = 520, 1000
    z = Lz(n, w, h, **SALA)
    d = ("M235 1000 L235 640 Q235 600 200 560 Q120 470 150 370 Q180 280 240 260 L245 0 L275 0 L280 260 "
         "Q340 280 370 370 Q400 470 320 560 Q285 600 285 640 L285 1000 Z")
    z(f'<path d="{d}" fill="{z.lin((150, 0), (370, 0), [(0, "#7a0e12"), (0.35, "#e0353a"), (0.7, "#b01c22"), (1, "#5a080c")])}"/>')
    z('<path d="M248 990 L248 640 Q248 600 214 560 Q140 470 168 370 Q192 300 246 274" stroke="#ff9a9a" stroke-width="10" fill="none" opacity="0.6" stroke-linecap="round"/>')
    r = random.Random(5)
    for _ in range(26):   # glóbulos dentro del depósito
        x, y = r.uniform(190, 330), r.uniform(330, 540)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="13" ry="9" fill="#ff6a6a" opacity="0.6"/><ellipse cx="{F(x)}" cy="{F(y)}" rx="5" ry="3" fill="#a01418" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def jeringa(n="jeringa"):
    """Jeringa con tinte azul (900×220), aguja a la derecha."""
    z = Lz(n, 900, 220, **SALA)
    z('<rect x="40" y="96" width="120" height="28" rx="6" fill="#d8dce4"/><rect x="20" y="70" width="30" height="80" rx="8" fill="#b8bcc8"/>',
      '<rect x="160" y="60" width="480" height="100" rx="20" fill="#e8f4ff" opacity="0.6" stroke="#9ab0c8" stroke-width="6"/>',
      f'<rect x="300" y="72" width="330" height="76" rx="12" fill="{z.lin((0, 72), (0, 148), [(0, "#5ac8ff"), (1, "#1a6ad8")])}"/>',
      '<rect x="170" y="70" width="130" height="80" rx="10" fill="#4a505a"/>',
      '<path d="M640 92 L700 100 L700 120 L640 128 Z" fill="#b8bcc8"/><path d="M700 108 L890 110 L700 112 Z" fill="#8a909a" stroke="#c8ccd4" stroke-width="3"/>',
      '<path d="M200 78 L620 78" stroke="#ffffff" stroke-width="8" opacity="0.7" stroke-linecap="round"/>')
    for k in range(6):
        z(f'<path d="M{340 + k * 50} 60 L{340 + k * 50} 80" stroke="#4a6a8a" stroke-width="4"/>')
    z.guardar(textura=False)
    return _a(n)


def escaner(n="escaner"):
    """Escáner médico (TAC) de anillo con camilla (1000×760); el hueco del anillo centrado en (500, 330)."""
    z = Lz(n, 1000, 760, **SALA)
    sombra_suelo(z, 500, 740, 430, 22, op=0.35)
    z(f'<path d="M180 330 A320 320 0 1 1 820 330 L820 700 L180 700 Z" fill="{z.lin((180, 0), (820, 0), [(0, "#f6f8fb"), (0.6, "#dfe4ec"), (1, "#9aa2b0")])}"/>',
      f'<circle cx="500" cy="330" r="190" fill="{z.rad((500, 330), 190, [(0, "#2a3448"), (1, "#0e1420")])}"/>',
      '<circle cx="500" cy="330" r="190" fill="none" stroke="#2ff3ff" stroke-width="8" opacity="0.7"/>',
      '<circle cx="500" cy="330" r="230" fill="none" stroke="#c8ced8" stroke-width="10"/>',
      '<rect x="420" y="80" width="160" height="16" rx="8" fill="#2ff3ff" opacity="0.8"/>',
      '<path d="M220 300 A290 290 0 0 1 400 70" stroke="#ffffff" stroke-width="16" fill="none" opacity="0.7" stroke-linecap="round"/>')
    z(f'<path d="M0 470 L1000 450 L1000 500 L0 520 Z" fill="{z.lin((0, 450), (0, 520), [(0, "#e8eef6"), (1, "#8a94a4")])}"/>',
      '<rect x="80" y="520" width="60" height="200" fill="#6a7484"/><rect x="860" y="500" width="60" height="220" fill="#6a7484"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_bosque_noche(L, sem=1304):
    """Bosque de noche con luna llena: troncos en capas (lejos azulados y con bruma, cerca casi negros); suelo a y≈1500."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#060a1e"), (0.5, "#12204a"), (0.8, "#1a2a48"), (1, "#080c14"))))
    for _ in range(220):
        L.add(f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, 900):.0f}" r="{r.uniform(0.6, 1.8):.1f}" fill="#ffffff" opacity="{r.uniform(0.3, 0.9):.2f}"/>')
    L.add(L.luz(760, 420, 380, 380, "#cfe4ff", 0.7), '<circle cx="760" cy="420" r="110" fill="#f2f6ff"/>',
          '<circle cx="725" cy="395" r="22" fill="#d8e0f0"/><circle cx="790" cy="455" r="14" fill="#d8e0f0"/><circle cx="800" cy="380" r="10" fill="#d8e0f0"/>')
    for capa, (n_, col, op, wmin, wmax) in enumerate(((12, "#243a62", 0.7, 30, 60), (9, "#162640", 0.85, 50, 90), (6, "#0a1220", 1.0, 80, 140))):
        for _ in range(n_):
            x = r.uniform(-60, w + 60)
            if capa > 0 and 560 < x < 960:
                x = r.choice((r.uniform(-60, 520), r.uniform(1000, w + 60)))
            ww = r.uniform(wmin, wmax)
            L.add(f'<path d="M{x - ww / 2:.0f} {h} L{x - ww * 0.35:.0f} -20 L{x + ww * 0.35:.0f} -20 L{x + ww / 2:.0f} {h} Z" fill="{col}" opacity="{op}"/>')
            if capa < 2:
                L.add(f'<path d="M{x + ww * 0.3:.0f} -20 L{x + ww * 0.45:.0f} {h}" stroke="#9fc4ff" stroke-width="3" opacity="0.25"/>')
        L.add(L.bruma(900 + capa * 200, 260, "#5a7ab0", 0.18))
    L.add(f'<path d="M-20 1500 Q300 1470 600 1490 Q860 1470 1100 1490 L1100 {h} L-20 {h} Z" fill="{L.lg((0, "#1a2a2a"), (1, "#05080a"))}"/>')
    for _ in range(60):
        x = r.uniform(-20, w)
        L.add(f'<path d="M{x:.0f} 1500 l{r.uniform(-8, 8):.0f} {-r.uniform(20, 50):.0f}" stroke="#2a4a3a" stroke-width="4" opacity="0.8"/>')
    L.add(L.oscuridad(540, 1000, 900, 1300, "#02040a", 0.6, 0.0, 0.3))
    return {}


# =========================================================================== 03 · el tenedor
def tenedor(n, dientes=2, oro=True):
    """Tenedor vertical (240×1000), dientes arriba: el de oro bizantino de dos dientes o uno moderno de plata de cuatro."""
    w, h = 240, 1000
    z = Lz(n, w, h, **VELA)
    c = [(0, "#8a5a10"), (0.3, "#f6d470"), (0.5, "#fff4c0"), (0.75, "#d8a030"), (1, "#7a4a08")] if oro else \
        [(0, "#6a7280"), (0.3, "#e8ecf2"), (0.5, "#ffffff"), (0.75, "#b8c0cc"), (1, "#5a6270")]
    g = z.lin((60, 0), (180, 0), c)
    if dientes == 2:
        z(f'<path d="M80 30 Q84 20 92 30 L96 330 Q100 360 120 372 Q140 360 144 330 L148 30 Q156 20 160 30 L164 340 Q160 400 132 420 L130 470 L110 470 L108 420 Q80 400 76 340 Z" fill="{g}"/>')
    else:
        xs = (58, 98, 138, 178)
        d = ""
        for x in xs:
            d += f'<path d="M{x} 40 Q{x + 2} 30 {x + 6} 40 L{x + 8} 300 L{x - 2} 300 Z" fill="{g}"/>'
        z(d, f'<path d="M50 290 L196 290 Q196 400 140 430 L134 470 L106 470 L100 430 Q44 400 50 290 Z" fill="{g}"/>')
    z(f'<path d="M104 460 L136 460 Q160 700 150 960 Q120 990 90 960 Q80 700 104 460 Z" fill="{g}"/>',
      '<path d="M112 480 Q100 700 104 950" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.7"/>')
    if oro:   # adornos y piedra en el mango
        z('<ellipse cx="120" cy="820" rx="22" ry="30" fill="#b8202a"/><ellipse cx="114" cy="810" rx="7" ry="10" fill="#ff8a8a"/>',
          '<path d="M100 560 Q120 580 140 560 M100 620 Q120 640 140 620 M100 680 Q120 700 140 680" stroke="#7a4a08" stroke-width="4" fill="none"/>')
        for y in (760, 880):
            z(f'<circle cx="120" cy="{y}" r="9" fill="#ffffff"/>')
    z.guardar(textura=False)
    return _a(n)


def cuchillo(n="cuchillo"):
    """Cuchillo medieval de hoja ancha (220×1000), punta arriba, mango de madera."""
    w, h = 220, 1000
    z = Lz(n, w, h, **VELA)
    z(f'<path d="M110 20 Q170 200 160 560 L70 560 Q60 300 110 20 Z" fill="{z.lin((60, 0), (170, 0), [(0, "#5a626e"), (0.4, "#e8ecf2"), (1, "#8a929e")])}"/>',
      '<path d="M108 60 Q90 300 96 540" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.7"/>',
      '<rect x="50" y="556" width="130" height="30" rx="8" fill="#6a5030"/>',
      f'<path d="M78 586 L152 586 L148 960 Q115 990 82 960 Z" fill="{z.lin((78, 0), (152, 0), [(0, "#3a2412"), (0.5, "#8a5a30"), (1, "#3a2412")])}"/>')
    for y in (680, 800, 900):
        z(f'<circle cx="115" cy="{y}" r="8" fill="#c8b8a0"/>')
    z.guardar(textura=True)
    return _a(n)


def muslo(n="muslo"):
    """Muslo de ave asado (560×320), hueso a la derecha."""
    z = Lz(n, 560, 320, **VELA)
    z(f'<path d="M60 160 Q60 50 200 40 Q320 40 380 130 L430 150 L430 190 L380 200 Q320 290 200 290 Q60 280 60 160 Z" fill="{z.rad((180, 120), 260, [(0, "#f0b060"), (0.5, "#c06a20"), (1, "#6a300a")])}"/>',
      '<path d="M110 100 Q180 60 280 80" stroke="#ffe0a0" stroke-width="12" fill="none" opacity="0.6" stroke-linecap="round"/>',
      '<rect x="420" y="150" width="80" height="34" rx="12" fill="#f6eee0"/><circle cx="505" cy="152" r="24" fill="#f6eee0"/><circle cx="505" cy="186" r="24" fill="#f6eee0"/>')
    r = random.Random(3)
    for _ in range(30):
        z(f'<circle cx="{F(r.uniform(90, 360))}" cy="{F(r.uniform(70, 260))}" r="{F(r.uniform(2, 5))}" fill="#5a2a08" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def mesa_banquete(n="mesa_banquete"):
    """Mesa de banquete medieval (1200×520) con mantel, panes, copas, fruta y un ave asada; tablero a y≈170."""
    w, h = 1200, 520
    z = Lz(n, w, h, **VELA)
    sombra_suelo(z, 600, 500, 560, 22, op=0.4)
    z(f'<rect x="40" y="170" width="1120" height="300" fill="{z.lin((0, 170), (0, 470), [(0, "#f6eee0"), (0.2, "#e8dcc4"), (1, "#a89878")])}"/>',
      '<path d="M40 170 L1160 170" stroke="#ffffff" stroke-width="8" opacity="0.7"/>')
    for x in range(80, 1160, 90):
        z(f'<path d="M{x} 180 Q{x + 10} 330 {x - 6} 470" stroke="#a89878" stroke-width="4" fill="none" opacity="0.5"/>')
    z(f'<ellipse cx="600" cy="150" rx="200" ry="40" fill="{z.lin((0, 110), (0, 190), [(0, "#e8ecf2"), (1, "#8a929e")])}"/>',
      f'<path d="M460 140 Q470 40 600 30 Q730 40 740 140 Z" fill="{z.rad((560, 70), 180, [(0, "#f6c070"), (0.5, "#c06a20"), (1, "#6a300a")])}"/>',
      '<path d="M500 90 Q560 50 640 56" stroke="#ffe0a0" stroke-width="10" fill="none" opacity="0.6"/>')
    for x in (180, 1000):   # panes
        z(f'<ellipse cx="{x}" cy="150" rx="80" ry="40" fill="{z.rad((x - 20, 135), 90, [(0, "#f0c070"), (1, "#a0601e")])}"/>',
          f'<path d="M{x - 40} 140 L{x - 20} 124 M{x} 140 L{x + 20} 124 M{x + 40} 140 L{x + 60} 128" stroke="#7a4010" stroke-width="5"/>')
    for x in (340, 860):   # copas
        z(f'<path d="M{x - 40} 40 L{x + 40} 40 Q{x + 40} 110 {x + 6} 120 L{x + 6} 150 L{x + 30} 166 L{x - 30} 166 L{x - 6} 150 L{x - 6} 120 Q{x - 40} 110 {x - 40} 40 Z" '
          f'fill="{z.lin((x - 40, 0), (x + 40, 0), [(0, "#8a5a10"), (0.4, "#f6d470"), (1, "#8a5a10")])}"/>',
          f'<path d="M{x - 34} 52 L{x + 34} 52 Q{x + 32} 90 {x} 100 Q{x - 32} 90 {x - 34} 52 Z" fill="#7a1028"/>')
    for x, c in ((440, "#7a2a8a"), (470, "#9a3aaa"), (760, "#d83a2a"), (730, "#e8a020")):
        z(f'<circle cx="{x}" cy="160" r="20" fill="{c}"/><circle cx="{x - 6}" cy="154" r="6" fill="#ffffff" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


NOBLE = _pj(nombre="noble", fem=True, peinado="melena", pelo="#1e140c", top=mat("#6a1a5a", "#a03a8a", "#3a0a30"), prenda="jersey",
            pant=mat("#3a0a30"), edad=20, piel=PIEL2, iris="#2a1a10", labio="#a04a4a")
RELIGIOSO = _pj(nombre="relig", peinado="calvo", pelo="#6a5a4a", top=mat("#5a4430", "#7a6248", "#2e2216"), prenda="jersey",
                pant=mat("#5a4430"), edad=60, piel=PIEL4, iris="#3a2a1a")
VIAJERO = _pj(nombre="viaj", peinado="corto", pelo="#4a2e18", barba="#4a2e18", top=mat("#2a2a3a", "#4a4a5e", "#14141c"), prenda="jersey",
              pant=mat("#2a2a3a"), edad=30, piel=PIEL4, iris="#4a6a8a")
BURLON1 = _pj(nombre="burl1", peinado="peinado60", pelo="#8a5a2a", top=mat("#7a2a1e", "#a84a3a", "#3a120c"), prenda="jersey",
              pant=mat("#3a120c"), edad=40, piel=PIEL4)
BURLON2 = _pj(nombre="burl2", fem=True, peinado="mono", pelo="#c08a4a", top=mat("#2a4a3a", "#4a7a5e", "#12241a"), prenda="jersey",
              pant=mat("#12241a"), edad=34, piel=PIEL4, iris="#3d6a5a")


def _corona():
    """Corona bizantina con perlas y colgantes (coordenadas del busto 900×900) y manto con cuello de pedrería."""
    s = ('<path d="M330 215 L330 140 Q450 112 570 140 L570 215 Q450 196 330 215 Z" fill="#e8b830"/>'
         '<path d="M330 150 Q450 122 570 150" stroke="#fff4b0" stroke-width="7" fill="none" opacity="0.8"/>'
         '<path d="M330 205 Q450 186 570 205" stroke="#8a5a10" stroke-width="5" fill="none"/>')
    for k, x in enumerate(range(345, 570, 32)):
        s += f'<circle cx="{x}" cy="{166 if k % 2 else 178}" r="{11 if k % 2 else 8}" fill="{"#b8202a" if k % 2 else "#2a6ad8"}"/>'
        s += f'<circle cx="{x}" cy="132" r="7" fill="#fffaf0"/>'
    for x in (336, 564):   # colgantes de perlas
        for j in range(6):
            s += f'<circle cx="{x}" cy="{226 + j * 20}" r="8" fill="#fffaf0" stroke="#d8c8a8" stroke-width="2"/>'
    s += '<path d="M250 740 Q450 840 650 740 L650 790 Q450 890 250 790 Z" fill="#e8b830"/>'
    for k in range(9):
        x = 280 + k * 42
        s += f'<circle cx="{x}" cy="{F(770 + 46 * math.sin(math.pi * (k + 0.5) / 9))}" r="10" fill="{"#2a6ad8" if k % 2 else "#b8202a"}"/>'
    return s


def _capucha():
    """Cordón al cuello con una cruz de madera sobre el hábito (coordenadas del busto 900×900)."""
    return ('<path d="M370 640 Q450 760 530 640" stroke="#e8dcc0" stroke-width="6" fill="none"/>'
            '<rect x="436" y="730" width="28" height="110" rx="4" fill="#8a5a2a"/><rect x="405" y="760" width="90" height="26" rx="4" fill="#8a5a2a"/>'
            '<path d="M442 736 L442 834 M410 766 L488 766" stroke="#c08a50" stroke-width="5" opacity="0.7"/>')


def _gorguera():
    """Gorguera blanca de 1600 al cuello y sombrero de ala con pluma (coordenadas del busto 900×900)."""
    s = ''
    for k in range(13):
        a = math.pi * k / 12
        x = 450 + 150 * math.cos(a)
        s += f'<ellipse cx="{F(x)}" cy="{F(640 + 30 * math.sin(a))}" rx="34" ry="44" fill="#fbf8f0" stroke="#c8c0b0" stroke-width="3"/>'
    s += ('<ellipse cx="450" cy="190" rx="230" ry="44" fill="#1e1e26"/>'
          '<path d="M330 190 Q330 70 450 66 Q570 70 570 190 Z" fill="#26262e"/>'
          '<path d="M330 172 L570 172" stroke="#8a6a30" stroke-width="14"/>'
          '<path d="M540 160 Q640 60 700 80 Q630 110 560 176 Z" fill="#e8e0d0"/>')
    return s


def personas():
    _a(busto("noble0", NOBLE, "sonrisa", ang=-4, luz=VELA))
    _encima("noble0", "noble", _corona())
    _a(busto("noble_come0", NOBLE, "habla", ang=3, luz=VELA))
    _encima("noble_come0", "noble_come", _corona())
    _a(busto("religioso0", RELIGIOSO, "entrecierra", ang=4, luz=VELA))
    _encima("religioso0", "religioso", _capucha())
    _a(busto("religioso_habla0", RELIGIOSO, "habla", ang=-3, luz=VELA))
    _encima("religioso_habla0", "religioso_habla", _capucha())
    _a(busto("viajero0", VIAJERO, "sorpresa", ang=-3, luz=SALA))
    _encima("viajero0", "viajero", _gorguera())
    _a(busto("burlon_1", BURLON1, "rie", ang=5, luz=SALA))
    _a(busto("burlon_2", BURLON2, "rie", ang=-5, luz=SALA))
    _a(busto("persona_gira", VOLS[0], "agobio", ang=12, luz=SALA))


def mano_dedos(n="mano_dedos"):
    """Mano abierta con los dedos hacia arriba (520×640), palma de frente: «los tenedores de Dios»."""
    z = Lz(n, 520, 640, **VELA)
    mano_plana(z, (250, 610), 180, 820, PIEL2, abre=7, dorso=False, pulgar=1)
    z.guardar(textura=True)
    return _a(n)


def bg_venecia(L, sem=1305):
    """Canal de Venecia medieval al atardecer: palacios de piedra con arcos a los lados, agua verdosa con reflejos;
    agua a y≈1300."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#3a5a9a"), (0.35, "#e8a070"), (0.55, "#f6d0a0"), (1, "#f6d0a0")), h=1320))
    L.add(L.luz(540, 900, 500, 300, "#fff0c8", 0.8))
    cols = ["#d8a878", "#c88a6a", "#e8c8a0", "#b87a5a", "#d0b090"]
    for lado in (-1, 1):
        x = 0 if lado < 0 else w
        for k in range(4):
            ancho = 260 - k * 40
            top = 300 + k * 140
            x0 = (x if lado < 0 else x - ancho) + (k * 70 * -lado if False else 0)
            x0 = k * 60 if lado < 0 else w - k * 60 - ancho
            c = cols[(k + (lado > 0)) % len(cols)]
            L.add(f'<rect x="{x0}" y="{top}" width="{ancho}" height="{1320 - top}" fill="{c}"/>',
                  f'<rect x="{x0}" y="{top}" width="{ancho}" height="18" fill="#8a5a3a"/>')
            for fy in range(top + 60, 1240, 130):
                for fx in range(x0 + 24, x0 + ancho - 40, 64):
                    L.add(f'<path d="M{fx} {fy + 70} L{fx} {fy + 20} Q{fx + 18} {fy} {fx + 36} {fy + 20} L{fx + 36} {fy + 70} Z" fill="#3a2418" opacity="0.85"/>')
            L.add(f'<rect x="{x0}" y="{top}" width="{ancho}" height="{1320 - top}" fill="#1a0a14" opacity="{0.08 + k * 0.07:.2f}"/>')
    L.add(L.bruma(1100, 260, "#ffe0b8", 0.35))
    L.add(L.rect(L.lg((0, "#3a7a7a"), (0.4, "#2a5a60"), (1, "#0e2428")), y=1300, h=h - 1300))
    for _ in range(80):
        x, y = r.uniform(-40, w), r.uniform(1310, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} q30 -5 60 0" stroke="{r.choice(("#f6d0a0", "#8ad0c8"))}" stroke-width="3" fill="none" opacity="{r.uniform(0.25, 0.6):.2f}"/>')
    for x in (180, 900):   # postes de amarre
        L.add(f'<rect x="{x}" y="1180" width="22" height="300" fill="#5a3a24"/><rect x="{x}" y="1200" width="22" height="20" fill="#c8402a"/><rect x="{x}" y="1240" width="22" height="20" fill="#c8402a"/>')
    L.add(L.oscuridad(540, 1000, 900, 1300, "#1a0a10", 0.5, 0.0, 0.25))
    return {}


def bg_salon(L, sem=1306):
    """Salón de banquetes medieval: muro de piedra con arcos, antorchas encendidas y tapices sin letras; suelo a y≈1450."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#2a1a12"), (0.6, "#4a3020"), (1, "#1a100a"))))
    for y in range(0, 1450, 70):   # sillares
        off = 0 if (y // 70) % 2 else 60
        for x in range(-60 + off, w, 120):
            L.add(f'<rect x="{x + 3}" y="{y + 3}" width="114" height="64" rx="4" fill="{r.choice(("#5a3c28", "#4e3424", "#664430"))}" opacity="0.9"/>')
    for x in (200, 880):   # arcos
        L.add(f'<path d="M{x - 130} 1450 L{x - 130} 700 Q{x} 520 {x + 130} 700 L{x + 130} 1450 Z" fill="#140a06"/>')
    L.add(f'<rect x="420" y="420" width="240" height="560" fill="{L.lg((0, "#8a1a2a"), (1, "#4a0a14"))}"/>',
          '<path d="M420 980 L460 1030 L500 980 L540 1030 L580 980 L620 1030 L660 980" fill="#8a1a2a"/>',
          '<circle cx="540" cy="640" r="70" fill="none" stroke="#e8b830" stroke-width="12"/><path d="M540 580 L540 700 M480 640 L600 640" stroke="#e8b830" stroke-width="10"/>')
    for x in (360, 720):   # antorchas
        L.add(f'<rect x="{x - 8}" y="620" width="16" height="120" fill="#3a2412"/>',
              f'<path d="M{x} 560 Q{x + 30} 600 {x + 14} 630 L{x - 14} 630 Q{x - 30} 600 {x} 560 Z" fill="#ffb02e"/>',
              f'<path d="M{x} 585 Q{x + 14} 606 {x + 6} 626 L{x - 6} 626 Q{x - 14} 606 {x} 585 Z" fill="#fff0a0"/>')
        L.add(L.luz(x, 600, 360, 360, "#ffb060", 0.6))
    L.add(f'<rect x="0" y="1450" width="{w}" height="{h - 1450}" fill="{L.lg((0, "#5a3a24"), (1, "#1a100a"))}"/>')
    L.add(L.oscuridad(540, 900, 900, 1300, "#0a0604", 0.6, 0.0, 0.3))
    return {}


def bg_comedor(L, sem=1307):
    """Comedor del siglo XVIII: paredes de paneles verdes con molduras doradas, ventana alta con cortinas, candelabro;
    suelo de madera a y≈1450."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#3a5a4a"), (1, "#22382e"))))
    for x in (60, 600):
        L.add(f'<rect x="{x}" y="300" width="420" height="1000" fill="none" stroke="#d8b860" stroke-width="10" opacity="0.8"/>',
              f'<rect x="{x + 30}" y="330" width="360" height="940" fill="#466a58" opacity="0.6"/>')
    L.add('<rect x="380" y="360" width="320" height="640" fill="#cfe4f0"/>',
          '<path d="M540 360 L540 1000 M380 680 L700 680" stroke="#e8dcc0" stroke-width="14"/>',
          f'<path d="M340 340 Q400 700 360 1040 L300 1040 L300 340 Z M740 340 Q680 700 720 1040 L780 1040 L780 340 Z" fill="{L.lg((0, "#a82a3a"), (1, "#5a0a1a"))}"/>')
    L.add(L.luz(540, 680, 420, 520, "#fff4dc", 0.5))
    L.add('<path d="M540 0 L540 160" stroke="#d8b860" stroke-width="6"/>',
          '<path d="M400 200 Q540 280 680 200" stroke="#d8b860" stroke-width="10" fill="none"/>')
    for x in (400, 470, 540, 610, 680):
        L.add(f'<rect x="{x - 6}" y="{150 if x == 540 else 170}" width="12" height="40" fill="#fffaf0"/><ellipse cx="{x}" cy="{140 if x == 540 else 160}" rx="7" ry="14" fill="#ffd060"/>')
    L.add(f'<rect x="0" y="1450" width="{w}" height="{h - 1450}" fill="{L.lg((0, "#8a5a30"), (1, "#3a2210"))}"/>')
    for x in range(0, w, 90):
        L.add(f'<path d="M{x} 1450 L{x - 60} {h}" stroke="#4a2e14" stroke-width="4" opacity="0.6"/>')
    L.add(L.oscuridad(540, 900, 950, 1300, "#0a0a06", 0.55, 0.0, 0.3))
    return {}


def mesa_moderna(n="mesa_moderna"):
    """Mesa puesta con mantel, plato, tenedor de cuatro dientes a la izquierda y cuchillo a la derecha (1100×420); tablero a y≈120."""
    w, h = 1100, 420
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 550, 400, 520, 18, op=0.35)
    z(f'<path d="M60 120 L1040 120 L1080 400 L20 400 Z" fill="{z.lin((0, 120), (0, 400), [(0, "#fffaf0"), (1, "#d8d0c0")])}"/>',
      f'<ellipse cx="550" cy="220" rx="230" ry="80" fill="{z.rad((520, 200), 240, [(0, "#ffffff"), (0.7, "#eef2f6"), (1, "#a8b0bc")])}"/>',
      '<ellipse cx="550" cy="220" rx="150" ry="50" fill="none" stroke="#c8d0dc" stroke-width="4"/>')
    for k in range(4):
        z(f'<path d="M{238 + k * 12} 150 L{240 + k * 12} 210" stroke="#a8b0bc" stroke-width="6" stroke-linecap="round"/>')
    z('<path d="M236 210 L282 210 L268 230 L266 330 L252 330 L250 230 Z" fill="#c8d0dc"/>',
      '<path d="M840 150 Q870 160 866 240 L866 330 L852 330 L852 240 Q830 200 840 150 Z" fill="#c8d0dc"/>')
    z.guardar(textura=True)
    return _a(n)


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # 01
    chorro_arena("chorro_arena_a", 1); chorro_arena("chorro_arena_b", 2)
    monton_arena(); grano_arena(); lupa()
    galaxia(); galaxia("galaxia_b", 12, 3, "#ffe8d0", "#ffb0d8")
    galaxia_eliptica("galaxia_el_a"); galaxia_eliptica("galaxia_el_b", "#cfe0ff", 5)
    # 02
    buho_cuerpo(); buho_cuerpo("buho_cuerpo_espalda", espalda=True)
    buho_cabeza(); buho_cabeza("buho_cabeza_cerrados", "cerrados"); buho_cabeza("buho_cabeza_espalda", espalda=True)
    rama(); ojo_buho_corte(); buho_rayos()
    vertebra("vertebra_buho", 3.2); vertebra("vertebra_humana", 1.05)
    cuello("cuello_buho", 14, 1300); cuello("cuello_humano", 7, 700)
    arteria_deposito(); jeringa(); escaner()
    # 03
    tenedor("tenedor_oro", 2, True); tenedor("tenedor_moderno", 4, False); cuchillo(); muslo(); mesa_banquete(); mesa_moderna()
    personas(); mano_dedos()
    fondos = ((bg_campo_profundo, "bg_campo_profundo"), (bg_desierto, "bg_desierto"), (bg_playa_noche, "bg_playa_noche"),
              (bg_bosque_noche, "bg_bosque_noche"), (L09.bg_laboratorio, "bg_laboratorio"), (bg_venecia, "bg_venecia"),
              (bg_salon, "bg_salon"), (bg_comedor, "bg_comedor"))
    for i, (f, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9970 + i * 13)
        f(L)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
