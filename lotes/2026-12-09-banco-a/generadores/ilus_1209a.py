"""Ilustraciones del lote 2026-12-09-banco-a (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12)
y añade solo las piezas nuevas: 01 la Gran Mancha Roja de Júpiter · 02 el corazón de la ballena azul · 03 la Gran Pirámide blanca.
Uso: python3 ilus_1209a.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, mix  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T03 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T03)
T25 = T03.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
NOCHE = dict(luz=(-0.4, -0.9), rim="#9fc4ff")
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


def _onda(y, x0, x1, amp, r, n=8):
    """Borde ondulado horizontal (para bandas de nubes)."""
    pts = []
    for k in range(n + 1):
        x = x0 + (x1 - x0) * k / n
        pts.append((x, y + r.uniform(-amp, amp)))
    d = f"M{F(pts[0][0])} {F(pts[0][1])}"
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        d += f" Q{F(xa + (xb - xa) * 0.5)} {F(ya + r.uniform(-amp, amp))} {F(xb)} {F(yb)}"
    return d, pts


def _banda(y0, y1, x0, x1, amp, r):
    d0, _ = _onda(y0, x0, x1, amp, r)
    d1, p1 = _onda(y1, x1, x0, amp, r)
    return d0 + " L" + d1[1:] + " Z"


# =========================================================================== 01 · la Gran Mancha Roja
BANDAS_J = [(0, 120, "#efe0c2"), (120, 175, "#b9784a"), (175, 230, "#f3e6cc"), (230, 300, "#c98a56"), (300, 345, "#e9cfa4"),
            (345, 420, "#f6ead2"), (420, 500, "#b06a3c"), (500, 560, "#e8c79a"), (560, 610, "#c08a5a"), (610, 690, "#eedcbc"), (690, 800, "#cfa478")]


def _espiral(cx, cy, a, brazos=4, R=1.0, color="#ffe2b8", op=0.55, w=10, sx=1.0, sy=0.62):
    out = f'<g transform="translate({F(cx)} {F(cy)}) scale({sx} {sy}) rotate({a})">'
    for b in range(brazos):
        pts = []
        for k in range(30):
            t = k / 29
            ang = math.radians(b * 360 / brazos + t * 300)
            rr = R * (18 + t * 330)
            pts.append((rr * math.cos(ang), rr * math.sin(ang)))
        d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts)
        out += f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="none" opacity="{op}" stroke-linecap="round"/>'
    return out + "</g>"


def jupiter_gms(n="jupiter_gms"):
    """Júpiter con sus bandas y la Gran Mancha Roja abajo a la derecha (800×800, radio 330)."""
    z = Lz(n, 800, 800, **SOL)
    R = 330
    cl = z.clip(f"M{400 - R} 400 A{R} {R} 0 1 0 {400 + R} 400 A{R} {R} 0 1 0 {400 - R} 400 Z")
    z(f'<circle cx="400" cy="400" r="{R + 40}" fill="{z.rad((400, 400), R + 40, [(0.8, "#e8c79a", 0.45), (1, "#e8c79a", 0)])}"/>',
      f'<circle cx="400" cy="400" r="{R}" fill="#e8d2ac"/><g clip-path="{cl}">')
    r = random.Random(5)
    for y0, y1, c in BANDAS_J:
        z(f'<path d="{_banda(y0, y1, 0, 800, 7, r)}" fill="{c}"/>')
    for _ in range(34):   # remolinos blancos en los bordes de las bandas
        y = r.choice((175, 230, 345, 420, 500, 560))
        x = r.uniform(60, 740)
        z(f'<ellipse cx="{F(x)}" cy="{F(y + r.uniform(-6, 6))}" rx="{F(r.uniform(8, 22))}" ry="{F(r.uniform(3, 7))}" fill="#fff8ea" opacity="{r.uniform(0.35, 0.7):.2f}"/>')
    for _ in range(14):
        y = r.uniform(100, 700)
        z(f'<path d="M{F(r.uniform(0, 500))} {F(y)} q60 -8 120 0 t120 0" stroke="#fff4e0" stroke-width="{F(r.uniform(2, 5))}" fill="none" opacity="0.35"/>')
    # la Gran Mancha Roja con su collar claro
    z('<ellipse cx="500" cy="520" rx="78" ry="48" fill="#f6e4c6"/>',
      f'<ellipse cx="500" cy="520" rx="64" ry="38" fill="{z.rad((490, 512), 66, [(0, "#f0905a"), (0.55, "#cf4a2a"), (1, "#8e2a16")])}"/>',
      _espiral(500, 520, 20, 3, 0.17, "#ffc49a", 0.6, 3, 1.0, 0.6),
      '<ellipse cx="488" cy="508" rx="24" ry="9" fill="#ffd0a8" opacity="0.5"/>')
    z(f'<circle cx="400" cy="400" r="{R}" fill="{z.rad((330, 320), R * 1.25, [(0, "#ffffff", 0.18), (0.55, "#000000", 0.0), (0.85, "#1a0a00", 0.35), (1, "#100500", 0.75)])}"/></g>',
      f'<path d="M150 250 Q220 130 360 95" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.35" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def mancha(n, a, sy=0.62):
    """Primer plano de la Gran Mancha Roja (900×620): óvalo rojo con collar claro y brazos en espiral girados `a` grados."""
    w, h = 900, 620
    z = Lz(n, w, h, **SOL)
    rx, ry = (400, 250) if sy < 0.8 else (320, 280)
    cl = z.clip(f"M{450 - rx} 310 A{rx} {ry} 0 1 0 {450 + rx} 310 A{rx} {ry} 0 1 0 {450 - rx} 310 Z")
    z(f'<ellipse cx="450" cy="310" rx="{rx + 30}" ry="{ry + 24}" fill="{z.rad((450, 310), rx + 30, [(0.78, "#fbeedc", 0.9), (1, "#fbeedc", 0)])}"/>',
      f'<ellipse cx="450" cy="310" rx="{rx}" ry="{ry}" fill="{z.rad((420, 280), rx * 1.05, [(0, "#f4a070"), (0.45, "#d0502c"), (0.8, "#a0301a"), (1, "#6a1e10")])}"/>',
      f'<g clip-path="{cl}">',
      _espiral(450, 310, a, 4, 1.15, "#ffd2a8", 0.55, 16, 1.0, ry / rx),
      _espiral(450, 310, a + 45, 4, 1.05, "#7a1c0c", 0.45, 12, 1.0, ry / rx),
      _espiral(450, 310, a + 20, 3, 0.8, "#fff0dc", 0.35, 6, 1.0, ry / rx),
      f'<ellipse cx="450" cy="310" rx="{rx}" ry="{ry}" fill="{z.rad((450, 310), rx, [(0, "#000000", 0), (0.75, "#000000", 0.05), (1, "#300800", 0.55)])}"/>',
      '</g>',
      f'<ellipse cx="450" cy="310" rx="60" ry="{F(60 * ry / rx)}" fill="#ffc090" opacity="0.6"/>',
      f'<path d="M{450 - rx * 0.7} {310 - ry * 0.75} Q450 {310 - ry * 1.05} {450 + rx * 0.6} {310 - ry * 0.8}" stroke="#ffffff" stroke-width="8" fill="none" opacity="0.4" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_jupiter_nubes(L, sem=1209):
    """Las nubes de Júpiter de cerca: bandas crema y marrones con remolinos, todo el lienzo."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect("#e8d2ac"))
    cols = ["#f3e6cc", "#c98a56", "#eedcbc", "#b06a3c", "#f6ead2", "#d49a66", "#e9cfa4", "#a8643a", "#f0dcb8", "#c08a5a", "#efe0c2"]
    y = -40
    k = 0
    while y < h + 40:
        alto = r.uniform(120, 260)
        L.add(f'<path d="{_banda(y, y + alto, -60, w + 60, 26, r)}" fill="{cols[k % len(cols)]}"/>')
        y += alto * 0.86
        k += 1
    for _ in range(70):
        x, yy = r.uniform(0, w), r.uniform(0, h)
        rx = r.uniform(20, 70)
        L.add(f'<ellipse cx="{x:.0f}" cy="{yy:.0f}" rx="{rx:.0f}" ry="{rx * r.uniform(0.25, 0.45):.0f}" fill="#fff8ea" opacity="{r.uniform(0.2, 0.5):.2f}"/>',
              f'<path d="M{x - rx:.0f} {yy:.0f} q{rx:.0f} {-rx * 0.6:.0f} {rx * 2:.0f} 0" stroke="#8a4a26" stroke-width="3" fill="none" opacity="0.3"/>')
    for _ in range(40):
        yy = r.uniform(0, h)
        L.add(f'<path d="M{r.uniform(-100, w):.0f} {yy:.0f} q120 -14 240 0 t240 0" stroke="#fff4e0" stroke-width="{r.uniform(3, 8):.1f}" fill="none" opacity="0.28"/>')
    L.add(L.luz(300, 500, 700, 600, "#fff2d8", 0.35))
    L.add(L.oscuridad(540, 960, 900, 1300, "#1a0a02", 0.7, 0.0, 0.25))
    return {}


