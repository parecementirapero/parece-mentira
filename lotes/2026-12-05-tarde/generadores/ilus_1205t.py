"""Ilustraciones del lote 2026-12-05-tarde (Agente 20:00 (Jorge)), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, que trae el del vídeo largo y los lotes 25-11..03-12) y añade solo
las piezas nuevas: 01 el agua más vieja que el Sol · 02 el cuervo que recuerda tu cara · 03 el hormigón romano que se cura solo.
Uso: python3 ilus_1205t.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_personajes as IP  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import (Lz, figura, busto, _pj, mat, F, sombra_suelo, pie_suelo, PIEL2, PIEL3, PIEL4, mix, D, ad, Tx, P as PT)  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T03 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T03)

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
TARDE = dict(luz=(-0.7, -0.6), rim="#ffe2b0")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _encima(src, dst, svg):
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


def _gota_d(cx, top, w, h):
    """Contorno de gota (punta arriba): centro x, punta en `top`, ancho w, alto h."""
    r = w / 2
    yb = top + h - r
    return (f"M{F(cx)} {F(top)} C{F(cx + r * 0.25)} {F(top + h * 0.3)} {F(cx + r)} {F(yb - r * 0.55)} {F(cx + r)} {F(yb)} "
            f"A{F(r)} {F(r)} 0 0 1 {F(cx - r)} {F(yb)} C{F(cx - r)} {F(yb - r * 0.55)} {F(cx - r * 0.25)} {F(top + h * 0.3)} {F(cx)} {F(top)} Z")


# =========================================================================== 01 · el agua más vieja que el Sol
def chorro(n, fase=0.0):
    """Chorro de agua que cae (vertical), translúcido, con brillos; dos fases para alternar."""
    w, h = 260, 1400
    z = Lz(n, w, h, **FRIO)
    r = random.Random(int(fase * 10) + 5)
    izq, der = [], []
    for k in range(29):
        y = k * 50
        a = 30 + 6 * math.sin(k * 0.9 + fase * 3) + y * 0.006
        izq.append((130 - a + 5 * math.sin(k * 1.7 + fase * 5), y))
        der.append((130 + a + 5 * math.sin(k * 1.3 + fase * 4 + 1), y))
    d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in izq) + " L" + " L".join(f"{F(x)} {F(y)}" for x, y in reversed(der)) + " Z"
    z(f'<path d="{d}" fill="{z.lin((60, 0), (200, 0), [(0, "#e8f8ff", 0.9), (0.3, "#7ac8f0", 0.75), (0.65, "#3a90d0", 0.7), (1, "#bfe8ff", 0.9)])}"/>')
    for j in range(4):
        x0 = 105 + j * 14 + r.uniform(-3, 3)
        z(f'<path d="M{F(x0)} 0 Q{F(x0 + r.uniform(-10, 10))} 700 {F(x0 + r.uniform(-8, 8))} 1400" stroke="#ffffff" stroke-width="{3 + (j == 1) * 5}" fill="none" opacity="{0.35 + (j == 1) * 0.4:.2f}"/>')
    for _ in range(26):
        y = r.uniform(300, 1380)
        x = 130 + r.choice((-1, 1)) * r.uniform(45, 110)
        s = r.uniform(5, 13)
        z(f'<path d="{_gota_d(x, y - s * 1.6, s * 1.4, s * 2.2)}" fill="#bfe8ff" opacity="0.85"/>',
          f'<circle cx="{F(x - s * 0.2)}" cy="{F(y)}" r="{F(s * 0.25)}" fill="#ffffff"/>')
    z.guardar(textura=False)
    return _a(n)


def corona(n, fase=0.0):
    """Salpicadura en corona sobre la superficie del agua: gotas que saltan hacia fuera y espuma."""
    w, h = 800, 440
    z = Lz(n, w, h, **FRIO)
    r = random.Random(int(fase * 10) + 9)
    z(f'<ellipse cx="400" cy="380" rx="300" ry="46" fill="{z.rad((400, 380), 300, [(0, "#ffffff", 0.9), (0.6, "#bfe8ff", 0.7), (1, "#7ac8f0", 0)])}"/>')
    for k in range(16):
        a = math.radians(-170 + k * 160 / 15)
        L = r.uniform(150, 290) * (1 + 0.15 * math.sin(fase * 6 + k))
        x1, y1 = 400 + math.cos(a) * L * 1.2, 370 + math.sin(a) * L
        z(f'<path d="M{F(400 + math.cos(a) * 60)} 370 Q{F(400 + math.cos(a) * L * 0.7)} {F(370 + math.sin(a) * L * 0.9)} {F(x1)} {F(y1)}" '
          f'stroke="#cfefff" stroke-width="{F(r.uniform(6, 12))}" fill="none" opacity="0.7" stroke-linecap="round"/>')
        s = r.uniform(9, 18)
        z(f'<circle cx="{F(x1)}" cy="{F(y1)}" r="{F(s)}" fill="{z.rad((x1 - s * 0.3, y1 - s * 0.3), s * 1.3, [(0, "#ffffff"), (0.6, "#8ad0f4"), (1, "#3a90d0")])}"/>',
          f'<circle cx="{F(x1 - s * 0.35)}" cy="{F(y1 - s * 0.35)}" r="{F(s * 0.28)}" fill="#ffffff"/>')
    for _ in range(18):
        x, y, s = r.uniform(120, 680), r.uniform(40, 300), r.uniform(4, 9)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(s)}" fill="#dff4ff" opacity="0.85"/>')
    z.guardar(textura=False)
    return _a(n)


def gota_tipo(n, pesada=False):
    """Gota de agua: la normal azul clara; la pesada, azul marino más gorda y con un núcleo que brilla."""
    w, h = 420, 560
    z = Lz(n, w, h, **FRIO)
    sombra_suelo(z, 210, 540, 130, 14, op=0.3)
    ww = 340 if pesada else 300
    d = _gota_d(210, 30, ww, 505)
    cols = [(0, "#5a6ad8"), (0.5, "#1f2a8a"), (1, "#0a0f3a")] if pesada else [(0, "#d8f4ff"), (0.5, "#5ab8f0"), (1, "#1a6ab0")]
    z(f'<path d="{d}" fill="{z.rad((160, 330), 300, cols)}"/>',
      f'<path d="{d}" fill="none" stroke="{"#8a9aff" if pesada else "#e8faff"}" stroke-width="6" opacity="0.7"/>',
      '<ellipse cx="150" cy="320" rx="34" ry="62" fill="#ffffff" opacity="0.75" transform="rotate(14 150 320)"/>',
      f'<path d="M{"300" if pesada else "285"} 380 Q{"300" if pesada else "285"} 470 230 500" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.35" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def atomo(n, deuterio=False):
    """Átomo de hidrógeno (un protón) o de deuterio (protón + neutrón), con la órbita del electrón."""
    w = h = 640
    z = Lz(n, w, h, **SOL)
    z(f'<ellipse cx="320" cy="320" rx="290" ry="120" fill="none" stroke="#2ff3ff" stroke-width="7" opacity="0.8" transform="rotate(-24 320 320)"/>',
      f'<ellipse cx="320" cy="320" rx="290" ry="120" fill="none" stroke="#2ff3ff" stroke-width="22" opacity="0.15" transform="rotate(-24 320 320)"/>')

    def bola(cx, cy, r, c0, c1, c2):
        return (f'<circle cx="{cx}" cy="{cy + 6}" r="{r}" fill="#000" opacity="0.25"/>'
                f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{z.rad((cx - r * 0.35, cy - r * 0.4), r * 1.4, [(0, c0), (0.5, c1), (1, c2)])}"/>'
                f'<circle cx="{cx - r * 0.35}" cy="{cy - r * 0.4}" r="{r * 0.2}" fill="#ffffff" opacity="0.6"/>')
    if deuterio:
        z(bola(368, 330, 78, "#d8e0f0", "#8a96b0", "#3a4258"), bola(282, 310, 78, "#ffb0a0", "#e0402e", "#7a140a"))
    else:
        z(bola(320, 320, 82, "#ffb0a0", "#e0402e", "#7a140a"))
    ex, ey = 320 + 290 * math.cos(math.radians(-24)) * 0.97, 320 + 290 * math.sin(math.radians(-24)) * 0.97
    z(f'<circle cx="{F(ex)}" cy="{F(ey)}" r="34" fill="#2ff3ff" opacity="0.3"/><circle cx="{F(ex)}" cy="{F(ey)}" r="18" fill="#bffcff"/>')
    z.guardar(textura=False)
    return _a(n)


def balanza(n, inclina=0.0):
    """Balanza de platillos de latón: a la izquierda una gota normal, a la derecha la pesada (inclina > 0: baja la derecha)."""
    w, h = 1000, 920
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 500, 895, 260, 22)
    lat = z.lin((440, 0), (560, 0), [(0, "#8a5a10"), (0.35, "#ffe08a"), (0.6, "#d8a030"), (1, "#6a4008")])
    z(f'<path d="M330 895 L670 895 L620 840 L380 840 Z" fill="{z.lin((0, 840), (0, 895), [(0, "#d8a030"), (1, "#6a4008")])}"/>',
      f'<rect x="478" y="250" width="44" height="600" rx="10" fill="{lat}"/>',
      f'<circle cx="500" cy="250" r="34" fill="{z.rad((488, 238), 40, [(0, "#fff0b0"), (0.6, "#d8a030"), (1, "#6a4008")])}"/>')
    a = math.radians(inclina)
    L = 380
    ends = [(500 - L * math.cos(a), 250 - L * math.sin(a)), (500 + L * math.cos(a), 250 + L * math.sin(a))]
    z(f'<path d="M{F(ends[0][0])} {F(ends[0][1])} L{F(ends[1][0])} {F(ends[1][1])}" stroke="#6a4008" stroke-width="26" stroke-linecap="round"/>',
      f'<path d="M{F(ends[0][0])} {F(ends[0][1] - 5)} L{F(ends[1][0])} {F(ends[1][1] - 5)}" stroke="#ffe08a" stroke-width="9" stroke-linecap="round" opacity="0.8"/>',
      '<path d="M500 250 L500 205 L486 190 L514 190 L500 205" fill="#d8a030" stroke="#6a4008" stroke-width="4"/>')
    for i, (x, y) in enumerate(ends):
        yp = y + 260
        for dx in (-118, 0, 118):
            z(f'<path d="M{F(x)} {F(y)} L{F(x + dx)} {F(yp)}" stroke="#8a6a30" stroke-width="4"/>')
        pesada = i == 1
        gw, gh = (100, 150) if pesada else (88, 132)
        cols = [(0, "#5a6ad8"), (0.5, "#1f2a8a"), (1, "#0a0f3a")] if pesada else [(0, "#d8f4ff"), (0.5, "#5ab8f0"), (1, "#1a6ab0")]
        z(f'<path d="{_gota_d(x, yp - gh + 8, gw, gh)}" fill="{z.rad((x - 20, yp - gh * 0.4), gh, cols)}"/>',
          f'<ellipse cx="{F(x - gw * 0.18)}" cy="{F(yp - gh * 0.35)}" rx="{F(gw * 0.1)}" ry="{F(gh * 0.12)}" fill="#ffffff" opacity="0.7"/>')
        z(f'<path d="M{F(x - 135)} {F(yp)} Q{F(x)} {F(yp + 70)} {F(x + 135)} {F(yp)} Z" fill="{z.lin((0, yp), (0, yp + 50), [(0, "#ffe08a"), (0.5, "#d8a030"), (1, "#6a4008")])}"/>',
          f'<ellipse cx="{F(x)}" cy="{F(yp)}" rx="135" ry="12" fill="#8a5a10"/>')
    z.guardar()
    return _a(n)


def disco(n="disco_proto"):
    """Disco de gas y polvo visto de cara: estrella joven en el centro, anillos y brazos de polvo, grumos que serán planetas."""
    w = h = 1000
    z = Lz(n, w, h, **SOL)
    z(f'<circle cx="500" cy="500" r="490" fill="{z.rad((500, 500), 490, [(0, "#fff6d0"), (0.08, "#ffd070"), (0.3, "#e07a2a", 0.95), (0.6, "#8a3a2a", 0.8), (0.85, "#4a2040", 0.5), (1, "#2a1030", 0)])}"/>')
    for rr, op in ((150, 0.35), (255, 0.45), (370, 0.35)):
        z(f'<circle cx="500" cy="500" r="{rr}" fill="none" stroke="#1a0a14" stroke-width="{18 if rr > 200 else 12}" opacity="{op}"/>')
    r = random.Random(14)
    for k in range(5):
        a0 = k * 72
        pts = []
        for j in range(40):
            t = j / 39
            rr = 80 + t * 400
            a = math.radians(a0 + t * 220)
            pts.append((500 + rr * math.cos(a), 500 + rr * math.sin(a)))
        d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts)
        z(f'<path d="{d}" stroke="#3a1420" stroke-width="{F(20 + k * 3)}" fill="none" opacity="0.35" stroke-linecap="round"/>',
          f'<path d="{d}" stroke="#ffd8a0" stroke-width="5" fill="none" opacity="0.25" stroke-linecap="round" transform="translate(-6 -6)"/>')
    for _ in range(14):
        rr, a = r.uniform(170, 440), r.uniform(0, 6.28)
        x, y, s = 500 + rr * math.cos(a), 500 + rr * math.sin(a), r.uniform(7, 16)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(s * 2.2)}" fill="#ffcf8a" opacity="0.25"/>',
          f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(s)}" fill="{z.rad((x - s * 0.4, y - s * 0.4), s * 1.4, [(0, "#ffe8c0"), (0.6, "#c07040"), (1, "#5a2a1a")])}"/>')
    for _ in range(160):
        rr, a = r.uniform(60, 470), r.uniform(0, 6.28)
        z(f'<circle cx="{F(500 + rr * math.cos(a))}" cy="{F(500 + rr * math.sin(a))}" r="{F(r.uniform(1, 3))}" fill="#fff2d0" opacity="{r.uniform(0.2, 0.7):.2f}"/>')
    z(f'<circle cx="500" cy="500" r="110" fill="{z.rad((500, 500), 110, [(0, "#ffffff"), (0.4, "#fff2b0", 0.9), (1, "#ffb040", 0)])}"/>',
      '<circle cx="500" cy="500" r="46" fill="#ffffff"/>')
    z.guardar(textura=False)
    return _a(n)


def disco_lado(n="disco_lado"):
    """El mismo disco visto de lado (inclinado): banda de polvo oscura que cruza la estrella joven, que asoma por arriba y por abajo."""
    w, h = 1200, 640
    z = Lz(n, w, h, **SOL)
    z(f'<ellipse cx="600" cy="320" rx="580" ry="170" fill="{z.rad((600, 320), 580, [(0, "#fff0c0"), (0.12, "#ffb050"), (0.45, "#c0602a", 0.9), (0.8, "#5a2a3a", 0.6), (1, "#2a1030", 0)])}"/>')
    for k, (ry, op) in enumerate(((150, 0.25), (115, 0.3), (80, 0.35))):
        z(f'<ellipse cx="600" cy="320" rx="{560 - k * 120}" ry="{ry - k * 20}" fill="none" stroke="#1a0a14" stroke-width="10" opacity="{op}"/>')
    z(f'<circle cx="600" cy="300" r="150" fill="{z.rad((600, 300), 150, [(0, "#ffffff"), (0.3, "#fff2b0"), (1, "#ffb040", 0)])}"/>',
      '<circle cx="600" cy="300" r="54" fill="#ffffff"/>',
      f'<path d="M20 330 Q600 400 1180 330 Q600 360 20 330 Z" fill="#1a0a14" opacity="0.75"/>',
      f'<path d="M80 345 Q600 420 1120 345 Q600 395 80 345 Z" fill="#3a1420" opacity="0.8"/>')
    r = random.Random(4)
    for _ in range(9):
        x, y, s = r.uniform(150, 1050), 320 + r.uniform(-60, 70), r.uniform(6, 12)
        if abs(x - 600) > 120:
            z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(s)}" fill="{z.rad((x - s * 0.4, y - s * 0.4), s * 1.4, [(0, "#ffe8c0"), (0.6, "#c07040"), (1, "#5a2a1a")])}"/>')
    z.guardar(textura=False)
    return _a(n)


def grano_hielo(n="grano_hielo"):
    """Grano de polvo de la nube con un manto de hielo: núcleo de roca oscuro y capa azulada translúcida con brillos."""
    w = h = 460
    z = Lz(n, w, h, **FRIO)
    r = random.Random(21)
    pts = [(230 + (175 + r.uniform(-18, 18)) * math.cos(a), 230 + (165 + r.uniform(-18, 18)) * math.sin(a)) for a in [k * 0.5236 for k in range(12)]]
    d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts) + " Z"
    z(f'<circle cx="230" cy="230" r="215" fill="#bfefff" opacity="0.18"/>',
      f'<path d="{d}" fill="{z.rad((180, 170), 240, [(0, "#f4fcff", 0.95), (0.5, "#9ad8f4", 0.8), (1, "#3a7ab0", 0.85)])}" stroke="#e8faff" stroke-width="6" stroke-linejoin="round"/>')
    core = [(230 + (95 + r.uniform(-15, 15)) * math.cos(a), 235 + (85 + r.uniform(-15, 15)) * math.sin(a)) for a in [k * 0.785 for k in range(8)]]
    dc = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in core) + " Z"
    z(f'<path d="{dc}" fill="{z.rad((200, 200), 140, [(0, "#8a7a6a"), (0.6, "#4a3a30"), (1, "#1a1210")])}" opacity="0.9"/>')
    for _ in range(10):
        x, y, s = r.uniform(90, 370), r.uniform(90, 370), r.uniform(6, 13)
        z(f'<path d="M{F(x)} {F(y - s)} L{F(x + s * 0.5)} {F(y)} L{F(x)} {F(y + s)} L{F(x - s * 0.5)} {F(y)} Z" fill="#ffffff" opacity="0.85"/>')
    z('<path d="M110 150 Q150 90 220 76" stroke="#ffffff" stroke-width="12" fill="none" opacity="0.7" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def bg_nube_helada(L, sem=1351):
    """Nube helada (molecular) donde se formó el Sol: azules y violetas muy oscuros, pilares de polvo con borde de luz fría,
    estrellas jóvenes y bruma de hielo entre capas."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#03040e"), (0.4, "#0c1240"), (0.75, "#1a1050"), (1, "#05040e"))))
    L.add(L.luz(300, 600, 620, 520, "#3a5ad0", 0.55), L.luz(820, 1250, 560, 700, "#7a3ad0", 0.45), L.luz(540, 900, 300, 260, "#9ad8ff", 0.25))
    for _ in range(220):
        x, y, s = r.uniform(0, w), r.uniform(0, h), r.uniform(0.8, 2.6)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s:.1f}" fill="#ffffff" opacity="{r.uniform(0.3, 0.95):.2f}"/>')
    for k in range(4):   # nubes de polvo lejanas, más claras
        y = 350 + k * 380
        L.add(f'<path d="M-40 {y} Q{w * 0.3:.0f} {y - 120} {w * 0.55:.0f} {y - 20} T{w + 40} {y - 60} L{w + 40} {y + 160} Q{w * 0.5:.0f} {y + 220} -40 {y + 140} Z" '
              f'fill="#6a8ae0" opacity="{0.06 + k * 0.02:.2f}"/>')
    for x0, top, ancho, col in ((-60, 700, 420, "#0a0818"), (720, 980, 460, "#08061a"), (300, 1380, 520, "#05040e")):
        d = (f"M{x0} {h} L{x0 + ancho * 0.1:.0f} {top + 300} Q{x0 + ancho * 0.25:.0f} {top + 80} {x0 + ancho * 0.45:.0f} {top} "
             f"Q{x0 + ancho * 0.6:.0f} {top - 30} {x0 + ancho * 0.7:.0f} {top + 120} Q{x0 + ancho * 0.85:.0f} {top + 340} {x0 + ancho:.0f} {h} Z")
        L.add(f'<path d="{d}" fill="{col}"/>', f'<path d="{d}" fill="none" stroke="#7ad0ff" stroke-width="5" opacity="0.45"/>')
    for x, y in ((250, 520), (800, 760), (560, 1150), (180, 1250)):
        L.add(L.luz(x, y, 70, 70, "#cfefff", 0.8), f'<circle cx="{x}" cy="{y}" r="5" fill="#ffffff"/>')
    L.add(L.bruma(1500, 300, "#4a5ab0", 0.35), L.polvo(80, 0, 200, w, 1700, "#cfefff", 2.2, 0.5, sem + 1))
    return {}


