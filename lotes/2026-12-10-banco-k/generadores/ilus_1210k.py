"""Ilustraciones del lote 2026-12-10-banco-k (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
algunas piezas de los bancos del 2026-12-09 y 2026-12-10 (cargadas por ruta) y añade solo las piezas nuevas:
01 la energía del cerebro · 02 la rana de bosque que se congela · 03 las zanahorias moradas y amarillas.
Uso: python3 ilus_1210k.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
import ilus_personajes as IP  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL3, PIEL4, mix, figura, pie_suelo  # noqa: E402


def _carga(nombre, lote):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(RAIZ, "lotes", lote, "generadores", nombre + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


T03 = _carga("ilus_1203t", "2026-12-03-tarde")

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _suave(pts, k=0.5):
    """Contorno cerrado suave (Catmull-Rom → Bézier) por los puntos."""
    n = len(pts)
    d = f"M{F(pts[0][0])} {F(pts[0][1])}"
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 3, p1[1] + (p2[1] - p0[1]) * k / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 3, p2[1] - (p3[1] - p1[1]) * k / 3)
        d += f" C{F(c1[0])} {F(c1[1])} {F(c2[0])} {F(c2[1])} {F(p2[0])} {F(p2[1])}"
    return d + " Z"


# =========================================================================== 01 · el cerebro gasta un quinto de tu energía
def bombilla(n="bombilla_on", on=True):
    """Bombilla LED de bajo consumo (460×760), casquillo abajo; encendida: filamentos que brillan y halo cálido."""
    w, h = 460, 760
    z = Lz(n, w, h, **SALA)
    vid = "M230 40 Q400 40 410 220 Q414 330 330 420 Q300 455 296 520 L164 520 Q160 455 130 420 Q46 330 50 220 Q60 40 230 40 Z"
    if on:
        z(f'<circle cx="230" cy="250" r="230" fill="{z.rad((230, 250), 230, [(0, "#fff2c0", 0.95), (0.5, "#ffd27a", 0.45), (1, "#ffb84a", 0)])}"/>')
    z(f'<path d="{vid}" fill="{z.rad((180, 180), 330, [(0, "#fffbea" if on else "#eef2f6"), (0.7, "#ffe9a8" if on else "#c9d2dc"), (1, "#f0b860" if on else "#8a96a4")])}" opacity="0.96"/>')
    col = "#fff6d0" if on else "#9aa4b0"
    for dx in (-48, -16, 16, 48):   # filamentos LED
        z(f'<path d="M{230 + dx * 0.6} 470 L{230 + dx} 260" stroke="{col}" stroke-width="{9 if on else 6}" stroke-linecap="round"/>')
        if on:
            z(f'<path d="M{230 + dx * 0.6} 470 L{230 + dx} 260" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>')
    z('<path d="M200 470 L260 470" stroke="#8a7a60" stroke-width="8"/>',
      '<path d="M100 170 Q130 90 210 70" stroke="#ffffff" stroke-width="16" fill="none" opacity="0.7" stroke-linecap="round"/>')
    for k in range(5):   # casquillo de rosca
        y = 525 + k * 34
        z(f'<rect x="{168 + k * 2}" y="{y}" width="{124 - k * 4}" height="30" rx="12" fill="{z.lin((160, 0), (300, 0), [(0, "#6a7078"), (0.35, "#e8ecf0"), (1, "#4a5058")])}"/>')
    z('<path d="M200 700 L260 700 L246 730 L214 730 Z" fill="#2a2a2e"/>')
    z.guardar(textura=True)
    return _a(n)


def pila(n, nivel=4):
    """Pila vertical (360×720) con una ventanita de carga: `nivel` rayas encendidas de 4 (verde; 1 roja). Sin letras."""
    w, h = 360, 720
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 180, 700, 140, op=0.35)
    z(f'<rect x="150" y="20" width="60" height="44" rx="10" fill="{z.lin((150, 0), (210, 0), [(0, "#7a8088"), (0.4, "#eef0f2"), (1, "#5a6068")])}"/>',
      f'<rect x="60" y="56" width="240" height="640" rx="44" fill="{z.lin((60, 0), (300, 0), [(0, "#1a1c22"), (0.3, "#4a4e58"), (0.55, "#2a2d34"), (1, "#0c0d10")])}"/>',
      f'<rect x="60" y="56" width="240" height="120" rx="44" fill="{z.lin((60, 0), (300, 0), [(0, "#a86a10"), (0.35, "#ffc24a"), (1, "#6a3e06")])}"/>',
      '<rect x="60" y="150" width="240" height="26" fill="#2a2d34"/>')
    z('<rect x="108" y="250" width="144" height="380" rx="18" fill="#05070a"/>')
    col = "#5dff8a" if nivel > 1 else "#ff3d3d"
    for k in range(4):
        y = 548 - k * 92
        on = k < nivel
        z(f'<rect x="122" y="{y}" width="116" height="72" rx="10" fill="{col if on else "#1a2026"}" opacity="{0.95 if on else 1}"/>')
        if on:
            z(f'<rect x="128" y="{y + 6}" width="104" height="18" rx="8" fill="#ffffff" opacity="0.35"/>')
    z('<path d="M84 110 L84 660" stroke="#ffffff" stroke-width="10" opacity="0.25" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def neurona(n="neurona", chispa=False):
    """Neurona (1100×700): cuerpo con núcleo y dendritas a la izquierda, axón con mielina hacia la derecha y terminales.
    `chispa`: el impulso recorre el axón y estalla en las terminales."""
    w, h = 1100, 700
    z = Lz(n, w, h, **SALA)
    r = random.Random(31)
    cx, cy = 300, 350
    z(f'<circle cx="{cx}" cy="{cy}" r="240" fill="{z.rad((cx, cy), 240, [(0, "#ff3df2", 0.35), (1, "#ff3df2", 0)])}"/>')

    def rama(x, y, a, L, g, prof):
        if prof == 0 or L < 20:
            return
        x2, y2 = x + L * math.cos(a), y + L * math.sin(a)
        z(f'<path d="M{F(x)} {F(y)} Q{F((x + x2) / 2 + r.uniform(-14, 14))} {F((y + y2) / 2 + r.uniform(-14, 14))} {F(x2)} {F(y2)}" stroke="#d86ad8" stroke-width="{F(g)}" fill="none" stroke-linecap="round"/>')
        for s in (-1, 1):
            rama(x2, y2, a + s * r.uniform(0.3, 0.6), L * 0.68, g * 0.62, prof - 1)
    for a in (2.3, 2.8, 3.3, 3.8, 4.3, 1.8, 4.8):
        rama(cx + 70 * math.cos(a), cy + 70 * math.sin(a), a, 120, 22, 4)
    # axón
    z(f'<path d="M{cx + 80} {cy} Q600 {cy - 30} 900 {cy}" stroke="#c858c8" stroke-width="22" fill="none" stroke-linecap="round"/>')
    for k in range(5):   # vainas de mielina
        x = 430 + k * 92
        yy = cy - 22 * math.sin((x - cx - 80) / 520 * math.pi)
        z(f'<rect x="{F(x - 34)}" y="{F(yy - 22)}" width="68" height="44" rx="22" fill="{z.lin((0, yy - 22), (0, yy + 22), [(0, "#ffe9f6"), (1, "#c890c0")])}"/>')
    for a in (-0.7, -0.3, 0.1, 0.5, 0.8):   # terminales
        x2, y2 = 900 + 120 * math.cos(a), cy + 120 * math.sin(a)
        z(f'<path d="M900 {cy} Q{F(940 + 40 * math.cos(a))} {F(cy + 40 * math.sin(a))} {F(x2)} {F(y2)}" stroke="#d86ad8" stroke-width="10" fill="none" stroke-linecap="round"/>',
          f'<circle cx="{F(x2)}" cy="{F(y2)}" r="15" fill="{z.rad((x2 - 4, y2 - 4), 16, [(0, "#ffd0f6"), (1, "#b040b0")])}"/>')
    z(f'<circle cx="{cx}" cy="{cy}" r="96" fill="{z.rad((cx - 30, cy - 30), 120, [(0, "#ffd0f6"), (0.6, "#e060d8"), (1, "#7a1a7a")])}"/>',
      f'<circle cx="{cx + 6}" cy="{cy + 6}" r="38" fill="{z.rad((cx, cy), 40, [(0, "#ffffff"), (1, "#6a2ad0")])}"/>',
      f'<ellipse cx="{cx - 36}" cy="{cy - 46}" rx="30" ry="14" fill="#ffffff" opacity="0.45"/>')
    if chispa:
        for k in range(3):
            x = 520 + k * 150
            z(f'<circle cx="{x}" cy="{F(cy - 20)}" r="34" fill="{z.rad((x, cy - 20), 34, [(0, "#ffffff"), (0.4, "#2ff3ff", 0.9), (1, "#2ff3ff", 0)])}"/>')
        z(f'<circle cx="1000" cy="{cy}" r="110" fill="{z.rad((1000, cy), 110, [(0, "#ffffff"), (0.3, "#fff27a", 0.9), (1, "#fff27a", 0)])}"/>')
        for k in range(10):
            a = k / 10 * 2 * math.pi
            z(f'<path d="M{F(1000 + 50 * math.cos(a))} {F(cy + 50 * math.sin(a))} L{F(1000 + 95 * math.cos(a))} {F(cy + 95 * math.sin(a))}" stroke="#fffbd0" stroke-width="6" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def tarta(n="tarta_5", falta=False):
    """Tarta redonda en un plato, vista desde arriba en ángulo (900×640), cortada en 5 porciones. `falta`: sin una porción (la de delante a la derecha)."""
    w, h = 900, 640
    z = Lz(n, w, h, **SALA)
    cx, cy, R, ry, alto = 450, 300, 340, 190, 110
    sombra_suelo(z, cx, 560, 420, 60, op=0.35)
    z(f'<ellipse cx="{cx}" cy="{cy + alto + 20}" rx="{R + 60}" ry="{ry + 40}" fill="{z.lin((0, cy), (0, cy + alto + 220), [(0, "#ffffff"), (1, "#b8c0cc")])}"/>',
      f'<ellipse cx="{cx}" cy="{cy + alto + 20}" rx="{R + 30}" ry="{ry + 22}" fill="none" stroke="#dfe4ec" stroke-width="6"/>')
    # lateral de la tarta
    z(f'<path d="M{cx - R} {cy} L{cx - R} {cy + alto} A{R} {ry} 0 0 0 {cx + R} {cy + alto} L{cx + R} {cy} Z" fill="{z.lin((cx - R, 0), (cx + R, 0), [(0, "#a8622a"), (0.4, "#e2a05a"), (1, "#7a3e14")])}"/>',
      f'<path d="M{cx - R} {cy + alto * 0.5} A{R} {ry} 0 0 0 {cx + R} {cy + alto * 0.5}" stroke="#fff0d8" stroke-width="14" fill="none" opacity="0.8"/>')
    angs = [math.radians(-90 + k * 72) for k in range(6)]

    def pt(a, rr=1.0):
        return cx + R * rr * math.cos(a), cy + ry * rr * math.sin(a)
    z(f'<ellipse cx="{cx}" cy="{cy}" rx="{R}" ry="{ry}" fill="{z.rad((cx - 80, cy - 60), R, [(0, "#ffe2b0"), (0.7, "#f0b468"), (1, "#c87a34")])}"/>')
    r = random.Random(9)
    for _ in range(40):   # frutos rojos por encima
        a, rr = r.uniform(0, 2 * math.pi), math.sqrt(r.uniform(0.05, 0.85))
        x, y = pt(a, rr)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(10, 18))}" fill="{z.rad((x - 4, y - 4), 18, [(0, "#ff8a9a"), (1, "#a8102a")])}"/>')
    for a in angs[:5]:
        x, y = pt(a)
        z(f'<path d="M{cx} {cy} L{F(x)} {F(y)}" stroke="#8a4a1c" stroke-width="5" opacity="0.8"/>')
    if falta:   # hueco de la porción 1 (de 54° a 126°: delante)
        a0, a1 = math.radians(18), math.radians(90)
        x0, y0 = pt(a0)
        x1, y1 = pt(a1)
        z(f'<path d="M{cx} {cy} L{F(x0)} {F(y0)} A{R} {ry} 0 0 1 {F(x1)} {F(y1)} Z" fill="#f4f6fa"/>',
          f'<path d="M{cx} {cy} L{F(x0)} {F(y0)} L{F(x0)} {F(y0 + alto)} L{cx} {cy + alto} Z" fill="{z.lin((cx, 0), (x0, 0), [(0, "#f6dcb0"), (1, "#c88a48")])}"/>',
          f'<path d="M{cx} {cy} L{F(x1)} {F(y1)} L{F(x1)} {F(y1 + alto)} L{cx} {cy + alto} Z" fill="{z.lin((cx, 0), (x1, 0), [(0, "#e8c890"), (1, "#a86a30")])}"/>',
          f'<path d="M{cx} {cy + alto * 0.5} L{F(x0)} {F(y0 + alto * 0.5)} M{cx} {cy + alto * 0.5} L{F(x1)} {F(y1 + alto * 0.5)}" stroke="#ff6a8a" stroke-width="10" opacity="0.8"/>')
    z(f'<path d="M{cx - R * 0.8} {cy - ry * 0.5} Q{cx - R * 0.3} {cy - ry * 0.95} {cx + R * 0.2} {cy - ry * 0.92}" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.4" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def porcion(n="porcion"):
    """Una porción de tarta (480×380), punta a la izquierda."""
    w, h = 480, 380
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 250, 350, 200, 26, op=0.3)
    z(f'<path d="M40 170 L420 110 Q460 190 430 250 L40 270 Z" fill="{z.lin((0, 170), (0, 270), [(0, "#f6dcb0"), (1, "#b8783a")])}"/>',
      '<path d="M40 220 L430 200" stroke="#ff6a8a" stroke-width="12" opacity="0.85"/>',
      f'<path d="M40 170 L420 110 Q460 190 430 250 L430 200 Q450 160 420 110 Z" fill="#c87a34"/>',
      f'<path d="M40 170 L420 110 Q440 90 400 70 Z" fill="{z.lin((40, 0), (420, 0), [(0, "#ffe2b0"), (1, "#e8a058")])}"/>')
    for x, y in ((300, 98), (360, 92), (230, 118)):
        z(f'<circle cx="{x}" cy="{y}" r="15" fill="{z.rad((x - 4, y - 4), 15, [(0, "#ff8a9a"), (1, "#a8102a")])}"/>')
    z.guardar(textura=True)
    return _a(n)


def examen(n="examen"):
    """Hoja de examen (600×800) con renglones, casillas marcadas y un lápiz. Sin letras."""
    w, h = 600, 800
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 300, 770, 260, 26, op=0.3)
    z(f'<path d="M40 30 L560 30 L560 760 L40 760 Z" fill="{z.lin((0, 30), (0, 760), [(0, "#ffffff"), (1, "#e4e2da")])}"/>',
      '<rect x="80" y="70" width="260" height="22" rx="8" fill="#3a4a6a" opacity="0.75"/>')
    r = random.Random(4)
    for k in range(6):
        y = 150 + k * 100
        z(f'<rect x="80" y="{y}" width="34" height="34" rx="6" fill="none" stroke="#3a4a6a" stroke-width="5"/>',
          f'<rect x="136" y="{y + 4}" width="{r.randint(220, 360)}" height="12" rx="6" fill="#9aa4b4"/>',
          f'<rect x="136" y="{y + 26}" width="{r.randint(140, 300)}" height="10" rx="5" fill="#c4cad4"/>')
        if k < 4:
            z(f'<path d="M86 {y + 18} L96 {y + 30} L120 {y - 4}" stroke="#d8302a" stroke-width="8" fill="none" stroke-linecap="round"/>')
    z('<g transform="rotate(-38 430 640)"><rect x="300" y="626" width="260" height="30" rx="6" fill="#f0c040"/>'
      '<rect x="300" y="626" width="260" height="10" fill="#ffe080"/><path d="M300 626 L260 641 L300 656 Z" fill="#e8c89a"/>'
      '<path d="M272 636 L260 641 L272 646 Z" fill="#2a2a2a"/><rect x="540" y="626" width="34" height="30" rx="6" fill="#e88a9a"/></g>')
    z.guardar(textura=True)
    return _a(n)


ESTU = _pj(nombre="estu", peinado="corto", pelo="#2a1a10", top=mat("#3a6ab0", "#6a9ae0", "#1a3a70"), prenda="camiseta", manga="corta",
           edad=22, piel=PIEL2, iris="#3a2414")


# =========================================================================== 02 · la rana de bosque
RANA = dict(b="#a8784a", l="#d8aa72", s="#5a3a1e", vientre="#efe2c4", mascara="#2a1a10")


def _rana(z, r, hielo=False):
    """Rana de bosque sentada, de perfil, mirando a la izquierda (lienzo 900×640, patas en y≈605): hocico puntiagudo,
    ojo saltón, antifaz oscuro, pliegue dorsal claro, muslo con rayas y pie largo hacia delante."""
    c = RANA
    sombra_suelo(z, 450, 608, 330, 24, op=0.4)
    cuerpo = _suave([(70, 318), (130, 262), (230, 228), (340, 236), (470, 270), (610, 338), (712, 430), (716, 510), (640, 562), (480, 572), (330, 548), (220, 480), (140, 400), (88, 356)])
    pie = "M720 560 Q740 600 690 606 L380 612 Q350 610 360 596 L430 590 Q560 584 660 570 Z"
    tibia = "M470 548 Q600 560 720 548 Q748 566 724 590 Q600 600 470 586 Z"
    muslo = "M470 470 Q560 420 680 450 Q740 480 724 540 Q690 580 560 576 Q470 572 452 530 Q446 492 470 470 Z"
    brazo = "M250 450 Q290 500 270 592 L214 604 Q198 596 222 588 L240 584 Q250 530 222 476 Z"
    z(f'<path d="{pie}" fill="{z.lin((0, 560), (0, 612), [(0, c["b"]), (1, c["s"])])}"/>')
    for k in range(4):
        z(f'<path d="M{400 - k * 6} {604 - k * 3} L{348 - k * 12} {606 - k * 9}" stroke="{c["s"]}" stroke-width="11" stroke-linecap="round"/>',
          f'<circle cx="{346 - k * 12}" cy="{605 - k * 9}" r="8" fill="{c["l"]}"/>')
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 228), (0, 572), [(0, c["l"]), (0.45, c["b"]), (1, c["s"])])}"/>')
    cl = z.clip(cuerpo)
    z(f'<g clip-path="{cl}">',
      f'<path d="M60 400 Q260 560 720 540 L760 700 L60 700 Z" fill="{c["vientre"]}" opacity="0.9"/>')
    for _ in range(30):   # manchitas
        x, y = r.uniform(320, 700), r.uniform(260, 470)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(6, 15))}" ry="{F(r.uniform(4, 8))}" fill="{c["s"]}" opacity="0.4"/>')
    z(f'<path d="M96 290 Q170 262 250 262 Q320 280 338 318 Q320 348 280 344 Q230 318 180 312 Q130 312 96 290 Z" fill="{c["mascara"]}" opacity="0.92"/>',   # antifaz
      '<circle cx="300" cy="318" r="26" fill="#3a2414" opacity="0.6"/>',   # tímpano
      '</g>')
    z(f'<path d="M250 250 Q450 252 690 380" stroke="{c["l"]}" stroke-width="10" fill="none" opacity="0.85" stroke-linecap="round"/>',   # pliegue dorsal
      f'<path d="M78 326 Q160 346 262 334" stroke="{c["s"]}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    z(f'<path d="{tibia}" fill="{z.lin((0, 548), (0, 592), [(0, c["b"]), (1, c["s"])])}"/>')
    z(f'<path d="{muslo}" fill="{z.lin((0, 430), (0, 576), [(0, c["l"]), (0.5, c["b"]), (1, c["s"])])}"/>')
    cm = z.clip(muslo)
    z(f'<g clip-path="{cm}">' + "".join(f'<path d="M{520 + k * 58} 420 Q{500 + k * 58} 500 {530 + k * 58} 590" stroke="{c["s"]}" stroke-width="16" fill="none" opacity="0.6"/>' for k in range(4)) + '</g>',
      '<path d="M480 476 Q560 436 670 456" stroke="#f0d0a0" stroke-width="6" fill="none" opacity="0.6"/>')
    z(f'<path d="{brazo}" fill="{z.lin((0, 450), (0, 604), [(0, c["b"]), (1, c["s"])])}"/>')
    for k in range(3):
        z(f'<circle cx="{208 + k * 20}" cy="{600 - k * 2}" r="8" fill="{c["l"]}"/>')
    # ojo saltón
    z(f'<ellipse cx="214" cy="246" rx="46" ry="40" fill="{c["b"]}"/>',
      f'<circle cx="212" cy="244" r="32" fill="{z.rad((202, 234), 34, [(0, "#f0d070"), (0.7, "#b8862a"), (1, "#5a3a10")])}"/>',
      '<ellipse cx="212" cy="246" rx="21" ry="10" fill="#0a0604"/>',
      '<circle cx="200" cy="232" r="8" fill="#ffffff" opacity="0.9"/>',
      f'<path d="M172 222 Q214 196 256 224" stroke="{c["l"]}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    z(f'<ellipse cx="96" cy="300" rx="6" ry="4" fill="{c["s"]}"/>')
    if hielo:
        for d in (cuerpo, muslo, tibia, pie, brazo):
            z(f'<path d="{d}" fill="{z.lin((0, 200), (0, 610), [(0, "#e8fbff", 0.32), (0.5, "#8fd8ff", 0.26), (1, "#4fb0f0", 0.34)])}"/>')
        z('<ellipse cx="214" cy="246" rx="46" ry="40" fill="#e8f8ff" opacity="0.55"/>')
        for _ in range(70):
            x, y = r.uniform(110, 720), r.uniform(240, 600)
            s = r.uniform(4, 11)
            z(f'<path d="M{F(x - s)} {F(y)} L{F(x)} {F(y - s * 1.6)} L{F(x + s)} {F(y)} L{F(x)} {F(y + s * 1.6)} Z" fill="{r.choice(("#ffffff", "#dff8ff", "#a8e8ff"))}" opacity="{r.uniform(0.6, 1):.2f}"/>')
        z(f'<path d="{cuerpo}" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.85"/>',
          '<path d="M250 244 Q450 246 680 370" stroke="#ffffff" stroke-width="12" fill="none" opacity="0.7" stroke-linecap="round"/>')


def rana(n="rana", hielo=False):
    z = Lz(n, 900, 640, **(FRIO if hielo else SOL))
    _rana(z, random.Random(41), hielo)
    z.guardar(textura=True)
    return _a(n)


def rana_salta(n="rana_salta"):
    """Rana de bosque en pleno salto hacia la izquierda y arriba (1100×600): patas traseras estiradas, brazos delante."""
    w, h = 1100, 600
    z = Lz(n, w, h, **SOL)
    c = RANA
    r = random.Random(43)
    z('<g transform="rotate(-16 500 300)">')
    for dy, sh in ((-26, 0.75), (26, 1.0)):   # patas traseras estiradas: muslo, tibia y pie palmeado
        col = lambda m: mix(m, "#000000", 1 - sh)
        z(f'<path d="M560 {300 + dy - 34} Q700 {296 + dy - 30} 790 {316 + dy - 16} L796 {316 + dy + 18} Q700 {330 + dy + 20} 560 {300 + dy + 40} Z" fill="{z.lin((0, 260 + dy), (0, 350 + dy), [(0, col(c["l"])), (1, col(c["s"]))])}"/>',
          f'<path d="M780 {318 + dy - 14} L930 {350 + dy - 6} L928 {350 + dy + 14} L780 {318 + dy + 18} Z" fill="{col(c["b"])}"/>',
          f'<path d="M920 {350 + dy - 8} L1060 {370 + dy - 26} L1074 {372 + dy} L1060 {386 + dy + 22} L920 {350 + dy + 14} Z" fill="{col(c["b"])}" opacity="0.95"/>')
        for k in range(3):
            z(f'<path d="M{620 + k * 52} {286 + dy - 6} L{628 + k * 52} {336 + dy}" stroke="{c["s"]}" stroke-width="12" opacity="0.6"/>')
    cuerpo = _suave([(90, 286), (160, 236), (300, 212), (450, 226), (580, 270), (610, 320), (520, 366), (330, 382), (180, 356), (110, 320)])
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 212), (0, 382), [(0, c["l"]), (0.5, c["b"]), (1, c["s"])])}"/>')
    cl = z.clip(cuerpo)
    z(f'<g clip-path="{cl}"><path d="M80 330 Q330 420 640 320 L640 420 L80 420 Z" fill="{c["vientre"]}" opacity="0.9"/>',
      f'<path d="M110 266 Q190 246 260 252 Q310 270 312 300 Q290 318 260 312 Q200 290 110 266 Z" fill="{c["mascara"]}" opacity="0.92"/></g>')
    for _ in range(18):
        x, y = r.uniform(300, 580), r.uniform(236, 320)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(6, 14))}" ry="{F(r.uniform(4, 8))}" fill="{c["s"]}" opacity="0.45"/>')
    z(f'<path d="M240 232 Q420 222 590 282" stroke="{c["l"]}" stroke-width="9" fill="none" opacity="0.85"/>')
    for dy in (0, 30):   # brazos hacia delante
        z(f'<path d="M230 {340 + dy} Q170 {370 + dy} 104 {382 + dy}" stroke="{c["b"]}" stroke-width="24" fill="none" stroke-linecap="round"/>',
          f'<circle cx="98" cy="{384 + dy}" r="13" fill="{c["l"]}"/>')
    z(f'<ellipse cx="200" cy="236" rx="42" ry="36" fill="{c["b"]}"/>',
      f'<circle cx="198" cy="234" r="29" fill="{z.rad((188, 224), 31, [(0, "#f0d070"), (0.7, "#b8862a"), (1, "#5a3a10")])}"/>',
      '<ellipse cx="198" cy="236" rx="19" ry="9" fill="#0a0604"/><circle cx="186" cy="224" r="7" fill="#ffffff" opacity="0.9"/>')
    z('</g>')
    z.guardar(textura=True)
    return _a(n)


def higado(n="higado", brillo=False):
    """Hígado de dos lóbulos (760×520), rojo oscuro; `brillo`: suelta glucosa (puntos dorados que salen)."""
    w, h = 760, 520
    z = Lz(n, w, h, **SALA)
    d = _suave([(60, 200), (200, 90), (420, 70), (640, 110), (720, 200), (640, 300), (470, 380), (360, 450), (300, 400), (200, 360), (90, 300)])
    if brillo:
        z(f'<ellipse cx="380" cy="260" rx="380" ry="260" fill="{z.rad((380, 260), 380, [(0, "#ffd23f", 0.5), (1, "#ffd23f", 0)])}"/>')
    z(f'<path d="{d}" fill="{z.rad((300, 180), 460, [(0, "#d8604a"), (0.55, "#9a2a20"), (1, "#4a0c0a")])}"/>',
      '<path d="M420 80 Q400 240 360 440" stroke="#5a1410" stroke-width="10" fill="none" opacity="0.7"/>',
      '<path d="M110 220 Q220 110 400 96" stroke="#ffb8a0" stroke-width="16" fill="none" opacity="0.45" stroke-linecap="round"/>',
      '<path d="M330 430 Q340 480 320 510" stroke="#3a7a3a" stroke-width="22" fill="none" stroke-linecap="round"/>')
    if brillo:
        r = random.Random(3)
        for _ in range(30):
            x, y = r.uniform(80, 700), r.uniform(60, 440)
            z(f'<rect x="{F(x)}" y="{F(y)}" width="16" height="16" rx="3" fill="#fff6c0" transform="rotate({r.randint(0, 90)} {F(x)} {F(y)})" opacity="0.95"/>')
    z.guardar(textura=True)
    return _a(n)


def celulas_hielo(n="celulas_hielo", hielo=True):
    """Primer plano de tejido (1000×1000): células redondeadas con glucosa dentro (puntitos dorados) y, entre ellas, hielo (cristales cian)."""
    w, h = 1000, 1000
    z = Lz(n, w, h, **FRIO)
    r = random.Random(17)
    fondo = "#bfeaff" if hielo else "#3a1a2a"
    z(f'<rect width="{w}" height="{h}" rx="60" fill="{z.rad((500, 500), 700, [(0, fondo), (1, "#5fa8d8" if hielo else "#1a0a14")])}"/>')
    if hielo:
        for _ in range(140):
            x, y, s = r.uniform(0, w), r.uniform(0, h), r.uniform(10, 34)
            a = r.uniform(0, 180)
            z(f'<path d="M{F(x - s)} {F(y)} L{F(x)} {F(y - s * 1.7)} L{F(x + s)} {F(y)} L{F(x)} {F(y + s * 1.7)} Z" fill="{r.choice(("#ffffff", "#e8fbff", "#9ee4ff"))}" opacity="{r.uniform(0.5, 0.95):.2f}" transform="rotate({a:.0f} {F(x)} {F(y)})"/>')
    for i in range(3):
        for j in range(3):
            cx, cy = 180 + j * 320 + (i % 2) * 60 - 30, 180 + i * 320
            pts = [(cx + math.cos(a) * (130 + r.uniform(-12, 12)), cy + math.sin(a) * (120 + r.uniform(-12, 12))) for a in [k / 10 * 2 * math.pi for k in range(10)]]
            d = _suave(pts)
            z(f'<path d="{d}" fill="#000" opacity="0.18" transform="translate(0 12)"/>',
              f'<path d="{d}" fill="{z.rad((cx - 40, cy - 40), 170, [(0, "#ffe0ec"), (0.6, "#f09ac0"), (1, "#a8487a")])}"/>',
              f'<circle cx="{cx + 10}" cy="{cy + 6}" r="40" fill="{z.rad((cx, cy), 44, [(0, "#d8a8ff"), (1, "#5a2a9a")])}"/>')
            for _ in range(9):
                a, rr = r.uniform(0, 2 * math.pi), r.uniform(55, 100)
                x, y = cx + rr * math.cos(a), cy + rr * 0.9 * math.sin(a)
                z(f'<rect x="{F(x - 6)}" y="{F(y - 6)}" width="12" height="12" rx="2" fill="#ffd23f" transform="rotate({r.randint(0, 90)} {F(x)} {F(y)})"/>')
            z(f'<path d="{d}" fill="none" stroke="#fff4f8" stroke-width="6" opacity="0.8"/>')
    z.guardar(textura=True)
    return _a(n)


def ecg(n="ecg_late", plano=False):
    """Monitor del corazón (1000×380): rejilla verde y la línea del pulso (o plana)."""
    w, h = 1000, 380
    z = Lz(n, w, h, **SALA)
    z(f'<rect x="10" y="10" width="980" height="360" rx="30" fill="{z.lin((0, 10), (0, 370), [(0, "#2a2e36"), (1, "#0c0e12")])}"/>',
      '<rect x="40" y="40" width="920" height="300" rx="16" fill="#03140c"/>')
    for k in range(1, 12):
        z(f'<path d="M{40 + k * 80} 40 L{40 + k * 80} 340" stroke="#0e3a22" stroke-width="2"/>')
    for k in range(1, 4):
        z(f'<path d="M40 {40 + k * 75} L960 {40 + k * 75}" stroke="#0e3a22" stroke-width="2"/>')
    if plano:
        d = "M50 200 L950 200"
    else:
        d = "M50 200"
        for x0 in (50, 350, 650):
            d += f" L{x0 + 120} 200 L{x0 + 140} 180 L{x0 + 160} 200 L{x0 + 180} 200 L{x0 + 196} 230 L{x0 + 214} 70 L{x0 + 232} 290 L{x0 + 250} 200 L{x0 + 300} 200"
    col = "#ff4a4a" if plano else "#5dff8a"
    z(f'<path d="{d}" stroke="{col}" stroke-width="14" fill="none" opacity="0.35" stroke-linejoin="round"/>',
      f'<path d="{d}" stroke="{col}" stroke-width="6" fill="none" stroke-linejoin="round"/>')
    z.guardar(textura=False)
    return _a(n)


def hojarasca(n="hojarasca"):
    """Montón de hojas secas (1200×420) para tapar a la rana; borde de arriba irregular."""
    w, h = 1200, 420
    z = Lz(n, w, h, **SOL)
    r = random.Random(23)
    z(f'<path d="M0 420 L0 220 Q200 120 600 110 Q1000 120 1200 220 L1200 420 Z" fill="{z.lin((0, 110), (0, 420), [(0, "#6a4424"), (1, "#2a1a0e")])}"/>')
    for k in range(150):
        y = r.uniform(130, 400)
        x = r.uniform(30, 1170)
        if y < 220 - 0.00045 * (x - 600) ** 2 * 1.4 + 0 and y < 140:
            continue
        a = r.uniform(0, 360)
        s = r.uniform(30, 64)
        col = r.choice(("#c8782a", "#a85a1e", "#e0a050", "#8a4a1a", "#b8862e", "#6a3a14"))
        z(f'<g transform="translate({F(x)} {F(y)}) rotate({a:.0f})"><path d="M0 {F(-s)} Q{F(s * 0.55)} {F(-s * 0.3)} 0 {F(s)} Q{F(-s * 0.55)} {F(-s * 0.3)} 0 {F(-s)} Z" fill="{col}"/>'
          f'<path d="M0 {F(-s)} L0 {F(s)}" stroke="#4a2a10" stroke-width="2" opacity="0.6"/></g>')
    z.guardar(textura=True)
    return _a(n)


def bg_bosque(L, sem=1401, primavera=False):
    """Suelo de un bosque del norte de América: troncos en capas con bruma, suelo de hojas (invierno: con nieve). Suelo a y≈1450."""
    w, h = L.w, L.h
    r = random.Random(sem)
    if primavera:
        L.add(L.rect(L.lg((0, "#8ac8e8"), (0.5, "#cfe8d8"), (1, "#5a7a3a"))))
        L.add(L.brillo(820, 360, 420, 360, "#fff6d0", 0.6), L.brillo(820, 360, 90, 90, "#ffffff", 0.95, nucleo=0.5))
    else:
        L.add(L.rect(L.lg((0, "#5a6a84"), (0.55, "#aab8c8"), (1, "#dfe8f0"))))
    for capa, (n_, col, op, g) in enumerate(((14, "#7a8aa0" if not primavera else "#7a9a8a", 0.5, 18), (9, "#4a5466" if not primavera else "#4a6a3a", 0.75, 34), (5, "#2a2620", 1.0, 70))):
        for k in range(n_):
            x = r.uniform(-40, w + 40)
            gg = g * r.uniform(0.7, 1.3)
            yb = 1450 + capa * 60
            L.add(f'<path d="M{x - gg / 2:.0f} {yb} L{x - gg * 0.35:.0f} -20 L{x + gg * 0.35:.0f} -20 L{x + gg / 2:.0f} {yb} Z" fill="{col}" opacity="{op}"/>')
            for b in range(3 + capa):   # ramas
                yy = r.uniform(80, yb - 400)
                s = r.choice((-1, 1))
                L.add(f'<path d="M{x:.0f} {yy:.0f} L{x + s * r.uniform(80, 220):.0f} {yy - r.uniform(60, 160):.0f}" stroke="{col}" stroke-width="{max(3, gg * 0.16):.0f}" opacity="{op}" stroke-linecap="round"/>')
                if primavera:
                    L.add(f'<circle cx="{x + s * 120:.0f}" cy="{yy - 90:.0f}" r="{r.uniform(30, 60):.0f}" fill="#7ab84a" opacity="{op * 0.8:.2f}"/>')
        L.add(L.bruma(900 + capa * 200, 500, "#e8f0f8" if not primavera else "#e8f4e0", 0.25))
    # suelo
    L.add(f'<path d="M-20 1420 Q300 1380 560 1420 Q820 1460 1100 1410 L1100 1940 L-20 1940 Z" fill="{L.lg((0, "#7a5230"), (1, "#2a1a0c"))}"/>')
    for _ in range(260):
        x, y = r.uniform(-20, w + 20), r.uniform(1400, 1920)
        s = r.uniform(14, 34) * (0.6 + (y - 1400) / 520)
        col = r.choice(("#c8782a", "#a85a1e", "#e0a050", "#8a4a1a", "#6a3a14")) if not primavera else r.choice(("#8a6a3a", "#6a8a3a", "#a8c860", "#5a7a2a"))
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{s:.0f}" ry="{s * 0.4:.0f}" fill="{col}" transform="rotate({r.randint(-30, 30)} {x:.0f} {y:.0f})"/>')
    if not primavera:
        for _ in range(40):   # nieve a manchas
            x, y = r.uniform(-60, w + 60), r.uniform(1400, 1920)
            L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(60, 200):.0f}" ry="{r.uniform(14, 40):.0f}" fill="#f2f8ff" opacity="0.9"/>')
        L.add(L.polvo(160, 0, 0, w, 1900, "#ffffff", 4, 0.8, sem + 3))
    else:
        for _ in range(30):
            x, y = r.uniform(0, w), r.uniform(1440, 1900)
            L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#ffffff"/><circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="#ffd23f"/>')
    L.add(L.oscuridad(540, 1000, 900, 1300, "#0a0c14", 0.4, 0.0, 0.15))
    return {}


# =========================================================================== 03 · las zanahorias moradas y amarillas
ZCOL = {"naranja": ("#f0821e", "#ffb860", "#a8480a"), "morada": ("#6a2a82", "#b468c8", "#2e0a3e"),
        "amarilla": ("#e8bc2a", "#fbe484", "#a07812"), "blanca": ("#e8e0c8", "#fffaf0", "#a89a78")}


def _zanahoria(z, x, y, L, W, col, r, ang=0, hojas=True):
    """Zanahoria con la corona en (x, y), de largo L y ancho W, colgando hacia abajo (girada `ang`)."""
    b, l, s = ZCOL[col]
    z(f'<g transform="rotate({ang} {F(x)} {F(y)})">')
    if hojas:
        for k in range(7):
            a = math.radians(-90 + (k - 3) * 14)
            hl = L * r.uniform(0.32, 0.45)
            x2, y2 = x + hl * math.cos(a), y + hl * math.sin(a)
            z(f'<path d="M{F(x)} {F(y)} Q{F(x + (x2 - x) * 0.5 + r.uniform(-10, 10))} {F(y + (y2 - y) * 0.5)} {F(x2)} {F(y2)}" stroke="#3a7a2a" stroke-width="{F(W * 0.07)}" fill="none" stroke-linecap="round"/>')
            for m in range(5):
                t = 0.35 + m * 0.14
                px, py = x + (x2 - x) * t, y + (y2 - y) * t
                for sg in (-1, 1):
                    z(f'<ellipse cx="{F(px + sg * W * 0.09)}" cy="{F(py)}" rx="{F(W * 0.09)}" ry="{F(W * 0.045)}" fill="{r.choice(("#4a9a32", "#5aae3a", "#3a8a2a"))}" transform="rotate({F(math.degrees(a) + sg * 40)} {F(px + sg * W * 0.09)} {F(py)})"/>')
    d = f"M{F(x - W / 2)} {F(y + W * 0.08)} Q{F(x - W / 2)} {F(y - W * 0.12)} {F(x)} {F(y - W * 0.12)} Q{F(x + W / 2)} {F(y - W * 0.12)} {F(x + W / 2)} {F(y + W * 0.08)} Q{F(x + W * 0.36)} {F(y + L * 0.6)} {F(x + 4)} {F(y + L)} Q{F(x - 4)} {F(y + L)} {F(x - 4)} {F(y + L)} Q{F(x - W * 0.36)} {F(y + L * 0.6)} {F(x - W / 2)} {F(y + W * 0.08)} Z"
    z(f'<path d="{d}" fill="{z.lin((x - W / 2, 0), (x + W / 2, 0), [(0, s), (0.3, l), (0.6, b), (1, s)])}"/>')
    for k in range(9):   # anillos de la raíz
        yy = y + L * (0.1 + k * 0.09)
        ww = W * 0.5 * (1 - (yy - y) / L * 0.95)
        z(f'<path d="M{F(x - ww * 0.9)} {F(yy)} Q{F(x)} {F(yy + 8)} {F(x - ww * 0.1)} {F(yy + 4)}" stroke="{s}" stroke-width="{F(max(2, W * 0.02))}" fill="none" opacity="0.6"/>')
    z(f'<path d="M{F(x - W * 0.22)} {F(y + W * 0.1)} Q{F(x - W * 0.2)} {F(y + L * 0.45)} {F(x - 2)} {F(y + L * 0.85)}" stroke="#ffffff" stroke-width="{F(W * 0.06)}" fill="none" opacity="0.35" stroke-linecap="round"/>')
    z("</g>")


def zanahoria(n, col="naranja"):
    """Zanahoria vertical (340×1100) con hojas arriba; la raíz del color `col`. Misma caja para todos los colores."""
    z = Lz(n, 340, 1100, **SOL)
    _zanahoria(z, 170, 380, 700, 190, col, random.Random(5))
    z.guardar(textura=True)
    return _a(n)


def manojo(n="manojo", cols=("morada", "amarilla", "naranja")):
    """Manojo de zanahorias de colores en abanico (900×1000)."""
    z = Lz(n, 900, 1000, **SOL)
    r = random.Random(8)
    k0 = len(cols)
    for k, c in enumerate(cols):
        _zanahoria(z, 450 + (k - (k0 - 1) / 2) * 40, 380, 560, 150, c, r, ang=(k - (k0 - 1) / 2) * -14)
    z.guardar(textura=True)
    return _a(n)


def caja_zanahorias(n="caja_zanahorias"):
    """Caja de madera (900×560) llena de zanahorias naranjas, vista de frente y un poco desde arriba."""
    w, h = 900, 560
    z = Lz(n, w, h, **SOL)
    r = random.Random(12)
    sombra_suelo(z, 450, 540, 420, 30, op=0.4)
    z(f'<path d="M80 200 L820 200 L800 520 L100 520 Z" fill="#3a2414"/>')
    for k in range(16):   # zanahorias asomando
        x = 120 + k * 44 + r.uniform(-10, 10)
        _zanahoria(z, x, 200 + r.uniform(-20, 30), 260, 70, "naranja", r, ang=r.uniform(60, 120) * r.choice((-1, 1)), hojas=k % 2 == 0)
    for k in range(3):   # tablas
        y = 300 + k * 74
        z(f'<rect x="{90 + k * 4}" y="{y}" width="{720 - k * 8}" height="64" rx="6" fill="{z.lin((0, y), (0, y + 64), [(0, "#c8955a"), (1, "#7a5230")])}"/>',
          f'<path d="M{110 + k * 4} {y + 30} L{790 - k * 4} {y + 34}" stroke="#5a3a1e" stroke-width="3" opacity="0.5"/>')
    z('<rect x="96" y="290" width="40" height="230" rx="6" fill="#8a6038"/><rect x="764" y="290" width="40" height="230" rx="6" fill="#8a6038"/>')
    z.guardar(textura=True)
    return _a(n)


def molino_torre(n="molino_torre"):
    """Torre de molino de viento holandés (700×1100), sin aspas (van aparte, centradas en el eje: x=350, y=300 del lienzo)."""
    w, h = 700, 1100
    z = Lz(n, w, h, **SOL)
    sombra_suelo(z, 350, 1080, 300, 30, op=0.35)
    z(f'<path d="M230 360 L470 360 L560 1080 L140 1080 Z" fill="{z.lin((140, 0), (560, 0), [(0, "#3a2a20"), (0.35, "#7a5a40"), (1, "#2a1a12")])}"/>')
    for k in range(10):
        y = 400 + k * 70
        z(f'<path d="M{F(230 - (y - 360) * 0.125)} {y} L{F(470 + (y - 360) * 0.125)} {y}" stroke="#2a1a10" stroke-width="3" opacity="0.5"/>')
    z(f'<path d="M180 700 L520 700 L540 740 L160 740 Z" fill="#5a3a24"/>',   # balconada
      '<path d="M160 740 L160 790 M540 740 L540 790 M250 740 L250 790 M450 740 L450 790" stroke="#3a2414" stroke-width="8"/>',
      '<path d="M300 930 Q350 880 400 930 L400 1080 L300 1080 Z" fill="#1a1008"/>',
      '<rect x="320" y="520" width="60" height="80" rx="8" fill="#ffe6a8" opacity="0.8"/>',
      f'<path d="M200 380 Q350 200 500 380 Z" fill="{z.lin((200, 0), (500, 0), [(0, "#4a5a6a"), (0.4, "#8a9aaa"), (1, "#2a3440")])}"/>',
      '<circle cx="350" cy="300" r="26" fill="#2a2a2a"/>')
    z.guardar(textura=True)
    return _a(n)


def molino_aspas(n="molino_aspas"):
    """Aspas del molino (900×900), centradas: se giran con `anim girar`."""
    w, h = 900, 900
    z = Lz(n, w, h, **SOL)
    for k in range(4):
        a = k * 90
        z(f'<g transform="rotate({a} 450 450)">'
          f'<rect x="440" y="40" width="20" height="400" fill="#4a3424"/>'
          f'<rect x="460" y="60" width="90" height="360" fill="#f0e6d0" opacity="0.92"/>')
        for m in range(8):
            z(f'<path d="M460 {80 + m * 44} L550 {80 + m * 44}" stroke="#6a4a30" stroke-width="4"/>')
        z('<path d="M505 60 L505 420" stroke="#6a4a30" stroke-width="3"/></g>')
    z('<circle cx="450" cy="450" r="34" fill="#2a2a2a"/><circle cx="440" cy="440" r="10" fill="#8a8a8a"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_polder(L, sem=1411):
    """Campo de los Países Bajos: llanura verde con canales rectos, molinos lejanos, nubes grandes. Suelo a y≈1400."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#5a8ac8"), (0.45, "#a8c8e8"), (0.62, "#e8eef0"), (1, "#5a7a3a"))))
    for _ in range(9):   # nubes
        x, y = r.uniform(-100, w + 100), r.uniform(150, 800)
        for m in range(6):
            L.add(f'<ellipse cx="{x + m * 60 - 150:.0f}" cy="{y + r.uniform(-30, 20):.0f}" rx="{r.uniform(80, 150):.0f}" ry="{r.uniform(40, 80):.0f}" fill="#ffffff" opacity="0.75"/>')
        L.add(f'<ellipse cx="{x:.0f}" cy="{y + 50:.0f}" rx="260" ry="30" fill="#8a9ab0" opacity="0.35"/>')
    hz = 1050
    L.add(f'<path d="M-20 {hz} L1100 {hz - 10} L1100 1940 L-20 1940 Z" fill="{L.lg((0, "#7aa05a"), (0.4, "#5a8a3a"), (1, "#2a4a1a"))}"/>')
    for k in range(7):   # molinos lejanos
        x = r.uniform(30, 1050)
        s = r.uniform(0.6, 1.2)
        L.add(f'<path d="M{x - 10 * s:.0f} {hz:.0f} L{x - 6 * s:.0f} {hz - 70 * s:.0f} L{x + 6 * s:.0f} {hz - 70 * s:.0f} L{x + 10 * s:.0f} {hz:.0f} Z" fill="#4a5a6a" opacity="0.7"/>',
              f'<path d="M{x - 40 * s:.0f} {hz - 110 * s:.0f} L{x + 40 * s:.0f} {hz - 30 * s:.0f} M{x + 40 * s:.0f} {hz - 110 * s:.0f} L{x - 40 * s:.0f} {hz - 30 * s:.0f}" stroke="#4a5a6a" stroke-width="{4 * s:.0f}" opacity="0.7"/>')
    L.add(L.bruma(hz - 20, 120, "#e8f0f4", 0.5))
    for k in range(9):   # canales en perspectiva
        xa = -600 + k * 280
        L.add(f'<path d="M{540 + (xa - 540) * 0.06:.0f} {hz} L{xa - 20:.0f} 1940 L{xa + 30:.0f} 1940 L{540 + (xa - 540) * 0.06 + 2:.0f} {hz} Z" fill="#7ab0d8" opacity="0.8"/>')
    for k in range(10):   # surcos
        y = hz + 30 + k ** 1.8 * 9
        L.add(f'<path d="M-20 {y:.0f} L1100 {y:.0f}" stroke="#3a6a2a" stroke-width="{2 + k * 0.8:.1f}" opacity="0.5"/>')
    L.add(L.oscuridad(540, 1000, 900, 1300, "#0a0c14", 0.35, 0.0, 0.15))
    return {}


