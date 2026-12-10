"""Ilustraciones del lote 2026-12-10-banco-h (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
cuatro piezas de los bancos del 2026-12-09 cargadas por ruta (`bergantin` y `bote` de `ilus_1209l`, `bg_andes_noche` de
`ilus_1209f`, `bg_campo_noche` de `ilus_1209h`) y añade solo las piezas nuevas: 01 la cola de los cometas · 02 el caballito de mar que da a luz ·
03 el relámpago del Catatumbo.
Uso: python3 ilus_1210h.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, suave, PIEL2, mix  # noqa: E402


def _carga(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(RAIZ, "lotes", *ruta))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


T03 = _carga("ilus_1203t", ("2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T25 = T03.T25

SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
NOCHE = dict(luz=(-0.4, -0.9), rim="#c9a8ff")
MARL = dict(luz=(-0.5, -0.9), rim="#d8f4ff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _espejo(src, dst):
    """Copia de una pieza mirando al otro lado (todo el dibujo volteado en horizontal)."""
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i0 = t.find(">", t.find("<svg")) + 1
    i1 = t.rfind("</svg>")
    import re
    w = float(re.search(r'viewBox="0 0 ([\d.]+)', t).group(1))
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i0] + f'<g transform="translate({F(w)} 0) scale(-1 1)">' + t[i0:i1] + "</g>" + t[i1:])
    return _a(dst)


# =========================================================================== 01 · la cola de los cometas
def _coma(z, cx, cy, r):
    z(f'<circle cx="{cx}" cy="{cy}" r="{F(r * 2.2)}" fill="{z.rad((cx, cy), r * 2.2, [(0, "#e8fbff", 0.55), (0.35, "#9fe6ff", 0.25), (1, "#4ab0ff", 0)])}"/>',
      f'<circle cx="{cx}" cy="{cy}" r="{F(r)}" fill="{z.rad((cx, cy), r, [(0, "#ffffff", 1), (0.25, "#f2fdff", 0.95), (0.6, "#bff0ff", 0.5), (1, "#7fd8ff", 0)])}"/>',
      f'<circle cx="{cx}" cy="{cy}" r="{F(r * 0.16)}" fill="#ffffff"/>')


def _cola_ion(z, cx, cy, largo, r):
    """Cola de iones: recta, estrecha y azul, con filamentos."""
    g = z.lin((cx, 0), (cx + largo, 0), [(0, "#bff4ff", 0.95), (0.25, "#4ab8ff", 0.75), (0.7, "#2a6aff", 0.35), (1, "#2a4aff", 0)])
    z(f'<path d="M{cx} {cy - r * 0.35} L{cx + largo} {cy - r * 0.9} L{cx + largo} {cy + r * 0.5} L{cx} {cy + r * 0.35} Z" fill="{g}" filter="url(#blur8)"/>')
    rr = random.Random(3)
    for k in range(9):
        dy = rr.uniform(-0.6, 0.5) * r
        z(f'<path d="M{cx + 20} {cy + dy * 0.2} Q{cx + largo * 0.5} {cy + dy * 0.8} {cx + largo * rr.uniform(0.75, 1.0)} {cy + dy * 1.3}" '
          f'stroke="{z.lin((cx, 0), (cx + largo, 0), [(0, "#e8fbff", 0.8), (1, "#5aa0ff", 0)])}" stroke-width="{F(rr.uniform(2, 5))}" fill="none"/>')


def _cola_polvo(z, cx, cy, largo, r):
    """Cola de polvo: ancha, blanca amarillenta y curvada hacia abajo."""
    g = z.lin((cx, 0), (cx + largo, 0), [(0, "#fffbe8", 0.95), (0.35, "#fff0c0", 0.6), (1, "#ffe0a0", 0)])
    z(f'<path d="M{cx} {cy - r * 0.3} Q{cx + largo * 0.5} {cy + r * 0.2} {cx + largo} {cy + largo * 0.32} '
      f'L{cx + largo * 0.9} {cy + largo * 0.48} Q{cx + largo * 0.4} {cy + r * 1.6} {cx} {cy + r * 0.4} Z" fill="{g}" filter="url(#blur20)"/>')
    z(f'<path d="M{cx} {cy} Q{cx + largo * 0.5} {cy + r * 0.8} {cx + largo * 0.95} {cy + largo * 0.38}" stroke="{g}" stroke-width="{F(r * 0.5)}" fill="none" filter="url(#blur8)"/>')
    rr = random.Random(7)
    for _ in range(60):
        u = rr.uniform(0.05, 0.9)
        x = cx + largo * u
        y = cy + r * 0.5 * u * 2 + largo * 0.36 * u * u + rr.uniform(-1, 1) * r * (0.3 + u)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr.uniform(1.2, 3.2))}" fill="#fff6d8" opacity="{rr.uniform(0.3, 0.8):.2f}"/>')


def cometa(n, ion=True, polvo=True):
    """Cometa con la cabeza a la izquierda (x≈180, y≈260) y las colas hacia la derecha (1600×700).
    El Sol queda siempre al lado de la cabeza: para que la cola «apunte en contra del Sol», se gira la pieza."""
    w, h = 1600, 700
    z = Lz(n, w, h, **SOL)
    cx, cy, r = 180, 260, 70
    if polvo:
        _cola_polvo(z, cx, cy, 1380, r)
    if ion:
        _cola_ion(z, cx, cy, 1400, r)
    _coma(z, cx, cy, r)
    z.guardar(textura=False)
    return _a(n)


def nucleo(n, chorros=False):
    """El núcleo de cerca: una bola irregular de hielo sucio y polvo (700×600), iluminada desde la izquierda.
    chorros: el lado del Sol echa gas y polvo (chorros blancos)."""
    w, h = 900, 640
    z = Lz(n, w, h, luz=(-1, -0.3), rim="#ffffff")
    cx, cy = 520, 330
    d = suave([(330, 250), (420, 170), (560, 160), (680, 210), (740, 300), (720, 410), (640, 480), (520, 500), (400, 470), (330, 390)])
    if chorros:
        rr = random.Random(11)
        for k in range(7):
            y0 = 200 + k * 45
            x0 = 350 + abs(k - 3) * 12
            L = rr.uniform(220, 330)
            z(f'<path d="M{x0} {y0} Q{x0 - L * 0.5} {y0 + rr.uniform(-40, 40)} {x0 - L} {y0 + rr.uniform(-80, 80)}" stroke="{z.lin((x0, 0), (x0 - L, 0), [(0, "#ffffff", 0.95), (1, "#bfeaff", 0)])}" '
              f'stroke-width="{F(rr.uniform(16, 30))}" fill="none" stroke-linecap="round" filter="url(#blur8)"/>')
        z(f'<circle cx="{cx}" cy="{cy}" r="330" fill="{z.rad((cx, cy), 330, [(0.5, "#cff2ff", 0.35), (1, "#cff2ff", 0)])}"/>')
    z(f'<path d="{d}" fill="{z.rad((430, 250), 330, [(0, "#8a8076"), (0.45, "#4a443e"), (1, "#16130f")])}"/>')
    cl = z.clip(d)
    rr = random.Random(5)
    z(f'<g clip-path="{cl}">')
    for _ in range(14):   # cráteres
        x, y, rad = rr.uniform(360, 720), rr.uniform(180, 480), rr.uniform(10, 34)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(rad)}" ry="{F(rad * 0.7)}" fill="#1e1a16" opacity="0.6"/>'
          f'<path d="M{F(x - rad)} {F(y)} A{F(rad)} {F(rad * 0.7)} 0 0 1 {F(x + rad)} {F(y)}" stroke="#a89e92" stroke-width="3" fill="none" opacity="0.5"/>')
    for _ in range(18):   # placas de hielo
        x, y = rr.uniform(340, 600), rr.uniform(180, 420)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(rr.uniform(12, 34))}" ry="{F(rr.uniform(6, 16))}" fill="#e8f8ff" opacity="{rr.uniform(0.45, 0.85):.2f}" '
          f'transform="rotate({rr.uniform(-30, 30):.0f} {F(x)} {F(y)})"/>')
    z(f'<path d="{d}" fill="{z.lin((330, 0), (740, 0), [(0, "#ffffff", 0.18), (0.5, "#000000", 0), (1, "#000000", 0.55)])}"/>', '</g>',
      '<path d="M350 380 Q330 280 420 185" stroke="#ffffff" stroke-width="8" fill="none" opacity="0.55" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def viento_solar(n="viento_solar"):
    """Partículas del viento solar: rayas amarillas que salen hacia la derecha (1200×600)."""
    w, h = 1200, 600
    z = Lz(n, w, h, **SOL)
    rr = random.Random(21)
    for _ in range(80):
        x, y, L = rr.uniform(0, w - 120), rr.uniform(20, h - 20), rr.uniform(40, 140)
        z(f'<path d="M{F(x)} {F(y)} L{F(x + L)} {F(y)}" stroke="{z.lin((x, 0), (x + L, 0), [(0, "#ffd23f", 0), (1, "#fff2b0", 0.95)])}" stroke-width="{F(rr.uniform(3, 7))}" stroke-linecap="round"/>'
          f'<circle cx="{F(x + L)}" cy="{F(y)}" r="{F(rr.uniform(3, 6))}" fill="#fff8d8"/>')
    z.guardar(textura=False)
    return _a(n)


# =========================================================================== 02 · el caballito de mar
MACHO = dict(b="#e89a2a", l="#ffd27a", s="#8a4a10", aleta="#ffe0a0", bolsa="#ffe6b0")
HEMBRA = dict(b="#c8608a", l="#f4a0c0", s="#6a2244", aleta="#ffc8dc", bolsa=None)


def _caballito(z, c, bolsa=0.0, abre=False, s=1.0, ox=0.0, oy=0.0, detalle=True, cola_ang=0):
    """Caballito de mar de perfil mirando a la derecha, en un lienzo de 600×1000 (escala s, desplazado ox, oy).
    bolsa: 0 = plana (hembra), 0.5 = bolsa normal, 1 = embarazado. abre: la bolsa abierta (parto)."""
    def P(x, y): return (ox + x * s, oy + y * s)
    def T(pts): return [P(x, y) for x, y in pts]
    bx = 40 + 70 * bolsa
    frente = [(350, 230), (335, 280), (365, 350), (400, 430), (412 + bx * 0.2, 520), (400 + bx, 610), (372 + bx * 0.6, 690), (330, 750), (300, 790)]
    espalda = [(255, 790), (262, 700), (262, 600), (245, 500), (215, 410), (192, 320), (200, 230), (230, 140)]
    cabeza = [(250, 105), (300, 92), (345, 115), (365, 160), (360, 205)]
    pts = T(cabeza + frente + espalda)
    d = suave(pts)
    # cola en espiral (detrás del cuerpo)
    cpts = []
    cx, cy = P(250 + cola_ang, 880)[0], P(0, 880)[1]
    for k in range(46):
        t = k / 45
        ang = math.radians(-20 + t * 470)
        rad = (95 - 75 * t) * s
        cpts.append((cx + rad * math.cos(ang) * (1 if k else 1), cy - 30 * s + rad * math.sin(ang)))
    cpts = [P(280, 780), P(275, 820)] + cpts
    for k in range(len(cpts) - 1):
        wk = (42 - 34 * k / len(cpts)) * s
        z(f'<path d="M{F(cpts[k][0])} {F(cpts[k][1])} L{F(cpts[k + 1][0])} {F(cpts[k + 1][1])}" stroke="{c["b"]}" stroke-width="{F(wk)}" stroke-linecap="round"/>')
    for k in range(2, len(cpts) - 1, 3):   # anillos de la cola
        z(f'<circle cx="{F(cpts[k][0])}" cy="{F(cpts[k][1])}" r="{F((19 - 15 * k / len(cpts)) * s)}" fill="none" stroke="{c["s"]}" stroke-width="{F(2.5 * s)}" opacity="0.5"/>')
    z(f'<path d="M{F(cpts[0][0])} {F(cpts[0][1])} ' + " ".join(f"L{F(x - 8 * s)} {F(y - 8 * s)}" for x, y in cpts[1:30]) + f'" stroke="{c["l"]}" stroke-width="{F(6 * s)}" fill="none" opacity="0.45" stroke-linecap="round"/>')
    # aleta dorsal (abanico translúcido)
    a0, a1, a2 = P(232, 450), P(150, 420), P(170, 560)
    z(f'<path d="M{F(a0[0])} {F(a0[1])} Q{F(a1[0] - 20 * s)} {F(a1[1])} {F(a1[0])} {F(a1[1] + 10 * s)} Q{F(a1[0] - 30 * s)} {F((a1[1] + a2[1]) / 2)} {F(a2[0])} {F(a2[1])} '
      f'Q{F(a2[0] + 40 * s)} {F(a2[1] - 10 * s)} {F(P(250, 560)[0])} {F(P(250, 560)[1])} Z" fill="{c["aleta"]}" opacity="0.7"/>')
    for k in range(7):
        u = k / 6
        p = (a1[0] + (a2[0] - a1[0]) * u - 10 * s, a1[1] + (a2[1] - a1[1]) * u)
        q = P(235, 470 + 80 * u)
        z(f'<path d="M{F(q[0])} {F(q[1])} L{F(p[0])} {F(p[1])}" stroke="{c["b"]}" stroke-width="{F(2.5 * s)}" opacity="0.6"/>')
    # hocico (tubo) y cuerpo
    h0, h1 = P(350, 150), P(520, 178)
    z(f'<path d="M{F(h0[0])} {F(h0[1] - 22 * s)} L{F(h1[0])} {F(h1[1] - 14 * s)} Q{F(h1[0] + 14 * s)} {F(h1[1])} {F(h1[0])} {F(h1[1] + 14 * s)} L{F(h0[0])} {F(h0[1] + 30 * s)} Z" '
      f'fill="{z.lin(P(0, 125), P(0, 195), [(0, c["l"]), (0.5, c["b"]), (1, c["s"])])}"/>')
    z(f'<path d="{d}" fill="{z.rad(P(300, 300), 520 * s, [(0, c["l"]), (0.45, c["b"]), (1, c["s"])])}"/>')
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">')
    if detalle:
        for k in range(14):   # anillos del cuerpo
            y = 280 + k * 38
            z(f'<path d="M{F(P(150, y)[0])} {F(P(0, y)[1])} Q{F(P(330, y + 24)[0])} {F(P(0, y + 24)[1])} {F(P(520, y - 6)[0])} {F(P(0, y - 6)[1])}" stroke="{c["s"]}" stroke-width="{F(3 * s)}" fill="none" opacity="0.4"/>')
        rr = random.Random(8)
        for _ in range(40):   # pintas claras
            x, y = rr.uniform(220, 420), rr.uniform(180, 760)
            pp = P(x, y)
            z(f'<circle cx="{F(pp[0])}" cy="{F(pp[1])}" r="{F(rr.uniform(2, 5) * s)}" fill="#ffffff" opacity="{rr.uniform(0.25, 0.6):.2f}"/>')
    if c["bolsa"] and bolsa > 0:
        bc = P(360 + bx * 0.6, 620)
        z(f'<ellipse cx="{F(bc[0])}" cy="{F(bc[1])}" rx="{F((60 + 45 * bolsa) * s)}" ry="{F((80 + 25 * bolsa) * s)}" fill="{z.rad((bc[0] - 20 * s, bc[1] - 30 * s), (120) * s, [(0, "#ffffff", 0.9), (0.4, c["bolsa"], 0.9), (1, c["b"], 0.2)])}"/>')
        if abre:
            pa = P(400 + bx * 0.8, 600)
            z(f'<ellipse cx="{F(pa[0])}" cy="{F(pa[1])}" rx="{F(12 * s)}" ry="{F(26 * s)}" fill="#3a1a08"/>')
    z(f'<path d="{d}" fill="{z.lin(P(190, 0), P(460, 0), [(0, "#000000", 0.35), (0.35, "#000000", 0), (0.7, "#ffffff", 0.12), (1, "#000000", 0.3)])}"/>', "</g>")
    # corona, bultos de la espalda y aleta pectoral
    for x, y in ((262, 84), (284, 76), (306, 86)):
        pp = P(x, y)
        z(f'<path d="M{F(pp[0] - 10 * s)} {F(pp[1] + 24 * s)} L{F(pp[0])} {F(pp[1] - 12 * s)} L{F(pp[0] + 10 * s)} {F(pp[1] + 24 * s)} Z" fill="{c["b"]}"/>'
          f'<circle cx="{F(pp[0])}" cy="{F(pp[1] - 12 * s)}" r="{F(6 * s)}" fill="{c["l"]}"/>')
    for x, y in espalda[1:-1]:
        pp = P(x - 6, y)
        z(f'<circle cx="{F(pp[0])}" cy="{F(pp[1])}" r="{F(9 * s)}" fill="{c["b"]}"/><circle cx="{F(pp[0] - 2 * s)}" cy="{F(pp[1] - 3 * s)}" r="{F(4 * s)}" fill="{c["l"]}" opacity="0.8"/>')
    pe = P(250, 250)
    z(f'<ellipse cx="{F(pe[0])}" cy="{F(pe[1])}" rx="{F(26 * s)}" ry="{F(16 * s)}" fill="{c["aleta"]}" opacity="0.75" transform="rotate(-30 {F(pe[0])} {F(pe[1])})"/>')
    # ojo
    oj = P(318, 150)
    z(f'<circle cx="{F(oj[0])}" cy="{F(oj[1])}" r="{F(20 * s)}" fill="{c["l"]}"/><circle cx="{F(oj[0])}" cy="{F(oj[1])}" r="{F(14 * s)}" fill="#1a1410"/>'
      f'<circle cx="{F(oj[0] + 1 * s)}" cy="{F(oj[1])}" r="{F(8 * s)}" fill="#3a6a5a"/><circle cx="{F(oj[0] - 4 * s)}" cy="{F(oj[1] - 5 * s)}" r="{F(5 * s)}" fill="#ffffff"/>')
    hl = T([(230, 150), (215, 260), (225, 380)])
    z(f'<path d="M{F(hl[0][0])} {F(hl[0][1])} Q{F(hl[1][0])} {F(hl[1][1])} {F(hl[2][0])} {F(hl[2][1])}" stroke="#ffffff" stroke-width="{F(7 * s)}" fill="none" opacity="0.35" stroke-linecap="round"/>')


def caballito(n, c=MACHO, bolsa=0.5, abre=False, cola_ang=0):
    z = Lz(n, 600, 1000, **MARL)
    _caballito(z, c, bolsa, abre, cola_ang=cola_ang)
    z.guardar(textura=True)
    return _a(n)


def crias(n="crias", num=34, w=900, h=900, sem=4):
    """Nube de crías recién nacidas (caballitos diminutos), cada una girada y de un tamaño un poco distinto."""
    z = Lz(n, w, h, **MARL)
    rr = random.Random(sem)
    for _ in range(num):
        s = rr.uniform(0.09, 0.15)
        x, y, a = rr.uniform(20, w - 100), rr.uniform(20, h - 140), rr.uniform(-35, 35)
        z(f'<g transform="rotate({a:.0f} {F(x + 300 * s)} {F(y + 500 * s)})">')
        _caballito(z, dict(b="#e8b04a", l="#fff0b0", s="#9a6420", aleta="#fff4cc", bolsa=None), 0, s=s, ox=x, oy=y, detalle=False)
        z("</g>")
    z.guardar(textura=False)
    return _a(n)


def cria(n="cria"):
    z = Lz(n, 600, 1000, **MARL)
    _caballito(z, dict(b="#e8b04a", l="#fff0b0", s="#9a6420", aleta="#fff4cc", bolsa=None), 0, detalle=True)
    z.guardar(textura=True)
    return _a(n)


def huevos(n="huevos"):
    """Racimo de huevos naranjas brillantes (500×360)."""
    z = Lz(n, 520, 380, **MARL)
    rr = random.Random(6)
    for _ in range(46):
        x, y, r = rr.uniform(60, 460), rr.uniform(60, 320), rr.uniform(20, 30)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r)}" fill="{z.rad((x - r * 0.3, y - r * 0.3), r * 1.2, [(0, "#ffe2a0"), (0.5, "#ff9a2a"), (1, "#b04a08")])}"/>'
          f'<circle cx="{F(x - r * 0.35)}" cy="{F(y - r * 0.35)}" r="{F(r * 0.25)}" fill="#ffffff" opacity="0.8"/>')
    z.guardar(textura=True)
    return _a(n)


def bolsa_corte(n="bolsa_corte"):
    """La bolsa del macho abierta en corte (700×700): pared rosada con vasos rojos, líquido y embriones con ojo."""
    w, h = 700, 700
    z = Lz(n, w, h, **SOL)
    d = suave([(350, 70), (540, 130), (640, 320), (600, 520), (450, 640), (260, 640), (110, 520), (70, 320), (160, 130)])
    z(f'<path d="{d}" fill="{z.rad((330, 300), 360, [(0, "#ffd0c0"), (0.7, "#e88a8a"), (1, "#a8404a")])}"/>')
    di = suave([(350, 120), (500, 170), (585, 330), (550, 500), (440, 590), (270, 590), (150, 490), (120, 330), (200, 170)])
    z(f'<path d="{di}" fill="{z.rad((330, 330), 300, [(0, "#fff4e6"), (0.6, "#ffe0cc"), (1, "#f4b8a8")])}"/>')
    cl = z.clip(di)
    rr = random.Random(12)
    z(f'<g clip-path="{cl}">')
    for _ in range(16):   # capilares
        x0, y0 = rr.uniform(120, 580), rr.uniform(120, 590)
        z(f'<path d="M{F(x0)} {F(y0)} q{F(rr.uniform(-60, 60))} {F(rr.uniform(-40, 40))} {F(rr.uniform(-110, 110))} {F(rr.uniform(-60, 60))}" stroke="#d83a3a" stroke-width="{F(rr.uniform(2, 5))}" fill="none" opacity="0.55"/>')
    for k in range(9):   # embriones enroscados
        x, y = 200 + (k % 3) * 150 + rr.uniform(-20, 20), 230 + (k // 3) * 130 + rr.uniform(-15, 15)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="44" fill="#fffaf0" opacity="0.9" stroke="#f0c8b0" stroke-width="3"/>',
          f'<path d="M{F(x + 18)} {F(y - 20)} Q{F(x + 30)} {F(y + 10)} {F(x + 5)} {F(y + 24)} Q{F(x - 22)} {F(y + 26)} {F(x - 20)} {F(y + 4)} Q{F(x - 16)} {F(y - 10)} {F(x - 4)} {F(y - 4)}" '
          f'stroke="#f0a040" stroke-width="12" fill="none" stroke-linecap="round"/>',
          f'<circle cx="{F(x + 14)}" cy="{F(y - 22)}" r="13" fill="#f0a040"/><circle cx="{F(x + 17)}" cy="{F(y - 24)}" r="6" fill="#1a1410"/>')
    z("</g>", f'<path d="{d}" fill="none" stroke="#8a2a34" stroke-width="5" opacity="0.6"/>',
      '<path d="M170 200 Q230 120 350 100" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.5" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def _hierba(L, r, x, base, alto, color, ancho=14):
    c = r.uniform(-60, 60)
    return (f'<path d="M{x - ancho / 2:.0f} {base} Q{x + c * 0.5:.0f} {base - alto * 0.5:.0f} {x + c:.0f} {base - alto:.0f} '
            f'Q{x + c * 0.5 + ancho:.0f} {base - alto * 0.5:.0f} {x + ancho / 2:.0f} {base} Z" fill="{color}"/>')


def bg_pradera(L, sem=1410, alba=False, tono="dia", hierba=True):
    """Pradera marina bajo el agua: luz que entra desde arriba, arena al fondo y hierbas en tres capas (suelo a y≈1500).
    alba: luz cálida del amanecer en la superficie."""
    w, h = L.w, L.h
    top = {"dia": ("#4ab0d8", "#1a6a9a", "#0b3a62", "#04182c"), "turquesa": ("#8ae8e0", "#2ab0b8", "#0e6a80", "#063040"),
           "noche": ("#4a5a90", "#1a2a5a", "#0a1430", "#02060e"), "abierta": ("#3a90d0", "#0e4a8a", "#062448", "#010814")}[tono]
    if alba:
        top = ("#f6b878", "#3a7aa8", "#0e3a60", "#061a30")
    L.add(L.rect(L.lg((0, top[0]), (0.25, top[1]), (0.6, top[2]), (1, top[3]))))
    r = random.Random(sem)
    for _ in range(8):
        x = r.uniform(-100, w + 100)
        a = r.uniform(-10, 10)
        L.add(f'<path d="M{x - 30:.0f} -20 L{x + 30:.0f} -20 L{x + 220 + a * 20:.0f} 1500 L{x - 60 + a * 20:.0f} 1500 Z" fill="{L.lg((0, "#fff2d0" if alba else "#cfefff", 0.32), (1, "#cfefff", 0))}"/>')
    L.add(f'<path d="M-20 40 Q270 10 540 40 T1100 40 L1100 -20 L-20 -20 Z" fill="{"#ffd8a8" if alba else "#9ad8f8"}" opacity="0.6"/>')
    L.add(L.bruma(1250, 500, "#2a6a90", 0.45))
    if not hierba:   # agua abierta: sin fondo ni hierbas, solo partículas y oscuridad abajo
        L.add(L.polvo(160, 0, 0, w, h, "#dff6ff", 2.4, 0.5, sem))
        L.add(L.oscuridad(540, 700, 900, 1500, "#01040c", 0.85, 0.0, 0.2))
        return {}
    # arena
    L.add(f'<path d="M-20 1420 Q300 1380 560 1420 Q820 1460 1100 1410 L1100 1940 L-20 1940 Z" fill="{L.lg((0, "#8a8a6a"), (1, "#3a3a2a"))}"/>')
    for _ in range(80):
        x, y = r.uniform(0, w), r.uniform(1440, h)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(6, 18):.0f}" ry="{r.uniform(3, 7):.0f}" fill="#b8b08a" opacity="{r.uniform(0.2, 0.5):.2f}"/>')
    # hierbas: lejos (azuladas), medio y cerca (oscuras)
    for capa, (n_, base, alto, col) in enumerate(((50, 1440, 260, "#2a6a6a"), (40, 1480, 420, "#2e6a3a"), (22, 1560, 620, "#143a1e"))):
        for _ in range(n_):
            L.add(_hierba(L, r, r.uniform(-20, w + 20), base + r.uniform(-20, 40), alto * r.uniform(0.6, 1.1), col, 12 + capa * 6))
    L.add(L.polvo(120, 0, 0, w, 1500, "#dff6ff", 2.4, 0.5, sem))
    L.add(L.oscuridad(540, 900, 900, 1300, "#01060e", 0.6, 0.0, 0.2))
    return {}


# =========================================================================== 03 · el relámpago del Catatumbo
def _rayo_pts(r, x0, y0, y1, desv=60, pasos=16):
    pts, x = [(x0, y0)], x0
    for k in range(1, pasos + 1):
        y = y0 + (y1 - y0) * k / pasos
        x += r.uniform(-desv, desv)
        pts.append((x, y))
    return pts


def rayo(n, sem):
    """Rayo con ramas: núcleo blanco y resplandor violeta (600×1500, cae de arriba abajo)."""
    w, h = 600, 1500
    z = Lz(n, w, h, **NOCHE)
    r = random.Random(sem)
    tronco = _rayo_pts(r, 300, 0, 1480, 55, 22)
    ramas = []
    for k in range(5):
        i = r.randint(3, 15)
        x0, y0 = tronco[i]
        ramas.append(_rayo_pts(r, x0, y0, y0 + r.uniform(200, 420), 45, 8))
    def path(p): return "M" + " L".join(f"{F(x)} {F(y)}" for x, y in p)
    for p, g in [(tronco, 1.0)] + [(p, 0.5) for p in ramas]:
        z(f'<path d="{path(p)}" stroke="#b07aff" stroke-width="{F(40 * g)}" fill="none" opacity="0.45" filter="url(#blur20)" stroke-linejoin="round"/>',
          f'<path d="{path(p)}" stroke="#d8c0ff" stroke-width="{F(14 * g)}" fill="none" opacity="0.8" stroke-linejoin="round"/>',
          f'<path d="{path(p)}" stroke="#ffffff" stroke-width="{F(6 * g)}" fill="none" stroke-linejoin="round"/>')
    z.guardar(textura=False)
    return _a(n)


def nube_tormenta(n, luz=False):
    """Cumulonimbo con yunque (1100×800): torre de nubes por capas, yunque plano arriba y base oscura.
    luz: iluminado por dentro por un relámpago."""
    w, h = 1100, 800
    z = Lz(n, w, h, **NOCHE)
    r = random.Random(31)
    c_luz, c_med, c_osc = ("#f4eaff", "#a890e8", "#4a3a8a") if luz else ("#7a76a8", "#3a3860", "#141428")
    yunque = "M60 210 Q260 120 560 130 Q860 120 1050 200 Q960 250 800 250 Q700 260 640 300 L460 300 Q400 255 300 250 Q140 250 60 210 Z"
    z(f'<path d="{yunque}" fill="{z.lin((0, 120), (0, 300), [(0, c_luz), (0.5, c_med), (1, c_osc)])}" filter="url(#blur8)"/>')
    puffs = []
    for _ in range(90):
        y = r.uniform(260, 700)
        ancho = 160 + (y - 260) * 0.55
        x = 550 + r.uniform(-ancho, ancho)
        puffs.append((x, y, r.uniform(40, 85)))
    torre = "M240 720 Q200 560 300 470 Q320 330 440 290 L660 290 Q780 330 800 470 Q900 560 860 720 Z"
    z(f'<path d="{torre}" fill="{z.lin((0, 290), (0, 720), [(0, c_med), (1, c_osc)])}" filter="url(#blur8)"/>')
    z('<g filter="url(#blur8)">')
    for x, y, rad in sorted(puffs, key=lambda p: -p[1]):
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rad)}" fill="{z.rad((x - rad * 0.35, y - rad * 0.45), rad * 1.25, [(0, c_luz, 0.9), (0.5, c_med, 0.75), (0.8, c_osc, 0.4), (1, c_osc, 0)])}"/>')
    z('</g>')
    for x, y, rad in sorted(puffs, key=lambda p: p[1])[:14]:   # bordes de arriba más nítidos, con luz
        z(f'<path d="M{F(x - rad * 0.8)} {F(y - rad * 0.3)} A{F(rad)} {F(rad)} 0 0 1 {F(x + rad * 0.8)} {F(y - rad * 0.3)}" stroke="{c_luz}" stroke-width="5" fill="none" opacity="0.45"/>')
    z(f'<path d="M150 690 Q550 740 950 690 L950 800 L150 800 Z" fill="{c_osc}" opacity="0.9" filter="url(#blur20)"/>')
    if luz:
        z(f'<circle cx="540" cy="470" r="340" fill="{z.rad((540, 470), 340, [(0, "#ffffff", 0.75), (0.5, "#d0b8ff", 0.3), (1, "#d0b8ff", 0)])}"/>')
    z.guardar(textura=True)
    return _a(n)


def canoa(n="canoa"):
    """Canoa de madera alargada de pescador, vista de lado (1000×240; línea del agua a y≈200)."""
    w, h = 1000, 240
    z = Lz(n, w, h, **NOCHE)
    casco = "M20 90 Q120 110 500 112 Q880 110 980 70 Q930 180 760 200 L240 200 Q80 190 20 90 Z"
    z(f'<path d="{casco}" fill="{z.lin((0, 80), (0, 200), [(0, "#9a6a40"), (0.5, "#6a4024"), (1, "#2e1a0e")])}"/>',
      '<path d="M30 96 Q120 116 500 118 Q880 116 972 78" stroke="#d8a870" stroke-width="7" fill="none" opacity="0.7"/>',
      '<path d="M90 140 Q500 160 900 130" stroke="#2a160a" stroke-width="4" fill="none" opacity="0.6"/>',
      '<path d="M300 112 L300 160 M700 112 L700 160" stroke="#3a2212" stroke-width="10"/>')
    z.guardar(textura=True)
    return _a(n)


def remo(n="remo"):
    """Pértiga de pescador (larga, en diagonal; 160×900)."""
    z = Lz(n, 200, 900, **NOCHE)
    z(f'<path d="M30 20 L170 880" stroke="{z.lin((0, 0), (200, 0), [(0, "#c89a60"), (1, "#5a3a1e")])}" stroke-width="16" stroke-linecap="round"/>',
      '<path d="M26 22 L160 860" stroke="#ffe0b0" stroke-width="3" opacity="0.5"/>')
    z.guardar(textura=False)
    return _a(n)


def bg_catatumbo(L, sem=1420, luz=False):
    """El lago de Maracaibo de noche con tormenta: nubes bajas, sierra lejana, palafitos y el agua (línea del agua a y≈1180).
    luz: el mismo paisaje en el instante del relámpago (cielo violeta claro y reflejo en el agua)."""
    w, h = L.w, L.h
    yh = 1180
    if luz:
        L.add(L.rect(L.lg((0, "#3a2a6a"), (0.45, "#8a74d0"), (0.6, "#c8b8f4"), (1, "#e8dcff")), h=yh + 10))
    else:
        L.add(L.rect(L.lg((0, "#05040e"), (0.5, "#14123a"), (1, "#2a2450")), h=yh + 10))
    r = random.Random(sem)
    for _ in range(16):   # nubes bajas
        x, y = r.uniform(-150, w + 50), r.uniform(150, 820)
        col = r.choice(("#5a4a90", "#7a6ab0", "#3a2e6a")) if luz else r.choice(("#0c0a1e", "#1e1a3e", "#2a2450"))
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(200, 380):.0f}" ry="{r.uniform(60, 110):.0f}" fill="{col}" opacity="0.8" filter="url(#blur20)"/>')
    if not luz:
        L.add(L.polvo(50, 0, 0, w, 300, "#ffffff", 1.8, 0.5, sem))
    sierra = "M-20 1100 L120 1010 L230 1060 L360 960 L470 1040 L600 990 L720 1050 L860 970 L980 1030 L1100 990 L1100 1190 L-20 1190 Z"
    L.add(f'<path d="{sierra}" fill="{"#3a2e6e" if luz else "#0e0c24"}"/>')
    L.add(L.bruma(1150, 90, "#b8a8f0" if luz else "#2a2450", 0.5))
    # palafitos a la izquierda (casas sobre pilotes)
    for k, x in enumerate((60, 190, 300)):
        a = 70 + k * 6
        yb = yh - 40
        col = "#2a2050" if luz else "#06050e"
        L.add(f'<path d="M{x} {yb - a} L{x + 55} {yb - a - 40} L{x + 110} {yb - a} Z" fill="{col}"/>',
              f'<rect x="{x + 8}" y="{yb - a}" width="94" height="{a - 10}" fill="{col}"/>',
              f'<path d="M{x + 14} {yb - 10} L{x + 14} {yh + 30} M{x + 55} {yb - 10} L{x + 55} {yh + 30} M{x + 96} {yb - 10} L{x + 96} {yh + 30}" stroke="{col}" stroke-width="7"/>')
        if not luz:
            L.add(f'<rect x="{x + 40}" y="{yb - a + 20}" width="22" height="18" fill="#ffcf6a" opacity="0.85"/>')
    # agua
    L.add(L.rect(L.lg((0, "#8a78d0" if luz else "#1a1640"), (0.3, "#3a2e7a" if luz else "#0c0a24"), (1, "#0c0820" if luz else "#020208")), y=yh, h=h - yh))
    for k in range(60):
        y = yh + 8 + (k / 60) ** 1.5 * (h - yh)
        x = r.uniform(-60, w)
        s = 1 + 4 * (y - yh) / (h - yh)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{16 * s:.0f} {-4 * s:.0f} {32 * s:.0f} 0" stroke="{"#e8dcff" if luz else "#5a50a0"}" stroke-width="{1.4 + s * 0.5:.1f}" fill="none" opacity="{r.uniform(0.3, 0.7):.2f}"/>')
    if luz:
        L.add(L.luz(560, 600, 700, 600, "#ffffff", 0.35))
    L.add(L.oscuridad(540, 950, 900, 1300, "#020110", 0.35 if luz else 0.7, 0.0, 0.2))
    return {}


def bg_mapa_maracaibo(L, sem=1421):
    """Mapa dibujado (sin letras): el lago de Maracaibo en el centro, abierto al mar por el norte, y las montañas
    (los Andes y la sierra de Perijá) cerrándolo por el oeste, el sur y el este. La desembocadura del Catatumbo, abajo a la izquierda."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#6a8a5a"), (1, "#3e5a34"))))
    r = random.Random(sem)
    L.add(f'<path d="M-20 -20 L1100 -20 L1100 420 Q800 470 640 430 Q560 400 520 470 L500 520 Q460 470 380 440 Q200 400 -20 430 Z" fill="{L.lg((0, "#0e3a6e"), (1, "#1a5a9a"))}"/>')   # el mar Caribe
    lago = "M490 520 Q420 600 360 700 Q280 860 300 1040 Q330 1240 470 1330 Q560 1380 660 1320 Q800 1220 800 1020 Q800 820 700 680 Q620 580 560 520 Z"
    L.add(f'<path d="{lago}" fill="{L.lg((0, "#2a7ab8"), (1, "#165a92"))}"/>', f'<path d="{lago}" fill="none" stroke="#d8eeff" stroke-width="6" opacity="0.7"/>')
    L.add('<path d="M500 520 L520 470 L540 470 L560 520" fill="#2a7ab8"/>')
    # montañas (triángulos con nieve) en U alrededor del lago
    def monte(x, y, s):
        return (f'<path d="M{x - 60 * s:.0f} {y:.0f} L{x:.0f} {y - 90 * s:.0f} L{x + 60 * s:.0f} {y:.0f} Z" fill="#5a4a3a"/>'
                f'<path d="M{x:.0f} {y - 90 * s:.0f} L{x + 60 * s:.0f} {y:.0f} L{x + 10 * s:.0f} {y:.0f} Z" fill="#3a2e24"/>'
                f'<path d="M{x - 20 * s:.0f} {y - 60 * s:.0f} L{x:.0f} {y - 90 * s:.0f} L{x + 20 * s:.0f} {y - 60 * s:.0f} Z" fill="#f4f4ff"/>')
    picos = []
    for k in range(9):   # oeste (Perijá)
        picos.append((120 + r.uniform(-30, 30), 620 + k * 100, r.uniform(0.8, 1.2)))
    for k in range(8):   # sur y este (Andes)
        a = math.radians(200 - k * 22)
        picos.append((560 + 430 * math.cos(a) * -1, 1180 + 330 * abs(math.sin(a)) + (k in (3, 4)) * 60, r.uniform(0.9, 1.3)))
    for k in range(7):   # este
        picos.append((950 + r.uniform(-30, 30), 700 + k * 95, r.uniform(0.8, 1.1)))
    for x, y, s in sorted(picos, key=lambda p: p[1]):
        L.add(monte(x, y, s))
    # río Catatumbo
    L.add('<path d="M120 1560 Q240 1440 300 1360 Q330 1300 360 1260" stroke="#2a7ab8" stroke-width="12" fill="none"/>')
    L.add('<g transform="translate(900 1700)" opacity="0.6"><circle r="60" fill="none" stroke="#f2e6c0" stroke-width="3"/>'
          '<path d="M0 -80 L10 0 L0 80 L-10 0 Z M-80 0 L0 10 L80 0 L0 -10 Z" fill="#f2e6c0"/></g>')
    L.add(L.oscuridad(560, 1000, 900, 1300, "#02081a", 0.45, 0.0, 0.2))
    return {}