def bg_campus(L, sem=1352, gris=False):
    """Campus universitario: edificio de ladrillo con pórtico blanco, árboles (de otoño o coníferas bajo cielo gris), césped y camino."""
    w, h = L.w, L.h
    r = random.Random(sem)
    if gris:
        L.add(L.rect(L.lg((0, "#7a8a9c"), (0.5, "#aab6c2"), (1, "#c8d0d8"))))
    else:
        L.add(L.rect(L.lg((0, "#5aa0e0"), (0.55, "#bfe0f4"), (1, "#f4e8d0"))))
        L.add(L.luz(220, 300, 400, 300, "#fff2c8", 0.7))
    for k in range(6):  # nubes
        x, y = r.uniform(0, w), r.uniform(150, 520)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(140, 260):.0f}" ry="{r.uniform(30, 60):.0f}" fill="#ffffff" opacity="{0.35 if gris else 0.6}"/>')
    # árboles lejanos (azulados)
    for k in range(14):
        x = k * 85 + r.uniform(-20, 20)
        rr = r.uniform(60, 100)
        col = "#6a7a8a" if gris else "#9aa8b0"
        if gris:
            L.add(f'<path d="M{x:.0f} {720 - rr * 2.4:.0f} L{x + rr * 0.55:.0f} 760 L{x - rr * 0.55:.0f} 760 Z" fill="{col}" opacity="0.8"/>')
        else:
            L.add(f'<circle cx="{x:.0f}" cy="{720 - rr * 0.5:.0f}" r="{rr:.0f}" fill="{col}" opacity="0.7"/>')
    L.add(L.bruma(740, 120, "#dfe8f0", 0.5))
    # edificio
    lad = "#8a3e2a" if gris else "#a84a30"
    L.add(f'<rect x="60" y="660" width="960" height="560" fill="{L.lg((0, mix(lad, "#ffffff", 0.12)), (1, mix(lad, "#000000", 0.3)))}"/>')
    for yy in range(680, 1220, 22):
        L.add(f'<path d="M60 {yy} L1020 {yy}" stroke="#5a2414" stroke-width="2" opacity="0.35"/>')
    L.add('<rect x="50" y="640" width="980" height="34" fill="#e8e0d0"/><rect x="50" y="672" width="980" height="8" fill="#000" opacity="0.2"/>')
    for fila, y in enumerate((730, 900, 1070)):
        for x in list(range(110, 340, 80)) + list(range(760, 990, 80)):
            luz_v = gris and r.random() < 0.5
            L.add(f'<rect x="{x}" y="{y}" width="50" height="110" fill="{"#ffd890" if luz_v else "#2a3a4a"}"/>',
                  f'<rect x="{x - 4}" y="{y - 6}" width="58" height="8" fill="#e8e0d0"/><path d="M{x + 25} {y} L{x + 25} {y + 110} M{x} {y + 55} L{x + 50} {y + 55}" stroke="#e8e0d0" stroke-width="3"/>')
            if not luz_v:
                L.add(f'<path d="M{x + 4} {y + 4} L{x + 22} {y + 4} L{x + 4} {y + 40} Z" fill="#ffffff" opacity="0.18"/>')
    # pórtico
    L.add(f'<path d="M370 640 L540 520 L710 640 Z" fill="{L.lg((0, "#f4eee0"), (1, "#c8bea8"))}"/>', '<path d="M410 628 L540 540 L670 628 Z" fill="#d8ceb8"/>',
          '<rect x="370" y="640" width="340" height="40" fill="#e8e0d0"/>')
    for k in range(5):
        x = 390 + k * 75
        L.add(f'<rect x="{x}" y="680" width="34" height="520" fill="{L.lg((0, "#fffaf0"), (1, "#b8ae98"), x1=0, y1=0, x2=1, y2=0)}"/>')
    L.add('<rect x="470" y="980" width="140" height="240" fill="#3a2a20"/><rect x="480" y="990" width="56" height="230" fill="#5a3a28"/><rect x="544" y="990" width="56" height="230" fill="#4a3020"/>',
          '<rect x="350" y="1200" width="380" height="24" fill="#d8ceb8"/><rect x="330" y="1222" width="420" height="24" fill="#c8bea8"/>')
    # césped y camino
    L.add(f'<rect x="0" y="1240" width="{w}" height="{h - 1240}" fill="{L.lg((0, "#7aa04a" if not gris else "#5a7a4a"), (1, "#2a4a1a" if not gris else "#1e3a1a"))}"/>',
          f'<path d="M470 1246 L610 1246 L860 {h} L220 {h} Z" fill="{L.lg((0, "#d8d0c0"), (1, "#9a9080"))}"/>',
          f'<path d="M470 1246 L220 {h}" stroke="#6a6458" stroke-width="5" opacity="0.5"/><path d="M610 1246 L860 {h}" stroke="#6a6458" stroke-width="5" opacity="0.5"/>')
    for yy in range(1300, h, 90):
        f = (yy - 1246) / (h - 1246)
        L.add(f'<path d="M{540 - 70 - f * 250:.0f} {yy} L{540 + 70 + f * 250:.0f} {yy}" stroke="#8a8274" stroke-width="3" opacity="0.4"/>')
    for _ in range(260):
        x, y = r.uniform(0, w), r.uniform(1260, h)
        if abs(x - 540) > 90 + (y - 1246) / (h - 1246) * 330:
            L.add(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(-4, 4):.0f} {-r.uniform(10, 24):.0f}" stroke="{"#9ac05a" if not gris else "#7a9a5a"}" stroke-width="3" opacity="0.6"/>')
    # árboles cercanos a los lados
    for x, y0, s in ((70, 1300, 1.25), (1010, 1260, 1.1), (230, 1180, 0.8)):
        L.add(f'<rect x="{x - 14 * s:.0f}" y="{y0 - 260 * s:.0f}" width="{28 * s:.0f}" height="{300 * s:.0f}" fill="#3a2a1a"/>')
        if gris:
            for k in range(5):
                yy = y0 - 250 * s - k * 110 * s
                wd = (230 - k * 38) * s
                L.add(f'<path d="M{x:.0f} {yy - 170 * s:.0f} L{x + wd:.0f} {yy + 40 * s:.0f} L{x - wd:.0f} {yy + 40 * s:.0f} Z" fill="{L.lg((0, "#3a5a3a"), (1, "#14281a"))}"/>')
        else:
            for k in range(7):
                cx, cy, rr = x + r.uniform(-130, 130) * s, y0 - 380 * s + r.uniform(-120, 100) * s, r.uniform(90, 140) * s
                col = r.choice(("#e07a2a", "#c0402a", "#f0b030", "#d86020"))
                L.add(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{rr:.0f}" fill="{col}"/>',
                      f'<circle cx="{cx - rr * 0.3:.0f}" cy="{cy - rr * 0.3:.0f}" r="{rr * 0.55:.0f}" fill="#ffe08a" opacity="0.3"/>')
    if not gris:
        for _ in range(40):
            x, y = r.uniform(0, w), r.uniform(1280, h)
            L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="9" ry="5" fill="{r.choice(("#e07a2a", "#c0402a", "#f0b030"))}" transform="rotate({r.uniform(0, 180):.0f} {x:.0f} {y:.0f})"/>')
    L.add(f'<path d="M0 {h - 200} Q300 {h - 240} 540 {h - 210} T{w} {h - 220} L{w} {h} L0 {h} Z" fill="#14240e" opacity="0.55"/>')
    return {}


