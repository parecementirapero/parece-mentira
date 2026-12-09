"""Ilustraciones del lote 2026-12-09-banco-i (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12)
y añade solo las piezas nuevas: 01 polvo del espacio (micrometeoritos) · 02 huellas de los gemelos · 03 la piedra del altar de Stonehenge.
Uso: python3 ilus_1209i.py DIR_SVG"""
import importlib.util, math, os, random, sys

import numpy as np
import contourpy

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_escenarios import linea_ruido, suave, mezcla  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL4, mix  # noqa: E402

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


def _poli(pts, cerrar=True):
    d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts)
    return d + (" Z" if cerrar else "")


# =========================================================================== 01 · polvo del espacio
def micromet_fuego(n="micromet_fuego"):
    """Grano de polvo espacial entrando en la atmósfera: bolita incandescente abajo a la derecha (≈(600,700)) con estela de
    plasma hacia arriba a la izquierda. 760×900."""
    z = Lz(n, 760, 900, **SOL)
    cx, cy = 560, 690
    # estela: varias capas que se abren y se enfrían
    for k, (w, c, op) in enumerate(((150, "#ff5a1e", 0.35), (100, "#ff9a3a", 0.5), (56, "#ffd27a", 0.7), (22, "#fff6dc", 0.95))):
        g = z.lin((cx, cy), (40, 40), [(0, c, op), (0.6, c, op * 0.35), (1, c, 0)])
        z(f'<path d="M{cx - w * 0.45} {cy + w * 0.35} L40 40 L{cx + w * 0.45} {cy - w * 0.35} Z" fill="{g}" filter="url(#blur8)"/>')
    r = random.Random(3)
    for _ in range(26):   # chispas que se desprenden
        t = r.uniform(0.05, 0.75)
        x, y = cx + (40 - cx) * t + r.uniform(-50, 50), cy + (40 - cy) * t + r.uniform(-50, 50)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(2, 6) * (1 - t))}" fill="#ffe2a0" opacity="{r.uniform(0.4, 0.9):.2f}"/>')
    z(f'<circle cx="{cx}" cy="{cy}" r="150" fill="{z.rad((cx, cy), 150, [(0, "#fff4c8", 0.9), (0.35, "#ff9a3a", 0.5), (1, "#ff5a1e", 0)])}"/>',
      f'<circle cx="{cx}" cy="{cy}" r="62" fill="{z.rad((cx - 18, cy - 18), 70, [(0, "#ffffff"), (0.4, "#ffe08a"), (0.8, "#ff8a2a"), (1, "#c0401a")])}"/>',
      f'<path d="M{cx - 40} {cy - 30} Q{cx - 10} {cy - 55} {cx + 30} {cy - 42}" stroke="#ffffff" stroke-width="9" fill="none" opacity="0.8" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def esferula(n="esferula"):
    """Micrometeorito fundido (esférula cósmica) muy de cerca: bolita metálica oscura con barras de cristal y brillo. 600×600."""
    z = Lz(n, 600, 600, **SOL)
    R = 250
    cl = z.clip(f"M{300 - R} 300 A{R} {R} 0 1 0 {300 + R} 300 A{R} {R} 0 1 0 {300 - R} 300 Z")
    z(f'<ellipse cx="300" cy="575" rx="200" ry="20" fill="#000" opacity="0.35" filter="url(#blur8)"/>',
      f'<circle cx="300" cy="300" r="{R}" fill="{z.rad((230, 220), R * 1.3, [(0, "#b8c0c8"), (0.4, "#5e6670"), (0.8, "#2a2e36"), (1, "#14161c")])}"/>',
      f'<g clip-path="{cl}" opacity="0.55">')
    r = random.Random(7)
    for k in range(-12, 13):   # barras de olivino en paralelo, un poco curvas sobre la esfera
        y = 300 + k * 20
        z(f'<path d="M40 {y + r.uniform(-4, 4):.0f} Q300 {y - 28 + r.uniform(-6, 6):.0f} 560 {y + r.uniform(-4, 4):.0f}" stroke="#d8dee6" stroke-width="{r.uniform(4, 8):.1f}" fill="none" '
          f'transform="rotate(-24 300 300)"/>')
    z('</g>',
      f'<circle cx="300" cy="300" r="{R}" fill="{z.rad((300, 300), R, [(0, "#000", 0), (0.75, "#000", 0.1), (1, "#000", 0.6)])}"/>',
      f'<ellipse cx="215" cy="195" rx="70" ry="44" fill="#ffffff" opacity="0.75" transform="rotate(-35 215 195)"/>',
      f'<ellipse cx="200" cy="185" rx="26" ry="16" fill="#ffffff" transform="rotate(-35 200 185)"/>',
      f'<path d="M110 360 Q160 480 300 520" stroke="#9fc8ff" stroke-width="8" fill="none" opacity="0.5" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def micromet_grano(n="micromet_grano"):
    """Micrometeorito sin fundir: grano poroso, oscuro y con granitos brillantes (forma irregular). 600×560."""
    z = Lz(n, 600, 560, **SOL)
    r = random.Random(11)
    pts = []
    for k in range(16):
        a = 2 * math.pi * k / 16
        rr = r.uniform(190, 250)
        pts.append((300 + rr * math.cos(a), 270 + rr * 0.85 * math.sin(a)))
    d = suave(pts)
    cl = z.clip(d)
    z(f'<ellipse cx="300" cy="530" rx="210" ry="20" fill="#000" opacity="0.35" filter="url(#blur8)"/>',
      f'<path d="{d}" fill="{z.rad((240, 200), 300, [(0, "#8a7a6a"), (0.5, "#4a3e36"), (1, "#1e1814")])}"/>', f'<g clip-path="{cl}">')
    for _ in range(90):   # poros y granitos
        x, y = r.uniform(60, 540), r.uniform(40, 500)
        rr = r.uniform(5, 22)
        if r.random() < 0.6:
            z(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.0f}" fill="#120e0c" opacity="0.6"/><circle cx="{x - rr * 0.3:.0f}" cy="{y - rr * 0.3:.0f}" r="{rr * 0.5:.0f}" fill="#000" opacity="0.4"/>')
        else:
            z(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr * 0.6:.0f}" fill="#c8b8a0" opacity="0.5"/><circle cx="{x - 2:.0f}" cy="{y - 2:.0f}" r="{rr * 0.2:.0f}" fill="#fff" opacity="0.8"/>')
    z(f'<path d="{d}" fill="{z.rad((300, 270), 260, [(0, "#000", 0), (0.7, "#000", 0.1), (1, "#000", 0.6)])}"/></g>',
      f'<path d="{d}" fill="none" stroke="#e8d8c0" stroke-width="3" opacity="0.4"/>')
    z.guardar(textura=True)
    return _a(n)


def cometa(n="cometa"):
    """Cometa: núcleo brillante a la derecha (≈(1080,300)) con coma y dos colas hacia la izquierda. 1300×600."""
    z = Lz(n, 1300, 600, **SOL)
    cx, cy = 1090, 300
    z(f'<path d="M{cx} {cy - 40} Q600 180 0 60 L0 420 Q600 360 {cx} {cy + 40} Z" fill="{z.lin((cx, cy), (0, 240), [(0, "#e6f4ff", 0.85), (0.5, "#9ad0ff", 0.35), (1, "#6aa8ff", 0)])}" filter="url(#blur20)"/>',
      f'<path d="M{cx} {cy - 14} Q700 260 0 250 L0 300 Q700 310 {cx} {cy + 14} Z" fill="{z.lin((cx, cy), (0, 270), [(0, "#a8f0ff", 0.9), (1, "#2ff3ff", 0)])}" filter="url(#blur8)"/>',
      f'<path d="M{cx} {cy} Q620 330 40 470" stroke="#fff3d8" stroke-width="30" fill="none" opacity="0.35" filter="url(#blur8)"/>',
      f'<circle cx="{cx}" cy="{cy}" r="130" fill="{z.rad((cx, cy), 130, [(0, "#ffffff", 0.95), (0.3, "#d8f0ff", 0.6), (1, "#9ad0ff", 0)])}"/>',
      f'<circle cx="{cx}" cy="{cy}" r="26" fill="#ffffff"/>')
    r = random.Random(4)
    for _ in range(60):
        t = r.uniform(0.05, 1)
        x = cx - t * 1000
        y = cy + r.uniform(-60, 120) * t
        z(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(1.5, 4):.1f}" fill="#ffffff" opacity="{r.uniform(0.3, 0.8) * (1 - t * 0.7):.2f}"/>')
    z.guardar(textura=False)
    return _a(n)


def concordia(n="concordia"):
    """Base científica antártica genérica: dos edificios cilíndricos sobre patas unidos por una pasarela. 1000×620, suelo en y≈600."""
    z = Lz(n, 1000, 620, **FRIO)
    z(f'<ellipse cx="500" cy="602" rx="470" ry="22" fill="#5a7a9a" opacity="0.35" filter="url(#blur8)"/>')
    for cx, s in ((280, 1.0), (730, 0.92)):
        w, h = 300 * s, 220 * s
        top = 600 - 90 * s - h
        for px in (cx - w * 0.35, cx - w * 0.1, cx + w * 0.1, cx + w * 0.35):   # patas
            z(f'<rect x="{px - 9:.0f}" y="{600 - 90 * s:.0f}" width="18" height="{90 * s:.0f}" fill="{z.lin((px - 9, 0), (px + 9, 0), [(0, "#7a8a9a"), (0.5, "#c8d4e0"), (1, "#4a5a6a")])}"/>')
        z(f'<rect x="{cx - w / 2:.0f}" y="{top:.0f}" width="{w:.0f}" height="{h:.0f}" rx="16" fill="{z.lin((cx - w / 2, 0), (cx + w / 2, 0), [(0, "#e8eef4"), (0.35, "#ffffff"), (0.75, "#b8c4d2"), (1, "#7a8a9e")])}"/>')
        z(f'<ellipse cx="{cx:.0f}" cy="{top:.0f}" rx="{w / 2:.0f}" ry="{18 * s:.0f}" fill="#f4f8fc"/>')
        for fy in (0.3, 0.62):   # franjas de ventanas
            y = top + h * fy
            z(f'<rect x="{cx - w / 2 + 6:.0f}" y="{y:.0f}" width="{w - 12:.0f}" height="{22 * s:.0f}" fill="#2a3e5a"/>')
            for k in range(7):
                z(f'<rect x="{cx - w / 2 + 18 + k * (w - 40) / 7:.0f}" y="{y + 4:.0f}" width="{(w - 40) / 7 - 10:.0f}" height="{14 * s:.0f}" fill="#ffd890" opacity="0.85"/>')
        z(f'<rect x="{cx - w / 2:.0f}" y="{top + h - 26:.0f}" width="{w:.0f}" height="26" fill="#c84a2a"/>')
        z(f'<rect x="{cx + w * 0.15:.0f}" y="{top - 40 * s:.0f}" width="6" height="{40 * s:.0f}" fill="#6a7a8a"/><circle cx="{cx + w * 0.15 + 3:.0f}" cy="{top - 42 * s:.0f}" r="7" fill="#ff4a3a"/>')
    z(f'<rect x="420" y="380" width="180" height="30" fill="{z.lin((0, 380), (0, 410), [(0, "#f4f8fc"), (1, "#8a9aae")])}"/>')
    z.guardar(textura=True)
    return _a(n)


def barril(n="barril"):
    """Bidón de plástico blanco con tapa, lleno de nieve hasta arriba. 380×520, base en y≈505."""
    z = Lz(n, 380, 520, **FRIO)
    z(f'<ellipse cx="190" cy="505" rx="160" ry="14" fill="#3a5a7a" opacity="0.4" filter="url(#blur8)"/>',
      f'<path d="M50 90 L60 490 Q190 515 320 490 L330 90 Z" fill="{z.lin((50, 0), (330, 0), [(0, "#c8d2dc"), (0.3, "#ffffff"), (0.7, "#e4eaf0"), (1, "#98a6b6")])}"/>')
    for y in (170, 300, 430):
        z(f'<path d="M{55 + (y - 90) * 0.025:.0f} {y} Q190 {y + 18} {325 - (y - 90) * 0.025:.0f} {y}" stroke="#a8b4c2" stroke-width="7" fill="none"/>')
    z(f'<ellipse cx="190" cy="90" rx="140" ry="34" fill="#dfe8f2"/>',
      f'<path d="M64 88 Q110 40 160 70 Q200 30 250 66 Q300 48 318 88 Q190 120 64 88 Z" fill="#ffffff"/>',
      '<path d="M90 78 Q130 58 160 72" stroke="#b8d8f0" stroke-width="4" fill="none"/>')
    z.guardar(textura=True)
    return _a(n)


def microscopio(n="microscopio"):
    """Microscopio de laboratorio de perfil, mirando a la izquierda. 520×760, base en y≈740."""
    z = Lz(n, 520, 760, **SALA)
    z(f'<ellipse cx="270" cy="742" rx="220" ry="16" fill="#000" opacity="0.35" filter="url(#blur8)"/>',
      f'<path d="M80 690 Q80 660 120 660 L430 660 Q470 660 470 690 L470 730 L80 730 Z" fill="{z.lin((0, 660), (0, 730), [(0, "#4a5260"), (1, "#1e2228")])}"/>',
      f'<path d="M330 660 L360 380 Q370 300 320 250 L290 270 Q320 320 300 380 L270 660 Z" fill="{z.lin((270, 0), (370, 0), [(0, "#2a3038"), (0.5, "#5a6474"), (1, "#22262e")])}"/>',
      f'<rect x="120" y="520" width="260" height="26" rx="6" fill="{z.lin((0, 520), (0, 546), [(0, "#6a7484"), (1, "#2a3038")])}"/>',
      '<rect x="160" y="508" width="150" height="10" fill="#dff4ff" opacity="0.85"/>',
      f'<g transform="rotate(-22 230 300)"><rect x="190" y="140" width="80" height="330" rx="12" fill="{z.lin((190, 0), (270, 0), [(0, "#e8ecf0"), (0.4, "#ffffff"), (1, "#8a96a6")])}"/>',
      f'<rect x="205" y="60" width="50" height="90" rx="8" fill="{z.lin((205, 0), (255, 0), [(0, "#3a4250"), (0.5, "#6a7484"), (1, "#2a3038")])}"/>',
      '<rect x="200" y="460" width="60" height="50" rx="6" fill="#4a5260"/><rect x="215" y="505" width="30" height="40" fill="#2a3038"/></g>',
      f'<circle cx="360" cy="430" r="34" fill="{z.rad((350, 420), 40, [(0, "#8a96a6"), (1, "#2a3038")])}"/><circle cx="360" cy="430" r="12" fill="#1e2228"/>',
      '<circle cx="235" cy="600" r="16" fill="#ffd890"/><circle cx="235" cy="600" r="40" fill="#ffd890" opacity="0.25"/>')
    z.guardar(textura=True)
    return _a(n)


def tejado(n="tejado"):
    """Borde de un tejado de tejas con su canalón lleno de arenilla oscura (de lado y un poco desde arriba). 1080×700.
    El canalón va de x≈40 a x≈1040 a la altura y≈470."""
    z = Lz(n, 1080, 700, **SOL)
    r = random.Random(21)
    z(f'<path d="M0 0 L1080 0 L1080 430 L0 430 Z" fill="{z.lin((0, 0), (0, 430), [(0, "#7a3a26"), (1, "#a8502e")])}"/>')
    for fila in range(7):   # tejas
        y = 30 + fila * 60
        off = 45 if fila % 2 else 0
        for k in range(-1, 13):
            x = k * 90 + off
            c = mezcla("#b85a32", "#6a2a1a", r.uniform(0, 0.4))
            z(f'<path d="M{x} {y} Q{x + 45} {y + 22} {x + 90} {y} L{x + 90} {y + 58} Q{x + 45} {y + 80} {x} {y + 58} Z" fill="{c}"/>',
              f'<path d="M{x + 8} {y + 50} Q{x + 45} {y + 70} {x + 82} {y + 50}" stroke="#e08a5a" stroke-width="4" fill="none" opacity="0.6"/>')
    z(f'<rect x="0" y="420" width="1080" height="18" fill="#4a1e12"/>')
    # canalón (media caña de metal) con arenilla y algún brillo
    z(f'<path d="M20 440 L1060 440 L1060 470 Q1060 540 990 540 L90 540 Q20 540 20 470 Z" fill="{z.lin((0, 440), (0, 540), [(0, "#8a96a4"), (0.4, "#d8e0e8"), (1, "#5a6674")])}"/>',
      f'<path d="M34 452 L1046 452 L1046 470 Q1046 500 1000 500 L80 500 Q34 500 34 470 Z" fill="{z.lin((0, 452), (0, 500), [(0, "#3a3028"), (1, "#1e1812")])}"/>')
    for _ in range(260):
        x, y = r.uniform(50, 1030), r.uniform(458, 496)
        z(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(1.2, 3.6):.1f}" fill="{r.choice(("#5a4a3a", "#7a6a5a", "#2a2018", "#9a8a7a"))}"/>')
    for _ in range(14):
        x, y = r.uniform(60, 1020), r.uniform(462, 494)
        z(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="#d8e0ff"/><circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#9ad0ff" opacity="0.35"/>')
    for x in (240, 760):
        z(f'<rect x="{x}" y="430" width="20" height="120" fill="#4a5664"/>')
    z(f'<path d="M20 545 Q540 600 1060 545" stroke="#000" stroke-width="20" fill="none" opacity="0.2" filter="url(#blur8)"/>')
    z.guardar(textura=True)
    return _a(n)


def iman(n="iman"):
    """Imán de herradura rojo con puntas plateadas y granitos pegados. 420×460 (puntas abajo)."""
    z = Lz(n, 420, 460, **SALA)
    z(f'<path d="M60 420 L60 200 Q60 40 210 40 Q360 40 360 200 L360 420 L270 420 L270 200 Q270 130 210 130 Q150 130 150 200 L150 420 Z" '
      f'fill="{z.lin((60, 0), (360, 0), [(0, "#9a1a14"), (0.3, "#ff4a3a"), (0.6, "#d02a20"), (1, "#7a120e")])}"/>',
      f'<rect x="60" y="360" width="90" height="60" fill="{z.lin((60, 0), (150, 0), [(0, "#9aa4b0"), (0.4, "#ffffff"), (1, "#6a7480")])}"/>',
      f'<rect x="270" y="360" width="90" height="60" fill="{z.lin((270, 0), (360, 0), [(0, "#9aa4b0"), (0.4, "#ffffff"), (1, "#6a7480")])}"/>',
      '<path d="M90 90 Q140 60 200 56" stroke="#ffb0a0" stroke-width="10" fill="none" opacity="0.6" stroke-linecap="round"/>')
    r = random.Random(5)
    for x0 in (60, 270):
        for _ in range(9):
            x, y = x0 + r.uniform(8, 82), 420 + r.uniform(4, 30)
            z(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(4, 8):.0f}" fill="#2a2e36"/><circle cx="{x - 2:.0f}" cy="{y - 2:.0f}" r="2" fill="#dfe6ee"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_antartida(L, sem=1221):
    """La meseta helada de la Antártida: llanura blanca infinita, cielo azul frío y sol bajo, surcos de nieve (sastrugi)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    yhz = 1080
    L.add(L.rect(L.lg((0, "#1e4a8a"), (0.35, "#4a86c8"), (0.75, "#a8d0ee"), (1, "#e8f4fc")), h=yhz + 20))
    L.add(L.luz(780, yhz - 120, 700, 420, "#fff6e0", 0.7), L.brillo(780, yhz - 120, 120, 120, "#ffffff", 0.95))
    for k in range(4):   # cristales de hielo en el aire
        y = r.uniform(300, 900)
        L.add(f'<path d="M-50 {y:.0f} Q540 {y - 40:.0f} 1130 {y + 10:.0f}" stroke="#ffffff" stroke-width="{r.uniform(10, 30):.0f}" fill="none" opacity="0.12" filter="url(#blur20)"/>')
    L.add(L.rect(L.lg((0, "#f4f9fe"), (0.25, "#dcebf6"), (1, "#9cc0dc")), y=yhz, h=h - yhz))
    L.add(L.bruma(yhz + 10, 80, "#ffffff", 0.7))
    for _ in range(90):   # sastrugi: surcos alargados que dan escala
        y = r.uniform(yhz + 30, h)
        s = (y - yhz) / (h - yhz)
        x = r.uniform(-100, w)
        ln = 60 + 340 * s
        L.add(f'<path d="M{x:.0f} {y:.0f} q{ln * 0.5:.0f} {-8 * s - 2:.0f} {ln:.0f} 0" stroke="#ffffff" stroke-width="{2 + 6 * s:.1f}" fill="none" opacity="0.8"/>'
              f'<path d="M{x:.0f} {y + 3 + 6 * s:.0f} q{ln * 0.5:.0f} {-6 * s:.0f} {ln:.0f} 0" stroke="#7aa4c8" stroke-width="{1 + 4 * s:.1f}" fill="none" opacity="0.45"/>')
    L.add(L.polvo(70, 0, 300, w, yhz, "#ffffff", 2.4, 0.7, sem=sem + 1))
    L.add(L.oscuridad(540, 1100, 900, 1300, "#0a1a30", 0.45, 0.0, 0.1))
    return {"suelo": 1380}


def bg_espacio_polvo(L, sem=1222):
    """Espacio profundo con una nube de polvo cálido iluminada (polvo que deja un cometa) y estrellas."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#03040c"), (0.5, "#0a0c22"), (1, "#05060f"))))
    for k in range(5):
        x, y = r.uniform(100, 980), r.uniform(300, 1600)
        L.add(L.brillo(x, y, r.uniform(300, 520), r.uniform(160, 320), r.choice(("#5a3a8a", "#2a4a8a", "#8a4a3a")), 0.35, rot=r.uniform(-40, 40)))
    L.add(L.brillo(620, 820, 520, 240, "#c89a5a", 0.32, rot=-25))
    for _ in range(420):
        x, y = r.uniform(0, w), r.uniform(0, h)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(0.6, 2.2):.1f}" fill="#ffffff" opacity="{r.uniform(0.25, 0.95):.2f}"/>')
    for _ in range(12):
        x, y = r.uniform(0, w), r.uniform(0, h)
        L.add(L.brillo(x, y, 18, 18, "#dfeaff", 0.8), f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.6" fill="#ffffff"/>')
    L.add(L.polvo(260, 0, 400, w, 1300, "#ffd8a0", 2.2, 0.55, sem=sem + 2))
    return {}


# =========================================================================== 02 · huellas dactilares
PIEL_Y = ("#f0bfa0", "#d8957a", "#fbd8c2")   # base, sombra, luz de la yema


def _campo(cfg, w, h, paso=3):
    """Campo de llegada de las ondas desde los focos (mecanismo del estudio de Cell, 2023): para cada punto, el mínimo de
    distancia/velocidad + retraso. Las crestas son las curvas de nivel."""
    xs = np.arange(0, w + paso, paso)
    ys = np.arange(0, h + paso, paso)
    X, Y = np.meshgrid(xs, ys)
    f = np.full(X.shape, 1e9)
    for fo in cfg:
        if fo["tipo"] == "punto":
            dx, dy = X - fo["x"], Y - fo["y"]
            if fo.get("giro"):   # remolino: gira las coordenadas más cuanto más cerca del centro (verticilo)
                rr = np.hypot(dx, dy)
                a = fo["giro"] * 160.0 / (rr + 160.0)
                dx, dy = dx * np.cos(a) - dy * np.sin(a), dx * np.sin(a) + dy * np.cos(a)
            dx, dy = dx / fo.get("ax", 1.0), dy / fo.get("ay", 1.0)
            if fo.get("lazo"):   # presilla: a un lado las crestas siguen rectas (forma de U)
                s_ = fo["lazo"]
                d = np.where(dx * s_ > 0, np.hypot(dx, dy), np.abs(dy) + 0.02 * np.abs(dx))
            else:
                d = np.hypot(dx, dy)
        else:   # línea horizontal (pliegue o borde de la uña), con curva y joroba central opcionales
            d = (np.abs(Y - fo["y"]) + 0.0008 * (X - w / 2) ** 2 * fo.get("curva", 1.0)
                 - fo.get("joroba", 0.0) * np.exp(-((X - w / 2) / 150.0) ** 2))
        f = np.minimum(f, d / fo.get("v", 1.0) + fo.get("t0", 0.0))
    return xs, ys, f


def _crestas(cfg, w, h, lam, hasta=1e9, paso=3):
    xs, ys, f = _campo(cfg, w, h, paso)
    gen = contourpy.contour_generator(xs, ys, f)
    caminos = []
    k = 1
    while k * lam < min(hasta, float(f.max())):
        for ln in gen.lines(k * lam):
            if len(ln) > 3:
                caminos.append("M" + " L".join(f"{p[0]:.1f} {p[1]:.1f}" for p in ln[::2]))
        k += 1
    return caminos


def yema(n, cfg, hasta=1e9, lam=15, focos=False, w=520, h=680, color_onda=None):
    """Yema del dedo vista de frente (óvalo de piel) con las crestas dibujadas como curvas de nivel del campo de ondas.
    `hasta` limita lo que han avanzado las ondas (fases de la formación); `focos` marca los puntos de inicio."""
    z = Lz(n, w, h, **SALA)
    cx, cy, rx, ry = w / 2, h / 2 + 10, w / 2 - 20, h / 2 - 30
    d_ov = f"M{cx - rx} {cy} A{rx} {ry} 0 1 0 {cx + rx} {cy} A{rx} {ry} 0 1 0 {cx - rx} {cy} Z"
    cl = z.clip(d_ov)
    b, s, l = PIEL_Y
    z(f'<ellipse cx="{cx}" cy="{cy + ry - 6}" rx="{rx * 0.8:.0f}" ry="18" fill="#000" opacity="0.25" filter="url(#blur8)"/>',
      f'<path d="{d_ov}" fill="{z.rad((cx - rx * 0.3, cy - ry * 0.35), max(rx, ry) * 1.25, [(0, l), (0.55, b), (1, s)])}"/>',
      f'<g clip-path="{cl}">')
    cam = _crestas(cfg, w, h, lam, hasta)
    col = color_onda or "#a8604a"
    for c in cam:   # surco oscuro + reflejo claro desplazado = volumen de la cresta
        z(f'<path d="{c}" stroke="{col}" stroke-width="{lam * 0.42:.1f}" fill="none" stroke-linecap="round" opacity="0.75"/>')
    for c in cam:
        z(f'<path d="{c}" stroke="#ffe8d8" stroke-width="{lam * 0.12:.1f}" fill="none" opacity="0.55" transform="translate(-2 -2)"/>')
    z(f'<path d="{d_ov}" fill="{z.rad((cx, cy), max(rx, ry), [(0, "#000", 0), (0.7, "#000", 0.04), (1, "#5a2a1a", 0.45)])}"/></g>',
      f'<path d="{d_ov}" fill="none" stroke="#c07a5e" stroke-width="3" opacity="0.6"/>')
    if focos:
        for fo in cfg:
            x = fo.get("x", cx) if fo["tipo"] == "punto" else cx
            y = fo["y"] if fo["tipo"] != "punto" else fo["y"]
            y = min(max(y, 40), h - 40)
            z(f'<circle cx="{F(x)}" cy="{F(y)}" r="34" fill="#2ff3ff" opacity="0.35"/><circle cx="{F(x)}" cy="{F(y)}" r="14" fill="#2ff3ff"/>')
    z.guardar(textura=True)
    return _a(n)


def cfg_huella(tipo, sem=0, w=520, h=680, giro=None, dx=0, dy=0):
    """Focos para cada tipo de huella (centro de la yema, borde de la uña arriba y pliegue abajo).
    verticilo: el foco del centro arranca pronto y gira · presilla: crestas en U · arco: el centro no arranca y las ondas del
    pliegue suben con joroba."""
    r = random.Random(sem)
    j = lambda a: r.uniform(-a, a)
    cx, cy = w / 2 + j(24) + dx, h * 0.5 + j(24) + dy
    una = dict(tipo="linea", y=30 + j(10), v=1.0, t0=60 + j(12), curva=1.2 + j(0.3))
    pliegue = dict(tipo="linea", y=h - 30 + j(8), v=1.0, t0=40 + j(12), curva=-0.6 + j(0.2))
    if tipo == "verticilo":
        centro = dict(tipo="punto", x=cx, y=cy, ax=0.8 + j(0.08), ay=1.0, v=1.0, t0=0, giro=giro if giro is not None else 1.3 + j(0.5))
    elif tipo == "presilla":
        centro = dict(tipo="punto", x=cx + 40 * r.choice((-1, 1)), y=cy - 10, ax=1.0, ay=0.9, v=1.0, t0=10 + j(6), lazo=r.choice((-1, 1)))
    else:
        centro = dict(tipo="punto", x=cx, y=cy, v=1.0, t0=1e6)
        una = dict(tipo="linea", y=30, v=1.0, t0=30, curva=1.4 + j(0.3))
        jb = 170 + j(40)
        pliegue = dict(tipo="linea", y=h - 30 + jb, v=1.0, t0=-jb, curva=-0.2, joroba=jb)
    return [centro, una, pliegue]


def dedo_lado(n="dedo_lado", w=520, h=1000):
    """Dedo índice visto de lado apuntando hacia abajo (yema abajo a la izquierda, uña a la derecha), para presionar. 520×1000.
    La yema queda en (≈220, 950)."""
    z = Lz(n, w, h, **SALA)
    b, s, l = "#e3a888", "#b07052", "#f6cfb2"
    d = ("M140 0 L380 0 L380 640 Q392 820 330 930 Q280 990 200 985 Q120 975 110 880 Q96 760 120 620 Z")
    z(f'<path d="{d}" fill="{z.lin((110, 0), (390, 0), [(0, s), (0.35, l), (0.7, b), (1, s)])}"/>',
      '<path d="M330 600 Q380 700 372 820 Q360 900 318 930 Q300 860 300 760 Q300 660 330 600 Z" fill="#f6d2c2"/>',
      '<path d="M334 612 Q372 700 366 810" stroke="#ffffff" stroke-width="7" fill="none" opacity="0.7"/>',
      '<path d="M300 760 Q302 860 318 930" stroke="#c88a76" stroke-width="5" fill="none" opacity="0.8"/>',
      '<path d="M150 400 Q250 420 360 396 M156 430 Q250 452 350 428" stroke="#b07052" stroke-width="4" fill="none" opacity="0.5"/>',
      '<path d="M140 0 L160 0 L150 640 Q140 800 160 900" stroke="#ffe8d6" stroke-width="10" fill="none" opacity="0.5"/>',
      f'<path d="M120 880 Q140 975 200 985" stroke="{s}" stroke-width="10" fill="none" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def adn(n="adn", w=420, h=1100):
    """Doble hélice de ADN en vertical, con peldaños de colores y brillo. 420×1100."""
    z = Lz(n, w, h, **NOCHE)
    pa, pb, pel = [], [], []
    for k in range(0, 221):
        t = k / 220
        y = 40 + t * (h - 80)
        a = t * 4 * math.pi
        pa.append((w / 2 + 150 * math.sin(a), y, math.cos(a)))
        pb.append((w / 2 - 150 * math.sin(a), y, -math.cos(a)))
        if k % 9 == 0:
            pel.append((pa[-1], pb[-1]))
    cols = ("#ff3df2", "#2ff3ff", "#ffd23f", "#5dff8a")
    # peldaños detrás primero
    for i, (A, B) in enumerate(pel):
        z(f'<line x1="{F(A[0])}" y1="{F(A[1])}" x2="{F((A[0] + B[0]) / 2)}" y2="{F(A[1])}" stroke="{cols[i % 4]}" stroke-width="12" opacity="0.85" stroke-linecap="round"/>',
          f'<line x1="{F((A[0] + B[0]) / 2)}" y1="{F(A[1])}" x2="{F(B[0])}" y2="{F(B[1])}" stroke="{cols[(i + 2) % 4]}" stroke-width="12" opacity="0.85" stroke-linecap="round"/>')
    for pts, c in ((pa, "#7ab8ff"), (pb, "#b88aff")):   # hebras: segmentos de delante más claros y gruesos
        for (x0, y0, d0), (x1, y1, d1) in zip(pts, pts[1:]):
            dd = (d0 + d1) / 2
            col = mix(c, "#ffffff", 0.35) if dd > 0 else mix(c, "#000000", 0.35)
            z(f'<line x1="{F(x0)}" y1="{F(y0)}" x2="{F(x1)}" y2="{F(y1)}" stroke="{col}" stroke-width="{F(22 + 8 * dd)}" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def bg_utero(L, sem=1231):
    """Dentro del vientre: fondo cálido rojo y rosado, con vasos sanguíneos suaves y luz filtrada."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#3a0a12"), (0.5, "#7a1e26"), (1, "#2a060c"))))
    L.add(L.luz(540, 900, 820, 900, "#ff8a7a", 0.55), L.luz(300, 500, 500, 400, "#ffc0a0", 0.3))
    for k in range(16):   # vasos que se ramifican
        x0, y0 = r.choice((-40, w + 40)), r.uniform(0, h)
        x, y = x0, y0
        d = f"M{x:.0f} {y:.0f}"
        for _ in range(6):
            x += r.uniform(60, 160) * (1 if x0 < 0 else -1)
            y += r.uniform(-120, 120)
            d += f" Q{x + r.uniform(-40, 40):.0f} {y + r.uniform(-60, 60):.0f} {x:.0f} {y:.0f}"
        L.add(f'<path d="{d}" stroke="#a82a34" stroke-width="{r.uniform(5, 14):.0f}" fill="none" opacity="0.55"/>'
              f'<path d="{d}" stroke="#ff8a8a" stroke-width="2" fill="none" opacity="0.35" transform="translate(-2 -3)"/>')
    for _ in range(60):
        x, y = r.uniform(0, w), r.uniform(0, h)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(10, 40):.0f}" fill="#ffb0a0" opacity="{r.uniform(0.04, 0.12):.2f}"/>')
    L.add(L.polvo(80, 0, 200, w, h - 200, "#ffd0c0", 2.4, 0.5, sem=sem + 3))
    L.add(L.oscuridad(540, 960, 760, 1100, "#1a0408", 0.85, 0.0, 0.3))
    return {}


def bg_laboratorio(L, sem=1232):
    """Laboratorio de huellas en penumbra: mesa de luz que brilla, estanterías y paneles al fondo."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#0c1626"), (0.6, "#1a2a40"), (1, "#0a1220"))))
    for k in range(4):   # estanterías
        y = 380 + k * 170
        L.add(f'<rect x="40" y="{y}" width="{w - 80}" height="14" fill="#2a3a52"/>')
        x = 60
        while x < w - 100:
            bw = r.uniform(26, 60)
            bh = r.uniform(70, 140)
            L.add(f'<rect x="{x:.0f}" y="{y - bh:.0f}" width="{bw:.0f}" height="{bh:.0f}" fill="{r.choice(("#22344e", "#2c4262", "#1c2a40", "#34507a"))}"/>')
            x += bw + r.uniform(4, 30)
    L.add(L.bruma(1000, 300, "#2a4a6a", 0.5))
    L.add(f'<path d="M-40 1250 L1120 1250 L1120 1940 L-40 1940 Z" fill="{L.lg((0, "#2a3a50"), (1, "#0e1622"))}"/>',
          f'<path d="M140 1160 L940 1160 L1000 1280 L80 1280 Z" fill="{L.lg((0, "#dff6ff"), (1, "#8ad0ff"))}"/>')
    L.add(L.luz(540, 1200, 700, 420, "#8ad8ff", 0.55))
    L.add(L.polvo(60, 0, 300, w, 1200, "#cfefff", 2, 0.5, sem=sem + 1))
    return {"suelo": 1290}


