"""Ilustraciones del lote 2026-12-09-banco-j (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12)
y añade solo las piezas nuevas: 01 la lluvia de metano de Titán · 02 los dientes del caracol y de la lapa · 03 el sonido Bloop.
La ballena azul de perfil se dibuja con la función de `ilus_1209a` (banco-a), cargada por ruta.
Uso: python3 ilus_1209j.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL4, mix  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T03 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T03)
T25 = T03.T25


def _carga_1209a():
    sys.dont_write_bytecode = True   # no dejar __pycache__ en la carpeta de banco-a
    s = importlib.util.spec_from_file_location("ilus_1209a", os.path.join(RAIZ, "lotes", "2026-12-09-banco-a", "generadores", "ilus_1209a.py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
TITAN = dict(luz=(-0.6, -0.8), rim="#ffd08a")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _encima(src, dst, svg):
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


def _blob(cx, cy, rx, ry, r, n=14, amp=0.18):
    """Contorno irregular cerrado (nube, mar, roca)."""
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        f = 1 + r.uniform(-amp, amp)
        pts.append((cx + rx * f * math.cos(a), cy + ry * f * math.sin(a)))
    d = f"M{F((pts[0][0] + pts[-1][0]) / 2)} {F((pts[0][1] + pts[-1][1]) / 2)}"
    for i in range(n):
        p, q = pts[i], pts[(i + 1) % n]
        d += f" Q{F(p[0])} {F(p[1])} {F((p[0] + q[0]) / 2)} {F((p[1] + q[1]) / 2)}"
    return d + " Z"


# =========================================================================== 01 · Titán
def titan(n="titan"):
    """Titán: globo naranja envuelto en su neblina espesa, con un halo azulado en el borde (800×800, radio 300)."""
    z = Lz(n, 800, 800, **TITAN)
    R = 300
    z(f'<circle cx="400" cy="400" r="{R + 60}" fill="{z.rad((400, 400), R + 60, [(0.78, "#9ac8ff", 0.0), (0.84, "#9ac8ff", 0.35), (0.9, "#f0b060", 0.3), (1, "#f0b060", 0)])}"/>',
      f'<circle cx="400" cy="400" r="{R}" fill="{z.rad((330, 320), R * 1.2, [(0, "#f6c878"), (0.5, "#e09640"), (0.85, "#b0601e"), (1, "#6a3410")])}"/>')
    cl = z.clip(f"M{400 - R} 400 A{R} {R} 0 1 0 {400 + R} 400 A{R} {R} 0 1 0 {400 - R} 400 Z")
    r = random.Random(21)
    z(f'<g clip-path="{cl}">')
    for k in range(7):   # bandas suaves de la neblina
        y = 160 + k * 75
        z(f'<path d="M80 {y} Q400 {y + r.uniform(-25, 25)} 720 {y}" stroke="#fff0c8" stroke-width="{r.uniform(18, 34):.0f}" fill="none" opacity="{r.uniform(0.08, 0.16):.2f}" filter="url(#blur8)"/>')
    for _ in range(5):   # sombras de los mares a través de la bruma
        x, y = r.uniform(250, 560), r.uniform(150, 330)
        z(f'<path d="{_blob(x, y, r.uniform(30, 70), r.uniform(18, 40), r)}" fill="#5a2a0a" opacity="0.18" filter="url(#blur8)"/>')
    z(f'<circle cx="400" cy="400" r="{R}" fill="{z.rad((310, 300), R * 1.3, [(0, "#ffffff", 0.2), (0.5, "#000000", 0.0), (0.85, "#200800", 0.45), (1, "#100400", 0.8)])}"/></g>',
      f'<path d="M190 250 Q260 140 390 110" stroke="#fff4d8" stroke-width="12" fill="none" opacity="0.3" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def saturno(n="saturno"):
    """Saturno con sus anillos inclinados (1400×700): la mitad de atrás del anillo pasa por detrás del planeta."""
    w, h = 1400, 700
    z = Lz(n, w, h, **SOL)
    cx, cy, R = 700, 350, 210
    rot = -14

    def anillos(arriba):
        cl = z.clip(f"M0 0 L{w} 0 L{w} {cy} L0 {cy} Z" if arriba else f"M0 {cy} L{w} {cy} L{w} {h} L0 {h} Z")
        s = f'<g clip-path="{cl}"><g transform="rotate({rot} {cx} {cy})">'
        for rx, ry, c, wdt, op in ((620, 140, "#c8a878", 34, 0.75), (560, 126, "#e8d2a8", 46, 0.9), (480, 108, "#b89868", 26, 0.7),
                                  (420, 94, "#d8c098", 22, 0.6), (650, 147, "#a88858", 8, 0.5)):
            s += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{c}" stroke-width="{wdt}" opacity="{op}"/>'
        return s + '<ellipse cx="700" cy="350" rx="520" ry="117" fill="none" stroke="#3a2a18" stroke-width="5" opacity="0.5"/></g></g>'
    z(anillos(True))
    z(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((cx - 60, cy - 70), R * 1.2, [(0, "#fbe6b8"), (0.55, "#e0bc80"), (0.9, "#a07a48"), (1, "#5a3e20")])}"/>')
    cl = z.clip(f"M{cx - R} {cy} A{R} {R} 0 1 0 {cx + R} {cy} A{R} {R} 0 1 0 {cx - R} {cy} Z")
    z(f'<g clip-path="{cl}"><g transform="rotate({rot} {cx} {cy})">')
    for k, (dy, c, wd) in enumerate(((-150, "#f4dcaa", 30), (-95, "#c89a60", 22), (-40, "#ecd2a0", 30), (20, "#b88a54", 18), (70, "#f0d8a8", 26), (130, "#c09060", 22))):
        z(f'<path d="M{cx - 260} {cy + dy} Q{cx} {cy + dy + 18} {cx + 260} {cy + dy}" stroke="{c}" stroke-width="{wd}" fill="none" opacity="0.7"/>')
    z('</g>', f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((cx - 80, cy - 90), R * 1.35, [(0, "#ffffff", 0.15), (0.5, "#000", 0), (1, "#140a00", 0.7)])}"/></g>')
    # sombra de los anillos sobre el planeta
    z(f'<g clip-path="{cl}"><g transform="rotate({rot} {cx} {cy})"><ellipse cx="{cx}" cy="{cy + 40}" rx="560" ry="40" fill="none" stroke="#2a1a08" stroke-width="16" opacity="0.35"/></g></g>')
    z(anillos(False))
    z.guardar(textura=True)
    return _a(n)


def bg_titan_lago(L, sem=1221):
    """Orilla de un lago de metano en Titán: cielo naranja espeso, colinas oscuras, lago negro brillante y piedras de hielo. Suelo y≈1500."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#6a3010"), (0.25, "#b0601e"), (0.5, "#e8a04a"), (0.62, "#f4c27a"), (1, "#f4c27a")), h=1180))
    L.add(L.luz(380, 520, 520, 360, "#ffe0a0", 0.55))
    for k in range(6):   # bancos de neblina
        y = 300 + k * 130
        L.add(f'<path d="M-50 {y} Q300 {y - 40} 600 {y} T1150 {y}" stroke="#ffd896" stroke-width="{r.uniform(30, 60):.0f}" fill="none" opacity="{r.uniform(0.12, 0.25):.2f}" filter="url(#blur20)"/>')
    L.add('<path d="M-20 1120 Q140 1010 300 1060 Q430 980 560 1050 Q720 990 860 1060 Q980 1020 1100 1070 L1100 1190 L-20 1190 Z" fill="#9a5a2a" opacity="0.75"/>',
          '<path d="M-20 1150 Q200 1090 380 1130 Q600 1080 800 1130 Q960 1100 1100 1130 L1100 1190 L-20 1190 Z" fill="#6a3814"/>')
    L.add(L.bruma(1110, 160, "#f4c27a", 0.45))
    # el lago: oscuro y liso, con el reflejo del cielo naranja
    L.add(L.rect(L.lg((0, "#3a1c0a"), (0.4, "#1e0e06"), (1, "#0e0703")), y=1180, h=340))
    L.add(L.rect(L.lg((0, "#f4b860", 0.45), (0.5, "#f4b860", 0.0)), y=1180, h=200))
    for _ in range(40):
        x, y = r.uniform(-40, w), r.uniform(1195, 1480)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{r.uniform(30, 70):.0f} -4 {r.uniform(60, 140):.0f} 0" stroke="#f0a850" stroke-width="2.5" fill="none" opacity="{r.uniform(0.15, 0.45):.2f}"/>')
    # orilla con guijarros de hielo
    L.add(f'<path d="M-20 1470 Q240 1440 520 1470 Q800 1500 1100 1460 L1100 {h} L-20 {h} Z" fill="{L.lg((0, "#8a5a32"), (0.4, "#6a4020"), (1, "#2e1a0a"))}"/>')
    for _ in range(90):
        x, y = r.uniform(-20, w + 20), r.uniform(1490, h)
        rr = r.uniform(10, 34) * (0.6 + (y - 1480) / 700)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr:.0f}" ry="{rr * 0.62:.0f}" fill="#c8b8a0"/>',
              f'<ellipse cx="{x - rr * 0.25:.0f}" cy="{y - rr * 0.22:.0f}" rx="{rr * 0.5:.0f}" ry="{rr * 0.28:.0f}" fill="#f4e8d4" opacity="0.7"/>',
              f'<ellipse cx="{x + rr * 0.1:.0f}" cy="{y + rr * 0.45:.0f}" rx="{rr * 0.9:.0f}" ry="{rr * 0.2:.0f}" fill="#1a0e04" opacity="0.35"/>')
    L.add(L.polvo(70, 0, 200, w, 1150, "#fff0c8", 2.2, 0.4, sem))
    L.add(L.oscuridad(540, 960, 900, 1300, "#1a0800", 0.6, 0.0, 0.25))
    return {}