def bg_barrio(L, sem=1353):
    """Calle de barrio a media tarde: casas bajas con tejado, cables de la luz (donde se posan los cuervos), farola y acera."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#6aa8e0"), (0.5, "#f4d8b0"), (1, "#f0c090"))))
    L.add(L.luz(900, 700, 520, 380, "#ffd8a0", 0.6))
    for k in range(10):
        x = k * 120 + r.uniform(-30, 30)
        L.add(f'<circle cx="{x:.0f}" cy="{760 + r.uniform(-30, 30):.0f}" r="{r.uniform(70, 120):.0f}" fill="#8a9aa0" opacity="0.5"/>')
    L.add(L.bruma(800, 120, "#f4e0c0", 0.6))
    cols = ["#e8c8a0", "#c8d8e0", "#f0e0c0", "#d8b8a8", "#c8d8b8"]
    x = -40
    k = 0
    while x < w:
        ancho = r.uniform(260, 340)
        top = 860 + r.uniform(-30, 30)
        c = cols[k % len(cols)]
        L.add(f'<rect x="{x:.0f}" y="{top:.0f}" width="{ancho:.0f}" height="{1330 - top:.0f}" fill="{L.lg((0, mix(c, "#ffffff", 0.15)), (1, mix(c, "#000000", 0.25)))}"/>',
              f'<path d="M{x - 20:.0f} {top + 4:.0f} L{x + ancho / 2:.0f} {top - 150:.0f} L{x + ancho + 20:.0f} {top + 4:.0f} Z" fill="{L.lg((0, "#a0483a"), (1, "#5a2418"))}"/>')
        for j in range(2):
            wx = x + 40 + j * (ancho - 140)
            L.add(f'<rect x="{wx:.0f}" y="{top + 80:.0f}" width="70" height="90" fill="#3a4a5a"/><rect x="{wx - 5:.0f}" y="{top + 75:.0f}" width="80" height="8" fill="#ffffff" opacity="0.8"/>',
                  f'<path d="M{wx + 4:.0f} {top + 84:.0f} L{wx + 34:.0f} {top + 84:.0f} L{wx + 4:.0f} {top + 130:.0f} Z" fill="#ffffff" opacity="0.2"/>')
        L.add(f'<rect x="{x + ancho / 2 - 40:.0f}" y="{1170:.0f}" width="80" height="160" fill="#5a3a28"/>')
        x += ancho + 10
        k += 1
    L.add(f'<rect x="0" y="1220" width="{w}" height="120" fill="{L.lg((0, "#5a7a3a"), (1, "#3a5a2a"))}"/>')
    for _ in range(14):
        cx = r.uniform(0, w)
        L.add(f'<circle cx="{cx:.0f}" cy="{1240 + r.uniform(-20, 10):.0f}" r="{r.uniform(40, 70):.0f}" fill="{r.choice(("#4a6a2a", "#5a7a3a", "#3a5a2a"))}"/>')
    # postes y cables (arriba, a la altura de y≈560–640)
    for px in (160, 930):
        L.add(f'<rect x="{px - 12}" y="420" width="24" height="940" fill="{L.lg((0, "#6a4a30"), (1, "#3a2414"), x1=0, y1=0, x2=1, y2=0)}"/>',
              f'<rect x="{px - 80}" y="470" width="160" height="16" fill="#4a3020"/>')
    for dy, k in ((478, 0.0), (520, 0.3), (560, 0.6)):
        L.add(f'<path d="M-20 {dy + 10} Q90 {dy + 30} 160 {dy} Q545 {dy + 90} 930 {dy} Q1010 {dy + 30} {w + 20} {dy + 12}" stroke="#1a1a1a" stroke-width="4" fill="none"/>')
    # acera y calzada
    L.add(f'<rect x="0" y="1330" width="{w}" height="200" fill="{L.lg((0, "#c8c0b0"), (1, "#9a9284"))}"/>',
          f'<rect x="0" y="1520" width="{w}" height="22" fill="#d8d0c0"/>',
          f'<rect x="0" y="1542" width="{w}" height="{h - 1542}" fill="{L.lg((0, "#4a4a50"), (1, "#242428"))}"/>')
    for xx in range(0, w, 160):
        L.add(f'<path d="M{xx} 1330 L{xx - 30} 1520" stroke="#8a8274" stroke-width="3" opacity="0.5"/>')
    L.add(f'<path d="M0 1740 L{w} 1740" stroke="#e8e0c0" stroke-width="10" stroke-dasharray="90 70" opacity="0.7"/>')
    return {}


BEBEDOR = _pj(nombre="bebedor", peinado="rizado", pelo="#2a1a10", top=mat("#e0a92e", "#f8d070", "#8a6010"), prenda="jersey",
              pant=mat("#3b5274", "#5f7aa0", "#1f2c42"), vaquero=True, calzado="zapato", bota=mat("#e8e4dc", "#ffffff", "#9a968e"),
              edad=26, piel=PIEL3, labio="#8a4a40", fem=False)


def _vaso_mano(z, base, ang, u):
    """Vaso de cristal con agua; base = culo del vaso, ang = dirección hacia la boca del vaso."""
    a = D(ang)
    n = (-a[1], a[0])
    L, r0, r1 = 0.62 * u, 0.15 * u, 0.2 * u
    cu = ad(base, a, L)
    pts = [ad(base, n, r0), ad(cu, n, r1), ad(cu, n, -r1), ad(base, n, -r0)]
    d = "M" + " L".join(PT(q) for q in pts) + " Z"
    agua = [ad(base, n, r0 * 0.9), ad(ad(base, a, L * 0.55), n, (r0 + r1) / 2 * 0.95), ad(ad(base, a, L * 0.55), n, -(r0 + r1) / 2 * 0.95), ad(base, n, -r0 * 0.9)]
    z(f'<path d="M{" L".join(PT(q) for q in agua)} Z" fill="#4aa0e0" opacity="0.75"/>',
      f'<path d="{d}" fill="#dff4ff" opacity="0.35" stroke="#ffffff" stroke-width="{F(0.02 * u)}" stroke-linejoin="round"/>',
      f'<path d="M{PT(ad(ad(base, a, L * 0.1), n, r0 * 0.6))} L{PT(ad(ad(base, a, L * 0.9), n, r1 * 0.6))}" stroke="#fff" stroke-width="{F(0.03 * u)}" opacity="0.7" stroke-linecap="round"/>')


def p_bebe_vaso(n="bebe_vaso"):
    """Chico de perfil (mira a la derecha) bebiendo de un vaso de agua (como `bea_bebe` del vídeo largo)."""
    w, h, u = 700, 1000, 112
    z = IP._cuadro(n, w, h, SALA)
    suelo = 975
    Pv = (300, suelo - pie_suelo(u))
    sombra_suelo(z, 320, suelo - 6, 1.4 * u)
    tr, ang = 186, 30
    N = Tx(Pv, tr, u, 2.38, 0.06)
    up = D(tr + ang)
    perp = (-up[1], up[0])
    k = u * 1.07 / 100
    C = ad(ad(N, up, 0.76 * u * 1.07), perp, 0.15 * u * 1.07)
    rot = math.radians(-(tr + ang - 180))
    boca = (C[0] + (38 * math.cos(rot) - 31 * math.sin(rot)) * k, C[1] + (38 * math.sin(rot) + 31 * math.cos(rot)) * k)
    bang = -128
    base = ad(boca, D(bang), -0.66 * u)
    W = ad(base, D(bang), 0.2 * u)

    def vas(z, J):
        _vaso_mano(z, base, bang, u)
    figura(z, Pv, u, BEBEDOR, "perfil", tronco=tr, cab=dict(ex="beber", ang=ang),
           brazos=[dict(lado="near", obj=ad(W, D(bang + 90), 0.18 * u), flex=-1, ah=bang - 100, mano=dict(t="lado", c=0.7, pal=-1), z=32),
                   dict(lado="far", a1=-4, a2=-2, mano=dict(t="lado", c=0.4, pal=1))],
           piernas=[dict(lado="near", a1=-3, a2=0, pie=dict(ang=0)), dict(lado="far", a1=5, a2=1, pie=dict(ang=0))],
           capas=[(31, vas)])
    z.guardar()
    return _a(n)


# =========================================================================== 02 · el cuervo que recuerda tu cara
NEGRO = dict(b="#14161e", l="#3a4a78", s="#050608")


def _plumas_sheen(z, d, x0, y0, x1, y1):
    """Relleno de pluma negra con reflejo azul violáceo (el brillo del cuervo)."""
    return z.lin((x0, y0), (x1, y1), [(0, "#4a5a90"), (0.25, "#1c2238"), (0.7, "#0c0d14"), (1, "#050608")])


def _cuervo_lado(z, ox, oy, s=1.0, boca=0.0, cab_ang=0.0, patas=True, ala=None, cola_abierta=False):
    """Cuervo de perfil mirando a la derecha. (ox, oy) = centro del cuerpo; s = escala (cuerpo ≈ 300·s de largo).
    ala: None (plegada) | 'arriba' | 'abajo' (en vuelo). boca: 0 cerrada … 1 muy abierta. cab_ang: giro de la cabeza (º)."""
    incl = 0 if ala else -24
    z(f'<g transform="translate({F(ox)} {F(oy)}) scale({s:.4f})">')
    if patas and not ala:   # patas rectas (fuera del giro del cuerpo)
        for px in (-12, 28):
            z(f'<path d="M{px} 40 L{px - 4} 150" stroke="#1e2026" stroke-width="13" stroke-linecap="round"/>',
              f'<path d="M{px - 4} 150 L{px + 34} 160 M{px - 4} 150 L{px + 20} 166 M{px - 4} 150 L{px - 30} 158" stroke="#1e2026" stroke-width="8" stroke-linecap="round"/>')
    z(f'<g transform="rotate({incl})">')
    # ala lejana (en vuelo)
    if ala:
        if ala == "arriba":
            d = "M20 -40 Q-10 -190 -60 -330 L-20 -300 L-30 -340 L10 -300 L10 -345 L40 -290 L55 -330 L70 -270 Q80 -150 60 -40 Z"
        else:
            d = "M20 20 Q0 140 -40 250 L-5 225 L-5 265 L25 220 L35 258 L50 205 L70 235 L72 180 Q80 100 60 20 Z"
        z(f'<path d="{d}" fill="#07080c" transform="translate(-30 0)"/>')
    # cola
    cola = "M-125 -5 L-265 25 L-272 58 L-255 75 L-115 42 Z" if not cola_abierta else "M-120 -5 L-300 -40 L-320 20 L-300 80 L-120 40 Z"
    z(f'<path d="{cola}" fill="{_plumas_sheen(z, cola, -200, -30, -200, 80)}"/>',
      '<path d="M-140 12 L-262 40 M-140 25 L-265 58" stroke="#2a3250" stroke-width="3" opacity="0.6"/>')
    # cuerpo
    cu = "M-150 5 Q-110 -75 20 -80 Q100 -82 135 -40 Q150 5 110 45 Q50 92 -60 75 Q-135 55 -150 5 Z"
    z(f'<path d="{cu}" fill="{_plumas_sheen(z, cu, -40, -90, 0, 90)}"/>',
      f'<path d="M-140 -10 Q-100 -70 20 -76 Q90 -78 125 -44" stroke="#7a8ac8" stroke-width="5" fill="none" opacity="0.55"/>')
    if not ala:   # ala plegada sobre el cuerpo, con plumas
        a = "M95 -45 Q20 -60 -60 -30 Q-130 5 -185 40 L-165 44 L-178 56 L-148 52 L-130 60 Q-40 55 60 25 Q110 0 95 -45 Z"
        z(f'<path d="{a}" fill="{_plumas_sheen(z, a, 0, -60, 0, 60)}"/>')
        for k in range(6):
            x = -40 - k * 28
            z(f'<path d="M{x + 60} {-12 + k * 6} Q{x} {10 + k * 6} {x - 50} {38 + k * 3}" stroke="#3a4670" stroke-width="3" fill="none" opacity="0.7"/>')
        z('<path d="M90 -40 Q20 -52 -60 -26" stroke="#9aaaf0" stroke-width="4" fill="none" opacity="0.4"/>')
    else:
        if ala == "arriba":
            d = "M40 -40 Q10 -200 -50 -360 L-10 -330 L-20 -375 L20 -330 L22 -380 L52 -320 L70 -360 L84 -295 Q95 -160 80 -40 Z"
        else:
            d = "M40 20 Q20 160 -20 290 L15 260 L15 305 L45 255 L58 298 L72 240 L94 270 L94 210 Q100 120 80 20 Z"
        z(f'<path d="{d}" fill="{_plumas_sheen(z, d, 0, -300, 60, 0) if ala == "arriba" else _plumas_sheen(z, d, 0, 0, 60, 280)}"/>',
          f'<path d="{d}" fill="none" stroke="#6a7ab8" stroke-width="4" opacity="0.5"/>')
    # cabeza (gira en el cuello)
    z(f'<g transform="rotate({F(cab_ang)} 105 -40)">')
    z(f'<path d="M80 -40 Q90 -120 150 -128 Q200 -128 210 -85 Q215 -55 190 -30 Q150 0 100 0 Z" fill="{_plumas_sheen(z, "", 120, -130, 150, 0)}"/>',
      '<path d="M95 -95 Q120 -125 160 -127" stroke="#8a9ae0" stroke-width="5" fill="none" opacity="0.55"/>',
      '<path d="M150 -30 L160 -10 L170 -28 L182 -8 L190 -32" fill="#0c0d14"/>')   # plumas del cuello (hackles)
    ab = boca * 32
    z(f'<path d="M190 -100 Q235 -102 290 -78 Q250 -72 196 -70 Z" fill="{z.lin((190, -100), (190, -70), [(0, "#4a4c56"), (0.5, "#24262c"), (1, "#0c0d10")])}" transform="rotate({-boca * 12} 196 -80)"/>',
      f'<path d="M196 -72 Q240 -70 278 -74 Q240 -58 194 -58 Z" fill="#1a1b20" transform="rotate({boca * 18} 196 -64)"/>')
    if boca > 0.1:
        z(f'<path d="M198 -74 Q235 {-74 + ab * 0.1:.0f} 262 -76 L240 {-70 + ab * 0.5:.0f} Q215 {-68 + ab * 0.6:.0f} 198 -66 Z" fill="#8a2a3a" opacity="0.9"/>')
    z('<path d="M188 -98 Q200 -96 215 -90" stroke="#2a2c34" stroke-width="8" stroke-linecap="round" opacity="0.8"/>',   # cerdas del pico
      '<circle cx="165" cy="-92" r="11" fill="#2a1a10"/><circle cx="165" cy="-92" r="8" fill="#050505"/>'
      '<circle cx="162" cy="-95" r="3.2" fill="#ffffff"/><circle cx="165" cy="-92" r="12" fill="none" stroke="#3a3f55" stroke-width="2"/>')
    z("</g></g></g>")


def cuervo(n, boca=0.0, cab_ang=0.0, ala=None, w=None, h=None):
    """Cuervo de perfil (mira a la derecha). Posado: lienzo 640×560, patas en y≈0,96. En vuelo: 760×760, centrado."""
    if ala:
        w, h = w or 760, h or 760
        z = Lz(n, w, h, **FRIO)
        _cuervo_lado(z, 420, 380, 1.0, boca, cab_ang, ala=ala, cola_abierta=True)
    else:
        w, h = w or 640, h or 560
        z = Lz(n, w, h, **FRIO)
        sombra_suelo(z, 330, 535, 140, 14, op=0.35)
        _cuervo_lado(z, 330, 375, 1.0, boca, cab_ang)
    z.guardar()
    return _a(n)


def cuervo_picado(n="cuervo_picado", fase=0):
    """Cuervo de frente en picado hacia la cámara: alas abiertas, pico abierto (grazna), dos ojos. Dos fases de ala."""
    w, h = 1100, 820
    z = Lz(n, w, h, **FRIO)
    up = -40 if fase == 0 else 30
    for sgn in (-1, 1):   # alas con plumas primarias como dedos
        pts = [(550 + sgn * 90, 360), (550 + sgn * 300, 260 + up), (550 + sgn * 500, 200 + up * 1.6)]
        dedos = []
        for k in range(6):
            bx = 550 + sgn * (520 - k * 42)
            by = 210 + up * 1.6 + k * 40
            dedos += [(bx + sgn * 30, by + 10), (bx, by + 40)]
        d = (f"M{F(pts[0][0])} {F(pts[0][1])} Q{F(pts[1][0])} {F(pts[1][1] - 40)} {F(pts[2][0])} {F(pts[2][1])} "
             + " ".join(f"L{F(x)} {F(y)}" for x, y in dedos) + f" Q{F(550 + sgn * 250)} {F(480 + up * 0.3)} {F(550 + sgn * 70)} 470 Z")
        z(f'<path d="{d}" fill="{z.lin((550, 200), (550 + sgn * 500, 500), [(0, "#1c2238"), (0.6, "#0c0d14"), (1, "#050608")])}"/>',
          f'<path d="M{F(pts[0][0])} {F(pts[0][1])} Q{F(pts[1][0])} {F(pts[1][1] - 40)} {F(pts[2][0])} {F(pts[2][1])}" stroke="#8a9ae0" stroke-width="6" fill="none" opacity="0.5"/>')
        for k in range(5):
            bx = 550 + sgn * (520 - k * 42)
            by = 210 + up * 1.6 + k * 40
            z(f'<path d="M{F(bx + sgn * 30)} {F(by + 10)} L{F(550 + sgn * (200 + k * 40))} {F(330 + up * 0.5 + k * 10)}" stroke="#3a4670" stroke-width="3" opacity="0.55"/>')
    z('<path d="M500 560 L470 720 L550 760 L630 720 L600 560 Z" fill="#0a0b12"/>')  # cola detrás
    z(f'<ellipse cx="550" cy="470" rx="120" ry="150" fill="{z.rad((520, 420), 170, [(0, "#2a3254"), (0.6, "#0c0d14"), (1, "#050608")])}"/>')
    z(f'<circle cx="550" cy="330" r="112" fill="{z.rad((520, 290), 140, [(0, "#3a4670"), (0.5, "#12141e"), (1, "#050608")])}"/>',
      '<path d="M462 280 Q520 220 600 232" stroke="#9aaaf0" stroke-width="6" fill="none" opacity="0.5"/>')
    for sx in (-1, 1):
        z(f'<circle cx="{550 + sx * 52}" cy="310" r="17" fill="#2a1a10"/><circle cx="{550 + sx * 52}" cy="310" r="12" fill="#050505"/>',
          f'<circle cx="{545 + sx * 52}" cy="305" r="5" fill="#ffffff"/>')
    z(f'<path d="M505 345 Q550 330 595 345 L560 430 Q550 440 540 430 Z" fill="{z.lin((505, 340), (595, 340), [(0, "#5a5c66"), (0.5, "#2a2c32"), (1, "#121316")])}"/>',
      '<path d="M512 380 Q550 470 588 380 Q570 520 550 530 Q530 520 512 380 Z" fill="#7a1a2a"/>',
      '<path d="M518 390 Q550 455 582 390" stroke="#c04a5a" stroke-width="6" fill="none"/>',
      '<path d="M518 395 Q550 520 582 395 Q570 545 550 552 Q530 545 518 395 Z" fill="#1a1b20" opacity="0.95" transform="translate(0 8)"/>',
      '<path d="M520 350 Q540 342 560 346" stroke="#ffffff" stroke-width="4" opacity="0.4" fill="none"/>')
    z.guardar()
    return _a(n)


def cria_nido(n="cria_nido"):
    """Nido de ramitas con dos crías de cuervo con el pico abierto (gritan)."""
    w, h = 760, 560
    z = Lz(n, w, h, **TARDE)
    r = random.Random(31)
    for (cx, cy, ang) in ((290, 250, -12), (470, 240, 14)):
        z(f'<g transform="rotate({ang} {cx} {cy})">',
          f'<ellipse cx="{cx}" cy="{cy + 60}" rx="95" ry="110" fill="{z.rad((cx - 30, cy + 20), 140, [(0, "#6a6e7a"), (0.6, "#3a3c46"), (1, "#1a1b22")])}"/>')
        for _ in range(26):
            x, y = cx + r.uniform(-80, 80), cy + 60 + r.uniform(-90, 90)
            z(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(-8, 8):.0f} {r.uniform(-14, -6):.0f}" stroke="#8a8e9a" stroke-width="3" opacity="0.5"/>')
        z(f'<circle cx="{cx}" cy="{cy - 30}" r="62" fill="{z.rad((cx - 20, cy - 50), 80, [(0, "#5a5e6a"), (0.6, "#2a2c34"), (1, "#121318")])}"/>',
          f'<path d="M{cx - 40} {cy - 90} l6 -24 l8 22 l6 -26 l8 24 l6 -20 l6 22" stroke="#6a6e7a" stroke-width="4" fill="none"/>',
          f'<path d="M{cx + 36} {cy - 34} L{cx + 105} {cy - 92} L{cx + 102} {cy - 22} Z" fill="#e0405a"/>',
          f'<path d="M{cx + 28} {cy - 44} L{cx + 108} {cy - 98} L{cx + 100} {cy - 80} L{cx + 40} {cy - 30} Z" fill="#f4d04a"/>',
          f'<path d="M{cx + 30} {cy - 20} L{cx + 104} {cy - 24} L{cx + 98} {cy - 10} L{cx + 34} {cy - 8} Z" fill="#f4d04a"/>',
          f'<circle cx="{cx + 8}" cy="{cy - 52}" r="10" fill="#050505"/><circle cx="{cx + 5}" cy="{cy - 55}" r="3" fill="#fff"/></g>')
    for k in range(70):   # nido de ramitas
        a = r.uniform(0, math.pi)
        x0 = 380 + math.cos(a) * r.uniform(200, 330)
        y0 = 400 + r.uniform(-20, 110)
        L = r.uniform(120, 260)
        an = r.uniform(-0.35, 0.35)
        col = r.choice(("#5a3a20", "#7a5a34", "#4a2e18", "#9a7a4a"))
        z(f'<path d="M{x0 - L / 2 * math.cos(an):.0f} {y0 - L / 2 * math.sin(an):.0f} Q{x0:.0f} {y0 + r.uniform(-15, 15):.0f} {x0 + L / 2 * math.cos(an):.0f} {y0 + L / 2 * math.sin(an):.0f}" '
          f'stroke="{col}" stroke-width="{r.uniform(5, 11):.1f}" fill="none" stroke-linecap="round"/>')
    z('<path d="M70 380 Q380 470 690 380" stroke="#c8a070" stroke-width="5" fill="none" opacity="0.5"/>')
    z.guardar()
    return _a(n)


def _mascara(tipo):
    """Máscara de goma en coordenadas de la cabeza (cara de −37,5…37,5 × −50…50). tipo: 'cav' (cavernícola) | 'neutra'."""
    r = random.Random(41 if tipo == "cav" else 42)
    base = "M0 -64 C32 -64 47 -44 47 -14 C47 10 43 30 33 42 C23 54 12 59 0 59 C-12 59 -23 54 -33 42 C-43 30 -47 10 -47 -14 C-47 -44 -32 -64 0 -64 Z"
    s = []
    if tipo == "cav":
        gid = "mcav"
        s.append(f'<defs><radialGradient id="{gid}" cx="-12" cy="-14" r="72" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#d8a878"/>'
                 f'<stop offset="0.6" stop-color="#a87048"/><stop offset="1" stop-color="#5a3420"/></radialGradient></defs>')
        s.append(f'<path d="{base}" fill="url(#{gid})"/>')
        for _ in range(40):   # pelo revuelto
            x = r.uniform(-50, 50)
            y = -60 + abs(x) * 0.5 + r.uniform(-4, 6)
            s.append(f'<path d="M{x:.1f} {y:.1f} q{r.uniform(-14, 14):.1f} {r.uniform(-24, -10):.1f} {r.uniform(-8, 8):.1f} {r.uniform(-34, -16):.1f}" stroke="{r.choice(("#2a1a10", "#3a2414", "#1a0f08"))}" stroke-width="{r.uniform(4, 8):.1f}" fill="none" stroke-linecap="round"/>')
        for sx in (-1, 1):
            for _ in range(7):
                y = r.uniform(-40, 10)
                s.append(f'<path d="M{sx * 46:.1f} {y:.1f} q{sx * r.uniform(6, 14):.1f} {r.uniform(4, 12):.1f} {sx * r.uniform(2, 10):.1f} {r.uniform(16, 26):.1f}" stroke="#2a1a10" stroke-width="5" fill="none" stroke-linecap="round"/>')
        s.append('<path d="M-40 -20 Q0 -34 40 -20 Q42 -8 30 -8 Q0 -18 -30 -8 Q-42 -8 -40 -20 Z" fill="#8a5434"/>')   # arco de la frente
        s.append('<path d="M-38 -22 L-26 -28 L-14 -24 L0 -30 L14 -24 L26 -28 L38 -22 L30 -16 L0 -22 L-30 -16 Z" fill="#1a0f08"/>')  # uniceja
        for sx in (-1, 1):
            s.append(f'<ellipse cx="{sx * 16}" cy="-4" rx="9" ry="6.5" fill="#140a06"/><circle cx="{sx * 16 - 2}" cy="-5" r="2" fill="#ffffff" opacity="0.7"/>')
        s.append('<path d="M-15 8 Q-18 22 -10 24 Q0 28 10 24 Q18 22 15 8 Q8 2 0 2 Q-8 2 -15 8 Z" fill="#9a603c"/><ellipse cx="-7" cy="21" rx="4" ry="3" fill="#2a140a"/><ellipse cx="7" cy="21" rx="4" ry="3" fill="#2a140a"/>')
        s.append('<path d="M-24 32 Q0 46 24 32 Q20 44 0 47 Q-20 44 -24 32 Z" fill="#3a1408"/>')
        for k in range(6):
            s.append(f'<rect x="{-17 + k * 6}" y="{34 + abs(k - 2.5) * 0.8:.1f}" width="5" height="6" rx="1" fill="#f0e0a0"/>')
        s.append('<path d="M-36 0 Q-30 18 -26 26 M36 0 Q30 18 26 26" stroke="#5a3420" stroke-width="2" fill="none" opacity="0.6"/>')
    else:
        gid = "mneu"
        s.append(f'<defs><radialGradient id="{gid}" cx="-12" cy="-16" r="74" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#f6ece0"/>'
                 f'<stop offset="0.6" stop-color="#d8c6ae"/><stop offset="1" stop-color="#9a8a72"/></radialGradient></defs>')
        s.append(f'<path d="{base}" fill="url(#{gid})"/>')
        s.append('<path d="M-46 -18 C-46 -50 -28 -64 0 -64 C28 -64 46 -50 46 -18 C38 -36 20 -44 0 -44 C-20 -44 -38 -36 -46 -18 Z" fill="#7a6a5a"/>')
        for sx in (-1, 1):
            s.append(f'<path d="M{sx * 8} -4 Q{sx * 16} -11 {sx * 25} -4 Q{sx * 16} 2 {sx * 8} -4 Z" fill="#1a140e"/>'
                     f'<path d="M{sx * 7} -14 Q{sx * 16} -18 {sx * 26} -14" stroke="#8a7a66" stroke-width="2.5" fill="none"/>')
        s.append('<path d="M0 0 Q-5 16 -6 20 Q0 23 6 20 Q5 16 0 0" fill="#c4b098"/>')
        s.append('<path d="M-12 33 Q0 35 12 33" stroke="#7a5a4a" stroke-width="3" fill="none" stroke-linecap="round"/>')
        s.append('<ellipse cx="-24" cy="18" rx="7" ry="4" fill="#e8b0a0" opacity="0.35"/><ellipse cx="24" cy="18" rx="7" ry="4" fill="#e8b0a0" opacity="0.35"/>')
    s.append(f'<path d="{base}" fill="none" stroke="#2a1a10" stroke-width="1.2" opacity="0.5"/>')
    s.append('<path d="M-30 -40 Q-36 -20 -34 0" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.25" stroke-linecap="round"/>')
    return "".join(s)


def mascara_pieza(n, tipo):
    """La máscara sola, grande (para primeros planos): 600×700, centrada."""
    w, h = 600, 700
    svg = (f'<g transform="translate(300 360) scale(4.6)">{_mascara(tipo)}</g>')
    ilus.guardar(n, svg, w, h, "")
    return _a(n)


BIOLOGO = _pj(nombre="biol", peinado="corto", pelo="#8a847a", barba="#8a847a", top=mat("#5a6a3a", "#8a9a5a", "#2e3a1a"), prenda="chaqueta",
              pant=mat("#5a5048", "#7a7068", "#2e2822"), calzado="zapato", bota=mat("#4a3020"), edad=52, piel=PIEL4, iris="#4a6a8a")
INVEST = [_pj(nombre="inv1", peinado="calvo", pelo="#3a2a1e", top=mat("#2f6fb0", "#5f9fe0", "#173a60"), prenda="polar", pant=mat("#2e3440"),
              calzado="zapato", bota=mat("#2a2a2e"), edad=30, piel=PIEL2),
          _pj(nombre="inv2", fem=True, peinado="calvo", pelo="#3a2a1e", top=mat("#c0392b", "#e66a58", "#6a1712"), prenda="chaqueta",
              pant=mat("#3b5274", "#5f7aa0", "#1f2c42"), vaquero=True, calzado="zapato", bota=mat("#e8e4dc", "#ffffff", "#9a968e"), edad=26, piel=PIEL4),
          _pj(nombre="inv3", peinado="calvo", pelo="#3a2a1e", top=mat("#4f7a3a", "#7aa85a", "#2a4a1a"), prenda="jersey", pant=mat("#5a5048"),
              calzado="zapato", bota=mat("#3a2a1e"), edad=45, piel=PIEL3),
          _pj(nombre="inv4", fem=True, peinado="calvo", pelo="#3a2a1e", top=mat("#e0a92e", "#f8d070", "#8a6010"), prenda="abrigo",
              pant=mat("#2a2c34"), calzado="zapato", bota=mat("#1e1a16"), edad=60, piel=PIEL2)]


def p_masc(n, pj, mascara="cav", pose=0, reves=False, red=False, prismaticos=False, ex="neutra"):
    """Persona de pie de frente (como los voluntarios del vídeo largo) con una máscara de goma puesta (o sin ella).
    Lienzo 560×960 (680×1040 con red), pies en h−25."""
    w, h, u = (680, 1040, 108) if red else (560, 960, 108)
    z = IP._cuadro(n, w, h, SALA)
    suelo = h - 25
    Pv = (w / 2 - (60 if red else 0), suelo - pie_suelo(u))
    sombra_suelo(z, Pv[0], suelo - 6, 1.3 * u)
    poses = [
        [dict(lado="L", a1=-7, a2=-3, mano=dict(t="lado", c=0.45, pal=1)), dict(lado="R", a1=7, a2=3, mano=dict(t="lado", c=0.45, pal=-1))],
        [dict(lado="L", a1=-20, a2=12, mano=dict(t="lado", c=0.6, pal=1)), dict(lado="R", a1=20, a2=-12, mano=dict(t="lado", c=0.6, pal=-1))],
        [dict(lado="L", a1=-7, a2=-3, mano=dict(t="lado", c=0.45, pal=1)), dict(lado="R", a1=40, a2=120, ah=150, mano=dict(t="lado", c=0.8, pal=-1))],
    ]
    extra = ""
    if mascara:
        extra = _mascara(mascara)
        if reves:
            extra = f'<g transform="rotate(180 0 -3)">{extra}</g>'
    capas = []
    if red:
        def _red(z, J):
            m = J["mano_R"]
            top = (m[0] + 120, m[1] - 330)
            z(f'<path d="M{F(m[0] - 10)} {F(m[1] + 60)} L{F(top[0])} {F(top[1])}" stroke="#8a6a3a" stroke-width="10" stroke-linecap="round"/>',
              f'<ellipse cx="{F(top[0] + 20)}" cy="{F(top[1] - 70)}" rx="90" ry="80" fill="none" stroke="#c8c8c8" stroke-width="7"/>',
              f'<path d="M{F(top[0] - 68)} {F(top[1] - 60)} Q{F(top[0] + 10)} {F(top[1] + 120)} {F(top[0] + 108)} {F(top[1] - 70)}" fill="#ffffff" opacity="0.18" stroke="#dcdcdc" stroke-width="3"/>')
            for k in range(-3, 4):
                z(f'<path d="M{F(top[0] + 20 + k * 24)} {F(top[1] - 140 + abs(k) * 6)} Q{F(top[0] + 20 + k * 14)} {F(top[1] + 20)} {F(top[0] + 25)} {F(top[1] + 40)}" stroke="#dcdcdc" stroke-width="2" fill="none" opacity="0.7"/>')
        capas.append((35, _red))
    if prismaticos:
        def _pris(z, J):
            nx, ny = J["N"]
            y = ny + 0.75 * u
            z(f'<path d="M{F(nx - 30)} {F(ny + 6)} L{F(nx - 34)} {F(y)} M{F(nx + 30)} {F(ny + 6)} L{F(nx + 34)} {F(y)}" stroke="#1a1a1a" stroke-width="3"/>')
            for sx in (-1, 1):
                z(f'<rect x="{F(nx + sx * 22 - 15)}" y="{F(y - 10)}" width="30" height="52" rx="8" fill="{z.lin((0, 0), (30, 0), [(0, "#4a4a50"), (0.5, "#2a2a2e"), (1, "#111")])}"/>',
                  f'<rect x="{F(nx + sx * 22 - 13)}" y="{F(y + 36)}" width="26" height="10" rx="3" fill="#0a0a0a"/>')
            z(f'<rect x="{F(nx - 10)}" y="{F(y)}" width="20" height="18" fill="#333"/>')
        capas.append((30, _pris))
    figura(z, Pv, u, pj, "frente", cab=dict(ex=ex, ang=0, extra_del=extra), brazos=poses[pose],
           piernas=[dict(lado="L", a1=-3, a2=-1, pie=dict(vista="frente")), dict(lado="R", a1=4, a2=1, pie=dict(vista="frente"))], capas=capas)
    z.guardar()
    return _a(n)


def anilla_pata(n="anilla_pata", con_anilla=True):
    """Primer plano de la pata de un cuervo agarrada a una rama, con una anilla de color (o sin ella)."""
    w, h = 640, 820
    z = Lz(n, w, h, **SALA)
    z(f'<path d="M0 640 Q320 610 640 650 L640 720 Q320 690 0 715 Z" fill="{z.lin((0, 610), (0, 720), [(0, "#a07a4a"), (0.5, "#6a4a2a"), (1, "#3a2414")])}"/>',
      '<path d="M0 652 Q320 622 640 662" stroke="#c8a070" stroke-width="5" fill="none" opacity="0.6"/>')
    z(f'<path d="M180 0 Q260 80 330 70 Q420 60 470 0 Z" fill="{z.lin((0, 0), (0, 80), [(0, "#14161e"), (1, "#050608")])}"/>',
      '<path d="M200 10 Q260 60 330 56" stroke="#5a6aa8" stroke-width="5" fill="none" opacity="0.5"/>')
    leg = z.lin((300, 0), (360, 0), [(0, "#4a4c54"), (0.4, "#2a2c32"), (1, "#121316")])
    z(f'<path d="M298 60 L292 600 L348 600 L352 60 Z" fill="{leg}"/>')
    for y in range(90, 590, 26):
        z(f'<path d="M294 {y} Q322 {y + 10} 350 {y}" stroke="#5a5c66" stroke-width="3" fill="none" opacity="0.7"/>')
    for (dx, dy, L) in ((-170, 30, 1), (170, 34, 1), (-60, 60, 0.6)):
        z(f'<path d="M320 600 Q{320 + dx * 0.5} {600 + dy * 0.4} {320 + dx * L} {640 + dy * 0.6}" stroke="{leg}" stroke-width="30" fill="none" stroke-linecap="round"/>',
          f'<path d="M{320 + dx * L} {640 + dy * 0.6} q{8 if dx > 0 else -8} 14 {2 if dx > 0 else -2} 38" stroke="#0a0a0c" stroke-width="12" fill="none" stroke-linecap="round"/>')
    if con_anilla:
        z(f'<rect x="282" y="330" width="78" height="96" rx="10" fill="{z.lin((282, 0), (360, 0), [(0, "#ffb060"), (0.35, "#ff7a1a"), (1, "#8a3a06")])}"/>',
          '<rect x="282" y="364" width="78" height="22" fill="#1f5ad0"/><ellipse cx="321" cy="331" rx="39" ry="8" fill="#ffc890"/>',
          '<path d="M294 340 L294 418" stroke="#ffffff" stroke-width="7" opacity="0.6" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


# =========================================================================== 03 · el hormigón romano que se cura solo
def _grieta_pts(sem=53, w=1000, h=1200):
    r = random.Random(sem)
    pts = [(230, -10)]
    while pts[-1][1] < h + 10:
        x, y = pts[-1]
        pts.append((min(w - 120, max(120, x + r.uniform(-30, 75))), y + r.uniform(40, 80)))
    return pts


def muro_romano(n="muro_romano"):
    """Muro romano: hormigón con paramento de piedras en rombo (opus reticulatum) y verdugadas de ladrillo; luz cálida de tarde."""
    w, h = 1000, 1200
    z = Lz(n, w, h, **TARDE)
    r = random.Random(52)
    z(f'<rect x="0" y="0" width="{w}" height="{h}" fill="#b8a080"/>')
    s = 70
    for i in range(-2, 22):
        for j in range(-2, 30):
            cx = i * s + (j % 2) * s / 2
            cy = j * s / 2
            c = r.choice(("#d8c4a0", "#cbb48e", "#e0ceaa", "#c4aa84", "#d0bc96"))
            d = f"M{cx:.0f} {cy - s / 2 + 4:.0f} L{cx + s / 2 - 4:.0f} {cy:.0f} L{cx:.0f} {cy + s / 2 - 4:.0f} L{cx - s / 2 + 4:.0f} {cy:.0f} Z"
            z(f'<path d="{d}" fill="{c}"/>', f'<path d="M{cx - s / 2 + 6:.0f} {cy:.0f} L{cx:.0f} {cy - s / 2 + 6:.0f} L{cx + s / 2 - 6:.0f} {cy:.0f}" stroke="#fff4dc" stroke-width="3" fill="none" opacity="0.45"/>',
              f'<path d="M{cx + s / 2 - 6:.0f} {cy:.0f} L{cx:.0f} {cy + s / 2 - 6:.0f} L{cx - s / 2 + 6:.0f} {cy:.0f}" stroke="#6a5030" stroke-width="3" fill="none" opacity="0.35"/>')
    for yb in (330, 820):   # verdugadas de ladrillo
        z(f'<rect x="0" y="{yb}" width="{w}" height="96" fill="#8a4a2a"/>')
        for fila in range(3):
            for k in range(-1, 12):
                x = k * 100 + (fila % 2) * 50
                z(f'<rect x="{x + 3}" y="{yb + fila * 32 + 3}" width="94" height="26" fill="{r.choice(("#b0603a", "#a0542e", "#c06a40", "#9a4a2a"))}"/>',
                  f'<rect x="{x + 3}" y="{yb + fila * 32 + 3}" width="94" height="5" fill="#ffffff" opacity="0.15"/>')
    for _ in range(26):   # manchas de humedad y desgaste
        x, y = r.uniform(0, w), r.uniform(0, h)
        z(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(40, 140):.0f}" ry="{r.uniform(30, 120):.0f}" fill="{r.choice(("#5a4a30", "#3a3020", "#7a6a4a"))}" opacity="{r.uniform(0.06, 0.16):.2f}"/>')
    z(f'<rect x="0" y="{h - 160}" width="{w}" height="160" fill="{z.lin((0, h - 160), (0, h), [(0, "#3a5a2a", 0), (1, "#3a5a2a", 0.55)])}"/>')
    z(f'<rect x="0" y="0" width="{w}" height="{h}" fill="{z.lin((0, 0), (w, h), [(0, "#fff0c0", 0.25), (0.5, "#000000", 0), (1, "#1a0e05", 0.45)])}"/>')
    z.guardar()
    return _a(n)


def grieta(n, frac=1.0, blanca=False):
    """Grieta del muro (mismo lienzo que `muro_romano`): `frac` = parte recorrida; blanca = rellena de mineral (cerrada)."""
    w, h = 1000, 1200
    z = Lz(n, w, h, **TARDE)
    pts = _grieta_pts()
    m = max(2, int(len(pts) * frac))
    p = pts[:m]
    d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in p)
    r = random.Random(54)
    ramas = []
    for k in range(3, m - 1, 4):
        x, y = p[k]
        sx = r.choice((-1, 1))
        ramas.append(f"M{F(x)} {F(y)} q{sx * r.uniform(20, 40):.0f} {r.uniform(5, 20):.0f} {sx * r.uniform(50, 90):.0f} {r.uniform(30, 60):.0f}")
    if blanca:
        z(f'<path d="{d}" stroke="#ffffff" stroke-width="44" fill="none" opacity="0.25" stroke-linejoin="round"/>',
          f'<path d="{d}" stroke="#f4f0e4" stroke-width="22" fill="none" stroke-linejoin="round" stroke-linecap="round"/>',
          f'<path d="{d}" stroke="#ffffff" stroke-width="7" fill="none" stroke-linejoin="round" transform="translate(-3 -3)"/>')
        for rr in ramas:
            z(f'<path d="{rr}" stroke="#f4f0e4" stroke-width="10" fill="none" stroke-linecap="round"/>')
        for _ in range(40):
            x, y = r.choice(p)
            x += r.uniform(-10, 10)
            s = r.uniform(4, 9)
            z(f'<path d="M{F(x)} {F(y - s)} L{F(x + s * 0.6)} {F(y)} L{F(x)} {F(y + s)} L{F(x - s * 0.6)} {F(y)} Z" fill="#ffffff"/>')
    else:
        z(f'<path d="{d}" stroke="#fff0c8" stroke-width="26" fill="none" opacity="0.35" stroke-linejoin="round" transform="translate(-4 -3)"/>',
          f'<path d="{d}" stroke="#2a1a0c" stroke-width="20" fill="none" stroke-linejoin="round" stroke-linecap="round"/>',
          f'<path d="{d}" stroke="#0a0604" stroke-width="9" fill="none" stroke-linejoin="round"/>')
        for rr in ramas:
            z(f'<path d="{rr}" stroke="#2a1a0c" stroke-width="7" fill="none" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def panteon(n="panteon"):
    """El Panteón: pórtico de ocho columnas con frontón, tambor y cúpula baja; luz cálida desde la izquierda."""
    w, h = 1100, 860
    z = Lz(n, w, h, **TARDE)
    sombra_suelo(z, 550, 830, 520, 26)
    z(f'<path d="M210 420 Q550 60 890 420 Z" fill="{z.lin((210, 0), (890, 0), [(0, "#d8d8d0"), (0.4, "#a8a8a0"), (1, "#5a5a58")])}"/>',
      f'<path d="M260 400 Q550 110 840 400" stroke="#8a8a84" stroke-width="4" fill="none"/>',
      f'<path d="M330 400 Q550 160 770 400" stroke="#8a8a84" stroke-width="4" fill="none" opacity="0.7"/>',
      '<ellipse cx="550" cy="242" rx="46" ry="12" fill="#3a3a38"/>')
    for k in range(5):
        z(f'<rect x="170" y="{420 + k * 36}" width="760" height="34" fill="{z.lin((170, 0), (930, 0), [(0, "#e0ccaa"), (0.5, "#c0a880"), (1, "#7a6448")])}"/>',
          f'<path d="M170 {420 + k * 36} L930 {420 + k * 36}" stroke="#fff0d0" stroke-width="2" opacity="0.5"/>')
    z(f'<path d="M230 440 L550 300 L870 440 Z" fill="{z.lin((0, 300), (0, 440), [(0, "#f4e4c4"), (1, "#c8b08a")])}"/>',
      '<path d="M280 430 L550 318 L820 430 Z" fill="#d4bc94"/>',
      f'<rect x="215" y="440" width="670" height="60" fill="{z.lin((0, 440), (0, 500), [(0, "#f4e4c4"), (1, "#b49a74")])}"/>',
      '<rect x="215" y="476" width="670" height="6" fill="#8a7050" opacity="0.6"/>')
    for k in range(8):
        x = 240 + k * 88
        z(f'<rect x="{x}" y="500" width="50" height="270" fill="{z.lin((x, 0), (x + 50, 0), [(0, "#fff6e4"), (0.45, "#e4d2b0"), (1, "#8a7454")])}"/>',
          f'<rect x="{x - 8}" y="500" width="66" height="16" fill="#e8d8b8"/><rect x="{x - 8}" y="756" width="66" height="14" fill="#c8b490"/>')
        for f in range(1, 4):
            z(f'<path d="M{x + f * 12} 518 L{x + f * 12} 754" stroke="#a08a68" stroke-width="2" opacity="0.5"/>')
    z(f'<rect x="250" y="516" width="610" height="240" fill="#1a120a" opacity="0.35"/>',
      '<rect x="180" y="770" width="740" height="22" fill="#d8c8a8"/><rect x="160" y="792" width="780" height="22" fill="#b8a888"/><rect x="140" y="814" width="820" height="18" fill="#9a8a6c"/>')
    z.guardar()
    return _a(n)


def acueducto(n="acueducto"):
    """Acueducto romano de dos pisos de arcos, con el canal de agua arriba (el agua asoma azul); piedra cálida."""
    w, h = 1500, 900
    z = Lz(n, w, h, **TARDE)
    piedra = z.lin((0, 0), (0, 900), [(0, "#e4c898"), (0.5, "#c8a070"), (1, "#8a6a44")])
    z(f'<rect x="0" y="40" width="{w}" height="60" fill="#7a5a3a"/>',
      f'<rect x="0" y="52" width="{w}" height="26" fill="{z.lin((0, 52), (0, 78), [(0, "#9ad8ff"), (1, "#2a7ac0")])}"/>',
      f'<path d="M0 54 L{w} 54" stroke="#ffffff" stroke-width="4" opacity="0.7"/>',
      f'<rect x="0" y="96" width="{w}" height="40" fill="{piedra}"/>')
    def arcos(y0, y1, paso, ancho_pila):
        s = []
        for k in range(-1, int(w / paso) + 2):
            x = k * paso
            s.append(f'<rect x="{x}" y="{y0}" width="{ancho_pila}" height="{y1 - y0}" fill="{piedra}"/>')
            s.append(f'<rect x="{x}" y="{y0}" width="{ancho_pila * 0.25:.0f}" height="{y1 - y0}" fill="#fff0d0" opacity="0.25"/>')
            s.append(f'<rect x="{x + ancho_pila * 0.75:.0f}" y="{y0}" width="{ancho_pila * 0.25:.0f}" height="{y1 - y0}" fill="#3a2414" opacity="0.25"/>')
            a = paso - ancho_pila
            s.append(f'<path d="M{x + ancho_pila} {y0} L{x + paso} {y0} L{x + paso} {y0 + a * 0.5:.0f} A{a / 2:.0f} {a / 2:.0f} 0 0 0 {x + ancho_pila} {y0 + a * 0.5:.0f} Z" fill="{piedra}"/>')
            s.append(f'<path d="M{x + paso} {y0 + a * 0.5:.0f} A{a / 2:.0f} {a / 2:.0f} 0 0 0 {x + ancho_pila} {y0 + a * 0.5:.0f}" stroke="#5a3a20" stroke-width="5" fill="none" opacity="0.6"/>')
            for j in range(1, int((y1 - y0) / 40)):
                s.append(f'<path d="M{x} {y0 + j * 40} L{x + ancho_pila} {y0 + j * 40}" stroke="#7a5a3a" stroke-width="2" opacity="0.4"/>')
        return "".join(s)
    z(arcos(136, 440, 150, 46), f'<rect x="0" y="440" width="{w}" height="34" fill="{piedra}"/>', f'<rect x="0" y="470" width="{w}" height="6" fill="#3a2414" opacity="0.3"/>',
      arcos(474, 900, 250, 78))
    z.guardar()
    return _a(n)


def bg_campina_roma(L, sem=1354):
    """Campiña de Roma a media tarde: cielo cálido, colinas lejanas azuladas, pinos piñoneros y cipreses, suelo ocre."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#5a9ad8"), (0.45, "#c8dcec"), (0.7, "#f8dcb0"), (1, "#e8b888"))))
    L.add(L.luz(820, 760, 500, 360, "#fff0c0", 0.8))
    for k in range(5):
        x, y = r.uniform(0, w), r.uniform(200, 560)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(150, 260):.0f}" ry="{r.uniform(26, 46):.0f}" fill="#ffffff" opacity="0.55"/>')
    L.add(f'<path d="M-20 1000 Q200 900 420 960 Q640 880 860 950 Q1000 910 {w + 20} 940 L{w + 20} 1200 L-20 1200 Z" fill="#9aaec8" opacity="0.8"/>')
    L.add(L.bruma(1000, 140, "#f0e0c8", 0.6))
    L.add(f'<path d="M-20 1120 Q250 1040 560 1100 Q820 1050 {w + 20} 1090 L{w + 20} 1400 L-20 1400 Z" fill="{L.lg((0, "#a8a86a"), (1, "#7a7a44"))}"/>')
    for x, y, s in ((120, 1090, 1.0), (330, 1110, 0.7), (980, 1080, 0.9), (760, 1100, 0.6)):   # pinos piñoneros
        L.add(f'<path d="M{x} {y} L{x - 4 * s:.0f} {y - 170 * s:.0f}" stroke="#3a2a1a" stroke-width="{10 * s:.0f}"/>',
              f'<ellipse cx="{x:.0f}" cy="{y - 190 * s:.0f}" rx="{140 * s:.0f}" ry="{50 * s:.0f}" fill="#3a5a2a"/>',
              f'<ellipse cx="{x - 20 * s:.0f}" cy="{y - 205 * s:.0f}" rx="{100 * s:.0f}" ry="{28 * s:.0f}" fill="#5a7a3a" opacity="0.7"/>')
    for x in (520, 560, 600, 880):   # cipreses
        L.add(f'<path d="M{x} 1120 Q{x - 26} 1040 {x} 900 Q{x + 26} 1040 {x} 1120 Z" fill="#2a4a2a"/>')
    L.add(f'<rect x="0" y="1300" width="{w}" height="{h - 1300}" fill="{L.lg((0, "#c8a86a"), (0.4, "#a8864a"), (1, "#5a4424"))}"/>')
    for _ in range(140):
        x, y = r.uniform(0, w), r.uniform(1320, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(-4, 4):.0f} {-r.uniform(8, 22):.0f}" stroke="#d8c080" stroke-width="3" opacity="0.5"/>')
    for _ in range(18):
        x, y = r.uniform(0, w), r.uniform(1400, h)
        rr = r.uniform(10, 30)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr:.0f}" ry="{rr * 0.55:.0f}" fill="#8a7a5a"/><ellipse cx="{x - rr * 0.2:.0f}" cy="{y - rr * 0.2:.0f}" rx="{rr * 0.5:.0f}" ry="{rr * 0.25:.0f}" fill="#e8d8b0" opacity="0.5"/>')
    L.add(f'<path d="M0 {h - 220} Q540 {h - 280} {w} {h - 230} L{w} {h} L0 {h} Z" fill="#3a2a14" opacity="0.5"/>')
    return {}


