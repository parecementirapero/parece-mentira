"""Ilustraciones del lote 2026-12-09-banco-d (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12)
y añade solo las piezas nuevas: 01 el hexágono de Saturno · 02 el ajolote que se regenera · 03 el manuscrito Voynich.
Todo es dibujo propio: ni fotos, ni páginas reales del manuscrito (la letra y las plantas son inventadas), ni personas reales.
Uso: python3 ilus_1209d.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, PIEL2, PIEL4  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T03 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T03)
T25 = T03.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
NOCHE = dict(luz=(-0.4, -0.9), rim="#9fc4ff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _encima(src, dst, svg):
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


def _hexpts(cx, cy, r, rot=0.0, sy=1.0):
    return [(cx + r * math.cos(math.radians(rot + 60 * k)), cy + sy * r * math.sin(math.radians(rot + 60 * k))) for k in range(6)]


def _poly(pts):
    return "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts) + " Z"


def _espiral(cx, cy, a, brazos=4, R=1.0, color="#ffffff", op=0.5, w=8, sy=1.0, vueltas=300):
    out = f'<g transform="translate({F(cx)} {F(cy)}) scale(1 {sy}) rotate({a})">'
    for b in range(brazos):
        pts = []
        for k in range(30):
            t = k / 29
            ang = math.radians(b * 360 / brazos + t * vueltas)
            rr = R * (10 + t * 200)
            pts.append((rr * math.cos(ang), rr * math.sin(ang)))
        out += f'<path d="M{" L".join(f"{F(x)} {F(y)}" for x, y in pts)}" stroke="{color}" stroke-width="{w}" fill="none" opacity="{op}" stroke-linecap="round"/>'
    return out + "</g>"


# =========================================================================== 01 · el hexágono de Saturno
BANDAS_S = ["#f2e2b8", "#e2c890", "#f6e8c4", "#d8b47a", "#ecd6a4", "#c8a066", "#f0dcb0", "#dcc08a"]


def _hexagono(z, cx, cy, r, fase=0.0, dentro=("#4a7ab0", "#2a4a7a"), ancho=44, sy=1.0):
    """El hexágono del polo: interior de color, borde = la corriente (banda clara con rachas que corren) y vórtice central."""
    pts = _hexpts(cx, cy, r, 30, sy)
    z(f'<path d="{_poly(pts)}" fill="{z.rad((cx, cy), r * 1.1, [(0, dentro[0]), (1, dentro[1])])}"/>')
    cl = z.clip(_poly(pts))
    z(f'<g clip-path="{cl}">')
    for k in range(6):   # anillos internos suaves
        rr = r * (0.88 - k * 0.12)
        z(f'<path d="{_poly(_hexpts(cx, cy, rr, 30 + k * 4, sy))}" stroke="#ffffff" stroke-width="5" fill="none" opacity="{0.10 + 0.02 * k:.2f}"/>')
    z(_espiral(cx, cy, fase * 1.0, 5, r / 230, "#ffffff", 0.35, max(3, r / 40), sy),
      _espiral(cx, cy, fase + 30, 5, r / 260, "#0a1a3a", 0.35, max(2, r / 60), sy),
      f'<ellipse cx="{F(cx)}" cy="{F(cy)}" rx="{F(r * 0.12)}" ry="{F(r * 0.12 * sy)}" fill="#0a1830" opacity="0.8"/>',
      f'<ellipse cx="{F(cx)}" cy="{F(cy)}" rx="{F(r * 0.2)}" ry="{F(r * 0.2 * sy)}" fill="none" stroke="#e8f2ff" stroke-width="{F(r / 30)}" opacity="0.6"/>',
      '</g>')
    # la corriente en chorro: banda clara siguiendo el hexágono
    z(f'<path d="{_poly(pts)}" stroke="#f6ead0" stroke-width="{F(ancho)}" fill="none" stroke-linejoin="round" opacity="0.92"/>',
      f'<path d="{_poly(pts)}" stroke="#b88a52" stroke-width="{F(ancho * 0.25)}" fill="none" stroke-linejoin="round" opacity="0.5"/>')
    per = sum(math.hypot(pts[(i + 1) % 6][0] - pts[i][0], pts[(i + 1) % 6][1] - pts[i][1]) for i in range(6))
    z(f'<path d="{_poly(pts)}" stroke="#ffffff" stroke-width="{F(ancho * 0.18)}" fill="none" stroke-dasharray="{F(per / 40)} {F(per / 60)}" '
      f'stroke-dashoffset="{F(-fase * per / 360)}" opacity="0.8" stroke-linecap="round"/>')
    for d in (-0.32, 0.32):
        p2 = _hexpts(cx, cy, r + d * ancho, 30, sy)
        z(f'<path d="{_poly(p2)}" stroke="#ffffff" stroke-width="{F(ancho * 0.07)}" fill="none" stroke-dasharray="{F(per / 70)} {F(per / 45)}" '
          f'stroke-dashoffset="{F(-fase * per / 250)}" opacity="0.55"/>')


def saturno_polo(n, dentro=("#4a7ab0", "#2a4a7a"), fase=0.0):
    """Saturno visto desde encima del polo norte: bandas en anillos, el hexágono y los anillos alrededor (1000×1000, R=300)."""
    z = Lz(n, 1000, 1000, **SOL)
    c, R = 500, 300
    # anillos (vistos casi desde arriba)
    for r0, r1, col, op in ((360, 410, "#b89a6a", 0.55), (415, 470, "#e8d4a8", 0.9), (476, 482, "#5a4a3a", 0.4), (486, 492, "#d8c094", 0.6)):
        z(f'<circle cx="{c}" cy="{c}" r="{(r0 + r1) / 2}" fill="none" stroke="{col}" stroke-width="{r1 - r0}" opacity="{op}"/>')
    for k in range(30):
        rr = 362 + k * 4
        z(f'<circle cx="{c}" cy="{c}" r="{rr}" fill="none" stroke="#fff6e0" stroke-width="1" opacity="{0.05 + 0.1 * (k % 3 == 0):.2f}"/>')
    # sombra del planeta sobre los anillos (luz desde la izquierda), solo dentro de los anillos
    a0, a1 = math.radians(-36), math.radians(36)
    z(f'<path d="M{F(c + 426 * math.cos(a0))} {F(c + 426 * math.sin(a0))} A426 426 0 0 1 {F(c + 426 * math.cos(a1))} {F(c + 426 * math.sin(a1))}" '
      f'stroke="#05060c" stroke-width="140" fill="none" opacity="0.5"/>')
    cl = z.clip(f"M{c - R} {c} A{R} {R} 0 1 0 {c + R} {c} A{R} {R} 0 1 0 {c - R} {c} Z")
    z(f'<circle cx="{c}" cy="{c}" r="{R}" fill="#e8d0a0"/><g clip-path="{cl}">')
    for k, col in enumerate(BANDAS_S * 2):
        rr = R - k * 14
        if rr < 140:
            break
        z(f'<circle cx="{c}" cy="{c}" r="{rr}" fill="{col}"/>')
    r = random.Random(7)
    for _ in range(40):
        a = r.uniform(0, 360)
        rr = r.uniform(170, 290)
        x, y = c + rr * math.cos(math.radians(a)), c + rr * math.sin(math.radians(a))
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(6, 16))}" ry="{F(r.uniform(2, 5))}" fill="#fff8e8" opacity="0.45" transform="rotate({F(a + 90)} {F(x)} {F(y)})"/>')
    _hexagono(z, c, c, 175, fase, dentro, 28)
    z(f'<circle cx="{c}" cy="{c}" r="{R}" fill="{z.lin((c - R, 0), (c + R, 0), [(0, "#ffffff", 0.12), (0.45, "#000000", 0.0), (0.75, "#0a0400", 0.45), (1, "#050200", 0.85)])}"/></g>',
      f'<path d="M{c - 250} {c - 150} Q{c - 200} {c - 250} {c - 90} {c - 285}" stroke="#ffffff" stroke-width="9" fill="none" opacity="0.35" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def _bandas_polo(add, c, esc, sem, rmax=1.0):
    """Nubes del polo en anillos (las mismas en `hex_cerca` y en `bg_saturno_nubes`, para que casen)."""
    for k in range(-30, 18):
        rr = (780 - k * 26) * esc
        if rr > rmax:
            continue
        add(f'<circle cx="{F(c[0])}" cy="{F(c[1])}" r="{F(rr)}" fill="{BANDAS_S[k % len(BANDAS_S)]}"/>')
    r = random.Random(sem)
    for _ in range(140):
        a = r.uniform(0, 360)
        rr = r.uniform(430, 1500) * esc
        if rr > rmax:
            continue
        x, y = c[0] + rr * math.cos(math.radians(a)), c[1] + rr * math.sin(math.radians(a))
        add(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(14, 40) * esc)}" ry="{F(r.uniform(4, 10) * esc)}" fill="#fff8e8" opacity="{r.uniform(0.3, 0.6):.2f}" '
            f'transform="rotate({F(a + 90)} {F(x)} {F(y)})"/>')


def hex_cerca(n, fase, dentro=("#4a7ab0", "#2a4a7a")):
    """El hexágono de cerca (disco de 1100×1100, transparente fuera del círculo): nubes doradas en anillos, la corriente
    con rachas y el vórtice. Puesto a ancho 1300 en (540, 1080) casa con `bg_saturno_nubes`."""
    z = Lz(n, 1100, 1100, **SOL)
    c = 550
    cl = z.clip(f"M{c - 549} {c} A549 549 0 1 0 {c + 549} {c} A549 549 0 1 0 {c - 549} {c} Z")
    z(f'<g clip-path="{cl}">')
    _bandas_polo(z, (c, c), 1.0, 11, 549 * 1.45)
    _hexagono(z, c, c, 380, fase, dentro, 70)
    z('</g>')
    z.guardar(textura=True)
    return _a(n)


def bg_saturno_nubes(L, sem=1300):
    """Nubes del polo norte de Saturno en anillos, centradas en (540, 1080) a la escala de `hex_cerca` con ancho 1300."""
    L.add(L.rect("#c8a468"))
    _bandas_polo(L.add, (540, 1080), 1300 / 1100, 12, 3000)
    L.add(L.oscuridad(540, 1080, 900, 1300, "#1a0c02", 0.75, 0.0, 0.2))
    return {}


def saturno_lado(n="saturno_lado"):
    """Saturno con sus anillos, inclinado para que se vea el polo norte con el hexágono arriba (1200×760)."""
    z = Lz(n, 1200, 760, **SOL)
    cx, cy, R = 600, 400, 250
    anillo = lambda rx, ry, col, w, op, sweep: f'<path d="M{cx - rx} {cy} A{rx} {ry} 0 0 {sweep} {cx + rx} {cy}" stroke="{col}" stroke-width="{w}" fill="none" opacity="{op}"/>'
    for sweep in (0,):   # mitad de atrás
        z(anillo(560, 150, "#e8d4a8", 46, 0.9, sweep), anillo(500, 132, "#b89a6a", 30, 0.7, sweep), anillo(590, 160, "#d8c094", 8, 0.6, sweep))
    cl = z.clip(f"M{cx - R} {cy} A{R} {R} 0 1 0 {cx + R} {cy} A{R} {R} 0 1 0 {cx - R} {cy} Z")
    z(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#e8d0a0"/><g clip-path="{cl}">')
    for k in range(16):
        y = cy - R + 40 + k * 34
        z(f'<ellipse cx="{cx}" cy="{y + 60}" rx="{R * 1.4}" ry="{40}" fill="{BANDAS_S[k % len(BANDAS_S)]}" opacity="0.9"/>')
    _hexagono(z, cx, cy - R * 0.78, 95, 20, ("#4a7ab0", "#2a4a7a"), 14, sy=0.38)
    z(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((cx - 90, cy - 110), R * 1.3, [(0, "#ffffff", 0.15), (0.55, "#000000", 0.0), (1, "#0a0400", 0.75)])}"/>',
      f'<path d="M{cx - R} {cy + 30} Q{cx} {cy + 100} {cx + R} {cy + 30}" stroke="#2a1a0a" stroke-width="22" fill="none" opacity="0.35"/></g>')
    z(anillo(560, 150, "#e8d4a8", 46, 0.95, 1).replace("0 0 1", "0 0 0").replace(f"M{cx - 560} {cy}", f"M{cx - 560} {cy}"))
    # mitad de delante (de izquierda a derecha por abajo)
    for rx, ry, col, w, op in ((560, 150, "#efdcb0", 46, 0.95), (500, 132, "#c0a272", 30, 0.8), (590, 160, "#d8c094", 8, 0.7)):
        z(f'<path d="M{cx - rx} {cy} A{rx} {ry} 0 0 0 {cx + rx} {cy}" stroke="{col}" stroke-width="{w}" fill="none" opacity="{op}"/>')
    z(f'<path d="M{cx - 545} {cy + 8} A545 140 0 0 0 {cx + 545} {cy + 8}" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.4"/>')
    z.guardar(textura=True)
    return _a(n)


def _foil(z, x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{z.lin((x, y), (x + w, y + h), [(0, "#f6d878"), (0.4, "#c8902a"), (0.7, "#f0c050"), (1, "#8a5a10")])}"/>'
            f'<path d="M{x + 8} {y + 10} l{w * 0.3} {h * 0.2} l{w * 0.2} {-h * 0.1} l{w * 0.3} {h * 0.4}" stroke="#fff2c0" stroke-width="3" fill="none" opacity="0.6"/>')


def voyager(n="voyager"):
    """Sonda de los años setenta: gran antena blanca, cuerpo de diez caras con lámina dorada y brazos largos (900×640)."""
    z = Lz(n, 900, 640, **SOL)
    z('<path d="M450 360 L860 300" stroke="#8a8e96" stroke-width="5"/>', '<path d="M450 380 L120 560" stroke="#6a6e76" stroke-width="10"/>',
      '<path d="M450 340 L60 250" stroke="#9aa0a8" stroke-width="3"/>')
    for k in range(3):
        z(f'<rect x="{150 + k * 40}" y="{520 - k * 22}" width="46" height="34" rx="6" fill="#5a5e66" transform="rotate(-30 {170 + k * 40} {537 - k * 22})"/>')
    z(f'<rect x="820" y="282" width="60" height="40" rx="6" fill="#d8dce2"/><rect x="826" y="288" width="22" height="16" fill="#2a3a5a"/>',
      _foil(z, 380, 330, 140, 90),
      '<rect x="380" y="330" width="140" height="90" rx="6" fill="none" stroke="#5a3a08" stroke-width="2" opacity="0.5"/>')
    z(f'<ellipse cx="450" cy="250" rx="250" ry="110" fill="{z.rad((400, 210), 280, [(0, "#ffffff"), (0.6, "#e4e8ee"), (1, "#9aa2ae")])}"/>',
      '<ellipse cx="450" cy="250" rx="250" ry="110" fill="none" stroke="#7a828e" stroke-width="5"/>',
      '<ellipse cx="450" cy="252" rx="160" ry="68" fill="none" stroke="#c8ced8" stroke-width="3"/>',
      '<path d="M450 250 L450 150" stroke="#b8bec8" stroke-width="6"/><circle cx="450" cy="146" r="14" fill="#e8ecf2"/>',
      '<path d="M260 210 Q330 160 450 150" stroke="#ffffff" stroke-width="8" fill="none" opacity="0.7" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def cassini(n="cassini"):
    """Sonda grande de los años noventa: antena blanca arriba, cuerpo alto con lámina dorada y brazo lateral (640×900)."""
    z = Lz(n, 640, 900, **SOL)
    z('<path d="M320 420 L620 380" stroke="#9aa0a8" stroke-width="6"/>', '<path d="M320 520 L40 600" stroke="#7a7e86" stroke-width="8"/>',
      '<rect x="18" y="584" width="70" height="40" rx="8" fill="#5a5e66"/>')
    z(_foil(z, 220, 260, 200, 420), '<rect x="220" y="260" width="200" height="420" rx="6" fill="none" stroke="#5a3a08" stroke-width="3" opacity="0.4"/>',
      f'<rect x="240" y="300" width="160" height="60" fill="#2e3036" opacity="0.85"/><rect x="250" y="420" width="140" height="40" fill="#d8dce2"/>',
      f'<path d="M270 680 L250 780 L330 780 L310 680 Z M330 680 L310 780 L390 780 L370 680 Z" fill="{z.lin((0, 680), (0, 780), [(0, "#6a6e76"), (1, "#2a2c30")])}"/>')
    z(f'<ellipse cx="320" cy="220" rx="230" ry="90" fill="{z.rad((280, 190), 260, [(0, "#ffffff"), (0.6, "#e4e8ee"), (1, "#9aa2ae")])}"/>',
      '<ellipse cx="320" cy="220" rx="230" ry="90" fill="none" stroke="#7a828e" stroke-width="5"/>',
      '<path d="M320 220 L320 120" stroke="#b8bec8" stroke-width="6"/><circle cx="320" cy="116" r="14" fill="#e8ecf2"/>',
      '<path d="M140 190 Q210 140 320 130" stroke="#ffffff" stroke-width="8" fill="none" opacity="0.7" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def tanque_arriba(n="tanque_arriba"):
    """El tanque de laboratorio visto desde arriba: borde metálico, agua oscura y el tinte verde que forma un hexágono (800×800)."""
    z = Lz(n, 800, 800, **SALA)
    c = 400
    z(f'<circle cx="{c}" cy="{c}" r="380" fill="{z.rad((340, 320), 420, [(0, "#d8dee6"), (0.8, "#9aa4b0"), (1, "#5a626e")])}"/>',
      f'<circle cx="{c}" cy="{c}" r="350" fill="{z.rad((c, c), 350, [(0, "#1a3a5a"), (1, "#0a1a2e")])}"/>',
      f'<circle cx="{c}" cy="{c}" r="175" fill="none" stroke="#5a7a9a" stroke-width="4" stroke-dasharray="16 10" opacity="0.6"/>')
    pts = _hexpts(c, c, 210, 30)
    z(f'<path d="{_poly(pts)}" stroke="#3affa8" stroke-width="34" fill="none" stroke-linejoin="round" opacity="0.55" filter="url(#blur8)"/>',
      f'<path d="{_poly(pts)}" stroke="#7dffc8" stroke-width="12" fill="none" stroke-linejoin="round" opacity="0.9"/>')
    for k, (x, y) in enumerate(pts):   # remolinos del tinte en las esquinas
        z(_espiral(x * 0.82 + c * 0.18, y * 0.82 + c * 0.18, k * 50, 2, 0.18, "#7dffc8", 0.5, 4, 1.0, 400))
    z(f'<circle cx="{c}" cy="{c}" r="350" fill="{z.lin((100, 100), (700, 700), [(0, "#ffffff", 0.18), (0.4, "#ffffff", 0), (1, "#000000", 0.3)])}"/>',
      f'<path d="M150 260 Q220 140 360 100" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.4" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def tanque_mesa(n="tanque_mesa"):
    """El tanque giratorio sobre su mesa, en perspectiva: cilindro de agua con el hexágono de tinte visto en la superficie (900×760)."""
    z = Lz(n, 900, 760, **SALA)
    z(f'<rect x="80" y="520" width="740" height="40" rx="8" fill="{z.lin((0, 520), (0, 560), [(0, "#d8dde4"), (1, "#8a929e")])}"/>',
      '<rect x="120" y="560" width="30" height="190" fill="#6a727e"/><rect x="750" y="560" width="30" height="190" fill="#6a727e"/>',
      f'<rect x="380" y="560" width="140" height="80" rx="10" fill="{z.lin((380, 0), (520, 0), [(0, "#4a5260"), (1, "#2a3038")])}"/>',
      '<circle cx="450" cy="600" r="16" fill="#9aa4b0"/>')
    z(f'<path d="M160 200 L160 470 A290 70 0 0 0 740 470 L740 200 Z" fill="{z.lin((160, 0), (740, 0), [(0, "#2a5a7a", 0.85), (0.5, "#1a4060", 0.75), (1, "#0e2a44", 0.9)])}"/>',
      f'<ellipse cx="450" cy="200" rx="290" ry="70" fill="{z.rad((450, 200), 290, [(0, "#2a5a80"), (1, "#123050")])}"/>')
    pts = _hexpts(450, 200, 170, 30, 0.24)
    z(f'<path d="{_poly(pts)}" stroke="#7dffc8" stroke-width="10" fill="none" stroke-linejoin="round" opacity="0.9"/>',
      f'<path d="{_poly(pts)}" stroke="#3affa8" stroke-width="26" fill="none" stroke-linejoin="round" opacity="0.4" filter="url(#blur8)"/>',
      '<ellipse cx="450" cy="200" rx="290" ry="70" fill="none" stroke="#c8d4e0" stroke-width="8"/>',
      '<path d="M160 200 L160 470 A290 70 0 0 0 740 470 L740 200" stroke="#c8d4e0" stroke-width="6" fill="none" opacity="0.8"/>',
      '<path d="M190 230 L190 450" stroke="#ffffff" stroke-width="12" opacity="0.35" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_laboratorio(L, sem=1301):
    """Laboratorio claro: pared de azulejo verde agua, estanterías con matraces, ventana y poyata; suelo a y≈1420."""
    w, h = L.w, L.h
    ys = 1420
    L.add(L.rect(L.lg((0, "#cfe2e0"), (1, "#a8c4c4")), h=ys))
    for y in range(0, ys, 60):
        L.add(f'<path d="M0 {y} L{w} {y}" stroke="#ffffff" stroke-width="2" opacity="0.35"/>')
    for x in range(0, w, 60):
        L.add(f'<path d="M{x} 0 L{x} {ys}" stroke="#ffffff" stroke-width="2" opacity="0.25"/>')
    L.add('<rect x="640" y="380" width="340" height="420" fill="#e8f4ff"/><rect x="640" y="380" width="340" height="420" fill="none" stroke="#8a9aa4" stroke-width="16"/>',
          '<path d="M810 380 L810 800 M640 590 L980 590" stroke="#8a9aa4" stroke-width="10"/>',
          f'<rect x="652" y="392" width="150" height="190" fill="{L.lg((0, "#bfe2ff"), (1, "#f4fbff"))}"/>')
    r = random.Random(sem)
    for ys_est in (520, 760):
        L.add(f'<rect x="60" y="{ys_est}" width="480" height="16" fill="#8a6a4a"/>')
        x = 80
        while x < 520:
            hh = r.uniform(60, 120)
            col = r.choice(("#7ad0ff", "#ffb35a", "#9aff9a", "#ff8ac0", "#e8eef4"))
            L.add(f'<path d="M{x:.0f} {ys_est} l0 {-hh * 0.5:.0f} l{8:.0f} {-hh * 0.2:.0f} l0 {-hh * 0.3:.0f} l14 0 l0 {hh * 0.3:.0f} l8 {hh * 0.2:.0f} l0 {hh * 0.5:.0f} Z" '
                  f'fill="{col}" opacity="0.75"/>')
            x += r.uniform(40, 70)
    L.add(f'<rect x="0" y="1180" width="{w}" height="40" fill="#e8eef2"/><rect x="0" y="1220" width="{w}" height="{ys - 1220}" fill="{L.lg((0, "#5a6a78"), (1, "#3a4652"))}"/>')
    for x in range(40, w, 260):
        L.add(f'<rect x="{x}" y="1250" width="220" height="140" rx="6" fill="none" stroke="#7a8a98" stroke-width="4"/><circle cx="{x + 110}" cy="1320" r="8" fill="#9aa8b4"/>')
    L.add(L.rect(L.lg((0, "#8a949e"), (1, "#5a626c")), y=ys, h=h - ys))
    L.add(L.luz(300, 300, 700, 500, "#ffffff", 0.35))
    L.add(L.oscuridad(540, 900, 900, 1300, "#0a1418", 0.55, 0.0, 0.15))
    return {}


# =========================================================================== 02 · el ajolote
ROSA = dict(b="#f3a8b6", l="#ffd6de", s="#c86a80", vientre="#ffe4ea", branq="#e8305a", ojo="#1a0a10")
SALVAJE = dict(b="#5a5a3a", l="#8a8a5a", s="#2e2e1c", vientre="#a8a070", branq="#6a3a3a", ojo="#0a0a06")
HOMBRO = (330, 320)   # hombro de la pata delantera cercana, en el lienzo del ajolote (1000×520)


def _pata_path(x, y, s=1.0, dedos=True):
    """Pata delantera del ajolote colgando desde el hombro (x, y): brazo, codo y mano de cuatro dedos."""
    d = (f"M{F(x - 22 * s)} {F(y - 6 * s)} Q{F(x - 34 * s)} {F(y + 60 * s)} {F(x - 10 * s)} {F(y + 110 * s)} "
         f"L{F(x + 22 * s)} {F(y + 112 * s)} Q{F(x + 30 * s)} {F(y + 55 * s)} {F(x + 24 * s)} {F(y - 6 * s)} Z")
    out = [d]
    if dedos:
        for k, a in enumerate((-50, -18, 14, 44)):
            ax, ay = x + 6 * s, y + 110 * s
            ex, ey = ax + 44 * s * math.sin(math.radians(a)), ay + 40 * s * math.cos(math.radians(a))
            out.append(f"M{F(ax)} {F(ay)} L{F(ex)} {F(ey)}")
    return out


def _pata(z, x, y, col, s=1.0, rayos=False):
    body, *ded = _pata_path(x, y, s)
    if rayos:
        z(f'<path d="{body}" fill="#2a5a8a" opacity="0.55"/>')
        for dd in ded:
            z(f'<path d="{dd}" stroke="#2a5a8a" stroke-width="{F(16 * s)}" stroke-linecap="round" opacity="0.55"/>')
        z(f'<path d="M{F(x)} {F(y)} L{F(x - 6 * s)} {F(y + 55 * s)}" stroke="#eaffff" stroke-width="{F(12 * s)}" stroke-linecap="round"/>',
          f'<path d="M{F(x - 12 * s)} {F(y + 60 * s)} L{F(x - 2 * s)} {F(y + 106 * s)} M{F(x + 6 * s)} {F(y + 58 * s)} L{F(x + 12 * s)} {F(y + 106 * s)}" stroke="#eaffff" stroke-width="{F(8 * s)}" stroke-linecap="round"/>')
        for dd in ded:
            z(f'<path d="{dd}" stroke="#eaffff" stroke-width="{F(5 * s)}" stroke-linecap="round" stroke-dasharray="{F(10 * s)} {F(4 * s)}"/>')
        return
    g = z.lin((x - 30 * s, 0), (x + 30 * s, 0), [(0, col["s"]), (0.4, col["b"]), (1, col["l"])])
    z(f'<path d="{body}" fill="{g}"/>')
    for dd in ded:
        z(f'<path d="{dd}" stroke="{col["b"]}" stroke-width="{F(15 * s)}" stroke-linecap="round"/>',
          f'<path d="{dd}" stroke="{col["l"]}" stroke-width="{F(5 * s)}" stroke-linecap="round" opacity="0.6"/>')


def _branquia(z, bx, by, ang, largo, col, fase=0.0, k=1.0):
    """Una branquia externa: tallo y flecos como una pluma."""
    a = math.radians(ang + fase)
    ex, ey = bx + largo * math.cos(a), by + largo * math.sin(a)
    mx, my = (bx + ex) / 2 - 18 * math.sin(a), (by + ey) / 2 + 18 * math.cos(a)
    z(f'<path d="M{F(bx)} {F(by)} Q{F(mx)} {F(my)} {F(ex)} {F(ey)}" stroke="{col["branq"]}" stroke-width="{F(14 * k)}" fill="none" stroke-linecap="round"/>')
    for j in range(1, 10):
        t = j / 10
        px = (1 - t) ** 2 * bx + 2 * (1 - t) * t * mx + t * t * ex
        py = (1 - t) ** 2 * by + 2 * (1 - t) * t * my + t * t * ey
        for sgn in (-1, 1):
            fa = a + sgn * math.radians(70)
            L2 = 26 * k * (1 - t * 0.5)
            z(f'<path d="M{F(px)} {F(py)} q{F(L2 * 0.5 * math.cos(fa))} {F(L2 * 0.5 * math.sin(fa) - 4)} {F(L2 * math.cos(fa))} {F(L2 * math.sin(fa))}" '
              f'stroke="{col["branq"]}" stroke-width="{F(5 * k)}" fill="none" stroke-linecap="round" opacity="0.85"/>')
    z(f'<path d="M{F(bx)} {F(by)} Q{F(mx)} {F(my)} {F(ex)} {F(ey)}" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.35"/>')


CUERPO_AJ = ("M90 300 Q80 220 170 200 Q240 190 280 215 Q330 236 420 238 Q560 236 680 250 Q760 258 830 270 "
             "Q900 280 975 300 Q900 318 830 322 Q760 330 680 340 Q560 356 420 352 Q330 350 270 360 Q190 378 130 360 Q86 342 90 300 Z")


def _ajolote(z, col, fase=0.0, pata=True, rayos=False):
    """Ajolote de perfil, mirando a la izquierda (1000×520). Hombro de la pata delantera cercana en HOMBRO."""
    # aleta dorsal y caudal (translúcida) detrás del cuerpo
    cola = 975 + 0 * fase
    z(f'<path d="M430 240 Q600 190 800 230 Q900 240 {cola} 300 Q900 350 800 352 Q640 360 560 346" fill="{col["l"] if not rayos else "#7ad0ff"}" opacity="{0.5 if not rayos else 0.25}" '
      f'transform="rotate({F(fase * 0.5)} 600 300)"/>')
    # patas lejanas
    if not rayos:
        _pata(z, 300, 330, dict(b=col["s"], l=col["b"], s=col["s"]), 0.85)
        _pata(z, 640, 335, dict(b=col["s"], l=col["b"], s=col["s"]), 0.8)
    for k, (ang, lg) in enumerate(((-150, 95), (-120, 110), (-95, 100))):   # branquias lejanas
        _branquia(z, 235 + k * 6, 222, ang + 12, lg * 0.85, dict(branq=col["s"] if not rayos else "#3a7ab0"), fase * (1 + k * 0.3))
    if rayos:
        z(f'<path d="{CUERPO_AJ}" fill="#1a3a6a" opacity="0.7"/>', f'<path d="{CUERPO_AJ}" fill="none" stroke="#7ad0ff" stroke-width="4" opacity="0.8"/>')
        for k in range(22):   # columna
            x = 230 + k * 34
            yv = 282 + 10 * math.sin(k / 3)
            z(f'<rect x="{F(x)}" y="{F(yv - 9)}" width="24" height="18" rx="5" fill="#eaffff" opacity="0.9"/>')
        z('<path d="M230 282 Q520 270 960 300" stroke="#2ff3ff" stroke-width="6" fill="none" opacity="0.9"/>',   # médula
          '<ellipse cx="185" cy="270" rx="58" ry="40" fill="#ff8ac8" opacity="0.85"/>',   # cerebro
          '<ellipse cx="300" cy="330" rx="26" ry="22" fill="#ff3d5a" opacity="0.95"/>',   # corazón
          '<path d="M110 300 Q160 250 240 260" stroke="#eaffff" stroke-width="8" fill="none" opacity="0.7"/>')
        _pata(z, 640, 335, col, 0.8, rayos=True)
        _pata(z, HOMBRO[0], HOMBRO[1], col, 1.0, rayos=True)
        for k, (ang, lg) in enumerate(((-160, 100), (-130, 118), (-100, 108))):
            _branquia(z, 250 + k * 8, 226, ang, lg, dict(branq="#7ad0ff"), fase * (1 + k * 0.3))
        return
    g = z.lin((0, 200), (0, 370), [(0, col["s"]), (0.25, col["b"]), (0.65, col["b"]), (1, col["vientre"])])
    z(f'<path d="{CUERPO_AJ}" fill="{g}"/>')
    cl = z.clip(CUERPO_AJ)
    r = random.Random(3)
    z(f'<g clip-path="{cl}">')
    for _ in range(60):
        x, y = r.uniform(120, 940), r.uniform(210, 360)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(2, 6))}" fill="{col["s"]}" opacity="{r.uniform(0.15, 0.4):.2f}"/>')
    for k in range(10):   # pliegues costales
        x = 420 + k * 36
        z(f'<path d="M{x} 250 Q{x - 8} 300 {x} 345" stroke="{col["s"]}" stroke-width="3" fill="none" opacity="0.35"/>')
    z(f'<path d="{CUERPO_AJ}" fill="{z.lin((0, 200), (0, 300), [(0, "#ffffff", 0.35), (0.5, "#ffffff", 0)])}"/></g>')
    # cabeza: boca sonriente y ojo
    z(f'<path d="M96 318 Q150 336 220 318" stroke="{col["s"]}" stroke-width="5" fill="none" stroke-linecap="round"/>',
      f'<circle cx="168" cy="262" r="13" fill="{col["ojo"]}"/><circle cx="163" cy="257" r="4" fill="#ffffff"/>',
      f'<circle cx="168" cy="262" r="16" fill="none" stroke="{"#d8b040" if col is SALVAJE else col["s"]}" stroke-width="3" opacity="0.7"/>',
      f'<path d="M110 240 Q160 205 240 212" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.5" stroke-linecap="round"/>')
    for k, (ang, lg) in enumerate(((-160, 100), (-130, 118), (-100, 108))):
        _branquia(z, 250 + k * 8, 226, ang, lg, col, fase * (1 + k * 0.3))
    _pata(z, 690, 345, col, 0.9)
    if pata:
        _pata(z, HOMBRO[0], HOMBRO[1], col, 1.0)
    else:   # muñón
        z(f'<ellipse cx="{HOMBRO[0]}" cy="{HOMBRO[1] + 8}" rx="24" ry="16" fill="{col["b"]}"/>',
          f'<ellipse cx="{HOMBRO[0]}" cy="{HOMBRO[1] + 14}" rx="14" ry="8" fill="{col["branq"]}" opacity="0.45"/>')


def ajolote(n, col=ROSA, fase=0.0, pata=True, rayos=False):
    z = Lz(n, 1000, 520, **SALA)
    _ajolote(z, col, fase, pata, rayos)
    z.guardar(textura=not rayos)
    return _a(n)


def pata_sola(n, col=ROSA, rayos=False):
    """La pata delantera sola con el hombro en el CENTRO del lienzo (300×300): al escalarla, crece desde el hombro."""
    z = Lz(n, 300, 300, **SALA)
    _pata(z, 150, 150, col, 1.0, rayos=rayos)
    z.guardar(textura=False)
    return _a(n)


def ajolote_cara(n, fase=0.0):
    """El ajolote de frente: cabeza ancha, sonrisa, ojos pequeños a los lados y tres branquias como plumas por lado (900×700)."""
    z = Lz(n, 900, 700, **SALA)
    col = ROSA
    for k, (ang, lg) in enumerate(((-150, 210), (-120, 240), (-95, 220))):
        _branquia(z, 250, 300 - k * 20, ang - 5, lg, col, fase * (1 + 0.3 * k), 2.0)
        _branquia(z, 650, 300 - k * 20, -180 - ang + 5, lg, col, -fase * (1 + 0.3 * k), 2.0)
    z(f'<path d="M450 640 Q240 640 220 520 Q200 380 260 300 Q340 210 450 210 Q560 210 640 300 Q700 380 680 520 Q660 640 450 640 Z" '
      f'fill="{z.rad((400, 330), 420, [(0, col["l"]), (0.6, col["b"]), (1, col["s"])])}"/>')
    z('<path d="M270 470 Q450 560 630 470" stroke="#a84a60" stroke-width="10" fill="none" stroke-linecap="round"/>',
      '<path d="M300 486 Q450 548 600 486" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.4"/>')
    for x in (300, 600):
        z(f'<circle cx="{x}" cy="380" r="22" fill="#1a0a10"/><circle cx="{x - 7}" cy="372" r="7" fill="#ffffff"/>')
    z('<circle cx="420" cy="420" r="5" fill="#c86a80"/><circle cx="480" cy="420" r="5" fill="#c86a80"/>',
      '<ellipse cx="250" cy="440" rx="40" ry="22" fill="#ff8aa0" opacity="0.4"/><ellipse cx="650" cy="440" rx="40" ry="22" fill="#ff8aa0" opacity="0.4"/>',
      '<path d="M320 260 Q420 220 520 236" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.45" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def adn(n="adn"):
    """Doble hélice de ADN vertical con peldaños de colores (360×1000)."""
    z = Lz(n, 360, 1000, **SALA)
    cols = ("#2ff3ff", "#ff3df2", "#5dff8a", "#ffd23f")
    for k in range(40):
        y = 30 + k * 24
        a = k * 0.42
        x1, x2 = 180 + 130 * math.sin(a), 180 - 130 * math.sin(a)
        fr = math.cos(a)
        z(f'<path d="M{F(x1)} {F(y)} L{F(x2)} {F(y)}" stroke="{cols[k % 4]}" stroke-width="9" opacity="{0.5 + 0.4 * abs(fr):.2f}" stroke-linecap="round"/>')
    for sgn, col in ((1, "#7ad0ff"), (-1, "#ff8ac8")):
        pts = [(180 + sgn * 130 * math.sin(k * 0.42 / 2), 30 + k * 12) for k in range(80)]
        z(f'<path d="M{" L".join(f"{F(x)} {F(y)}" for x, y in pts)}" stroke="{col}" stroke-width="18" fill="none" stroke-linecap="round"/>',
          f'<path d="M{" L".join(f"{F(x - 3)} {F(y)}" for x, y in pts)}" stroke="#ffffff" stroke-width="5" fill="none" opacity="0.5"/>')
    z.guardar(textura=False)
    return _a(n)


def plano_ajolote(n="plano_ajolote"):
    """Plano azul (como de arquitecto) con el ajolote dibujado en líneas blancas y cotas, sin texto (1000×640)."""
    z = Lz(n, 1000, 640, **SALA)
    z(f'<rect x="10" y="10" width="980" height="620" rx="8" fill="{z.lin((0, 0), (1000, 640), [(0, "#1e5aa8"), (1, "#123a78")])}"/>')
    for x in range(40, 1000, 40):
        z(f'<path d="M{x} 20 L{x} 620" stroke="#ffffff" stroke-width="1" opacity="0.15"/>')
    for y in range(40, 640, 40):
        z(f'<path d="M20 {y} L980 {y}" stroke="#ffffff" stroke-width="1" opacity="0.15"/>')
    z(f'<g transform="translate(20 50)"><path d="{CUERPO_AJ}" fill="none" stroke="#ffffff" stroke-width="5"/>')
    for d in _pata_path(*HOMBRO):
        z(f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="4"/>')
    for d in _pata_path(690, 345, 0.9):
        z(f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="4"/>')
    z('<circle cx="168" cy="262" r="14" fill="none" stroke="#ffffff" stroke-width="4"/>',
      '<path d="M250 226 l-90 -50 M258 222 l-60 -90 M266 220 l-20 -100" stroke="#ffffff" stroke-width="4"/></g>',
      '<path d="M110 560 L995 560 M110 545 L110 575 M995 545 L995 575" stroke="#9ad8ff" stroke-width="4"/>',
      '<path d="M340 420 L340 520 M325 520 L355 520" stroke="#9ad8ff" stroke-width="4" stroke-dasharray="10 8"/>',
      '<circle cx="350" cy="370" r="80" fill="none" stroke="#9ad8ff" stroke-width="4" stroke-dasharray="12 8"/>')
    z.guardar(textura=True)
    return _a(n)


def interruptor(n, on):
    """Interruptor de pared (300×420): palanca arriba y luz verde (encendido) o abajo y apagado."""
    z = Lz(n, 300, 420, **SALA)
    z(f'<rect x="20" y="20" width="260" height="380" rx="30" fill="{z.lin((20, 20), (280, 400), [(0, "#f4f6f8"), (1, "#a8b0ba")])}"/>',
      '<rect x="95" y="90" width="110" height="240" rx="20" fill="#3a4048"/>')
    y = 120 if on else 210
    z(f'<rect x="105" y="{y}" width="90" height="90" rx="16" fill="{z.lin((0, y), (0, y + 90), [(0, "#ffffff"), (1, "#b8c0ca")])}"/>',
      f'<circle cx="150" cy="370" r="14" fill="{"#5dff8a" if on else "#5a2a2a"}"/>')
    if on:
        z('<circle cx="150" cy="370" r="30" fill="#5dff8a" opacity="0.35"/>')
    z.guardar(textura=True)
    return _a(n)


def trajinera(n="trajinera"):
    """Barca de fondo plano de los canales, con arco pintado de flores y colores (sin letras) (1000×520)."""
    z = Lz(n, 1000, 520, **SOL)
    z(f'<path d="M40 380 L960 380 L900 470 L100 470 Z" fill="{z.lin((0, 380), (0, 470), [(0, "#2a8a4a"), (1, "#145a2a")])}"/>',
      '<path d="M40 380 L960 380" stroke="#f2c230" stroke-width="12"/><path d="M80 420 L920 420" stroke="#e8302a" stroke-width="8"/>',
      '<rect x="120" y="260" width="20" height="120" fill="#7a4a2a"/><rect x="860" y="260" width="20" height="120" fill="#7a4a2a"/>',
      '<rect x="180" y="330" width="640" height="20" fill="#e8e0d0"/>')
    z(f'<path d="M90 270 Q500 120 910 270 L910 200 Q500 50 90 200 Z" fill="{z.lin((0, 50), (0, 270), [(0, "#ff5a8a"), (1, "#e8304a")])}"/>')
    r = random.Random(4)
    for k in range(9):
        x = 150 + k * 88
        y = 215 - 70 * math.sin(math.pi * (x - 90) / 820)
        c = r.choice(("#ffd23f", "#2ff3ff", "#5dff8a", "#ffffff", "#ff9a2a"))
        for a in range(0, 360, 72):
            z(f'<circle cx="{F(x + 13 * math.cos(math.radians(a)))}" cy="{F(y + 13 * math.sin(math.radians(a)))}" r="10" fill="{c}"/>')
        z(f'<circle cx="{x}" cy="{F(y)}" r="7" fill="#e8302a"/>')
    z('<path d="M90 200 Q500 50 910 200" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def _ahuejote(L, x, base, alto, ancho, col="#3a6a2a"):
    L.add(f'<path d="M{x} {base} L{x} {base - alto * 0.2}" stroke="#5a4a2a" stroke-width="{ancho * 0.15:.0f}"/>',
          f'<path d="M{x - ancho / 2:.0f} {base - alto * 0.15:.0f} Q{x - ancho * 0.6:.0f} {base - alto * 0.7:.0f} {x} {base - alto} '
          f'Q{x + ancho * 0.6:.0f} {base - alto * 0.7:.0f} {x + ancho / 2:.0f} {base - alto * 0.15:.0f} Z" fill="{col}"/>',
          f'<path d="M{x - ancho * 0.2:.0f} {base - alto * 0.3:.0f} Q{x - ancho * 0.3:.0f} {base - alto * 0.7:.0f} {x} {base - alto * 0.95:.0f}" '
          f'stroke="#8ab85a" stroke-width="6" fill="none" opacity="0.6"/>')


def bg_xochimilco(L, sem=1302):
    """Canal de Xochimilco: cielo, árboles altos y delgados en las orillas (chinampas) y el agua verde con reflejos; agua desde y≈1120."""
    w, h = L.w, L.h
    yw = 1120
    L.add(L.rect(L.lg((0, "#5aa8e0"), (0.6, "#b8e0f4"), (1, "#e8f4f0")), h=yw))
    L.add(L.luz(780, 300, 400, 400, "#fff6d8", 0.6))
    L.add(f'<path d="M-20 {yw} L-20 820 Q200 780 400 840 Q700 800 1100 840 L1100 {yw} Z" fill="#7aa86a" opacity="0.6"/>')
    r = random.Random(sem)
    for k in range(9):
        x = 40 + k * 125 + r.uniform(-20, 20)
        _ahuejote(L, x, 1000, r.uniform(380, 520), 70, "#5a8a4a")
    L.add(L.bruma(900, 220, "#e8f4f0", 0.45))
    for x, alto in ((60, 900), (220, 760), (870, 820), (1020, 940)):
        _ahuejote(L, x, yw + 10, alto, 120, "#2e5a24")
    L.add(f'<path d="M-20 {yw + 20} L300 {yw - 20} L300 {yw + 40} L-20 {yw + 80} Z M1100 {yw + 20} L780 {yw - 20} L780 {yw + 40} L1100 {yw + 80} Z" fill="#4a7a3a"/>')
    L.add(L.rect(L.lg((0, "#4a7a5a"), (0.4, "#2e5a44"), (1, "#163a2e")), y=yw, h=h - yw))
    for _ in range(70):
        x, y = r.uniform(-40, w), r.uniform(yw + 10, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} q40 -6 80 0" stroke="#a8d8b8" stroke-width="3" fill="none" opacity="{r.uniform(0.2, 0.5):.2f}"/>')
    for _ in range(25):   # lirios flotando
        x, y = r.uniform(0, w), r.uniform(yw + 200, h)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(20, 40):.0f}" ry="{r.uniform(6, 12):.0f}" fill="#3a8a3a" opacity="0.8"/>')
    return {}


def bg_agua_dulce(L, sem=1303):
    """Bajo el agua de un lago: luz verdosa que baja en rayos, plantas y fondo de lodo (y≈1480)."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#5aa890"), (0.5, "#2a6a5a"), (1, "#123a30"))))
    for k in range(6):
        x = 100 + k * 180
        L.add(f'<path d="M{x} -20 L{x + 120} -20 L{x + 300} {h} L{x + 60} {h} Z" fill="#d8ffe8" opacity="0.06"/>')
    r = random.Random(sem)
    L.add(L.bruma(900, 400, "#8ad0b0", 0.25))
    L.add(f'<path d="M-20 1480 Q300 1440 600 1470 Q860 1440 1100 1470 L1100 {h} L-20 {h} Z" fill="{L.lg((0, "#5a5a3a"), (1, "#2a2a1a"))}"/>')
    for _ in range(16):
        x = r.uniform(0, w)
        alto = r.uniform(300, 700)
        L.add(f'<path d="M{x:.0f} 1490 Q{x + r.uniform(-60, 60):.0f} {1490 - alto / 2:.0f} {x + r.uniform(-30, 30):.0f} {1490 - alto:.0f}" stroke="#3a8a4a" stroke-width="{r.uniform(8, 16):.0f}" fill="none" opacity="0.8"/>')
        for j in range(5):
            yy = 1490 - alto * (0.2 + j * 0.15)
            L.add(f'<ellipse cx="{x + 20:.0f}" cy="{yy:.0f}" rx="26" ry="9" fill="#4a9a5a" opacity="0.7" transform="rotate(-30 {x + 20:.0f} {yy:.0f})"/>')
    for _ in range(40):
        L.add(f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, 1400):.0f}" r="{r.uniform(2, 6):.0f}" fill="#e8fff4" opacity="{r.uniform(0.2, 0.5):.2f}"/>')
    L.add(L.oscuridad(540, 900, 900, 1300, "#041410", 0.6, 0.0, 0.2))
    return {}