def bg_titan_aire(L, sem=1222):
    """Titán desde el aire (lo que vio la sonda al bajar): meseta clara cortada por cauces oscuros y serpenteantes que bajan
    a una llanura oscura (abajo a la derecha). Vista cenital, sin horizonte."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#e8b474"), (0.6, "#d09a5a"), (1, "#b07a40"))))
    for _ in range(40):
        L.add(f'<path d="{_blob(r.uniform(0, w), r.uniform(0, h), r.uniform(60, 180), r.uniform(40, 120), r)}" fill="{r.choice(("#f4c88a", "#b88450"))}" opacity="{r.uniform(0.12, 0.3):.2f}"/>')
    llan = "M1100 1150 Q860 1180 700 1320 Q560 1450 420 1560 Q260 1680 -20 1700 L-20 1940 L1100 1940 Z"
    L.add(f'<path d="{llan}" fill="{L.lg((0, "#5a3618"), (1, "#3a200c"))}"/>',
          '<path d="M1100 1150 Q860 1180 700 1320 Q560 1450 420 1560 Q260 1680 -20 1700" stroke="#f0c080" stroke-width="6" fill="none" opacity="0.35"/>')

    def rio(pts, g0, g1):
        """Cauce serpenteante que se ensancha de g0 a g1, con orillas claras."""
        d = f"M{pts[0][0]} {pts[0][1]}"
        P = [pts[0]] + pts + [pts[-1]]
        for i in range(1, len(P) - 2):   # Catmull-Rom → Bézier (curva suave que pasa por los puntos)
            p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
            c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
            c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
            d += f" C{c1[0]:.0f} {c1[1]:.0f} {c2[0]:.0f} {c2[1]:.0f} {p2[0]} {p2[1]}"
        for k, (col, extra, op) in enumerate((("#f8dcaa", 18, 0.45), ("#6a3c18", 6, 0.9), ("#3a1e0a", 0, 0.95))):
            L.add(f'<path d="{d}" stroke="{col}" stroke-width="{(g0 + g1) / 2 + extra:.0f}" fill="none" stroke-linecap="round" opacity="{op}"/>')
        L.add(f'<path d="{d}" stroke="#a86a30" stroke-width="3" fill="none" opacity="0.5" transform="translate(-6 -6)"/>')
    rio([(120, -40), (300, 220), (180, 480), (420, 700), (330, 950), (560, 1150), (700, 1320)], 40, 60)
    rio([(1120, 200), (900, 380), (980, 620), (760, 820), (820, 1050), (900, 1220)], 30, 44)
    rio([(-40, 820), (120, 950), (60, 1180), (260, 1350), (380, 1590)], 26, 34)
    rio([(640, 380), (520, 520), (600, 640), (420, 700)], 16, 18)
    rio([(1080, 900), (960, 960), (900, 900), (780, 1000), (820, 1050)], 14, 16)
    L.add(L.oscuridad(540, 960, 900, 1300, "#1a0800", 0.5, 0.0, 0.25))
    return {}


def nube_metano(n="nube_metano"):
    """Nube de metano de Titán: algodón crema anaranjado, panza más oscura (900×420)."""
    z = Lz(n, 900, 420, **TITAN)
    r = random.Random(4)
    for k in range(13):
        x, y, rr = r.uniform(170, 730), r.uniform(150, 260), r.uniform(80, 150)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="{z.rad((x - rr * 0.3, y - rr * 0.4), rr * 1.2, [(0, "#fff2d4"), (0.6, "#f2c88a"), (1, "#c88a48")])}"/>')
    z('<path d="M120 300 Q450 360 800 300 L800 340 Q450 400 120 340 Z" fill="#a8682a" opacity="0.35" filter="url(#blur8)"/>')
    z.guardar(textura=True)
    return _a(n)


def gota_metano(n="gota_metano"):
    """Gota de metano líquido: ámbar translúcido con brillo (220×320)."""
    z = Lz(n, 220, 320, **TITAN)
    d = "M110 20 Q150 110 190 190 Q210 290 110 300 Q10 290 30 190 Q70 110 110 20 Z"
    z(f'<path d="{d}" fill="{z.rad((90, 200), 140, [(0, "#ffe0a0", 0.95), (0.6, "#f0a040", 0.85), (1, "#a8580e", 0.95)])}"/>',
      '<ellipse cx="80" cy="200" rx="22" ry="40" fill="#ffffff" opacity="0.7"/>',
      '<path d="M150 230 Q160 270 130 285" stroke="#fff4d8" stroke-width="6" fill="none" opacity="0.6" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def lluvia(n="lluvia_metano", w=1080, h=1000, sem=6, color="#ffc670"):
    """Cortina de lluvia: rayas finas y gotas (para moverla hacia abajo)."""
    z = Lz(n, w, h, **TITAN)
    r = random.Random(sem)
    for _ in range(170):
        x, y, l = r.uniform(0, w), r.uniform(0, h - 80), r.uniform(40, 90)
        z(f'<path d="M{F(x)} {F(y)} l-10 {F(l)}" stroke="{color}" stroke-width="{F(r.uniform(3, 6))}" opacity="{r.uniform(0.35, 0.8):.2f}" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def _paracaidas(z, cx, top, ancho):
    """Paracaídas rayado naranja y blanco, visto de lado."""
    a2 = ancho / 2
    cup = f"M{F(cx - a2)} {F(top + 0.42 * ancho)} Q{F(cx - a2)} {F(top)} {F(cx)} {F(top)} Q{F(cx + a2)} {F(top)} {F(cx + a2)} {F(top + 0.42 * ancho)} Q{F(cx)} {F(top + 0.3 * ancho)} {F(cx - a2)} {F(top + 0.42 * ancho)} Z"
    z(f'<path d="{cup}" fill="#f4f0e8"/>')
    cl = z.clip(cup)
    z(f'<g clip-path="{cl}">')
    for k in range(-3, 4, 2):
        x = cx + k * ancho / 8
        z(f'<path d="M{F(x - ancho / 16)} {F(top - 10)} L{F(x + ancho / 16)} {F(top - 10)} L{F(x + ancho / 10)} {F(top + 0.5 * ancho)} L{F(x - ancho / 10)} {F(top + 0.5 * ancho)} Z" fill="#e8662a"/>')
    z(f'<path d="{cup}" fill="{z.lin((cx - a2, 0), (cx + a2, 0), [(0, "#ffffff", 0.25), (0.5, "#000", 0), (1, "#3a1a00", 0.35)])}"/></g>')
    return top + 0.42 * ancho


def huygens(n, paracaidas=True):
    """La sonda Huygens: escudo dorado en forma de plato con la cápsula encima; con paracaídas (600×1000) o posada (520×300)."""
    if paracaidas:
        w, h = 600, 1000
        z = Lz(n, w, h, **TITAN)
        y_cup = _paracaidas(z, 300, 30, 520)
        cy = 820
    else:
        w, h = 520, 300
        z = Lz(n, w, h, **TITAN)
        sombra_suelo(z, 260, 270, 220, 20, op=0.45)
        cy = 170
    if paracaidas:
        for dx in (-250, -150, -50, 50, 150, 250):
            z(f'<path d="M{300 + dx} {F(y_cup - 6)} L{300 + dx * 0.25} {cy - 60}" stroke="#e8e0d0" stroke-width="3" opacity="0.8"/>')
    cx = w / 2
    z(f'<path d="M{F(cx - 200)} {cy + 20} Q{F(cx)} {cy + 110} {F(cx + 200)} {cy + 20} Q{F(cx)} {cy + 55} {F(cx - 200)} {cy + 20} Z" fill="{z.lin((cx - 200, 0), (cx + 200, 0), [(0, "#f4d060"), (0.5, "#c89020"), (1, "#7a5208")])}"/>',
      f'<path d="M{F(cx - 120)} {cy + 22} Q{F(cx - 110)} {cy - 50} {F(cx)} {cy - 60} Q{F(cx + 110)} {cy - 50} {F(cx + 120)} {cy + 22} Z" fill="{z.lin((cx - 120, 0), (cx + 120, 0), [(0, "#e8e8ec"), (0.5, "#b8bcc4"), (1, "#5a5e66")])}"/>',
      f'<ellipse cx="{F(cx)}" cy="{cy + 22}" rx="200" ry="24" fill="#f6dc80" opacity="0.8"/>',
      f'<rect x="{F(cx - 30)}" y="{cy - 40}" width="60" height="30" rx="6" fill="#3a3e46"/><circle cx="{F(cx + 60)}" cy="{cy - 15}" r="10" fill="#2a2e36"/>')
    z.guardar(textura=True)
    return _a(n)


def cassini(n="cassini"):
    """La nave Cassini: gran antena blanca arriba, cuerpo dorado y un brazo largo (800×900)."""
    w, h = 800, 900
    z = Lz(n, w, h, **SOL)
    z(f'<path d="M400 320 L400 860" stroke="#4a4e56" stroke-width="10"/>',
      f'<path d="M400 600 L760 520" stroke="#8a8e96" stroke-width="6"/><circle cx="760" cy="520" r="10" fill="#c8ccd4"/>',
      f'<rect x="300" y="420" width="200" height="300" rx="16" fill="{z.lin((300, 0), (500, 0), [(0, "#f6d870"), (0.5, "#c8981e"), (1, "#6a4a08")])}"/>')
    for y in range(440, 720, 30):
        z(f'<path d="M305 {y} Q400 {y + 10} 495 {y}" stroke="#fff0b0" stroke-width="2" fill="none" opacity="0.4"/>')
    z(f'<rect x="330" y="720" width="140" height="80" rx="10" fill="#3a3e46"/><path d="M360 800 L340 860 L460 860 L440 800 Z" fill="#2a2a30"/>',
      f'<path d="M80 330 Q400 470 720 330 Q400 380 80 330 Z" fill="{z.lin((80, 0), (720, 0), [(0, "#ffffff"), (0.6, "#dde2ea"), (1, "#8a92a0")])}"/>',
      f'<ellipse cx="400" cy="330" rx="320" ry="50" fill="{z.rad((340, 320), 320, [(0, "#ffffff"), (0.7, "#e8ecf2"), (1, "#b8c0cc")])}"/>',
      '<path d="M400 330 L400 230" stroke="#c8ccd4" stroke-width="8"/><circle cx="400" cy="226" r="16" fill="#e8ecf2"/>',
      '<path d="M300 420 L500 420" stroke="#fff6c8" stroke-width="5" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def piedras_hielo(n="piedras_hielo"):
    """Guijarros de hielo redondeados, como los de un río (900×320)."""
    z = Lz(n, 900, 320, **TITAN)
    r = random.Random(8)
    sombra_suelo(z, 450, 290, 420, 26, op=0.4)
    for k in range(11):
        x, y = 80 + k * 72 + r.uniform(-20, 20), 230 + r.uniform(-50, 30)
        rx = r.uniform(45, 85)
        ry = rx * r.uniform(0.55, 0.7)
        z(f'<ellipse cx="{F(x)}" cy="{F(y + ry * 0.6)}" rx="{F(rx)}" ry="{F(ry * 0.3)}" fill="#2a1406" opacity="0.4"/>',
          f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(rx)}" ry="{F(ry)}" fill="{z.rad((x - rx * 0.3, y - ry * 0.4), rx * 1.2, [(0, "#fbf4ea"), (0.55, "#d8ccbc"), (1, "#8a7660")])}"/>',
          f'<ellipse cx="{F(x - rx * 0.3)}" cy="{F(y - ry * 0.4)}" rx="{F(rx * 0.3)}" ry="{F(ry * 0.18)}" fill="#ffffff" opacity="0.8"/>')
    z.guardar(textura=True)
    return _a(n)


def mar_kraken(n="mar_kraken"):
    """El mayor mar de Titán visto desde arriba: mancha oscura de bordes recortados con bahías e islas (900×900)."""
    z = Lz(n, 900, 900, **TITAN)
    r = random.Random(31)
    d = _blob(450, 450, 380, 400, r, 22, 0.22)
    z(f'<path d="{d}" fill="#f4c27a" opacity="0.5" transform="translate(450 450) scale(1.05) translate(-450 -450)" filter="url(#blur8)"/>',
      f'<path d="{d}" fill="{z.rad((400, 380), 420, [(0, "#2a1a14"), (0.7, "#160c08"), (1, "#3a2010")])}"/>')
    for _ in range(5):
        x, y = r.uniform(300, 600), r.uniform(300, 600)
        z(f'<path d="{_blob(x, y, r.uniform(15, 35), r.uniform(10, 25), r, 8, 0.3)}" fill="#c08a50"/>')
    for k in range(3):
        z(f'<path d="M{200 + k * 120} {300 + k * 90} q60 -10 120 0" stroke="#f0b060" stroke-width="3" fill="none" opacity="0.35"/>')
    z.guardar(textura=True)
    return _a(n)


def mar_caspio(n="mar_caspio"):
    """Silueta del mar Caspio de la Tierra (alargado de norte a sur), en azul, para comparar (520×900)."""
    z = Lz(n, 520, 900, **SOL)
    d = ("M260 40 Q360 30 420 90 Q450 150 380 200 Q330 240 300 300 Q280 360 320 420 Q380 470 360 540 Q340 600 380 660 Q420 740 360 820 "
         "Q300 870 240 840 Q190 800 210 730 Q230 660 180 600 Q140 540 170 470 Q200 410 170 350 Q140 280 120 220 Q100 140 160 80 Q200 45 260 40 Z")
    z(f'<path d="{d}" fill="{z.lin((0, 0), (0, 900), [(0, "#5ab4f0"), (1, "#1a5aa8")])}"/>',
      f'<path d="{d}" fill="none" stroke="#e8f6ff" stroke-width="6" opacity="0.8"/>')
    z.guardar(textura=True)
    return _a(n)


def fogon(n="fogon"):
    """Quemador de cocina encendido: corona metálica con llamas azules (el metano en la Tierra es gas) (600×380)."""
    z = Lz(n, 600, 380, **SALA)
    z(f'<ellipse cx="300" cy="300" rx="260" ry="60" fill="#2a2c30"/><ellipse cx="300" cy="290" rx="240" ry="50" fill="{z.lin((0, 240), (0, 340), [(0, "#6a6e76"), (1, "#2a2c30")])}"/>',
      '<ellipse cx="300" cy="270" rx="130" ry="30" fill="#1a1c20"/><ellipse cx="300" cy="262" rx="120" ry="24" fill="#8a8e96"/>')
    for k in range(14):
        a = 2 * math.pi * k / 14
        x, y = 300 + 118 * math.cos(a), 258 + 22 * math.sin(a)
        hgt = 70 + 25 * math.sin(k * 1.7)
        z(f'<path d="M{F(x - 12)} {F(y)} Q{F(x - 10)} {F(y - hgt * 0.6)} {F(x)} {F(y - hgt)} Q{F(x + 10)} {F(y - hgt * 0.6)} {F(x + 12)} {F(y)} Z" fill="{z.lin((0, y - hgt), (0, y), [(0, "#9ad8ff", 0.2), (0.5, "#3a8aff", 0.75), (1, "#1a3aff", 0.95)])}"/>')
    z(f'<ellipse cx="300" cy="240" rx="160" ry="70" fill="{z.rad((300, 240), 160, [(0, "#6ab0ff", 0.3), (1, "#6ab0ff", 0)])}"/>')
    z.guardar(textura=False)
    return _a(n)


def metano_mol(n="metano_mol"):
    """Molécula de metano: un carbono oscuro y cuatro hidrógenos blancos (500×500)."""
    z = Lz(n, 500, 500, **SALA)
    hs = ((250, 80), (100, 330), (400, 330), (250, 400))
    for x, y in hs:
        z(f'<path d="M250 250 L{x} {y}" stroke="#c8ccd4" stroke-width="22" stroke-linecap="round"/>')
    for x, y in hs[:3]:
        z(f'<circle cx="{x}" cy="{y}" r="62" fill="{z.rad((x - 20, y - 22), 70, [(0, "#ffffff"), (0.7, "#dfe4ec"), (1, "#9aa2b0")])}"/>')
    z(f'<circle cx="250" cy="250" r="96" fill="{z.rad((220, 215), 110, [(0, "#6a6e78"), (0.6, "#2e3038"), (1, "#121318")])}"/>',
      '<ellipse cx="220" cy="215" rx="30" ry="18" fill="#ffffff" opacity="0.35"/>')
    x, y = hs[3]
    z(f'<circle cx="{x}" cy="{y}" r="62" fill="{z.rad((x - 20, y - 22), 70, [(0, "#ffffff"), (0.7, "#dfe4ec"), (1, "#9aa2b0")])}"/>')
    z.guardar(textura=True)
    return _a(n)


def flotador(n="flotador"):
    """Flotador de playa rojo y blanco, visto un poco desde arriba (460×280)."""
    z = Lz(n, 460, 280, **SOL)
    d_out = "M30 140 A200 110 0 1 0 430 140 A200 110 0 1 0 30 140 Z"
    z(f'<path d="{d_out}" fill="#f4f0ea"/>')
    cl = z.clip(d_out)
    z(f'<g clip-path="{cl}">')
    for k in range(4):
        a = k * 90 + 20
        z(f'<path d="M230 140 L{F(230 + 300 * math.cos(math.radians(a)))} {F(140 + 300 * math.sin(math.radians(a)))} '
          f'L{F(230 + 300 * math.cos(math.radians(a + 45)))} {F(140 + 300 * math.sin(math.radians(a + 45)))} Z" fill="#e0302a"/>')
    z(f'<path d="{d_out}" fill="{z.lin((0, 30), (0, 250), [(0, "#ffffff", 0.3), (0.5, "#000", 0), (1, "#2a0000", 0.4)])}"/></g>',
      '<ellipse cx="230" cy="135" rx="95" ry="48" fill="#1e0e06"/>',
      '<path d="M90 90 Q200 40 330 70" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.6" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


# =========================================================================== 02 · el caracol y la lapa
def _caracol(z, estira, ant):
    """Caracol de jardín de perfil, avanzando a la derecha (920×600). `estira` alarga el pie; `ant` = ángulo de los cuernos."""
    sombra_suelo(z, 470, 560, 380, 24, op=0.4)
    piel = z.lin((0, 380), (0, 560), [(0, "#b8a890"), (0.5, "#8a7a64"), (1, "#5a4a38")])
    x1 = 840 + estira
    pie = f"M50 545 Q30 500 100 470 L{x1 - 190} 430 Q{x1 - 90} 390 {x1 - 60} 330 Q{x1 - 30} 280 {x1 + 30} 300 Q{x1 + 80} 340 {x1 + 50} 440 Q{x1 + 10} 540 {x1 - 120} 555 L100 560 Q60 558 50 545 Z"
    for sgn, da in ((-1, -6), (1, 6)):   # cuernos (el lejano un poco más oscuro)
        a = math.radians(-60 + ant + da)
        bx, by = x1 + sgn * 10, 310
        ex, ey = bx + 190 * math.cos(a), by + 190 * math.sin(a)
        col = "#7a6a54" if sgn < 0 else "#9a8a72"
        z(f'<path d="M{F(bx)} {F(by)} Q{F(bx + 30)} {F(by - 80)} {F(ex)} {F(ey)}" stroke="{col}" stroke-width="20" fill="none" stroke-linecap="round"/>',
          f'<circle cx="{F(ex)}" cy="{F(ey)}" r="17" fill="#3a2e22"/><circle cx="{F(ex - 4)}" cy="{F(ey - 4)}" r="4" fill="#ffffff" opacity="0.8"/>')
    z(f'<path d="M{x1 + 40} 470 q24 14 50 4" stroke="#7a6a54" stroke-width="12" fill="none" stroke-linecap="round"/>')
    z(f'<path d="{pie}" fill="{piel}"/>')
    cl = z.clip(pie)
    r = random.Random(3)
    z(f'<g clip-path="{cl}">')
    for _ in range(80):
        x, y = r.uniform(80, x1 + 40), r.uniform(330, 550)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(5, 12))}" ry="{F(r.uniform(3, 6))}" fill="#5a4a38" opacity="0.35"/>')
    z(f'<path d="M80 515 L{x1 - 40} 505" stroke="#e8dcc8" stroke-width="5" opacity="0.5"/></g>',
      f'<path d="M100 474 L{x1 - 190} 434 Q{x1 - 90} 394 {x1 - 62} 334" stroke="#e8dcc8" stroke-width="7" fill="none" opacity="0.45"/>')
    # concha en espiral
    cx, cy = 360, 270
    z(f'<circle cx="{cx}" cy="{cy}" r="230" fill="{z.rad((cx - 70, cy - 90), 270, [(0, "#e8b878"), (0.5, "#b07838"), (0.85, "#6a4018"), (1, "#3a200a")])}"/>')
    pts = []
    for k in range(120):
        t = k / 119
        a = t * 3.2 * 2 * math.pi
        rr = 225 * (1 - t) ** 0.9
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    z('<path d="M' + " L".join(f"{F(x)} {F(y)}" for x, y in pts) + '" stroke="#4a2a0c" stroke-width="10" fill="none" opacity="0.75"/>',
      '<path d="M' + " L".join(f"{F(x - 5)} {F(y - 6)}" for x, y in pts[:90]) + '" stroke="#ffe0a8" stroke-width="4" fill="none" opacity="0.5"/>')
    for k in range(16):   # bandas de crecimiento
        a = math.radians(k * 22)
        z(f'<path d="M{F(cx + 60 * math.cos(a))} {F(cy + 60 * math.sin(a))} L{F(cx + 225 * math.cos(a))} {F(cy + 225 * math.sin(a))}" stroke="#5a3410" stroke-width="3" opacity="0.25"/>')
    z(f'<path d="M{cx - 170} {cy - 120} Q{cx - 60} {cy - 230} {cx + 90} {cy - 200}" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.4" stroke-linecap="round"/>')


def caracol(n, estira=0, ant=0):
    z = Lz(n, 1000, 600, **SOL)
    _caracol(z, estira, ant)
    z.guardar(textura=True)
    return _a(n)


def _dientes_fila(z, x, y, ancho, alto, n, color="#c87a28", luz="#ffe0a0"):
    """Una fila de dientes en forma de gancho (como chevrones) centrada en x."""
    s = ""
    for k in range(n):
        dx = x - ancho / 2 + (k + 0.5) * ancho / n
        a = alto * (1 - 0.35 * abs(k - (n - 1) / 2) / max(1, (n - 1) / 2))
        wd = ancho / n * 0.42
        s += (f'<path d="M{F(dx - wd)} {F(y)} Q{F(dx - wd * 0.4)} {F(y - a * 0.7)} {F(dx + wd * 0.3)} {F(y - a)} Q{F(dx + wd * 0.1)} {F(y - a * 0.4)} {F(dx + wd)} {F(y)} Z" fill="{color}"/>'
              f'<path d="M{F(dx - wd * 0.6)} {F(y - 2)} Q{F(dx - wd * 0.3)} {F(y - a * 0.6)} {F(dx + wd * 0.2)} {F(y - a * 0.92)}" stroke="{luz}" stroke-width="{F(max(1.5, wd * 0.2))}" fill="none" opacity="0.7"/>')
    return s


def radula(n="radula", w=1400, h=360, filas=16):
    """La rádula: cinta rosada cubierta de filas y filas de dientes diminutos (de lado a lado, las filas en vertical)."""
    z = Lz(n, w, h, **SALA)
    z(f'<rect x="20" y="40" width="{w - 40}" height="{h - 80}" rx="60" fill="{z.lin((0, 40), (0, h - 40), [(0, "#f0b0a0"), (0.5, "#d88070"), (1, "#8a4a40")])}"/>')
    for k in range(filas):
        x = 80 + k * (w - 160) / (filas - 1)
        z(f'<g transform="translate({F(x)} {h / 2}) rotate(-90)">' + _dientes_fila(z, 0, 0, h - 110, 56, 6) + '</g>')
    z(f'<rect x="20" y="40" width="{w - 40}" height="{h - 80}" rx="60" fill="{z.lin((0, 40), (0, h - 40), [(0, "#ffffff", 0.2), (0.4, "#000", 0), (1, "#200000", 0.3)])}"/>')
    z.guardar(textura=True)
    return _a(n)


def radula_zoom(n="radula_zoom"):
    """La rádula al microscopio: filas de dientes curvos, ámbar y brillantes, sobre la membrana (1000×1000)."""
    z = Lz(n, 1000, 1000, **SALA)
    z(f'<rect width="1000" height="1000" rx="80" fill="{z.rad((500, 500), 700, [(0, "#e89a88"), (0.7, "#b0604e"), (1, "#5a2a22")])}"/>')
    for k in range(7):
        y = 170 + k * 120
        z(_dientes_fila(z, 500, y, 900, 110, 7, "#c8782a", "#ffe8b0"))
        z(f'<path d="M50 {y + 6} L950 {y + 6}" stroke="#7a3a30" stroke-width="5" opacity="0.4"/>')
    z(f'<rect width="1000" height="1000" rx="80" fill="{z.rad((500, 500), 720, [(0.6, "#000", 0), (1, "#000", 0.6)])}"/>')
    z.guardar(textura=True)
    return _a(n)


def hoja(n, raspada=False):
    """Hoja verde de lechuga o de huerto (800×460); `raspada`: con caminos transparentes donde la rádula se comió la superficie."""
    z = Lz(n, 800, 460, **SOL)
    d = "M40 240 Q150 60 420 50 Q680 50 770 230 Q690 410 420 420 Q150 410 40 240 Z"
    z(f'<path d="{d}" fill="{z.lin((0, 50), (0, 420), [(0, "#9ad84a"), (0.5, "#5aa82a"), (1, "#2e6a18")])}"/>')
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">', '<path d="M40 240 Q400 220 770 230" stroke="#d8f0a0" stroke-width="12" fill="none"/>')
    for k in range(-5, 6):
        if k == 0:
            continue
        x = 400 + k * 60
        z(f'<path d="M{x} {232} Q{x + 40} {232 - 90 if k % 2 else 232 + 90} {x + 90} {232 - 170 if k % 2 else 232 + 170}" stroke="#c0e888" stroke-width="5" fill="none" opacity="0.8"/>')
    if raspada:
        r = random.Random(2)
        for k in range(6):
            x0, y0 = 300 + k * 50, 120 + r.uniform(0, 40)
            z(f'<path d="M{x0} {y0} q{r.uniform(-20, 20):.0f} 90 {r.uniform(-30, 30):.0f} 200" stroke="#eaf8c8" stroke-width="34" fill="none" stroke-linecap="round" opacity="0.85"/>',
              f'<path d="M{x0} {y0} q{r.uniform(-20, 20):.0f} 90 {r.uniform(-30, 30):.0f} 200" stroke="#b8d888" stroke-width="3" fill="none" stroke-dasharray="6 8"/>')
    z(f'<path d="{d}" fill="{z.lin((0, 50), (0, 420), [(0, "#ffffff", 0.25), (0.4, "#000", 0), (1, "#000", 0.25)])}"/></g>')
    z.guardar(textura=True)
    return _a(n)


def lima(n="lima"):
    """Lima de metal con mango de madera (1000×200, la punta a la izquierda)."""
    z = Lz(n, 1000, 200, **SOL)
    z(f'<path d="M30 100 L120 70 L700 70 L700 130 L120 130 Z" fill="{z.lin((0, 70), (0, 130), [(0, "#e8ecf2"), (0.5, "#9aa2ae"), (1, "#4a505a")])}"/>')
    for x in range(130, 700, 14):
        z(f'<path d="M{x} 72 L{x + 12} 128" stroke="#3a3e46" stroke-width="2" opacity="0.6"/>')
    z(f'<rect x="700" y="88" width="60" height="24" fill="#6a6e76"/>',
      f'<rect x="750" y="60" width="230" height="80" rx="36" fill="{z.lin((0, 60), (0, 140), [(0, "#d89a58"), (0.5, "#a8682a"), (1, "#5a3410")])}"/>',
      '<path d="M770 76 L960 76" stroke="#ffe0b0" stroke-width="6" opacity="0.5" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def lapa(n="lapa"):
    """Lapa: concha cónica con costillas radiales, pegada a la roca (520×320)."""
    z = Lz(n, 520, 320, **SOL)
    sombra_suelo(z, 260, 290, 240, 20, op=0.5)
    d = "M30 280 Q80 170 220 70 Q260 50 300 70 Q440 170 490 280 Q260 310 30 280 Z"
    z(f'<path d="{d}" fill="{z.lin((60, 0), (470, 0), [(0, "#e8d8b8"), (0.45, "#b89a70"), (1, "#5a4428")])}"/>')
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">')
    for k in range(-9, 10):
        z(f'<path d="M260 64 L{260 + k * 30} 300" stroke="#4a3418" stroke-width="7" opacity="0.4"/>',
          f'<path d="M264 64 L{264 + k * 30} 300" stroke="#fff4dc" stroke-width="3" opacity="0.35"/>')
    for k in range(4):
        y = 120 + k * 45
        z(f'<path d="M0 {y} Q260 {y - 30} 520 {y}" stroke="#6a5030" stroke-width="3" fill="none" opacity="0.35"/>')
    z(f'<path d="{d}" fill="{z.lin((0, 60), (0, 300), [(0, "#ffffff", 0.25), (0.5, "#000", 0), (1, "#000", 0.35)])}"/></g>',
      '<ellipse cx="260" cy="68" rx="30" ry="12" fill="#f4ead4"/>')
    z.guardar(textura=True)
    return _a(n)


def diente_lapa(n="diente_lapa"):
    """Un diente de lapa aumentado: cúspide curva, punta rojiza oscura del mineral de hierro y fibras marcadas (560×820)."""
    z = Lz(n, 560, 820, **SALA)
    d = "M150 800 Q120 560 170 380 Q210 230 320 120 Q400 50 470 60 Q430 130 420 230 Q400 420 410 800 Z"
    z(f'<path d="{d}" fill="{z.lin((150, 800), (470, 60), [(0, "#c8a070"), (0.55, "#9a5a28"), (0.8, "#6a2a10"), (1, "#3a1406")])}"/>')
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">')
    r = random.Random(5)
    for k in range(18):   # fibras a lo largo del diente
        x0 = 160 + k * 15
        z(f'<path d="M{x0} 820 Q{x0 - 20 + k * 3} 520 {x0 + 60 + k * 4} 330 Q{x0 + 120 + k * 3} 180 {x0 + 220} 70" stroke="{r.choice(("#f0c080", "#4a1a08"))}" stroke-width="3" fill="none" opacity="0.4"/>')
    z(f'<path d="{d}" fill="{z.lin((150, 0), (470, 0), [(0, "#ffffff", 0.3), (0.4, "#000", 0), (1, "#000", 0.4)])}"/></g>',
      '<path d="M180 700 Q170 450 250 290 Q320 170 420 90" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.35" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def fibras(n="fibras"):
    """Las fibras del mineral de hierro dentro del diente: varillas finas muy juntas, en un manto de proteína (800×800, círculo)."""
    z = Lz(n, 800, 800, **SALA)
    cl = z.clip("M40 400 A360 360 0 1 0 760 400 A360 360 0 1 0 40 400 Z")
    z(f'<circle cx="400" cy="400" r="370" fill="#e8d8c0"/><g clip-path="{cl}"><rect width="800" height="800" fill="#e8c8a0"/>')
    r = random.Random(9)
    for k in range(70):
        x = r.uniform(-100, 900)
        z(f'<path d="M{F(x)} 820 L{F(x + 260)} -20" stroke="{r.choice(("#7a3410", "#9a4a18", "#5a2008"))}" stroke-width="{F(r.uniform(8, 16))}" opacity="0.9" stroke-linecap="round"/>',
          f'<path d="M{F(x - 3)} 820 L{F(x + 257)} -20" stroke="#ffc890" stroke-width="2" opacity="0.5"/>')
    z(f'<rect width="800" height="800" fill="{z.rad((400, 400), 400, [(0.6, "#000", 0), (1, "#000", 0.55)])}"/></g>',
      '<circle cx="400" cy="400" r="370" fill="none" stroke="#2a2e36" stroke-width="20"/>')
    z.guardar(textura=True)
    return _a(n)


def mineral_hierro(n="mineral_hierro"):
    """Trozo de mineral de hierro: roca pardo rojiza con cristales oscuros y brillos metálicos (560×420)."""
    z = Lz(n, 560, 420, **SALA)
    sombra_suelo(z, 280, 390, 230, 22, op=0.45)
    z('<path d="M60 340 L90 180 L190 90 L330 70 L450 140 L510 280 L440 370 L160 380 Z" fill="#6a2a10"/>',
      '<path d="M90 180 L190 90 L330 70 L300 200 L160 230 Z" fill="#a8542a"/>',
      '<path d="M330 70 L450 140 L510 280 L380 250 L300 200 Z" fill="#4a1a08"/>',
      '<path d="M160 230 L300 200 L380 250 L440 370 L160 380 L60 340 L90 180 Z" fill="#7a3418"/>')
    r = random.Random(4)
    for _ in range(14):
        x, y = r.uniform(130, 440), r.uniform(120, 340)
        z(f'<path d="M{F(x)} {F(y)} l18 -30 l18 30 l-18 12 Z" fill="#2a1008" opacity="0.8"/><path d="M{F(x + 18)} {F(y - 30)} l6 10" stroke="#ffd0a0" stroke-width="3"/>')
    z('<path d="M195 95 L325 75" stroke="#ffd8b0" stroke-width="5" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def telarana(n="telarana"):
    """Telaraña con gotas de rocío, sin araña (800×800)."""
    z = Lz(n, 800, 800, **SOL)
    radios = 14
    for k in range(radios):
        a = 2 * math.pi * k / radios
        z(f'<path d="M400 400 L{F(400 + 390 * math.cos(a))} {F(400 + 390 * math.sin(a))}" stroke="#ffffff" stroke-width="2.5" opacity="0.85"/>')
    for j in range(1, 12):
        rr = j * 32
        pts = [(400 + rr * math.cos(2 * math.pi * k / radios), 400 + rr * math.sin(2 * math.pi * k / radios)) for k in range(radios + 1)]
        d = f"M{F(pts[0][0])} {F(pts[0][1])}"
        for p, q in zip(pts, pts[1:]):
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            d += f" Q{F(400 + (mx - 400) * 0.93)} {F(400 + (my - 400) * 0.93)} {F(q[0])} {F(q[1])}"
        z(f'<path d="{d}" stroke="#ffffff" stroke-width="2" fill="none" opacity="0.75"/>')
    r = random.Random(3)
    for _ in range(30):
        a, rr = r.uniform(0, 2 * math.pi), r.uniform(40, 360)
        x, y = 400 + rr * math.cos(a), 400 + rr * math.sin(a)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(4, 8))}" fill="#e8f6ff"/><circle cx="{F(x - 2)}" cy="{F(y - 2)}" r="2" fill="#ffffff"/>')
    z.guardar(textura=False)
    return _a(n)


def microscopio(n="microscopio"):
    """Microscopio de laboratorio de perfil (520×820, base abajo)."""
    z = Lz(n, 520, 820, **SALA)
    sombra_suelo(z, 260, 790, 210, 20, op=0.4)
    neg = z.lin((0, 0), (520, 0), [(0, "#4a4e58"), (0.5, "#2a2c34"), (1, "#121318")])
    z(f'<path d="M80 780 L440 780 L420 720 L100 720 Z" fill="{neg}"/>',
      f'<path d="M330 720 Q420 520 360 300 L300 300 Q350 520 270 720 Z" fill="{neg}"/>',
      '<rect x="150" y="520" width="260" height="26" rx="6" fill="#3a3e46"/><rect x="200" y="508" width="150" height="14" fill="#c8e0f0" opacity="0.8"/>',
      f'<g transform="rotate(-22 260 260)"><rect x="210" y="80" width="90" height="360" rx="14" fill="{z.lin((210, 0), (300, 0), [(0, "#f0f2f6"), (0.5, "#c8ccd4"), (1, "#7a808a")])}"/>'
      '<rect x="222" y="20" width="66" height="80" rx="10" fill="#2a2c34"/><rect x="235" y="440" width="40" height="70" fill="#5a5e66"/></g>',
      '<circle cx="360" cy="420" r="34" fill="#5a5e66"/><circle cx="360" cy="420" r="16" fill="#9aa0aa"/>',
      '<path d="M200 650 L330 650" stroke="#ffe8a0" stroke-width="10" stroke-linecap="round"/><circle cx="265" cy="650" r="16" fill="#fff6c8"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_jardin(L, sem=1231):
    """Huerto a ras de suelo: hojas grandes desenfocadas, tierra húmeda y luz de mañana. Suelo y≈1450."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#bfe6f4"), (0.35, "#e8f4d8"), (0.6, "#9ac86a"), (1, "#4a7a2a")), h=1460))
    L.add(L.luz(820, 360, 520, 420, "#fff6d8", 0.8))
    for k in range(18):   # follaje lejano desenfocado
        x, y = r.uniform(-80, w + 80), r.uniform(700, 1250)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(90, 200):.0f}" ry="{r.uniform(60, 130):.0f}" fill="{r.choice(("#6aa83a", "#4a8a2a", "#8ac85a"))}" opacity="0.55" filter="url(#blur20)"/>')
    for k in range(9):   # hojas cercanas
        x = r.uniform(-60, w + 60)
        y = r.uniform(1150, 1400)
        a = r.uniform(-50, 50)
        L.add(f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})"><path d="M0 0 Q90 -160 0 -340 Q-90 -160 0 0 Z" fill="{r.choice(("#3a7a22", "#4a9a2a", "#2e6a1a"))}"/>'
              '<path d="M0 0 L0 -330" stroke="#a8e070" stroke-width="5" opacity="0.6"/></g>')
    L.add(L.rect(L.lg((0, "#5a3a22"), (0.3, "#3e2614"), (1, "#1e1208")), y=1450, h=h - 1450))
    for _ in range(80):
        x, y = r.uniform(0, w), r.uniform(1460, h)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(3, 10):.0f}" fill="#7a5a3a" opacity="0.6"/>')
    L.add(f'<path d="M-20 1452 Q300 1440 540 1455 Q800 1470 1100 1450" stroke="#2a1a0a" stroke-width="10" fill="none" opacity="0.5"/>')
    L.add(L.polvo(50, 0, 300, w, 1400, "#fffbe0", 2.4, 0.5, sem))
    L.add(L.oscuridad(540, 960, 900, 1300, "#0a1404", 0.45, 0.0, 0.25))
    return {}


