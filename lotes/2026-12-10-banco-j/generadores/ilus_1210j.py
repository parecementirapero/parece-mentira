"""Ilustraciones del lote 2026-12-10-banco-j (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
algunos fondos de los bancos del 2026-12-09 (cargados por ruta: bg_luna_tierra del h, bg_abismo del j, bg_mar_abierto del f, bg_oceano del a y bg_laboratorio del l; bg_kelp del banco 2026-12-10-a) y añade solo las piezas nuevas:
01 los «mares» de la Luna son lava · 02 la medusa inmortal · 03 el bosque torcido de Polonia.
Uso: python3 ilus_1210j.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
import ilus_personajes as IP  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL4, mix, figura, pie_suelo  # noqa: E402


def _carga(nombre, lote):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(RAIZ, "lotes", lote, "generadores", nombre + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


T03 = _carga("ilus_1203t", "2026-12-03-tarde")

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
MAR = dict(luz=(-0.3, -0.95), rim="#bff4ff")
BOSQUE = dict(luz=(-0.7, -0.7), rim="#fff0c8")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _suave(pts, k=0.5, cerrado=True):
    """Contorno suave (Catmull-Rom → Bézier) por los puntos."""
    n = len(pts)
    d = f"M{F(pts[0][0])} {F(pts[0][1])}"
    rng = range(n) if cerrado else range(n - 1)
    for i in rng:
        p0, p1 = pts[i - 1] if (i > 0 or cerrado) else pts[0], pts[i]
        p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (cerrado or i + 2 < n) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 3, p1[1] + (p2[1] - p0[1]) * k / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 3, p2[1] - (p3[1] - p1[1]) * k / 3)
        d += f" C{F(c1[0])} {F(c1[1])} {F(c2[0])} {F(c2[1])} {F(p2[0])} {F(p2[1])}"
    return d + (" Z" if cerrado else "")


def _mancha(cx, cy, rx, ry, r, n=11, irr=0.22):
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        f = 1 + r.uniform(-irr, irr)
        pts.append((cx + rx * f * math.cos(a), cy + ry * f * math.sin(a)))
    return _suave(pts)


# =========================================================================== 01 · los mares de la Luna son lava
# mares de la cara visible (posiciones aproximadas en un disco de radio 340 centrado en 400,400; dibujo propio)
MARES = [  # (cx, cy, rx, ry, semilla)
    (250, 330, 120, 95, 1),    # Lluvias (Imbrium)
    (195, 470, 110, 150, 2),   # Océano de las Tormentas
    (430, 300, 75, 70, 3),     # Serenidad
    (515, 410, 95, 80, 4),     # Tranquilidad
    (610, 330, 45, 40, 5),     # Crisis
    (585, 515, 70, 60, 6),     # Fecundidad
    (330, 560, 85, 60, 7),     # Nubes
    (480, 540, 55, 45, 8),     # Néctar
    (390, 175, 150, 30, 9),    # Frío
]


def luna_mares(n="luna_mares", modo="roca", resalta=None):
    """La Luna llena de frente (800×800, radio 340) con sus «mares» oscuros. modo: roca (basalto oscuro), lava (los mares
    brillan como lava naranja), oceano (lo que creían: mares de agua azul). `resalta`: índice de un mar con borde cian."""
    z = Lz(n, 800, 800, **FRIO)
    R, cx, cy = 340, 400, 400
    disco = f"M{cx - R} {cy} A{R} {R} 0 1 0 {cx + R} {cy} A{R} {R} 0 1 0 {cx - R} {cy} Z"
    cl = z.clip(disco)
    halo = "#ffb060" if modo == "lava" else ("#9fd8ff" if modo == "oceano" else "#dfe6ee")
    z(f'<circle cx="{cx}" cy="{cy}" r="{R + 40}" fill="{z.rad((cx, cy), R + 40, [(0.85, halo, 0.4), (1, halo, 0)])}"/>',
      f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((330, 320), R * 1.25, [(0, "#f4f2ea"), (0.6, "#d2d0c8"), (1, "#9a9892")])}"/>',
      f'<g clip-path="{cl}">')
    r = random.Random(21)
    for _ in range(110):   # cráteres de las tierras altas
        a, rr = r.uniform(0, 2 * math.pi), R * math.sqrt(r.uniform(0, 0.95))
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        c = r.uniform(4, 18)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(c)}" fill="#a09e98" opacity="0.5"/>',
          f'<path d="M{F(x - c * 0.8)} {F(y + c * 0.4)} A{F(c)} {F(c)} 0 0 0 {F(x + c * 0.5)} {F(y + c * 0.85)}" stroke="#fbfaf4" stroke-width="{F(max(1.2, c * 0.14))}" fill="none" opacity="0.55"/>')
    for i, (mx, my, rx, ry, s) in enumerate(MARES if modo != "joven" else []):
        d = _mancha(mx, my, rx, ry, random.Random(s * 7 + 1))
        if modo == "lava":
            z(f'<path d="{d}" fill="{z.rad((mx, my), max(rx, ry) * 1.1, [(0, "#fff1a8"), (0.35, "#ffb02e"), (0.75, "#e8501a"), (1, "#7a1a08")])}"/>')
            rr2 = random.Random(s)
            for _ in range(6):   # costras que flotan
                x, y = mx + rr2.uniform(-rx, rx) * 0.6, my + rr2.uniform(-ry, ry) * 0.6
                z(f'<path d="{_mancha(x, y, rr2.uniform(8, 20), rr2.uniform(5, 12), rr2, 7, 0.35)}" fill="#3a1206" opacity="0.55"/>')
        elif modo == "oceano":
            z(f'<path d="{d}" fill="{z.rad((mx - rx * 0.3, my - ry * 0.3), max(rx, ry) * 1.2, [(0, "#7fd8ff"), (0.5, "#2a7ab8"), (1, "#0e3a6a")])}"/>',
              f'<path d="M{F(mx - rx * 0.5)} {F(my - ry * 0.2)} q{F(rx * 0.15)} -8 {F(rx * 0.3)} 0 t{F(rx * 0.3)} 0" stroke="#dff6ff" stroke-width="3" fill="none" opacity="0.7"/>')
        else:
            z(f'<path d="{d}" fill="{z.rad((mx - rx * 0.3, my - ry * 0.3), max(rx, ry) * 1.2, [(0, "#8a8a88"), (0.6, "#6a6a6a"), (1, "#55575a")])}" opacity="0.92"/>')
            rr2 = random.Random(s + 50)
            for _ in range(5):
                x, y = mx + rr2.uniform(-rx, rx) * 0.6, my + rr2.uniform(-ry, ry) * 0.6
                z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr2.uniform(2, 5))}" fill="#4a4a4c" opacity="0.6"/>')
        if resalta == i:
            z(f'<path d="{d}" fill="none" stroke="#2ff3ff" stroke-width="7"/>')
    # cráter con rayos (abajo) y sombra del lado derecho
    z('<circle cx="360" cy="690" r="14" fill="#fbfaf4"/>')
    for k in range(14):
        a = 2 * math.pi * k / 14
        z(f'<path d="M360 690 L{F(360 + 200 * math.cos(a))} {F(690 + 200 * math.sin(a))}" stroke="#fbfaf4" stroke-width="3" opacity="0.25"/>')
    z(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((300, 300), R * 1.45, [(0.55, "#000000", 0), (1, "#05070c", 0.55)])}"/>',
      '</g>',
      f'<path d="M{cx - R * 0.82} {cy - R * 0.42} Q{cx - R * 0.6} {cy - R * 0.85} {cx - R * 0.1} {cy - R * 0.97}" stroke="#ffffff" stroke-width="8" fill="none" opacity="0.35" stroke-linecap="round"/>')
    if modo == "lava":
        z(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#ffb060" stroke-width="3" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def _semi(y):
    """Media anchura aproximada del cuenco a la altura y (bordes 300→330, 210→214, fondo 428)."""
    return max(20, 290 * ((428 - y) / 214) ** 0.55)


def cuenca_corte(n, fase="vacia"):
    """Corte de la corteza de la Luna con una cuenca de impacto (1000×760). fase: vacia (la cuenca recién abierta, con grietas
    debajo), sube (la lava sube por las grietas y empieza a llenarla), llena (un lago de lava al rojo), basalto (lava ya
    solidificada: roca oscura y lisa)."""
    w, h = 1000, 760
    z = Lz(n, w, h, **FRIO)
    sup = ("M0 230 L120 226 Q170 200 210 214 Q260 260 300 330 Q380 420 500 428 Q620 420 700 330 Q740 260 790 214 Q830 200 880 226 "
           "L1000 230 L1000 760 L0 760 Z")
    z(f'<path d="{sup}" fill="{z.lin((0, 220), (0, 760), [(0, "#a8a59e"), (0.3, "#6e6b66"), (0.7, "#3e3a38"), (1, "#2a1a14")])}"/>')
    cl = z.clip(sup)
    r = random.Random(31)
    z(f'<g clip-path="{cl}">')
    for k in range(10):   # estratos
        y = 300 + k * 44
        z(f'<path d="M0 {y} Q250 {F(y + r.uniform(-12, 12))} 500 {y + 26} T1000 {F(y + r.uniform(-8, 8))}" stroke="#2e2b2a" stroke-width="{F(r.uniform(2, 5))}" fill="none" opacity="0.5"/>')
    for _ in range(90):
        x, y = r.uniform(0, w), r.uniform(260, 760)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(3, 14))}" ry="{F(r.uniform(2, 7))}" fill="{r.choice(("#9a9690", "#2a2624", "#6a6560"))}" opacity="0.55"/>')
    # cámara de magma abajo
    calor = {"vacia": 0.35, "sube": 0.9, "llena": 1.0, "basalto": 0.25}[fase]
    z(f'<ellipse cx="500" cy="760" rx="520" ry="150" fill="{z.rad((500, 760), 520, [(0, "#ffcf5a", calor), (0.4, "#ff6a1a", calor * 0.8), (1, "#5a1000", 0)])}"/>')
    grietas = [[(500, 440), (470, 520), (500, 600), (460, 690), (480, 760)], [(390, 420), (360, 500), (380, 580), (330, 680), (350, 760)],
               [(610, 420), (650, 500), (620, 590), (670, 690), (640, 760)]]
    for g in grietas:
        d = "M" + " L".join(f"{x} {y}" for x, y in g)
        if fase in ("sube", "llena"):
            z(f'<path d="{d}" stroke="#ff8a2a" stroke-width="22" fill="none" opacity="0.45" stroke-linejoin="round"/>',
              f'<path d="{d}" stroke="#ffe08a" stroke-width="8" fill="none" stroke-linejoin="round"/>')
        elif fase == "vacia":
            z(f'<path d="{d}" stroke="#141010" stroke-width="7" fill="none" stroke-linejoin="round"/>')
        else:
            z(f'<path d="{d}" stroke="#1c1a1c" stroke-width="12" fill="none" stroke-linejoin="round" opacity="0.8"/>')
    z('</g>')
    # relleno de la cuenca
    if fase != "vacia":
        nivel = {"sube": 390, "llena": 300, "basalto": 300}[fase]
        clc = z.clip(sup.replace("L1000 230 L1000 760 L0 760 Z", "L1000 230 L1000 0 L0 0 Z"))
        clc = z.clip(f"M0 {nivel} L1000 {nivel} L1000 760 L0 760 Z")
        cuenco = "M210 214 Q260 260 300 330 Q380 420 500 428 Q620 420 700 330 Q740 260 790 214 Z"
        if fase == "basalto":
            z(f'<g clip-path="{clc}"><path d="{cuenco}" fill="{z.lin((0, nivel), (0, 430), [(0, "#4a4a4e"), (0.3, "#2e2e32"), (1, "#1a1a1e")])}"/></g>',
              f'<path d="M{F(500 - _semi(nivel))} {nivel} L{F(500 + _semi(nivel))} {nivel}" stroke="#7a7a80" stroke-width="5" opacity="0.7"/>')
            for _ in range(30):   # burbujas de gas en el basalto
                x, y = r.uniform(300, 700), r.uniform(nivel + 15, 410)
                if abs(x - 500) > 230 - (y - nivel) * 0.6:
                    continue
                z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(2, 5))}" fill="#0e0e10"/>')
        else:
            z(f'<g clip-path="{clc}"><path d="{cuenco}" fill="{z.lin((0, nivel), (0, 430), [(0, "#fff0a0"), (0.2, "#ffb02e"), (0.6, "#e8501a"), (1, "#8a1a08")])}"/></g>',
              f'<path d="M{F(500 - _semi(nivel))} {nivel} L{F(500 + _semi(nivel))} {nivel}" stroke="#fff6c8" stroke-width="5" opacity="0.8"/>')
            for _ in range(10):
                x = r.uniform(500 - _semi(nivel) * 0.7, 500 + _semi(nivel) * 0.7)
                z(f'<path d="{_mancha(x, nivel + r.uniform(12, 50), r.uniform(10, 26), r.uniform(5, 10), r, 7, 0.3)}" fill="#5a1a06" opacity="0.5"/>')
            z(f'<ellipse cx="500" cy="{nivel}" rx="{F(_semi(nivel))}" ry="40" fill="{z.rad((500, nivel), 320, [(0, "#ffd070", 0.55), (1, "#ffd070", 0)])}"/>')
    # borde iluminado
    z('<path d="M0 230 L120 226 Q170 200 210 214" stroke="#f2efe6" stroke-width="5" fill="none" opacity="0.8"/>',
      '<path d="M790 214 Q830 200 880 226 L1000 230" stroke="#f2efe6" stroke-width="5" fill="none" opacity="0.8"/>')
    z.guardar(textura=True)
    return _a(n)


def roca_basalto(n="roca_basalto"):
    """Roca de basalto lunar (640×480): gris muy oscuro, con agujeritos de burbujas de gas y cristales que brillan."""
    z = Lz(n, 640, 480, **FRIO)
    r = random.Random(41)
    sombra_suelo(z, 320, 430, 250, 30)
    d = _suave([(80, 330), (120, 200), (240, 120), (400, 110), (540, 190), (580, 320), (500, 420), (300, 440), (140, 420)])
    z(f'<path d="{d}" fill="{z.rad((240, 170), 420, [(0, "#6a6a70"), (0.5, "#3a3a40"), (1, "#18181c")])}"/>')
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">')
    for _ in range(70):
        x, y = r.uniform(80, 580), r.uniform(110, 440)
        s = r.uniform(3, 11)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(s)}" ry="{F(s * 0.8)}" fill="#0a0a0c"/>',
          f'<path d="M{F(x - s)} {F(y + 1)} A{F(s)} {F(s * 0.8)} 0 0 0 {F(x + s)} {F(y + 1)}" stroke="#7a7a82" stroke-width="1.5" fill="none" opacity="0.7"/>')
    for _ in range(40):
        x, y = r.uniform(100, 560), r.uniform(130, 420)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(1, 2.6))}" fill="{r.choice(("#cfe8ff", "#ffffff", "#9ad86a"))}" opacity="0.8"/>')
    z('</g>', f'<path d="M130 210 Q200 140 330 125" stroke="{z.rim}" stroke-width="6" fill="none" opacity="0.55" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def mapa_luna(n="mapa_luna"):
    """Mapa antiguo de la Luna en pergamino (760×920): disco dibujado a tinta con los mares sombreados a rayas y cartelas
    vacías (sin letras), como los mapas del siglo XVII."""
    z = Lz(n, 760, 920, **SALA)
    r = random.Random(51)
    borde = _suave([(30, 40), (380, 22), (730, 38), (742, 460), (728, 890), (380, 902), (26, 884), (18, 460)], 0.2)
    z(f'<path d="{borde}" fill="{z.rad((330, 380), 650, [(0, "#f6e8c6"), (0.7, "#e2cc9a"), (1, "#b8935a")])}"/>')
    cx, cy, R = 380, 430, 290
    z(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#efe0b8" stroke="#3a2a18" stroke-width="4"/>')
    cl = z.clip(f"M{cx - R} {cy} A{R} {R} 0 1 0 {cx + R} {cy} A{R} {R} 0 1 0 {cx - R} {cy} Z")
    z(f'<g clip-path="{cl}">')
    s = R / 340
    for (mx, my, rx, ry, sm) in MARES:
        x, y = cx + (mx - 400) * s, cy + (my - 400) * s
        d = _mancha(x, y, rx * s, ry * s, random.Random(sm * 7 + 1))
        z(f'<path d="{d}" fill="#8a7454" opacity="0.55" stroke="#3a2a18" stroke-width="2"/>')
        for k in range(-6, 7):
            z(f'<path d="M{F(x - rx * s)} {F(y + k * 9)} L{F(x + rx * s)} {F(y + k * 9 - 20)}" stroke="#3a2a18" stroke-width="1.2" opacity="0.35"/>')
    for _ in range(40):
        x, y = cx + r.uniform(-R, R), cy + r.uniform(-R, R)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(3, 10))}" fill="none" stroke="#3a2a18" stroke-width="1.5" opacity="0.6"/>')
    z('</g>')
    for (x, y) in ((110, 800), (650, 800), (110, 90), (650, 90)):   # cartelas sin letras
        z(f'<rect x="{x - 70}" y="{y - 22}" width="140" height="44" rx="8" fill="#f0e0b8" stroke="#3a2a18" stroke-width="2.5"/>',
          f'<path d="M{x - 48} {y} L{x + 48} {y}" stroke="#3a2a18" stroke-width="2" stroke-dasharray="8 6" opacity="0.5"/>')
    z(f'<path d="{borde}" fill="none" stroke="#7a5a30" stroke-width="5" opacity="0.6"/>')
    for _ in range(14):   # manchas de papel viejo
        z(f'<circle cx="{F(r.uniform(40, 720))}" cy="{F(r.uniform(40, 880))}" r="{F(r.uniform(10, 40))}" fill="#a8844a" opacity="0.12"/>')
    z.guardar(textura=True)
    return _a(n)


ASTRO = _pj(nombre="astro1651", peinado="corto", pelo="#2a1d14", top=mat("#1e1c20", "#3a3840", "#0c0b0e"), prenda="abrigo",
            pant=mat("#1e1c20"), edad=52, piel=PIEL4, iris="#3a2a1a", calzado="zapato", bota=mat("#1a1410"))


def p_astronomo(n="astronomo"):
    """Astrónomo genérico del siglo XVII (busto de frente, sotana negra con alzacuellos blanco; no es un retrato)."""
    _a(busto(n + "0", ASTRO, "concentrada", luz=SALA))
    t = open(os.path.join(ilus.OUT, n + "0.svg")).read()
    i = t.rfind("</svg>")
    cuello = '<path d="M392 742 Q450 770 508 742 L500 770 Q450 792 400 770 Z" fill="#f4f0e6"/>'
    open(os.path.join(ilus.OUT, n + ".svg"), "w").write(t[:i] + cuello + t[i:])
    return _a(n)


def caja_muestras(n="caja_muestras"):
    """Caja metálica de muestras (680×520), abierta, con rocas oscuras de basalto dentro. Sin letras."""
    z = Lz(n, 680, 520, **SOL)
    sombra_suelo(z, 340, 495, 300, 26)
    z(f'<path d="M90 120 L590 120 L610 60 L70 60 Z" fill="{z.lin((0, 60), (0, 120), [(0, "#e8ecf0"), (1, "#9aa4b0")])}"/>',   # tapa abierta
      f'<rect x="70" y="200" width="540" height="290" rx="18" fill="{z.lin((70, 0), (610, 0), [(0, "#f2f4f6"), (0.6, "#c8ced6"), (1, "#7a8490")])}"/>',
      '<rect x="70" y="190" width="540" height="40" rx="10" fill="#5a6470"/>',
      '<rect x="96" y="196" width="488" height="28" rx="8" fill="#1a1e24"/>')
    r = random.Random(61)
    for k in range(5):
        x = 150 + k * 95
        d = _mancha(x, 196, 52, 34, r, 9, 0.3)
        z(f'<path d="{d}" fill="{z.rad((x - 15, 180), 60, [(0, "#5a5a60"), (1, "#18181c")])}"/>')
        for _ in range(6):
            z(f'<circle cx="{F(x + r.uniform(-30, 30))}" cy="{F(196 + r.uniform(-18, 14))}" r="{F(r.uniform(2, 4))}" fill="#0a0a0c"/>')
    for x in (120, 560):
        z(f'<rect x="{x - 14}" y="300" width="28" height="70" rx="6" fill="#4a525c"/>')
    z('<path d="M90 230 L90 470" stroke="#ffffff" stroke-width="6" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def impacto_luna(n="impacto_luna"):
    """Asteroide que choca contra la Luna (900×900): roca incandescente con estela y destello."""
    z = Lz(n, 900, 900, **FRIO)
    z(f'<path d="M760 120 L440 470 L470 500 Z" fill="{z.lin((760, 120), (450, 480), [(0, "#ffb02e", 0), (1, "#ffe08a", 0.9)])}"/>',
      f'<circle cx="460" cy="480" r="220" fill="{z.rad((460, 480), 220, [(0, "#ffffff", 0.95), (0.3, "#ffe08a", 0.8), (0.7, "#ff6a1a", 0.35), (1, "#ff6a1a", 0)])}"/>')
    d = _mancha(470, 470, 70, 60, random.Random(71), 9, 0.25)
    z(f'<path d="{d}" fill="{z.rad((440, 440), 90, [(0, "#8a6a50"), (1, "#2a1a10")])}"/>',
      f'<path d="{d}" fill="none" stroke="#ffcf8a" stroke-width="5" opacity="0.8"/>')
    z.guardar(textura=False)
    return _a(n)


def bg_cielo_1651(L, sem=1401):
    """Noche del siglo XVII: tejado y torre de un observatorio de piedra a la izquierda, cielo azul noche con estrellas.
    El suelo (terraza) a y≈1500. La Luna se añade aparte."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#050a1c"), (0.5, "#101e3e"), (0.8, "#24304e"), (1, "#3a3a4a"))),
          L.polvo(240, 0, 0, w, 1200, "#ffffff", 2.2, 0.85, sem))
    L.add(L.brillo(760, 520, 520, 520, "#cfe0ff", 0.18))
    # tejados de una ciudad antigua al fondo
    x = -20
    while x < w + 20:
        bw, bh = r.uniform(90, 170), r.uniform(120, 260)
        L.add(f'<path d="M{x:.0f} 1500 L{x:.0f} {1500 - bh:.0f} L{x + bw / 2:.0f} {1500 - bh - 70:.0f} L{x + bw:.0f} {1500 - bh:.0f} L{x + bw:.0f} 1500 Z" fill="#141a2c"/>')
        for _ in range(2):
            if r.random() < 0.6:
                L.add(f'<rect x="{x + r.uniform(15, bw - 30):.0f}" y="{1500 - r.uniform(40, bh - 20):.0f}" width="14" height="20" fill="#ffcf6a" opacity="0.8"/>')
        x += bw
    L.add(L.bruma(1420, 200, "#3a4a6a", 0.35))
    # terraza de piedra
    L.add(f'<rect x="0" y="1500" width="{w}" height="{h - 1500}" fill="{L.lg((0, "#5a4e44"), (1, "#1e1a18"))}"/>',
          f'<path d="M0 1500 L{w} 1500" stroke="#a8988a" stroke-width="6"/>')
    for k in range(9):
        L.add(f'<path d="M{k * 130:.0f} 1500 L{k * 130 - 200:.0f} 1940" stroke="#2a2420" stroke-width="3" opacity="0.6"/>')
    L.add(L.oscuridad(540, 1000, 900, 1300, "#02040c", 0.6, 0.0, 0.25))
    return {}