def jupiter_corte(n="jupiter_corte"):
    """Júpiter abierto en cuña: nubes finas, gas que se espesa hacia dentro y núcleo. No hay suelo en ningún sitio."""
    z = Lz(n, 800, 800, **SOL)
    R = 330
    cl = z.clip(f"M{400 - R} 400 A{R} {R} 0 1 0 {400 + R} 400 A{R} {R} 0 1 0 {400 - R} 400 Z")
    z(f'<circle cx="400" cy="400" r="{R + 40}" fill="{z.rad((400, 400), R + 40, [(0.8, "#e8c79a", 0.45), (1, "#e8c79a", 0)])}"/>',
      f'<circle cx="400" cy="400" r="{R}" fill="#e8d2ac"/><g clip-path="{cl}">')
    r = random.Random(5)
    for y0, y1, c in BANDAS_J:
        z(f'<path d="{_banda(y0, y1, 0, 800, 7, r)}" fill="{c}"/>')
    z(f'<circle cx="400" cy="400" r="{R}" fill="{z.rad((330, 320), R * 1.25, [(0, "#ffffff", 0.15), (0.6, "#000000", 0.0), (1, "#100500", 0.7)])}"/></g>')
    cuna = f"M400 400 L400 {400 - R - 2} A{R + 2} {R + 2} 0 0 1 {400 + R + 2} 400 Z"
    cc = z.clip(cuna)
    z(f'<g clip-path="{cc}">',
      f'<circle cx="400" cy="400" r="{R + 2}" fill="#f3e2c0"/>',
      f'<circle cx="400" cy="400" r="{R - 14}" fill="{z.rad((400, 400), R - 14, [(0.55, "#5a4a7a"), (0.75, "#a87850"), (1, "#e0b888")])}"/>',
      f'<circle cx="400" cy="400" r="{R * 0.55}" fill="{z.rad((400, 400), R * 0.55, [(0.4, "#2a3a6a"), (1, "#4a5a8a")])}"/>',
      f'<circle cx="400" cy="400" r="{R * 0.22}" fill="{z.rad((390, 390), R * 0.22, [(0, "#ffb070"), (0.6, "#c0582a"), (1, "#6a2a10")])}"/>')
    for k in range(1, 9):   # remolinos del gas
        rr = R * (0.6 + k * 0.045)
        z(f'<path d="M{F(400 + rr * math.cos(math.radians(-80)))} {F(400 + rr * math.sin(math.radians(-80)))} A{F(rr)} {F(rr)} 0 0 1 {F(400 + rr)} 400" '
          f'stroke="#ffffff" stroke-width="2" fill="none" opacity="{0.12 + 0.03 * (k % 3):.2f}" stroke-dasharray="30 22"/>')
    z('</g>',
      f'<path d="M400 {400 - R} L400 400 L{400 + R} 400" stroke="#4a2a14" stroke-width="5" fill="none" opacity="0.6"/>',
      f'<path d="M404 {400 - R + 6} L404 396 L{400 + R - 6} 396" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def huracan(n="huracan"):
    """Huracán de la Tierra visto desde arriba: espiral de nubes blancas con su ojo (redondo, se puede girar)."""
    z = Lz(n, 640, 640, **SOL)
    z(f'<circle cx="320" cy="320" r="300" fill="{z.rad((320, 320), 300, [(0, "#ffffff", 0.0), (0.12, "#ffffff", 0.0), (0.2, "#f4f8ff", 0.95), (0.7, "#e8f0fa", 0.8), (1, "#e8f0fa", 0)])}"/>')
    z('<g filter="url(#blur8)">', _espiral(320, 320, 0, 5, 0.85, "#ffffff", 0.85, 44, 1.0, 1.0), '</g>',
      _espiral(320, 320, 30, 5, 0.85, "#9ab4d0", 0.35, 12, 1.0, 1.0),
      '<circle cx="320" cy="320" r="26" fill="#2a5a8a"/><circle cx="320" cy="320" r="34" fill="none" stroke="#ffffff" stroke-width="10" opacity="0.8"/>')
    z.guardar(textura=False)
    return _a(n)


def bg_mar_arriba(L, sem=1210):
    """Océano visto desde muy arriba, con la costa verde abajo (tierra firme)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#06204a"), (0.5, "#0c3a72"), (1, "#14508a"))))
    for _ in range(90):
        x, y = r.uniform(-50, w), r.uniform(0, 1400)
        L.add(f'<path d="M{x:.0f} {y:.0f} q30 -6 60 0" stroke="#5a9ad0" stroke-width="2" fill="none" opacity="{r.uniform(0.2, 0.5):.2f}"/>')
    costa = "M-20 1320 Q180 1250 360 1300 Q520 1350 700 1270 Q880 1200 1100 1250 L1100 1940 L-20 1940 Z"
    L.add(f'<path d="{costa}" fill="#e8d4a0"/>',
          f'<path d="M-20 1350 Q180 1280 360 1330 Q520 1380 700 1300 Q880 1232 1100 1282 L1100 1940 L-20 1940 Z" fill="{L.lg((0, "#5a8a3a"), (1, "#2e5a24"))}"/>')
    for _ in range(60):
        x, y = r.uniform(0, w), r.uniform(1380, h)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(10, 30):.0f}" fill="#3a6a2a" opacity="0.6"/>')
    L.add(f'<path d="M-20 1316 Q180 1246 360 1296 Q520 1346 700 1266 Q880 1196 1100 1246" stroke="#ffffff" stroke-width="5" fill="none" opacity="0.6"/>')
    L.add(L.oscuridad(540, 900, 900, 1300, "#020818", 0.6, 0.0, 0.2))
    return {}


ASTRONOMO = _pj(nombre="astr", peinado="peinado60", pelo="#3a2a1e", barba="#3a2a1e", top=mat("#3a2e26", "#5e4c3e", "#1a140f"), prenda="abrigo",
                pant=mat("#2a2a30"), edad=45, piel=PIEL2)


# =========================================================================== 02 · el corazón de la ballena azul
def _ballena_cuerpo(z, cola):
    """Cuerpo de la ballena azul de perfil, nadando a la izquierda (1800×620). `cola` = ángulo de la aleta caudal."""
    top = mat("#5a7ea4", "#8cb0d2", "#2c4a6c")
    cuerpo = ("M40 330 Q50 270 150 245 Q330 205 600 200 Q950 200 1250 250 Q1400 280 1500 310 "
              "Q1520 330 1500 350 Q1400 372 1250 392 Q950 440 600 450 Q330 452 170 420 Q60 400 40 330 Z")
    g = z.lin((0, 200), (0, 450), [(0, "#3e6488"), (0.35, "#6d92b6"), (0.7, "#8aa8c4"), (1, "#c8d6e0")])
    # aleta caudal (detrás del pedúnculo)
    z(f'<g transform="rotate({cola} 1490 330)"><path d="M1470 330 Q1560 300 1640 230 Q1700 200 1770 215 Q1700 260 1660 330 '
      f'Q1700 400 1770 445 Q1700 460 1640 430 Q1560 360 1470 330 Z" fill="{z.lin((1470, 0), (1770, 0), [(0, "#4a6e94"), (1, "#2c4a6c")])}"/></g>')
    z(f'<path d="{cuerpo}" fill="{g}"/>')
    cl = z.clip(cuerpo)
    r = random.Random(9)
    z(f'<g clip-path="{cl}">')
    for _ in range(170):   # moteado de la ballena azul
        x, y = r.uniform(120, 1480), r.uniform(205, 400)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(5, 18))}" ry="{F(r.uniform(3, 9))}" fill="{r.choice(("#b8d0e4", "#2e4c6e", "#9ab8d4"))}" opacity="{r.uniform(0.2, 0.5):.2f}"/>')
    for k in range(14):   # pliegues de la garganta
        y = 372 + k * 5.5
        z(f'<path d="M{F(90 + k * 6)} {F(y)} Q{F(400)} {F(y + 18)} {F(720 - k * 10)} {F(y + 8)}" stroke="#5a7894" stroke-width="3" fill="none" opacity="0.55"/>')
    z(f'<path d="M40 330 Q300 300 600 318" stroke="#24405e" stroke-width="5" fill="none" opacity="0.7"/>',   # boca
      f'<path d="{cuerpo}" fill="{z.lin((0, 200), (0, 330), [(0, "#ffffff", 0.25), (0.25, "#ffffff", 0.0)])}"/>',
      '</g>')
    # aleta dorsal pequeña, aleta pectoral, ojo y espiráculo
    z('<path d="M1210 252 Q1250 215 1290 228 Q1270 240 1262 262 Z" fill="#3e6488"/>',
      f'<path d="M520 400 Q600 430 700 500 Q720 520 690 520 Q610 490 500 430 Z" fill="{z.lin((500, 400), (700, 520), [(0, "#6d92b6"), (1, "#2c4a6c")])}"/>',
      '<path d="M520 405 Q600 432 690 505" stroke="#c8d6e0" stroke-width="5" fill="none" opacity="0.6"/>',
      '<ellipse cx="300" cy="322" rx="9" ry="7" fill="#0e1a28"/><circle cx="297" cy="319" r="2.5" fill="#ffffff"/>',
      '<path d="M285 312 Q300 304 316 312" stroke="#24405e" stroke-width="3" fill="none"/>',
      '<path d="M330 222 Q360 214 392 220" stroke="#1e3450" stroke-width="7" fill="none" stroke-linecap="round"/>',
      f'<path d="M150 247 Q330 207 600 202 Q950 202 1250 252" stroke="{top["l"]}" stroke-width="6" fill="none" opacity="0.6"/>')


def ballena(n, cola):
    z = Lz(n, 1800, 620, **FRIO)
    _ballena_cuerpo(z, cola)
    z.guardar(textura=True)
    return _a(n)


def corazon(n="corazon"):
    """Corazón (estilo anatómico amable): ventrículos rojos, aorta en arco arriba y venas azules; luz de arriba a la izquierda."""
    w, h = 620, 720
    z = Lz(n, w, h, **SALA)
    cuerpo = "M170 300 Q120 360 140 450 Q170 560 300 680 Q340 700 370 670 Q500 540 520 420 Q535 320 470 280 Q400 240 320 260 Q230 250 170 300 Z"
    z(f'<path d="M260 270 L250 120 Q250 60 320 50 Q420 40 460 110 Q480 150 470 200" stroke="#c84a4a" stroke-width="64" fill="none" stroke-linecap="round"/>',
      '<path d="M262 260 L254 124 Q256 76 320 66" stroke="#f08a80" stroke-width="16" fill="none" opacity="0.6" stroke-linecap="round"/>',
      '<path d="M300 70 L290 10 M360 60 L370 0 M420 80 L450 20" stroke="#c84a4a" stroke-width="28" stroke-linecap="round"/>',
      '<path d="M380 280 Q400 200 360 150 Q330 120 300 150" stroke="#4a6ad0" stroke-width="54" fill="none" stroke-linecap="round"/>',
      '<path d="M480 260 Q560 220 590 160" stroke="#3a5ab8" stroke-width="44" fill="none" stroke-linecap="round"/>',
      '<path d="M150 330 Q80 300 60 240" stroke="#3a5ab8" stroke-width="48" fill="none" stroke-linecap="round"/>')
    z(f'<path d="{cuerpo}" fill="{z.rad((260, 360), 380, [(0, "#f06a5e"), (0.5, "#c0262a"), (1, "#5a0a0e")])}"/>')
    cl = z.clip(cuerpo)
    z(f'<g clip-path="{cl}">',
      '<path d="M320 280 Q300 420 340 640" stroke="#8a1418" stroke-width="10" fill="none" opacity="0.6"/>',
      '<path d="M322 300 Q270 330 230 420 M330 420 Q400 450 450 500 M320 360 Q380 340 430 360" stroke="#f0c46a" stroke-width="7" fill="none" opacity="0.6"/>',
      f'<path d="{cuerpo}" fill="{z.lin((150, 270), (500, 650), [(0, "#ffffff", 0.18), (0.4, "#ffffff", 0), (1, "#200000", 0.4)])}"/>',
      '</g>',
      '<path d="M170 330 Q150 400 180 470" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.45" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def lancha(n="lancha"):
    """Lancha neumática de investigación: flotadores naranjas, casco gris y motor fuera borda (900×360, mira a la izquierda)."""
    w, h = 900, 360
    z = Lz(n, w, h, **SOL)
    z('<path d="M60 200 L800 200 L770 300 Q700 330 160 320 Q80 300 60 200 Z" fill="#4a5058"/>',
      '<rect x="760" y="120" width="60" height="150" rx="12" fill="#2a2e34"/><rect x="772" y="250" width="28" height="80" fill="#1a1c20"/>',
      '<rect x="420" y="110" width="110" height="80" rx="10" fill="#d8dce2"/><rect x="430" y="118" width="90" height="34" rx="6" fill="#5a7a9a"/>')
    fl = z.lin((0, 160), (0, 250), [(0, "#ffb070"), (0.4, "#f07a28"), (1, "#a8460e")])
    z(f'<path d="M40 210 Q40 160 110 160 L780 160 Q820 160 820 205 Q820 250 780 250 L110 250 Q40 250 40 210 Z" fill="{fl}"/>',
      '<path d="M90 172 L770 172" stroke="#ffffff" stroke-width="8" opacity="0.45" stroke-linecap="round"/>',
      '<path d="M200 160 L200 250 M400 160 L400 250 M600 160 L600 250" stroke="#8a3a0a" stroke-width="4" opacity="0.5"/>',
      '<path d="M120 300 Q450 330 780 296" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def pertiga(n="pertiga"):
    """Pértiga larga con el sensor de ventosas en la punta (1200×220, la punta a la derecha)."""
    z = Lz(n, 1200, 220, **SOL)
    z(f'<path d="M20 150 L1000 100" stroke="{z.lin((0, 90), (0, 160), [(0, "#9aa4b0"), (1, "#3a4048")])}" stroke-width="18" stroke-linecap="round"/>',
      '<path d="M20 144 L1000 94" stroke="#ffffff" stroke-width="4" opacity="0.5"/>')
    z(_sensor(1080, 100, 0.5))
    z.guardar(textura=False)
    return _a(n)


def _sensor(cx, cy, s):
    """Etiqueta con cuatro ventosas: caja amarilla con antena (centrada en cx, cy; escala s respecto a 300 px)."""
    def X(v): return F(cx + v * s)
    def Y(v): return F(cy + v * s)
    out = (f'<path d="M{X(60)} {Y(-70)} L{X(130)} {Y(-170)}" stroke="#2a2a2a" stroke-width="{F(8 * s)}" stroke-linecap="round"/>'
           f'<rect x="{X(-150)} " y="{Y(-80)}" width="{F(300 * s)}" height="{F(120 * s)}" rx="{F(40 * s)}" fill="#f2c230"/>'
           f'<rect x="{X(-150)}" y="{Y(-80)}" width="{F(300 * s)}" height="{F(40 * s)}" rx="{F(20 * s)}" fill="#ffe680" opacity="0.7"/>'
           f'<rect x="{X(-60)}" y="{Y(-60)}" width="{F(120 * s)}" height="{F(50 * s)}" rx="{F(10 * s)}" fill="#2a2a2a" opacity="0.85"/>')
    for k, dx in enumerate((-120, -45, 45, 120)):
        out += (f'<path d="M{X(dx - 30)} {Y(40)} L{X(dx + 30)} {Y(40)} L{X(dx + 40)} {Y(80)} L{X(dx - 40)} {Y(80)} Z" fill="#1e1e22"/>'
                f'<ellipse cx="{X(dx)}" cy="{Y(80)}" rx="{F(42 * s)}" ry="{F(10 * s)}" fill="#3a3a40"/>')
        if k in (1, 2):
            out += f'<circle cx="{X(dx)}" cy="{Y(60)}" r="{F(8 * s)}" fill="#d8b040"/>'
    return out


def sensor(n="sensor"):
    z = Lz(n, 400, 320, **SOL)
    z(_sensor(200, 200, 1.0))
    z.guardar(textura=True)
    return _a(n)


def krill(n="krill", num=18, w=700, h=420, sem=4):
    """Nube de krill: gambitas rosadas translúcidas."""
    z = Lz(n, w, h, **FRIO)
    r = random.Random(sem)
    for _ in range(num):
        x, y, s, a = r.uniform(60, w - 60), r.uniform(50, h - 50), r.uniform(0.7, 1.3), r.uniform(-30, 30)
        z(f'<g transform="translate({F(x)} {F(y)}) rotate({F(a)}) scale({F(s)})">'
          '<path d="M-40 0 Q-30 -14 0 -12 Q30 -10 40 0 Q30 8 0 8 Q-30 10 -40 0 Z" fill="#f08a7a" opacity="0.85"/>'
          '<path d="M-36 -2 Q0 -12 36 -2" stroke="#ffd0c4" stroke-width="3" fill="none" opacity="0.8"/>'
          '<path d="M-40 0 L-62 -10 M-40 0 L-62 6 M-10 8 L-14 22 M0 8 L-2 22 M10 8 L10 22" stroke="#f0a090" stroke-width="2"/>'
          '<circle cx="-32" cy="-4" r="3.5" fill="#1a0a0a"/></g>')
    z.guardar(textura=False)
    return _a(n)


def soplo(n="soplo"):
    """Soplido de la ballena: columna de vaho blanco que se abre arriba."""
    z = Lz(n, 360, 560, **SOL)
    r = random.Random(2)
    for _ in range(60):
        y = r.uniform(40, 520)
        k = 1 - y / 560
        x = 180 + max(-1.0, min(1.0, r.gauss(0, 0.45))) * (20 + 130 * k)
        rr = 18 + 45 * k
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="{z.rad((x, y), rr, [(0, "#ffffff", 0.35 + 0.4 * k), (0.6, "#ffffff", 0.2 + 0.2 * k), (1, "#ffffff", 0)])}"/>')
    z.guardar(textura=False)
    return _a(n)


def bg_oceano(L, sem=1211):
    """Mar abierto bajo el agua: luz que entra desde arriba en haces y fondo casi negro."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#2a8ac0"), (0.3, "#0e4a80"), (0.65, "#062448"), (1, "#020a18"))))
    r = random.Random(sem)
    for _ in range(9):
        x = r.uniform(-100, w + 100)
        a = r.uniform(-12, 12)
        L.add(f'<path d="M{x - 30:.0f} -20 L{x + 30:.0f} -20 L{x + 200 + a * 20:.0f} 1500 L{x - 60 + a * 20:.0f} 1500 Z" fill="{L.lg((0, "#cfefff", 0.35), (1, "#cfefff", 0))}"/>')
    L.add(f'<path d="M-20 30 Q270 0 540 30 T1100 30 L1100 -20 L-20 -20 Z" fill="#9ad8f8" opacity="0.6"/>')
    L.add(L.polvo(160, 0, 0, w, h, "#bfe6ff", 2.6, 0.45, sem))
    L.add(L.bruma(1300, 600, "#0a2a50", 0.5))
    L.add(L.oscuridad(540, 700, 900, 1500, "#01040c", 0.85, 0.0, 0.2))
    return {}