def lupa_gr(n="lupa_gr"):
    """Lupa grande con mango de madera y cristal azulado con reflejo (cristal centrado en (300,300), radio 240). 640×900."""
    z = Lz(n, 640, 900, **SALA)
    z(f'<g transform="rotate(-35 300 300)"><rect x="262" y="540" width="76" height="320" rx="30" fill="{z.lin((262, 0), (338, 0), [(0, "#5a3218"), (0.4, "#a8683a"), (1, "#3a1e0e")])}"/>'
      f'<rect x="270" y="520" width="60" height="50" fill="#9aa4b0"/></g>',
      f'<circle cx="300" cy="300" r="260" fill="none" stroke="{z.lin((40, 40), (560, 560), [(0, "#ffffff"), (0.5, "#9aa4b0"), (1, "#4a5260")])}" stroke-width="36"/>',
      f'<circle cx="300" cy="300" r="242" fill="{z.rad((240, 220), 300, [(0, "#dff4ff", 0.25), (1, "#6aa8d8", 0.18)])}"/>',
      '<path d="M140 220 Q190 120 300 100" stroke="#ffffff" stroke-width="22" fill="none" opacity="0.6" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


# =========================================================================== 03 · Stonehenge y la piedra del altar
LON0, LAT0, KM = -10.6, 58.9, 150.0   # mapa: grados → px (x = (lon-LON0)·cos(54.5°)·KM, y = (LAT0-lat)·KM)


def mapa_xy(lon, lat):
    return ((lon - LON0) * math.cos(math.radians(54.5)) * KM + 40, (LAT0 - lat) * KM + 60)


GB = [(-5.7, 50.05), (-5.0, 50.0), (-4.2, 50.35), (-3.5, 50.6), (-2.9, 50.7), (-2.0, 50.6), (-1.3, 50.75), (-0.8, 50.75), (0.2, 50.75),
      (1.0, 50.95), (1.4, 51.15), (1.45, 51.38), (0.9, 51.5), (0.9, 51.7), (1.3, 51.95), (1.75, 52.5), (1.6, 52.95), (0.5, 52.95),
      (0.2, 53.4), (0.1, 53.6), (-0.4, 54.1), (-0.6, 54.45), (-1.2, 54.7), (-1.4, 55.0), (-1.6, 55.6), (-2.0, 55.8), (-2.5, 56.0),
      (-3.2, 56.05), (-2.6, 56.25), (-2.9, 56.45), (-2.5, 56.6), (-2.1, 57.15), (-1.8, 57.5), (-2.0, 57.68), (-3.0, 57.7), (-4.0, 57.55),
      (-3.8, 57.85), (-3.1, 58.3), (-3.0, 58.6), (-3.6, 58.65), (-5.0, 58.6), (-5.3, 58.2), (-5.4, 57.9), (-5.8, 57.5), (-5.6, 57.1),
      (-5.9, 56.8), (-5.5, 56.4), (-5.6, 55.8), (-5.7, 55.3), (-5.4, 55.7), (-4.9, 55.9), (-4.8, 55.5), (-5.1, 55.0), (-4.9, 54.65),
      (-4.4, 54.85), (-3.6, 54.95), (-3.2, 54.95), (-3.6, 54.5), (-3.2, 54.1), (-2.9, 53.95), (-3.05, 53.6), (-3.0, 53.3), (-3.6, 53.3),
      (-4.1, 53.25), (-4.6, 53.3), (-4.4, 53.1), (-4.7, 52.8), (-4.1, 52.75), (-4.1, 52.35), (-4.6, 52.1), (-5.3, 51.9), (-5.1, 51.7),
      (-4.3, 51.65), (-4.0, 51.55), (-3.2, 51.45), (-2.7, 51.6), (-3.0, 51.35), (-3.5, 51.2), (-4.2, 51.2), (-4.5, 51.0), (-5.0, 50.55),
      (-5.5, 50.2)]
IRL = [(-6.0, 52.2), (-6.1, 53.0), (-6.0, 53.5), (-5.6, 54.6), (-6.2, 55.2), (-7.3, 55.35), (-8.3, 55.0), (-8.6, 54.3), (-10.0, 54.2),
       (-9.9, 53.5), (-9.6, 52.6), (-10.4, 52.1), (-9.8, 51.5), (-8.5, 51.6), (-7.0, 52.1)]
PUNTOS = {"stonehenge": (-1.83, 51.18), "preseli": (-4.75, 51.97), "orcadiana": (-3.5, 58.25)}


def mapa_gb(n="mapa_gb"):
    """Mapa de Gran Bretaña (e Irlanda a un lado) sobre el mar; los bordes se funden con el azul #0a2440 (fondo del plano). Sin texto.
    Lienzo 1080×1500; coordenadas con `mapa_xy(lon, lat)`."""
    w, h = 1080, 1500
    z = Lz(n, w, h, **SOL)
    r = random.Random(8)
    z(f'<rect width="{w}" height="{h}" fill="{z.rad((540, 750), 760, [(0, "#2a6a9a"), (0.6, "#14406a"), (1, "#0a2440")])}"/>')
    for k in range(26):   # olas del mar
        y = r.uniform(40, h - 40)
        x = r.uniform(0, w - 100)
        z(f'<path d="M{x:.0f} {y:.0f} q20 -8 40 0 t40 0" stroke="#5a9aca" stroke-width="3" fill="none" opacity="0.5"/>')

    def tierra(pts, op=1.0, base="#8aa860", luz="#c8d890"):
        xy = [mapa_xy(*p) for p in pts]
        d = suave(xy, t=0.35)
        z(f'<path d="{d}" fill="none" stroke="#9ad0f0" stroke-width="26" opacity="{0.35 * op:.2f}"/>',
          f'<path d="{d}" fill="{z.lin((0, 0), (w, h), [(0, luz), (0.5, base), (1, mix(base, "#3a4a2a", 0.4))])}" opacity="{op}"/>',
          f'<path d="{d}" fill="none" stroke="#f4ecc8" stroke-width="4" opacity="{0.8 * op:.2f}"/>')
        return d
    tierra(IRL, 0.55)
    d = tierra(GB)
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">')   # relieve: tierras altas de Escocia y Gales más oscuras
    for (lon, lat), rr in (((-4.5, 57.2), 180), ((-4.0, 56.6), 140), ((-3.7, 52.3), 110), ((-3.0, 54.5), 70), ((-2.0, 54.0), 60)):
        x, y = mapa_xy(lon, lat)
        z(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr}" ry="{rr * 0.8:.0f}" fill="#4a6a3a" opacity="0.45" filter="url(#blur20)"/>')
    for _ in range(40):
        lon, lat = r.uniform(-5.5, 1.5), r.uniform(50.2, 58.5)
        x, y = mapa_xy(lon, lat)
        z(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(6, 14):.0f}" fill="#3e5a2e" opacity="0.35"/>')
    z('</g>')
    z(f'<rect width="{w}" height="{h}" fill="{z.lin((0, 0), (w, 0), [(0, "#0a2440", 1), (0.16, "#0a2440", 0), (0.84, "#0a2440", 0), (1, "#0a2440", 1)])}"/>',
      f'<rect width="{w}" height="{h}" fill="{z.lin((0, 0), (0, h), [(0, "#0a2440", 1), (0.1, "#0a2440", 0), (0.9, "#0a2440", 0), (1, "#0a2440", 1)])}"/>')
    z.guardar(textura=False)
    return _a(n)


def _piedra(z, d, bbox, c0, c1, c2, r, liquen=True, motas=None):
    """Bloque de piedra con volumen (luz arriba a la izquierda), vetas, motas y algo de liquen."""
    x0, y0, x1, y1 = bbox
    cl = z.clip(d)
    z(f'<path d="{d}" fill="{z.lin((x0, y0), (x1, y1), [(0, c2), (0.4, c1), (1, c0)])}"/>', f'<g clip-path="{cl}">')
    for _ in range(int((x1 - x0) * (y1 - y0) / 4000)):   # textura de grano
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        z(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(1, 4):.1f}" fill="{r.choice((c0, c2))}" opacity="{r.uniform(0.2, 0.6):.2f}"/>')
    if motas:
        for _ in range(int((x1 - x0) * (y1 - y0) / 2500)):
            x, y = r.uniform(x0, x1), r.uniform(y0, y1)
            z(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(3, 9):.0f}" ry="{r.uniform(2, 6):.0f}" fill="{motas}" opacity="{r.uniform(0.4, 0.8):.2f}"/>')
    for _ in range(4):   # grietas/vetas
        x = r.uniform(x0, x1)
        z(f'<path d="M{x:.0f} {y0:.0f} q{r.uniform(-30, 30):.0f} {(y1 - y0) * 0.5:.0f} {r.uniform(-20, 20):.0f} {y1 - y0:.0f}" stroke="{c0}" stroke-width="{r.uniform(2, 5):.1f}" fill="none" opacity="0.5"/>')
    if liquen:
        for _ in range(int((x1 - x0) / 40)):
            x, y = r.uniform(x0, x1), r.uniform(y0, y0 + (y1 - y0) * 0.5)
            z(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(4, 14):.0f}" fill="{r.choice(("#c8c06a", "#a8b07a", "#e0d8a0"))}" opacity="0.45"/>')
    z(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{z.lin((x0, 0), (x1, 0), [(0, "#fff", 0.18), (0.3, "#fff", 0), (1, "#000", 0.35)])}"/></g>',
      f'<path d="{d}" fill="none" stroke="{c0}" stroke-width="3" opacity="0.6"/>')


def piedra_altar(n="piedra_altar"):
    """La piedra del altar: losa larga y baja de arenisca gris verdosa, tumbada, en perspectiva (cara de arriba + frente). 1100×440."""
    z = Lz(n, 1100, 440, **SOL)
    r = random.Random(31)
    z('<ellipse cx="550" cy="410" rx="520" ry="28" fill="#000" opacity="0.4" filter="url(#blur8)"/>')
    arriba = "M110 120 Q300 92 560 96 Q820 92 1010 116 L960 200 Q560 214 150 200 Z"
    frente = "M150 200 Q560 214 960 200 L1010 116 L1030 320 Q1000 392 940 398 Q560 412 170 398 Q100 380 90 320 L110 120 Z"
    _piedra(z, frente, (90, 116, 1030, 412), "#3a4238", "#6a7466", "#8a9486", r, liquen=False, motas="#c8ccb8")
    _piedra(z, arriba, (110, 92, 1010, 214), "#6a7466", "#9aa496", "#c8d0c0", r, motas="#e8ecd8")
    for _ in range(40):   # mica que brilla
        x, y = r.uniform(140, 980), r.uniform(100, 390)
        z(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1.8" fill="#ffffff" opacity="0.9"/>')
    z.guardar(textura=True)
    return _a(n)


def piedra_azul(n="piedra_azul"):
    """Piedra azul (dolerita moteada) en pie: pilar estrecho gris azulado con motas claras. 340×760, base en y≈740."""
    z = Lz(n, 340, 760, **SOL)
    r = random.Random(32)
    z('<ellipse cx="170" cy="742" rx="150" ry="16" fill="#000" opacity="0.4" filter="url(#blur8)"/>')
    d = "M70 740 L60 160 Q70 60 170 40 Q270 56 286 150 L290 740 Z"
    _piedra(z, d, (60, 40, 290, 740), "#2a3448", "#56688a", "#8aa0c4", r, liquen=True, motas="#dfe8f4")
    z.guardar(textura=True)
    return _a(n)


def sarsen(n, alto=1.0, sem=0, ancho=1.0):
    """Gran piedra sarsen en pie (gris claro, áspera). 360×900·alto."""
    hh = int(900 * alto)
    z = Lz(n, 360, hh, **SOL)
    r = random.Random(40 + sem)
    z(f'<ellipse cx="180" cy="{hh - 16}" rx="170" ry="16" fill="#000" opacity="0.4" filter="url(#blur8)"/>')
    w2 = 130 * ancho
    d = f"M{180 - w2 - 10:.0f} {hh - 20} L{180 - w2:.0f} 50 Q180 {20 + r.uniform(-10, 10):.0f} {180 + w2:.0f} 40 L{180 + w2 + 12:.0f} {hh - 20} Z"
    _piedra(z, d, (40, 20, 330, hh - 10), "#4a4a46", "#8a8a80", "#c8c6b8", r)
    z.guardar(textura=True)
    return _a(n)


def stonehenge(n="stonehenge", w=1400, h=760):
    """Stonehenge de frente y algo elevado: anillo trasero con dintel corrido, tres trilitos grandes en el centro, piedras azules
    bajas y dos tramos del anillo delantero a los lados (hueco central para ver dentro). Sin suelo; base en y≈h-30."""
    z = Lz(n, w, h, **SOL)
    r = random.Random(50)
    base = h - 30
    z(f'<ellipse cx="{w / 2}" cy="{base - 60}" rx="{w * 0.47:.0f}" ry="120" fill="#24361a" opacity="0.35" filter="url(#blur20)"/>')

    def bloque(x, yb, ww, hh, c, din=False):
        if din:
            d = f"M{x - ww / 2:.0f} {yb:.0f} L{x - ww / 2 + 4:.0f} {yb - hh:.0f} L{x + ww / 2 - 4:.0f} {yb - hh:.0f} L{x + ww / 2:.0f} {yb:.0f} Z"
        else:
            t = r.uniform(-8, 8)
            d = (f"M{x - ww / 2:.0f} {yb:.0f} L{x - ww / 2 + 6 + t * 0.3:.0f} {yb - hh + 18:.0f} Q{x:.0f} {yb - hh - 6:.0f} {x + ww / 2 - 6:.0f} {yb - hh + 14 + t:.0f} "
                 f"L{x + ww / 2:.0f} {yb:.0f} Z")
        _piedra(z, d, (x - ww / 2, yb - hh - 10, x + ww / 2, yb), *c, r, liquen=not din)
    lejos = ("#6a6e6a", "#9a9e98", "#cfd0c6")
    medio = ("#56584e", "#8a8a80", "#c4c2b4")
    cerca = ("#3e3e38", "#76766c", "#b4b2a2")
    azul = ("#2a3448", "#56688a", "#8aa0c4")
    # anillo trasero: arco de piedras pequeñas con dintel corrido
    yb_t = base - 250
    xs = [w * (0.14 + 0.08 * k) for k in range(10)]
    for k, x in enumerate(xs):
        bloque(x, yb_t - math.sin(math.pi * k / 9) * 40, 74, 230, lejos)
    z(f'<path d="M{xs[0] - 40:.0f} {yb_t - 236:.0f} Q{w / 2:.0f} {yb_t - 300:.0f} {xs[-1] + 40:.0f} {yb_t - 236:.0f} L{xs[-1] + 40:.0f} {yb_t - 200:.0f} Q{w / 2:.0f} {yb_t - 262:.0f} {xs[0] - 40:.0f} {yb_t - 200:.0f} Z" '
      f'fill="{z.lin((0, yb_t - 300), (0, yb_t - 200), [(0, lejos[2]), (1, lejos[0])])}"/>')
    # trilitos del centro (el del medio, el más alto)
    for x, hh in ((w * 0.33, 330), (w * 0.67, 330), (w * 0.5, 420)):
        yb = base - 110
        bloque(x - 52, yb, 92, hh, medio)
        bloque(x + 52, yb, 92, hh, medio)
        bloque(x, yb - hh + 6, 230, 50, medio, din=True)
    # piedras azules bajas y la losa del altar (tumbada en el centro)
    for k in range(10):
        x = w * 0.22 + k * w * 0.062 + r.uniform(-8, 8)
        bloque(x, base - 70 + r.uniform(-6, 6), 44, r.uniform(80, 120), azul)
    z(f'<path d="M{w * 0.42:.0f} {base - 70} L{w * 0.43:.0f} {base - 96} L{w * 0.58:.0f} {base - 98} L{w * 0.59:.0f} {base - 70} Z" fill="#7a8476"/>')
    # anillo delantero: dos tramos a los lados
    for xs_, lado in (((w * 0.06, w * 0.17, w * 0.28), -1), ((w * 0.72, w * 0.83, w * 0.94), 1)):
        for x in xs_:
            bloque(x, base, 120, 330, cerca)
        z(f'<path d="M{xs_[0] - 64:.0f} {base - 330:.0f} L{xs_[-1] + 64:.0f} {base - 330:.0f} L{xs_[-1] + 64:.0f} {base - 378:.0f} L{xs_[0] - 64:.0f} {base - 378:.0f} Z" '
          f'fill="{z.lin((0, base - 378), (0, base - 330), [(0, cerca[2]), (1, cerca[0])])}"/>')
    z(f'<path d="M{w * 0.36:.0f} {base + 4} L{w * 0.37:.0f} {base - 50} L{w * 0.47:.0f} {base - 56} L{w * 0.48:.0f} {base + 2} Z" fill="#62645a"/>')   # piedra caída
    z.guardar(textura=True)
    return _a(n)


def circon(n="circon"):
    """Cristal de circón muy aumentado: prisma de cuatro caras con puntas, rosado y translúcido, con bandas de crecimiento. 420×760."""
    z = Lz(n, 420, 760, **SALA)
    caras = [("M210 40 L120 200 L210 240 Z", "#f6c8d8"), ("M210 40 L300 200 L210 240 Z", "#d890b0"),
             ("M120 200 L210 240 L210 560 L120 520 Z", "#e8a8c0"), ("M300 200 L210 240 L210 560 L300 520 Z", "#b86a90"),
             ("M120 520 L210 560 L210 720 Z", "#d898b0"), ("M300 520 L210 560 L210 720 Z", "#9a4a72")]
    z(f'<ellipse cx="210" cy="380" rx="200" ry="360" fill="#ff9ad0" opacity="0.25" filter="url(#blur20)"/>')
    for d, c in caras:
        z(f'<path d="{d}" fill="{c}" opacity="0.92" stroke="#fff0f6" stroke-width="2"/>')
    for k in range(1, 7):   # bandas de crecimiento (como anillos de un árbol: guardan la edad)
        y0 = 200 + k * 45
        z(f'<path d="M{120 + k * 4} {y0 - 40} L210 {y0} L{300 - k * 4} {y0 - 40}" stroke="#ffffff" stroke-width="2" fill="none" opacity="0.45"/>')
    z('<path d="M140 220 L150 500" stroke="#ffffff" stroke-width="8" opacity="0.6" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def barco_neo(n="barco_neo"):
    """Embarcación de tablones del Neolítico (sin vela) con la losa de piedra a bordo y remos a los lados. 1200×460; línea del agua y≈330."""
    z = Lz(n, 1200, 460, **SOL)
    r = random.Random(60)
    z(f'<path d="M60 250 Q100 360 260 370 L940 370 Q1100 360 1150 240 L1100 250 Q1040 300 940 305 L260 305 Q140 300 110 250 Z" '
      f'fill="{z.lin((0, 240), (0, 370), [(0, "#a8703a"), (0.5, "#7a4a22"), (1, "#3a2010")])}"/>')
    for k in range(4):   # tablones
        y = 270 + k * 24
        z(f'<path d="M{90 + k * 30} {y} Q600 {y + 30} {1120 - k * 30} {y}" stroke="#4a2a12" stroke-width="3" fill="none" opacity="0.7"/>')
    # la losa a bordo
    z(f'<path d="M330 300 L350 210 Q600 196 860 210 L880 300 Z" fill="{z.lin((0, 200), (0, 300), [(0, "#b8c0b0"), (0.4, "#7a8476"), (1, "#3a4238")])}"/>')
    for _ in range(30):
        z(f'<circle cx="{r.uniform(360, 860):.0f}" cy="{r.uniform(210, 296):.0f}" r="{r.uniform(1, 3):.1f}" fill="#e8ecd8" opacity="0.6"/>')
    for x in (200, 420, 640, 860, 1020):   # remos
        z(f'<path d="M{x} 300 L{x - 70} 420" stroke="#6a4020" stroke-width="12" stroke-linecap="round"/><ellipse cx="{x - 76}" cy="425" rx="14" ry="30" fill="#7a4a22" transform="rotate(30 {x - 76} 425)"/>')
    z('<path d="M80 250 Q120 255 140 262" stroke="#ffd8a0" stroke-width="4" fill="none" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def trineo(n="trineo"):
    """La losa sobre un trineo de madera que va sobre troncos (transporte por tierra). 1100×460, suelo en y≈445."""
    z = Lz(n, 1100, 460, **SOL)
    r = random.Random(61)
    z('<ellipse cx="550" cy="445" rx="520" ry="18" fill="#000" opacity="0.4" filter="url(#blur8)"/>')
    for x in (180, 420, 660, 900):   # troncos rodillo
        z(f'<circle cx="{x}" cy="400" r="40" fill="{z.rad((x - 12, 388), 46, [(0, "#c89a6a"), (0.6, "#8a5a30"), (1, "#4a2a12")])}"/>',
          f'<circle cx="{x}" cy="400" r="22" fill="none" stroke="#5a3418" stroke-width="3"/><circle cx="{x}" cy="400" r="8" fill="#5a3418"/>')
    z(f'<rect x="80" y="320" width="940" height="36" rx="10" fill="{z.lin((0, 320), (0, 356), [(0, "#a8703a"), (1, "#5a3418")])}"/>')
    z(f'<path d="M150 322 L170 190 Q550 172 930 190 L950 322 Z" fill="{z.lin((0, 180), (0, 322), [(0, "#b8c0b0"), (0.4, "#7a8476"), (1, "#3a4238")])}"/>')
    for _ in range(40):
        z(f'<circle cx="{r.uniform(180, 930):.0f}" cy="{r.uniform(192, 318):.0f}" r="{r.uniform(1, 3):.1f}" fill="#e8ecd8" opacity="0.6"/>')
    z('<path d="M80 336 L-10 300" stroke="#c8a870" stroke-width="10"/><path d="M80 344 L-10 380" stroke="#c8a870" stroke-width="10"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_llanura(L, sem=1241, tarde=False):
    """Llanura de hierba suave bajo un cielo amplio (como la de Stonehenge). Suelo donde se posa el monumento: y≈1250."""
    w, h = L.w, L.h
    r = random.Random(sem)
    yhz = 1040
    if tarde:
        cielo = ((0, "#2a2a6a"), (0.4, "#8a4a8a"), (0.7, "#f08a5a"), (0.9, "#ffd08a"), (1, "#fff0c8"))
        sol_c = "#fff0c0"
    else:
        cielo = ((0, "#3a7ac8"), (0.5, "#7ab8e8"), (0.85, "#cfe6f6"), (1, "#f4f8fc"))
        sol_c = "#ffffff"
    L.add(L.rect(L.lg(*cielo), h=yhz + 40))
    sx, sy = (740, yhz - 40) if tarde else (820, 420)
    L.add(L.luz(sx, sy, 700, 600, "#fff0c8", 0.6), L.brillo(sx, sy, 160, 160, sol_c, 0.9))
    for k in range(7):
        L.add(IE._nube(L, r.uniform(0, w), r.uniform(220, yhz - 260), r.uniform(0.6, 1.2), r,
                       c_luz="#ffe0c0" if tarde else "#ffffff", c_sombra="#a07090" if tarde else "#c9dcef", op=0.85))
    cols = (["#6a6a8a", "#4a4a6a", "#2a3a2a", "#1a2a16"] if tarde else ["#9ab8a8", "#7aa070", "#5a8a42", "#3e6a2a"])
    for i, c in enumerate(cols):
        y0 = yhz + i * 70
        pts = linea_ruido(r, -60, y0 + r.uniform(-10, 10), w + 60, y0 + r.uniform(-10, 10), 8, 24, 0.4)
        d = suave(pts, cerrado=False) + f" L{w + 60} {h + 40} L-60 {h + 40} Z"
        L.add(f'<path d="{d}" fill="{L.lg((0, mezcla(c, "#ffffff", 0.12)), (1, mezcla(c, "#000000", 0.25)))}"/>')
        L.add(L.bruma(y0 + 30, 70, "#ffe8d0" if tarde else "#e8f4f8", 0.35 - i * 0.07))
    hierba = []
    for _ in range(700):
        x = r.uniform(-20, w + 20)
        y = r.uniform(yhz + 230, h)
        s = (y - yhz) / (h - yhz)
        hl = 8 + 30 * s
        hierba.append(f'<path d="M{x:.0f} {y:.0f} q{r.uniform(-4, 4):.0f} {-hl / 2:.0f} {r.uniform(-8, 8):.0f} {-hl:.0f}" stroke="{"#2a3a1a" if tarde else "#4a7a2a"}" stroke-width="{1 + 2 * s:.1f}" fill="none" opacity="0.7"/>')
    L.add("".join(hierba))
    L.add(L.oscuridad(540, 1000, 900, 1300, "#0a0a14", 0.5 if tarde else 0.3, 0.0, 0.1))
    return {"suelo": 1250}


def bg_costa_neo(L, sem=1242):
    """Costa rocosa al amanecer: acantilados verdes a la derecha, mar abierto y bruma. Línea del agua y≈1100."""
    w, h = L.w, L.h
    r = random.Random(sem)
    ymar = 980
    L.add(L.rect(L.lg((0, "#4a5a8a"), (0.5, "#c89a8a"), (0.85, "#ffd0a0"), (1, "#fff0d0")), h=ymar + 20))
    L.add(L.luz(300, ymar - 30, 700, 400, "#ffe0b0", 0.6), L.brillo(300, ymar - 40, 120, 120, "#fff6e0", 0.95))
    for k in range(5):
        L.add(IE._nube(L, r.uniform(0, w), r.uniform(250, 800), r.uniform(0.5, 1.0), r, c_luz="#ffe0c8", c_sombra="#8a7090", op=0.7))
    # acantilados
    for i, (x0, c) in enumerate(((600, "#7a8aa0"), (720, "#4a6a5a"), (820, "#2a4a3a"))):
        top = 620 + i * 90
        d = f"M{x0} {ymar + 10} L{x0 + 40} {top + 60} Q{x0 + 120} {top} {w + 60} {top - 20} L{w + 60} {ymar + 60} Z"
        L.add(f'<path d="{d}" fill="{L.lg((0, c), (1, mezcla(c, "#000000", 0.4)))}"/>',
              f'<path d="M{x0 + 40} {top + 60} Q{x0 + 120} {top} {w + 60} {top - 20}" stroke="#8ab86a" stroke-width="18" fill="none" opacity="{0.4 + 0.15 * i:.2f}"/>')
    L.add(L.rect(L.lg((0, "#d8a890"), (0.1, "#6a7aa0"), (1, "#1a2a4a")), y=ymar, h=h - ymar))
    L.add(f'<path d="M300 {ymar} L200 {h} L400 {h} Z" fill="{L.lg((0, "#fff0c8", 0.5), (1, "#fff0c8", 0.0))}"/>')
    for _ in range(140):
        y = r.uniform(ymar + 10, h)
        s = (y - ymar) / (h - ymar)
        x = r.uniform(-50, w)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{20 + 40 * s:.0f} {-4 - 6 * s:.0f} {40 + 80 * s:.0f} 0" stroke="#ffe8c8" stroke-width="{1 + 3 * s:.1f}" fill="none" opacity="{0.25 + 0.3 * (1 - s):.2f}"/>')
    L.add(L.bruma(ymar - 10, 80, "#ffe8d8", 0.5))
    return {"suelo": 1100}


def bg_tierras_altas(L, sem=1243):
    """Montañas y bosques espesos (el camino por tierra): picos en capas con bruma y pinos oscuros delante. Suelo y≈1400."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#5a7a9a"), (0.6, "#b8c8d0"), (1, "#e0e4e0"))))
    cols = ["#9aaab8", "#7a8a98", "#5a6a6a", "#3a4a3a", "#22301e"]
    for i, c in enumerate(cols):
        y0 = 700 + i * 140
        pts = [(-60, y0 + 200)]
        x = -60
        while x < w + 60:
            x += r.uniform(120, 260)
            pts.append((x, y0 - r.uniform(60, 260 - i * 30)))
            x += r.uniform(80, 160)
            pts.append((x, y0 + r.uniform(0, 60)))
        d = suave(pts, cerrado=False) + f" L{w + 60} {h + 40} L-60 {h + 40} Z"
        L.add(f'<path d="{d}" fill="{L.lg((0, mezcla(c, "#ffffff", 0.15)), (1, mezcla(c, "#000000", 0.2)))}"/>')
        if i >= 2:
            for _ in range(30 + i * 10):   # pinos
                px = r.uniform(-20, w + 20)
                py = y0 + r.uniform(40, 200)
                s = 0.4 + i * 0.25
                L.add(f'<path d="M{px:.0f} {py - 90 * s:.0f} L{px - 26 * s:.0f} {py:.0f} L{px + 26 * s:.0f} {py:.0f} Z" fill="{mezcla(c, "#000000", 0.35)}"/>')
        L.add(L.bruma(y0 + 120, 120, "#e8eef0", 0.5 - i * 0.08))
    L.add(L.oscuridad(540, 900, 900, 1300, "#0a1010", 0.5, 0.0, 0.15))
    return {"suelo": 1400}


# =========================================================================== personas
POLAR = _pj(nombre="polar", fem=True, peinado="coleta", pelo="#3a2418", top=mat("#c8392c", "#ec6a58", "#7a1c14"), prenda="parka",
            pant=mat("#2e3440", "#525b6b", "#191d25"), calzado="bota", bota=mat("#3a2a1e"), edad=36, piel=PIEL4, gorro="#2a6a9e")
GEMELO = _pj(nombre="gemelo", peinado="rizado", pelo="#2a1a10", top=mat("#2f8a7a", "#5fc0ae", "#16483e"), prenda="polar",
             pant=mat("#3b5274", "#5f7aa0", "#1f2c42"), vaquero=True, calzado="zapato", bota=mat("#5a3a24"), edad=24, piel=PIEL2, iris="#3a2414")
GEOLOGA = _pj(nombre="geologa", fem=True, peinado="melena", pelo="#5a3418", top=mat("#e8ecf0", "#ffffff", "#a8b0bc"), prenda="camisa",
              pant=mat("#2e3440"), calzado="zapato", bota=mat("#2a1d14"), edad=40, piel=PIEL4, iris="#3d6a5a")


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # 01
    micromet_fuego(); esferula(); micromet_grano(); cometa(); concordia(); barril(); microscopio(); tejado(); iman()
    T25.p_de_pie("cientifica_polar", POLAR, 1, "concentrada", 0, luz=FRIO)
    _a(busto("cara_polar", POLAR, "sorpresa", ang=-4, luz=FRIO))
    # 02
    tipos = (("verticilo", 1), ("presilla", 2), ("arco", 3))
    for t, s in tipos:
        yema(f"huella_{t}", cfg_huella(t, s))
    yema("huella_gemelo_a", cfg_huella("verticilo", 7, giro=1.6, dx=-20))
    yema("huella_gemelo_b", cfg_huella("verticilo", 8, giro=-1.1, dx=40, dy=-40))
    for i, t in enumerate(("verticilo", "presilla", "arco", "presilla", "verticilo", "presilla", "verticilo", "arco", "presilla", "verticilo")):
        yema(f"huella_d{i}", cfg_huella(t, 100 + i), lam=17)
    cfg_o = cfg_huella("verticilo", 5, giro=0.8)
    cfg_o[1]["t0"], cfg_o[2]["t0"] = 12, 0
    for k, lim in enumerate((48, 105, 400)):
        yema(f"yema_ondas_{k + 1}", cfg_o, hasta=lim, focos=(k < 2))
    dedo_lado(); adn(); lupa_gr()
    T25.p_de_pie("gemelo_a", GEMELO, 0, "sonrisa", 0, luz=SALA)
    T25.p_de_pie("gemelo_b", GEMELO, 3, "sonrisa", 0, luz=SALA)
    _a(busto("cara_gemelo", GEMELO, "sonrisa", ang=0, luz=SALA))
    # 03
    mapa_gb(); piedra_altar(); piedra_azul(); stonehenge(); circon(); barco_neo(); trineo()
    for i, (a, an) in enumerate(((1.0, 1.0), (0.85, 0.8))):
        sarsen(f"sarsen_{i}", a, i, an)
    T25.p_de_pie("geologa", GEOLOGA, 1, "concentrada", 0, luz=SALA)
    _a(busto("cara_geologa", GEOLOGA, "sorpresa", ang=-3, luz=SALA))
    fondos = ((bg_antartida, {}, "bg_antartida"), (bg_espacio_polvo, {}, "bg_espacio_polvo"), (bg_utero, {}, "bg_utero"),
              (bg_laboratorio, {}, "bg_laboratorio"), (bg_llanura, {}, "bg_llanura"), (bg_llanura, {"tarde": True}, "bg_llanura_tarde"),
              (bg_costa_neo, {}, "bg_costa_neo"), (bg_tierras_altas, {}, "bg_tierras_altas"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9950 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
