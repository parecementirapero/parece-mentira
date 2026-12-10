"""Ilustraciones del lote 2026-12-10-banco-g (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
el bergantín y el mar abierto del banco 2026-12-09-banco-l (cargado por ruta) y añade solo las piezas nuevas:
01 el corazón de hielo de Plutón · 02 los perros sí ven colores · 03 la Estatua de la Libertad era color cobre.
Uso: python3 ilus_1210g.py DIR_SVG"""
import importlib.util, math, os, random, re, sys

sys.dont_write_bytecode = True   # no dejar __pycache__ en las carpetas de otros lotes
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, _pj, mat, F, sombra_suelo, PIEL2, PIEL4, mix  # noqa: E402


def _carga(nombre, ruta):
    s = importlib.util.spec_from_file_location(nombre, os.path.join(RAIZ, *ruta))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


T03 = _carga("ilus_1203t", ("lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T25 = T03.T25

SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
DIA = dict(luz=(-0.5, -0.85), rim="#fff4dc")
SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _leer(n):
    return open(os.path.join(ilus.OUT, n + ".svg")).read()


def _filtrada(src, dst, filtro):
    """Copia de la pieza `src` con todo su dibujo pasado por un filtro SVG (como en banco-k)."""
    t = _leer(src)
    m = re.search(r"<svg[^>]*>", t)
    i = t.rfind("</svg>")
    t2 = t[:m.end()] + f'<defs><filter id="ff{dst}" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB">{filtro}</filter></defs>' \
        + f'<g filter="url(#ff{dst})">{t[m.end():i]}</g>' + t[i:]
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t2)
    return _a(dst)


GRIS = '<feColorMatrix type="saturate" values="0"/>'
# visión de perro (dicrómata, como un daltónico rojo-verde): el rojo y el verde se vuelven marrón-amarillo; el azul sigue azul
PERRO = ('<feColorMatrix type="matrix" values="0.367 0.861 -0.228 0 0  0.280 0.673 0.047 0 0  -0.012 0.043 0.969 0 0  0 0 0 1 0"/>'
         '<feColorMatrix type="saturate" values="0.85"/>')
NOCHE_F = '<feColorMatrix type="matrix" values="0.22 0 0 0 0  0 0.26 0 0 0.01  0 0 0.42 0 0.04  0 0 0 1 0"/>'
FRIO_F = '<feColorMatrix type="hueRotate" values="185"/>'


def _corazon_d(s=1.0):
    """Corazón centrado en 0,0 de ancho ≈ s (alto ≈ 0,85 s)."""
    def p(x, y):
        return f"{F(x * s)} {F(y * s)}"
    return (f"M{p(0, -0.22)} C{p(0, -0.5)} {p(-0.5, -0.52)} {p(-0.5, -0.18)} C{p(-0.5, 0.08)} {p(-0.2, 0.28)} {p(0.02, 0.6)} "
            f"C{p(0.2, 0.28)} {p(0.5, 0.1)} {p(0.5, -0.18)} C{p(0.5, -0.52)} {p(0, -0.5)} {p(0, -0.22)} Z")


# =========================================================================== 01 · el corazón de hielo de Plutón
def _pluton_cuerpo(z, R=330, c=400, corazon=True):
    cl = z.clip(f"M{c - R} {c} A{R} {R} 0 1 0 {c + R} {c} A{R} {R} 0 1 0 {c - R} {c} Z")
    z(f'<circle cx="{c}" cy="{c}" r="{R + 36}" fill="{z.rad((c, c), R + 36, [(0.86, "#9ab8e8", 0.45), (1, "#9ab8e8", 0)])}"/>',   # neblina azul
      f'<circle cx="{c}" cy="{c}" r="{R}" fill="{z.rad((c - 60, c - 80), R * 1.2, [(0, "#e6cfae"), (0.6, "#c9a27e"), (1, "#a8805e")])}"/>',
      f'<g clip-path="{cl}">')
    r = random.Random(14)
    # el polo norte, más gris, y la franja oscura del ecuador (rojiza)
    z(f'<path d="M0 {c - 230} Q{c} {c - 290} 800 {c - 220} L800 0 L0 0 Z" fill="#b8aa9a" opacity="0.55"/>',
      f'<path d="M40 {c + 40} Q160 {c - 30} 300 {c + 30} Q360 {c + 70} 330 {c + 150} Q240 {c + 210} 120 {c + 190} Q30 {c + 150} 40 {c + 40} Z" fill="#6a3a26"/>',
      f'<path d="M40 {c + 60} Q150 {c + 10} 270 {c + 60} Q300 {c + 110} 250 {c + 160}" stroke="#8a4a30" stroke-width="18" fill="none" opacity="0.6"/>',
      f'<path d="M620 {c + 150} Q700 {c + 120} 780 {c + 160} L800 {c + 260} Q700 {c + 250} 640 {c + 220} Z" fill="#7a4630" opacity="0.8"/>')
    for _ in range(40):   # cráteres en lo oscuro y manchas
        x, y = r.uniform(60, 330), r.uniform(c + 40, c + 190)
        rr = r.uniform(4, 12)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="#4a2618" opacity="0.6"/><circle cx="{F(x - rr * 0.3)}" cy="{F(y - rr * 0.3)}" r="{F(rr * 0.6)}" fill="#8a5a40" opacity="0.5"/>')
    for _ in range(60):
        x, y = r.uniform(80, 720), r.uniform(120, 720)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(10, 40))}" ry="{F(r.uniform(5, 16))}" fill="{r.choice(("#d8b890", "#b08868", "#e8d6bc"))}" opacity="0.35"/>')
    if corazon:
        hx, hy, s = c + 50, c + 70, 330
        z(f'<g transform="translate({hx} {hy}) rotate(-8)">',
          f'<path d="{_corazon_d(s)}" fill="#f2e8da"/>',
          f'<path d="{_corazon_d(s * 0.97)}" fill="none" stroke="#fffaf2" stroke-width="10" opacity="0.6"/>')
        # lóbulo izquierdo (Sputnik Planitia): liso y muy claro, con celdas apenas marcadas
        lob = z.clip(f"M-6 {F(-0.24 * s)} C-6 {F(-0.5 * s)} {F(-0.5 * s)} {F(-0.52 * s)} {F(-0.5 * s)} {F(-0.18 * s)} C{F(-0.5 * s)} {F(0.08 * s)} {F(-0.2 * s)} {F(0.28 * s)} 6 {F(0.6 * s)} Z")
        z(f'<g clip-path="{lob}"><rect x="{F(-0.6 * s)}" y="{F(-0.6 * s)}" width="{F(0.66 * s)}" height="{F(1.3 * s)}" fill="#fffaf0"/>')
        for _ in range(26):
            x, y = r.uniform(-0.48 * s, 0), r.uniform(-0.45 * s, 0.5 * s)
            z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(14, 26))} {F(r.uniform(-6, 6))}" stroke="#d8ccbc" stroke-width="2.5" opacity="0.7"/>')
        z('</g>')
        for _ in range(30):   # lóbulo derecho: más rugoso
            x, y = r.uniform(0.05 * s, 0.45 * s), r.uniform(-0.4 * s, 0.25 * s)
            z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(3, 9))}" fill="#d8c8b2" opacity="0.6"/>')
        z('</g>')
    z(f'<circle cx="{c}" cy="{c}" r="{R}" fill="{z.rad((c - 80, c - 90), R * 1.3, [(0, "#ffffff", 0.16), (0.55, "#000000", 0.0), (0.85, "#0a0612", 0.4), (1, "#05030a", 0.8)])}"/></g>',
      f'<path d="M{c - 250} {c - 150} Q{c - 180} {c - 270} {c - 40} {c - 305}" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.3" stroke-linecap="round"/>')


def pluton(n="pluton"):
    """Plutón (800×800, radio 330) con el corazón claro abajo a la derecha del centro; el lóbulo izquierdo es Sputnik Planitia."""
    z = Lz(n, 800, 800, **SOL)
    _pluton_cuerpo(z)
    z.guardar(textura=True)
    return _a(n)


def pluton_latido(n="pluton_latido"):
    """Solo el brillo del corazón, en el mismo lienzo que `pluton` (para hacerlo latir encima)."""
    z = Lz(n, 800, 800, **SOL)
    z('<g transform="translate(450 470) rotate(-8)" filter="url(#blur20)">',
      f'<path d="{_corazon_d(350)}" fill="#ffffff" opacity="0.75"/></g>',
      f'<g transform="translate(450 470) rotate(-8)"><path d="{_corazon_d(330)}" fill="none" stroke="#bfefff" stroke-width="8" opacity="0.9"/></g>')
    z.guardar(textura=False)
    return _a(n)