def bg_mar_superficie(L, sem=1212):
    """Bahía con costa de colinas al fondo; la línea del agua a y≈880 y el mar por debajo (la ballena sube a respirar)."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#5aa8e0"), (0.4, "#a8d6f2"), (0.46, "#e6f4fc"), (0.461, "#1a6aa8"), (0.6, "#0e4a80"), (1, "#031226"))))
    r = random.Random(sem)
    L.add(f'<path d="M-20 860 Q120 760 260 800 Q420 720 560 790 Q700 740 860 800 Q980 770 1100 820 L1100 884 L-20 884 Z" fill="#7a9a6a" opacity="0.75"/>',
          f'<path d="M-20 870 Q200 820 400 850 Q620 820 800 856 Q960 836 1100 860 L1100 884 L-20 884 Z" fill="#5a7a4a" opacity="0.85"/>')
    for x, y in ((180, 330), (720, 260), (930, 420)):
        L.add(f'<ellipse cx="{x}" cy="{y}" rx="120" ry="34" fill="#ffffff" opacity="0.85"/><ellipse cx="{x + 40}" cy="{y - 22}" rx="70" ry="30" fill="#ffffff" opacity="0.9"/>')
    L.add(f'<rect x="0" y="880" width="{w}" height="14" fill="#cfefff" opacity="0.8"/>')
    for _ in range(40):
        x = r.uniform(-40, w)
        L.add(f'<path d="M{x:.0f} {r.uniform(886, 900):.0f} q24 -6 48 0" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.6"/>')
    for _ in range(7):
        x = r.uniform(0, w)
        L.add(f'<path d="M{x - 25:.0f} 894 L{x + 25:.0f} 894 L{x + 140:.0f} 1700 L{x - 40:.0f} 1700 Z" fill="{L.lg((0, "#cfefff", 0.3), (1, "#cfefff", 0))}"/>')
    L.add(L.polvo(80, 0, 900, w, h, "#bfe6ff", 2.4, 0.4, sem))
    L.add(L.oscuridad(540, 1100, 900, 1300, "#01040c", 0.6, 0.0, 0.15))
    return {}


# =========================================================================== 03 · la Gran Pirámide era blanca
PIR = dict(apice=(560, 70), izq=(40, 740), frente=(650, 800), der=(1160, 720))


def piramide(n, blanca=True):
    """La Gran Pirámide de tres cuartos (1200×860): cara izquierda al sol, derecha en sombra.
    blanca: revestimiento de caliza pulida con piramidión dorado; si no, el núcleo escalonado de color arena de hoy."""
    w, h = 1200, 860
    z = Lz(n, w, h, **DESIERTO)
    (ax, ay), (lx, ly), (fx, fy), (rx, ry) = PIR["apice"], PIR["izq"], PIR["frente"], PIR["der"]
    sombra_suelo(z, 640, 790, 600, 40, op=0.35)
    z(f'<path d="M{fx} {fy} L{rx} {ry} L{rx + 160} {ry + 50} L{fx + 120} {fy + 40} Z" fill="#3a2410" opacity="0.25"/>')
    izq = f"M{ax} {ay} L{lx} {ly} L{fx} {fy} Z"
    der = f"M{ax} {ay} L{fx} {fy} L{rx} {ry} Z"
    if blanca:
        z(f'<path d="{izq}" fill="{z.lin((lx, ly), (ax, ay), [(0, "#f2e8d2"), (0.6, "#fffaf0"), (1, "#ffffff")])}"/>',
          f'<path d="{der}" fill="{z.lin((fx, fy), (rx, ay), [(0, "#cfc2a8"), (1, "#a8987c")])}"/>')
        ci = z.clip(izq)
        z(f'<g clip-path="{ci}"><path d="M{ax - 120} {ay + 60} L{ax + 30} {ay} L{fx - 180} {fy} L{fx - 420} {fy} Z" fill="#ffffff" opacity="0.55"/>'
          f'<path d="M{ax - 40} {ay + 30} L{ax + 10} {ay} L{fx - 330} {fy} L{fx - 400} {fy} Z" fill="#ffffff" opacity="0.6"/></g>')
        for k in range(1, 22):   # juntas casi invisibles
            t = k / 22
            z(f'<path d="M{F(ax + (lx - ax) * t)} {F(ay + (ly - ay) * t)} L{F(ax + (fx - ax) * t)} {F(ay + (fy - ay) * t)} L{F(ax + (rx - ax) * t)} {F(ay + (ry - ay) * t)}" '
              f'stroke="#b8a888" stroke-width="1.2" fill="none" opacity="0.25"/>')
        t = 0.075   # piramidión dorado
        p1, p2, p3 = (ax + (lx - ax) * t, ay + (ly - ay) * t), (ax + (fx - ax) * t, ay + (fy - ay) * t), (ax + (rx - ax) * t, ay + (ry - ay) * t)
        z(f'<path d="M{ax} {ay} L{F(p1[0])} {F(p1[1])} L{F(p2[0])} {F(p2[1])} Z" fill="{z.lin(p1, (ax, ay), [(0, "#e0a830"), (1, "#fff2a8")])}"/>',
          f'<path d="M{ax} {ay} L{F(p2[0])} {F(p2[1])} L{F(p3[0])} {F(p3[1])} Z" fill="#b07a18"/>',
          f'<path d="M{ax} {ay} L{F(fx)} {F(fy)}" stroke="#ffffff" stroke-width="3" opacity="0.6"/>')
    else:
        t0 = 0.06   # la punta que falta
        q = lambda P, t: (ax + (P[0] - ax) * t, ay + (P[1] - ay) * t)
        a1, a2, a3 = q((lx, ly), t0), q((fx, fy), t0), q((rx, ry), t0)
        izq = f"M{F(a1[0])} {F(a1[1])} L{lx} {ly} L{fx} {fy} L{F(a2[0])} {F(a2[1])} Z"
        der = f"M{F(a2[0])} {F(a2[1])} L{fx} {fy} L{rx} {ry} L{F(a3[0])} {F(a3[1])} Z"
        z(f'<path d="{izq}" fill="{z.lin((lx, ly), (ax, ay), [(0, "#c89a5a"), (1, "#e8c48a")])}"/>',
          f'<path d="{der}" fill="{z.lin((fx, fy), (rx, ay), [(0, "#9a7040"), (1, "#7a5430")])}"/>',
          f'<path d="M{F(a1[0])} {F(a1[1])} L{F(a2[0])} {F(a2[1])} L{F(a3[0])} {F(a3[1])} L{F(a2[0])} {F(a2[1] - 12)} Z" fill="#d8b070"/>')
        r = random.Random(3)
        n_hil = 40
        for k in range(1, n_hil):   # hiladas de bloques
            t = t0 + (1 - t0) * k / n_hil
            L1, Fm, R1 = q((lx, ly), t), q((fx, fy), t), q((rx, ry), t)
            z(f'<path d="M{F(L1[0])} {F(L1[1])} L{F(Fm[0])} {F(Fm[1])} L{F(R1[0])} {F(R1[1])}" stroke="#6a4824" stroke-width="2.2" fill="none" opacity="0.55"/>')
            tn = t0 + (1 - t0) * (k + 1) / n_hil
            L2, F2 = q((lx, ly), tn), q((fx, fy), tn)
            for j in range(r.randint(5, 9)):   # juntas verticales en la cara al sol
                u = r.uniform(0.05, 0.95)
                x1, y1 = L1[0] + (Fm[0] - L1[0]) * u, L1[1] + (Fm[1] - L1[1]) * u
                x2, y2 = L2[0] + (F2[0] - L2[0]) * u, L2[1] + (F2[1] - L2[1]) * u
                z(f'<path d="M{F(x1)} {F(y1)} L{F(x2)} {F(y2)}" stroke="#7a5430" stroke-width="1.5" opacity="0.4"/>')
            if k % 3 == 0:   # bordes escalonados (el perfil ya no es liso)
                z(f'<path d="M{F(L1[0])} {F(L1[1])} l-6 0 l0 8" stroke="#6a4824" stroke-width="3" fill="none" opacity="0.6"/>',
                  f'<path d="M{F(R1[0])} {F(R1[1])} l6 0 l0 8" stroke="#4a3018" stroke-width="3" fill="none" opacity="0.6"/>')
        for _ in range(60):
            x, y = r.uniform(200, 1000), r.uniform(250, 760)
            z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(2, 6))}" fill="#5a3a1a" opacity="0.3"/>')
        # los restos blancos junto a la base
        z(f'<path d="M{F(lx + 40)} {F(ly - 4)} L{F(fx - 60)} {F(fy - 8)} L{F(fx - 60)} {F(fy + 2)} L{F(lx + 40)} {F(ly + 4)} Z" fill="#f2ead6" opacity="0.9"/>')
    z.guardar(textura=True)
    return _a(n)


def bloque(n, blanco=True):
    """Un bloque de piedra en perspectiva (420×340): caliza blanca pulida o piedra del núcleo, de color arena y desconchada."""
    w, h = 420, 340
    z = Lz(n, w, h, **DESIERTO)
    sombra_suelo(z, 210, 310, 190, 22, op=0.35)
    top, fr, sd = ("#ffffff", "#f2ead6", "#c8bca0") if blanco else ("#e8c48a", "#c89a5a", "#8a6438")
    z(f'<path d="M60 120 L240 70 L380 110 L200 160 Z" fill="{top}"/>',
      f'<path d="M60 120 L200 160 L200 300 L60 260 Z" fill="{z.lin((60, 120), (200, 300), [(0, fr), (1, mix(fr, "#000000", 0.08))])}"/>',
      f'<path d="M200 160 L380 110 L380 250 L200 300 Z" fill="{sd}"/>')
    if blanco:
        z('<path d="M80 125 L190 158 L190 190 L80 155 Z" fill="#ffffff" opacity="0.7"/>',
          '<path d="M150 98 L250 74" stroke="#ffffff" stroke-width="8" opacity="0.9" stroke-linecap="round"/>')
    else:
        r = random.Random(7)
        for _ in range(26):
            x, y = r.uniform(70, 370), r.uniform(130, 290)
            z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(2, 7))}" fill="#5a3a1a" opacity="0.35"/>')
        z('<path d="M60 120 L90 112 L82 140 Z M380 110 L360 120 L380 140 Z" fill="#7a5430" opacity="0.7"/>')
    z.guardar(textura=True)
    return _a(n)


def barca_nilo(n="barca_nilo"):
    """Barca de madera del Nilo con vela y bloques blancos en cubierta (900×760, proa a la izquierda)."""
    w, h = 900, 760
    z = Lz(n, w, h, **DESIERTO)
    z('<path d="M450 80 L450 560" stroke="#5a3a1e" stroke-width="16"/>',
      f'<path d="M250 110 L660 110 L620 480 L290 480 Z" fill="{z.lin((250, 0), (660, 0), [(0, "#fff6e0"), (0.5, "#f0e2c0"), (1, "#c8b894")])}"/>',
      '<path d="M240 104 L670 104 M280 486 L630 486" stroke="#5a3a1e" stroke-width="12" stroke-linecap="round"/>',
      '<path d="M300 200 Q450 220 610 200 M300 320 Q450 340 615 320" stroke="#c8b08a" stroke-width="4" fill="none" opacity="0.6"/>')
    for x0 in (230, 360, 490):
        z(f'<path d="M{x0} 560 L{x0 + 60} 540 L{x0 + 120} 556 L{x0 + 60} 578 Z" fill="#ffffff"/>',
          f'<path d="M{x0} 560 L{x0 + 60} 578 L{x0 + 60} 620 L{x0} 602 Z" fill="#ece2cc"/>',
          f'<path d="M{x0 + 60} 578 L{x0 + 120} 556 L{x0 + 120} 598 L{x0 + 60} 620 Z" fill="#c8bca0"/>')
    cas = "M40 560 Q80 600 160 620 L760 620 Q840 600 870 540 Q860 660 760 690 L160 690 Q70 670 40 560 Z"
    z(f'<path d="{cas}" fill="{z.lin((0, 560), (0, 690), [(0, "#b07a40"), (0.5, "#8a5a2a"), (1, "#4a2e14")])}"/>',
      '<path d="M100 620 L800 620" stroke="#e0b070" stroke-width="5" opacity="0.6"/>',
      '<path d="M160 650 L760 650" stroke="#4a2e14" stroke-width="3" opacity="0.5"/>',
      '<path d="M780 600 L860 740" stroke="#5a3a1e" stroke-width="12" stroke-linecap="round"/><path d="M840 700 L880 750 L850 760 L820 715 Z" fill="#5a3a1e"/>')
    z.guardar(textura=True)
    return _a(n)


def catedral(n="catedral"):
    """Catedral gótica con una aguja altísima en el centro (640×1300, base abajo)."""
    w, h = 640, 1300
    z = Lz(n, w, h, **DESIERTO)
    sombra_suelo(z, 320, 1280, 300, 20, op=0.3)
    piedra = z.lin((0, 0), (640, 0), [(0, "#e0d2b4"), (0.55, "#c8b894"), (1, "#8a7a5e")])
    z(f'<rect x="40" y="900" width="560" height="380" fill="{piedra}"/>',
      '<path d="M40 900 L320 800 L600 900 Z" fill="#9a8a6a"/>',
      f'<rect x="230" y="520" width="180" height="390" fill="{piedra}"/>',
      f'<path d="M230 520 L320 40 L410 520 Z" fill="{z.lin((230, 0), (410, 0), [(0, "#d8c8a8"), (0.5, "#b8a684"), (1, "#7a6a50")])}"/>',
      '<path d="M320 40 L320 0" stroke="#8a7a5e" stroke-width="6"/><path d="M308 14 L332 14" stroke="#8a7a5e" stroke-width="5"/>')
    for x in (230, 410):
        z(f'<path d="M{x - 18} 520 L{x} 420 L{x + 18} 520 Z" fill="#b8a684"/>')
    for x in (60, 580):
        z(f'<rect x="{x - 26}" y="860" width="52" height="420" fill="#b8a684"/><path d="M{x - 26} 860 L{x} 760 L{x + 26} 860 Z" fill="#9a8a6a"/>')
    for x in range(110, 560, 70):   # ventanas ojivales
        if 220 < x < 420:
            continue
        z(f'<path d="M{x - 16} 1200 L{x - 16} 1010 Q{x} 970 {x + 16} 1010 L{x + 16} 1200 Z" fill="#3a4a6a"/>')
    z('<circle cx="320" cy="1010" r="62" fill="#3a4a6a"/><circle cx="320" cy="1010" r="62" fill="none" stroke="#e0d2b4" stroke-width="8"/>',
      '<path d="M258 1010 L382 1010 M320 948 L320 1072 M276 966 L364 1054 M364 966 L276 1054" stroke="#e0d2b4" stroke-width="5"/>',
      '<path d="M270 1280 L270 1150 Q320 1090 370 1150 L370 1280 Z" fill="#4a3a28"/>')
    for x in (260, 380):
        z(f'<path d="M{x - 12} 880 L{x - 12} 600 Q{x} 580 {x + 12} 600 L{x + 12} 880 Z" fill="#3a4a6a"/>')
    z.guardar(textura=True)
    return _a(n)


def edificio(n="edificio"):
    """Edificio moderno de cincuenta pisos, de cristal azulado (380×1300, base abajo)."""
    w, h = 380, 1300
    z = Lz(n, w, h, **SOL)
    z(f'<rect x="40" y="40" width="300" height="1250" fill="{z.lin((40, 0), (340, 0), [(0, "#a8c8e8"), (0.5, "#6a94c0"), (1, "#2a4a70")])}"/>',
      '<rect x="30" y="30" width="320" height="20" fill="#3a4a5a"/>')
    for k in range(50):
        y = 60 + k * 24.6
        z(f'<path d="M40 {F(y)} L340 {F(y)}" stroke="#2a3a50" stroke-width="3" opacity="0.6"/>')
    for x in (115, 190, 265):
        z(f'<path d="M{x} 50 L{x} 1290" stroke="#2a3a50" stroke-width="3" opacity="0.5"/>')
    z('<path d="M60 60 L60 1280" stroke="#ffffff" stroke-width="12" opacity="0.4"/>',
      '<path d="M40 900 L340 600 L340 680 L40 980 Z" fill="#ffffff" opacity="0.12"/>')
    z.guardar(textura=True)
    return _a(n)


def ciudad_cairo(n="ciudad_cairo"):
    """Ciudad medieval de piedra clara con cúpulas y alminares (1080×640): adonde fueron los bloques blancos."""
    w, h = 1080, 640
    z = Lz(n, w, h, **DESIERTO)
    r = random.Random(12)
    for x0, x1, top in ((0, 260, 380), (240, 520, 330), (500, 760, 400), (740, 1080, 350)):
        z(f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{h - top}" fill="{z.lin((0, top), (0, h), [(0, "#f2e6cc"), (1, "#c8b08a")])}"/>')
        for _ in range(4):
            wx = r.uniform(x0 + 20, x1 - 40)
            wy = r.uniform(top + 40, h - 80)
            z(f'<path d="M{F(wx)} {F(wy + 50)} L{F(wx)} {F(wy + 12)} Q{F(wx + 12)} {F(wy)} {F(wx + 24)} {F(wy + 12)} L{F(wx + 24)} {F(wy + 50)} Z" fill="#6a5034" opacity="0.8"/>')
    for cx, cy, rr in ((380, 330, 110), (860, 350, 90)):   # cúpulas
        z(f'<path d="M{cx - rr} {cy} Q{cx - rr} {cy - rr * 1.3} {cx} {cy - rr * 1.5} Q{cx + rr} {cy - rr * 1.3} {cx + rr} {cy} Z" '
          f'fill="{z.lin((cx - rr, 0), (cx + rr, 0), [(0, "#fff8ea"), (1, "#c8b08a")])}"/>',
          f'<path d="M{cx} {cy - rr * 1.5} L{cx} {cy - rr * 1.5 - 40}" stroke="#a88a5a" stroke-width="6"/>')
    for x, top in ((150, 80), (600, 40), (980, 110)):   # alminares
        z(f'<rect x="{x - 22}" y="{top}" width="44" height="{h - top}" fill="{z.lin((x - 22, 0), (x + 22, 0), [(0, "#fff6e4"), (1, "#bca280")])}"/>',
          f'<rect x="{x - 34}" y="{top + 120}" width="68" height="18" fill="#a88a5a"/><rect x="{x - 34}" y="{top + 260}" width="68" height="18" fill="#a88a5a"/>',
          f'<path d="M{x - 22} {top} L{x} {top - 60} L{x + 22} {top} Z" fill="#a88a5a"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_giza(L, sem=1213, sombra=False):
    """Meseta de Guiza: cielo cálido y limpio, sol alto, dunas por capas; suelo a y≈1380."""
    w, h = L.w, L.h
    ys = 1380
    L.add(L.rect(L.lg((0, "#3a8ad0"), (0.45, "#8ac0e8"), (0.7, "#f2dcb0"), (1, "#f6e2b8")), h=ys + 20))
    L.add(L.luz(820, 360, 420, 420, "#fff2c8", 0.9))
    L.add('<circle cx="820" cy="360" r="70" fill="#fffbe8"/>')
    L.add(f'<path d="M-20 1180 Q200 1120 420 1160 Q700 1110 1100 1170 L1100 {ys} L-20 {ys} Z" fill="#e8c890" opacity="0.7"/>',
          f'<path d="M-20 1260 Q300 1200 600 1250 Q860 1210 1100 1250 L1100 {ys} L-20 {ys} Z" fill="#dcb47a" opacity="0.85"/>')
    L.add(L.bruma(1200, 200, "#fff0d0", 0.5))
    L.add(L.rect(L.lg((0, "#d8b07a"), (1, "#9a7040")), y=ys, h=h - ys))
    r = random.Random(sem)
    for _ in range(50):
        x, y = r.uniform(-50, w), r.uniform(ys + 10, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} q40 -10 80 0" stroke="#f0d09a" stroke-width="3" fill="none" opacity="{r.uniform(0.3, 0.7):.2f}"/>')
    L.add(L.polvo(40, 0, 900, w, ys, "#fff4d8", 2.4, 0.5, sem))
    return {}


def bg_nilo(L, sem=1214):
    """El Nilo: cielo, acantilados claros de la otra orilla (las canteras de Tura), el río ancho y la orilla con palmeras."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#4a9ad8"), (0.4, "#a8d2ee"), (0.5, "#f2e2c0"), (1, "#f2e2c0")), h=1000))
    L.add(L.luz(200, 400, 400, 380, "#fff2c8", 0.7))
    L.add('<path d="M-20 1000 L-20 780 Q120 760 200 790 L260 720 Q400 700 520 740 L600 700 Q760 690 860 730 L1100 720 L1100 1000 Z" fill="#e8d4aa"/>',
          '<path d="M-20 1000 L-20 860 Q300 830 600 860 Q860 840 1100 860 L1100 1000 Z" fill="#d4b886"/>',
          '<path d="M200 790 L260 720 L250 860 Z M520 740 L600 700 L590 860 Z" fill="#c8a878" opacity="0.7"/>')
    L.add(L.rect(L.lg((0, "#2a6a9a"), (0.5, "#1e5a8a"), (1, "#123a60")), y=990, h=560))
    r = random.Random(sem)
    for _ in range(60):
        x, y = r.uniform(-40, w), r.uniform(1000, 1540)
        L.add(f'<path d="M{x:.0f} {y:.0f} q30 -5 60 0" stroke="#9ad0f0" stroke-width="2.5" fill="none" opacity="{r.uniform(0.25, 0.6):.2f}"/>')
    L.add(f'<path d="M-20 1540 Q300 1500 600 1530 Q860 1500 1100 1520 L1100 {h} L-20 {h} Z" fill="{L.lg((0, "#c8a46a"), (1, "#8a6a3a"))}"/>')
    for x, s in ((90, 1.0), (980, 1.1), (830, 0.8)):
        L.add(f'<path d="M{x} 1560 Q{x + 10} 1400 {x - 6} {1560 - 300 * s:.0f}" stroke="#6a4a2a" stroke-width="{14 * s:.0f}" fill="none"/>')
        for a in range(0, 360, 45):
            ex, ey = x - 6 + 130 * s * math.cos(math.radians(a)), 1560 - 300 * s + 60 * s * math.sin(math.radians(a)) + 30 * s
            L.add(f'<path d="M{x - 6} {1560 - 300 * s:.0f} Q{(x + ex) / 2:.0f} {1560 - 300 * s - 50 * s:.0f} {ex:.0f} {ey:.0f}" stroke="#4a7a2a" stroke-width="{16 * s:.0f}" fill="none" stroke-linecap="round"/>')
    return {}