def bg_lago_seco(L, sem=1422):
    """Orilla del lago seca por la sequía: barro cuarteado y cielo blanco de calor (suelo a y≈1250)."""
    w, h = L.w, L.h
    ys = 1150
    L.add(L.rect(L.lg((0, "#f0c88a"), (0.7, "#fff0d0"), (1, "#ffe8c0")), h=ys + 10))
    L.add(L.luz(780, 360, 500, 500, "#fff8e0", 0.8))
    L.add('<path d="M-20 1120 L160 1060 L320 1090 L520 1030 L700 1080 L900 1040 L1100 1080 L1100 1160 L-20 1160 Z" fill="#c8a070" opacity="0.7"/>')
    L.add(L.rect(L.lg((0, "#c89a60"), (1, "#7a5430")), y=ys, h=h - ys))
    r = random.Random(sem)
    for _ in range(170):   # grietas
        x, y = r.uniform(-20, w + 20), r.uniform(ys + 20, h)
        s = 0.4 + (y - ys) / (h - ys)
        L.add(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(-60, 60) * s:.0f} {r.uniform(-20, 20) * s:.0f} l{r.uniform(-50, 50) * s:.0f} {r.uniform(-20, 30) * s:.0f}" stroke="#4a2e16" stroke-width="{2 + 3 * s:.1f}" fill="none" opacity="0.75"/>')
    L.add(L.bruma(ys, 80, "#fff0d0", 0.5))
    L.add(L.oscuridad(540, 1000, 900, 1300, "#2a1406", 0.35, 0.0, 0.25))
    return {}