def pecera(n="pecera"):
    """Acuario de laboratorio con grava y una planta; el agua es translúcida para poner el ajolote delante (900×620)."""
    z = Lz(n, 900, 620, **SALA)
    z(f'<rect x="40" y="60" width="820" height="520" fill="{z.lin((0, 60), (0, 580), [(0, "#9ae0e8", 0.5), (1, "#3a8a9a", 0.6)])}"/>',
      f'<path d="M40 500 Q300 470 600 500 Q760 480 860 500 L860 580 L40 580 Z" fill="{z.lin((0, 480), (0, 580), [(0, "#c8b080"), (1, "#8a7048")])}"/>',
      '<path d="M700 500 Q690 380 720 260 M720 500 Q760 400 740 300" stroke="#3a9a4a" stroke-width="14" fill="none"/>',
      '<rect x="40" y="60" width="820" height="520" fill="none" stroke="#d8e4ea" stroke-width="14"/>',
      '<rect x="30" y="40" width="840" height="30" rx="6" fill="#4a525c"/>',
      '<path d="M70 100 L70 540" stroke="#ffffff" stroke-width="14" opacity="0.35" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def brazo_cicatriz():
    """El antebrazo de la biblioteca con una cicatriz rosada cosida (para «nos queda una cicatriz»)."""
    s = ('<path d="M420 350 Q640 300 860 340" stroke="#c86a6a" stroke-width="30" fill="none" stroke-linecap="round" opacity="0.85"/>'
         '<path d="M420 350 Q640 300 860 340" stroke="#f6b8b0" stroke-width="12" fill="none" stroke-linecap="round"/>')
    for k in range(10):
        x = 450 + k * 42
        s += f'<path d="M{x} 296 L{x + 8} 366" stroke="#a04a4a" stroke-width="6" stroke-linecap="round" opacity="0.75"/>'
    return _encima("brazo_liso", "brazo_cicatriz", s)


# =========================================================================== 03 · el manuscrito Voynich
TINTA = "#4a3420"


def _glifo(x, y, s, r, col=TINTA, w=2.2):
    """Un signo inventado (no es la escritura real del manuscrito): bucles, ganchos y colas combinados al azar."""
    out = []
    t = r.randint(0, 6)
    if t == 0:
        out.append(f'M{F(x)} {F(y)} q{F(5 * s)} {F(-9 * s)} {F(9 * s)} 0 q{F(-4 * s)} {F(9 * s)} {F(-9 * s)} 0')
    elif t == 1:
        out.append(f'M{F(x)} {F(y + 4 * s)} q{F(3 * s)} {F(-12 * s)} {F(7 * s)} {F(-4 * s)} l0 {F(10 * s)}')
    elif t == 2:   # «horca» alta con bucle
        out.append(f'M{F(x)} {F(y + 4 * s)} l{F(2 * s)} {F(-18 * s)} q{F(6 * s)} {F(-4 * s)} {F(8 * s)} {F(4 * s)} l{F(-2 * s)} {F(14 * s)} '
                   f'M{F(x - 3 * s)} {F(y - 6 * s)} l{F(16 * s)} 0')
    elif t == 3:
        out.append(f'M{F(x)} {F(y)} q{F(5 * s)} {F(-9 * s)} {F(9 * s)} 0 q{F(-2 * s)} {F(5 * s)} {F(-1 * s)} {F(12 * s)}')
    elif t == 4:
        out.append(f'M{F(x)} {F(y + 3 * s)} c{F(2 * s)} {F(-10 * s)} {F(8 * s)} {F(-10 * s)} {F(8 * s)} {F(-2 * s)} c0 {F(6 * s)} {F(-6 * s)} {F(6 * s)} {F(-8 * s)} {F(3 * s)}')
    elif t == 5:
        out.append(f'M{F(x)} {F(y + 4 * s)} l{F(3 * s)} {F(-8 * s)} l{F(3 * s)} {F(8 * s)} l{F(3 * s)} {F(-8 * s)}')
    else:
        out.append(f'M{F(x + 4 * s)} {F(y - 4 * s)} a{F(4 * s)} {F(4 * s)} 0 1 0 0.1 0 M{F(x + 8 * s)} {F(y - 4 * s)} q{F(4 * s)} {F(4 * s)} {F(2 * s)} {F(10 * s)}')
    return f'<path d="{" ".join(out)}" stroke="{col}" stroke-width="{F(w * s / 2.5)}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'


def _lineas(x0, y0, x1, n, s, r, sep=None, col=TINTA):
    sep = sep or 22 * s / 2.5
    out = []
    for k in range(n):
        y = y0 + k * sep
        x = x0
        while x < x1 - 14 * s / 2.5:
            for _ in range(r.randint(2, 5)):
                out.append(_glifo(x, y, s / 2.5, r, col))
                x += 11 * s / 2.5
            x += 9 * s / 2.5
    return "".join(out)


def _planta(cx, cy, s, r):
    """Planta inventada al estilo de un herbario antiguo: raíz bulbosa, tallo, hojas raras y una flor."""
    out = (f'<path d="M{F(cx)} {F(cy)} Q{F(cx - 60 * s)} {F(cy + 40 * s)} {F(cx - 30 * s)} {F(cy + 80 * s)} Q{F(cx)} {F(cy + 100 * s)} {F(cx + 40 * s)} {F(cy + 70 * s)} '
           f'Q{F(cx + 60 * s)} {F(cy + 30 * s)} {F(cx)} {F(cy)} Z" fill="#b88a5a" stroke="{TINTA}" stroke-width="{F(2 * s)}"/>')
    for k in range(5):
        a = math.radians(100 + k * 30)
        out += f'<path d="M{F(cx + (k - 2) * 12 * s)} {F(cy + 80 * s)} q{F(math.cos(a) * 30 * s)} {F(40 * s)} {F(math.cos(a) * 50 * s)} {F(70 * s)}" stroke="{TINTA}" stroke-width="{F(2 * s)}" fill="none"/>'
    out += f'<path d="M{F(cx)} {F(cy)} Q{F(cx + 10 * s)} {F(cy - 120 * s)} {F(cx)} {F(cy - 240 * s)}" stroke="#5a7a3a" stroke-width="{F(5 * s)}" fill="none"/>'
    for k in range(4):
        y = cy - 50 * s - k * 45 * s
        for sgn in (-1, 1):
            L = r.uniform(60, 95) * s
            out += (f'<path d="M{F(cx)} {F(y)} Q{F(cx + sgn * L * 0.6)} {F(y - 30 * s)} {F(cx + sgn * L)} {F(y + 5 * s)} Q{F(cx + sgn * L * 0.5)} {F(y + 18 * s)} {F(cx)} {F(y)} Z" '
                    f'fill="{r.choice(("#6a9a4a", "#4a7a5a", "#7aa85a"))}" stroke="{TINTA}" stroke-width="{F(1.6 * s)}" opacity="0.9"/>')
    fy = cy - 250 * s
    for a in range(0, 360, 45):
        out += f'<ellipse cx="{F(cx + 22 * s * math.cos(math.radians(a)))}" cy="{F(fy + 22 * s * math.sin(math.radians(a)))}" rx="{F(16 * s)}" ry="{F(9 * s)}" fill="#5a7ac0" stroke="{TINTA}" stroke-width="{F(1.4 * s)}" transform="rotate({a} {F(cx + 22 * s * math.cos(math.radians(a)))} {F(fy + 22 * s * math.sin(math.radians(a)))})"/>'
    out += f'<circle cx="{F(cx)}" cy="{F(fy)}" r="{F(12 * s)}" fill="#c84a2a" stroke="{TINTA}" stroke-width="{F(1.4 * s)}"/>'
    return out


def _estrellas(cx, cy, R, r):
    """Mapa de estrellas inventado: círculos concéntricos, sectores y estrellas de ocho puntas."""
    out = f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(R)}" fill="#e8d8b0" stroke="{TINTA}" stroke-width="3"/>'
    for k, rr in enumerate((R * 0.78, R * 0.55, R * 0.3)):
        out += f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(rr)}" fill="{("#b8c8e0", "#e8d8b0", "#d8b860")[k]}" stroke="{TINTA}" stroke-width="2.5"/>'
    for k in range(12):
        a = math.radians(k * 30)
        out += f'<path d="M{F(cx + R * 0.55 * math.cos(a))} {F(cy + R * 0.55 * math.sin(a))} L{F(cx + R * math.cos(a))} {F(cy + R * math.sin(a))}" stroke="{TINTA}" stroke-width="2"/>'
    for k in range(12):
        a = math.radians(k * 30 + 15)
        x, y = cx + R * 0.67 * math.cos(a), cy + R * 0.67 * math.sin(a)
        pts = []
        for j in range(16):
            rr = (R * 0.07 if j % 2 == 0 else R * 0.03)
            pts.append((x + rr * math.cos(math.radians(j * 22.5)), y + rr * math.sin(math.radians(j * 22.5))))
        out += f'<path d="{_poly(pts)}" fill="#f2c230" stroke="{TINTA}" stroke-width="1.5"/>'
    for k in range(8):
        a = math.radians(k * 45)
        x, y = cx + R * 0.42 * math.cos(a), cy + R * 0.42 * math.sin(a)
        out += f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(R * 0.035)}" fill="#f2c230" stroke="{TINTA}" stroke-width="1.5"/>'
    for k in range(16):
        a = math.radians(k * 22.5)
        out += f'<path d="M{F(cx + R * 0.12 * math.cos(a))} {F(cy + R * 0.12 * math.sin(a))} L{F(cx + R * 0.28 * math.cos(a))} {F(cy + R * 0.28 * math.sin(a))}" stroke="#c88a20" stroke-width="3"/>'
    out += f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(R * 0.12)}" fill="#f2c230" stroke="{TINTA}" stroke-width="2"/>'
    return out