def pluton_corte(n="pluton_corte"):
    """Plutón abierto en cuña (arriba a la derecha): costra de hielo de agua, un océano azul y el núcleo de roca."""
    z = Lz(n, 800, 800, **SOL)
    _pluton_cuerpo(z)
    R, c = 330, 400
    cc = z.clip(f"M{c} {c} L{c} {c - R - 2} A{R + 2} {R + 2} 0 0 1 {c + R + 2} {c} Z")
    z(f'<g clip-path="{cc}">',
      f'<circle cx="{c}" cy="{c}" r="{R + 2}" fill="{z.rad((c, c), R + 2, [(0.7, "#cfe2f2"), (1, "#f4faff")])}"/>',
      f'<circle cx="{c}" cy="{c}" r="{R * 0.7}" fill="{z.rad((c, c), R * 0.7, [(0.7, "#1e5aa8"), (1, "#3a8ae0")])}"/>',
      f'<circle cx="{c}" cy="{c}" r="{R * 0.52}" fill="{z.rad((c - 20, c - 20), R * 0.52, [(0, "#9a7a5a"), (0.7, "#6a4a32"), (1, "#3e2a1c")])}"/>')
    r = random.Random(3)
    for k in range(7):   # brillos del agua
        rr = R * (0.55 + k * 0.022)
        a0 = r.uniform(-85, -40)
        z(f'<path d="M{F(c + rr * math.cos(math.radians(a0)))} {F(c + rr * math.sin(math.radians(a0)))} A{F(rr)} {F(rr)} 0 0 1 '
          f'{F(c + rr * math.cos(math.radians(a0 + 30)))} {F(c + rr * math.sin(math.radians(a0 + 30)))}" stroke="#bfe6ff" stroke-width="3" fill="none" opacity="0.6"/>')
    for _ in range(25):
        a, rr = math.radians(r.uniform(-88, -2)), r.uniform(R * 0.74, R * 0.97)
        z(f'<path d="M{F(c + rr * math.cos(a))} {F(c + rr * math.sin(a))} l{F(r.uniform(-8, 8))} {F(r.uniform(6, 14))}" stroke="#9ab8d0" stroke-width="2" opacity="0.6"/>')
    z('</g>',
      f'<path d="M{c} {c - R} L{c} {c} L{c + R} {c}" stroke="#1a2a44" stroke-width="5" fill="none" opacity="0.6"/>',
      f'<path d="M{c + 4} {c - R + 6} L{c + 4} {c - 4} L{c + R - 6} {c - 4}" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def sonda(n="sonda_nh"):
    """Sonda espacial de dibujo propio (900×700): cuerpo triangular de lámina dorada, gran antena blanca de plato
    y generador cilíndrico oscuro con aletas; la antena mira a la izquierda-arriba."""
    z = Lz(n, 900, 700, **SOL)
    # generador (detrás)
    z('<g transform="rotate(-24 520 470)">',
      f'<rect x="520" y="440" width="300" height="60" rx="20" fill="{z.lin((0, 440), (0, 500), [(0, "#5a5a62"), (0.4, "#2a2a30"), (1, "#121216")])}"/>')
    for k in range(9):
        z(f'<rect x="{560 + k * 28}" y="424" width="8" height="92" rx="3" fill="#3a3a42"/>')
    z('</g>')
    # cuerpo
    cuerpo = "M300 330 L620 300 L700 470 L420 560 L260 470 Z"
    z(f'<path d="{cuerpo}" fill="{z.lin((300, 300), (650, 560), [(0, "#ffe9a0"), (0.35, "#e0b040"), (0.7, "#b0801e"), (1, "#7a5610")])}"/>')
    r = random.Random(7)
    for _ in range(26):   # arrugas de la lámina
        x, y = r.uniform(300, 640), r.uniform(330, 530)
        z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(-30, 30))} {F(r.uniform(-14, 14))}" stroke="#fff4c8" stroke-width="2" opacity="0.5"/>')
    z(f'<path d="M260 470 L420 560 L420 600 L265 505 Z" fill="#6a4a10"/><path d="M420 560 L700 470 L700 505 L420 600 Z" fill="#8a6418"/>',
      '<rect x="560" y="360" width="70" height="46" rx="6" fill="#3a3a44"/><circle cx="595" cy="383" r="14" fill="#101018"/><circle cx="590" cy="378" r="4" fill="#8ab8ff"/>',
      '<rect x="330" y="470" width="60" height="30" rx="4" fill="#d8d8dc"/>')
    # antena de plato
    z('<g transform="rotate(-28 360 250)">',
      f'<ellipse cx="360" cy="250" rx="230" ry="78" fill="{z.lin((140, 0), (590, 0), [(0, "#ffffff"), (0.6, "#e4e8ee"), (1, "#a8b0bc")])}"/>',
      f'<ellipse cx="360" cy="244" rx="200" ry="62" fill="{z.rad((330, 230), 220, [(0, "#ffffff"), (1, "#c8d0dc")])}"/>',
      '<ellipse cx="360" cy="250" rx="230" ry="78" fill="none" stroke="#8a929e" stroke-width="5"/>',
      '<path d="M360 250 L360 150" stroke="#c8ccd4" stroke-width="8"/><circle cx="360" cy="146" r="16" fill="#e8ecf2"/></g>',
      '<path d="M380 300 L360 340" stroke="#a8b0bc" stroke-width="18"/>')
    z(f'<path d="M310 334 L610 306" stroke="{z.rim}" stroke-width="5" opacity="0.7"/>')
    z.guardar(textura=True)
    return _a(n)


def _hexcells(a, w, h, sem, jit=0.22):
    """Celdas poligonales (rejilla hexagonal con vértices movidos, compartidos entre celdas)."""
    r = random.Random(sem)
    vert = {}

    def V(i, j):
        if (i, j) not in vert:
            vert[(i, j)] = (r.uniform(-jit, jit) * a, r.uniform(-jit, jit) * a)
        return vert[(i, j)]
    dx, dy = a * math.sqrt(3), a * 1.5
    celdas = []
    for row in range(-1, int(h / dy) + 2):
        for col in range(-1, int(w / dx) + 2):
            cx = col * dx + (dx / 2 if row % 2 else 0)
            cy = row * dy
            pts = []
            for k in range(6):
                ang = math.radians(60 * k - 30)
                px, py = cx + a * math.cos(ang), cy + a * math.sin(ang)
                key = (round(px / 3), round(py / 3))
                j = V(*key)
                pts.append((px + j[0], py + j[1]))
            celdas.append(((cx, cy), pts))
    return celdas