KEOPS = _pj(nombre="keops", peinado="calvo", pelo="#1a120c", top=mat("#f2ead6", "#ffffff", "#c8bca0"), prenda="camiseta", manga="corta",
            pant=mat("#f2ead6"), edad=40, piel=PIEL2, iris="#2a1a10")
OBRERO = _pj(nombre="obrero", peinado="corto", pelo="#1a120c", top=mat("#e8dcc0", "#fff6e0", "#b8a888"), prenda="camiseta", manga="corta",
             pant=mat("#e8dcc0"), edad=26, piel=PIEL2, calzado="zapato", bota=mat("#8a6a4a"))


def _nemes():
    """Tocado nemes a rayas oro y azul sobre el busto (coordenadas del busto 900×900) y collar ancho."""
    s = ('<defs><clipPath id="nmc"><path d="M300 300 Q300 150 450 140 Q600 150 600 300 L640 330 Q660 420 630 560 L600 700 L540 700 L560 470 '
         'Q560 330 540 300 Q450 270 360 300 Q340 330 340 470 L360 700 L300 700 L270 560 Q240 420 260 330 Z"/></clipPath></defs>'
         '<g clip-path="url(#nmc)"><rect x="200" y="100" width="500" height="620" fill="#e8b830"/>')
    for k in range(16):
        y = 140 + k * 38
        s += f'<rect x="200" y="{y}" width="500" height="17" fill="#1e3a8a"/>'
    s += ('<rect x="200" y="100" width="500" height="620" fill="url(#nmg)"/></g>'
          '<defs><linearGradient id="nmg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity="0.35"/>'
          '<stop offset="0.35" stop-color="#fff" stop-opacity="0.15"/><stop offset="0.7" stop-color="#000" stop-opacity="0"/>'
          '<stop offset="1" stop-color="#000" stop-opacity="0.4"/></linearGradient></defs>'
          '<path d="M342 300 Q450 268 558 300" stroke="#f6d870" stroke-width="16" fill="none"/>'
          '<path d="M440 236 Q450 200 462 236 L458 270 L444 270 Z" fill="#f6d870"/>')
    for k, c in enumerate(("#1e3a8a", "#e8b830", "#b8301e", "#2a8a7a", "#e8b830")):
        s += f'<path d="M{F(330 - k * 22)} {F(720 + k * 4)} Q450 {F(820 + k * 26)} {F(570 + k * 22)} {F(720 + k * 4)}" stroke="{c}" stroke-width="22" fill="none"/>'
    return s


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # 01
    jupiter_gms()
    for i, a in enumerate((0, 30, 60)):
        mancha(f"mancha_{'abc'[i]}", a)
        mancha(f"mancha_redonda_{'abc'[i]}", a, sy=0.9)
    jupiter_corte(); huracan()
    T25.p_mira_arriba("astronomo", ASTRONOMO, ang=22, luz=NOCHE)
    # 02
    ballena("ballena_a", 12); ballena("ballena_b", -12)
    corazon(); lancha(); pertiga(); sensor(); krill(); krill("krill_nube", 46, 1000, 600, 9); soplo()
    # 03
    piramide("piramide_blanca", True); piramide("piramide_hoy", False)
    bloque("bloque_blanco", True); bloque("bloque_arena", False)
    barca_nilo(); catedral(); edificio(); ciudad_cairo()
    _a(busto("keops0", KEOPS, "neutra", luz=DESIERTO))
    _encima("keops0", "keops", _nemes())
    T25.p_de_pie("obrero", OBRERO, 1, "concentrada", 0, luz=DESIERTO)
    fondos = ((bg_jupiter_nubes, {}, "bg_jupiter_nubes"), (bg_mar_arriba, {}, "bg_mar_arriba"), (bg_oceano, {}, "bg_oceano"),
              (bg_mar_superficie, {}, "bg_mar_superficie"), (bg_giza, {}, "bg_giza"), (bg_nilo, {}, "bg_nilo"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9900 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