def bg_laboratorio(L, sem=1355):
    """Laboratorio de materiales: pared clara, ventana, estanterías con frascos, focos; mesa de trabajo delante (y≈1360)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#c8d4dc"), (0.6, "#aab8c4"), (1, "#7a8a98"))))
    for k in range(3):
        L.add(f'<rect x="{150 + k * 300}" y="140" width="180" height="22" rx="8" fill="#ffffff"/>', L.luz(240 + k * 300, 200, 200, 120, "#ffffff", 0.5))
    L.add(f'<rect x="60" y="360" width="380" height="520" fill="{L.lg((0, "#8ac8f0"), (1, "#d8eef8"))}"/>',
          '<rect x="60" y="360" width="380" height="520" fill="none" stroke="#e8eef2" stroke-width="18"/><path d="M250 360 L250 880 M60 620 L440 620" stroke="#e8eef2" stroke-width="10"/>',
          '<path d="M80 860 L160 760 L230 820 L320 700 L420 860 Z" fill="#9aaec0" opacity="0.6"/>', L.luz(250, 620, 300, 400, "#ffffff", 0.35))
    for k, y in enumerate((420, 640, 860)):
        L.add(f'<rect x="560" y="{y}" width="460" height="16" fill="#8a9aa8"/><rect x="560" y="{y + 16}" width="460" height="6" fill="#000" opacity="0.15"/>')
        x = 580
        while x < 990:
            ww = r.uniform(30, 60)
            hh = r.uniform(70, 150)
            c = r.choice(("#4aa0e0", "#5dbf6a", "#e0a92e", "#d8682a", "#9a6ad8", "#e8eef2"))
            L.add(f'<rect x="{x:.0f}" y="{y - hh:.0f}" width="{ww:.0f}" height="{hh:.0f}" rx="6" fill="{c}" opacity="0.85"/>',
                  f'<rect x="{x + 4:.0f}" y="{y - hh + 6:.0f}" width="6" height="{hh - 12:.0f}" fill="#ffffff" opacity="0.4"/>')
            x += ww + r.uniform(8, 22)
    L.add(L.bruma(1200, 160, "#dfe8ee", 0.35))
    L.add(f'<rect x="0" y="1340" width="{w}" height="40" fill="{L.lg((0, "#e8eef2"), (1, "#aab4bc"))}"/>',
          f'<rect x="0" y="1380" width="{w}" height="{h - 1380}" fill="{L.lg((0, "#5a6a78"), (1, "#2a343e"))}"/>',
          f'<path d="M0 1342 L{w} 1342" stroke="#ffffff" stroke-width="4" opacity="0.7"/>')
    for x in (120, 520, 920):
        L.add(f'<rect x="{x}" y="1420" width="260" height="380" rx="8" fill="#4a5a68"/><rect x="{x + 110}" y="1440" width="40" height="10" rx="4" fill="#c8d0d8"/>')
    return {}


def hormigon_corte(n="hormigon_corte", lupa=False):
    """Corte de hormigón romano: masa gris, áridos de toba y piedrecitas blancas de cal (de unos milímetros)."""
    w = h = 900
    z = Lz(n, w, h, **SALA)
    r = random.Random(61)
    forma = "M60 120 Q60 60 120 60 L780 60 Q840 60 840 120 L840 780 Q840 840 780 840 L120 840 Q60 840 60 780 Z"
    if lupa:
        forma = "M450 30 A420 420 0 1 1 449.9 30 Z"
    cl = z.clip(forma)
    z(f'<path d="{forma}" fill="{z.rad((350, 300), 700, [(0, "#c8c4bc"), (0.6, "#9a968e"), (1, "#5a5852")])}"/>', f'<g clip-path="{cl}">')
    for _ in range(320):
        x, y = r.uniform(40, 860), r.uniform(40, 860)
        z(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(1.5, 4):.1f}" fill="{r.choice(("#6a665e", "#d8d4cc", "#4a4842"))}" opacity="0.6"/>')
    for _ in range(26 if not lupa else 10):
        cx, cy, rr = r.uniform(60, 840), r.uniform(60, 840), r.uniform(30, 75) * (1.6 if lupa else 1)
        pts = [(cx + rr * r.uniform(0.6, 1.15) * math.cos(a), cy + rr * 0.8 * r.uniform(0.6, 1.15) * math.sin(a)) for a in [k * 0.785 + r.uniform(-0.3, 0.3) for k in range(8)]]
        d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts) + " Z"
        c = r.choice((("#a87a5a", "#6a4a32"), ("#8a7a6a", "#4a4038"), ("#b89070", "#7a5a40")))
        z(f'<path d="{d}" fill="{z.lin((cx - rr, cy - rr), (cx + rr, cy + rr), [(0, c[0]), (1, c[1])])}" stroke="#3a3430" stroke-width="2" opacity="0.95"/>')
    clastos = [(250, 300, 46), (620, 230, 34), (480, 560, 54), (180, 650, 30), (720, 640, 40), (380, 160, 22), (560, 760, 26)]
    if lupa:
        clastos = [(450, 450, 190)]
    for cx, cy, rr in clastos:
        z(f'<ellipse cx="{cx + 4}" cy="{cy + 6}" rx="{rr * 1.15:.0f}" ry="{rr:.0f}" fill="#2a2824" opacity="0.35"/>',
          f'<ellipse cx="{cx}" cy="{cy}" rx="{rr * 1.15:.0f}" ry="{rr:.0f}" fill="{z.rad((cx - rr * 0.4, cy - rr * 0.4), rr * 1.6, [(0, "#ffffff"), (0.6, "#f0ece0"), (1, "#c8c0ac")])}"/>')
        for _ in range(int(rr / 3)):
            a, d0 = r.uniform(0, 6.28), r.uniform(0, rr * 0.85)
            z(f'<circle cx="{cx + d0 * math.cos(a) * 1.1:.0f}" cy="{cy + d0 * math.sin(a):.0f}" r="{r.uniform(1.5, 3.5) * (rr / 40):.1f}" fill="#b8b0a0" opacity="0.6"/>')
        z(f'<path d="M{cx - rr * 0.7:.0f} {cy - rr * 0.3:.0f} Q{cx - rr * 0.5:.0f} {cy - rr * 0.8:.0f} {cx:.0f} {cy - rr * 0.85:.0f}" stroke="#ffffff" stroke-width="{max(3, rr / 9):.0f}" fill="none" stroke-linecap="round"/>')
    z("</g>")
    z(f'<path d="{forma}" fill="none" stroke="{"#d8dce0" if lupa else "#3a3834"}" stroke-width="{24 if lupa else 6}"/>')
    z.guardar()
    return _a(n)


def seccion(n, fase="a"):
    """Corte de una grieta en el hormigón: a) grieta vacía junto a una piedrecita de cal; b) entra el agua y la cal se disuelve;
    c) un mineral blanco (calcita) tapa la grieta. Mismo lienzo (820×1060) en las tres fases."""
    w, h = 820, 1060
    z = Lz(n, w, h, **SALA)
    r = random.Random(71)
    forma = "M40 80 L780 80 L780 1020 L40 1020 Z"
    cl = z.clip(forma)
    z(f'<path d="{forma}" fill="{z.rad((300, 300), 900, [(0, "#c8c4bc"), (0.6, "#9a968e"), (1, "#5a5852")])}"/>', f'<g clip-path="{cl}">')
    for _ in range(260):
        x, y = r.uniform(40, 780), r.uniform(80, 1020)
        z(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(1.5, 4):.1f}" fill="{r.choice(("#6a665e", "#d8d4cc", "#4a4842"))}" opacity="0.6"/>')
    for (cx, cy, rr) in ((160, 260, 70), (650, 330, 80), (180, 830, 90), (640, 860, 70), (300, 520, 40)):
        pts = [(cx + rr * r.uniform(0.7, 1.1) * math.cos(a), cy + rr * r.uniform(0.7, 1.1) * math.sin(a)) for a in [k * 1.0472 for k in range(6)]]
        z(f'<path d="M{" L".join(f"{F(x)} {F(y)}" for x, y in pts)} Z" fill="{z.lin((cx - rr, cy - rr), (cx + rr, cy + rr), [(0, "#a87a5a"), (1, "#6a4a32")])}" stroke="#3a3430" stroke-width="2"/>')
    grieta = [(410, 60), (390, 180), (440, 300), (400, 420), (450, 540), (420, 660), (455, 760)]
    izq = [(x - (26 - i * 3.2), y) for i, (x, y) in enumerate(grieta)]
    der = [(x + (26 - i * 3.2), y) for i, (x, y) in enumerate(grieta)]
    d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in izq) + " L" + " L".join(f"{F(x)} {F(y)}" for x, y in reversed(der)) + " Z"
    cx, cy, rr = 540, 560, 95 if fase != "c" else 70
    z(f'<ellipse cx="{cx}" cy="{cy}" rx="{rr * 1.1:.0f}" ry="{rr:.0f}" fill="{z.rad((cx - 30, cy - 30), rr * 1.6, [(0, "#ffffff"), (0.6, "#f0ece0"), (1, "#c8c0ac")])}"/>')
    if fase == "a":
        z(f'<path d="{d}" fill="#14120e"/>')
    elif fase == "b":
        z(f'<path d="{d}" fill="{z.lin((0, 60), (0, 760), [(0, "#9ad8ff"), (1, "#1f6ab0")])}"/>',
          f'<ellipse cx="{cx - 40}" cy="{cy}" rx="90" ry="60" fill="#ffffff" opacity="0.55"/>',
          f'<path d="M{cx - 60} {cy - 30} Q{cx - 110} {cy - 120} {cx - 120} {cy - 240}" stroke="#ffffff" stroke-width="22" fill="none" opacity="0.45" stroke-linecap="round"/>')
        for k in range(6):
            z(f'<circle cx="{400 + r.uniform(-10, 10):.0f}" cy="{120 + k * 100}" r="7" fill="#ffffff" opacity="0.7"/>')
    else:
        z(f'<path d="{d}" fill="#f4f0e4"/>')
        for _ in range(70):
            x, y = r.choice(grieta)
            x += r.uniform(-18, 18)
            y += r.uniform(-50, 50)
            s = r.uniform(6, 13)
            z(f'<path d="M{F(x)} {F(y - s)} L{F(x + s * 0.6)} {F(y)} L{F(x)} {F(y + s)} L{F(x - s * 0.6)} {F(y)} Z" fill="{r.choice(("#ffffff", "#e8e4d8", "#d8d4c8"))}"/>')
    z("</g>")
    z(f'<path d="{forma}" fill="none" stroke="#3a3834" stroke-width="6"/>')
    z.guardar()
    return _a(n)


def muestra(n, fase="a"):
    """Probeta cilíndrica de hormigón: a) partida (grieta oscura); b) curada (grieta blanca); c) sin cal viva: sigue partida y gotea."""
    w, h = 520, 760
    z = Lz(n, w, h, **SALA)
    r = random.Random(81)
    sombra_suelo(z, 260, 735, 200, 18)
    cuerpo = "M60 130 L60 680 A200 50 0 0 0 460 680 L460 130 Z"
    z(f'<path d="{cuerpo}" fill="{z.lin((60, 0), (460, 0), [(0, "#e0dcd2"), (0.35, "#c0bcb2"), (1, "#6a6660")])}"/>')
    cl = z.clip(cuerpo)
    z(f'<g clip-path="{cl}">')
    for _ in range(140):
        x, y = r.uniform(60, 460), r.uniform(130, 730)
        z(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(2, 7):.1f}" fill="{r.choice(("#8a7a6a", "#a87a5a", "#5a5650", "#f4f0e8"))}" opacity="0.7"/>')
    g = [(80, 250), (170, 320), (230, 300), (300, 420), (360, 440), (450, 560)]
    d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in g)
    if fase == "b":
        z(f'<path d="{d}" stroke="#ffffff" stroke-width="16" fill="none" stroke-linejoin="round"/>', f'<path d="{d}" stroke="#e8e4d8" stroke-width="6" fill="none" stroke-linejoin="round"/>')
    else:
        z(f'<path d="{d}" stroke="#14120e" stroke-width="16" fill="none" stroke-linejoin="round"/>')
        if fase == "c":
            z(f'<path d="M300 430 L300 690 M380 460 L378 700" stroke="#3a6a9a" stroke-width="10" opacity="0.45" stroke-linecap="round"/>')
    z("</g>")
    z(f'<ellipse cx="260" cy="130" rx="200" ry="50" fill="{z.rad((220, 120), 220, [(0, "#f0ece4"), (1, "#a8a49a")])}"/>')
    for _ in range(30):
        a, d0 = r.uniform(0, 6.28), r.uniform(0, 1)
        z(f'<circle cx="{260 + 180 * d0 * math.cos(a):.0f}" cy="{130 + 42 * d0 * math.sin(a):.0f}" r="{r.uniform(2, 5):.1f}" fill="#8a7a6a" opacity="0.6"/>')
    z('<path d="M80 160 L80 660" stroke="#ffffff" stroke-width="14" opacity="0.35" stroke-linecap="round"/>')
    if fase == "c":
        for x in (300, 378):
            z(f'<path d="{_gota_d(x, 700, 26, 40)}" fill="#4aa0e0"/>')
    z.guardar()
    return _a(n)


def artesa_cal(n="artesa_cal"):
    """Artesa de madera con terrones blancos de cal viva."""
    w, h = 900, 520
    z = Lz(n, w, h, **TARDE)
    r = random.Random(91)
    sombra_suelo(z, 450, 495, 400, 22)
    z(f'<path d="M40 200 L860 200 L800 480 L100 480 Z" fill="{z.lin((0, 200), (0, 480), [(0, "#a07040"), (1, "#4a2e16")])}"/>')
    for k in range(1, 5):
        z(f'<path d="M{40 + k * 12} {200 + k * 56} L{860 - k * 12} {200 + k * 56}" stroke="#3a2210" stroke-width="3" opacity="0.5"/>')
    for _ in range(40):
        x, y, s = r.uniform(110, 790), r.uniform(150, 215), r.uniform(26, 60)
        pts = [(x + s * r.uniform(0.6, 1.0) * math.cos(a), y + s * 0.7 * r.uniform(0.6, 1.0) * math.sin(a)) for a in [k * 1.0472 for k in range(6)]]
        z(f'<path d="M{" L".join(f"{F(a)} {F(b)}" for a, b in pts)} Z" fill="{z.lin((x - s, y - s), (x + s, y + s), [(0, "#ffffff"), (0.6, "#e8e4da"), (1, "#a8a498")])}"/>')
    z('<path d="M40 200 L860 200" stroke="#c89a60" stroke-width="10"/><path d="M60 210 L120 470" stroke="#c89a60" stroke-width="6" opacity="0.5"/>')
    z.guardar()
    return _a(n)


def vapor(n, fase=0):
    """Vapor caliente que sube (dos fases para alternar)."""
    w, h = 600, 760
    z = Lz(n, w, h, **TARDE)
    r = random.Random(95 + fase)
    for k in range(5):
        x = 120 + k * 90 + r.uniform(-20, 20)
        d = f"M{x} 740 C{x - 60 + fase * 40} 600 {x + 70 - fase * 50} 480 {x + r.uniform(-30, 30):.0f} 330 S{x - 50 + fase * 60} 120 {x + r.uniform(-40, 40):.0f} 20"
        z(f'<path d="{d}" stroke="#ffffff" stroke-width="{r.uniform(60, 90):.0f}" fill="none" opacity="0.22" stroke-linecap="round" filter="url(#blur20)"/>',
          f'<path d="{d}" stroke="#ffffff" stroke-width="{r.uniform(18, 30):.0f}" fill="none" opacity="0.3" stroke-linecap="round" filter="url(#blur8)"/>')
    z.guardar(textura=False)
    return _a(n)


def casa_hormigon(n="casa_hormigon"):
    """Casa moderna de hormigón visto: volúmenes que vuelan, grandes ventanales, listones de madera y plantas."""
    w, h = 1100, 820
    z = Lz(n, w, h, **TARDE)
    r = random.Random(97)
    sombra_suelo(z, 550, 790, 520, 26)
    hor = z.lin((0, 0), (1100, 0), [(0, "#d8d4cc"), (0.6, "#aaa69c"), (1, "#6a665e")])
    z(f'<rect x="120" y="420" width="760" height="370" fill="{hor}"/>',
      f'<rect x="300" y="160" width="700" height="260" fill="{hor}"/>',
      '<rect x="300" y="414" width="700" height="14" fill="#000" opacity="0.25"/>')
    for k in range(9):
        z(f'<path d="M{300 + k * 80} 160 L{300 + k * 80} 420 M{120 + k * 90} 420 L{120 + k * 90} 790" stroke="#8a867e" stroke-width="2" opacity="0.4"/>')
    for (x, y, ww, hh) in ((360, 210, 560, 160), (160, 480, 380, 260)):
        z(f'<rect x="{x}" y="{y}" width="{ww}" height="{hh}" fill="{z.lin((x, y), (x + ww, y + hh), [(0, "#9ad0f0"), (0.5, "#3a6a8a"), (1, "#1a2a3a")])}"/>',
          f'<path d="M{x + 20} {y + hh - 10} L{x + ww * 0.4:.0f} {y + 10}" stroke="#ffffff" stroke-width="10" opacity="0.25"/>',
          f'<rect x="{x}" y="{y}" width="{ww}" height="{hh}" fill="none" stroke="#2a2a2a" stroke-width="6"/>')
    for k in range(10):
        z(f'<rect x="{600 + k * 26}" y="470" width="16" height="320" fill="{z.lin((0, 0), (16, 0), [(0, "#c8905a"), (1, "#7a5030")])}"/>')
    for _ in range(14):
        x = r.uniform(60, 1040)
        z(f'<circle cx="{x:.0f}" cy="{790 - r.uniform(10, 50):.0f}" r="{r.uniform(26, 50):.0f}" fill="{r.choice(("#4a7a3a", "#3a6a2a", "#5a8a4a"))}"/>')
    z.guardar()
    return _a(n)


# =========================================================================== generar
def generar(dirsvg):
    T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # 01
    chorro("chorro_a", 0.0); chorro("chorro_b", 0.5); corona("corona_a", 0.0); corona("corona_b", 0.5)
    gota_tipo("gota_normal"); gota_tipo("gota_pesada", True); atomo("atomo_h"); atomo("atomo_d", True)
    balanza("balanza_igual", 0.0); balanza("balanza_inclina", 11.0); disco(); disco_lado(); grano_hielo(); p_bebe_vaso()
    _a(busto("cara_bebedor_sorpresa", BEBEDOR, "sorpresa", ang=-4, luz=SALA))
    # 02
    cuervo("cuervo_posado"); cuervo("cuervo_grazna", boca=1.0, cab_ang=-18); cuervo("cuervo_ladea", cab_ang=38)
    cuervo("cuervo_vuela_a", boca=0.6, ala="arriba"); cuervo("cuervo_vuela_b", boca=0.6, ala="abajo")
    cuervo_picado("cuervo_picado_a", 0); cuervo_picado("cuervo_picado_b", 1); cria_nido()
    mascara_pieza("mascara_cav", "cav"); mascara_pieza("mascara_neutra", "neutra")
    p_masc("biologo", BIOLOGO, None, 0, prismaticos=True)
    p_masc("inv_red", INVEST[0], "cav", 2, red=True)
    for i, pj in enumerate(INVEST):
        p_masc(f"paseo_cav_{i + 1}", pj, "cav", i % 2)
    p_masc("paseo_neutra", INVEST[0], "neutra", 0)
    p_masc("paseo_reves", INVEST[1], "cav", 0, reves=True)
    anilla_pata("anilla_pata"); anilla_pata("pata_sin_anilla", False)
    # 03
    muro_romano(); grieta("grieta_a", 0.35); grieta("grieta_b", 0.68); grieta("grieta_c", 1.0); grieta("grieta_blanca", 1.0, True)
    panteon(); acueducto(); hormigon_corte(); hormigon_corte("clasto_lupa", True)
    seccion("seccion_a", "a"); seccion("seccion_b", "b"); seccion("seccion_c", "c")
    muestra("muestra_a", "a"); muestra("muestra_b", "b"); muestra("muestra_c", "c")
    artesa_cal(); vapor("vapor_a", 0); vapor("vapor_b", 1); casa_hormigon()
    fondos = ((bg_nube_helada, {}, "bg_nube_helada"), (bg_campus, {}, "bg_campus_otono"), (bg_campus, {"gris": True}, "bg_campus_gris"),
              (bg_barrio, {}, "bg_barrio"), (bg_campina_roma, {}, "bg_campina_roma"), (bg_laboratorio, {}, "bg_laboratorio"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9500 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
        _a(nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