def bg_celdas(L, sem=1251):
    """Sputnik Planitia vista desde arriba: celdas de hielo de nitrógeno separadas por surcos, a pantalla completa."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect("#c8bcae"))
    for (cx, cy), pts in _hexcells(190, w, h, sem):
        d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts) + " Z"
        c = r.choice(("#f4ece0", "#efe6d8", "#f8f2e8", "#ebe0d0"))
        g = L.rgu(cx - 20, cy - 30, 150, 150, (0, "#ffffff", 1), (0.6, c, 1), (1, mix(c, "#a89a88", 0.35), 1))
        L.add(f'<path d="{d}" fill="{g}"/>',
              f'<path d="{d}" fill="none" stroke="#8a7a68" stroke-width="14" stroke-linejoin="round" opacity="0.75"/>',
              f'<path d="{d}" fill="none" stroke="#5a4c40" stroke-width="4" stroke-linejoin="round" opacity="0.6"/>')
        for _ in range(r.randint(0, 5)):   # hoyos de sublimación
            x, y = cx + r.uniform(-80, 80), cy + r.uniform(-80, 80)
            L.add(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(3, 8))}" ry="{F(r.uniform(2, 5))}" fill="#7a6a5a" opacity="0.55"/>')
    L.add(L.luz(300, 500, 700, 600, "#e8f4ff", 0.25))
    L.add(L.oscuridad(540, 960, 900, 1300, "#1a1410", 0.55, 0.0, 0.3))
    return {}


def bg_pluton(L, sem=1252, oscuro=False):
    """En la superficie de Plutón: cielo negro con estrellas, Caronte en creciente y el Sol como una estrella muy brillante,
    neblina azul en el horizonte, montañas de bloques de hielo de agua a la izquierda y la llanura de celdas; suelo a y≈1300."""
    w, h = L.w, L.h
    hz = 1020
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#02030a"), (0.8, "#0a1028"), (1, "#24345e")), h=hz + 40))
    for _ in range(320):
        x, y = r.uniform(0, w), r.uniform(0, hz - 60)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice((0.8, 1.1, 1.5, 2.1)):.1f}" fill="#ffffff" opacity="{r.uniform(0.3, 1):.2f}"/>')
    # Caronte
    L.add('<circle cx="250" cy="430" r="130" fill="#8a8a90"/>',
          '<path d="M250 300 A130 130 0 0 1 250 560 A90 130 0 0 0 250 300 Z" fill="#1a1a22" opacity="0.85"/>',
          '<circle cx="200" cy="380" r="22" fill="#6a6a72" opacity="0.6"/><circle cx="170" cy="470" r="14" fill="#6a6a72" opacity="0.5"/>')
    L.add(L.brillo(850, 360, 70, 70, "#fff4d0", 0.9), '<circle cx="850" cy="360" r="9" fill="#ffffff"/>')
    L.add(L.brillo(540, hz - 20, 900, 90, "#5a8ae0", 0.55))
    # montañas de hielo de agua (bloques)
    for x0, x1, top, sh in ((-40, 420, 720, 0), (300, 640, 840, 1), (560, 820, 900, 2)):
        pts = [(x0, hz + 20)]
        k = 0
        x = x0
        while x < x1:
            x += r.uniform(40, 90)
            pts.append((min(x, x1), top + r.uniform(-60, 80) + (0 if k % 2 else 50)))
            k += 1
        pts.append((x1, hz + 20))
        d = "M" + " L".join(f"{F(a)} {F(b)}" for a, b in pts) + " Z"
        L.add(f'<path d="{d}" fill="{L.lg((0, "#cfdcec"), (1, "#7a8aa8"))}" opacity="{0.95 - sh * 0.1:.2f}"/>')
        for (ax, ay), (bx, by) in zip(pts[1:-1], pts[2:-1]):
            L.add(f'<path d="M{F(ax)} {F(ay)} L{F((ax + bx) / 2)} {F(hz + 20)} L{F(bx)} {F(by)} Z" fill="#4a5a7a" opacity="0.45"/>')
    L.add(L.bruma(hz - 40, 120, "#8ab0e8", 0.35))
    # llanura de celdas en perspectiva: celdas de un plano proyectadas (lejos pequeñas, cerca grandes)
    L.add(L.rect(L.lg((0, "#d8d0c4"), (0.4, "#ece4d8"), (1, "#c8bcae")), y=hz, h=h - hz))

    def pr(px, py):
        t = max(py, 0) / 1600
        e = t ** 2.0
        return 540 + (px - 4800) * (0.12 + 0.88 * e) * 0.9, hz + 6 + (h - hz + 120) * e
    for (cx, cy), pts in _hexcells(130, 9600, 1600, sem + 1, 0.25):
        if cy < 60:
            continue
        q = [pr(x, y) for x, y in pts]
        d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in q) + " Z"
        t = cy / 1600
        c = r.choice(("#f2eadc", "#ece2d2", "#f6f0e6"))
        L.add(f'<path d="{d}" fill="{c}" stroke="#8a7c6c" stroke-width="{F(1 + 7 * t * t)}" stroke-linejoin="round" opacity="0.95"/>')
    L.add(L.brillo(540, 1400, 900, 300, "#ffffff", 0.18))
    L.add(L.oscuridad(540, 1900, 900, 400, "#0a0c18", 0.5, 0.0, 0.3))
    if oscuro:
        L.add(L.rect("#02040c", op=0.35))
    return {}


def celda_corte(n="celda_corte"):
    """Corte del hielo de nitrógeno (1000×700): tres celdas con la superficie un poco abombada en el centro,
    el hielo más templado (naranja suave) subiendo por el centro y el frío (azul) en los bordes; abajo, hielo de agua."""
    w, h = 1000, 700
    z = Lz(n, w, h, **FRIO)
    top = "M0 230 " + " ".join(f"Q{x - 160} {170} {x} {230 if k % 2 == 0 else 230}" for k, x in enumerate(range(330, 1001, 330)))
    sup = "M0 236 Q165 176 330 236 Q495 176 660 236 Q825 176 1000 236"
    cuerpo = sup + " L1000 600 L0 600 Z"
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 180), (0, 600), [(0, "#e8f0f8"), (0.5, "#a8c0dc"), (1, "#6a88b0")])}"/>')
    cl = z.clip(cuerpo)
    z(f'<g clip-path="{cl}">')
    for x in (165, 495, 825):
        z(f'<ellipse cx="{x}" cy="420" rx="90" ry="230" fill="{z.rad((x, 420), 230, [(0, "#ffcf9a", 0.75), (0.6, "#ffb070", 0.3), (1, "#ffb070", 0)])}"/>')
    for x in (0, 330, 660, 1000):
        z(f'<ellipse cx="{x}" cy="400" rx="60" ry="240" fill="{z.rad((x, 400), 240, [(0, "#2a4a8a", 0.5), (1, "#2a4a8a", 0)])}"/>')
    z('</g>',
      f'<path d="{sup}" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.8"/>')
    for x in (330, 660):
        z(f'<path d="M{x - 26} 228 L{x} 262 L{x + 26} 228" fill="#5a6a8a" opacity="0.7"/>')
    z(f'<path d="M0 600 L1000 600 L1000 700 L0 700 Z" fill="{z.lin((0, 600), (0, 700), [(0, "#7a6a5a"), (1, "#3a2e24")])}"/>',
      '<path d="M0 600 L1000 600" stroke="#2a1e16" stroke-width="4"/>')
    z.guardar(textura=True)
    return _a(n)


def lampara_lava(n, fase=0):
    """Lámpara de lava genérica (500×1000): vidrio con líquido rojo y burbujas naranjas; dos fases (`fase` 0/1)."""
    w, h = 500, 1000
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 250, 975, 170)
    vidrio = "M190 170 L310 170 L370 760 L130 760 Z"
    z(f'<path d="M180 40 L320 40 L330 175 L170 175 Z" fill="{z.lin((170, 0), (330, 0), [(0, "#6a6a72"), (0.4, "#d8d8e0"), (1, "#4a4a52")])}"/>',
      f'<path d="{vidrio}" fill="{z.lin((0, 170), (0, 760), [(0, "#ff4a6a"), (1, "#c8183a")])}"/>')
    cl = z.clip(vidrio)
    r = random.Random(11 + fase * 7)
    blobs = ([(250, 300, 46), (210, 480, 34), (290, 620, 52), (250, 720, 70)] if fase == 0 else
             [(250, 240, 40), (230, 420, 44), (280, 560, 38), (250, 720, 74)])
    z(f'<g clip-path="{cl}">')
    for x, y, rr in blobs:
        z(f'<ellipse cx="{x}" cy="{y}" rx="{rr}" ry="{rr * 1.25}" fill="{z.rad((x - rr * 0.3, y - rr * 0.4), rr * 1.4, [(0, "#fff0a0"), (0.5, "#ffb030"), (1, "#ff7a10")])}"/>')
    z(f'<rect x="130" y="170" width="70" height="600" fill="#ffffff" opacity="0.18"/></g>',
      f'<path d="M130 760 L370 760 L420 960 L80 960 Z" fill="{z.lin((80, 0), (420, 0), [(0, "#4a4a52"), (0.35, "#d0d0d8"), (1, "#3a3a42")])}"/>',
      '<path d="M200 190 L160 740" stroke="#ffffff" stroke-width="10" opacity="0.4" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def montana_hielo(n="montana_hielo"):
    """Bloque gigante de hielo de agua que flota como un iceberg (900×620): facetas blancas y azuladas; base hundida en la llanura."""
    w, h = 900, 620
    z = Lz(n, w, h, **FRIO)
    pts = [(60, 560), (110, 380), (200, 300), (260, 150), (360, 90), (470, 140), (540, 60), (640, 170), (720, 260), (800, 400), (850, 560)]
    d = "M" + " L".join(f"{a} {b}" for a, b in pts) + " Z"
    z(f'<path d="{d}" fill="{z.lin((0, 60), (0, 560), [(0, "#f4f8ff"), (1, "#b8c8dc")])}"/>')
    cara = [((260, 150), (360, 90), (380, 560)), ((540, 60), (640, 170), (560, 560)), ((720, 260), (800, 400), (700, 560)),
            ((110, 380), (200, 300), (220, 560))]
    for (a, b, c) in cara:
        z(f'<path d="M{a[0]} {a[1]} L{b[0]} {b[1]} L{c[0]} {c[1]} Z" fill="#7a90b0" opacity="0.55"/>')
    for (a, b, c) in ((((360, 90)), (470, 140), (380, 560)), ((470, 140), (540, 60), (480, 560))):
        z(f'<path d="M{a[0]} {a[1]} L{b[0]} {b[1]} L{c[0]} {c[1]} Z" fill="#ffffff" opacity="0.5"/>')
    z(f'<path d="M260 150 L360 90 L470 140 L540 60" stroke="{z.rim}" stroke-width="6" fill="none" opacity="0.8"/>',
      f'<ellipse cx="450" cy="566" rx="420" ry="30" fill="{z.rad((450, 566), 420, [(0, "#5a6a8a", 0.5), (1, "#5a6a8a", 0)])}"/>')
    z.guardar(textura=True)
    return _a(n)


def mol_n2(n="mol_n2"):
    """Molécula de nitrógeno (520×300): dos esferas azules unidas."""
    z = Lz(n, 520, 300, **SOL)
    for x in (190, 330):
        z(f'<circle cx="{x}" cy="150" r="115" fill="{z.rad((x - 40, 110), 150, [(0, "#bfe0ff"), (0.4, "#4a90e8"), (1, "#1a3a8a")])}"/>')
    z('<ellipse cx="150" cy="100" rx="30" ry="18" fill="#ffffff" opacity="0.6"/><ellipse cx="290" cy="100" rx="30" ry="18" fill="#ffffff" opacity="0.6"/>')
    z.guardar(textura=False)
    return _a(n)


def dedo_una(n="dedo_una"):
    """Dedo índice de lado apuntando a la derecha (900×360), con la uña bien visible arriba."""
    z = Lz(n, 900, 360, **SALA)
    P = PIEL4
    d = "M0 120 Q300 90 640 110 Q790 118 850 180 Q880 230 840 268 Q790 300 640 290 Q300 300 0 290 Z"
    z(f'<path d="{d}" fill="{z.lin((0, 100), (0, 300), [(0, P["l"]), (0.5, P["b"]), (1, P["s"])])}"/>',
      '<path d="M300 140 q20 40 0 80 M330 145 q16 34 0 70" stroke="#c58f6c" stroke-width="4" fill="none" opacity="0.6"/>',
      f'<path d="M600 112 Q760 108 830 170 Q840 190 820 196 Q720 176 600 170 Z" fill="{z.lin((600, 0), (830, 0), [(0, "#f6d6d0"), (0.7, "#fbe8e4"), (1, "#ffffff")])}"/>',
      '<path d="M600 112 Q620 140 600 170" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.8"/>',
      '<path d="M640 124 Q740 122 810 168" stroke="#ffffff" stroke-width="5" fill="none" opacity="0.7"/>',
      f'<path d="M0 124 Q300 94 640 114" stroke="{z.rim}" stroke-width="5" fill="none" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


# =========================================================================== 02 · los perros sí ven colores
PELO = ("#d6944a", "#a8682a", "#f2c890")   # base, sombra, luz (perro dorado genérico)
OREJA = "#8a4e22"


def _pata(z, x, y, a1, a2, l1, l2, cerca, col):
    a1r, a2r = math.radians(a1), math.radians(a2)
    kx, ky = x + l1 * math.sin(a1r), y + l1 * math.cos(a1r)
    px, py = kx + l2 * math.sin(a2r), ky + l2 * math.cos(a2r)
    c = col if cerca else mix(col, "#3a2210", 0.35)
    z(f'<path d="M{F(x)} {F(y)} L{F(kx)} {F(ky)}" stroke="{c}" stroke-width="{84 if cerca else 74}" stroke-linecap="round"/>',
      f'<path d="M{F(kx)} {F(ky)} L{F(px)} {F(py)}" stroke="{c}" stroke-width="{52 if cerca else 46}" stroke-linecap="round"/>',
      f'<ellipse cx="{F(px + 14)}" cy="{F(py + 4)}" rx="34" ry="18" fill="{mix(c, "#2a1808", 0.25)}"/>')
    if cerca:
        z(f'<path d="M{F(x - 20)} {F(y)} L{F(kx - 14)} {F(ky)}" stroke="{PELO[2]}" stroke-width="10" stroke-linecap="round" opacity="0.5"/>')


def _cabeza_perro(z, collar=True):
    """Cabeza, cuello y collar del perro (coordenadas del perro 1200×900, mira a la derecha)."""
    if collar:
        pass
    z(f'<path d="M760 360 Q790 240 880 190 L990 250 Q930 330 900 440 Z" fill="{z.lin((760, 0), (990, 0), [(0, PELO[1]), (0.5, PELO[0]), (1, PELO[2])])}"/>')
    if collar:
        z('<path d="M812 300 Q870 340 940 300 L948 336 Q872 382 806 338 Z" fill="#2a62d8"/>',
          '<path d="M816 306 Q870 344 936 306" stroke="#8ab8ff" stroke-width="5" fill="none"/>',
          '<circle cx="880" cy="372" r="16" fill="#f2d23a"/><circle cx="876" cy="368" r="5" fill="#fff6c8"/>')
    z(f'<ellipse cx="955" cy="210" rx="100" ry="86" fill="{z.rad((930, 170), 130, [(0, PELO[2]), (0.55, PELO[0]), (1, PELO[1])])}"/>',
      f'<path d="M990 150 Q1080 150 1140 190 Q1172 222 1146 252 Q1090 280 1000 270 Z" fill="{z.lin((0, 150), (0, 280), [(0, PELO[2]), (0.6, PELO[0]), (1, PELO[1])])}"/>',
      '<path d="M1010 262 Q1080 272 1140 250" stroke="#5a3010" stroke-width="5" fill="none" opacity="0.7"/>',
      '<path d="M1060 262 Q1080 290 1110 268" fill="#e88080" opacity="0.9"/>',
      f'<ellipse cx="1146" cy="206" rx="22" ry="17" fill="{z.rad((1140, 200), 24, [(0, "#5a5a5a"), (1, "#0e0a08")])}"/>',
      '<ellipse cx="1140" cy="200" rx="7" ry="4" fill="#ffffff" opacity="0.6"/>',
      # ojo
      '<ellipse cx="1020" cy="182" rx="17" ry="15" fill="#2a1608"/><circle cx="1022" cy="182" r="10" fill="#5a3010"/>',
      '<circle cx="1022" cy="182" r="6" fill="#0a0604"/><circle cx="1026" cy="177" r="4" fill="#ffffff"/>',
      '<path d="M1000 166 Q1022 154 1042 168" stroke="#6a3a14" stroke-width="6" fill="none" stroke-linecap="round"/>',
      # oreja caída
      f'<path d="M930 132 Q870 130 856 196 Q846 290 896 322 Q930 300 944 230 Q952 170 930 132 Z" fill="{z.lin((850, 0), (950, 0), [(0, mix(OREJA, "#2a1404", 0.3)), (1, OREJA)])}"/>',
      f'<path d="M900 140 Q880 200 890 300" stroke="{mix(OREJA, "#ffffff", 0.2)}" stroke-width="5" fill="none" opacity="0.6"/>',
      f'<path d="M905 142 Q960 128 1005 144" stroke="{z.rim}" stroke-width="7" fill="none" opacity="0.6" stroke-linecap="round"/>')


def perro(n, pose="quieto", gris=False):
    """Perro dorado genérico de perfil mirando a la derecha (1200×900), collar azul; patas en y≈870.
    pose: quieto (de pie, cola arriba), corre_a (patas estiradas), corre_b (patas recogidas)."""
    z = Lz(n, 1200, 900, **DIA)
    sombra_suelo(z, 600, 872, 420)
    if pose == "quieto":
        patas = [(390, 470, 4, -2, 200, 210), (780, 470, -2, 2, 200, 210)]
        cola = "M300 360 Q230 300 210 200 Q200 170 226 180 Q250 280 320 340 Z"
    elif pose == "corre_a":
        patas = [(390, 470, -50, -65, 190, 200), (780, 470, 55, 35, 190, 200)]
        cola = "M300 360 Q200 330 140 290 Q120 280 140 268 Q220 300 316 336 Z"
    else:
        patas = [(390, 470, 35, -5, 190, 190), (780, 470, -35, 5, 190, 190)]
        cola = "M300 360 Q210 320 170 250 Q160 230 184 236 Q230 300 316 336 Z"
    dy = 0 if pose == "quieto" else -40
    z(f'<g transform="translate(0 {dy})">')
    # patas lejanas
    for x, y, a1, a2, l1, l2 in patas:
        _pata(z, x + 40, y, a1 * 0.6 - 6, a2 * 0.6 - 4, l1, l2, False, PELO[0])
    z(f'<path d="{cola}" fill="{z.lin((140, 0), (320, 0), [(0, PELO[2]), (1, PELO[1])])}"/>')
    tronco = "M300 360 Q320 296 430 296 Q600 286 760 306 Q860 320 890 400 Q900 480 840 520 Q760 560 620 540 Q480 548 380 522 Q296 500 290 430 Z"
    z(f'<path d="{tronco}" fill="{z.rad((560, 330), 520, [(0, PELO[2]), (0.5, PELO[0]), (1, PELO[1])])}"/>',
      '<path d="M420 520 Q600 560 820 510 Q700 540 600 536 Q500 540 420 520 Z" fill="#f6dcae" opacity="0.8"/>')
    r = random.Random(4)
    for _ in range(36):   # pelo
        x, y = r.uniform(340, 840), r.uniform(320, 500)
        z(f'<path d="M{F(x)} {F(y)} q-14 8 -26 6" stroke="{r.choice((PELO[1], PELO[2]))}" stroke-width="3" fill="none" opacity="0.5"/>')
    z(f'<path d="M330 330 Q450 290 600 290 Q720 292 800 316" stroke="{z.rim}" stroke-width="8" fill="none" opacity="0.6" stroke-linecap="round"/>')
    _cabeza_perro(z)
    for x, y, a1, a2, l1, l2 in patas:
        z(f'<ellipse cx="{x}" cy="{y - 60}" rx="70" ry="100" fill="{z.rad((x - 20, y - 110), 150, [(0, PELO[2]), (0.7, PELO[0]), (1, mix(PELO[0], PELO[1], 0.5))])}"/>')
    for x, y, a1, a2, l1, l2 in patas:
        _pata(z, x, y, a1, a2, l1, l2, True, PELO[0])
    z('</g>')
    z.guardar(textura=True)
    return _a(n)


def perro_cara(n="perro_cara"):
    """La cabeza del perro de cerca (900×900), mirando a la derecha."""
    z = Lz(n, 900, 900, **DIA)
    z('<g transform="translate(-2070 -220) scale(2.5)">')
    tronco = "M300 360 Q320 296 430 296 Q600 286 760 306 Q860 320 890 400 Q900 480 840 520 Q760 560 620 540 Q480 548 380 522 Q296 500 290 430 Z"
    z(f'<path d="{tronco}" fill="{z.rad((560, 330), 520, [(0, PELO[2]), (0.5, PELO[0]), (1, PELO[1])])}"/>')
    _cabeza_perro(z)
    z('</g>')
    z.guardar(textura=True)
    return _a(n)


def bg_parque(L, sem=1261):
    """Parque de día: cielo azul con nubes, fila de árboles, césped verde con flores rojas, amarillas y azules; suelo a y≈1450."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#4a9ae0"), (0.6, "#9ad0f2"), (1, "#d6eefa")), h=1260))
    for cx, cy, s in ((220, 380, 1.0), (760, 260, 0.8), (860, 620, 0.7)):
        for dx, dy, rr in ((-60, 10, 60), (0, -20, 80), (70, 5, 60), (20, 30, 70)):
            L.add(f'<circle cx="{F(cx + dx * s)}" cy="{F(cy + dy * s)}" r="{F(rr * s)}" fill="#ffffff" opacity="0.9"/>')
    L.add(L.bruma(1150, 160, "#e8f4ff", 0.5))
    for k in range(14):   # árboles lejanos
        x = -40 + k * 85 + r.uniform(-20, 20)
        y = 1180 + r.uniform(-30, 20)
        rr = r.uniform(70, 110)
        L.add(f'<rect x="{F(x - 8)}" y="{F(y)}" width="16" height="90" fill="#5a4030"/>',
              f'<circle cx="{F(x)}" cy="{F(y - 10)}" r="{F(rr)}" fill="{r.choice(("#3a8a3a", "#4a9a40", "#2e7a32"))}"/>',
              f'<circle cx="{F(x - rr * 0.3)}" cy="{F(y - rr * 0.4)}" r="{F(rr * 0.5)}" fill="#7ac060" opacity="0.6"/>')
    L.add(L.rect(L.lg((0, "#6ab84a"), (0.5, "#4aa03a"), (1, "#2e7a24")), y=1250, h=h - 1250))
    for _ in range(420):
        x, y = r.uniform(-10, w), r.uniform(1260, h)
        s = 0.5 + (y - 1260) / 700
        L.add(f'<path d="M{F(x)} {F(y)} q{F(3 * s)} {F(-14 * s)} {F(8 * s)} {F(-22 * s)}" stroke="{r.choice(("#8ad060", "#3a8a2a", "#5aa840"))}" '
              f'stroke-width="{F(2.5 * s)}" fill="none" opacity="0.8"/>')
    for _ in range(46):   # flores
        x, y = r.uniform(0, w), r.uniform(1290, h - 40)
        s = 0.5 + (y - 1260) / 600
        c = r.choice(("#e8322a", "#e8322a", "#ffd23a", "#3a6ae8"))
        for a in range(0, 360, 72):
            L.add(f'<circle cx="{F(x + 7 * s * math.cos(math.radians(a)))}" cy="{F(y + 7 * s * math.sin(math.radians(a)))}" r="{F(6 * s)}" fill="{c}"/>')
        L.add(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(4 * s)}" fill="#fff4a0"/>')
    L.add(L.luz(300, 300, 700, 500, "#fff8e0", 0.3))
    return {}