PESCADOR = _pj(nombre="pescador", peinado="corto", pelo="#1a120c", top=mat("#c8c0a8", "#ece4cc", "#8a826a"), prenda="camiseta", manga="corta",
               pant=mat("#3a3a44"), edad=40, piel=dict(b="#a06a44", s="#6a4228", l="#c88a5e"), calzado="zapato", bota=mat("#2a1d14"))


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # piezas de los bancos del 2026-12-09, cargadas por ruta
    if not os.path.exists(os.path.join(dirsvg, "bergantin.svg")):
        L09 = _carga("ilus_1209l", ("2026-12-09-banco-l", "generadores", "ilus_1209l.py"))
        F09 = _carga("ilus_1209f", ("2026-12-09-banco-f", "generadores", "ilus_1209f.py"))
        H09 = _carga("ilus_1209h", ("2026-12-09-banco-h", "generadores", "ilus_1209h.py"))
        ilus.OUT = dirsvg
        L09.bergantin(); L09.bote()
        for f, nombre in ((F09.bg_andes_noche, "bg_andes_noche"), (H09.bg_campo_noche, "bg_campo_noche")):
            L = IE.Lienzo(nombre, 1080, 1920, 9900 + 3 * 13)
            f(L)
            L.guardar(dirsvg, nombre)
    ilus.OUT = dirsvg
    # 01
    cometa("cometa_dos"); cometa("cometa_ion", polvo=False); cometa("cometa_polvo", ion=False); cometa("cometa_cabeza", ion=False, polvo=False)
    nucleo("nucleo"); nucleo("nucleo_chorros", True); viento_solar()
    # 02
    caballito("macho", MACHO, 0.5); caballito("macho_embarazado", MACHO, 1.0); caballito("macho_parto", MACHO, 1.0, abre=True)
    caballito("hembra", HEMBRA, 0.0); _espejo("hembra", "hembra_izq"); _espejo("macho", "macho_izq")
    crias(); crias("crias_pocas", 12, 700, 700, 9); cria(); huevos(); bolsa_corte()
    # 03
    rayo("rayo_a", 1); rayo("rayo_b", 2); rayo("rayo_c", 5)
    nube_tormenta("nube_tormenta"); nube_tormenta("nube_tormenta_luz", luz=True)
    canoa(); remo()
    T25.p_de_pie("pescador", PESCADOR, 1, "sorpresa", 0, luz=NOCHE)
    _a(busto("pescador_cara", PESCADOR, "sorpresa", luz=NOCHE))
    fondos = ((bg_pradera, {}, "bg_pradera"), (bg_pradera, {"alba": True}, "bg_pradera_alba"),
              (bg_pradera, {"tono": "turquesa", "sem": 1415}, "bg_pradera_turquesa"), (bg_pradera, {"tono": "noche", "sem": 1416}, "bg_pradera_noche"),
              (bg_pradera, {"tono": "abierta", "hierba": False, "sem": 1417}, "bg_agua_abierta"), (bg_catatumbo, {}, "bg_catatumbo"),
              (bg_catatumbo, {"luz": True}, "bg_catatumbo_luz"), (bg_mapa_maracaibo, {}, "bg_mapa_maracaibo"), (bg_lago_seco, {}, "bg_lago_seco"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9960 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