def bg_valle_seco(L, sem=1412):
    """Valle de montaña seco de Asia central (genérico): montañas ocres en capas, picos nevados, campos en terrazas. Suelo a y≈1420."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#6aa8d8"), (0.5, "#d8e6ee"), (1, "#c8a06a"))))
    L.add(L.brillo(200, 420, 360, 300, "#fff4d0", 0.6), L.brillo(200, 420, 80, 80, "#ffffff", 0.95, nucleo=0.5))
    for capa, (base, cols, amp) in enumerate(((860, ("#a8a0b0", "#ffffff"), 320), (1000, ("#b8885a", "#e8c89a"), 260), (1150, ("#8a5a32", "#c8925a"), 180))):
        pts = [(-40, base)]
        x = -40
        while x < w + 80:
            x += r.uniform(110, 220)
            pts.append((x, base - r.uniform(0.3, 1.0) * amp))
            x += r.uniform(60, 140)
            pts.append((x, base - r.uniform(0, 0.3) * amp))
        d = "M" + " L".join(f"{px:.0f} {py:.0f}" for px, py in pts) + f" L{w + 80} 1940 L-40 1940 Z"
        L.add(f'<path d="{d}" fill="{L.lg((0, cols[1]), (0.3, cols[0]), (1, mix(cols[0], "#000000", 0.3)))}"/>')
        if capa == 0:
            for px, py in pts:
                if py < base - amp * 0.6:
                    L.add(f'<path d="M{px - 50:.0f} {py + 60:.0f} L{px:.0f} {py:.0f} L{px + 50:.0f} {py + 60:.0f} Q{px:.0f} {py + 40:.0f} {px - 50:.0f} {py + 60:.0f} Z" fill="#ffffff" opacity="0.9"/>')
        L.add(L.bruma(base - 60, 160, "#f0e6d8", 0.35))
    for k in range(7):   # terrazas de cultivo
        y = 1260 + k * 95
        L.add(f'<path d="M-20 {y} Q540 {y - 40} 1100 {y} L1100 {y + 95} L-20 {y + 95} Z" fill="{("#7a8a3a", "#9a8a4a", "#6a7a32", "#a89050")[k % 4]}"/>',
              f'<path d="M-20 {y} Q540 {y - 40} 1100 {y}" stroke="#5a3a1e" stroke-width="6" opacity="0.6"/>')
        for m in range(14):
            x = r.uniform(0, w)
            L.add(f'<path d="M{x:.0f} {y + 30:.0f} l-10 -24 M{x:.0f} {y + 30:.0f} l0 -28 M{x:.0f} {y + 30:.0f} l10 -24" stroke="#4a7a2a" stroke-width="4"/>')
    L.add(L.oscuridad(540, 1000, 900, 1300, "#0a0c14", 0.35, 0.0, 0.15))
    return {}


AGRI = _pj(nombre="agri", peinado="corto", pelo="#6a4a2a", top=mat("#8a5a32", "#b8844e", "#4a2e16"), prenda="camiseta", manga="larga",
           pant=mat("#3a4a6a", "#5a6a8a", "#1e2a40"), edad=40, piel=PIEL4, iris="#3a5a7a", calzado="bota", bota=mat("#5a3a20"))


def p_agricultor(n, col="amarilla"):
    """Agricultor del siglo XVII genérico, de frente, que levanta una zanahoria con la mano derecha para mirarla (620×1000).
    Sombrero de ala ancha y chaleco oscuro. `col`: color de la zanahoria."""
    w, h, u = 620, 1000, 108
    z = IP._cuadro(n, w, h, SOL)
    suelo = h - 25
    Pv = (w / 2, suelo - pie_suelo(u))
    sombra_suelo(z, w / 2, suelo - 6, 1.4 * u)
    mano = (Pv[0] + 1.25 * u, Pv[1] - 3.6 * u)
    J = figura(z, Pv, u, AGRI, "frente", cab=dict(ex="concentrada", ang=8),
           brazos=[dict(lado="L", a1=-10, a2=-4, mano=dict(t="lado", c=0.3, pal=1)),
                   dict(lado="R", obj=mano, flex=-1, ah=-70, mano=dict(t="lado", c=0.5, pal=-1), z=31)],
           piernas=[dict(lado="L", a1=-5, a2=-1, pie=dict(vista="frente")), dict(lado="R", a1=5, a2=1, pie=dict(vista="frente"))])
    C = J["C"]
    cx, hy = C[0], C[1] - 0.42 * u
    z(f'<ellipse cx="{F(cx)}" cy="{F(hy)}" rx="{F(0.9 * u)}" ry="{F(0.17 * u)}" fill="#2a2018"/>',
      f'<path d="M{F(cx - 0.45 * u)} {F(hy)} L{F(cx - 0.4 * u)} {F(hy - 0.5 * u)} Q{F(cx)} {F(hy - 0.62 * u)} {F(cx + 0.4 * u)} {F(hy - 0.5 * u)} L{F(cx + 0.45 * u)} {F(hy)} Z" fill="{z.lin((cx - 0.4 * u, 0), (cx + 0.5 * u, 0), [(0, "#4a3a2a"), (0.4, "#6a5440"), (1, "#1e160e")])}"/>',
      f'<rect x="{F(cx - 0.44 * u)}" y="{F(hy - 0.16 * u)}" width="{F(0.88 * u)}" height="{F(0.12 * u)}" fill="#8a6a3a"/>')
    _zanahoria(z, mano[0] + 0.02 * u, mano[1] - 0.05 * u, 2.4 * u, 0.62 * u, col, random.Random(3), ang=-25)
    z.guardar()
    return _a(n)


def corona(n="corona"):
    """Corona dorada genérica (640×460), sin escudos ni símbolos."""
    w, h = 640, 460
    z = Lz(n, w, h, **SALA)
    d = "M80 400 L60 140 L190 260 L320 80 L450 260 L580 140 L560 400 Z"
    z(f'<path d="{d}" fill="{z.lin((60, 0), (580, 0), [(0, "#a8781a"), (0.35, "#ffe27a"), (0.6, "#e8b830"), (1, "#7a5208")])}"/>',
      f'<rect x="70" y="360" width="500" height="70" rx="14" fill="{z.lin((0, 360), (0, 430), [(0, "#ffe27a"), (1, "#a8781a")])}"/>')
    for x, c in ((160, "#d8302a"), (320, "#2a6ad8"), (480, "#d8302a")):
        z(f'<ellipse cx="{x}" cy="395" rx="30" ry="22" fill="{c}"/><ellipse cx="{x - 8}" cy="388" rx="9" ry="6" fill="#ffffff" opacity="0.6"/>')
    for x, y in ((60, 140), (320, 80), (580, 140)):
        z(f'<circle cx="{x}" cy="{y}" r="22" fill="{z.rad((x - 6, y - 6), 24, [(0, "#ffffff"), (1, "#e8b830")])}"/>')
    z('<path d="M110 340 L95 170" stroke="#ffffff" stroke-width="10" opacity="0.4" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def mol_caroteno(n="mol_caroteno"):
    """Molécula de betacaroteno de dibujo (1300×360): un anillo en cada punta y una cadena en zigzag de bolas naranjas."""
    w, h = 1300, 360
    z = Lz(n, w, h, **SOL)
    pts = []
    for k in range(19):
        pts.append((250 + k * 44, 180 + (-30 if k % 2 else 30)))
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        z(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="#7a3a0a" stroke-width="14"/>')
    for cx in (140, 1160):
        ring = [(cx + 100 * math.cos(math.radians(a)), 180 + 100 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
        for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
            z(f'<path d="M{F(x1)} {F(y1)} L{F(x2)} {F(y2)}" stroke="#7a3a0a" stroke-width="14"/>')
        for x, y in ring:
            z(f'<circle cx="{F(x)}" cy="{F(y)}" r="26" fill="{z.rad((x - 8, y - 8), 28, [(0, "#ffd8a0"), (0.6, "#f0821e"), (1, "#8a3a06")])}"/>')
    for x, y in pts:
        z(f'<circle cx="{x}" cy="{y}" r="24" fill="{z.rad((x - 8, y - 8), 26, [(0, "#ffd8a0"), (0.6, "#f0821e"), (1, "#8a3a06")])}"/>')
    z.guardar(textura=True)
    return _a(n)


def capsula_vit(n="capsula_vit"):
    """Cápsula blanda de vitamina (520×300), naranja translúcida con brillo. Sin letras."""
    w, h = 520, 300
    z = Lz(n, w, h, **SOL)
    z(f'<rect x="30" y="60" width="460" height="180" rx="90" fill="{z.lin((0, 60), (0, 240), [(0, "#ffd08a"), (0.5, "#f0821e"), (1, "#8a3a06")])}" opacity="0.95"/>',
      '<rect x="80" y="84" width="300" height="36" rx="18" fill="#ffffff" opacity="0.5"/>',
      f'<ellipse cx="260" cy="170" rx="160" ry="50" fill="{z.rad((260, 170), 160, [(0, "#ffe2a0", 0.6), (1, "#ffe2a0", 0)])}"/>')
    z.guardar(textura=True)
    return _a(n)


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # piezas de los bancos del 2026-12-09 y 2026-12-10 (cargadas por ruta)
    if not os.path.exists(os.path.join(dirsvg, "mapa_america.svg")):
        A = _carga("ilus_1209a", "2026-12-09-banco-a")
        Cc = _carga("ilus_1209c", "2026-12-09-banco-c")
        E = _carga("ilus_1209e", "2026-12-09-banco-e")
        M = _carga("ilus_1209m", "2026-12-09-banco-m")
        T4 = _carga("ilus_1204t", "2026-12-04-tarde")
        T8 = _carga("ilus_1208t", "2026-12-08-tarde")
        Fm = _carga("ilus_1209f", "2026-12-09-banco-f")
        ilus.OUT = dirsvg
        A.corazon(); Cc.globulo_rojo(); Cc.celula(); E.vaso_sangre(); M.azucar(); T8.barco_griego()
        L = IE.Lienzo("bg_mar_abierto", 1080, 1920, 9904)
        Fm.bg_mar_abierto(L)
        L.guardar(dirsvg, "bg_mar_abierto")
        T4.mapa_america()   # el último: marca que ya están
    ilus.OUT = dirsvg
    # 01
    bombilla("bombilla_on", True); bombilla("bombilla_off", False)
    pila("pila_llena", 4); pila("pila_media", 2); pila("pila_vacia", 1)
    neurona("neurona"); neurona("neurona_chispa", True)
    tarta("tarta_5"); tarta("tarta_4", True); porcion(); examen()
    _a(busto("est_piensa", ESTU, "concentrada", luz=SALA))
    _a(busto("est_techo", ESTU, "pensativo", luz=SALA, ang=-8))
    _a(busto("est_desmaya", ESTU, "cerrados", luz=SALA, ang=10))
    # 02
    rana("rana"); rana("rana_hielo", True); rana_salta(); higado(); higado("higado_glucosa", True)
    celulas_hielo(); ecg("ecg_late"); ecg("ecg_plano", True); hojarasca()
    # 03
    for c in ("naranja", "morada", "amarilla"):
        zanahoria(f"zanahoria_{c}", c)
    manojo(); manojo("manojo_viejo", ("morada", "amarilla", "morada", "amarilla")); caja_zanahorias()
    molino_torre(); molino_aspas(); corona(); mol_caroteno(); capsula_vit()
    p_agricultor("agricultor_a", "amarilla"); p_agricultor("agricultor_b", "naranja")
    fondos = ((bg_bosque, {}, "bg_bosque_invierno"), (bg_bosque, {"primavera": True}, "bg_bosque_primavera"),
              (bg_polder, {}, "bg_polder"), (bg_valle_seco, {}, "bg_valle_seco"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9970 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