def bg_rocas_marea(L, sem=1232):
    """Rocas de la costa con la marea baja: mar al fondo, roca oscura con algas verdes y charcos. Suelo y≈1420."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#5aa8e0"), (0.35, "#b8e0f6"), (0.42, "#e8f6fc")), h=820))
    L.add(L.rect(L.lg((0, "#3a8ac0"), (0.5, "#1e6a9a"), (1, "#104a70")), y=800, h=520))
    for _ in range(40):
        x, y = r.uniform(-40, w), r.uniform(810, 1300)
        L.add(f'<path d="M{x:.0f} {y:.0f} q30 -6 60 0" stroke="#e8f6ff" stroke-width="3" fill="none" opacity="{r.uniform(0.3, 0.7):.2f}"/>')
    for x, y in ((160, 300), (760, 220)):
        L.add(f'<ellipse cx="{x}" cy="{y}" rx="130" ry="36" fill="#ffffff" opacity="0.85"/><ellipse cx="{x + 40}" cy="{y - 22}" rx="80" ry="30" fill="#ffffff" opacity="0.9"/>')
    roca = "M-20 1240 Q120 1150 260 1200 Q380 1120 520 1180 Q660 1110 820 1190 Q960 1150 1100 1210 L1100 1920 L-20 1920 Z"
    L.add(f'<path d="{roca}" fill="{L.lg((0, "#6a6a62"), (0.3, "#4a4a44"), (1, "#22221e"))}"/>')
    for _ in range(60):   # algas
        x, y = r.uniform(-20, w), r.uniform(1220, 1900)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(30, 90):.0f}" ry="{r.uniform(10, 26):.0f}" fill="{r.choice(("#4a8a2a", "#6aa83a", "#2e6a1a"))}" opacity="0.7"/>')
    for _ in range(5):   # charcos
        x, y = r.uniform(100, 980), r.uniform(1480, 1850)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(80, 150):.0f}" ry="{r.uniform(20, 36):.0f}" fill="#3a7aa8" opacity="0.8"/>'
              f'<ellipse cx="{x - 20:.0f}" cy="{y - 6:.0f}" rx="40" ry="6" fill="#e8f6ff" opacity="0.6"/>')
    L.add(f'<path d="M-20 1236 Q120 1146 260 1196 Q380 1116 520 1176 Q660 1106 820 1186 Q960 1146 1100 1206" stroke="#e8e8e0" stroke-width="5" fill="none" opacity="0.4"/>')
    L.add(L.oscuridad(540, 960, 900, 1300, "#020810", 0.45, 0.0, 0.25))
    return {}


CIENTIFICA = _pj(nombre="cient", fem=True, peinado="coleta", pelo="#2a1a10", top=mat("#f2f4f8", "#ffffff", "#b8c0cc"), prenda="polar",
                 pant=mat("#2a3a5a", "#4a5a7a", "#16203a"), edad=36, piel=PIEL4, iris="#3a5a2a")


# =========================================================================== 03 · el sonido Bloop
def hidrofono(n="hidrofono"):
    """Hidrófono (micrófono submarino): cilindro con rejilla colgado de un cable, con un ancla abajo (300×1000)."""
    z = Lz(n, 300, 1000, **FRIO)
    z('<path d="M150 0 L150 380" stroke="#1a1c20" stroke-width="6"/>',
      f'<rect x="95" y="380" width="110" height="260" rx="40" fill="{z.lin((95, 0), (205, 0), [(0, "#e8b830"), (0.5, "#c08a10"), (1, "#5a3e04")])}"/>')
    for y in range(410, 620, 22):
        z(f'<path d="M100 {y} L200 {y}" stroke="#3a2a04" stroke-width="5" opacity="0.6"/>')
    z('<path d="M108 400 L108 620" stroke="#fff0b0" stroke-width="8" opacity="0.5" stroke-linecap="round"/>',
      '<circle cx="150" cy="370" r="22" fill="#2a2e36"/>',
      '<path d="M150 640 L150 880" stroke="#1a1c20" stroke-width="5"/>',
      f'<path d="M80 880 L220 880 L240 960 L60 960 Z" fill="{z.lin((60, 0), (240, 0), [(0, "#6a6e76"), (1, "#22242a")])}"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_abismo(L, sem=1241):
    """Mar abierto muy hondo: un poco de luz arriba, todo lo demás azul casi negro con partículas."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#1a5a8a"), (0.25, "#0a3058"), (0.6, "#041a34"), (1, "#01060e"))))
    r = random.Random(sem)
    for _ in range(6):
        x = r.uniform(-100, w + 100)
        L.add(f'<path d="M{x - 30:.0f} -20 L{x + 30:.0f} -20 L{x + 160:.0f} 1100 L{x - 60:.0f} 1100 Z" fill="{L.lg((0, "#bfe6ff", 0.22), (1, "#bfe6ff", 0))}"/>')
    L.add(L.polvo(220, 0, 0, w, h, "#9ad0f0", 2.4, 0.45, sem))
    L.add(L.bruma(1500, 700, "#02101e", 0.6))
    L.add(L.oscuridad(540, 900, 900, 1400, "#000208", 0.85, 0.0, 0.2))
    return {}


