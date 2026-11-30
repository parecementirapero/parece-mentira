"""Ilustraciones del lote 2026-11-29-tarde (Agente 20:00 (Jorge)), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1128t.generar`, que trae el del vídeo largo y los lotes 25..28-tarde) y añade solo
las piezas nuevas: 01 nadie sonreía en las fotos antiguas · 02 el Olympus Mons · 03 los fosfenos.
Uso: python3 ilus_1129t.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL3, PIEL4, mix  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1128t", os.path.join(RAIZ, "lotes", "2026-11-28-tarde", "generadores", "ilus_1128t.py"))
T28 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T28)
T25 = T28.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
MARTE = dict(luz=(-0.7, -0.7), rim="#ffd0a0")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


# =========================================================================== 01 · fotos antiguas
def camara_fuelle(n="camara_fuelle", tela=True):
    """Cámara de estudio del siglo XIX: caja de madera con fuelle, objetivo de latón y trípode; tela negra encima."""
    w, h = 700, 1000
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 350, 975, 260, 28)
    pata = mat("#7a5232", "#b07a4a", "#3a2414")
    for x0, x1 in ((350, 140), (350, 560), (350, 360)):
        z(f'<path d="M{x0 - 14} 520 L{x1 - 12} 970 L{x1 + 12} 970 L{x0 + 14} 520 Z" fill="{z.lin((x1 - 12, 0), (x1 + 12, 0), [(0, pata["s"]), (0.5, pata["l"]), (1, pata["s"])])}"/>')
    z(f'<rect x="300" y="500" width="100" height="40" rx="8" fill="#3a2414"/>')
    mad = mat("#8a5a34", "#c8925a", "#4a2a14")
    # caja trasera
    z(f'<rect x="400" y="250" width="200" height="270" rx="10" fill="{z.lin((400, 0), (600, 0), [(0, mad["l"]), (1, mad["s"])])}"/>',
      f'<rect x="420" y="270" width="160" height="230" rx="6" fill="none" stroke="#3a2414" stroke-width="6" opacity="0.6"/>')
    # fuelle (pliegues)
    for k in range(7):
        x = 200 + k * 30
        hh = 200 + k * 10
        z(f'<rect x="{x}" y="{385 - hh / 2}" width="32" height="{hh}" fill="{"#1a1614" if k % 2 else "#2e2824"}"/>')
    # frontal y objetivo
    z(f'<rect x="170" y="270" width="40" height="230" rx="6" fill="{z.lin((170, 0), (210, 0), [(0, mad["l"]), (1, mad["s"])])}"/>')
    lat = mat("#b8902e", "#ffe08a", "#5a400e")
    z(f'<rect x="70" y="330" width="110" height="110" rx="10" fill="{z.lin((0, 330), (0, 440), [(0, lat["l"]), (0.5, lat["b"]), (1, lat["s"])])}"/>',
      f'<ellipse cx="70" cy="385" rx="22" ry="52" fill="{z.lin((48, 0), (92, 0), [(0, "#0a0c14"), (0.6, "#2a3a5a"), (1, "#0a0c14")])}"/>',
      f'<ellipse cx="64" cy="370" rx="6" ry="14" fill="#ffffff" opacity="0.6"/>')
    if tela:
        z(f'<path d="M390 230 Q500 180 640 240 L660 620 Q600 650 560 600 Q520 660 470 610 Q430 650 400 600 Z" fill="{z.lin((390, 0), (660, 0), [(0, "#2a2a30"), (0.5, "#141418"), (1, "#060608")])}"/>',
          f'<path d="M420 240 Q440 420 430 600 M520 210 Q540 420 520 620" stroke="#3a3a44" stroke-width="8" fill="none" opacity="0.7"/>')
    z(f'<path d="M180 280 Q300 262 410 272" stroke="#ffffff" stroke-width="6" opacity="0.25" fill="none"/>')
    z.guardar()
    return _a(n)


def marco_oval(n="marco_oval"):
    """Marco dorado con ventana ovalada transparente (se pone encima de un retrato)."""
    w, h = 760, 960
    z = Lz(n, w, h, **SALA)
    ox, oy, rx, ry = 380, 470, 270, 360
    oro = mat("#b88a2e", "#ffe48a", "#5a3e0e")
    d = f'M0 0 H{w} V{h} H0 Z M{ox - rx} {oy} A{rx} {ry} 0 1 0 {ox + rx} {oy} A{rx} {ry} 0 1 0 {ox - rx} {oy} Z'
    z(f'<path d="M30 30 H{w - 30} V{h - 30} H30 Z M{ox - rx} {oy} A{rx} {ry} 0 1 0 {ox + rx} {oy} A{rx} {ry} 0 1 0 {ox - rx} {oy} Z" fill-rule="evenodd" fill="#e8dcc0"/>')
    z(f'<path d="{d}" fill-rule="evenodd" fill="none"/>')
    # marco exterior
    z(f'<path d="M0 0 H{w} V{h} H0 Z M30 30 V{h - 30} H{w - 30} V30 Z" fill-rule="evenodd" fill="{z.lin((0, 0), (w, h), [(0, oro["l"]), (0.4, oro["b"]), (0.7, oro["s"]), (1, oro["b"])])}"/>',
      f'<rect x="14" y="14" width="{w - 28}" height="{h - 28}" fill="none" stroke="#ffe8a0" stroke-width="4" opacity="0.7"/>')
    for k in range(18):
        a = k / 18 * 2 * math.pi
        z(f'<circle cx="{F(ox + (rx + 22) * math.cos(a))}" cy="{F(oy + (ry + 22) * math.sin(a))}" r="7" fill="#c8a050" opacity="0.8"/>')
    z(f'<ellipse cx="{ox}" cy="{oy}" rx="{rx}" ry="{ry}" fill="none" stroke="{oro["b"]}" stroke-width="14"/>',
      f'<ellipse cx="{ox}" cy="{oy}" rx="{rx}" ry="{ry}" fill="none" stroke="#5a3e0e" stroke-width="3" opacity="0.6"/>')
    z.guardar(textura=False)
    return _a(n)


def marco_cuadro(n="marco_cuadro"):
    """Marco de cuadro dorado y ancho, con la ventana rectangular transparente."""
    w, h = 800, 1000
    z = Lz(n, w, h, **SALA)
    oro = mat("#a8782a", "#ffd870", "#4a300a")
    z(f'<path d="M0 0 H{w} V{h} H0 Z M90 90 V{h - 90} H{w - 90} V90 Z" fill-rule="evenodd" fill="{z.lin((0, 0), (w, h), [(0, oro["l"]), (0.35, oro["b"]), (0.65, oro["s"]), (1, oro["b"])])}"/>')
    for k, c in ((20, "#ffe8a0"), (50, "#5a3a0e"), (70, "#e8c060"), (86, "#3a2408")):
        z(f'<rect x="{k}" y="{k}" width="{w - 2 * k}" height="{h - 2 * k}" fill="none" stroke="{c}" stroke-width="5" opacity="0.8"/>')
    for (x, y) in ((45, 45), (w - 45, 45), (45, h - 45), (w - 45, h - 45)):
        z(f'<circle cx="{x}" cy="{y}" r="26" fill="{oro["l"]}"/><circle cx="{x}" cy="{y}" r="12" fill="{oro["s"]}"/>')
    z.guardar(textura=False)
    return _a(n)


def marco_foto(n="marco_foto"):
    """Foto instantánea con borde blanco (ventana transparente)."""
    w, h = 700, 820
    z = Lz(n, w, h, **SALA)
    z(f'<path d="M0 0 H{w} V{h} H0 Z M40 40 V660 H{w - 40} V40 Z" fill-rule="evenodd" fill="#faf8f2"/>',
      f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="none" stroke="#c8c4b8" stroke-width="3"/>',
      f'<rect x="40" y="40" width="{w - 80}" height="620" fill="none" stroke="#d8d4c8" stroke-width="3"/>')
    z.guardar(textura=False)
    return _a(n)


def fondo_plano(n, c1, c2, w=700, h=900):
    """Fondo de retrato (lo que se ve detrás de la persona dentro del marco)."""
    z = Lz(n, w, h, **SALA)
    z(f'<rect width="{w}" height="{h}" fill="{z.rad((w * 0.45, h * 0.4), max(w, h) * 0.7, [(0, c1), (1, c2)])}"/>')
    z.guardar()
    return _a(n)


def bg_estudio_1800(L, sem=711):
    """Estudio de fotografía del siglo XIX: cortinaje oscuro, columna, telón pintado, claraboya y suelo de madera."""
    w, h = L.w, L.h
    ys = 1420
    L.add(L.rect(L.lg((0, "#3a2a22"), (1, "#1a120e")), h=ys + 20))
    # telón pintado (paisaje difuso)
    L.add(f'<rect x="180" y="380" width="720" height="{ys - 380}" fill="{L.lg((0, "#8a8a7a"), (0.55, "#6a6a5a"), (1, "#4a4436"))}"/>',
          f'<path d="M180 1000 Q400 900 600 980 T900 940 L900 {ys} L180 {ys} Z" fill="#4a4a3a" opacity="0.7"/>',
          f'<ellipse cx="420" cy="760" rx="160" ry="220" fill="#5a5a48" opacity="0.6"/>')
    # claraboya (luz desde arriba izquierda)
    L.add(f'<path d="M0 0 L520 0 L380 260 L0 300 Z" fill="#c8d4dc" opacity="0.35"/>')
    L.add(L.luz(300, 300, 700, 900, "#fff0d0", 0.45))
    # cortinas
    for x0, s in ((0, 1), (w, -1)):
        for k in range(6):
            x = x0 + s * (30 + k * 34)
            L.add(f'<path d="M{x} 0 Q{x + s * 20} {ys / 2} {x + s * 8} {ys + 20}" stroke="{"#5a1a1a" if k % 2 else "#7a2a24"}" stroke-width="40" fill="none"/>')
        L.add(f'<path d="M{x0} 0 L{x0 + s * 240} 0 Q{x0 + s * 150} 500 {x0 + s * 230} {ys + 20} L{x0} {ys + 20} Z" fill="#000" opacity="0.25"/>')
    # columna a la derecha
    L.add(f'<rect x="760" y="760" width="110" height="{ys - 760}" fill="{L.lg((0, "#d8ccb4"), (0.5, "#f4ead4"), (1, "#a89878"), x1=0, y1=0, x2=1, y2=0)}"/>',
          f'<rect x="740" y="730" width="150" height="40" fill="#e8dcc4"/><rect x="740" y="{ys - 40}" width="150" height="40" fill="#c8b898"/>')
    L.add(f'<rect x="-20" y="{ys}" width="{w + 40}" height="{h - ys + 20}" fill="{L.lg((0, "#6a4628"), (1, "#2a180c"))}"/>')
    for k in range(9):
        L.add(f'<path d="M{-200 + k * 180} {ys} L{-500 + k * 260} {h}" stroke="#2a180c" stroke-width="4" opacity="0.6"/>')
    L.add(L.oscuridad(w / 2, ys - 500, w * 0.9, h * 0.9, color="#0a0604", op=0.6, medio=0.18))
    return {}


def camara_caja(n="camara_caja"):
    """Cámara de cajón sencilla de finales del XIX (cuero marrón, objetivo pequeño), sin marca."""
    w, h = 600, 520
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 300, 500, 250, 20)
    c = mat("#5a3420", "#8a5a3a", "#2a160a")
    z(f'<rect x="60" y="80" width="480" height="400" rx="26" fill="{z.lin((60, 0), (540, 0), [(0, c["l"]), (0.6, c["b"]), (1, c["s"])])}"/>')
    r = random.Random(5)
    for _ in range(160):
        z(f'<circle cx="{F(r.uniform(70, 530))}" cy="{F(r.uniform(90, 470))}" r="{F(r.uniform(1, 3))}" fill="#000" opacity="0.15"/>')
    z(f'<rect x="60" y="80" width="480" height="40" rx="20" fill="#3a2010"/>',
      f'<circle cx="300" cy="300" r="110" fill="#1a1a1a"/><circle cx="300" cy="300" r="80" fill="{z.rad((280, 280), 90, [(0, "#4a6a9a"), (0.6, "#1a2a4a"), (1, "#05070c")])}"/>',
      f'<circle cx="270" cy="270" r="18" fill="#ffffff" opacity="0.6"/>',
      f'<rect x="440" y="40" width="60" height="50" rx="8" fill="#b8b8b8"/><rect x="120" y="130" width="90" height="60" rx="8" fill="#0a0a10"/>',
      f'<path d="M80 100 Q300 86 520 100" stroke="#ffffff" stroke-width="6" opacity="0.2" fill="none"/>')
    z.guardar()
    return _a(n)


def ciruela(n="ciruela"):
    """Ciruela morada con hoja y brillo."""
    w, h = 500, 560
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 250, 535, 170, 20)
    z(f'<path d="M250 140 C380 130 450 260 430 370 C410 480 320 530 250 530 C170 530 80 470 70 360 C60 250 130 140 250 140 Z" fill="{z.rad((190, 260), 330, [(0, "#a04a9a"), (0.5, "#5a1a5a"), (1, "#1a0620")])}"/>',
      f'<path d="M250 150 C240 260 250 400 260 520" stroke="#2a0a2a" stroke-width="6" fill="none" opacity="0.5"/>',
      f'<ellipse cx="170" cy="250" rx="40" ry="70" fill="#ffffff" opacity="0.28" transform="rotate(20 170 250)"/>',
      f'<path d="M250 150 Q256 100 270 70" stroke="#5a3a1a" stroke-width="12" fill="none" stroke-linecap="round"/>',
      f'<path d="M268 80 Q350 20 420 70 Q350 120 268 80 Z" fill="{z.lin((268, 0), (420, 0), [(0, "#3a7a2a"), (1, "#8acb5a")])}"/>')
    z.guardar()
    return _a(n)


def diente(n="diente"):
    """Muela grande, algo amarillenta."""
    w, h = 460, 560
    z = Lz(n, w, h, **SALA)
    z(f'<path d="M70 120 C70 40 200 40 230 80 C260 40 390 40 390 120 C400 230 360 300 340 420 C330 520 280 530 270 440 C262 380 250 350 230 350 C210 350 198 380 190 440 C180 530 130 520 120 420 C100 300 60 230 70 120 Z" '
      f'fill="{z.rad((180, 160), 380, [(0, "#fffaf0"), (0.55, "#efe2c0"), (1, "#b8a070")])}" stroke="#a89060" stroke-width="4"/>',
      f'<ellipse cx="150" cy="140" rx="40" ry="60" fill="#ffffff" opacity="0.55"/>')
    z.guardar()
    return _a(n)


# personas del siglo XIX (en tonos sepia: así el retrato ya parece una foto antigua)
SEPIA_P = dict(b="#c4a07c", s="#8a6a4a", l="#e4ccaa")
SEP_H = _pj(nombre="sep_h", peinado="corto", pelo="#3a2a1c", barba="#3a2a1c", piel=SEPIA_P, iris="#3a2a1c", labio="#9a7458",
            top=mat("#2a2018", "#5a4632", "#120c08"), prenda="chaqueta", pant=mat("#2a2018"), calzado="zapato", bota=mat("#1a120c"), edad=45)
SEP_M = _pj(nombre="sep_m", fem=True, peinado="mono", pelo="#2e2016", piel=SEPIA_P, iris="#3a2a1c", labio="#9a7458",
            top=mat("#3a2c20", "#6a5440", "#18100a"), prenda="chaqueta", pant=mat("#2a2018"), calzado="zapato", bota=mat("#1a120c"), edad=35)
PINT = _pj(nombre="pint", peinado="corto", pelo="#4a3020", barba="#4a3020", piel=dict(b="#e0b08a", s="#a07050", l="#f4d0b0"),
           top=mat("#1a1a2a", "#3a3a5a", "#08080e"), prenda="chaqueta", edad=50)
HOY = _pj(nombre="hoy", fem=True, peinado="melena", pelo="#6a3a1e", piel=PIEL4, iris="#3d6a5a",
          top=mat("#e0a92e", "#ffd060", "#8a6010"), prenda="camiseta", edad=27)
HOY2 = _pj(nombre="hoy2", peinado="rizado", pelo="#1a120c", piel=PIEL3, top=mat("#2f6fb0", "#5a9ae0", "#123a6a"), prenda="camiseta", edad=30)


# =========================================================================== 02 · Olympus Mons
def bg_marte(L, sem=721, cima=False):
    """Llanura de Marte: cielo color caramelo, suelo rojizo con piedras y colinas lejanas. `cima`: cielo oscuro y llano infinito."""
    w, h = L.w, L.h
    yh = 1050 if not cima else 1120
    r = random.Random(sem)
    if cima:
        L.add(L.rect(L.lg((0, "#0a0610"), (0.5, "#3a1c1c"), (1, "#c88a5a")), h=yh + 10))
        L.add(L.polvo(80, 0, 0, w, yh * 0.5, "#ffffff", 1.8, 0.6, sem=sem))
    else:
        L.add(L.rect(L.lg((0, "#7a5a4a"), (0.6, "#c89a72"), (1, "#e8c49a")), h=yh + 10))
        L.add(L.luz(780, 360, 300, 300, "#fff0d8", 0.35))
        L.add(f'<circle cx="780" cy="360" r="34" fill="#fff4e0" opacity="0.85"/>')
        L.add(f'<path d="M-20 {yh} Q200 {yh - 70} 420 {yh - 30} T880 {yh - 50} T{w + 20} {yh - 20} L{w + 20} {yh + 20} L-20 {yh + 20} Z" fill="#9a5a3a" opacity="0.6"/>')
    L.add(f'<path d="M-20 {yh} Q{w / 2} {yh - (14 if cima else 0)} {w + 20} {yh} L{w + 20} {h} L-20 {h} Z" fill="{L.lg((0, "#c8784a"), (0.4, "#a4522e"), (1, "#5a2414"))}"/>')
    L.add(L.bruma(yh + 10, 80, "#e8b48a", 0.45))
    for _ in range(60):
        y = r.uniform(yh + 30, h)
        s = 0.2 + (y - yh) / (h - yh)
        x = r.uniform(-20, w + 20)
        rr = r.uniform(8, 30) * s
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr * 1.4:.0f}" ry="{rr * 0.7:.0f}" fill="#3a160a" opacity="0.55"/>'
              f'<ellipse cx="{x - rr * 0.3:.0f}" cy="{y - rr * 0.25:.0f}" rx="{rr * 0.8:.0f}" ry="{rr * 0.35:.0f}" fill="#e89a6a" opacity="0.5"/>')
    L.add(L.oscuridad(w / 2, yh, w, h * 0.9, color="#1a0804", op=0.45, medio=0.1))
    return {}


def volcan(n="olympus", w=1800, h=620):
    """El Olympus Mons de lado: escudo enorme y bajo, acantilados en el borde y caldera arriba."""
    z = Lz(n, w, h, **MARTE)
    base = h - 20
    pts = [(0, base), (90, base - 30), (150, base - 190), (300, base - 260), (600, base - 380), (820, base - 450),
           (870, base - 440), (930, base - 452), (1180, base - 370), (1500, base - 250), (1650, base - 190), (1710, base - 40), (w, base)]
    d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts) + " Z"
    z(f'<path d="{d}" fill="{z.lin((0, base - 460), (0, base), [(0, "#e09068"), (0.35, "#b4643c"), (1, "#5a2414")])}"/>')
    z(f'<path d="{d}" fill="{z.lin((0, 0), (w, 0), [(0, "#ffffff", 0.18), (0.45, "#ffffff", 0.05), (1, "#000000", 0.35)])}"/>')
    # coladas de lava antiguas
    r = random.Random(9)
    for k in range(26):
        x = r.uniform(250, 1550)
        y0 = base - 420 + abs(x - 875) * 0.28
        z(f'<path d="M{F(x)} {F(y0)} Q{F(x + r.uniform(-60, 60))} {F((y0 + base) / 2)} {F(x + r.uniform(-120, 120))} {F(base - 40)}" stroke="#6a2a14" stroke-width="{F(r.uniform(3, 8))}" fill="none" opacity="0.35"/>')
    # acantilados (borde oscuro)
    z(f'<path d="M90 {base - 30} L150 {base - 190} L190 {base - 200} L140 {base - 20} Z" fill="#3a140a" opacity="0.8"/>',
      f'<path d="M1650 {base - 190} L1710 {base - 40} L1660 {base - 20} L1610 {base - 180} Z" fill="#2a0e06" opacity="0.85"/>')
    # caldera
    z(f'<path d="M820 {base - 450} Q875 {base - 420} 930 {base - 452}" stroke="#3a140a" stroke-width="10" fill="none"/>')
    z(f'<path d="M600 {base - 380} L820 {base - 450} L870 {base - 440}" stroke="#ffd8b0" stroke-width="5" fill="none" opacity="0.6"/>')
    z.guardar()
    return _a(n)


def everest(n="everest", w=420, h=360):
    """Una montaña terrestre puntiaguda con nieve (el Everest, sin rótulo)."""
    z = Lz(n, w, h, luz=(-0.7, -0.7), rim="#ffffff")
    b = h - 10
    z(f'<path d="M0 {b} L150 120 L210 20 L270 110 L320 90 L{w} {b} Z" fill="{z.lin((0, 0), (w, 0), [(0, "#8a95a8"), (0.5, "#5a6478"), (1, "#2a3040")])}"/>',
      f'<path d="M150 120 L210 20 L270 110 L240 100 L215 140 L190 110 L170 150 Z" fill="#ffffff"/>',
      f'<path d="M210 20 L270 110 L320 90 L340 140 L290 150 L250 120 Z" fill="#c8d4e4"/>',
      f'<path d="M210 20 L200 {b}" stroke="#2a3040" stroke-width="4" opacity="0.4"/>')
    z.guardar()
    return _a(n)


def caldera(n="caldera"):
    """La cima vista desde arriba: seis cráteres hundidos uno dentro de otro."""
    w = h = 1000
    z = Lz(n, w, h, **MARTE)
    z(f'<circle cx="500" cy="500" r="490" fill="{z.rad((420, 420), 600, [(0, "#d88a5e"), (0.7, "#a4522e"), (1, "#6a2a14", 0)])}"/>')
    for (cx, cy, r, k) in ((500, 500, 330, 0), (420, 450, 220, 1), (590, 560, 200, 2), (470, 600, 150, 3), (600, 420, 130, 4), (520, 500, 90, 5)):
        z(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{z.rad((cx + r * 0.3, cy + r * 0.3), r * 1.1, [(0, "#c87850"), (0.7, "#7a3418"), (1, "#3a1206")])}"/>',
          f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#ffd0a8" stroke-width="5" opacity="0.5" stroke-dasharray="{r * 1.6} {r * 5}"/>',
          f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#2a0a04" stroke-width="4" opacity="0.6"/>')
    z.guardar()
    return _a(n)


def marte_globo(n="marte_globo"):
    """Marte entero, con el gran volcán como un bulto con sombra."""
    w = h = 900
    z = Lz(n, w, h, **MARTE)
    z(f'<circle cx="450" cy="450" r="430" fill="{z.rad((340, 330), 560, [(0, "#f0a070"), (0.5, "#c0582e"), (1, "#3a1008")])}"/>')
    r = random.Random(4)
    for _ in range(14):
        x, y = r.uniform(150, 750), r.uniform(150, 750)
        if math.hypot(x - 450, y - 450) < 380:
            z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(30, 90))}" ry="{F(r.uniform(15, 40))}" fill="#6a2a14" opacity="0.35"/>')
    z(f'<ellipse cx="450" cy="105" rx="150" ry="40" fill="#ffffff" opacity="0.7"/>',
      f'<circle cx="330" cy="380" r="60" fill="{z.rad((310, 360), 70, [(0, "#ffc8a0"), (1, "#a04a24")])}"/><circle cx="330" cy="380" r="14" fill="#5a1a0a"/>',
      f'<path d="M30 450 A420 420 0 0 0 870 450" fill="none" stroke="#ffd0b0" stroke-width="10" opacity="0.15"/>')
    z.guardar(textura=False)
    return _a(n)


def corte(n, marte=True):
    """Corte del terreno: corteza, columna de magma que sube y volcán(es) encima. Tierra: tres volcanes en fila (la placa se mueve)."""
    w, h = 1000, 900
    z = Lz(n, w, h, **MARTE)
    z(f'<rect y="420" width="{w}" height="{h - 420}" fill="{z.lin((0, 420), (0, h), [(0, "#7a4a2e" if marte else "#5a5a4a"), (1, "#2a1408" if marte else "#1a1a14")])}"/>')
    for k in range(6):
        z(f'<path d="M0 {470 + k * 60} Q500 {450 + k * 60 + (k % 2) * 20} {w} {470 + k * 60}" stroke="#000" stroke-width="3" opacity="0.2" fill="none"/>')
    z(f'<path d="M500 {h} C460 760 540 640 500 430" stroke="{z.lin((0, h), (0, 420), [(0, "#ffde5a"), (1, "#ff5a1a")])}" stroke-width="70" fill="none" stroke-linecap="round"/>')
    z(f'<ellipse cx="500" cy="{h}" rx="220" ry="90" fill="{z.rad((500, h), 220, [(0, "#ffe08a"), (0.6, "#ff6a1a", 0.8), (1, "#ff3a00", 0)])}"/>')
    roca = "#b4643c" if marte else "#6a6a5a"
    if marte:
        z(f'<path d="M80 425 Q300 300 470 250 Q500 240 530 250 Q700 300 920 425 Z" fill="{z.lin((0, 240), (0, 425), [(0, "#e09068"), (1, roca)])}"/>',
          f'<path d="M470 250 Q500 268 530 250" stroke="#3a1006" stroke-width="10" fill="none"/>')
    else:
        for k, (x, s) in enumerate(((220, 0.45), (500, 0.7), (760, 1.0))):
            on = k == 2
            z(f'<path d="M{x - 150 * s} 425 L{x - 30 * s} {425 - 220 * s} L{x + 30 * s} {425 - 220 * s} L{x + 150 * s} 425 Z" fill="{roca if not on else "#8a6a4a"}" opacity="{0.6 if not on else 1}"/>')
            if on:
                z(f'<path d="M{x - 28} {425 - 220} Q{x} {425 - 300} {x + 28} {425 - 220}" fill="#ff7a2a" opacity="0.9"/>')
        z(f'<path d="M500 {h} C620 760 700 640 760 430" stroke="#ff7a2a" stroke-width="44" fill="none" stroke-linecap="round" opacity="0.9"/>')
    z(f'<rect width="{w}" height="420" fill="{"#c89a72" if marte else "#8ac0e8"}" opacity="0"/>')
    z.guardar()
    return _a(n)


# =========================================================================== 03 · fosfenos
def fosfenos(n, tipo=0, sem=1):
    """Lo que se ve con los ojos cerrados: 0 puntos de colores · 1 cuadrícula que brilla · 2 manchas · 3 anillo de color."""
    w = h = 1000
    z = Lz(n, w, h, **SALA)
    r = random.Random(sem)
    cols = ["#2ff3ff", "#ff3df2", "#d8ff5a", "#ffb15e", "#7a8aff"]
    if tipo == 0:
        for _ in range(90):
            x, y, rr = r.uniform(60, 940), r.uniform(60, 940), r.uniform(6, 22)
            c = r.choice(cols)
            z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr * 3)}" fill="{z.rad((x, y), rr * 3, [(0, c, 0.6), (1, c, 0)])}"/><circle cx="{F(x)}" cy="{F(y)}" r="{F(rr * 0.5)}" fill="#ffffff" opacity="0.9"/>')
    elif tipo == 1:
        for i in range(10):
            for j in range(10):
                x, y = 70 + i * 96 + (j % 2) * 20, 70 + j * 96
                if r.random() < 0.75:
                    c = cols[(i + j) % len(cols)]
                    z(f'<rect x="{F(x - 34)}" y="{F(y - 34)}" width="68" height="68" rx="10" fill="{c}" opacity="{r.uniform(0.25, 0.7):.2f}" transform="rotate({F(r.uniform(-8, 8))} {F(x)} {F(y)})"/>')
        z(f'<circle cx="500" cy="500" r="490" fill="{z.rad((500, 500), 500, [(0, "#000000", 0), (0.7, "#000000", 0), (1, "#000000", 0.9)])}"/>')
    elif tipo == 2:
        for _ in range(14):
            x, y, rr = r.uniform(150, 850), r.uniform(150, 850), r.uniform(80, 200)
            c = r.choice(cols)
            z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(rr)}" ry="{F(rr * r.uniform(0.5, 1))}" fill="{z.rad((x, y), rr, [(0, c, 0.55), (1, c, 0)])}"/>')
    else:
        z(f'<circle cx="500" cy="500" r="330" fill="none" stroke="{z.lin((170, 0), (830, 0), [(0, "#ff3df2"), (0.33, "#ffd23f"), (0.66, "#2ff3ff"), (1, "#7a8aff")])}" stroke-width="70" opacity="0.85"/>',
          f'<circle cx="500" cy="500" r="330" fill="none" stroke="#ffffff" stroke-width="16" opacity="0.6"/>',
          f'<circle cx="500" cy="500" r="420" fill="none" stroke="#ff3df2" stroke-width="30" opacity="0.2"/>')
    z.guardar(textura=False)
    return _a(n)


def corte_ojo(n="corte_ojo"):
    """Ojo cortado de lado: córnea y cristalino a la izquierda, retina brillante al fondo y nervio óptico hacia la derecha."""
    w, h = 1000, 760
    z = Lz(n, w, h, **SALA)
    cx, cy, R = 440, 380, 300
    z(f'<path d="M{cx + 240} {cy - 60} C{cx + 360} {cy - 50} {cx + 470} {cy - 30} {w} {cy - 40} L{w} {cy + 50} C{cx + 470} {cy + 40} {cx + 360} {cy + 60} {cx + 240} {cy + 70} Z" fill="{z.lin((0, cy - 60), (0, cy + 70), [(0, "#f0d070"), (0.5, "#d8a840"), (1, "#8a6a20")])}"/>')
    z(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((cx - 80, cy - 90), R * 1.2, [(0, "#ffffff"), (0.7, "#f0e6e0"), (1, "#c8a8a0")])}"/>',
      f'<circle cx="{cx}" cy="{cy}" r="{R - 26}" fill="{z.rad((cx - 40, cy), R, [(0, "#1a1430"), (1, "#0a0816")])}"/>')
    # retina (arco del fondo) con células
    z(f'<path d="M{cx + 90} {cy - 255} A{R - 30} {R - 30} 0 0 1 {cx + 90} {cy + 255}" stroke="#ff5a8a" stroke-width="26" fill="none"/>')
    for k in range(40):
        a = -1.25 + k * 2.5 / 39
        x1, y1 = cx + (R - 40) * math.cos(a), cy + (R - 40) * math.sin(a)
        x2, y2 = cx + (R - 70) * math.cos(a), cy + (R - 70) * math.sin(a)
        z(f'<line x1="{F(x1)}" y1="{F(y1)}" x2="{F(x2)}" y2="{F(y2)}" stroke="#ffb0c8" stroke-width="6" stroke-linecap="round"/>')
    # córnea, iris y cristalino
    z(f'<path d="M{cx - R + 30} {cy - 130} Q{cx - R - 70} {cy} {cx - R + 30} {cy + 130}" fill="#bfe8ff" opacity="0.55" stroke="#ffffff" stroke-width="4"/>',
      f'<path d="M{cx - R + 40} {cy - 150} L{cx - R + 40} {cy - 50} M{cx - R + 40} {cy + 50} L{cx - R + 40} {cy + 150}" stroke="#4a8a6a" stroke-width="22"/>',
      f'<ellipse cx="{cx - R + 90} " cy="{cy}" rx="46" ry="110" fill="{z.rad((cx - R + 80, cy - 30), 120, [(0, "#ffffff", 0.95), (1, "#a8d8f0", 0.7)])}"/>')
    z(f'<circle cx="{cx - 80}" cy="{cy - 120}" r="40" fill="#ffffff" opacity="0.08"/>')
    z.guardar()
    return _a(n)


def celulas(n="celulas_retina"):
    """Primer plano de la retina: fila de células alargadas (bastones y conos) que se encienden."""
    w, h = 1000, 700
    z = Lz(n, w, h, **SALA)
    z(f'<rect width="{w}" height="{h}" rx="40" fill="{z.lin((0, 0), (0, h), [(0, "#2a0e1e"), (1, "#14060e")])}"/>')
    r = random.Random(7)
    for k in range(16):
        x = 50 + k * 60
        cono = k % 3 == 1
        top = 160 + r.uniform(-20, 20)
        z(f'<path d="M{x - 18} 560 L{x - 18} {top + (60 if cono else 0)} Q{x} {top - 30 if not cono else top + 10} {x + 18} {top + (60 if cono else 0)} L{x + 18} 560 Z" fill="{z.lin((x - 18, 0), (x + 18, 0), [(0, "#c85a7a"), (0.5, "#ffb0c8"), (1, "#8a2a4a")])}"/>',
          f'<circle cx="{x}" cy="600" r="16" fill="#ff7aa0"/>')
    z(f'<path d="M0 640 Q500 610 {w} 640" stroke="#ffd0e0" stroke-width="8" fill="none" opacity="0.6"/>')
    z.guardar()
    return _a(n)


def particula(n="particula"):
    """Partícula rápida del espacio con estela (para los astronautas)."""
    w, h = 600, 120
    z = Lz(n, w, h, **SALA)
    z(f'<path d="M0 60 L560 52 L560 68 Z" fill="{z.lin((0, 0), (560, 0), [(0, "#2ff3ff", 0), (1, "#2ff3ff", 0.9)])}"/>',
      f'<circle cx="560" cy="60" r="30" fill="{z.rad((560, 60), 30, [(0, "#ffffff"), (0.4, "#7df9ff"), (1, "#2ff3ff", 0)])}"/>')
    z.guardar(textura=False)
    return _a(n)


GRIEGO = _pj(nombre="griego", peinado="rizado", pelo="#e8e4dc", barba="#e8e4dc", piel=PIEL2, top=mat("#f0ece0", "#ffffff", "#b8b0a0"),
             prenda="camiseta", edad=60)
NEWTON = _pj(nombre="newton", peinado="melena", pelo="#d8d4cc", piel=dict(b="#e8c0a0", s="#b08060", l="#f8dcc4"), top=mat("#4a2a1a", "#7a4a30", "#1a0a04"),
             prenda="chaqueta", edad=50)
FROTA = _pj(nombre="frota", peinado="corto", pelo="#2a1a10", piel=PIEL2, top=mat("#2f6fb0", "#5a9ae0", "#123a6a"), prenda="camiseta", edad=28)


def generar(dirsvg):
    T28.generar(dirsvg)
    ilus.OUT = dirsvg
    camara_fuelle(); camara_fuelle("camara_fuelle_sin", tela=False); marco_oval(); marco_cuadro(); marco_foto(); camara_caja(); ciruela(); diente()
    fondo_plano("fondo_sepia", "#d8c4a0", "#7a6448"); fondo_plano("fondo_cuadro", "#5a4a3a", "#1a120c"); fondo_plano("fondo_foto", "#a8d8f0", "#5a8ab0")
    _a(busto("sep_h_serio", SEP_H, "neutra", luz=SALA)); _a(busto("sep_m_seria", SEP_M, "neutra", ang=-3, luz=SALA))
    _a(busto("sep_h_sonrie", SEP_H, "rie", luz=SALA)); _a(busto("pint_serio", PINT, "neutra", ang=4, luz=SALA))
    _a(busto("prunes", SEP_M, "beber", ang=-3, luz=SALA))
    _a(busto("hoy_rie", HOY, "rie", ang=-3, luz=SALA)); _a(busto("hoy2_rie", HOY2, "feliz_ojos", ang=3, luz=SALA))
    T25.p_de_pie("sep_pie", SEP_H, 0, "neutra", 0, luz=SALA)
    volcan(); everest(); caldera(); marte_globo(); corte("corte_marte"); corte("corte_tierra", marte=False)
    fosfenos("fosf_puntos", 0, 3); fosfenos("fosf_rejilla", 1, 4); fosfenos("fosf_manchas", 2, 5); fosfenos("fosf_anillo", 3, 6)
    corte_ojo(); celulas(); particula()
    _a(busto("frota_cerrados", FROTA, "cerrados", luz=SALA)); _a(busto("frota_aprieta", FROTA, "agobio", luz=SALA))
    _a(busto("frota_sorpresa", FROTA, "sorpresa", luz=SALA))
    _a(busto("griego", GRIEGO, "pensativo", ang=4, luz=SALA)); _a(busto("newton", NEWTON, "concentrada", ang=-4, luz=SALA))
    for i, (f, k, nombre) in enumerate(((bg_estudio_1800, {}, "bg_estudio_1800"), (bg_marte, {}, "bg_marte"), (bg_marte, {"cima": True}, "bg_marte_cima"))):
        L = IE.Lienzo(nombre, 1080, 1920, 7100 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
        NOMBRES.append(nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