def pelota(n, color):
    """Pelota de goma (400×400) con costuras blancas curvas."""
    z = Lz(n, 400, 400, **DIA)
    sombra_suelo(z, 200, 380, 150)
    z(f'<circle cx="200" cy="200" r="170" fill="{z.rad((150, 140), 230, [(0, mix(color, "#ffffff", 0.45)), (0.5, color), (1, mix(color, "#000000", 0.55))])}"/>',
      '<path d="M60 110 Q200 220 340 110" stroke="#ffffff" stroke-width="12" fill="none" opacity="0.85"/>',
      '<path d="M60 290 Q200 180 340 290" stroke="#ffffff" stroke-width="12" fill="none" opacity="0.85"/>',
      '<ellipse cx="140" cy="120" rx="44" ry="26" fill="#ffffff" opacity="0.5" transform="rotate(-30 140 120)"/>')
    z.guardar(textura=True)
    return _a(n)


def juguete(n, color):
    """Hueso de goma para perro (520×240)."""
    z = Lz(n, 520, 240, **DIA)
    sombra_suelo(z, 260, 222, 220)
    d = ("M110 70 Q60 20 30 60 Q0 100 40 120 Q0 140 30 180 Q60 220 110 170 L410 170 Q460 220 490 180 Q520 140 480 120 "
         "Q520 100 490 60 Q460 20 410 70 Z")
    z(f'<path d="{d}" fill="{z.lin((0, 40), (0, 200), [(0, mix(color, "#ffffff", 0.4)), (0.5, color), (1, mix(color, "#000000", 0.45))])}"/>',
      '<path d="M120 92 L400 92" stroke="#ffffff" stroke-width="10" opacity="0.45" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def paneles(n, colores, encendido=True):
    """Aparato de la prueba (1100×800): tres paneles de luz en fila sobre una caja oscura y un cuenco bajo cada uno."""
    z = Lz(n, 1100, 800, **SALA)
    sombra_suelo(z, 550, 780, 520)
    z(f'<rect x="40" y="60" width="1020" height="700" rx="30" fill="{z.lin((0, 60), (0, 760), [(0, "#4a4e58"), (1, "#22242a")])}"/>',
      '<rect x="40" y="60" width="1020" height="700" rx="30" fill="none" stroke="#6a6e78" stroke-width="6"/>')
    for k, c in enumerate(colores):
        x = 110 + k * 320
        z(f'<rect x="{x - 10}" y="110" width="280" height="300" rx="18" fill="#101114"/>')
        if encendido:
            z(f'<rect x="{x - 40}" y="80" width="340" height="360" rx="40" fill="{c}" opacity="0.25" filter="url(#blur20)"/>')
        z(f'<rect x="{x}" y="120" width="260" height="280" rx="12" fill="{z.rad((x + 100, 200), 240, [(0, mix(c, "#ffffff", 0.5)), (0.6, c), (1, mix(c, "#000000", 0.3))])}"/>',
          f'<rect x="{x + 16}" y="132" width="90" height="20" rx="8" fill="#ffffff" opacity="0.4"/>')
        z(f'<path d="M{x + 40} 560 L{x + 220} 560 L{x + 200} 640 L{x + 60} 640 Z" fill="{z.lin((0, 560), (0, 640), [(0, "#c8ccd4"), (1, "#7a7e88")])}"/>',
          f'<ellipse cx="{x + 130}" cy="560" rx="90" ry="16" fill="#3a3c44"/>')
    z.guardar(textura=True)
    return _a(n)


def premio(n="premio"):
    """Galleta para perro con forma de hueso (300×160)."""
    z = Lz(n, 300, 160, **DIA)
    d = "M70 50 Q40 10 20 40 Q0 70 26 80 Q0 90 20 120 Q40 150 70 110 L230 110 Q260 150 280 120 Q300 90 274 80 Q300 70 280 40 Q260 10 230 50 Z"
    z(f'<path d="{d}" fill="{z.lin((0, 20), (0, 140), [(0, "#e8b878"), (1, "#a8702e")])}"/>')
    for x, y in ((100, 70), (150, 88), (200, 66)):
        z(f'<circle cx="{x}" cy="{y}" r="5" fill="#8a5a20"/>')
    z.guardar(textura=True)
    return _a(n)


def conos(n, colores, numero):
    """Panel de la retina (1000×560) con una fila de conos; `colores` = tipos de cono (3 en las personas, 2 en los perros)."""
    z = Lz(n, 1000, 560, **SALA)
    z(f'<rect x="10" y="10" width="980" height="540" rx="40" fill="{z.lin((0, 0), (0, 560), [(0, "#2a1e2e"), (1, "#120c16")])}"/>')
    r = random.Random(numero)
    k = 0
    for i in range(9):
        x = 90 + i * 103
        c = colores[k % len(colores)]
        k += 1
        alto = r.uniform(300, 360)
        z(f'<path d="M{x - 30} 470 L{x - 22} {470 - alto * 0.45} L{x} {470 - alto} L{x + 22} {470 - alto * 0.45} L{x + 30} 470 Z" '
          f'fill="{z.lin((x - 30, 0), (x + 30, 0), [(0, mix(c, "#000000", 0.35)), (0.5, mix(c, "#ffffff", 0.3)), (1, mix(c, "#000000", 0.35))])}"/>',
          f'<circle cx="{x}" cy="480" r="22" fill="{mix(c, "#ffffff", 0.5)}"/><circle cx="{x}" cy="480" r="9" fill="{mix(c, "#000000", 0.4)}"/>',
          f'<path d="M{x} {470 - alto} L{x} {470 - alto - 20}" stroke="{c}" stroke-width="6" opacity="0.6"/>')
        z(f'<ellipse cx="{x}" cy="{470 - alto * 0.6}" rx="40" ry="{alto * 0.5}" fill="{c}" opacity="0.12" filter="url(#blur8)"/>')
    z.guardar(textura=True)
    return _a(n)


def espectro(n, stops):
    """Barra de colores (1000×200): el arcoíris tal como lo ve cada uno."""
    z = Lz(n, 1000, 200, **SALA)
    z(f'<rect x="10" y="20" width="980" height="160" rx="30" fill="#101014"/>',
      f'<rect x="30" y="40" width="940" height="120" rx="20" fill="{z.lin((30, 0), (970, 0), [(k / (len(stops) - 1), c) for k, c in enumerate(stops)])}"/>',
      '<rect x="30" y="40" width="940" height="36" rx="18" fill="#ffffff" opacity="0.18"/>')
    z.guardar(textura=False)
    return _a(n)


CIENTIFICO = _pj(nombre="cient89", peinado="peinado60", pelo="#3a2a1e", barba="#3a2a1e", top=mat("#f2f4f8", "#ffffff", "#b8c0cc"), prenda="camisa",
                 pant=mat("#4a4e58"), calzado="zapato", bota=mat("#2a1d14"), edad=34, piel=PIEL4)


# =========================================================================== 03 · la Estatua de la Libertad era color cobre
MATS = {"cobre": ("#c8703a", "#ffb47a", "#7a3416", True), "oscura": ("#6a4632", "#9a6c50", "#2e1a10", False),
        "verde": ("#6cae94", "#aee0c8", "#2c6656", False)}


def _estatua(z, tono, llama_oro=None):
    """La estatua (sin pedestal) de frente en coordenadas 700×1600: brazo con la antorcha a la izquierda de la imagen,
    tablilla en el otro brazo, corona de siete rayos. Dibujo propio y simplificado."""
    b, l, s, brilla = MATS[tono]
    llama_oro = (tono == "verde") if llama_oro is None else llama_oro

    def g(x0, x1):
        return z.lin((x0, 0), (x1, 0), [(0, l), (0.45, b), (1, s)])
    # llama y antorcha
    lc = ("#ffd84a", "#fff4b0", "#c89a10") if llama_oro else (l, "#ffe2c0", b)
    z(f'<path d="M255 30 Q300 70 292 110 Q286 136 255 140 Q224 136 218 110 Q212 70 255 30 Z" fill="{z.lin((0, 30), (0, 140), [(0, lc[1]), (0.6, lc[0]), (1, lc[2])])}"/>',
      f'<path d="M190 136 L320 136 L300 176 L210 176 Z" fill="{g(190, 320)}"/>',
      f'<path d="M226 176 L284 176 L276 260 L234 260 Z" fill="{g(226, 284)}"/>')
    if llama_oro:
        z('<ellipse cx="255" cy="90" rx="90" ry="90" fill="#ffe27a" opacity="0.35" filter="url(#blur20)"/>')
    # brazo levantado (manga que cae)
    z(f'<path d="M226 250 Q222 290 232 300 L290 300 Q298 280 286 248 Z" fill="{g(222, 298)}"/>',
      f'<path d="M232 300 Q220 420 250 560 L340 600 Q312 450 292 300 Z" fill="{g(220, 340)}"/>',
      f'<path d="M250 330 Q248 440 270 560 M276 320 Q276 430 300 570" stroke="{s}" stroke-width="5" fill="none" opacity="0.5"/>')
    # cuerpo (túnica y manto)
    tun = "M300 560 Q258 700 250 900 Q232 1150 204 1400 Q194 1500 184 1580 L546 1580 Q536 1450 526 1300 Q506 1050 476 800 Q466 650 462 560 Z"
    z(f'<path d="{tun}" fill="{g(190, 546)}"/>')
    for k, x in enumerate((262, 300, 340, 380, 420, 460, 500)):
        z(f'<path d="M{x + 10} {660 + k * 20} Q{x - 6} 1100 {x - 20 + k * 6} 1575" stroke="{s}" stroke-width="{7 if k % 2 else 4}" fill="none" opacity="0.45"/>',
          f'<path d="M{x + 22} {680 + k * 20} Q{x + 8} 1100 {x - 6 + k * 6} 1575" stroke="{l}" stroke-width="3" fill="none" opacity="0.4"/>')
    z(f'<path d="M300 600 Q400 760 520 860 L540 920 Q400 820 290 680 Z" fill="{mix(b, s, 0.35)}" opacity="0.9"/>',   # manto en diagonal
      f'<path d="M300 604 Q400 764 522 864" stroke="{l}" stroke-width="5" fill="none" opacity="0.6"/>')
    # brazo con la tablilla
    z(f'<path d="M455 570 Q510 640 512 760 L470 780 Q462 680 430 610 Z" fill="{g(430, 512)}"/>',
      '<g transform="rotate(-14 510 840)">',
      f'<rect x="452" y="690" width="120" height="300" rx="10" fill="{g(452, 572)}"/>',
      f'<rect x="452" y="690" width="120" height="300" rx="10" fill="none" stroke="{s}" stroke-width="5" opacity="0.7"/>',
      f'<path d="M470 830 L555 830" stroke="{s}" stroke-width="4" opacity="0.5"/></g>',
      f'<ellipse cx="478" cy="790" rx="30" ry="24" fill="{g(450, 508)}"/>')
    # cuello y cabeza
    z(f'<path d="M352 500 L410 500 L418 566 L344 566 Z" fill="{g(344, 418)}"/>',
      f'<path d="M300 560 Q380 540 462 560 Q440 600 380 604 Q320 600 300 560 Z" fill="{mix(b, l, 0.2)}"/>',
      f'<ellipse cx="380" cy="450" rx="60" ry="74" fill="{z.rad((360, 430), 90, [(0, l), (0.6, b), (1, s)])}"/>',
      f'<path d="M322 420 Q330 360 380 356 Q432 360 440 420 Q420 392 380 392 Q342 392 322 420 Z" fill="{mix(b, s, 0.4)}"/>',
      f'<path d="M322 420 Q312 470 330 500 M438 420 Q448 470 430 500" stroke="{mix(b, s, 0.5)}" stroke-width="10" fill="none"/>')
    # cara serena (ojos lisos, sin pupila, como una estatua)
    z(f'<path d="M346 446 Q358 438 370 446 Q358 452 346 446 Z" fill="{s}" opacity="0.65"/><path d="M390 446 Q402 438 414 446 Q402 452 390 446 Z" fill="{s}" opacity="0.65"/>',
      f'<path d="M344 432 Q358 424 372 430 M388 430 Q402 424 416 432" stroke="{s}" stroke-width="4" fill="none" opacity="0.6"/>',
      f'<path d="M380 452 L374 482 Q380 488 388 482" stroke="{s}" stroke-width="4" fill="none" opacity="0.55"/>',
      f'<path d="M366 500 Q380 506 394 500" stroke="{s}" stroke-width="5" fill="none" opacity="0.6"/>')
    # corona: banda y siete rayos
    z(f'<path d="M318 400 Q380 372 442 400 L438 420 Q380 396 322 420 Z" fill="{mix(b, l, 0.3)}"/>')
    for k, a in enumerate((-162, -138, -114, -90, -66, -42, -18)):
        ar = math.radians(a)
        bx, by = 380 + 62 * math.cos(ar), 404 + 30 * math.sin(ar)
        tx, ty = 380 + 170 * math.cos(ar), 404 + 150 * math.sin(ar)
        px, py = -math.sin(ar) * 9, math.cos(ar) * 9
        z(f'<path d="M{F(bx + px)} {F(by + py)} L{F(tx)} {F(ty)} L{F(bx - px)} {F(by - py)} Z" fill="{l if k < 4 else b}"/>',
          f'<path d="M{F(bx)} {F(by)} L{F(tx)} {F(ty)}" stroke="{s}" stroke-width="2" opacity="0.5"/>')
    if brilla:   # reflejos de metal recién pulido
        z('<path d="M268 700 Q256 1000 232 1400" stroke="#ffffff" stroke-width="16" fill="none" opacity="0.35" stroke-linecap="round"/>',
          '<path d="M246 330 Q240 430 262 540" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.4" stroke-linecap="round"/>')
    if tono == "verde":   # vetas de la pátina
        r = random.Random(9)
        for _ in range(40):
            x, y = r.uniform(230, 520), r.uniform(560, 1560)
            z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(-4, 4))} {F(r.uniform(30, 90))}" stroke="{r.choice(("#9ad8be", "#3a7a66"))}" stroke-width="{F(r.uniform(3, 8))}" opacity="0.4" stroke-linecap="round"/>')