# =========================================================================== 02 · la medusa inmortal
def _tentaculo(z, x0, y0, largo, fase, r, grosor=2.6, color="#f4f8ff", op=0.85):
    pts = []
    for k in range(9):
        t = k / 8
        pts.append((x0 + math.sin(t * 5 + fase) * 22 * t, y0 + largo * t))
    z(f'<path d="{_suave(pts, 0.6, False)}" stroke="{color}" stroke-width="{F(grosor)}" fill="none" opacity="{op}" stroke-linecap="round"/>')


def medusa(n, fot="a", w=700, h=900):
    """Turritopsis adulta (700×900): campana transparente casi esférica, estómago rojo intenso, borde con decenas de
    tentáculos blancos. a = campana abierta (tentáculos largos), b = campana contraída (empuja), c = encogiéndose
    (recoge los tentáculos, se vuelve bolita)."""
    z = Lz(n, w, h, **MAR)
    r = random.Random(81)
    cx = w / 2
    if fot == "a":
        bw, bh, top, larg = 270, 300, 90, 470
    elif fot == "b":
        bw, bh, top, larg = 230, 330, 70, 430
    else:
        bw, bh, top, larg = 210, 220, 200, 120
    yb = top + bh   # borde de la campana
    # tentáculos (detrás)
    nt = 44 if fot != "c" else 26
    for k in range(nt):
        x = cx - bw + 2 * bw * k / (nt - 1)
        _tentaculo(z, x, yb - 6, larg * r.uniform(0.7, 1.0) * (1 - 0.25 * abs(x - cx) / bw), r.uniform(0, 6), r,
                   2.2, "#eef6ff", 0.75 if fot != "c" else 0.6)
    # campana
    bell = f"M{F(cx - bw)} {F(yb)} C{F(cx - bw * 1.05)} {F(top + bh * 0.25)} {F(cx - bw * 0.6)} {F(top)} {F(cx)} {F(top)} C{F(cx + bw * 0.6)} {F(top)} {F(cx + bw * 1.05)} {F(top + bh * 0.25)} {F(cx + bw)} {F(yb)} Q{F(cx)} {F(yb + 30)} {F(cx - bw)} {F(yb)} Z"
    z(f'<path d="{bell}" fill="{z.rad((cx - bw * 0.3, top + bh * 0.3), bw * 1.4, [(0, "#eafcff", 0.55), (0.6, "#9fe8ff", 0.28), (1, "#3ab8e8", 0.38)])}"/>',
      f'<path d="{bell}" fill="none" stroke="#dffaff" stroke-width="5" opacity="0.8"/>')
    # canales radiales
    for k in range(4):
        a = -0.75 + k * 0.5
        z(f'<path d="M{F(cx)} {F(top + bh * 0.45)} Q{F(cx + a * bw * 0.6)} {F(top + bh * 0.4)} {F(cx + a * bw * 0.95)} {F(yb - 4)}" stroke="#ffb0a0" stroke-width="4" fill="none" opacity="0.55"/>')
    # estómago rojo (manubrio)
    sw, sh = bw * 0.34, bh * 0.5
    z(f'<path d="M{F(cx - sw)} {F(top + bh * 0.3)} Q{F(cx - sw * 1.1)} {F(top + bh * 0.3 + sh)} {F(cx)} {F(top + bh * 0.3 + sh * 1.15)} Q{F(cx + sw * 1.1)} {F(top + bh * 0.3 + sh)} {F(cx + sw)} {F(top + bh * 0.3)} Q{F(cx)} {F(top + bh * 0.18)} {F(cx - sw)} {F(top + bh * 0.3)} Z" '
      f'fill="{z.rad((cx - sw * 0.3, top + bh * 0.45), sw * 1.6, [(0, "#ff8a6a"), (0.5, "#e8281e"), (1, "#8a0a0a")])}"/>',
      f'<ellipse cx="{F(cx - sw * 0.35)}" cy="{F(top + bh * 0.45)}" rx="{F(sw * 0.22)}" ry="{F(sh * 0.22)}" fill="#ffffff" opacity="0.45"/>')
    # brillo de la campana
    z(f'<path d="M{F(cx - bw * 0.75)} {F(top + bh * 0.55)} Q{F(cx - bw * 0.72)} {F(top + bh * 0.12)} {F(cx - bw * 0.2)} {F(top + bh * 0.04)}" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.55" stroke-linecap="round"/>')
    for _ in range(12):   # puntitos del borde (ocelos)
        x = cx - bw + r.uniform(0, 2 * bw)
        z(f'<circle cx="{F(x)}" cy="{F(yb + 4 - 10 * (1 - ((x - cx) / bw) ** 2))}" r="4" fill="#ffcf6a" opacity="0.8"/>')
    z.guardar(textura=False)
    return _a(n)