def _banos(x0, y0, w, h, r):
    """Piscinas verdes unidas por tubos, con figuritas de pelo largo y túnica dentro (dibujo inventado y sencillo)."""
    out = ""
    pools = [(x0 + w * 0.25, y0 + h * 0.3), (x0 + w * 0.72, y0 + h * 0.42), (x0 + w * 0.4, y0 + h * 0.78)]
    out += (f'<path d="M{F(pools[0][0])} {F(pools[0][1])} Q{F(x0 + w * 0.5)} {F(y0 + h * 0.15)} {F(pools[1][0])} {F(pools[1][1])} '
            f'M{F(pools[1][0])} {F(pools[1][1])} Q{F(x0 + w * 0.75)} {F(y0 + h * 0.75)} {F(pools[2][0])} {F(pools[2][1])}" stroke="#4a8a5a" stroke-width="{F(w * 0.05)}" fill="none"/>'
            f'<path d="M{F(pools[0][0])} {F(pools[0][1])} Q{F(x0 + w * 0.5)} {F(y0 + h * 0.15)} {F(pools[1][0])} {F(pools[1][1])} '
            f'M{F(pools[1][0])} {F(pools[1][1])} Q{F(x0 + w * 0.75)} {F(y0 + h * 0.75)} {F(pools[2][0])} {F(pools[2][1])}" stroke="{TINTA}" stroke-width="2" fill="none"/>')
    for px, py in pools:
        rx, ry = w * 0.21, h * 0.1
        out += f'<ellipse cx="{F(px)}" cy="{F(py)}" rx="{F(rx)}" ry="{F(ry)}" fill="#6ab08a" stroke="{TINTA}" stroke-width="2.5"/>'
        u = w / 300   # figuritas con túnica, de cintura para arriba saliendo del agua
        for j in range(3):
            fx = px - rx * 0.55 + j * rx * 0.55
            fy = py + ry * 0.2
            out += (f'<path d="M{F(fx - 9 * u)} {F(fy - 42 * u)} Q{F(fx - 15 * u)} {F(fy - 24 * u)} {F(fx - 12 * u)} {F(fy - 18 * u)} L{F(fx + 12 * u)} {F(fy - 18 * u)} Q{F(fx + 15 * u)} {F(fy - 24 * u)} {F(fx + 9 * u)} {F(fy - 42 * u)} Z" fill="#7a4a2a"/>'
                    f'<path d="M{F(fx - 11 * u)} {F(fy)} L{F(fx - 9 * u)} {F(fy - 26 * u)} Q{F(fx)} {F(fy - 31 * u)} {F(fx + 9 * u)} {F(fy - 26 * u)} L{F(fx + 11 * u)} {F(fy)} Z" '
                    f'fill="{("#c8603a", "#5a7ac0", "#d8a83a")[j]}" stroke="{TINTA}" stroke-width="1.5"/>'
                    f'<circle cx="{F(fx)}" cy="{F(fy - 40 * u)}" r="{F(9 * u)}" fill="#f0c8a8" stroke="{TINTA}" stroke-width="1.5"/>')
        out += (f'<path d="M{F(px - rx)} {F(py + ry * 0.15)} A{F(rx)} {F(ry * 0.85)} 0 0 0 {F(px + rx)} {F(py + ry * 0.15)} Z" fill="#6ab08a" opacity="0.9" stroke="{TINTA}" stroke-width="2.5"/>'
                f'<path d="M{F(px - rx * 0.6)} {F(py + ry * 0.4)} q{F(rx * 0.3)} -6 {F(rx * 0.6)} 0 t{F(rx * 0.6)} 0" stroke="#d8f0e0" stroke-width="2" fill="none"/>')
    return out