def bg_antartida(L, sem=1242):
    """Costa de la Antártida: cielo frío, frente de glaciar de hielo azul y mar oscuro con témpanos. Línea del agua y≈1180."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#7aa8d0"), (0.5, "#c8e0f0"), (1, "#eef6fc")), h=1200))
    L.add(L.luz(260, 420, 420, 300, "#ffffff", 0.6))
    L.add('<path d="M-20 900 Q200 860 400 880 Q700 850 1100 870 L1100 1000 L-20 1000 Z" fill="#dfeef8" opacity="0.8"/>')
    # frente del glaciar: pared de hielo con grietas
    frente = "M-20 1190 L-20 760 L120 740 L180 770 L300 730 L420 760 L520 720 L640 750 L760 715 L880 745 L1000 720 L1100 735 L1100 1190 Z"
    L.add(f'<path d="{frente}" fill="{L.lg((0, "#f4faff"), (0.3, "#c8e4f6"), (0.7, "#7ab4dc"), (1, "#3a7ab0"))}"/>')
    for k in range(22):
        x = r.uniform(0, w)
        L.add(f'<path d="M{x:.0f} {r.uniform(740, 800):.0f} L{x + r.uniform(-20, 20):.0f} {r.uniform(950, 1180):.0f}" stroke="#2a6a9a" stroke-width="{r.uniform(2, 6):.1f}" opacity="0.5"/>')
    for k in range(5):
        y = 820 + k * 70
        L.add(f'<path d="M-20 {y} Q540 {y + r.uniform(-20, 20):.0f} 1100 {y}" stroke="#a8d0ec" stroke-width="4" fill="none" opacity="0.5"/>')
    L.add(L.rect(L.lg((0, "#1e4a70"), (0.4, "#0e2e4e"), (1, "#041424")), y=1180, h=h - 1180))
    L.add(f'<rect x="0" y="1176" width="{w}" height="10" fill="#e8f6ff" opacity="0.7"/>')
    for _ in range(8):   # témpanos
        x, y = r.uniform(0, w), r.uniform(1220, 1700)
        s = r.uniform(0.5, 1.2) * (0.6 + (y - 1180) / 1000)
        L.add(f'<path d="M{x - 80 * s:.0f} {y:.0f} L{x - 50 * s:.0f} {y - 40 * s:.0f} L{x + 40 * s:.0f} {y - 46 * s:.0f} L{x + 80 * s:.0f} {y:.0f} Z" fill="#eaf6fe"/>'
              f'<path d="M{x - 80 * s:.0f} {y:.0f} L{x + 80 * s:.0f} {y:.0f} L{x + 50 * s:.0f} {y + 30 * s:.0f} L{x - 50 * s:.0f} {y + 30 * s:.0f} Z" fill="#6aa8d0" opacity="0.6"/>')
    for _ in range(40):
        x, y = r.uniform(-40, w), r.uniform(1200, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} q30 -6 60 0" stroke="#9ad0f0" stroke-width="2.5" fill="none" opacity="{r.uniform(0.2, 0.5):.2f}"/>')
    L.add(L.oscuridad(540, 960, 900, 1300, "#020812", 0.45, 0.0, 0.25))
    return {}


def _iceberg_d():
    return "M60 300 L140 150 L230 120 L300 40 L420 90 L520 70 L600 180 L640 320 L600 640 L460 760 L240 740 L100 620 L40 440 Z"


ICE_CORTE = "M330 0 L350 120 L300 230 L360 360 L310 480 L370 620 L330 800"


def iceberg(n, parte=None):
    """Iceberg grande (700×800, la línea del agua a y≈300): entero o `parte` = 'izq' / 'der', partido por una grieta en zigzag."""
    w, h = 700, 800
    z = Lz(n, w, h, **FRIO)
    d = _iceberg_d()
    if parte:
        if parte == "izq":
            mask = ICE_CORTE + " L0 800 L0 0 Z"
        else:
            mask = ICE_CORTE + f" L{w} 800 L{w} 0 Z"
        z(f'<g clip-path="{z.clip(mask)}">')
    z(f'<path d="{d}" fill="{z.lin((0, 40), (0, 760), [(0, "#ffffff"), (0.3, "#d8eefa"), (0.4, "#8ac4e8", 0.9), (1, "#2a6a9a", 0.8)])}"/>')
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">',
      '<path d="M140 150 L230 120 L300 40 L330 300 L60 300 Z" fill="#ffffff" opacity="0.6"/>',
      '<path d="M420 90 L520 70 L600 180 L640 320 L430 300 Z" fill="#9ac8e8" opacity="0.6"/>',
      f'<rect x="0" y="300" width="{w}" height="500" fill="#0e3a60" opacity="0.35"/>',
      '<path d="M0 300 L700 300" stroke="#e8f6ff" stroke-width="6" opacity="0.8"/>', '</g>')
    if parte:
        z('</g>', f'<g clip-path="{cl}"><path d="{ICE_CORTE}" stroke="#2a5a8a" stroke-width="10" fill="none" opacity="0.8"/></g>')
    else:
        z('<path d="M330 40 L350 120 L300 230 L360 360" stroke="#5a9ac8" stroke-width="5" fill="none" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def calamar(n="calamar"):
    """Calamar gigante de las profundidades, cabeza arriba y brazos abajo (dibujo propio, 640×1300)."""
    w, h = 640, 1300
    z = Lz(n, w, h, **FRIO)
    r = random.Random(7)
    piel = z.lin((150, 0), (490, 0), [(0, "#e86a4a"), (0.5, "#b0341e"), (1, "#5a140a")])
    for k in range(8):   # brazos
        x0 = 230 + k * 26
        xe = 60 + k * 74 + r.uniform(-30, 30)
        z(f'<path d="M{x0} 560 Q{x0 + r.uniform(-80, 80):.0f} 850 {xe:.0f} {1050 + r.uniform(-60, 60):.0f}" stroke="#a0301c" stroke-width="{26 - abs(k - 3.5) * 2:.0f}" fill="none" stroke-linecap="round"/>')
    for x0, xe in ((260, 90), (380, 560)):   # los dos tentáculos largos
        z(f'<path d="M{x0} 560 Q{(x0 + xe) / 2:.0f} 1000 {xe} 1240" stroke="#c0402a" stroke-width="12" fill="none" stroke-linecap="round"/>',
          f'<ellipse cx="{xe}" cy="1250" rx="22" ry="40" fill="#c0402a"/>')
    manto = "M320 20 Q420 120 430 300 Q440 470 400 580 L240 580 Q200 470 210 300 Q220 120 320 20 Z"
    z(f'<path d="M210 120 Q100 60 120 160 Q160 200 220 190 Z M430 120 Q540 60 520 160 Q480 200 420 190 Z" fill="#c8482e"/>',
      f'<path d="{manto}" fill="{piel}"/>')
    for _ in range(60):
        z(f'<circle cx="{F(r.uniform(230, 420))}" cy="{F(r.uniform(80, 560))}" r="{F(r.uniform(3, 8))}" fill="#6a1808" opacity="0.4"/>')
    z(f'<ellipse cx="320" cy="560" rx="110" ry="50" fill="#b0341e"/>',
      '<circle cx="270" cy="520" r="34" fill="#f0e0c0"/><circle cx="270" cy="520" r="22" fill="#1a0a06"/><circle cx="262" cy="512" r="7" fill="#ffffff"/>',
      '<path d="M260 80 Q300 220 280 420" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.3" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def sombra_bestia(n="sombra_bestia"):
    """Lo que la gente imaginó: una criatura enorme de las profundidades, a contraluz, con borde de luz azul, manchas
    luminosas y un ojo que brilla (1600×800). Dibujo propio: no es ningún monstruo conocido."""
    w, h = 1600, 800
    z = Lz(n, w, h, **FRIO)
    d = ("M60 420 Q200 250 520 230 Q900 200 1200 300 Q1380 340 1480 260 Q1560 230 1560 320 Q1530 400 1580 500 Q1560 580 1480 530 "
         "Q1380 470 1200 520 Q900 620 560 600 Q260 590 60 420 Z")
    aleta = "M620 236 Q700 90 820 220 Z"
    pecho = "M640 560 Q700 700 820 740 Q800 640 760 570 Z"
    for dd in (aleta, pecho):
        z(f'<path d="{dd}" fill="#163a5c"/>', f'<path d="{dd}" fill="none" stroke="#6ad8ff" stroke-width="5" opacity="0.6"/>')
    z(f'<path d="{d}" fill="{z.lin((0, 200), (0, 620), [(0, "#2a5a86"), (0.5, "#16385a"), (1, "#081a30")])}"/>')
    cl = z.clip(d)
    r = random.Random(11)
    z(f'<g clip-path="{cl}">')
    for _ in range(40):   # piel rugosa
        x, y = r.uniform(100, 1500), r.uniform(240, 600)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(10, 40))}" ry="{F(r.uniform(5, 14))}" fill="#0a2038" opacity="0.5"/>')
    for k in range(9):   # manchas luminosas en el costado
        x = 420 + k * 110
        y = 470 + 20 * math.sin(k)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="14" fill="#7af6ff" opacity="0.85"/><circle cx="{F(x)}" cy="{F(y)}" r="28" fill="#7af6ff" opacity="0.2"/>')
    z(f'<path d="M80 420 Q300 300 600 290 Q950 270 1250 330" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.15"/></g>',
      f'<path d="{d}" fill="none" stroke="#6ad8ff" stroke-width="7" opacity="0.75"/>',
      '<path d="M120 470 Q180 500 260 490" stroke="#04101e" stroke-width="8" fill="none"/>',
      f'<circle cx="300" cy="380" r="56" fill="{z.rad((300, 380), 70, [(0, "#fff6b0"), (0.4, "#ffd23f"), (1, "#ffd23f", 0)])}"/>',
      '<ellipse cx="300" cy="380" rx="8" ry="22" fill="#1a1000"/>')
    z.guardar(textura=False)
    return _a(n)


def volcan_sub(n="volcan_sub"):
    """Volcán submarino: cono de roca oscura con brillo de lava en la boca y burbujas (900×800)."""
    w, h = 900, 800
    z = Lz(n, w, h, **FRIO)
    z(f'<path d="M0 800 L300 300 Q330 260 380 270 L520 270 Q570 260 600 300 L900 800 Z" fill="{z.lin((0, 0), (900, 0), [(0, "#4a4a52"), (0.45, "#2a2a30"), (1, "#0e0e12")])}"/>',
      f'<ellipse cx="450" cy="275" rx="80" ry="20" fill="{z.rad((450, 275), 90, [(0, "#fff0a0"), (0.4, "#ff8a20"), (1, "#a02a00")])}"/>',
      '<path d="M420 280 Q400 420 360 520 M480 280 Q500 400 540 470" stroke="#ff6a1a" stroke-width="8" fill="none" opacity="0.7"/>',
      f'<ellipse cx="450" cy="240" rx="200" ry="120" fill="{z.rad((450, 240), 200, [(0, "#ff8a30", 0.4), (1, "#ff8a30", 0)])}"/>')
    r = random.Random(3)
    for _ in range(26):
        x, y, rr = 450 + r.gauss(0, 40), r.uniform(0, 240), r.uniform(5, 16)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="none" stroke="#bfe6ff" stroke-width="3" opacity="0.7"/>')
    z.guardar(textura=True)
    return _a(n)


def mapa_sur(n="mapa_sur"):
    """Mapa sencillo del sur del Pacífico: punta de Sudamérica, la Antártida abajo y una retícula (1000×1100)."""
    w, h = 1000, 1100
    z = Lz(n, w, h, **SOL)
    z(f'<rect width="{w}" height="{h}" rx="30" fill="{z.lin((0, 0), (0, h), [(0, "#0e3a66"), (1, "#062244")])}"/>')
    for k in range(1, 6):
        z(f'<path d="M0 {k * h / 6:.0f} Q500 {k * h / 6 + 40:.0f} {w} {k * h / 6:.0f}" stroke="#5a9ad0" stroke-width="2" fill="none" opacity="0.35"/>',
          f'<path d="M{k * w / 6:.0f} 0 Q{k * w / 6 + (k - 3) * 30:.0f} 550 {k * w / 6 + (k - 3) * 60:.0f} {h}" stroke="#5a9ad0" stroke-width="2" fill="none" opacity="0.35"/>')
    sud = "M700 0 L1000 0 L1000 160 Q960 280 900 380 Q860 470 840 570 Q820 650 780 660 Q750 610 760 520 Q750 420 720 320 Q690 200 690 100 Z"
    ant = "M-20 980 Q120 900 300 930 Q420 880 560 910 Q700 860 820 900 Q880 870 920 820 Q950 860 940 900 Q980 930 1020 920 L1020 1120 L-20 1120 Z"
    for d, c in ((sud, "#c8a868"), (ant, "#f2f8fc")):
        z(f'<path d="{d}" fill="{c}"/>', f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.5"/>')
    z(f'<rect width="{w}" height="{h}" rx="30" fill="none" stroke="#e8f6ff" stroke-width="10" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


OCEANOGRAFA = _pj(nombre="ocea", fem=True, peinado="coleta", pelo="#1a120c", top=mat("#2a4a7a", "#4a6a9a", "#16284a"), prenda="polar",
                  pant=mat("#2a2e36"), edad=34, piel=PIEL2, iris="#2a1a10")


def _cascos(z, J):
    """Auriculares grandes sobre la cabeza del busto (vista de frente)."""
    C = J["C"]
    u = 300
    cx, cy = C[0], C[1]
    z(f'<path d="M{F(cx - 0.36 * u)} {F(cy + 0.02 * u)} Q{F(cx - 0.38 * u)} {F(cy - 0.62 * u)} {F(cx)} {F(cy - 0.64 * u)} Q{F(cx + 0.38 * u)} {F(cy - 0.62 * u)} {F(cx + 0.36 * u)} {F(cy + 0.02 * u)}" '
      f'stroke="#26282e" stroke-width="{F(0.07 * u)}" fill="none" stroke-linecap="round"/>')
    for s in (-1, 1):
        x = cx + s * 0.37 * u
        z(f'<ellipse cx="{F(x)}" cy="{F(cy + 0.08 * u)}" rx="{F(0.1 * u)}" ry="{F(0.16 * u)}" fill="#1e2026"/>',
          f'<ellipse cx="{F(x - s * 0.02 * u)}" cy="{F(cy + 0.05 * u)}" rx="{F(0.05 * u)}" ry="{F(0.09 * u)}" fill="#e0302a"/>')


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    if not os.path.exists(os.path.join(dirsvg, "ballena_a.svg")):
        A = _carga_1209a()
        ilus.OUT = dirsvg
        A.ballena("ballena_a", 12)
        A.ballena("ballena_b", -12)
    _a("ballena_a"); _a("ballena_b")
    # 01
    titan(); saturno(); nube_metano(); gota_metano(); lluvia(); huygens("huygens_paracaidas", True); huygens("huygens_posada", False)
    cassini(); piedras_hielo(); mar_kraken(); mar_caspio(); fogon(); metano_mol(); flotador()
    # 02
    caracol("caracol_a", 0, 0); caracol("caracol_b", 30, 10)
    radula(); radula_zoom(); hoja("hoja", False); hoja("hoja_raspada", True); lima(); lapa(); diente_lapa(); fibras(); mineral_hierro()
    telarana(); microscopio()
    T25.p_de_pie("cientifica", CIENTIFICA, 1, "concentrada", 0, luz=SALA)
    # 03
    hidrofono(); iceberg("iceberg"); iceberg("iceberg_izq", "izq"); iceberg("iceberg_der", "der"); calamar(); sombra_bestia(); volcan_sub(); mapa_sur()
    _a(busto("oceanografa", OCEANOGRAFA, "sorpresa", ang=-4, luz=FRIO, capas=[(60, _cascos)]))
    fondos = ((bg_titan_lago, {}, "bg_titan_lago"), (bg_titan_aire, {}, "bg_titan_aire"), (bg_jardin, {}, "bg_jardin"),
              (bg_rocas_marea, {}, "bg_rocas_marea"), (bg_abismo, {}, "bg_abismo"), (bg_antartida, {}, "bg_antartida"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9950 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