def estatua(n, tono):
    z = Lz(n, 700, 1600, **SOL)
    _estatua(z, tono)
    z.guardar(textura=True)
    return _a(n)


def estatua_cara(n, tono):
    """La cabeza con la corona de cerca (900×900)."""
    z = Lz(n, 900, 900, **SOL)
    z('<g transform="translate(-766 -900) scale(3.2)">')
    _estatua(z, tono)
    z('</g>')
    z.guardar(textura=True)
    return _a(n)


def pedestal(n="pedestal"):
    """Pedestal de granito genérico (800×900), con la estatua encima a y≈20; base en y≈880."""
    z = Lz(n, 800, 900, **SOL)
    piedra = ("#d8ccb8", "#a89c88", "#7a7060")
    z(f'<path d="M190 20 L610 20 L620 60 L180 60 Z" fill="{piedra[0]}"/>',
      f'<path d="M210 60 L590 60 L600 520 L200 520 Z" fill="{z.lin((200, 0), (600, 0), [(0, piedra[0]), (0.6, piedra[1]), (1, piedra[2])])}"/>')
    for x in (250, 330, 470, 550):
        z(f'<rect x="{x - 14}" y="120" width="28" height="360" fill="#ffffff" opacity="0.12"/><rect x="{x + 14}" y="120" width="6" height="360" fill="#000000" opacity="0.12"/>')
    z(f'<rect x="300" y="140" width="200" height="120" fill="{piedra[2]}" opacity="0.4"/>',
      f'<path d="M170 520 L630 520 L660 600 L140 600 Z" fill="{piedra[0]}"/>',
      f'<path d="M140 600 L660 600 L700 880 L100 880 Z" fill="{z.lin((100, 0), (700, 0), [(0, piedra[0]), (0.6, piedra[1]), (1, piedra[2])])}"/>')
    for y in range(640, 880, 40):
        z(f'<path d="M{F(140 - (y - 600) * 0.14)} {y} L{F(660 + (y - 600) * 0.14)} {y}" stroke="{piedra[2]}" stroke-width="3" opacity="0.4"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_puerto(L, sem=1271, lluvia=False):
    """El puerto de Nueva York hacia 1886 (genérico): cielo, orilla lejana con edificios bajos, chimeneas y campanarios,
    agua del puerto y, delante, la isla con su muro de piedra; suelo de la isla a y≈1640."""
    w, h = L.w, L.h
    hz = 1160
    r = random.Random(sem)
    cielo = ((0, "#4a5a6a"), (0.7, "#8a98a8"), (1, "#b8c0c8")) if lluvia else ((0, "#4a92d8"), (0.7, "#a8d0f0"), (1, "#e8f2fa"))
    L.add(L.rect(L.lg(*cielo), h=hz + 20))
    for cx, cy, s in ((240, 360, 1.1), (780, 520, 0.9), (520, 220, 0.7)):
        c = "#6a7480" if lluvia else "#ffffff"
        for dx, dy, rr in ((-70, 10, 60), (0, -24, 84), (80, 6, 64), (24, 30, 70)):
            L.add(f'<circle cx="{F(cx + dx * s)}" cy="{F(cy + dy * s)}" r="{F(rr * s)}" fill="{c}" opacity="0.9"/>')
    # orilla lejana: edificios bajos, campanarios y chimeneas
    x = -20
    while x < w:
        bw, bh = r.uniform(30, 70), r.uniform(40, 120)
        c = r.choice(("#8a6a5a", "#9a7a62", "#7a6a64", "#a88a70"))
        L.add(f'<rect x="{F(x)}" y="{F(hz - bh)}" width="{F(bw)}" height="{F(bh + 10)}" fill="{c}" opacity="0.85"/>')
        if r.random() < 0.15:
            L.add(f'<path d="M{F(x + bw / 2 - 10)} {F(hz - bh)} L{F(x + bw / 2)} {F(hz - bh - 90)} L{F(x + bw / 2 + 10)} {F(hz - bh)} Z" fill="{c}"/>')
        elif r.random() < 0.2:
            L.add(f'<rect x="{F(x + 6)}" y="{F(hz - bh - 50)}" width="10" height="50" fill="#5a4a44"/>',
                  f'<circle cx="{F(x + 20)}" cy="{F(hz - bh - 80)}" r="22" fill="#c8c8c8" opacity="0.45"/>')
        x += bw + r.uniform(0, 10)
    L.add(L.bruma(hz - 60, 120, "#c8d4e0" if not lluvia else "#9aa4ae", 0.5))
    agua = ((0, "#4a7aa0"), (1, "#1a3a5a")) if not lluvia else ((0, "#4a5a68"), (1, "#1a2430"))
    L.add(L.rect(L.lg(*agua), y=hz, h=h - hz))
    for _ in range(140):
        x, y = r.uniform(-40, w), r.uniform(hz + 10, 1640)
        s = 0.4 + (y - hz) / 500
        L.add(f'<path d="M{F(x)} {F(y)} q{F(20 * s)} {F(-5 * s)} {F(40 * s)} 0" stroke="#bcd8ee" stroke-width="{F(2 * s)}" fill="none" opacity="{r.uniform(0.25, 0.6):.2f}"/>')
    # la isla con su muro
    L.add(f'<path d="M-20 1640 Q540 1600 1100 1640 L1100 {h} L-20 {h} Z" fill="{L.lg((0, "#7a8a5a"), (1, "#3a4a2a"))}"/>',
          f'<path d="M-20 1660 Q540 1620 1100 1660 L1100 1760 Q540 1720 -20 1760 Z" fill="{L.lg((0, "#a8987a"), (1, "#6a5a44"))}"/>')
    for x in range(0, w, 60):
        L.add(f'<path d="M{x} {1670} L{x} {1750}" stroke="#4a3e30" stroke-width="2" opacity="0.4"/>')
    if lluvia:
        for _ in range(260):
            x, y = r.uniform(-100, w), r.uniform(0, h)
            L.add(f'<path d="M{F(x)} {F(y)} l-14 44" stroke="#dfe8f0" stroke-width="2" opacity="{r.uniform(0.25, 0.55):.2f}"/>')
    L.add(L.oscuridad(540, 960, 900, 1300, "#0a1018", 0.4, 0.0, 0.3))
    return {}


def moneda(n="moneda_cobre"):
    """Moneda de cobre nueva y brillante (500×500), sin letras: canto con muesca y una estrella en relieve."""
    z = Lz(n, 500, 500, **SOL)
    z(f'<circle cx="250" cy="250" r="230" fill="{z.lin((60, 60), (440, 440), [(0, "#ffd0a0"), (0.4, "#d8783a"), (1, "#7a3414")])}"/>',
      f'<circle cx="250" cy="250" r="196" fill="{z.lin((440, 60), (60, 440), [(0, "#ffc890"), (0.5, "#c8682e"), (1, "#8a4018")])}"/>',
      '<circle cx="250" cy="250" r="196" fill="none" stroke="#6a2a10" stroke-width="4" opacity="0.6"/>')
    pts = []
    for k in range(10):
        a = math.radians(-90 + k * 36)
        rr = 110 if k % 2 == 0 else 46
        pts.append((250 + rr * math.cos(a), 250 + rr * math.sin(a)))
    d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts) + " Z"
    z(f'<path d="{d}" fill="{z.lin((150, 150), (350, 350), [(0, "#ffe2c0"), (1, "#a8501e")])}"/>',
      '<path d="M120 150 Q170 90 250 76" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.55" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def monedas_canto(n="monedas_canto"):
    """Dos monedas una encima de otra, vistas de canto (700×300): así de gruesa es la piel de cobre."""
    z = Lz(n, 700, 300, **SOL)
    for k, y in enumerate((170, 110)):
        z(f'<ellipse cx="350" cy="{y + 40}" rx="300" ry="50" fill="#6a2a10"/>',
          f'<rect x="50" y="{y}" width="600" height="40" fill="{z.lin((50, 0), (650, 0), [(0, "#ffc890"), (0.5, "#c8682e"), (1, "#6a2a10")])}"/>',
          f'<ellipse cx="350" cy="{y}" rx="300" ry="50" fill="{z.lin((50, 0), (650, 0), [(0, "#ffd8b0"), (1, "#a8501e")])}"/>')
        for x in range(60, 650, 14):
            z(f'<path d="M{x} {y + 4} L{x} {y + 38}" stroke="#7a3414" stroke-width="2" opacity="0.4"/>')
    z('<path d="M120 96 Q300 70 480 84" stroke="#ffffff" stroke-width="8" fill="none" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def chapa(n, capas):
    """Corte de la piel de cobre (1000×520): 0 = cobre limpio · 1 = con una capa oscura encima · 2 = con la pátina verde encima."""
    z = Lz(n, 1000, 520, **SOL)
    z(f'<rect x="0" y="260" width="1000" height="200" fill="{z.lin((0, 260), (0, 460), [(0, "#ffb47a"), (0.3, "#d8783a"), (1, "#7a3414")])}"/>')
    r = random.Random(capas + 3)
    for _ in range(30):
        x, y = r.uniform(0, 1000), r.uniform(280, 440)
        z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(40, 120))} 0" stroke="#ffd0a8" stroke-width="2" opacity="0.4"/>')
    if capas >= 1:
        z('<path d="M0 262 L1000 262 L1000 232 Q750 222 500 234 Q250 224 0 234 Z" fill="#3a2418"/>')
    if capas >= 2:
        d = "M0 236 " + " ".join(f"Q{x - 25} {r.uniform(170, 190):.0f} {x} {r.uniform(200, 212):.0f}" for x in range(50, 1001, 50)) + " L1000 236 Z"
        z(f'<path d="{d}" fill="{z.lin((0, 170), (0, 240), [(0, "#a8e0c8"), (0.5, "#5aa88a"), (1, "#2c6656")])}"/>')
        for _ in range(40):
            x = r.uniform(0, 1000)
            z(f'<circle cx="{F(x)}" cy="{F(r.uniform(196, 228))}" r="{F(r.uniform(3, 8))}" fill="#c8f0dc" opacity="0.5"/>')
    if capas == 0:
        z('<path d="M0 262 L1000 262" stroke="#ffffff" stroke-width="6" opacity="0.7"/>')
    z.guardar(textura=True)
    return _a(n)