def medusa_cria(n="medusa_cria"):
    """Medusa recién soltada (360×400): campana pequeña con ocho tentáculos cortos."""
    z = Lz(n, 360, 400, **MAR)
    r = random.Random(82)
    cx, top, bw, bh = 180, 70, 110, 120
    yb = top + bh
    for k in range(8):
        x = cx - bw * 0.9 + 1.8 * bw * k / 7
        _tentaculo(z, x, yb - 4, r.uniform(110, 170), r.uniform(0, 6), r, 3, "#eef6ff", 0.8)
    bell = f"M{cx - bw} {yb} C{cx - bw} {top + 20} {cx - 60} {top} {cx} {top} C{cx + 60} {top} {cx + bw} {top + 20} {cx + bw} {yb} Q{cx} {yb + 16} {cx - bw} {yb} Z"
    z(f'<path d="{bell}" fill="{z.rad((cx - 30, top + 40), 150, [(0, "#eafcff", 0.6), (1, "#3ab8e8", 0.4)])}"/>',
      f'<path d="{bell}" fill="none" stroke="#dffaff" stroke-width="4" opacity="0.8"/>',
      f'<ellipse cx="{cx}" cy="{top + 70}" rx="26" ry="36" fill="{z.rad((cx - 8, top + 60), 40, [(0, "#ffb0a0"), (1, "#c82a1e")])}" opacity="0.85"/>',
      f'<path d="M{cx - 80} {top + 70} Q{cx - 70} {top + 18} {cx - 20} {top + 8}" stroke="#ffffff" stroke-width="7" fill="none" opacity="0.5" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def quiste(n="quiste", brillo_=False):
    """La medusa convertida en bolita (quiste) posada en el fondo (480×340): masa translúcida rosada con un núcleo rojo.
    `brillo_`: células que se encienden (se están transformando)."""
    z = Lz(n, 480, 340, **MAR)
    r = random.Random(83)
    sombra_suelo(z, 240, 300, 150, 22)
    d = _suave([(110, 290), (100, 210), (160, 130), (250, 110), (340, 140), (380, 220), (370, 290), (240, 310)])
    z(f'<path d="{d}" fill="{z.rad((210, 170), 220, [(0, "#ffd8d0", 0.95), (0.5, "#f08a7a", 0.85), (1, "#a8342a", 0.9)])}"/>',
      f'<ellipse cx="250" cy="225" rx="70" ry="52" fill="{z.rad((235, 210), 80, [(0, "#ff6a4a"), (1, "#8a0a0a")])}"/>')
    for _ in range(26):
        x, y = r.uniform(130, 360), r.uniform(140, 290)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(4, 9))}" fill="{"#fff6a8" if brillo_ else "#ffe0d8"}" opacity="{0.9 if brillo_ else 0.45}"/>')
    z(f'<path d="M140 200 Q170 140 240 128" stroke="#ffffff" stroke-width="8" fill="none" opacity="0.5" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def polipo(n="polipo", yemas=True):
    """Colonia de pólipos sobre una roca del fondo (900×760): estolones que reptan, tallos finos y cabezas con corona de
    tentáculos; `yemas`: medusitas que brotan de los tallos."""
    z = Lz(n, 900, 760, **MAR)
    r = random.Random(84)
    roca = _suave([(20, 740), (60, 620), (200, 580), (420, 600), (640, 570), (840, 610), (890, 740)])
    z(f'<path d="{roca}" fill="{z.lin((0, 570), (0, 760), [(0, "#7a8a86"), (1, "#2a3634")])}"/>')
    for _ in range(30):
        z(f'<ellipse cx="{F(r.uniform(40, 870))}" cy="{F(r.uniform(610, 740))}" rx="{F(r.uniform(8, 30))}" ry="{F(r.uniform(4, 12))}" fill="{r.choice(("#5a6a66", "#9aaaa4", "#3a4a46"))}" opacity="0.7"/>')
    z('<path d="M80 612 Q300 590 450 606 Q620 622 820 596" stroke="#e8b8a0" stroke-width="10" fill="none" stroke-linecap="round"/>')
    for k in range(7):
        x0 = 120 + k * 110 + r.uniform(-20, 20)
        y0 = 600 + r.uniform(-8, 8)
        alto = r.uniform(260, 420)
        x1 = x0 + r.uniform(-50, 50)
        y1 = y0 - alto
        z(f'<path d="M{F(x0)} {F(y0)} Q{F(x0 + r.uniform(-40, 40))} {F(y0 - alto * 0.5)} {F(x1)} {F(y1)}" stroke="#d8a088" stroke-width="9" fill="none" stroke-linecap="round"/>',
          f'<path d="M{F(x0 - 2)} {F(y0)} Q{F(x0 - 20)} {F(y0 - alto * 0.5)} {F(x1 - 3)} {F(y1)}" stroke="#ffe0d0" stroke-width="3" fill="none" opacity="0.6"/>')
        # cabeza del pólipo con tentáculos
        for j in range(12):
            a = math.radians(-170 + j * 160 / 11)
            L_ = r.uniform(50, 75)
            z(f'<path d="M{F(x1)} {F(y1 - 18)} Q{F(x1 + math.cos(a) * L_ * 0.6)} {F(y1 - 18 + math.sin(a) * L_ * 0.4 - 10)} {F(x1 + math.cos(a) * L_)} {F(y1 - 18 + math.sin(a) * L_)}" stroke="#fff4ee" stroke-width="3" fill="none" opacity="0.85" stroke-linecap="round"/>')
        z(f'<ellipse cx="{F(x1)}" cy="{F(y1)}" rx="20" ry="30" fill="{z.rad((x1 - 6, y1 - 8), 34, [(0, "#ffb0a0"), (0.6, "#e0503a"), (1, "#8a1a10")])}"/>')
        if yemas and k % 2 == 0:
            yy = y0 - alto * 0.55
            xx = (x0 + x1) / 2 + 22
            z(f'<path d="M{F(xx - 22)} {F(yy + 14)} Q{F(xx - 22)} {F(yy - 18)} {F(xx)} {F(yy - 20)} Q{F(xx + 22)} {F(yy - 18)} {F(xx + 22)} {F(yy + 14)} Z" fill="{z.rad((xx - 6, yy - 6), 30, [(0, "#eafcff", 0.8), (1, "#5ac8f0", 0.6)])}"/>',
              f'<circle cx="{F(xx)}" cy="{F(yy)}" r="7" fill="#e8281e"/>')
    z.guardar(textura=True)
    return _a(n)


def dedo_una(n="dedo_una"):
    """Punta de un dedo índice de frente (700×900) con la uña bien dibujada: sirve de escala para la medusa."""
    z = Lz(n, 700, 900, **SALA)
    piel = dict(b="#e8b48f", s="#b97d5c", l="#f6cfae")
    dedo = "M160 900 L170 360 Q175 120 350 100 Q525 120 530 360 L540 900 Z"
    z(f'<path d="{dedo}" fill="{z.lin((160, 0), (540, 0), [(0, piel["s"]), (0.35, piel["l"]), (0.7, piel["b"]), (1, piel["s"])])}"/>',
      f'<path d="{dedo}" fill="{z.lin((0, 100), (0, 900), [(0, "#000", 0), (0.8, "#000", 0), (1, "#3a1a10", 0.35)])}"/>')
    una = "M228 360 Q230 175 350 168 Q470 175 472 360 Q470 420 350 426 Q230 420 228 360 Z"
    z(f'<path d="{una}" fill="{z.lin((0, 168), (0, 426), [(0, "#fff2ea"), (0.25, "#f8d4c8"), (1, "#e8a898")])}"/>',
      '<path d="M236 222 Q350 188 464 222" stroke="#ffffff" stroke-width="16" fill="none" opacity="0.7" stroke-linecap="round"/>',
      f'<path d="{una}" fill="none" stroke="#b97d5c" stroke-width="5" opacity="0.7"/>',
      '<path d="M260 300 Q300 250 330 245" stroke="#ffffff" stroke-width="12" fill="none" opacity="0.6" stroke-linecap="round"/>')
    for k in range(5):   # pliegues de la piel
        y = 520 + k * 60
        z(f'<path d="M{200 + k * 4} {y} Q350 {y + 18} {500 - k * 4} {y}" stroke="#b97d5c" stroke-width="3" fill="none" opacity="0.35"/>')
    z.guardar(textura=True)
    return _a(n)


def tortuga_marina(n="tortuga_marina"):
    """Tortuga marina nadando hacia la izquierda (1000×640): caparazón con placas, aletas largas, cabeza con ojo."""
    z = Lz(n, 1000, 640, **MAR)
    r = random.Random(85)
    piel = ("#6a7a4a", "#a8b880", "#3a4a26")
    for (d, c) in (("M640 380 Q780 470 900 600 Q820 610 700 500 Q640 450 600 420 Z", piel[2]),   # aleta trasera
                   ("M420 380 Q360 520 220 620 Q300 630 420 540 Q480 480 500 420 Z", piel[0]),
                   ("M420 250 Q300 120 140 60 Q200 160 330 290 Z", piel[0])):   # aleta delantera
        z(f'<path d="{d}" fill="{c}"/>')
    z(f'<path d="M340 240 Q200 230 120 290 Q90 320 130 345 Q230 360 350 330 Z" fill="{z.lin((0, 230), (0, 350), [(0, piel[1]), (1, piel[2])])}"/>',
      '<circle cx="160" cy="290" r="11" fill="#141414"/><circle cx="156" cy="286" r="3.5" fill="#ffffff"/>',
      '<path d="M100 318 Q130 328 160 322" stroke="#2a3a1a" stroke-width="4" fill="none"/>')
    for _ in range(18):
        z(f'<circle cx="{F(r.uniform(140, 330))}" cy="{F(r.uniform(250, 340))}" r="{F(r.uniform(5, 10))}" fill="{piel[2]}" opacity="0.5"/>')
    cap_ = "M320 300 Q360 150 560 140 Q760 150 800 300 Q780 440 560 460 Q360 450 320 300 Z"
    z(f'<path d="{cap_}" fill="{z.rad((480, 220), 420, [(0, "#b08a4a"), (0.6, "#7a5a2a"), (1, "#3a2810")])}"/>')
    cl = z.clip(cap_)
    z(f'<g clip-path="{cl}">')
    for (x, y) in ((470, 230), (580, 225), (690, 260), (420, 330), (540, 320), (660, 340), (500, 410), (620, 410)):
        z(f'<path d="{_mancha(x, y, 58, 46, r, 6, 0.12)}" fill="{z.rad((x - 15, y - 15), 70, [(0, "#d8b070"), (1, "#5a3a18")])}" stroke="#2a1a08" stroke-width="5"/>')
    z('</g>', f'<path d="M360 250 Q420 160 560 150" stroke="#fff4d8" stroke-width="8" fill="none" opacity="0.5" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def barco_carga(n="barco_carga"):
    """Barco de carga genérico de perfil hacia la izquierda (1400×640): casco rojo y negro, contenedores de colores,
    puente blanco a popa. Sin letras ni marcas."""
    z = Lz(n, 1400, 640, **SOL)
    r = random.Random(86)
    casco = "M40 360 L1340 360 L1300 560 L150 560 Q70 500 40 360 Z"
    z(f'<path d="{casco}" fill="{z.lin((0, 360), (0, 560), [(0, "#2a2e36"), (0.55, "#1a1c22"), (0.56, "#a8281e"), (1, "#5a120c")])}"/>',
      '<path d="M40 360 L1340 360" stroke="#d8dde4" stroke-width="6"/>')
    for fila in range(3):
        for k in range(13):
            x = 180 + k * 72
            y = 360 - 52 * (fila + 1)
            if fila == 2 and r.random() < 0.3:
                continue
            c = r.choice(("#c84a2a", "#2a6ab0", "#e0a92e", "#3a8a5a", "#8a3a8a", "#d8d8d8"))
            z(f'<rect x="{x}" y="{y}" width="68" height="50" fill="{c}"/>',
              f'<rect x="{x}" y="{y}" width="68" height="50" fill="{z.lin((0, y), (0, y + 50), [(0, "#ffffff", 0.18), (1, "#000000", 0.3)])}"/>')
            for j in range(1, 5):
                z(f'<path d="M{x + j * 13.6:.1f} {y + 4} L{x + j * 13.6:.1f} {y + 46}" stroke="#000" stroke-width="1.5" opacity="0.25"/>')
    z(f'<rect x="1140" y="150" width="150" height="210" fill="{z.lin((1140, 0), (1290, 0), [(0, "#ffffff"), (1, "#a8b0bc")])}"/>',
      '<rect x="1120" y="140" width="190" height="24" fill="#e8ecf0"/>',
      '<rect x="1250" y="60" width="34" height="90" fill="#c84a2a"/><rect x="1250" y="60" width="34" height="18" fill="#1a1c22"/>')
    for k in range(5):
        z(f'<rect x="{1152 + k * 26}" y="176" width="18" height="16" fill="#2a3a52"/>')
    z('<path d="M60 372 L1320 372" stroke="#ffffff" stroke-width="3" opacity="0.4"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_fondo_marino(L, sem=1402):
    """Fondo del mar poco profundo: agua azul con haces de luz, arena clara con ondas a y≈1500, rocas con algas."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#2a9ac8"), (0.4, "#1468a0"), (0.75, "#0a3a64"), (1, "#062440"))))
    for k in range(7):
        x = r.uniform(-100, 1000)
        L.add(f'<path d="M{x:.0f} -20 L{x + 110:.0f} -20 L{x + 330:.0f} 1500 L{x + 150:.0f} 1500 Z" fill="#dff6ff" opacity="{r.uniform(0.05, 0.12):.2f}"/>')
    L.add(L.bruma(1300, 380, "#3aa0d0", 0.3))
    # rocas lejanas
    L.add(f'<path d="M-20 1420 Q120 1300 260 1380 Q380 1330 480 1400 L480 1520 L-20 1520 Z" fill="#1e4a64" opacity="0.8"/>',
          f'<path d="M640 1410 Q780 1290 920 1360 Q1020 1320 1100 1380 L1100 1520 L640 1520 Z" fill="#1e4a64" opacity="0.8"/>')
    # arena
    L.add(f'<path d="M-20 1500 Q300 1470 540 1490 Q800 1510 1100 1480 L1100 1940 L-20 1940 Z" fill="{L.lg((0, "#c8b890"), (0.4, "#9a8a64"), (1, "#3a3424"))}"/>')
    for k in range(16):
        y = 1530 + k * 26
        L.add(f'<path d="M-20 {y} Q150 {y - 10} 300 {y} T620 {y} T940 {y} T1260 {y}" stroke="#e8dcb8" stroke-width="3" fill="none" opacity="{0.4 - k * 0.018:.2f}"/>')
    for _ in range(40):
        x, y = r.uniform(0, w), r.uniform(1520, 1900)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(4, 16):.0f}" ry="{r.uniform(3, 8):.0f}" fill="{r.choice(("#7a6a4a", "#e8dcc0", "#5a5040"))}" opacity="0.7"/>')
    for x in (90, 980):   # rocas con algas cerca
        L.add(f'<path d="M{x - 140} 1600 Q{x - 120} 1470 {x} 1450 Q{x + 130} 1470 {x + 150} 1600 Z" fill="{L.lg((0, "#5a7068"), (1, "#1e2e2a"))}"/>')
        for j in range(6):
            xx = x - 90 + j * 36
            L.add(f'<path d="M{xx} 1480 Q{xx - 20} 1380 {xx + 10} 1300 Q{xx + 30} 1240 {xx + 5} 1180" stroke="#3a8a4a" stroke-width="8" fill="none" opacity="0.85" stroke-linecap="round"/>')
    L.add(L.polvo(90, 0, 100, w, 1500, "#dff6ff", 3, 0.5, sem + 2))
    L.add(L.oscuridad(540, 1000, 900, 1300, "#020a14", 0.55, 0.0, 0.2))
    return {}


# =========================================================================== 03 · el bosque torcido
def _copa_pino(z, x, y, ancho, alto, r, osc="#1e3a22", med="#2e5a2e", luz="#5a8a3a"):
    """Copa de pino silvestre: nubes de acículas en capas, luz de un lado."""
    for k in range(9):
        cx = x + r.uniform(-ancho * 0.4, ancho * 0.4)
        cy = y + r.uniform(-alto * 0.45, alto * 0.4)
        rx, ry = r.uniform(ancho * 0.25, ancho * 0.42), r.uniform(alto * 0.15, alto * 0.25)
        z(f'<path d="{_mancha(cx, cy, rx, ry, r, 10, 0.3)}" fill="{z.rad((cx - rx * 0.4, cy - ry * 0.5), max(rx, ry) * 1.3, [(0, luz), (0.5, med), (1, osc)])}"/>')
    for _ in range(26):
        cx = x + r.uniform(-ancho * 0.45, ancho * 0.45)
        cy = y + r.uniform(-alto * 0.45, alto * 0.45)
        z(f'<path d="M{F(cx)} {F(cy)} l{F(r.uniform(-14, 14))} {F(r.uniform(-12, -4))}" stroke="{luz}" stroke-width="2.5" opacity="0.7"/>')


def _corteza(z, d, x0, x1, y0, y1, r, n=60):
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">')
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        z(f'<path d="{_mancha(x, y, r.uniform(8, 22), r.uniform(4, 9), r, 6, 0.3)}" fill="{r.choice(("#3a2414", "#a8582a", "#5a3218"))}" opacity="0.55"/>')
    z('</g>')


def pino_j(n="pino_j", sem=1, lado=1, curva=1.0):
    """Pino con la base doblada en J (720×1600): el tronco sale del suelo inclinado, se tumba hacia un lado casi en ángulo
    recto, avanza y vuelve a subir recto hasta la copa. Pie del tronco en (≈150, 1575); `lado` 1 = se dobla a la derecha."""
    w, h = 720, 1600
    z = Lz(n, w, h, **BOSQUE)
    r = random.Random(90 + sem)
    sombra_suelo(z, 300, 1570, 240, 26)
    g = 26   # medio grosor
    bx = 150
    ax = bx + 230 * curva   # donde vuelve a subir
    # línea central del tronco
    c = [(bx, 1580), (bx + 5, 1500), (bx + 40, 1435), (bx + 120 * curva, 1405), (ax - 10, 1390), (ax + 18, 1330), (ax + 24, 1200), (ax + 20, 700), (ax + 16, 300)]
    izq = [(x - g * 0.95, y) for x, y in c]
    der = [(x + g * 0.95, y) for x, y in c]
    # contorno: lado exterior e interior (la curva se engorda un poco)
    ext = [(bx - g, 1580), (bx - g + 4, 1480), (bx + 20, 1395), (bx + 120 * curva, 1365), (ax - 30, 1355), (ax - 6, 1320), (ax - 4, 1200), (ax + 2, 700), (ax + 6, 300)]
    inn = [(ax + 34, 300), (ax + 38, 700), (ax + 46, 1200), (ax + 44, 1340), (ax + 10, 1420), (bx + 120 * curva, 1445), (bx + 60, 1470), (bx + g + 2, 1510), (bx + g, 1580)]
    d = _suave(ext + inn, 0.45)
    z(f'<path d="{d}" fill="{z.lin((bx - g, 0), (ax + 46, 0), [(0, "#4a2a16"), (0.35, "#b8622e"), (0.65, "#8a4420"), (1, "#3a2010")])}"/>')
    _corteza(z, d, bx - 40, ax + 60, 280, 1590, r, 90)
    z(f'<path d="{_suave([(ax + 32, 300), (ax + 36, 700), (ax + 42, 1200), (ax + 40, 1330)], 0.5, False)}" stroke="#ffd8a0" stroke-width="5" fill="none" opacity="0.55"/>',
      f'<path d="M{F(bx + 20)} {F(1395)} Q{F(bx + 120 * curva)} {F(1362)} {F(ax - 30)} {F(1355)}" stroke="#ffd8a0" stroke-width="6" fill="none" opacity="0.6"/>')
    # ramitas secas y copa arriba
    for k in range(5):
        y = 560 + k * 140
        s = -1 if k % 2 else 1
        z(f'<path d="M{F(ax + 20)} {y} l{F(s * r.uniform(50, 90))} {F(-r.uniform(20, 50))}" stroke="#4a2a16" stroke-width="6" stroke-linecap="round"/>')
    _copa_pino(z, ax + 20, 300, 290, 380, r)
    if lado < 0:   # espejo dentro del SVG
        z.b.insert(0, f'<g transform="translate({w} 0) scale(-1 1)">')
        z.b.append('</g>')
    z.guardar(textura=True)
    return _a(n)


def pino_recto(n="pino_recto", sem=1):
    """Pino silvestre normal (520×1600), recto; pie en (260, 1575)."""
    w, h = 520, 1600
    z = Lz(n, w, h, **BOSQUE)
    r = random.Random(120 + sem)
    sombra_suelo(z, 260, 1570, 160, 22)
    d = "M232 1580 L238 300 L282 300 L288 1580 Z"
    z(f'<path d="{d}" fill="{z.lin((232, 0), (288, 0), [(0, "#4a2a16"), (0.4, "#b8622e"), (1, "#3a2010")])}"/>')
    _corteza(z, d, 225, 295, 300, 1580, r, 70)
    for k in range(5):
        y = 560 + k * 140
        s = -1 if k % 2 else 1
        z(f'<path d="M260 {y} l{F(s * r.uniform(50, 90))} {F(-r.uniform(20, 50))}" stroke="#4a2a16" stroke-width="6" stroke-linecap="round"/>')
    _copa_pino(z, 260, 300, 290, 380, r)
    z.guardar(textura=True)
    return _a(n)


def tronco_curva(n="tronco_curva"):
    """Primer plano de la base de un tronco en J (1000×900): corteza naranja con placas, la curva casi en ángulo recto y
    acículas en el suelo. El tronco sale por arriba a la derecha."""
    w, h = 1000, 900
    z = Lz(n, w, h, **BOSQUE)
    r = random.Random(131)
    z(f'<ellipse cx="500" cy="800" rx="520" ry="110" fill="{z.rad((500, 800), 520, [(0, "#4a3820", 0.85), (0.7, "#4a3820", 0.5), (1, "#4a3820", 0)])}"/>')
    for _ in range(80):
        x, y = r.uniform(0, w), r.uniform(705, 895)
        a = r.uniform(0, math.pi)
        z(f'<path d="M{F(x)} {F(y)} l{F(math.cos(a) * 22)} {F(math.sin(a) * 6)}" stroke="{r.choice(("#c89a5a", "#8a6a3a", "#5a4020"))}" stroke-width="2.5" opacity="0.8"/>')
    d = "M60 900 Q40 700 140 560 Q260 440 560 430 Q680 428 700 360 L710 -20 L900 -20 L895 380 Q880 560 640 600 Q360 610 280 680 Q240 760 260 900 Z"
    z(f'<path d="{d}" fill="{z.lin((60, 0), (900, 0), [(0, "#3a2010"), (0.25, "#a8582a"), (0.55, "#c8743a"), (0.8, "#8a4420"), (1, "#2a1608")])}"/>')
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">')
    for _ in range(140):   # placas de corteza
        x, y = r.uniform(40, 920), r.uniform(-20, 900)
        z(f'<path d="{_mancha(x, y, r.uniform(16, 40), r.uniform(8, 16), r, 7, 0.3)}" fill="{r.choice(("#3a2010", "#d8884a", "#6a3a18"))}" opacity="0.55"/>',
          f'<path d="M{F(x - 20)} {F(y + 10)} l40 2" stroke="#1e1008" stroke-width="3" opacity="0.5"/>')
    z(f'<path d="M0 600 L1000 600 L1000 900 L0 900 Z" fill="{z.lin((0, 600), (0, 900), [(0, "#000", 0), (1, "#000", 0.45)])}"/>', '</g>')
    z('<path d="M150 560 Q260 450 560 440 Q680 438 704 360 L712 -20" stroke="#ffd8a0" stroke-width="10" fill="none" opacity="0.5"/>')
    sombra = '<ellipse cx="200" cy="890" rx="200" ry="30" fill="#000" opacity="0.35"/>'
    z.b.insert(0, sombra)
    z.guardar(textura=True)
    return _a(n)


def pino_joven(n="pino_joven", doblado=False, nieve=False):
    """Pino joven de unos siete años (520×700); `doblado`: tumbado hacia la derecha (tronco casi horizontal);
    `nieve`: con una capa gruesa de nieve encima. Pie en (180, 680)."""
    w, h = 640, 700
    z = Lz(n, w, h, **BOSQUE)
    r = random.Random(141)
    sombra_suelo(z, 260, 675, 200, 18)
    if doblado:
        z('<path d="M160 690 Q150 620 210 590 Q300 560 440 560" stroke="#8a4a22" stroke-width="22" fill="none" stroke-linecap="round"/>',
          '<path d="M165 680 Q160 625 212 598" stroke="#d88a4a" stroke-width="6" fill="none" opacity="0.6"/>')
        _copa_pino(z, 430, 540, 200, 140, r)
        if nieve:
            z('<path d="M300 540 Q400 470 520 500 L520 530 Q420 500 300 560 Z" fill="#f4f8ff"/>',
              '<path d="M200 590 Q260 560 330 556 L330 575 Q260 580 205 605 Z" fill="#f4f8ff"/>')
    else:
        z('<path d="M180 690 L180 250" stroke="#8a4a22" stroke-width="22" stroke-linecap="round"/>',
          '<path d="M174 690 L174 260" stroke="#d88a4a" stroke-width="6" opacity="0.6"/>')
        _copa_pino(z, 185, 300, 260, 340, r)
        if nieve:
            z('<path d="M60 220 Q185 120 310 220 Q185 190 60 220 Z" fill="#f4f8ff"/>')
    z.guardar(textura=True)
    return _a(n)


GRANJ = _pj(nombre="granj", peinado="corto", pelo="#6a4a2a", barba="#6a4a2a", top=mat("#6a5a3a", "#9a865a", "#3a3020"), prenda="chaqueta",
            pant=mat("#3a3a46", "#5a5a66", "#1e1e26"), edad=40, piel=PIEL4, iris="#3d5a7a", calzado="bota", bota=mat("#2a1d14"))


def p_granjero(n, fot="a"):
    """Campesino genérico de los años treinta, de frente (560×980), tirando de una cuerda con las dos manos hacia abajo
    a su derecha: a = tira, b = tira más fuerte (manos más bajas). `_pj` sin `largo`."""
    w, h, u = 560, 980, 108
    z = IP._cuadro(n, w, h, BOSQUE)
    suelo = h - 25
    Pv = (w / 2, suelo - pie_suelo(u))
    sombra_suelo(z, w / 2, suelo - 6, 1.4 * u)
    oy = Pv[1] - (1.6 * u if fot == "a" else 1.0 * u)
    obj = (Pv[0] + 1.0 * u, oy)
    figura(z, Pv, u, GRANJ, "frente", cab=dict(ex="concentrada", ang=0),
           brazos=[dict(lado="L", obj=(obj[0] - 0.2 * u, obj[1] - 0.15 * u), flex=1, ah=40, mano=dict(t="lado", c=0.5, pal=1)),
                   dict(lado="R", obj=(obj[0] + 0.15 * u, obj[1] + 0.1 * u), flex=-1, ah=-40, mano=dict(t="lado", c=0.5, pal=-1), z=31)],
           piernas=[dict(lado="L", a1=-8, a2=-2, pie=dict(vista="frente")), dict(lado="R", a1=8, a2=2, pie=dict(vista="frente"))])
    x, y = obj
    z(f'<path d="M{F(x - 0.6 * u)} {F(y - 0.4 * u)} Q{F(x)} {F(y)} {F(x + 1.3 * u)} {F(suelo - 0.1 * u)}" stroke="#c8a870" stroke-width="7" fill="none" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def barco_madera(n="barco_madera"):
    """Casco de barco de madera en construcción (1100×700): quilla y cuadernas curvas, que es la madera que buscaban."""
    z = Lz(n, 1100, 700, **BOSQUE)
    sombra_suelo(z, 550, 660, 480, 30)
    z(f'<path d="M80 600 L1020 600 L1000 640 L100 640 Z" fill="{z.lin((0, 600), (0, 640), [(0, "#c8884a"), (1, "#6a3a1a")])}"/>')   # quilla
    for k in range(11):
        x = 140 + k * 82
        hh = 360 - abs(k - 5) * 22
        z(f'<path d="M{x} 610 Q{x - 120} {610 - hh * 0.4} {x - 110} {610 - hh}" stroke="#8a4a22" stroke-width="18" fill="none" stroke-linecap="round"/>',
          f'<path d="M{x} 610 Q{x + 120} {610 - hh * 0.4} {x + 110} {610 - hh}" stroke="#a85a2a" stroke-width="18" fill="none" stroke-linecap="round"/>',
          f'<path d="M{x + 4} 606 Q{x + 118} {606 - hh * 0.4} {x + 108} {606 - hh}" stroke="#ffd8a0" stroke-width="4" fill="none" opacity="0.5"/>')
    for k in range(3):   # tablas del costado (solo abajo)
        y = 590 - k * 34
        z(f'<path d="M{100 + k * 40} {y} Q550 {y + 30} {1000 - k * 40} {y}" stroke="#b8743a" stroke-width="26" fill="none"/>',
          f'<path d="M{100 + k * 40} {y - 10} Q550 {y + 20} {1000 - k * 40} {y - 10}" stroke="#ffd8a0" stroke-width="3" fill="none" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def silla_curva(n="silla_curva"):
    """Silla de madera curvada al vapor (560×900), de perfil: respaldo y patas de una pieza curva. Sin marca."""
    z = Lz(n, 560, 900, **SALA)
    sombra_suelo(z, 280, 875, 200, 22)
    for (d, wdt, c) in (("M170 880 Q150 600 170 470 Q190 150 300 60 Q380 20 400 90 Q330 150 300 470", 20, "#6a3a1a"),
                        ("M400 880 L380 470", 20, "#5a2e14"), ("M150 470 L410 470", 26, "#8a4a22"),
                        ("M200 880 Q230 760 360 760 Q390 780 380 880", 12, "#5a2e14"),
                        ("M190 360 Q250 300 310 330 Q300 400 240 420", 12, "#7a4220")):
        z(f'<path d="{d}" stroke="{c}" stroke-width="{wdt}" fill="none" stroke-linecap="round"/>')
    z('<path d="M175 470 Q192 160 296 70" stroke="#ffd8a0" stroke-width="5" fill="none" opacity="0.5"/>',
      f'<ellipse cx="280" cy="470" rx="140" ry="22" fill="{z.lin((0, 448), (0, 492), [(0, "#c8884a"), (1, "#6a3a1a")])}"/>')
    z.guardar(textura=True)
    return _a(n)


def brujula(n="brujula"):
    """Brújula de latón vista desde arriba (600×600), sin letras: rosa de los vientos y marcas. La aguja va aparte."""
    z = Lz(n, 600, 600, **SOL)
    z(f'<circle cx="300" cy="300" r="280" fill="{z.rad((240, 240), 320, [(0, "#f8d88a"), (0.6, "#c8962a"), (1, "#6a4a10")])}"/>',
      f'<circle cx="300" cy="300" r="240" fill="{z.rad((280, 280), 260, [(0, "#fbf6e8"), (1, "#d8cfb8")])}"/>')
    for k in range(72):
        a = 2 * math.pi * k / 72
        L_ = 26 if k % 9 == 0 else 12
        z(f'<path d="M{F(300 + 236 * math.cos(a))} {F(300 + 236 * math.sin(a))} L{F(300 + (236 - L_) * math.cos(a))} {F(300 + (236 - L_) * math.sin(a))}" stroke="#3a2a18" stroke-width="{4 if k % 9 == 0 else 2}"/>')
    for k in range(8):
        a = 2 * math.pi * k / 8 - math.pi / 2
        L_ = 190 if k % 2 == 0 else 120
        b1 = a + 0.12
        b2 = a - 0.12
        z(f'<path d="M300 300 L{F(300 + 40 * math.cos(b1))} {F(300 + 40 * math.sin(b1))} L{F(300 + L_ * math.cos(a))} {F(300 + L_ * math.sin(a))} L{F(300 + 40 * math.cos(b2))} {F(300 + 40 * math.sin(b2))} Z" fill="{"#3a2a18" if k % 2 == 0 else "#a8946a"}" opacity="0.4"/>')
    z('<circle cx="300" cy="300" r="240" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.4"/>',
      '<path d="M120 170 Q200 80 330 66" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.35" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def aguja_brujula(n="aguja_brujula"):
    """Aguja de la brújula (600×600, centrada en 300,300): punta roja arriba (norte), azul abajo."""
    z = Lz(n, 600, 600, **SOL)
    z('<path d="M300 80 L330 300 L270 300 Z" fill="#d8281e"/>', '<path d="M300 80 L330 300 L300 300 Z" fill="#8a1a10"/>',
      '<path d="M300 520 L330 300 L270 300 Z" fill="#2a4a7a"/>', '<path d="M300 520 L330 300 L300 300 Z" fill="#1a2a4a"/>',
      '<circle cx="300" cy="300" r="20" fill="#c8962a"/><circle cx="294" cy="294" r="7" fill="#fff4c0"/>')
    z.guardar(textura=False)
    return _a(n)


def casa_vacia(n="casa_vacia"):
    """Granja abandonada (900×700): casa de madera y ladrillo con ventanas rotas y oscuras, puerta abierta, hierba alta."""
    z = Lz(n, 900, 700, **dict(luz=(-0.7, -0.7), rim="#c8d0e0"))
    r = random.Random(151)
    sombra_suelo(z, 450, 670, 400, 26)
    z(f'<path d="M110 660 L110 330 L790 330 L790 660 Z" fill="{z.lin((110, 0), (790, 0), [(0, "#8a5a3a"), (1, "#4a2e1e")])}"/>')
    for k in range(10):
        z(f'<path d="M110 {360 + k * 30} L790 {360 + k * 30}" stroke="#3a2416" stroke-width="2" opacity="0.5"/>')
    z(f'<path d="M70 340 L450 110 L830 340 Z" fill="{z.lin((0, 110), (0, 340), [(0, "#5a4a46"), (1, "#2a2224")])}"/>',
      '<path d="M520 160 L600 210 L560 250 Z" fill="#0a0a0e"/>')   # agujero del tejado
    for x in (200, 600):
        z(f'<rect x="{x}" y="410" width="110" height="110" fill="#0a0c12"/>',
          f'<path d="M{x} 410 L{x + 50} 470 L{x + 30} 520" stroke="#a8b0bc" stroke-width="3" fill="none" opacity="0.6"/>',
          f'<rect x="{x}" y="410" width="110" height="110" fill="none" stroke="#c8b8a0" stroke-width="7"/>')
    z('<path d="M400 660 L400 470 L490 470 L490 660 Z" fill="#06070a"/>', '<path d="M490 470 L540 490 L540 660 L490 660 Z" fill="#6a4a30"/>')
    for _ in range(90):
        x = r.uniform(80, 820)
        z(f'<path d="M{F(x)} 670 q{F(r.uniform(-12, 12))} -{F(r.uniform(30, 90))} {F(r.uniform(-20, 20))} -{F(r.uniform(50, 120))}" stroke="{r.choice(("#6a7a3a", "#9aa85a", "#4a5a2a"))}" stroke-width="3" fill="none"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_bosque(L, sem=1403, torcido=True, nieve=False):
    """Pinar del noroeste de Polonia: luz de tarde entre troncos, niebla entre capas, suelo de acículas a y≈1560.
    Los troncos lejanos son siluetas (los protagonistas se ponen aparte). `nieve`: invierno."""
    w, h = L.w, L.h
    r = random.Random(sem)
    cielo = (("#c8d8e8", "#e8eef4", "#9aa8b4") if nieve else ("#f6d8a0", "#e8b878", "#7a8a6a"))
    L.add(L.rect(L.lg((0, cielo[0]), (0.45, cielo[1]), (1, cielo[2]))))
    L.add(L.brillo(820, 760, 520, 520, "#fff2c8" if not nieve else "#ffffff", 0.7))
    for capa, (op, col, gr, n_, y0) in enumerate(((0.22, "#8a9a8a", 10, 12, 1460), (0.38, "#6a7a66", 15, 9, 1500), (0.55, "#4a5440", 22, 6, 1540))):
        if nieve:
            col = ("#9aa6b0", "#6a7480", "#3a424a")[capa]
        for k in range(n_):
            x = r.uniform(-30, w + 30)
            if torcido and capa >= 1 and r.random() < 0.5:   # algunos troncos en J al fondo
                bx = x
                ax = x + r.choice((-1, 1)) * r.uniform(50, 90) * (capa + 1) / 2
                L.add(f'<path d="M{bx:.0f} {y0} Q{bx:.0f} {y0 - 70 * (capa + 1) / 3:.0f} {(bx + ax) / 2:.0f} {y0 - 70 * (capa + 1) / 3:.0f} Q{ax:.0f} {y0 - 70 * (capa + 1) / 3:.0f} {ax:.0f} {y0 - 140 * (capa + 1) / 3:.0f} L{ax:.0f} -20" stroke="{col}" stroke-width="{gr}" fill="none" opacity="{op}"/>')
            else:
                L.add(f'<path d="M{x:.0f} {y0} L{x + r.uniform(-6, 6):.0f} -20" stroke="{col}" stroke-width="{gr}" opacity="{op}"/>')
        L.add(L.bruma(y0 - 300, 700, cielo[1], 0.45))
    # copas arriba
    for k in range(18):
        x, y = r.uniform(-60, w + 60), r.uniform(-40, 260)
        L.add(f'<path d="{_mancha(x, y, r.uniform(120, 220), r.uniform(60, 120), r, 10, 0.3)}" fill="{("#2a3a26" if not nieve else "#5a6a64")}" opacity="{r.uniform(0.7, 0.95):.2f}"/>')
    # rayos de luz
    for k in range(5):
        x = r.uniform(300, 1000)
        L.add(f'<path d="M{x:.0f} 0 L{x + 90:.0f} 0 L{x - 260:.0f} 1600 L{x - 380:.0f} 1600 Z" fill="#fff6d8" opacity="{r.uniform(0.06, 0.12):.2f}"/>')
    # suelo
    suelo = "#f4f8ff" if nieve else "#7a5a30"
    L.add(f'<path d="M-20 1560 Q300 1540 540 1556 Q800 1570 1100 1545 L1100 1940 L-20 1940 Z" fill="{L.lg((0, suelo), (0.3, "#c8d0dc" if nieve else "#5a4020"), (1, "#3a4048" if nieve else "#1e160c"))}"/>')
    for _ in range(170):
        x, y = r.uniform(0, w), r.uniform(1560, 1920)
        a = r.uniform(0, math.pi)
        c = r.choice(("#ffffff", "#dfe6ee") if nieve else ("#c89a5a", "#8a6a3a", "#4a6a2a", "#a8783a"))
        L.add(f'<path d="M{x:.0f} {y:.0f} l{math.cos(a) * 26:.0f} {math.sin(a) * 7:.0f}" stroke="{c}" stroke-width="2.5" opacity="0.8"/>')
    for _ in range(10):   # helechos / matas
        x = r.uniform(0, w)
        for j in range(5):
            L.add(f'<path d="M{x:.0f} 1600 q{(j - 2) * 30:.0f} -60 {(j - 2) * 60:.0f} -70" stroke="{"#5a7a3a" if not nieve else "#8a9aa4"}" stroke-width="5" fill="none" opacity="0.8"/>')
    L.add(L.polvo(60, 0, 200, w, 1500, "#fff6d8", 3, 0.6, sem + 3))
    L.add(L.oscuridad(560, 1050, 900, 1300, "#0a0c08", 0.55, 0.0, 0.18))
    return {}


def bg_bosque_noche(L, sem=1404):
    """El bosque torcido de noche, con luna: azules fríos, niebla baja, suelo a y≈1560."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#060a18"), (0.5, "#142038"), (1, "#0a1018"))), L.polvo(160, 0, 0, w, 700, "#ffffff", 2, 0.8, sem))
    L.add(L.brillo(780, 420, 240, 240, "#cfe0ff", 0.5), L.brillo(780, 420, 70, 70, "#f4f6ff", 1.0, nucleo=0.8))
    for capa, (op, col, gr, n_, y0) in enumerate(((0.45, "#2a3a52", 12, 12, 1480), (0.75, "#141e30", 20, 9, 1520), (0.95, "#080c16", 28, 6, 1560))):
        for k in range(n_):
            bx = r.uniform(-30, w + 30)
            ax = bx + r.choice((-1, 1)) * r.uniform(60, 120)
            hh = 80 + capa * 30
            L.add(f'<path d="M{bx:.0f} {y0} Q{bx:.0f} {y0 - hh:.0f} {(bx + ax) / 2:.0f} {y0 - hh:.0f} Q{ax:.0f} {y0 - hh:.0f} {ax:.0f} {y0 - 2 * hh:.0f} L{ax:.0f} -20" stroke="{col}" stroke-width="{gr}" fill="none" opacity="{op}"/>')
        L.add(L.bruma(y0 - 60, 220, "#3a4a6a", 0.4))
    L.add(f'<path d="M-20 1560 Q300 1545 540 1556 Q800 1570 1100 1548 L1100 1940 L-20 1940 Z" fill="{L.lg((0, "#1e2a36"), (1, "#05080c"))}"/>')
    L.add(L.oscuridad(560, 900, 900, 1300, "#02040a", 0.6, 0.0, 0.2))
    return {}


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # fondos de los bancos del 2026-12-09 (cargados por ruta)
    if not os.path.exists(os.path.join(dirsvg, "bg_kelp.svg")):
        H = _carga("ilus_1209h", "2026-12-09-banco-h")
        J = _carga("ilus_1209j", "2026-12-09-banco-j")
        Fm = _carga("ilus_1209f", "2026-12-09-banco-f")
        A = _carga("ilus_1209a", "2026-12-09-banco-a")
        L09 = _carga("ilus_1209l", "2026-12-09-banco-l")
        A10 = _carga("ilus_1210a", "2026-12-10-banco-a")
        for i, (f, nombre) in enumerate(((H.bg_luna_tierra, "bg_luna_tierra"), (J.bg_abismo, "bg_abismo"),
                                         (Fm.bg_mar_abierto, "bg_mar_abierto"), (A.bg_oceano, "bg_oceano"), (L09.bg_laboratorio, "bg_laboratorio"), (A10.bg_kelp, "bg_kelp"))):
            L = IE.Lienzo(nombre, 1080, 1920, 9900 + i * 13)
            f(L)
            L.guardar(dirsvg, nombre)
    ilus.OUT = dirsvg
    # 01
    luna_mares(); luna_mares("luna_lava", "lava"); luna_mares("luna_oceanos", "oceano"); luna_mares("luna_tranquilidad", resalta=3); luna_mares("luna_joven", "joven")
    for f in ("vacia", "sube", "llena", "basalto"):
        cuenca_corte(f"cuenca_{f}", f)
    roca_basalto(); mapa_luna(); p_astronomo(); caja_muestras(); impacto_luna()
    # 02
    for f in "abc":
        medusa(f"medusa_{f}", f)
    medusa_cria(); quiste(); quiste("quiste_brilla", True); polipo(); polipo("polipo_solo", False); dedo_una(); tortuga_marina(); barco_carga()
    # 03
    pino_j("pino_j", 1); pino_j("pino_j2", 2, -1, 0.85); pino_j("pino_j3", 3, 1, 1.15); pino_recto("pino_recto", 1); pino_recto("pino_recto2", 2)
    tronco_curva(); pino_joven(); pino_joven("pino_joven_doblado", True); pino_joven("pino_joven_nieve", True, True)
    p_granjero("granjero_a", "a"); p_granjero("granjero_b", "b"); barco_madera(); silla_curva(); brujula(); aguja_brujula(); casa_vacia()
    fondos = ((bg_cielo_1651, {}, "bg_cielo_1651"), (bg_fondo_marino, {}, "bg_fondo_marino"), (bg_bosque, {}, "bg_bosque"),
              (bg_bosque, {"nieve": True, "sem": 1405}, "bg_bosque_nieve"), (bg_bosque, {"torcido": False, "sem": 1406}, "bg_bosque_recto"),
              (bg_bosque_noche, {}, "bg_bosque_noche"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9960 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
