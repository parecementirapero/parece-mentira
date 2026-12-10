"""Ilustraciones del lote 2026-12-10-banco-l (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
algunos fondos de los bancos del 2026-12-09 (cargados por ruta) y añade solo las piezas nuevas:
01 los dedos sin músculos (tendones desde el antebrazo) · 02 los mosquitos y el olor de la piel · 03 la primera webcam y su cafetera.
Uso: python3 ilus_1210l.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
import ilus_personajes as IP  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL3, PIEL4, mix, figura, pie_suelo, tubo, vara, mano_plana, mano_lado  # noqa: E402


def _carga(nombre, lote):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(RAIZ, "lotes", lote, "generadores", nombre + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


T03 = _carga("ilus_1203t", "2026-12-03-tarde")

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
NOCHE = dict(luz=(-0.4, -0.9), rim="#9fc4ff")
PIEL = dict(b="#e3b08c", s="#b07656", l="#f4cfae")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _encima(src, dst, svg):
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


def _rot(p, c, a):
    """Gira el punto p alrededor de c `a` grados (sentido horario en pantalla)."""
    r = math.radians(a)
    dx, dy = p[0] - c[0], p[1] - c[1]
    return (c[0] + dx * math.cos(r) - dy * math.sin(r), c[1] + dx * math.sin(r) + dy * math.cos(r))


def _dir(a):
    """Dirección de un ángulo medido desde «arriba» (0) en sentido horario."""
    r = math.radians(a)
    return (math.sin(r), -math.cos(r))


def _cad(p0, a0, largos, giros):
    pts, a = [p0], a0
    for L, g in zip(largos, giros):
        a += g
        d = _dir(a)
        pts.append((pts[-1][0] + d[0] * L, pts[-1][1] + d[1] * L))
    return pts


def _off(pts, k):
    """Polilínea desplazada `k` px a la derecha de su sentido de avance."""
    out = []
    for i, p in enumerate(pts):
        a = pts[max(0, i - 1)]
        b = pts[min(len(pts) - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        m = math.hypot(dx, dy) or 1
        out.append((p[0] - dy / m * k, p[1] + dx / m * k))
    return out


def _pl(pts):
    return "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts)


def _curva(pts):
    """Curva suave abierta por los puntos."""
    if len(pts) < 3:
        return _pl(pts)
    d = f"M{F(pts[0][0])} {F(pts[0][1])}"
    for i in range(len(pts) - 1):
        p0, p1, p2 = pts[max(0, i - 1)], pts[i], pts[i + 1]
        p3 = pts[min(len(pts) - 1, i + 2)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{F(c1[0])} {F(c1[1])} {F(c2[0])} {F(c2[1])} {F(p2[0])} {F(p2[1])}"
    return d


def _hueso(z, A, B, w, col="#eef6ff", luz="#ffffff", op=1.0):
    """Hueso largo de A a B: caña con cabezas abultadas y brillo central."""
    z(f'<path d="M{F(A[0])} {F(A[1])} L{F(B[0])} {F(B[1])}" stroke="{col}" stroke-width="{F(w)}" stroke-linecap="round" opacity="{op}"/>',
      f'<circle cx="{F(A[0])}" cy="{F(A[1])}" r="{F(w * 0.62)}" fill="{col}" opacity="{op}"/>',
      f'<circle cx="{F(B[0])}" cy="{F(B[1])}" r="{F(w * 0.62)}" fill="{col}" opacity="{op}"/>',
      f'<path d="M{F(A[0])} {F(A[1])} L{F(B[0])} {F(B[1])}" stroke="{luz}" stroke-width="{F(w * 0.3)}" stroke-linecap="round" opacity="{0.55 * op:.2f}"/>')


def _musculo(z, A, B, w, col, luz, op=0.9, fibras=7):
    """Vientre muscular fusiforme de A a B con fibras."""
    dx, dy = B[0] - A[0], B[1] - A[1]
    m = math.hypot(dx, dy) or 1
    n = (-dy / m, dx / m)
    M = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    c1 = (M[0] + n[0] * w, M[1] + n[1] * w)
    c2 = (M[0] - n[0] * w, M[1] - n[1] * w)
    d = f"M{F(A[0])} {F(A[1])} Q{F(c1[0])} {F(c1[1])} {F(B[0])} {F(B[1])} Q{F(c2[0])} {F(c2[1])} {F(A[0])} {F(A[1])} Z"
    g = z.lin(c1, c2, [(0, luz), (0.5, col), (1, mix(col, "#200008", 0.45))])
    z(f'<path d="{d}" fill="{g}" opacity="{op}"/>')
    for k in range(1, fibras):
        t = k / fibras * 2 - 1
        c = (M[0] + n[0] * w * t, M[1] + n[1] * w * t)
        z(f'<path d="M{F(A[0])} {F(A[1])} Q{F(c[0])} {F(c[1])} {F(B[0])} {F(B[1])}" stroke="{mix(col, "#200008", 0.35)}" stroke-width="2" fill="none" opacity="{0.45 * op:.2f}"/>')
    return d


# =========================================================================== 01 · los dedos no tienen músculos
def mano_frente(n, dedos=(1, 1, 1, 1), piel=PIEL):
    """Mano de frente (palma) con el antebrazo abajo (640×1200); los dedos arriba. Fotogramas con `dedos` distintos (0 = doblado)."""
    z = Lz(n, 640, 1200, **SALA)
    W = (320, 760)
    u = 760
    tubo(z, (W[0] + 6, 1260), W, 128, 92, mat(piel["b"], piel["l"], piel["s"]), bul=0.05)
    z(f'<path d="M{W[0] - 60} 1000 Q{W[0] - 40} 880 {W[0] - 30} 800" stroke="{piel["s"]}" stroke-width="5" fill="none" opacity="0.35"/>',
      f'<path d="M{W[0] + 70} 1100 Q{W[0] + 55} 920 {W[0] + 40} 800" stroke="{piel["l"]}" stroke-width="10" fill="none" opacity="0.35"/>')
    mano_plana(z, W, 180, u, piel, dedos=dedos, dorso=False, pulgar=1, abre=6, curva=0.0)
    z.guardar(textura=True)
    return _a(n)


# geometría de la radiografía de frente (lienzo 800×1700)
RX_W = (400, 900)
RX_DEDOS = [  # (base del metacarpiano, nudillo, ángulo, falanges)
    ((362, 812), (322, 565), -9, (112, 70, 52)),
    ((396, 808), (394, 548), -1, (124, 80, 56)),
    ((428, 812), (462, 562), 7, (116, 74, 54)),
    ((458, 824), (524, 606), 15, (90, 56, 46)),
]
RX_PULGAR = ((338, 846), (252, 724), -38, (82, 64))


def _rx_geom():
    dedos = []
    for base, nud, ang, fal in RX_DEDOS:
        pts = _cad(nud, ang, fal, (0, 2, 2))
        dedos.append([base] + pts)
    base, nud, ang, fal = RX_PULGAR
    pul = [base] + _cad(nud, ang, fal, (0, 6))
    return dedos, pul


def rx_frente(n="rx_frente", resalta=None):
    """Radiografía de la mano y el antebrazo de frente (800×1700): piel translúcida, huesos, músculos del antebrazo y tendones
    que suben hasta la punta de cada dedo. `resalta`: 'tendones' (cian), 'huesos' (lima), 'palma' (músculos de la palma, magenta),
    'antebrazo' (músculos del antebrazo encendidos) o None."""
    z = Lz(n, 800, 1700, **FRIO)
    dedos, pul = _rx_geom()
    # piel: contorno translúcido
    piel = []
    for ch in dedos:
        piel.append(vara(ch[1:], [64, 58, 54, 48]))
    piel.append(vara(pul[1:], [72, 64, 54]))
    palma = IP.suave([(262, 610), (300, 540), (420, 520), (540, 560), (575, 650), (560, 820), (520, 900), (500, 960), (300, 960), (255, 880), (218, 760), (232, 680)])
    ante = "M300 940 Q280 1300 250 1720 L560 1720 Q520 1300 500 940 Z"
    glow = z.rad((400, 900), 800, [(0, "#bff4ff", 0.35), (1, "#5fd0ff", 0.1)])
    for d in [ante, palma] + piel:
        z(f'<path d="{d}" fill="{glow}" stroke="#8fe8ff" stroke-width="4" stroke-opacity="0.75"/>')
    hc = "#d8ff6a" if resalta == "huesos" else "#eef6ff"
    _hueso(z, (350, 960), (322, 1720), 30, hc)   # radio (detrás de los músculos)
    _hueso(z, (452, 968), (478, 1720), 26, hc)   # cúbito
    # músculos del antebrazo (flexores) y de la palma
    hot = resalta == "antebrazo"
    mc, ml = ("#ff3d4a", "#ff9aa0") if hot else ("#b8404e", "#e88a92")
    for k, (x0, x1, w) in enumerate(((330, 372, 30), (362, 392, 34), (400, 410, 36), (438, 428, 34), (470, 450, 30))):
        _musculo(z, (x0 + (k - 2) * 6, 1690), (x1, 1110), w, mc, ml, op=0.95 if hot else 0.8)
    pm, pl = ("#ff3df2", "#ffb0f8") if resalta == "palma" else ("#b8506a", "#e898aa")
    op = 0.95 if resalta == "palma" else 0.55
    z(f'<ellipse cx="300" cy="790" rx="62" ry="98" fill="{z.rad((290, 770), 100, [(0, pl), (1, pm)])}" opacity="{op}" transform="rotate(-25 300 790)"/>',
      f'<ellipse cx="520" cy="770" rx="44" ry="96" fill="{z.rad((515, 750), 100, [(0, pl), (1, pm)])}" opacity="{op}" transform="rotate(8 520 770)"/>')
    for k in range(3):   # interóseos y lumbricales entre metacarpianos
        a, b = RX_DEDOS[k], RX_DEDOS[k + 1]
        x = (a[1][0] + b[1][0]) / 2
        z(f'<ellipse cx="{F(x)}" cy="680" rx="16" ry="84" fill="{pm}" opacity="{op * 0.85:.2f}" transform="rotate({F((a[2] + b[2]) / 2)} {F(x)} 680)"/>')
    # huesos
    r = random.Random(5)
    for (cx, cy, rx, ry) in ((338, 880, 26, 20), (378, 874, 22, 20), (416, 872, 22, 20), (456, 878, 24, 20),
                             (344, 838, 24, 18), (382, 834, 20, 18), (418, 834, 20, 18), (456, 842, 22, 20)):   # carpo (8)
        z(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{hc}" opacity="0.95"/>',
          f'<ellipse cx="{cx - 5}" cy="{cy - 5}" rx="{rx * 0.4:.0f}" ry="{ry * 0.35:.0f}" fill="#ffffff" opacity="0.5"/>')
    for ch, w in [(c, 30) for c in dedos] + [(pul, 32)]:
        for i in range(len(ch) - 1):
            A, B = ch[i], ch[i + 1]
            # hueco de la articulación
            t0, t1 = 0.0 if i == 0 else 0.12, 0.88
            A2 = (A[0] + (B[0] - A[0]) * t0, A[1] + (B[1] - A[1]) * t0)
            B2 = (A[0] + (B[0] - A[0]) * t1, A[1] + (B[1] - A[1]) * t1)
            _hueso(z, A2, B2, w * (1 - i * 0.12), hc)
    # tendones flexores: de los músculos, por el túnel de la muñeca, hasta la punta de cada dedo
    tc = "#2ff3ff" if resalta == "tendones" else "#f4f0e0"
    tw = 9 if resalta == "tendones" else 6
    for k, ch in enumerate(dedos):
        x0 = (372, 392, 410, 428)[k]
        pts = [(x0, 1110), (x0 + (k - 1.5) * 2, 1000), (388 + k * 8, 900), (ch[0][0] + 2, ch[0][1] - 10)] + ch[1:]
        if resalta == "tendones":
            z(f'<path d="{_curva(pts)}" stroke="#2ff3ff" stroke-width="22" fill="none" opacity="0.25" stroke-linecap="round"/>')
        z(f'<path d="{_curva(pts)}" stroke="{tc}" stroke-width="{tw}" fill="none" stroke-linecap="round" opacity="0.95"/>')
    pts = [(350, 1110), (352, 990), (360, 900)] + pul
    z(f'<path d="{_curva(pts)}" stroke="{tc}" stroke-width="{tw}" fill="none" stroke-linecap="round" opacity="0.95"/>')
    # ligamento del túnel carpiano
    z('<path d="M318 905 Q400 880 482 905" stroke="#9fe8ff" stroke-width="10" fill="none" opacity="0.7" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def rx_lado(n, fase="a"):
    """Antebrazo y dedo índice de lado en radiografía (800×1700); la palma mira a la derecha.
    a: dedo estirado · b: el flexor se contrae (rojo vivo), tira del tendón (cian) y el dedo se dobla ·
    c: el extensor (por encima, a la izquierda) se contrae y el dedo se estira hacia atrás."""
    z = Lz(n, 800, 1700, **FRIO)
    giros = {"a": (0, 2, 2), "b": (48, 62, 40), "c": (-14, -4, 0)}[fase]
    mcp = (410, 600)
    ch = _cad(mcp, 0, (150, 96, 70), giros)
    # piel
    glow = z.rad((400, 900), 800, [(0, "#bff4ff", 0.35), (1, "#5fd0ff", 0.1)])
    ante = "M330 960 Q300 1300 280 1720 L540 1720 Q520 1300 490 960 Z"
    palma = IP.suave([(330, 980), (322, 800), (340, 640), (410, 560), (480, 620), (500, 800), (492, 980)])
    dedo = vara(ch, [86, 76, 68, 58])
    for d in (ante, palma, dedo):
        z(f'<path d="{d}" fill="{glow}" stroke="#8fe8ff" stroke-width="4" stroke-opacity="0.75"/>')
    # músculos: flexor (derecha, lado de la palma) y extensor (izquierda, dorso)
    fx_on, ex_on = fase == "b", fase == "c"
    largo_f = 560 if fx_on else 640
    _musculo(z, (452, 1700), (452, 1700 - largo_f), 58 if fx_on else 44, "#ff3d4a" if fx_on else "#b8404e", "#ff9aa0" if fx_on else "#e88a92", op=0.95 if fx_on else 0.65)
    largo_e = 560 if ex_on else 640
    _musculo(z, (368, 1700), (368, 1700 - largo_e), 54 if ex_on else 40, "#ff3d4a" if ex_on else "#b8404e", "#ff9aa0" if ex_on else "#e88a92", op=0.95 if ex_on else 0.65)
    # huesos
    _hueso(z, (410, 975), (400, 1720), 46)
    for (cx, cy, rx, ry) in ((410, 930, 34, 24), (400, 890, 30, 20)):
        z(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#eef6ff"/>')
    _hueso(z, (405, 860), (410, 612), 30)
    for i in range(3):
        A, B = ch[i], ch[i + 1]
        A2 = (A[0] + (B[0] - A[0]) * 0.12, A[1] + (B[1] - A[1]) * 0.12)
        B2 = (A[0] + (B[0] - A[0]) * 0.88, A[1] + (B[1] - A[1]) * 0.88)
        _hueso(z, A2, B2, 30 - i * 4)
    # tendones
    flex = [(452, 1700 - largo_f), (458, 1000), (452, 930), (452, 760)] + _off(ch, 24)[1:]
    ext = [(368, 1700 - largo_e), (362, 1000), (366, 930), (372, 760)] + _off(ch, -24)[1:]
    for pts, on in ((flex, fx_on), (ext, ex_on)):
        if on:
            z(f'<path d="{_curva(pts)}" stroke="#2ff3ff" stroke-width="24" fill="none" opacity="0.28" stroke-linecap="round"/>')
        z(f'<path d="{_curva(pts)}" stroke="{"#2ff3ff" if on else "#f4f0e0"}" stroke-width="{9 if on else 6}" fill="none" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def tunel_carpiano(n="tunel_carpiano", uno=False):
    """La muñeca cortada de través (900×700): piel, huesos del carpo en arco y, encima, el techo del túnel (ligamento);
    dentro pasan nueve tendones y el nervio. `uno`: un tendón encendido en cian."""
    z = Lz(n, 900, 700, **SALA)
    z(f'<ellipse cx="450" cy="350" rx="430" ry="320" fill="{z.rad((400, 300), 460, [(0, "#f6c8a8"), (0.7, "#e0a080"), (1, "#b87050")])}"/>',
      f'<ellipse cx="450" cy="350" rx="400" ry="292" fill="{z.rad((440, 360), 420, [(0, "#f0b8b0"), (1, "#d88a86")])}"/>')
    # huesos del carpo: arco abajo
    for k in range(8):
        a = math.radians(200 + k * 20)
        x, y = 450 + 250 * math.cos(a) * -1, 470 + 120 * math.sin(a) * -1
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="58" ry="48" fill="{z.rad((x - 15, y - 15), 70, [(0, "#fffaf0"), (0.7, "#e8dcc0"), (1, "#b8a880")])}" stroke="#a89870" stroke-width="3"/>')
    # ligamento (techo)
    z('<path d="M190 330 Q450 150 710 330" stroke="#f4ece0" stroke-width="34" fill="none" stroke-linecap="round"/>',
      '<path d="M190 330 Q450 150 710 330" stroke="#d8ccb8" stroke-width="3" fill="none" stroke-dasharray="20 10"/>')
    # nueve tendones + nervio
    pos = [(330, 300), (395, 270), (460, 262), (525, 280), (590, 320), (350, 380), (430, 360), (510, 372), (580, 410)]
    for i, (x, y) in enumerate(pos):
        on = uno and i == 2
        if on:
            z(f'<circle cx="{x}" cy="{y}" r="52" fill="#2ff3ff" opacity="0.3"/>')
        z(f'<circle cx="{x}" cy="{y}" r="32" fill="{z.rad((x - 10, y - 10), 36, [(0, "#ffffff"), (1, "#2ff3ff" if on else "#d8d4c8")])}" stroke="#a8a498" stroke-width="3"/>')
    z(f'<ellipse cx="470" cy="215" rx="34" ry="24" fill="{z.rad((460, 205), 36, [(0, "#fff6b0"), (1, "#e8c030")])}"/>')
    for x in (300, 400, 500, 600):   # extensores por detrás (abajo)
        z(f'<circle cx="{x}" cy="{F(620 - abs(x - 450) * 0.25)}" r="16" fill="#e8e4d8" stroke="#a8a498" stroke-width="2"/>')
    z.guardar(textura=True)
    return _a(n)


def dedo_corte(n="dedo_corte"):
    """Un dedo cortado a lo largo (560×1300), de pie: piel, tres falanges, tendón flexor (derecha) y extensor (izquierda), nervio y arteria.
    Ni rastro de músculo."""
    z = Lz(n, 560, 1300, **SALA)
    ch = _cad((280, 1290), 0, (520, 360, 300), (0, 0, 0))
    out = vara(ch, [300, 270, 250, 220])
    z(f'<path d="{out}" fill="{z.lin((120, 0), (440, 0), [(0, "#f6cfae"), (0.5, "#e3a888"), (1, "#b07052")])}"/>')
    inn = vara(ch, [250, 222, 204, 178])
    z(f'<path d="{inn}" fill="{z.lin((140, 0), (420, 0), [(0, "#f2b8a8"), (1, "#d88a80")])}"/>')
    # uña (por detrás, izquierda)
    z('<path d="M168 150 Q170 60 230 30 L240 260 Q190 250 168 150 Z" fill="#f6e0d8" opacity="0.9"/>')
    # huesos
    for i, (A, B) in enumerate(((ch[0], ch[1]), (ch[1], ch[2]), (ch[2], ch[3]))):
        y0, y1 = A[1] - 28, B[1] + (40 if i < 2 else 60)
        w = 110 - i * 14
        z(f'<rect x="{F(280 - w / 2)}" y="{F(y1)}" width="{F(w)}" height="{F(y0 - y1)}" rx="{F(w * 0.45)}" fill="{z.lin((280 - w / 2, 0), (280 + w / 2, 0), [(0, "#fffaf0"), (0.6, "#eadcc0"), (1, "#bfae88")])}"/>',
          f'<rect x="{F(280 - w * 0.22)}" y="{F(y1 + 40)}" width="{F(w * 0.44)}" height="{F(y0 - y1 - 80)}" rx="{F(w * 0.2)}" fill="#e8b890" opacity="0.6"/>')
    # tendones
    z('<path d="M372 1300 L372 300 Q370 150 320 110" stroke="#f8f4ea" stroke-width="22" fill="none" stroke-linecap="round"/>',
      '<path d="M372 1300 L372 300 Q370 150 320 110" stroke="#c8c0b0" stroke-width="3" fill="none" stroke-dasharray="16 12"/>',
      '<path d="M188 1300 L188 300 Q190 200 230 180" stroke="#f8f4ea" stroke-width="16" fill="none" stroke-linecap="round"/>')
    # nervio y arteria
    z('<path d="M402 1300 Q410 700 398 300 Q392 200 360 150" stroke="#f0d040" stroke-width="10" fill="none"/>',
      '<path d="M418 1300 Q428 700 414 300 Q404 190 372 140" stroke="#d8302a" stroke-width="9" fill="none"/>')
    z.guardar(textura=True)
    return _a(n)


def _tips_plana(W, ang, u, dedos, abre=6):
    """Puntas de los dedos de `mano_plana` (mismas cuentas que en ilus_personajes) en coordenadas del lienzo."""
    base = [(0.112, 0.345), (0.04, 0.365), (-0.034, 0.355), (-0.1, 0.32)]
    larg = [0.3, 0.335, 0.315, 0.245]
    angs = [abre * 1.3, abre * 0.4, -abre * 0.4, -abre * 1.3]
    out = []
    for i in range(4):
        p0 = (base[i][0] * u, base[i][1] * u)
        L = larg[i] * u
        if dedos[i] >= 0.5:
            pts = IP._cadena(p0, angs[i], [L * 0.42, L * 0.33, L * 0.25], [0, 0, 0])
        else:
            pts = IP._cadena(p0, angs[i], [L * 0.2, L * 0.1], [0, 0])
        x, y = pts[-1]
        r = math.radians(-ang)
        out.append((W[0] + x * math.cos(r) - y * math.sin(r), W[1] + x * math.sin(r) + y * math.cos(r)))
    return out


def marioneta(n, fase="a"):
    """La mano como una marioneta (800×1500): una cruceta de madera arriba y cuatro hilos hasta la punta de los dedos.
    a: cruceta recta, dedos estirados · b: la cruceta se inclina y dos dedos se doblan."""
    z = Lz(n, 800, 1500, **SALA)
    W, u = (400, 1250), 900
    dedos = (1, 1, 1, 1) if fase == "a" else (0, 1, 0, 1)
    ang = 0 if fase == "a" else 12
    tubo(z, (406, 1560), W, 150, 112, mat(PIEL["b"], PIEL["l"], PIEL["s"]), bul=0.05)
    mano_plana(z, W, 180, u, PIEL, dedos=dedos, dorso=False, pulgar=1, abre=6)
    tips = _tips_plana(W, 180, u, dedos)
    # cruceta
    C = (400, 150)
    barra = [_rot((C[0] + dx, C[1]), C, ang) for dx in (-300, 300)]
    cruz = [_rot((C[0], C[1] + dy), C, ang) for dy in (-110, 110)]
    madera = mat("#a8703a", "#d8a060", "#5a3410")
    tubo(z, barra[0], barra[1], 20, 20, madera)
    tubo(z, cruz[0], cruz[1], 18, 18, madera)
    z(f'<circle cx="{F(C[0])}" cy="{F(C[1])}" r="22" fill="#6a4018"/>')
    anc = [_rot((C[0] + dx, C[1]), C, ang) for dx in (-270, -95, 95, 270)]
    orden = [0, 1, 2, 3]   # el índice queda a la izquierda en pantalla: hilos sin cruzarse
    for k, i in enumerate(orden):
        a, t = anc[k], tips[i]
        z(f'<path d="M{F(a[0])} {F(a[1])} L{F(t[0])} {F(t[1] - 8)}" stroke="#f4f0e4" stroke-width="4" opacity="0.95"/>',
          f'<circle cx="{F(t[0])}" cy="{F(t[1] - 8)}" r="9" fill="#f4f0e4"/>')
    z.guardar(textura=True)
    return _a(n)


def toca_antebrazo(n, fase="a"):
    """Antebrazo tumbado (1200×760) con la mano a la derecha moviendo los dedos y la otra mano encima, tocándolo.
    a: dedos estirados · b: índice y anular doblados, el antebrazo se abulta un poco."""
    z = Lz(n, 1200, 760, **SALA)
    W, u = (800, 470), 620
    dedos = (1, 1, 1, 1) if fase == "a" else (0, 1, 0, 1)
    m = mat(PIEL["b"], PIEL["l"], PIEL["s"])
    tubo(z, (-40, 500), W, 118, 92, m, bul=0.09 if fase == "b" else 0.04, tb=0.4)
    mano_plana(z, W, 90, u, PIEL, dedos=dedos, dorso=True, pulgar=-1, abre=5)
    # la otra mano, desde arriba, apoyada en el antebrazo
    W2 = (380, 300)
    tubo(z, (250, -80), W2, 100, 84, mat(PIEL2["b"], PIEL2["l"], PIEL2["s"]))
    mano_plana(z, W2, 10, 560, PIEL2, dedos=(1, 1, 1, 1), dorso=True, pulgar=1, abre=4, curva=0.4)
    z.guardar(textura=True)
    return _a(n)


def lapiz(n, fase="a"):
    """Un lápiz escribiendo sobre un papel (1000×800); a y b: el lápiz avanza y el trazo crece."""
    z = Lz(n, 1000, 800, **SALA)
    z(f'<path d="M40 560 L960 520 L990 790 L20 800 Z" fill="{z.lin((0, 520), (0, 800), [(0, "#fbf8ee"), (1, "#e8e0cc")])}"/>')
    largo = 260 if fase == "a" else 380
    pts = [(200 + t, 660 + 18 * math.sin(t / 14)) for t in range(0, largo, 4)]
    z(f'<path d="{_pl(pts)}" stroke="#2a3a6a" stroke-width="6" fill="none" stroke-linecap="round"/>')
    tip = pts[-1]
    # lápiz
    L = (tip[0] + 150, tip[1] - 300)
    z(f'<path d="M{F(tip[0])} {F(tip[1])} L{F(tip[0] + 18)} {F(tip[1] - 46)} L{F(tip[0] + 40)} {F(tip[1] - 38)} Z" fill="#e8c890"/>',
      f'<path d="M{F(tip[0])} {F(tip[1])} L{F(tip[0] + 6)} {F(tip[1] - 16)} L{F(tip[0] + 13)} {F(tip[1] - 13)} Z" fill="#2a2a2a"/>')
    tubo(z, (tip[0] + 29, tip[1] - 42), L, 16, 16, mat("#f0c030", "#ffe070", "#a07a10"), borde=True)
    z(f'<path d="M{F(L[0] - 12)} {F(L[1] + 6)} L{F(L[0] + 20)} {F(L[1] - 60)} L{F(L[0] + 44)} {F(L[1] - 48)} L{F(L[0] + 12)} {F(L[1] + 18)} Z" fill="#e88a9a"/>')
    z.guardar(textura=True)
    return _a(n)


# =========================================================================== 02 · los mosquitos te eligen por el olor
def _mosq(z, x, y, s=1.0, ala="a", lleno=False, mira=-1, op=1.0, posado=False):
    """Mosquito tigre de lado, cabeza hacia `mira` (−1 izquierda). Patas largas con anillos blancos, abdomen rayado."""
    z(f'<g transform="translate({F(x)} {F(y)}) scale({F(s * -mira)} {F(s)})" opacity="{op}">')
    # alas (detrás)
    ang = -38 if ala == "a" else 8
    for k, a in enumerate((ang, ang + 12)):
        z(f'<g transform="rotate({a} -10 -30)"><path d="M-10 -30 Q90 -110 250 -86 Q150 -40 -10 -30 Z" fill="#dff2ff" opacity="{0.45 - k * 0.15:.2f}" stroke="#9fc4dc" stroke-width="2"/>'
          f'<path d="M0 -34 Q120 -84 230 -86 M10 -32 Q120 -64 200 -72" stroke="#9fc4dc" stroke-width="1.5" fill="none" opacity="0.6"/></g>')
    # patas
    if posado:   # de pie: rodillas altas y las puntas en la línea y=190
        for (p0, kn, tp) in (((-40, 10), (-120, -50), (-175, 190)), ((-10, 14), (10, -60), (30, 190)), ((20, 12), (170, -70), (255, 190))):
            z(f'<path d="M{p0[0]} {p0[1]} L{kn[0]} {kn[1]} L{tp[0]} {tp[1]}" stroke="#1a1a20" stroke-width="5" fill="none" stroke-linejoin="round"/>')
            for t in (0.3, 0.55, 0.8):
                q = (kn[0] + (tp[0] - kn[0]) * t, kn[1] + (tp[1] - kn[1]) * t)
                z(f'<circle cx="{F(q[0])}" cy="{F(q[1])}" r="4.5" fill="#f4f4f4"/>')
    else:
        for k, (ax, a1, a2, L1, L2) in enumerate(((-40, 120, 60, 110, 170), (-10, 150, 100, 120, 190), (20, 200, 150, 130, 220))):
            p0 = (ax, 10)
            r1, r2 = math.radians(a1), math.radians(a2)
            p1 = (p0[0] + math.cos(r1) * L1, p0[1] + math.sin(r1) * L1)
            p2 = (p1[0] + math.cos(r2) * L2, p1[1] + math.sin(r2) * L2)
            z(f'<path d="M{F(p0[0])} {F(p0[1])} L{F(p1[0])} {F(p1[1])} L{F(p2[0])} {F(p2[1])}" stroke="#1a1a20" stroke-width="5" fill="none" stroke-linejoin="round"/>')
            for t in (0.3, 0.55, 0.8):
                q = (p1[0] + (p2[0] - p1[0]) * t, p1[1] + (p2[1] - p1[1]) * t)
                z(f'<circle cx="{F(q[0])}" cy="{F(q[1])}" r="4.5" fill="#f4f4f4"/>')
    # abdomen
    ab = "M30 0 Q120 -30 230 10 Q250 30 230 44 Q120 56 30 26 Z"
    col = z.lin((0, -20), (0, 50), [(0, "#7a1a1a" if lleno else "#3a3a44"), (1, "#3a0808" if lleno else "#101014")])
    z(f'<path d="{ab}" fill="{col}"/>')
    for k in range(5):
        x0 = 60 + k * 34
        z(f'<path d="M{x0} {-8 - k} Q{x0 + 6} 16 {x0 - 2} {36 - k * 1.5:.1f}" stroke="#f4f4f4" stroke-width="6" fill="none" opacity="0.9"/>')
    if lleno:
        z('<ellipse cx="140" cy="10" rx="70" ry="16" fill="#ff6060" opacity="0.5"/>')
    # tórax con la lira blanca
    z(f'<ellipse cx="0" cy="0" rx="48" ry="40" fill="{z.rad((-12, -14), 50, [(0, "#4a4a54"), (1, "#121216")])}"/>',
      '<path d="M-22 -26 Q-8 0 -20 26 M10 -30 Q-2 0 10 28" stroke="#f4f4f4" stroke-width="5" fill="none"/>',
      '<path d="M-6 -34 L-6 30" stroke="#f4f4f4" stroke-width="3"/>')
    # cabeza, ojo, antenas, palpos y probóscide
    z(f'<circle cx="-58" cy="-2" r="24" fill="{z.rad((-64, -10), 26, [(0, "#3a3a44"), (1, "#0a0a0e")])}"/>',
      '<circle cx="-62" cy="-6" r="13" fill="#2a1a2a"/><circle cx="-66" cy="-10" r="4" fill="#ffffff" opacity="0.8"/>',
      '<path d="M-74 -14 Q-110 -60 -130 -90 M-70 -18 Q-96 -70 -100 -104" stroke="#1a1a20" stroke-width="3" fill="none"/>',
      f'<path d="M-80 4 L{"-150 215" if posado else "-210 54"}" stroke="#1a1a20" stroke-width="5" stroke-linecap="round"/>',
      '<path d="M-80 0 L-140 22" stroke="#1a1a20" stroke-width="7" stroke-linecap="round"/><path d="M-140 22 L-150 26" stroke="#f4f4f4" stroke-width="7" stroke-linecap="round"/>')
    z("</g>")


def mosquito(n, ala="a", lleno=False):
    """Mosquito tigre de lado (1000×700), mirando a la izquierda; a/b: alas arriba/abajo para el vuelo. `lleno`: abdomen con sangre."""
    z = Lz(n, 1000, 700, **SALA)
    _mosq(z, 560, 300, 1.55, ala, lleno)
    z.guardar(textura=True)
    return _a(n)


def mosquito_pica(n="mosquito_pica", lleno=False):
    """Mosquito posado en la piel (1000×800), con la probóscide clavada; abajo, la piel. `lleno`: el abdomen se hincha de sangre."""
    z = Lz(n, 1000, 800, **SALA)
    sup = 600
    z(f'<path d="M0 {sup} Q500 {sup - 14} 1000 {sup} L1000 800 L0 800 Z" fill="{z.lin((0, sup), (0, 800), [(0, "#f2c4a4"), (0.25, "#e8a888"), (1, "#c87868")])}"/>')
    r = random.Random(3)
    for _ in range(40):
        x = r.uniform(0, 1000)
        z(f'<path d="M{F(x)} {F(sup - 4 + r.uniform(-4, 4))} l{F(r.uniform(4, 10))} {F(r.uniform(-12, -6))}" stroke="#b07058" stroke-width="2" opacity="0.6"/>')
    x, y, s = 560, sup - 190 * 1.3, 1.3
    _mosq(z, x, y, s, "b", lleno, posado=True)
    tip = (x - 150 * s, y + 215 * s)
    z(f'<circle cx="{F(tip[0])}" cy="{F(tip[1])}" r="18" fill="#d8302a" opacity="{0.75 if lleno else 0.45}"/>',
      f'<ellipse cx="{F(tip[0])}" cy="{F(sup - 2)}" rx="60" ry="10" fill="#ff8a7a" opacity="0.35"/>')
    z.guardar(textura=True)
    return _a(n)


def mol_co2(n="mol_co2"):
    """Molécula de dióxido de carbono O=C=O (560×240)."""
    z = Lz(n, 560, 240, **FRIO)
    z('<path d="M120 120 L440 120" stroke="#e8e8e8" stroke-width="20"/>')
    for x, r, c1, c2 in ((110, 84, "#ff9a8a", "#c8302a"), (450, 84, "#ff9a8a", "#c8302a"), (280, 96, "#8a8a92", "#2a2a30")):
        z(f'<circle cx="{x}" cy="120" r="{r}" fill="{z.rad((x - r * 0.35, 120 - r * 0.35), r * 1.3, [(0, c1), (1, c2)])}"/>',
          f'<ellipse cx="{F(x - r * 0.35)}" cy="{F(120 - r * 0.45)}" rx="{F(r * 0.3)}" ry="{F(r * 0.16)}" fill="#ffffff" opacity="0.55"/>')
    z.guardar(textura=False)
    return _a(n)


def mol_acido(n="mol_acido"):
    """Ácido carboxílico (900×380): cadena de carbonos en zigzag (gris) que acaba en el grupo ácido (dos oxígenos rojos y un hidrógeno)."""
    z = Lz(n, 900, 380, **FRIO)
    pts = [(80 + k * 100, 230 if k % 2 == 0 else 150) for k in range(7)]
    o1, o2, h = (pts[-1][0] + 70, pts[-1][1] + 110), (pts[-1][0] + 110, pts[-1][1] - 40), (pts[-1][0] + 180, pts[-1][1] - 20)
    z(f'<path d="{_pl(pts)}" stroke="#d8d8d8" stroke-width="16" fill="none" stroke-linejoin="round"/>',
      f'<path d="M{pts[-1][0]} {pts[-1][1]} L{o1[0]} {o1[1]} M{pts[-1][0]} {pts[-1][1]} L{o2[0]} {o2[1]} L{h[0]} {h[1]}" stroke="#d8d8d8" stroke-width="16"/>',
      f'<path d="M{pts[-1][0] + 14} {pts[-1][1] + 4} L{o1[0] + 14} {o1[1] - 4}" stroke="#d8d8d8" stroke-width="8"/>')
    for (x, y) in pts:
        z(f'<circle cx="{x}" cy="{y}" r="40" fill="{z.rad((x - 14, y - 14), 52, [(0, "#8a8a92"), (1, "#22222a")])}"/>')
    for (x, y), r, c1, c2 in ((o1, 44, "#ff9a8a", "#c8302a"), (o2, 44, "#ff9a8a", "#c8302a"), (h, 28, "#ffffff", "#b8c0c8")):
        z(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{z.rad((x - r * 0.35, y - r * 0.35), r * 1.3, [(0, c1), (1, c2)])}"/>')
    z(f'<ellipse cx="{F(o1[0] + 20)}" cy="{F(o1[1] - 10)}" rx="150" ry="120" fill="{z.rad((o1[0] + 20, o1[1] - 10), 160, [(0, "#ff3df2", 0.0), (0.7, "#ff3df2", 0.0), (1, "#ff3df2", 0)])}"/>')
    z.guardar(textura=False)
    return _a(n)


def bacteria(n="bacteria", col=("#7ad86a", "#2a7a3a")):
    """Bacteria de la piel en forma de bastón con flagelos (420×220)."""
    z = Lz(n, 420, 220, **SALA)
    z(f'<path d="M60 110 Q40 60 90 60 L320 60 Q380 60 370 110 Q380 160 320 160 L90 160 Q40 160 60 110 Z" fill="{z.lin((0, 60), (0, 160), [(0, col[0]), (1, col[1])])}"/>',
      '<path d="M100 80 L300 80" stroke="#ffffff" stroke-width="10" opacity="0.35" stroke-linecap="round"/>')
    for k in range(5):
        x = 100 + k * 50
        z(f'<ellipse cx="{x}" cy="{110 + (k % 2) * 14 - 7}" rx="12" ry="8" fill="{col[1]}" opacity="0.6"/>')
    z(f'<path d="M370 100 Q400 70 410 100 Q420 130 400 140 M50 120 Q20 150 12 120 Q4 90 20 80" stroke="{col[1]}" stroke-width="4" fill="none"/>')
    z.guardar(textura=True)
    return _a(n)


def iman(n="iman"):
    """Imán de herradura rojo con las puntas plateadas (520×560), las puntas abajo."""
    z = Lz(n, 520, 560, **SALA)
    rojo = mat("#c8302a", "#ff7060", "#6a1010")
    z(f'<path d="M70 360 L70 230 A190 190 0 0 1 450 230 L450 360 L330 360 L330 230 A70 70 0 0 0 190 230 L190 360 Z" fill="{z.lin((70, 0), (450, 0), [(0, rojo["l"]), (0.5, rojo["b"]), (1, rojo["s"])])}"/>',
      '<path d="M100 340 L100 232 A160 160 0 0 1 200 96" stroke="#ffffff" stroke-width="12" fill="none" opacity="0.35" stroke-linecap="round"/>')
    for x in (70, 330):
        z(f'<rect x="{x}" y="360" width="120" height="120" fill="{z.lin((x, 0), (x + 120, 0), [(0, "#f4f6f8"), (0.5, "#b8c0c8"), (1, "#6a7078")])}"/>')
    z.guardar(textura=True)
    return _a(n)


def brazo_media(n="brazo_media", media=True):
    """Antebrazo tumbado (1300×520) con la mano a la derecha; `media`: una media de nailon translúcida lo cubre."""
    z = Lz(n, 1300, 520, **SALA)
    W, u = (900, 270), 600
    tubo(z, (-40, 280), W, 120, 92, mat(PIEL2["b"], PIEL2["l"], PIEL2["s"]), bul=0.05)
    mano_plana(z, W, 90, u, PIEL2, dedos=(1, 1, 1, 1), dorso=True, pulgar=-1, abre=4)
    if media:
        d = "M-20 150 Q400 140 880 170 Q920 270 880 370 Q400 410 -20 410 Z"
        z(f'<path d="{d}" fill="#c89a68" opacity="0.62"/>')
        cl = z.clip(d)
        z(f'<g clip-path="{cl}">')
        for k in range(-20, 120):
            x = k * 12
            z(f'<path d="M{x} 130 L{x + 60} 430 M{x + 60} 130 L{x} 430" stroke="#6a4a28" stroke-width="1.4" opacity="0.45"/>')
        z('</g>', '<path d="M880 170 Q920 270 880 370" stroke="#6a4a30" stroke-width="8" fill="none" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def trozo_media(n="trozo_media"):
    """Trozo de media de nailon cortado (460×300), arrugado y translúcido."""
    z = Lz(n, 460, 300, **SALA)
    d = "M40 80 Q120 40 230 70 Q340 30 420 80 Q440 150 410 230 Q300 270 220 240 Q120 270 50 230 Q20 150 40 80 Z"
    z(f'<path d="{d}" fill="{z.lin((0, 40), (0, 270), [(0, "#ecd2a8"), (1, "#b8966a")])}" opacity="0.85"/>')
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">')
    for k in range(-10, 60):
        x = k * 10
        z(f'<path d="M{x} 20 L{x + 50} 290" stroke="#7a5a38" stroke-width="1.3" opacity="0.4"/>')
    z('</g>', '<path d="M80 120 Q200 160 360 110 M90 190 Q230 210 380 180" stroke="#8a6a48" stroke-width="5" fill="none" opacity="0.4"/>')
    z.guardar(textura=True)
    return _a(n)


def caja_eleccion(n, fase="a"):
    """Caja de prueba de dos brazos (1000×820): a cada lado, una rejilla con un trozo de media. a: los mosquitos en el centro ·
    b: casi todos vuelan al lado izquierdo (el del «imán»)."""
    z = Lz(n, 1000, 820, **SALA)
    sombra_suelo(z, 500, 790, 460, op=0.3)
    vidrio = "M80 300 L920 300 L920 760 L80 760 Z"
    z(f'<path d="{vidrio}" fill="#cfefff" opacity="0.18" stroke="#e8f8ff" stroke-width="6"/>')
    for x in (80, 760):   # dos brazos con rejilla
        z(f'<rect x="{x}" y="80" width="160" height="220" fill="#cfefff" opacity="0.15" stroke="#e8f8ff" stroke-width="6"/>',
          f'<rect x="{x + 15}" y="60" width="130" height="40" rx="8" fill="#8a9098"/>')
        for k in range(8):
            z(f'<path d="M{x + 18 + k * 18} 104 L{x + 18 + k * 18} 150 M{x + 14} {110 + k * 5} L{x + 146} {110 + k * 5}" stroke="#a0a8b0" stroke-width="2" opacity="0.6"/>')
        z(f'<path d="M{x + 30} 120 Q{x + 80} 100 {x + 130} 125 Q{x + 120} 150 {x + 80} 148 Q{x + 40} 150 {x + 30} 120 Z" fill="#d8b890" opacity="0.85"/>')
    r = random.Random(9)
    for k in range(14):
        if fase == "a":
            x, y = r.uniform(330, 670), r.uniform(420, 700)
        else:
            x, y = (r.uniform(110, 220), r.uniform(150, 420)) if k < 11 else (r.uniform(780, 900), r.uniform(250, 420))
        _mosq(z, x, y, 0.16, "a" if k % 2 else "b", mira=r.choice((-1, 1)))
    z('<path d="M90 310 L90 740" stroke="#ffffff" stroke-width="8" opacity="0.4"/>')
    z.guardar(textura=False)
    return _a(n)


def termica(n="termica"):
    """Busto en imagen térmica (800×1000): la cabeza y el cuello calientes (blanco-amarillo), los hombros rojos y el borde morado."""
    z = Lz(n, 800, 1000, **SALA)
    pal = [(0, "#fffbe0"), (0.25, "#ffe040"), (0.5, "#ff7a1a"), (0.75, "#d0206a"), (1, "#40106a")]
    z(f'<path d="M60 1000 Q80 760 260 700 Q330 680 340 640 L460 640 Q470 680 540 700 Q720 760 740 1000 Z" fill="{z.rad((400, 820), 420, pal)}"/>',
      f'<rect x="330" y="540" width="140" height="160" rx="40" fill="{z.rad((400, 600), 120, pal[:4])}"/>',
      f'<ellipse cx="400" cy="380" rx="200" ry="250" fill="{z.rad((400, 400), 260, pal)}"/>',
      f'<ellipse cx="330" cy="370" rx="40" ry="24" fill="#fffbe0" opacity="0.8"/><ellipse cx="470" cy="370" rx="40" ry="24" fill="#fffbe0" opacity="0.8"/>',
      f'<ellipse cx="400" cy="500" rx="60" ry="26" fill="#fffbe0" opacity="0.7"/>')
    z.guardar(textura=True)
    return _a(n)


def huevos(n="huevos"):
    """Puñado de huevos de mosquito (500×300): granitos negros alargados con brillo."""
    z = Lz(n, 500, 300, **SALA)
    r = random.Random(4)
    for _ in range(46):
        x, y, a = r.uniform(70, 430), r.uniform(80, 230), r.uniform(-60, 60)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="22" ry="8" fill="#16161c" transform="rotate({F(a)} {F(x)} {F(y)})"/>',
          f'<ellipse cx="{F(x - 5)}" cy="{F(y - 3)}" rx="7" ry="2.5" fill="#ffffff" opacity="0.45" transform="rotate({F(a)} {F(x)} {F(y)})"/>')
    z.guardar(textura=True)
    return _a(n)


def gota_sangre(n="gota_sangre"):
    """Gota de sangre (320×440)."""
    z = Lz(n, 320, 440, **SALA)
    z(f'<path d="M160 20 Q260 200 270 280 Q280 420 160 420 Q40 420 50 280 Q60 200 160 20 Z" fill="{z.rad((130, 260), 220, [(0, "#ff5a50"), (0.6, "#c8141a"), (1, "#6a0408")])}"/>',
      '<ellipse cx="115" cy="270" rx="26" ry="50" fill="#ffffff" opacity="0.45" transform="rotate(15 115 270)"/>')
    z.guardar(textura=False)
    return _a(n)


# =========================================================================== 03 · la primera webcam vigilaba una cafetera
def cafetera(n, nivel=1.0, luz_on=True):
    """Cafetera de goteo genérica de los años ochenta (700×920), de frente: torre negra con depósito, filtro arriba, placa
    caliente y jarra de cristal. `nivel`: café en la jarra de 0 a 1. Sin letras ni marcas."""
    z = Lz(n, 700, 920, **SALA)
    sombra_suelo(z, 350, 895, 300, op=0.4)
    neg = mat("#2a2a30", "#5a5a66", "#0e0e12")
    # base y placa
    z(f'<rect x="70" y="800" width="560" height="90" rx="22" fill="{z.lin((0, 800), (0, 890), [(0, neg["l"]), (1, neg["s"])])}"/>',
      '<ellipse cx="350" cy="802" rx="210" ry="22" fill="#5a5a62"/>')
    # torre trasera
    z(f'<rect x="440" y="60" width="200" height="760" rx="26" fill="{z.lin((440, 0), (640, 0), [(0, neg["l"]), (0.4, neg["b"]), (1, neg["s"])])}"/>',
      '<rect x="470" y="130" width="60" height="520" rx="12" fill="#7ab8d8" opacity="0.35"/>',
      f'<circle cx="590" cy="850" r="16" fill="{"#ff4030" if luz_on else "#4a1a18"}"/>')
    if luz_on:
        z('<circle cx="590" cy="850" r="34" fill="#ff4030" opacity="0.3"/>')
    # cabezal con el filtro
    z(f'<path d="M60 60 L640 60 L640 200 L500 200 L470 300 L230 300 L200 200 L60 200 Z" fill="{z.lin((0, 60), (0, 300), [(0, neg["l"]), (0.5, neg["b"]), (1, neg["s"])])}"/>',
      '<path d="M80 80 L620 80" stroke="#8a8a96" stroke-width="6" opacity="0.6"/>')
    # jarra de cristal
    jar = "M170 400 Q160 340 230 330 L470 330 Q540 340 530 400 L540 720 Q540 790 470 796 L230 796 Q160 790 160 720 Z"
    z(f'<path d="{jar}" fill="#dff2ff" opacity="0.22" stroke="#e8f8ff" stroke-width="6"/>')
    if nivel > 0.02:
        top = 790 - nivel * 400
        cl = z.clip(jar)
        z(f'<g clip-path="{cl}"><rect x="150" y="{F(top)}" width="400" height="{F(800 - top)}" fill="{z.lin((0, top), (0, 800), [(0, "#6a3a1a"), (0.15, "#3a1a08"), (1, "#1a0804")])}"/>'
          f'<ellipse cx="350" cy="{F(top)}" rx="190" ry="14" fill="#8a5a2a" opacity="0.8"/></g>')
    else:
        z('<ellipse cx="350" cy="784" rx="150" ry="10" fill="#3a1a08" opacity="0.7"/>')
    # asa y tapa
    z('<path d="M530 420 Q640 430 640 560 Q640 680 536 690" stroke="#1a1a20" stroke-width="34" fill="none" stroke-linecap="round"/>',
      f'<path d="M160 312 L540 312 L540 346 L160 346 Z" fill="{z.lin((0, 312), (0, 346), [(0, "#5a5a66"), (1, "#1a1a20")])}"/>',
      '<path d="M200 380 Q190 560 205 740" stroke="#ffffff" stroke-width="14" opacity="0.4" fill="none" stroke-linecap="round"/>',
      '<path d="M480 400 L486 520" stroke="#ffffff" stroke-width="6" opacity="0.3"/>')
    z.guardar(textura=True)
    return _a(n)


def camara_91(n, on=True):
    """Cámara de vídeo de 1991, de caja gris (900×620), vista de tres cuartos con el objetivo a la izquierda, sobre una pinza;
    cable por detrás. `on`: piloto rojo encendido."""
    z = Lz(n, 900, 620, **SALA)
    gris = mat("#8a8e96", "#c8ccd4", "#3a3e46")
    # pinza y pie
    z(f'<path d="M420 430 L470 430 L490 600 L400 600 Z" fill="{z.lin((400, 0), (490, 0), [(0, "#5a5e66"), (1, "#22252a")])}"/>',
      '<rect x="330" y="580" width="240" height="30" rx="10" fill="#2a2d32"/>')
    # cable
    z('<path d="M800 300 Q900 340 870 460 Q850 560 900 620" stroke="#1a1a1e" stroke-width="16" fill="none"/>')
    # cuerpo
    z(f'<path d="M300 170 L790 170 L820 200 L820 410 L790 440 L300 440 Z" fill="{z.lin((0, 170), (0, 440), [(0, gris["l"]), (0.4, gris["b"]), (1, gris["s"])])}"/>',
      f'<path d="M300 170 L340 130 L830 130 L790 170 Z" fill="{gris["l"]}"/>',
      f'<path d="M790 170 L830 130 L860 160 L860 380 L820 410 L820 200 Z" fill="{gris["s"]}"/>')
    for k in range(6):
        z(f'<path d="M{620 + k * 24} 200 L{620 + k * 24} 400" stroke="#5a5e66" stroke-width="6" opacity="0.6"/>')
    # objetivo
    z(f'<rect x="150" y="200" width="160" height="210" rx="16" fill="{z.lin((0, 200), (0, 410), [(0, "#4a4e56"), (1, "#16181c")])}"/>',
      f'<ellipse cx="150" cy="305" rx="70" ry="108" fill="{z.rad((140, 290), 110, [(0, "#2a3a5a"), (0.6, "#0a0e18"), (1, "#000000")])}" stroke="#3a3e46" stroke-width="12"/>',
      '<ellipse cx="128" cy="268" rx="22" ry="34" fill="#9fc4ff" opacity="0.55"/>',
      '<ellipse cx="150" cy="305" rx="34" ry="54" fill="none" stroke="#2a4a8a" stroke-width="4" opacity="0.7"/>')
    z(f'<circle cx="760" cy="215" r="14" fill="{"#ff3020" if on else "#4a1a18"}"/>')
    if on:
        z('<circle cx="760" cy="215" r="34" fill="#ff3020" opacity="0.35"/>')
    z.guardar(textura=True)
    return _a(n)


def _jarra_pix(N, nivel):
    """Cuadrícula N×N de grises con la cafetera (para la imagen diminuta en blanco y negro)."""
    g = []
    r = random.Random(N * 7 + int(nivel * 10))
    for j in range(N):
        fila = []
        for i in range(N):
            x, y = (i + 0.5) / N, (j + 0.5) / N
            v = 0.62 + 0.12 * (1 - y) + r.uniform(-0.05, 0.05)    # pared
            if y > 0.86:
                v = 0.35 + r.uniform(-0.04, 0.04)                 # mesa
            if 0.24 < x < 0.76 and 0.36 < y < 0.9:                # jarra
                v = 0.78 + r.uniform(-0.04, 0.04)
                if y > 0.9 - nivel * 0.5:
                    v = 0.12 + r.uniform(-0.03, 0.03)               # café
                if 0.3 < x < 0.36:
                    v = 0.92
            if 0.76 < x < 0.86 and 0.45 < y < 0.75 and not (0.79 < x < 0.83 and 0.5 < y < 0.7):
                v = 0.15                                          # asa
            if 0.18 < x < 0.9 and 0.12 < y < 0.32:
                v = 0.2 + r.uniform(-0.03, 0.03)                  # cabezal
            fila.append(max(0, min(1, v)))
        g.append(fila)
    return g


def _pix_svg(x0, y0, w, h, N, nivel, rejilla=False):
    s = ""
    g = _jarra_pix(N, nivel)
    cw, ch = w / N, h / N
    for j in range(N):
        for i in range(N):
            c = int(g[j][i] * 255)
            s += f'<rect x="{F(x0 + i * cw)}" y="{F(y0 + j * ch)}" width="{F(cw + 0.6)}" height="{F(ch + 0.6)}" fill="rgb({c},{c},{c})"/>'
    if rejilla:
        for k in range(N + 1):
            s += (f'<path d="M{F(x0 + k * cw)} {F(y0)} L{F(x0 + k * cw)} {F(y0 + h)}" stroke="#000" stroke-width="1.5" opacity="0.35"/>'
                  f'<path d="M{F(x0)} {F(y0 + k * ch)} L{F(x0 + w)} {F(y0 + k * ch)}" stroke="#000" stroke-width="1.5" opacity="0.35"/>')
    return s


def monitor_91(n, nivel=1.0):
    """Monitor de tubo beis de 1991 (900×820) con teclado: en la pantalla, una ventana con la imagen diminuta en blanco y negro
    de la cafetera (`nivel` de café). Sin letras."""
    z = Lz(n, 900, 820, **SALA)
    sombra_suelo(z, 450, 800, 400, op=0.35)
    beis = mat("#d8d0b8", "#f2ecd8", "#9a907a")
    z(f'<path d="M240 560 L660 560 L700 640 L200 640 Z" fill="{z.lin((0, 560), (0, 640), [(0, beis["b"]), (1, beis["s"])])}"/>',
      f'<rect x="90" y="40" width="720" height="540" rx="34" fill="{z.lin((90, 0), (810, 0), [(0, beis["l"]), (0.5, beis["b"]), (1, beis["s"])])}"/>',
      f'<rect x="140" y="85" width="620" height="440" rx="40" fill="{z.rad((400, 260), 420, [(0, "#2a3a3a"), (1, "#0a1212")])}"/>')
    # ventana con la imagen
    z('<rect x="300" y="150" width="300" height="320" fill="#c8c8c8"/>', '<rect x="300" y="150" width="300" height="28" fill="#6a6a8a"/>',
      '<rect x="306" y="156" width="16" height="16" fill="#c8c8c8"/>')
    z(_pix_svg(312, 188, 276, 272, 24, nivel))
    z('<rect x="140" y="85" width="620" height="440" rx="40" fill="none" stroke="#000" stroke-width="10" opacity="0.4"/>',
      '<path d="M170 120 Q300 96 420 104" stroke="#ffffff" stroke-width="12" opacity="0.18" fill="none" stroke-linecap="round"/>',
      '<circle cx="740" cy="555" r="8" fill="#5dff8a"/>')
    # teclado
    z(f'<path d="M120 690 L780 690 L830 790 L70 790 Z" fill="{z.lin((0, 690), (0, 790), [(0, beis["l"]), (1, beis["s"])])}"/>')
    for j in range(4):
        for i in range(18):
            x = 110 + i * 38 + j * 8
            z(f'<rect x="{x}" y="{700 + j * 22}" width="30" height="16" rx="3" fill="#ece6d2" stroke="#9a907a" stroke-width="1.5"/>')
    z.guardar(textura=True)
    return _a(n)


def pixeles(n="pixeles"):
    """La imagen de la cafetera de cerca (900×900): cuadros grises grandes con la rejilla de píxeles."""
    z = Lz(n, 900, 900, **SALA)
    z(_pix_svg(0, 0, 900, 900, 16, 0.7, rejilla=True))
    z.guardar(textura=False)
    return _a(n)


def mazo(n="mazo"):
    """Mazo de subasta de madera con su taco (640×420)."""
    z = Lz(n, 640, 420, **SALA)
    sombra_suelo(z, 300, 395, 240, op=0.4)
    mad = mat("#8a4a1e", "#c8823e", "#3a1a06")
    z(f'<ellipse cx="300" cy="360" rx="170" ry="36" fill="{z.lin((0, 330), (0, 400), [(0, mad["l"]), (1, mad["s"])])}"/>',
      f'<rect x="130" y="330" width="340" height="30" fill="{mad["b"]}"/>', f'<ellipse cx="300" cy="330" rx="170" ry="36" fill="{mad["l"]}"/>')
    tubo(z, (250, 200), (600, 70), 16, 18, mad)
    tubo(z, (180, 110), (300, 300), 64, 64, mad)
    z('<path d="M196 150 L262 260" stroke="#3a1a06" stroke-width="8" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def visor(n="visor"):
    """Marco de visor de cámara (1080×1920, transparente): esquinas blancas y un punto rojo de grabación arriba a la izquierda."""
    z = Lz(n, 1080, 1920, **SALA)
    for (x, y, sx, sy) in ((90, 470, 1, 1), (990, 470, -1, 1), (90, 1430, 1, -1), (990, 1430, -1, -1)):
        z(f'<path d="M{x} {y + sy * 120} L{x} {y} L{x + sx * 120} {y}" stroke="#ffffff" stroke-width="12" fill="none" opacity="0.9"/>')
    z('<circle cx="170" cy="550" r="24" fill="#ff3020"/>', '<path d="M520 950 L560 950 M540 930 L540 970" stroke="#ffffff" stroke-width="5" opacity="0.6"/>')
    z.guardar(textura=False)
    return _a(n)


INV1 = _pj(nombre="inv1", peinado="corto", pelo="#3a2618", barba="#3a2618", top=mat("#5a6a8a", "#8a9ab8", "#2a3448"), prenda="jersey",
           pant=mat("#4a4038"), edad=30, piel=PIEL)
INV2 = _pj(nombre="inv2", fem=True, peinado="melena", pelo="#6a3a1a", top=mat("#8a3a4a", "#c06a7a", "#4a1a24"), prenda="jersey",
           pant=mat("#3a3f4a"), edad=28, piel=PIEL4, iris="#3d5a6a")


def bg_lab_91(L, sem=1501):
    """Laboratorio de informática de 1991: pared beis, fluorescentes en el techo, ventana gris, mesas con monitores de tubo y
    torres; moqueta gris azulada. Suelo a y≈1460."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#cfc6ae"), (0.6, "#b8ae94"), (1, "#8a8270"))))
    L.add(f'<rect x="0" y="0" width="{w}" height="300" fill="{L.lg((0, "#e8e2d0"), (1, "#c8c0a8"))}"/>')
    for x in (160, 540, 920):   # fluorescentes
        L.add(f'<rect x="{x - 130}" y="120" width="260" height="34" rx="6" fill="#fbfbf0"/>', L.brillo(x, 150, 300, 90, "#fffbe0", 0.5))
    # ventana con cielo gris y edificios lejanos
    L.add('<rect x="600" y="430" width="400" height="460" fill="#8a96a2"/>', f'<rect x="600" y="430" width="400" height="460" fill="{L.lg((0, "#c8d0d8"), (1, "#8a96a2"))}"/>')
    for k in range(5):
        x = 610 + k * 80
        L.add(f'<rect x="{x}" y="{700 - (k % 3) * 60}" width="70" height="{190 + (k % 3) * 60}" fill="#6a727a" opacity="0.7"/>')
    L.add('<path d="M600 430 L1000 430 L1000 890 L600 890 Z M800 430 L800 890 M600 660 L1000 660" stroke="#e8e2d0" stroke-width="18" fill="none"/>')
    # tablón de corcho a la izquierda (sin letras)
    L.add('<rect x="80" y="470" width="380" height="300" fill="#b88a50" stroke="#6a4a28" stroke-width="12"/>')
    for k in range(7):
        x, y = r.uniform(110, 380), r.uniform(500, 690)
        L.add(f'<rect x="{x:.0f}" y="{y:.0f}" width="70" height="60" fill="{r.choice(("#f4f0e0", "#f8e890", "#d8ecf8"))}" transform="rotate({r.uniform(-8, 8):.1f} {x:.0f} {y:.0f})"/>',
              f'<circle cx="{x + 35:.0f}" cy="{y + 6:.0f}" r="6" fill="#d8302a"/>')
    # mesa larga con dos monitores de tubo
    L.add(f'<rect x="0" y="1180" width="{w}" height="40" fill="{L.lg((0, "#a88860"), (1, "#6a5030"))}"/>', '<rect x="0" y="1220" width="1080" height="240" fill="#4a4034" opacity="0.6"/>')
    for x in (230, 820):
        L.add(f'<rect x="{x - 170}" y="880" width="340" height="280" rx="20" fill="{L.lg((0, "#e8e0c8"), (1, "#a8a088"))}"/>',
              f'<rect x="{x - 140}" y="905" width="280" height="210" rx="18" fill="#1a2a2a"/>',
              f'<rect x="{x - 110}" y="930" width="220" height="150" fill="#2a4a3a" opacity="0.8"/>',
              f'<rect x="{x - 90}" y="1160" width="180" height="20" fill="#c8c0a8"/>')
        for j in range(5):
            L.add(f'<path d="M{x - 95} {950 + j * 24} L{x + r.uniform(0, 90):.0f} {950 + j * 24}" stroke="#5dff8a" stroke-width="6" opacity="0.6"/>')
    L.add(f'<rect x="0" y="1460" width="{w}" height="{h - 1460}" fill="{L.lg((0, "#6a7480"), (1, "#3a424a"))}"/>')
    L.add(L.polvo(60, 0, 300, w, 1400, "#fff8e0", 2.2, 0.4, sem + 1))
    L.add(L.oscuridad(540, 1000, 900, 1300, "#1a1410", 0.4, 0.0, 0.2))
    return {}