def cajas(n="cajas"):
    """Montón de cajas de madera (900×700), sin letras; la de arriba abierta deja ver una pieza de cobre."""
    z = Lz(n, 900, 700, **SOL)
    sombra_suelo(z, 450, 680, 420)

    def caja(x, y, w, h):
        z(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{z.lin((x, 0), (x + w, 0), [(0, "#d8a868"), (0.6, "#b07a3e"), (1, "#7a5024")])}"/>')
        for k in range(1, 4):
            z(f'<path d="M{x} {y + h * k / 4} L{x + w} {y + h * k / 4}" stroke="#6a4420" stroke-width="3" opacity="0.6"/>')
        z(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#5a3a1a" stroke-width="8"/>',
          f'<path d="M{x} {y} L{x + w} {y + h} M{x + w} {y} L{x} {y + h}" stroke="#8a5a2a" stroke-width="12" opacity="0.8"/>')
    caja(60, 400, 380, 270)
    caja(460, 400, 380, 270)
    z(f'<path d="M300 130 Q360 70 470 100 Q560 130 540 220 L400 260 Z" fill="{z.lin((300, 0), (560, 0), [(0, "#ffb47a"), (0.5, "#c8703a"), (1, "#7a3416")])}"/>',
      '<path d="M330 140 Q380 100 460 116" stroke="#ffffff" stroke-width="8" fill="none" opacity="0.5"/>')
    caja(230, 150, 430, 250)
    z.guardar(textura=True)
    return _a(n)


def mol(n, color, r2=False):
    """Molécula de dos átomos iguales (520×300): oxígeno rojo."""
    z = Lz(n, 520, 300, **SOL)
    for x in (190, 330):
        z(f'<circle cx="{x}" cy="150" r="115" fill="{z.rad((x - 40, 110), 150, [(0, mix(color, "#ffffff", 0.6)), (0.4, color), (1, mix(color, "#000000", 0.5))])}"/>')
    z('<ellipse cx="150" cy="100" rx="30" ry="18" fill="#ffffff" opacity="0.6"/><ellipse cx="290" cy="100" rx="30" ry="18" fill="#ffffff" opacity="0.6"/>')
    z.guardar(textura=False)
    return _a(n)


def sal(n="sal"):
    """Cristal de sal (300×300): cubo blanco translúcido."""
    z = Lz(n, 300, 300, **SOL)
    z('<path d="M60 110 L150 60 L240 110 L150 160 Z" fill="#ffffff"/>',
      '<path d="M60 110 L150 160 L150 260 L60 210 Z" fill="#d8e4ee"/>',
      '<path d="M240 110 L150 160 L150 260 L240 210 Z" fill="#aabccc"/>',
      '<path d="M60 110 L150 60 L240 110" stroke="#ffffff" stroke-width="5" fill="none"/>')
    z.guardar(textura=False)
    return _a(n)


def bote_pintura(n="bote_pintura"):
    """Bote de pintura color cobre con una brocha (600×600)."""
    z = Lz(n, 600, 600, **SOL)
    sombra_suelo(z, 300, 580, 230)
    z(f'<path d="M120 220 L480 220 L450 570 L150 570 Z" fill="{z.lin((120, 0), (480, 0), [(0, "#e8ecf2"), (0.5, "#b8c0cc"), (1, "#6a7480")])}"/>',
      '<ellipse cx="300" cy="220" rx="180" ry="44" fill="#5a6470"/>',
      f'<ellipse cx="300" cy="226" rx="160" ry="34" fill="{z.rad((260, 216), 170, [(0, "#ffb47a"), (1, "#a8501e")])}"/>',
      '<path d="M170 240 Q180 330 172 360 Q166 372 160 360 Q156 300 150 246 Z" fill="#c8703a"/>',
      '<path d="M300 220 Q380 120 420 30" stroke="#8a5a2a" stroke-width="26" stroke-linecap="round" fill="none"/>',
      '<path d="M280 200 L330 230 L350 196 L300 170 Z" fill="#c8703a"/>',
      '<path d="M160 300 L440 300" stroke="#ffffff" stroke-width="10" opacity="0.4"/>')
    z.guardar(textura=True)
    return _a(n)


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (≈500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    if not os.path.exists(os.path.join(dirsvg, "bergantin.svg")):   # bergantín y mar abierto del banco 2026-12-09-banco-l
        Lm = _carga("ilus_1209l", ("lotes", "2026-12-09-banco-l", "generadores", "ilus_1209l.py"))
        ilus.OUT = dirsvg
        Lm.bergantin()
        Lm2 = IE.Lienzo("bg_mar_abierto", 1080, 1920, 9950 + 5 * 13)
        Lm.bg_mar_abierto(Lm2)
        Lm2.guardar(dirsvg, "bg_mar_abierto")
    ilus.OUT = dirsvg
    _a("bergantin"); _a("bg_mar_abierto")
    # 01
    pluton(); pluton_latido(); pluton_corte(); sonda(); celda_corte(); lampara_lava("lava_a", 0); lampara_lava("lava_b", 1)
    montana_hielo(); mol_n2(); dedo_una()
    _filtrada("termometro", "termometro_frio", FRIO_F)
    # 02
    perro("perro_quieto", "quieto"); perro("perro_a", "corre_a"); perro("perro_b", "corre_b"); perro_cara()
    _filtrada("perro_quieto", "perro_gris", GRIS)
    pelota("pelota_roja", "#e0322a"); pelota("pelota_azul", "#2a62e0")
    _filtrada("pelota_roja", "pelota_roja_perro", PERRO); _filtrada("pelota_azul", "pelota_azul_perro", PERRO)
    juguete("juguete_rojo", "#e0322a"); juguete("juguete_azul", "#2a62e0")
    _filtrada("juguete_rojo", "juguete_rojo_perro", PERRO)
    paneles("paneles_ay", ("#2a62e0", "#2a62e0", "#f2d23a")); paneles("paneles_rv", ("#4ab83a", "#4ab83a", "#e0322a"))
    _filtrada("paneles_rv", "paneles_rv_perro", PERRO)
    premio()
    conos("conos_persona", ("#ff4a3a", "#4ad84a", "#3a7aff"), 3); conos("conos_perro", ("#3a7aff", "#ffd23a"), 2)
    espectro("espectro_persona", ("#7a3aff", "#2a6aff", "#2ad8d8", "#3ad83a", "#ffe23a", "#ff9a2a", "#ff3a2a"))
    espectro("espectro_perro", ("#2a3a9a", "#7aaaff", "#b0b0b0", "#f0e08a", "#c8a84a", "#4a4a40"))
    T25.p_de_pie("cientifico", CIENTIFICO, 3, "sorpresa", 0, luz=SALA)
    T25.p_de_pie("cientifico_b", CIENTIFICO, 1, "concentrada", 0, luz=SALA)
    # 03
    for t in ("cobre", "oscura", "verde"):
        estatua(f"estatua_{t}", t)
        estatua_cara(f"cara_{t}", t)
    pedestal(); moneda(); monedas_canto(); chapa("chapa_0", 0); chapa("chapa_1", 1); chapa("chapa_2", 2); cajas()
    mol("mol_o2", "#e8402e"); sal(); bote_pintura()
    fondos = ((bg_pluton, {}, "bg_pluton"), (bg_celdas, {}, "bg_celdas"), (bg_parque, {}, "bg_parque"), (bg_puerto, {}, "bg_puerto"),
              (bg_puerto, {"lluvia": True}, "bg_puerto_lluvia"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9700 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
        _a(nombre)
    _filtrada("bg_parque", "bg_parque_gris", GRIS)
    _filtrada("bg_parque", "bg_parque_perro", PERRO)
    _filtrada("bg_parque", "bg_parque_noche", NOCHE_F)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