def _vitela(z, x, y, w, h, sem):
    """Hoja de pergamino envejecida: color crema, manchas y bordes oscurecidos."""
    r = random.Random(sem)
    z(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{z.rad((x + w * 0.45, y + h * 0.4), max(w, h) * 0.8, [(0, "#f4e6c4"), (0.7, "#e2cc9a"), (1, "#b8945a")])}"/>')
    for _ in range(10):
        z(f'<ellipse cx="{F(x + r.uniform(0, w))}" cy="{F(y + r.uniform(0, h))}" rx="{F(r.uniform(20, 70))}" ry="{F(r.uniform(14, 50))}" fill="#a8844a" opacity="{r.uniform(0.06, 0.16):.2f}"/>')


def pagina(n, tipo, sem=1):
    """Una página del libro, de cerca (720×980): texto inventado + dibujo (planta, estrellas o piscinas)."""
    z = Lz(n, 720, 980, **SALA)
    r = random.Random(sem)
    _vitela(z, 10, 10, 700, 960, sem)
    if tipo == "planta":
        z(_lineas(70, 90, 650, 3, 3.2, r, 46), _planta(360, 560, 1.45, r))
        z(_lineas(80, 860, 640, 2, 3.0, r, 44))
    elif tipo == "estrellas":
        z(_estrellas(360, 500, 300, r), _lineas(70, 90, 650, 2, 3.2, r, 46), _lineas(70, 860, 650, 2, 3.2, r, 46))
    else:
        z(_banos(60, 160, 600, 720, r), _lineas(70, 80, 650, 2, 3.2, r, 46), _lineas(80, 900, 640, 1, 3.0, r, 44))
    z(f'<rect x="10" y="10" width="700" height="960" fill="none" stroke="#8a6a3a" stroke-width="6" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def voynich_abierto(n, tipo, sem=2):
    """El libro abierto (1300×820): página izquierda con texto y una planta pequeña, derecha con el dibujo grande."""
    z = Lz(n, 1300, 820, **SALA)
    r = random.Random(sem)
    z(f'<path d="M40 90 Q340 50 650 110 Q960 50 1260 90 L1270 770 Q960 730 650 790 Q340 730 30 770 Z" fill="#7a5a3a"/>')
    for side in (0, 1):
        x0 = 60 if side == 0 else 655
        _vitela(z, x0, 100, 585, 660, sem + side)
    z(f'<path d="M650 100 L650 770" stroke="#5a3a1a" stroke-width="6" opacity="0.5"/>',
      f'<rect x="590" y="100" width="120" height="670" fill="{z.lin((590, 0), (710, 0), [(0, "#000000", 0), (0.5, "#2a1a08", 0.35), (1, "#000000", 0)])}"/>')
    z(_lineas(100, 150, 600, 6, 2.6, r, 34), _planta(350, 600, 0.75, r), _lineas(100, 690, 600, 2, 2.6, r, 34))
    if tipo == "planta":
        z(_planta(950, 560, 1.2, r), _lineas(700, 150, 1200, 3, 2.6, r, 34))
    elif tipo == "estrellas":
        z(_estrellas(950, 440, 250, r), _lineas(700, 720, 1200, 1, 2.6, r, 34))
    else:
        z(_banos(690, 160, 540, 580, r))
    z('<path d="M60 100 Q340 70 650 110" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.35"/>')
    z.guardar(textura=True)
    return _a(n)


def voynich_cerrado(n="voynich_cerrado"):
    """El libro cerrado de frente (760×920): tapa flexible de pergamino claro y gastado, con el grosor de las hojas a la derecha."""
    z = Lz(n, 760, 920, **SALA)
    z('<ellipse cx="380" cy="880" rx="330" ry="26" fill="#000000" opacity="0.3" filter="url(#blur8)"/>',
      f'<path d="M110 90 L660 70 L700 110 L700 860 L150 880 L110 840 Z" fill="{z.lin((0, 0), (0, 900), [(0, "#e8dab8"), (1, "#c8b088")])}"/>')
    for k in range(9):
        z(f'<path d="M{660 + k * 4.4} {74 + k * 4.4} L{660 + k * 4.4} {852 + k * 1}" stroke="#a88a5a" stroke-width="1.2" opacity="0.6"/>')
    cub = "M80 100 Q90 70 140 68 L630 60 Q668 62 670 100 L676 830 Q676 868 640 870 L140 880 Q90 880 84 840 Z"
    z(f'<path d="{cub}" fill="{z.lin((80, 60), (680, 880), [(0, "#f4e8cc"), (0.55, "#dcc89a"), (1, "#b8986a")])}"/>')
    cl = z.clip(cub)
    r = random.Random(9)
    z(f'<g clip-path="{cl}">')
    for _ in range(22):
        z(f'<ellipse cx="{F(r.uniform(80, 680))}" cy="{F(r.uniform(60, 880))}" rx="{F(r.uniform(20, 90))}" ry="{F(r.uniform(14, 60))}" fill="#a8844a" opacity="{r.uniform(0.06, 0.18):.2f}"/>')
    z(f'<path d="{cub}" fill="none" stroke="#8a6a3a" stroke-width="18" opacity="0.35"/>',
      '<path d="M120 110 L120 840" stroke="#a88a5a" stroke-width="6" opacity="0.4"/></g>',
      '<path d="M110 100 Q120 80 200 78" stroke="#ffffff" stroke-width="8" fill="none" opacity="0.5" stroke-linecap="round"/>',
      '<path d="M676 460 L740 470 M740 470 q14 10 0 24" stroke="#8a6a3a" stroke-width="6" fill="none" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def glifos(n="glifos", sem=5):
    """Una línea de letra inventada, enorme, sobre pergamino (1300×360)."""
    z = Lz(n, 1300, 360, **SALA)
    _vitela(z, 0, 0, 1300, 360, sem)
    r = random.Random(sem)
    x = 70
    while x < 1060:
        for _ in range(r.randint(3, 4)):
            z(_glifo(x, 210, 7.0, r, TINTA, 2.6))
            x += 80
        x += 60
    z.guardar(textura=True)
    return _a(n)


def lupa(n="lupa"):
    """Lupa antigua con mango de madera (500×760), el cristal arriba."""
    z = Lz(n, 500, 760, **SALA)
    z(f'<path d="M300 430 L430 720" stroke="{z.lin((300, 0), (430, 0), [(0, "#8a5a2a"), (1, "#4a2a10")])}" stroke-width="56" stroke-linecap="round"/>',
      '<path d="M296 440 L420 706" stroke="#c88a4a" stroke-width="12" opacity="0.6" stroke-linecap="round"/>',
      f'<circle cx="220" cy="240" r="200" fill="#bfe6ff" opacity="0.25"/>',
      f'<circle cx="220" cy="240" r="200" fill="none" stroke="{z.lin((20, 40), (420, 440), [(0, "#f6d878"), (0.5, "#b8862a"), (1, "#6a4a10")])}" stroke-width="30"/>',
      '<path d="M100 170 Q140 90 230 70" stroke="#ffffff" stroke-width="16" fill="none" opacity="0.6" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def muestra_c14(n="muestra_c14"):
    """Tubo de ensayo con una tirita de pergamino dentro y una lengua de llama azul (que «quema» la muestra) (360×760)."""
    z = Lz(n, 360, 760, **SALA)
    z(f'<path d="M110 80 L110 600 Q110 680 180 680 Q250 680 250 600 L250 80 Z" fill="#dff4ff" opacity="0.35"/>',
      '<path d="M110 80 L110 600 Q110 680 180 680 Q250 680 250 600 L250 80" stroke="#c8e0ee" stroke-width="8" fill="none"/>',
      '<rect x="95" y="60" width="170" height="30" rx="8" fill="#9aa4b0"/>',
      '<rect x="160" y="420" width="40" height="200" rx="6" fill="#e8d4a8" stroke="#a8844a" stroke-width="3" transform="rotate(8 180 520)"/>',
      '<path d="M130 120 L130 600" stroke="#ffffff" stroke-width="10" opacity="0.5" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def maquina_cifrar(n="maquina_cifrar"):
    """Máquina de cifrar genérica de las guerras: caja de madera, tres rotores arriba, tablero de letras luminosas y teclado (900×620)."""
    z = Lz(n, 900, 620, **SALA)
    z(f'<path d="M80 260 L820 260 L860 560 L40 560 Z" fill="{z.lin((0, 260), (0, 560), [(0, "#6a4a2a"), (1, "#3a2410")])}"/>',
      f'<path d="M120 280 L780 280 L800 400 L100 400 Z" fill="#2a2a2e"/>')
    for k in range(3):
        x = 330 + k * 90
        z(f'<rect x="{x}" y="150" width="60" height="130" rx="10" fill="{z.lin((x, 0), (x + 60, 0), [(0, "#5a5e66"), (0.5, "#c8ccd4"), (1, "#4a4e56")])}"/>')
        for j in range(8):
            z(f'<path d="M{x} {162 + j * 15} L{x + 60} {162 + j * 15}" stroke="#2a2a2e" stroke-width="3"/>')
    for row in range(3):
        for k in range(9 - row):
            x, y = 170 + k * 64 + row * 32, 315 + row * 30
            z(f'<circle cx="{x}" cy="{y}" r="11" fill="{"#ffd23f" if (k + row) % 7 == 3 else "#5a5a50"}"/>')
    for row in range(3):
        for k in range(9 - row):
            x, y = 150 + k * 70 + row * 35, 440 + row * 40
            z(f'<circle cx="{x}" cy="{y}" r="17" fill="#1a1a1e"/><circle cx="{x}" cy="{y - 3}" r="13" fill="#e8e4d8"/>')
    z('<path d="M90 268 L810 268" stroke="#c88a4a" stroke-width="6" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def candado(n="candado"):
    z = Lz(n, 420, 560, **SALA)
    z(f'<path d="M110 260 L110 170 Q110 60 210 60 Q310 60 310 170 L310 260" stroke="{z.lin((100, 0), (320, 0), [(0, "#9aa4b0"), (0.5, "#e8ecf2"), (1, "#6a727e")])}" stroke-width="44" fill="none"/>',
      f'<rect x="60" y="240" width="300" height="280" rx="36" fill="{z.lin((60, 240), (360, 520), [(0, "#f6d878"), (0.5, "#c8902a"), (1, "#7a5010")])}"/>',
      '<circle cx="210" cy="360" r="30" fill="#3a2a10"/><path d="M200 370 L190 440 L230 440 L220 370 Z" fill="#3a2a10"/>',
      '<path d="M90 280 Q100 250 140 250" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.5" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def bocadillo(n="bocadillo", sem=7):
    """Bocadillo de diálogo con letra inventada dentro (idioma perdido) (700×480)."""
    z = Lz(n, 700, 480, **SALA)
    z('<path d="M80 60 L620 60 Q660 60 660 100 L660 320 Q660 360 620 360 L260 360 L160 450 L190 360 L80 360 Q40 360 40 320 L40 100 Q40 60 80 60 Z" fill="#f4ead2" stroke="#8a6a3a" stroke-width="6"/>')
    r = random.Random(sem)
    z(_lineas(90, 160, 620, 3, 4.5, r, 70))
    z.guardar(textura=True)
    return _a(n)


def gorro_bufon(n="gorro_bufon"):
    """Gorro de bufón de tres puntas con cascabeles (broma) (700×560)."""
    z = Lz(n, 700, 560, **SALA)
    z('<path d="M150 470 Q200 300 60 150 Q240 220 300 380 Z" fill="#c8302a"/>', '<path d="M550 470 Q500 300 640 150 Q460 220 400 380 Z" fill="#2a5ac8"/>',
      '<path d="M220 470 Q300 260 350 60 Q400 260 480 470 Z" fill="#f2c230"/>',
      f'<path d="M140 450 Q350 520 560 450 L560 510 Q350 560 140 510 Z" fill="{z.lin((0, 450), (0, 540), [(0, "#7a2a8a"), (1, "#4a1a5a")])}"/>')
    for x, y in ((60, 150), (350, 60), (640, 150)):
        z(f'<circle cx="{x}" cy="{y}" r="30" fill="{z.rad((x - 8, y - 8), 34, [(0, "#fff6c0"), (0.5, "#e8b830"), (1, "#8a6010")])}"/>',
          f'<path d="M{x - 12} {y + 8} L{x + 12} {y + 8}" stroke="#5a3a08" stroke-width="4"/>')
    z.guardar(textura=True)
    return _a(n)


def vitrina(n="vitrina", sem=3):
    """Vitrina de museo sobre peana con el libro abierto dentro (700×1000); apoyo en el borde inferior."""
    z = Lz(n, 700, 1000, **SALA)
    r = random.Random(sem)
    z(f'<rect x="170" y="560" width="360" height="420" fill="{z.lin((170, 0), (530, 0), [(0, "#3a2a1e"), (0.5, "#6a4a32"), (1, "#2a1a10")])}"/>',
      '<rect x="140" y="530" width="420" height="40" fill="#4a3424"/>')
    z(f'<path d="M180 470 Q260 440 350 470 Q440 440 520 470 L520 530 L180 530 Z" fill="#7a5a3a"/>')
    z(f'<path d="M190 474 Q262 448 346 474 L346 528 L190 528 Z" fill="#ead8b0"/><path d="M354 474 Q438 448 510 474 L510 528 L354 528 Z" fill="#ead8b0"/>')
    z(_lineas(200, 488, 340, 2, 1.2, r, 12), _planta(430, 515, 0.18, r))
    z(f'<rect x="150" y="200" width="400" height="330" fill="#cfefff" opacity="0.18"/>',
      '<rect x="150" y="200" width="400" height="330" fill="none" stroke="#d8e4ea" stroke-width="6"/>',
      '<path d="M190 220 L250 220 L180 360 Z" fill="#ffffff" opacity="0.25"/>',
      '<rect x="140" y="180" width="420" height="24" fill="#3a2a1e"/>')
    z.guardar(textura=True)
    return _a(n)


LIBRERO = _pj(nombre="librero", peinado="peinado60", pelo="#2a1a10", barba="#2a1a10", top=mat("#6a5038", "#9a7a58", "#3a2a1a"), prenda="abrigo",
              pant=mat("#4a4038"), edad=47, piel=PIEL4, calzado="zapato", bota=mat("#2a1a10"))
DESCIFRADORA = _pj(nombre="descif", fem=True, peinado="mono", pelo="#3a2418", top=mat("#5a6a4a", "#8a9a72", "#2e3a24"), prenda="chaqueta",
                   pant=mat("#3a3a30"), edad=30, piel=PIEL4)
LINGUISTA = _pj(nombre="ling", peinado="corto", pelo="#6a6a6a", top=mat("#8a5a3a", "#b88a5e", "#4a2e1a"), prenda="jersey", pant=mat("#3a3a40"), edad=60, piel=PIEL2)


def bg_villa(L, sem=1304):
    """Campiña cerca de Roma hacia 1912: cielo cálido, colinas, cipreses y una villa ocre con arcos; suelo a y≈1400."""
    w, h = L.w, L.h
    ys = 1400
    L.add(L.rect(L.lg((0, "#7ab0d8"), (0.5, "#f2d8b0"), (1, "#f6e2c0")), h=ys))
    L.add(L.luz(220, 520, 420, 420, "#fff0c8", 0.8))
    L.add(f'<path d="M-20 1000 Q200 900 420 960 Q700 880 1100 950 L1100 {ys} L-20 {ys} Z" fill="#a8b888" opacity="0.7"/>',
          f'<path d="M-20 1120 Q300 1040 600 1100 Q860 1050 1100 1110 L1100 {ys} L-20 {ys} Z" fill="#7a9a5a"/>')
    L.add('<rect x="380" y="760" width="520" height="340" fill="#e2b878"/><path d="M360 770 L640 650 L920 770 Z" fill="#b8603a"/>',
          '<rect x="560" y="640" width="160" height="140" fill="#e8c088"/><path d="M548 650 L640 600 L732 650 Z" fill="#a8502a"/>')
    for k in range(6):
        x = 410 + k * 82
        L.add(f'<path d="M{x} 1100 L{x} 960 Q{x + 30} 920 {x + 60} 960 L{x + 60} 1100 Z" fill="#6a4a2a" opacity="0.8"/>')
        L.add(f'<rect x="{x + 10}" y="820" width="40" height="70" fill="#5a4a3a" opacity="0.8"/>')
    r = random.Random(sem)
    for x, alto in ((120, 560), (220, 640), (300, 520), (960, 600), (1040, 520)):
        L.add(f'<path d="M{x} {ys - 260} Q{x - 46} {ys - 260 - alto * 0.5} {x} {ys - 260 - alto} Q{x + 46} {ys - 260 - alto * 0.5} {x} {ys - 260} Z" fill="#2e4a24"/>')
    L.add(L.bruma(1100, 160, "#fff0d0", 0.35))
    L.add(L.rect(L.lg((0, "#c8a46a"), (1, "#8a6a3a")), y=ys - 260, h=h - ys + 260))
    for _ in range(40):
        x, y = r.uniform(-50, w), r.uniform(ys - 240, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} q30 -10 60 0" stroke="#e8c890" stroke-width="3" fill="none" opacity="0.5"/>')
    return {}


def bg_biblioteca(L, sem=1305):
    """Biblioteca antigua: estanterías altas llenas de libros, luz cálida de lámparas y suelo de madera a y≈1450."""
    w, h = L.w, L.h
    ys = 1450
    L.add(L.rect(L.lg((0, "#2a1a10"), (1, "#4a3020")), h=ys))
    r = random.Random(sem)
    for col in range(4):
        x0 = 20 + col * 265
        L.add(f'<rect x="{x0}" y="200" width="245" height="{ys - 260}" fill="#3a2414"/>')
        for fila in range(9):
            y = 230 + fila * 130
            L.add(f'<rect x="{x0}" y="{y + 110}" width="245" height="14" fill="#6a4a2a"/>')
            x = x0 + 8
            while x < x0 + 235:
                bw = r.uniform(12, 24)
                bh = r.uniform(70, 108)
                L.add(f'<rect x="{x:.0f}" y="{y + 110 - bh:.0f}" width="{bw:.0f}" height="{bh:.0f}" fill="{r.choice(("#7a2a1e", "#2a4a6a", "#5a4a2a", "#3a5a3a", "#8a6a3a", "#4a2a3a"))}"/>')
                x += bw + 1
    L.add(L.bruma(700, 600, "#ffd8a0", 0.12))
    for x in (270, 810):
        L.add(L.luz(x, 260, 260, 300, "#ffd08a", 0.6), f'<circle cx="{x}" cy="250" r="26" fill="#fff0c8"/>', f'<path d="M{x} 0 L{x} 224" stroke="#2a1a0a" stroke-width="4"/>')
    L.add(L.rect(L.lg((0, "#6a4228"), (1, "#3a2414")), y=ys, h=h - ys))
    for k in range(10):
        L.add(f'<path d="M{k * 120} {ys} L{k * 120 - 200} {h}" stroke="#2a1a0a" stroke-width="3" opacity="0.5"/>')
    L.add(L.oscuridad(540, 1000, 800, 1200, "#0a0604", 0.75, 0.0, 0.25))
    return {}


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # 01
    for i, f in enumerate((0, 20, 40)):
        saturno_polo(f"saturno_polo_{'abc'[i]}", fase=f)
        hex_cerca(f"hex_cerca_{'abc'[i]}", f)
    saturno_polo("saturno_polo_dorado", ("#e8c060", "#b8862a"), 10)
    hex_cerca("hex_cerca_dorado", 10, ("#e8c060", "#b8862a"))
    ilus.bg_espacio_rico("bg_esp_saturno", "ambar", 12)   # cielos sin suelo para los planos del espacio
    ilus.bg_espacio_rico("bg_esp_sondas", "petroleo", 13)
    saturno_lado(); voyager(); cassini(); tanque_arriba(); tanque_mesa()
    # 02
    for i, f in enumerate((0, 8)):
        ajolote(f"ajolote_{'ab'[i]}", ROSA, f)
        ajolote(f"ajolote_sin_pata_{'ab'[i]}", ROSA, f, pata=False)
        ajolote_cara(f"ajolote_cara_{'ab'[i]}", f)
    ajolote("ajolote_x", ROSA, 0, rayos=True)
    ajolote("ajolote_salvaje", SALVAJE, 4)
    pata_sola("pata_ajolote"); pata_sola("pata_ajolote_x", rayos=True)
    adn(); plano_ajolote(); interruptor("interruptor_on", True); interruptor("interruptor_off", False)
    trajinera(); pecera(); brazo_cicatriz()
    # 03
    voynich_cerrado()
    for t in ("planta", "estrellas", "banos"):
        voynich_abierto(f"voynich_{t}", t)
        pagina(f"pagina_{t}", t, sem=len(t))
    glifos(); lupa(); muestra_c14(); maquina_cifrar(); candado(); bocadillo(); gorro_bufon(); vitrina()
    T25.p_de_pie("librero", LIBRERO, 0, "neutra", 0, luz=SALA)
    _a(busto("librero_cara", LIBRERO, "neutra", luz=SALA))
    _a(busto("descifradora", DESCIFRADORA, "concentrada", ang=-4, luz=SALA))
    _a(busto("linguista", LINGUISTA, "pensativo", ang=4, luz=SALA, gafas="vista"))
    fondos = ((bg_saturno_nubes, "bg_saturno_nubes"), (bg_laboratorio, "bg_laboratorio"), (bg_xochimilco, "bg_xochimilco"), (bg_agua_dulce, "bg_agua_dulce"),
              (bg_villa, "bg_villa"), (bg_biblioteca, "bg_biblioteca"))
    for i, (f, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9950 + i * 13)
        f(L)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