def bg_escalera(L, sem=1502):
    """Hueco de escalera de un edificio antiguo: tramos que suben en zigzag, barandilla de madera, pared beis y luz de
    ventana alta. Rellano (suelo) a y≈1500."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#d8ceb4"), (1, "#9a9078"))))
    L.add('<rect x="380" y="140" width="320" height="300" fill="#e8f0f8"/>', '<path d="M380 140 L700 140 L700 440 L380 440 Z M540 140 L540 440 M380 290 L700 290" stroke="#f4eee0" stroke-width="14" fill="none"/>',
          L.brillo(540, 300, 420, 340, "#fffbe8", 0.5))
    for k, (x0, y0, dx) in enumerate(((60, 1500, 1), (1020, 1100, -1), (60, 700, 1))):
        for s in range(12):   # peldaños
            x = x0 + dx * s * 78
            y = y0 - s * 34
            L.add(f'<rect x="{min(x, x + dx * 78):.0f}" y="{y - 34:.0f}" width="80" height="{y0 - y + 34 + 40:.0f}" fill="{"#8a7a62" if s % 2 else "#9a8a70"}"/>',
                  f'<rect x="{min(x, x + dx * 78):.0f}" y="{y - 34:.0f}" width="80" height="8" fill="#c8b894"/>')
        # barandilla
        xa, xb = x0, x0 + dx * 12 * 78
        L.add(f'<path d="M{xa} {y0 - 180} L{xb} {y0 - 12 * 34 - 180}" stroke="#5a3a1a" stroke-width="16"/>')
        for s in range(0, 13, 2):
            x = x0 + dx * s * 78
            L.add(f'<path d="M{x} {y0 - s * 34 - 180} L{x} {y0 - s * 34 - 34}" stroke="#6a4a2a" stroke-width="6"/>')
    L.add(f'<rect x="0" y="1500" width="{w}" height="{h - 1500}" fill="{L.lg((0, "#7a6a54"), (1, "#3a3024"))}"/>')
    L.add(L.oscuridad(540, 900, 800, 1300, "#1a1410", 0.45, 0.0, 0.2))
    return {}


def bg_universidad(L, sem=1503):
    """Universidad antigua genérica (dibujo propio, no un edificio concreto): patio de césped, fachada de piedra clara con
    torrecillas, ventanas ojivales y cielo gris de invierno. Suelo a y≈1450."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#8a9aaa"), (0.6, "#c8d0d6"), (1, "#e0e4e6"))))
    for _ in range(6):
        L.add(L.brillo(r.uniform(0, w), r.uniform(80, 500), r.uniform(200, 360), r.uniform(60, 110), "#eef2f4", 0.5))
    piedra = L.lg((0, "#e0d2b0"), (1, "#a8946c"))
    L.add(f'<rect x="0" y="620" width="{w}" height="840" fill="{piedra}"/>')
    for x in (90, 990):   # torrecillas
        L.add(f'<rect x="{x - 70}" y="420" width="140" height="1040" fill="{piedra}"/>',
              f'<path d="M{x - 80} 420 L{x - 80} 380 L{x - 50} 380 L{x - 50} 400 L{x - 15} 400 L{x - 15} 380 L{x + 15} 380 L{x + 15} 400 L{x + 50} 400 L{x + 50} 380 L{x + 80} 380 L{x + 80} 420 Z" fill="#c8b48c"/>')
    for k in range(5):   # almenas del cuerpo
        L.add(f'<rect x="{180 + k * 160}" y="590" width="80" height="40" fill="#c8b48c"/>')
    for fila, y in enumerate((700, 1020)):
        for k in range(5):
            x = 230 + k * 155
            L.add(f'<path d="M{x - 45} {y + 220} L{x - 45} {y + 60} Q{x} {y - 20} {x + 45} {y + 60} L{x + 45} {y + 220} Z" fill="{L.lg((0, "#3a4a5a"), (1, "#1a2228"))}"/>',
                  f'<path d="M{x} {y + 20} L{x} {y + 220} M{x - 45} {y + 130} L{x + 45} {y + 130}" stroke="#c8b48c" stroke-width="6"/>')
    # puerta central
    L.add('<path d="M460 1460 L460 1300 Q540 1210 620 1300 L620 1460 Z" fill="#3a2414"/>')
    for k in range(30):   # sillares
        y = 640 + k * 28
        L.add(f'<path d="M0 {y} L{w} {y}" stroke="#a8946c" stroke-width="1.5" opacity="0.35"/>')
    L.add(f'<rect x="0" y="1450" width="{w}" height="{h - 1450}" fill="{L.lg((0, "#6a8a4a"), (1, "#3a5a2a"))}"/>')
    for _ in range(140):
        x, y = r.uniform(0, w), r.uniform(1460, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(-4, 4):.1f} -{r.uniform(10, 22):.0f}" stroke="#8aaa5a" stroke-width="3" opacity="0.6"/>')
    L.add(L.bruma(1440, 120, "#e0e4e6", 0.3))
    return {}


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # fondos de los bancos del 2026-12-09 y 2026-12-10 (cargados por ruta; con nombre propio para no chocar)
    if not os.path.exists(os.path.join(dirsvg, "bg_lab_1209d.svg")):
        prest = (("ilus_1210c", "2026-12-10-banco-c", "bg_rayosx", "bg_rayosx"), ("ilus_1209e", "2026-12-09-banco-e", "bg_musculo", "bg_musculo"),
                 ("ilus_1209m", "2026-12-09-banco-m", "bg_cuerpo", "bg_cuerpo"), ("ilus_1209c", "2026-12-09-banco-c", "bg_salon", "bg_salon_1209c"),
                 ("ilus_1209h", "2026-12-09-banco-h", "bg_campo_noche", "bg_campo_noche"), ("ilus_1209j", "2026-12-09-banco-j", "bg_jardin", "bg_jardin_1209j"),
                 ("ilus_1209d", "2026-12-09-banco-d", "bg_laboratorio", "bg_lab_1209d"), ("ilus_1210i", "2026-12-10-banco-i", "bg_bosque_noche", "bg_bosque_noche"))
        mods = {}
        for i, (m, lote, f, nombre) in enumerate(prest):
            if m not in mods:
                mods[m] = _carga(m, lote)
            ilus.OUT = dirsvg
            L = IE.Lienzo(nombre, 1080, 1920, 9800 + i * 13)
            getattr(mods[m], f)(L)
            L.guardar(dirsvg, nombre)
    ilus.OUT = dirsvg
    # 01
    for f, dd in (("a", (1, 1, 1, 1)), ("b", (0, 1, 0, 1)), ("c", (1, 0, 1, 0))):
        mano_frente(f"mano_{f}", dd)
    rx_frente()
    for r_ in ("tendones", "huesos", "palma", "antebrazo"):
        rx_frente(f"rx_frente_{r_}", r_)
    for f in "abc":
        rx_lado(f"rx_lado_{f}", f)
    tunel_carpiano(); tunel_carpiano("tunel_carpiano_uno", True); dedo_corte()
    for f in "ab":
        marioneta(f"marioneta_{f}", f); toca_antebrazo(f"toca_antebrazo_{f}", f); lapiz(f"lapiz_{f}", f)
    # 02
    mosquito("mosquito_a", "a"); mosquito("mosquito_b", "b"); mosquito("mosquito_lleno", "a", True)
    mosquito_pica(); mosquito_pica("mosquito_pica_lleno", True)
    mol_co2(); mol_acido(); bacteria(); bacteria("bacteria_b", ("#c88ad8", "#6a2a8a")); iman(); brazo_media(); trozo_media()
    caja_eleccion("caja_a", "a"); caja_eleccion("caja_b", "b"); termica(); huevos(); gota_sangre()
    # 03
    for k, nv in ((100, 1.0), (60, 0.6), (25, 0.25), (0, 0.0)):
        cafetera(f"cafetera_{k}", nv)
    cafetera("cafetera_apagada", 0.0, False)
    camara_91("camara_91"); camara_91("camara_91_off", False)
    monitor_91("monitor_lleno", 0.8); monitor_91("monitor_vacio", 0.0); pixeles(); mazo(); visor()
    _a(busto("inv1_feliz", INV1, "sonrisa", luz=SALA)); _a(busto("inv1_triste", INV1, "cansado", luz=SALA))
    _a(busto("inv2_sorpresa", INV2, "sorpresa", luz=SALA)); _a(busto("inv2_feliz", INV2, "feliz_ojos", luz=SALA))
    fondos = ((bg_lab_91, "bg_lab_91"), (bg_escalera, "bg_escalera"), (bg_universidad, "bg_universidad"))
    for i, (f, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9950 + i * 13)
        f(L)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
