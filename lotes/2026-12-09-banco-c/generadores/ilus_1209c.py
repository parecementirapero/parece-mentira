"""Ilustraciones del lote 2026-12-09-banco-c (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, que trae el del vídeo largo y los lotes 25-11..03-12) y añade solo
las piezas nuevas con los mismos ayudantes (`Lz`, `tubo`, `forma`, `figura`, `sombra_suelo`; fondos con `Lienzo`):
01 tienes tantas bacterias como células · 02 por qué se te duerme el pie.
Uso: python3 ilus_1209c.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_personajes as IP  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, figura, _pj, mat, F, P, sombra_suelo, tubo, forma, pliegue, bota, ad, D, mix, suave, PIEL2, PIEL4  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T03 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T03)

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
CALIDA = dict(luz=(-0.6, -0.8), rim="#ffd8a8")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


# =========================================================================== 01 · bacterias
def _pelillos(z, pts, r, sem, col, n=18, largo=16):
    rr = random.Random(sem)
    s = ""
    for _ in range(n):
        x, y = rr.choice(pts)
        a = rr.uniform(0, 2 * math.pi)
        x0, y0 = x + math.cos(a) * r, y + math.sin(a) * r
        x1, y1 = x0 + math.cos(a) * largo, y0 + math.sin(a) * largo
        s += f'<path d="M{F(x0)} {F(y0)} L{F(x1)} {F(y1)}" stroke="{col}" stroke-width="2.5" opacity="0.55" stroke-linecap="round"/>'
    z(s)


def bacilo(n="bact_bacilo", fot="a", c=("#8af0c8", "#2ab08a", "#0c5a48"), L=560, R=95):
    """Bacilo (bastón) visto de lado, con flagelos ondulados detrás (fotogramas a/b: la onda avanza)."""
    w, h = L + 360, 2 * R + 160
    z = Lz(f"{n}_{fot}", w, h, **FRIO)
    cy = h / 2
    x0, x1 = 330, 330 + L
    fase = 0 if fot == "a" else math.pi
    for k, dy in enumerate((-30, 0, 30)):
        pts = []
        for i in range(40):
            t = i / 39
            x = x0 + 20 - t * 320
            y = cy + dy * (1 - t * 0.2) + math.sin(t * 9 + fase + k) * (10 + 26 * t)
            pts.append((x, y))
        z(f'<path d="{suave(pts, False)}" stroke="{c[2]}" stroke-width="{12 - 2 * k}" fill="none" opacity="0.9" stroke-linecap="round"/>',
          f'<path d="{suave(pts, False)}" stroke="{c[0]}" stroke-width="3" fill="none" opacity="0.6" stroke-linecap="round"/>')
    _pelillos(z, [(x0 + R + i * (L - 2 * R) / 5, cy) for i in range(6)], R, 7, c[2], 26, 18)
    d = f"M{x0 + R} {cy - R} L{x1 - R} {cy - R} A{R} {R} 0 0 1 {x1 - R} {cy + R} L{x0 + R} {cy + R} A{R} {R} 0 0 1 {x0 + R} {cy - R} Z"
    z(f'<path d="{d}" fill="{z.lin((0, cy - R), (0, cy + R), [(0, c[0]), (0.35, c[1]), (0.85, c[2]), (1, mix(c[2], "#cfefff", 0.5))])}"/>')
    rr = random.Random(3)
    for _ in range(9):   # gránulos de dentro
        gx, gy = rr.uniform(x0 + R * 0.8, x1 - R * 0.8), rr.uniform(cy - R * 0.45, cy + R * 0.45)
        z(f'<ellipse cx="{F(gx)}" cy="{F(gy)}" rx="{F(rr.uniform(10, 22))}" ry="{F(rr.uniform(7, 14))}" fill="{c[2]}" opacity="0.35"/>')
    z(f'<path d="M{x0 + R} {cy - R * 0.62} L{x1 - R * 1.1} {cy - R * 0.62}" stroke="#ffffff" stroke-width="{F(R * 0.22)}" opacity="0.55" stroke-linecap="round"/>',
      f'<path d="{d}" fill="none" stroke="{mix(c[0], "#ffffff", 0.4)}" stroke-width="6" opacity="0.7"/>')
    z.guardar()
    return _a(f"{n}_{fot}")


def coco(n="bact_coco", c=("#e6b0ff", "#a85ad8", "#4a1a6a")):
    """Cadena de cocos (bolitas) curvada."""
    w, h = 760, 420
    z = Lz(n, w, h, **FRIO)
    pts = [(110 + i * 135, 250 - math.sin(i / 4 * math.pi) * 90) for i in range(5)]
    for i, (x, y) in enumerate(pts):
        r = 82 - abs(i - 2) * 4
        z(f'<circle cx="{F(x)}" cy="{F(y + 8)}" r="{r}" fill="#000" opacity="0.18"/>',
          f'<circle cx="{F(x)}" cy="{F(y)}" r="{r}" fill="{z.rad((x - r * 0.35, y - r * 0.4), r * 1.5, [(0, c[0]), (0.45, c[1]), (0.95, c[2]), (1, mix(c[2], "#cfefff", 0.5))])}"/>',
          f'<ellipse cx="{F(x - r * 0.3)}" cy="{F(y - r * 0.42)}" rx="{F(r * 0.32)}" ry="{F(r * 0.16)}" fill="#ffffff" opacity="0.5"/>',
          f'<circle cx="{F(x)}" cy="{F(y)}" r="{r}" fill="none" stroke="{mix(c[0], "#ffffff", 0.4)}" stroke-width="5" opacity="0.6"/>')
    z.guardar()
    return _a(n)


def espiral(n="bact_espiral", c=("#ffd08a", "#f08a2a", "#7a3a0a")):
    """Espirilo: sacacorchos naranja con volumen (bolitas solapadas a lo largo de una hélice)."""
    w, h = 900, 340
    z = Lz(n, w, h, **FRIO)
    s = ""
    N = 120
    for i in range(N):
        t = i / (N - 1)
        x = 80 + t * 740
        ph = t * 3.2 * 2 * math.pi
        y = h / 2 + math.sin(ph) * 70
        r = 34 + 6 * math.cos(ph)
        cc = c[1] if math.cos(ph) > 0 else c[2]
        s += f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r)}" fill="{cc}"/>'
        s += f'<circle cx="{F(x - r * 0.25)}" cy="{F(y - r * 0.35)}" r="{F(r * 0.45)}" fill="{c[0]}" opacity="{0.55 if math.cos(ph) > 0 else 0.15}"/>'
    z(s, f'<path d="M820 {h / 2} q40 -30 70 0" stroke="{c[2]}" stroke-width="6" fill="none"/>')
    z.guardar()
    return _a(n)


def vibrio(n="bact_vibrio", fot="a", c=("#a8d8ff", "#3a8ae0", "#123a7a")):
    """Vibrión: coma azul con un flagelo largo (fotogramas a/b)."""
    w, h = 760, 380
    z = Lz(f"{n}_{fot}", w, h, **FRIO)
    fase = 0 if fot == "a" else math.pi
    pts = [(250 - t * 240, 200 + math.sin(t * 8 + fase) * (8 + 30 * t)) for t in [i / 30 for i in range(31)]]
    z(f'<path d="{suave(pts, False)}" stroke="{c[2]}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    d = "M250 200 C260 110 420 60 560 90 C650 110 720 170 700 220 C680 270 600 250 520 230 C420 210 330 260 290 270 C250 280 240 240 250 200 Z"
    z(f'<path d="{d}" fill="{z.lin((0, 80), (0, 280), [(0, c[0]), (0.4, c[1]), (0.9, c[2]), (1, mix(c[2], "#cfefff", 0.5))])}"/>',
      '<path d="M320 170 C380 120 500 100 600 120" stroke="#ffffff" stroke-width="18" fill="none" opacity="0.45" stroke-linecap="round"/>',
      f'<path d="{d}" fill="none" stroke="{mix(c[0], "#ffffff", 0.4)}" stroke-width="5" opacity="0.7"/>')
    for gx, gy in ((420, 190), (520, 170), (610, 190)):
        z(f'<ellipse cx="{gx}" cy="{gy}" rx="18" ry="11" fill="{c[2]}" opacity="0.35"/>')
    z.guardar()
    return _a(f"{n}_{fot}")


def globulo_rojo(n="globulo_rojo"):
    """Glóbulo rojo: disco con el centro hundido, visto un poco desde arriba."""
    w, h = 600, 440
    z = Lz(n, w, h, **SALA)
    cx, cy, rx, ry = 300, 220, 270, 190
    z(f'<ellipse cx="{cx}" cy="{cy + 22}" rx="{rx}" ry="{ry}" fill="#5a0a10"/>',
      f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{z.rad((cx - 90, cy - 80), rx * 1.3, [(0, "#ff7a6a"), (0.5, "#d8262e"), (1, "#7a0a14")])}"/>',
      f'<ellipse cx="{cx + 10}" cy="{cy + 14}" rx="{rx * 0.5}" ry="{ry * 0.48}" fill="{z.rad((cx + 40, cy + 40), rx * 0.6, [(0, "#a01020"), (0.7, "#c81e2a"), (1, "#e8505a")])}"/>',
      f'<path d="M{cx - rx * 0.78} {cy - ry * 0.3} A{rx * 0.85} {ry * 0.85} 0 0 1 {cx + rx * 0.2} {cy - ry * 0.86}" stroke="#ffd0c8" stroke-width="16" fill="none" opacity="0.55" stroke-linecap="round"/>',
      f'<path d="M{cx - rx * 0.42} {cy + ry * 0.1} A{rx * 0.5} {ry * 0.48} 0 0 1 {cx + rx * 0.3} {cy - ry * 0.3}" stroke="#7a0a14" stroke-width="10" fill="none" opacity="0.5"/>')
    z.guardar()
    return _a(n)


def celula(n="celula", c=("#ffd6e4", "#f08ab0", "#9a3a6a")):
    """Célula humana de dibujo: membrana translúcida rosa, núcleo violeta y orgánulos."""
    w, h = 700, 640
    z = Lz(n, w, h, **SALA)
    pts = [(350 + math.cos(a) * (290 + 18 * math.sin(3 * a)), 320 + math.sin(a) * (270 + 14 * math.cos(2 * a))) for a in [i / 14 * 2 * math.pi for i in range(14)]]
    d = suave(pts)
    z(f'<path d="{d}" fill="#000" opacity="0.15" transform="translate(0 14)"/>',
      f'<path d="{d}" fill="{z.rad((260, 220), 420, [(0, c[0], 0.95), (0.6, c[1], 0.85), (1, c[2], 0.9)])}"/>')
    rr = random.Random(5)
    for _ in range(10):
        x, y = rr.uniform(150, 560), rr.uniform(140, 520)
        if math.hypot(x - 380, y - 330) < 150:
            continue
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(rr.uniform(20, 40))}" ry="{F(rr.uniform(10, 18))}" fill="#e85a8a" opacity="0.6" transform="rotate({rr.randint(0, 180)} {F(x)} {F(y)})"/>')
    z(f'<circle cx="380" cy="330" r="120" fill="{z.rad((340, 290), 170, [(0, "#d8a8ff"), (0.6, "#8a4ad0"), (1, "#3a1a6a")])}"/>',
      '<circle cx="400" cy="350" r="34" fill="#2a0a4a" opacity="0.6"/>',
      '<ellipse cx="345" cy="282" rx="42" ry="20" fill="#ffffff" opacity="0.4"/>',
      f'<path d="{d}" fill="none" stroke="#fff0f6" stroke-width="7" opacity="0.8"/>',
      '<path d="M140 250 A240 220 0 0 1 330 70" stroke="#ffffff" stroke-width="16" fill="none" opacity="0.45" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def _silueta(cx=350):
    """Silueta de cuerpo de frente (cabeza a cadera, brazos separados del tronco) para el cuerpo «de cristal»."""
    return (f"M{cx} 40 C{cx + 80} 40 {cx + 105} 110 {cx + 100} 170 C{cx + 96} 230 {cx + 70} 270 {cx + 48} 290 L{cx + 52} 330 "
            f"C{cx + 150} 345 {cx + 215} 360 {cx + 240} 430 C{cx + 265} 560 {cx + 285} 760 {cx + 300} 990 C{cx + 302} 1010 {cx + 262} 1012 {cx + 258} 990 "
            f"C{cx + 240} 800 {cx + 215} 640 {cx + 190} 560 C{cx + 180} 680 {cx + 168} 760 {cx + 175} 840 C{cx + 195} 950 {cx + 205} 1060 {cx + 200} 1150 "
            f"L{cx - 200} 1150 C{cx - 205} 1060 {cx - 195} 950 {cx - 175} 840 C{cx - 168} 760 {cx - 180} 680 {cx - 190} 560 "
            f"C{cx - 215} 640 {cx - 240} 800 {cx - 258} 990 C{cx - 262} 1012 {cx - 302} 1010 {cx - 300} 990 C{cx - 285} 760 {cx - 265} 560 {cx - 240} 430 "
            f"C{cx - 215} 360 {cx - 150} 345 {cx - 52} 330 L{cx - 48} 290 C{cx - 70} 270 {cx - 96} 230 {cx - 100} 170 C{cx - 105} 110 {cx - 80} 40 {cx} 40 Z")


def cuerpo_rx(n="cuerpo_rx"):
    """Cuerpo de cristal (de frente, de la cabeza a la cadera), con costillas y tripas tenues."""
    w, h = 700, 1200
    z = Lz(n, w, h, **FRIO)
    d = _silueta()
    z(f'<path d="{d}" fill="{z.lin((0, 0), (700, 0), [(0, "#7ae8ff", 0.35), (0.5, "#2a7ab8", 0.22), (1, "#0a2a5a", 0.4)])}"/>')
    for k in range(6):   # costillas
        y = 470 + k * 42
        z(f'<path d="M350 {y - 20} C300 {y - 10} 230 {y} 175 {y + 40}" stroke="#cfefff" stroke-width="9" fill="none" opacity="0.28" stroke-linecap="round"/>'
          f'<path d="M350 {y - 20} C400 {y - 10} 470 {y} 525 {y + 40}" stroke="#cfefff" stroke-width="9" fill="none" opacity="0.28" stroke-linecap="round"/>')
    z('<path d="M350 340 L350 760" stroke="#cfefff" stroke-width="14" opacity="0.2"/>')
    z(f'<path d="{d}" fill="none" stroke="#9af6ff" stroke-width="7" opacity="0.9"/>',
      '<path d="M270 90 C240 130 245 200 270 240" stroke="#ffffff" stroke-width="12" fill="none" opacity="0.4" stroke-linecap="round"/>',
      '<path d="M150 420 C130 520 125 640 135 760" stroke="#ffffff" stroke-width="12" fill="none" opacity="0.3" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def _colon_d():
    """Marco del colon (ascendente, transverso, descendente) dentro del cuerpo de cristal."""
    return [(225, 1060), (215, 960), (212, 860), (225, 790), (300, 770), (400, 775), (480, 790), (492, 880), (488, 980), (470, 1060), (420, 1090)]


def colon(n="colon", brillo=False):
    """Intestino grueso con abolladuras (haustras), naranja; `brillo`: versión encendida (halo)."""
    w, h = 700, 1200
    z = Lz(n, w, h, **CALIDA)
    pts = _colon_d()
    camino = suave(pts, False)
    rr = random.Random(9)
    s = ""
    # intestino delgado (enredo rosa dentro del marco)
    for i in range(14):
        x, y = 260 + (i % 4) * 60 + rr.uniform(-10, 10), 830 + (i // 4) * 55 + rr.uniform(-8, 8)
        s += f'<path d="M{F(x - 40)} {F(y)} C{F(x - 20)} {F(y - 40)} {F(x + 20)} {F(y + 40)} {F(x + 40)} {F(y)}" stroke="#f08aa0" stroke-width="22" fill="none" opacity="0.75" stroke-linecap="round"/>'
    if brillo:
        z(f'<path d="{camino}" stroke="#ffb040" stroke-width="120" fill="none" opacity="0.35" stroke-linecap="round" filter="url(#blur20)"/>')
    z(s, f'<path d="{camino}" stroke="#7a3a10" stroke-width="66" fill="none" stroke-linecap="round"/>',
      f'<path d="{camino}" stroke="#e8823a" stroke-width="54" fill="none" stroke-linecap="round"/>',
      f'<path d="{camino}" stroke="#ffc48a" stroke-width="18" fill="none" opacity="0.6" stroke-linecap="round" transform="translate(-8 -8)"/>')
    # haustras: surcos cada pocos píxeles a lo largo
    for i in range(len(pts) - 1):
        (xa, ya), (xb, yb) = pts[i], pts[i + 1]
        for k in range(2):
            t = (k + 0.5) / 2
            x, y = xa + (xb - xa) * t, ya + (yb - ya) * t
            dx, dy = xb - xa, yb - ya
            m = math.hypot(dx, dy) or 1
            nx, ny = -dy / m * 27, dx / m * 27
            s2 = f'<path d="M{F(x + nx)} {F(y + ny)} L{F(x - nx)} {F(y - ny)}" stroke="#8a3a10" stroke-width="5" opacity="0.6" stroke-linecap="round"/>'
            z(s2)
    z.guardar(textura=False)
    return _a(n)


def microscopio(n="microscopio"):
    """Microscopio de laboratorio de lado: pie negro, brazo blanco, tubo y platina."""
    w, h = 520, 760
    z = Lz(n, w, h, **SALA)
    blanco, negro, metal = mat("#e8ecf0", "#ffffff", "#9aa4b0"), mat("#2a2e36", "#4a505c", "#121418"), mat("#b8c0c8", "#ffffff", "#6a7480")
    sombra_suelo(z, 260, 735, 220, 22)
    forma(z, "M90 700 L430 700 Q450 700 450 720 L450 740 L70 740 L70 720 Q70 700 90 700 Z", negro, (0, 700), (0, 740))
    forma(z, "M300 700 C300 560 330 440 360 330 L410 340 C380 450 360 560 370 700 Z", blanco, (300, 0), (410, 0))
    forma(z, "M150 520 L370 520 L370 550 L150 550 Z", negro, (0, 520), (0, 550))
    forma(z, "M220 430 L300 430 L300 520 L220 520 Z", metal, (220, 0), (300, 0))
    tubo(z, (330, 120), (230, 430), 44, 36, blanco)
    tubo(z, (345, 60), (330, 140), 34, 30, negro)
    tubo(z, (250, 400), (245, 470), 22, 16, metal)
    z('<circle cx="395" cy="470" r="34" fill="#4a505c"/><circle cx="395" cy="470" r="18" fill="#8a929c"/>',
      '<path d="M190 600 L330 600" stroke="#ffe08a" stroke-width="10" opacity="0.8"/>')
    z.guardar()
    return _a(n)


def inodoro(n="inodoro"):
    """Inodoro blanco de cerámica, en tres cuartos, con la tapa bajada (limpio)."""
    w, h = 620, 860
    z = Lz(n, w, h, **SALA)
    cer = mat("#eef2f6", "#ffffff", "#a8b4c0")
    sombra_suelo(z, 300, 835, 220, 24)
    forma(z, "M150 40 L470 40 Q490 40 490 60 L490 330 Q490 350 470 350 L150 350 Q130 350 130 330 L130 60 Q130 40 150 40 Z", cer, (130, 0), (490, 0))
    forma(z, "M120 20 L500 20 Q520 20 520 40 L520 60 L100 60 L100 40 Q100 20 120 20 Z", cer, (0, 20), (0, 60))
    forma(z, "M200 820 L420 820 L440 600 L180 600 Z", cer, (180, 0), (440, 0))
    forma(z, "M80 470 C80 400 540 400 540 470 C540 600 440 650 310 650 C180 650 80 600 80 470 Z", cer, (80, 420), (540, 650))
    forma(z, "M70 450 C70 380 550 380 550 450 L550 470 C550 540 70 540 70 470 Z", mat("#f6f8fa", "#ffffff", "#c0c8d0"), (0, 390), (0, 540))
    z('<path d="M120 430 C200 395 420 395 500 430" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.8"/>',
      '<rect x="400" y="80" width="56" height="18" rx="9" fill="#c0c8d0"/>')
    z.guardar()
    return _a(n)


def balanza(prefijo="balanza"):
    """Balanza de platillos de latón: base (pie y columna), brazo (gira en su centro) y platillo (cuelga de su gancho, arriba)."""
    lat = mat("#e8b84a", "#fff0b0", "#8a5a10")
    z = Lz(prefijo + "_base", 400, 820, **SALA)
    sombra_suelo(z, 200, 800, 170, 20)
    forma(z, "M60 760 L340 760 Q360 760 360 780 L360 800 L40 800 L40 780 Q40 760 60 760 Z", lat, (0, 760), (0, 800))
    tubo(z, (200, 60), (200, 760), 20, 28, lat)
    z('<circle cx="200" cy="50" r="32" fill="#b88a20"/><circle cx="200" cy="50" r="14" fill="#fff0b0"/>')
    z.guardar()
    _a(prefijo + "_base")
    z = Lz(prefijo + "_brazo", 900, 120, **SALA)
    forma(z, "M40 50 L860 50 Q880 60 860 70 L40 70 Q20 60 40 50 Z", lat, (0, 50), (0, 70))
    z('<path d="M450 20 L480 60 L450 100 L420 60 Z" fill="#b88a20"/>',
      '<circle cx="40" cy="60" r="16" fill="#8a5a10"/><circle cx="860" cy="60" r="16" fill="#8a5a10"/>')
    z.guardar()
    _a(prefijo + "_brazo")
    z = Lz(prefijo + "_plato", 420, 460, **SALA)
    z('<path d="M210 12 L50 380 M210 12 L370 380 M210 12 L210 370" stroke="#8a5a10" stroke-width="5" opacity="0.9"/>',
      '<circle cx="210" cy="14" r="12" fill="#b88a20"/>')
    forma(z, "M20 380 Q210 330 400 380 Q380 450 210 450 Q40 450 20 380 Z", lat, (0, 340), (0, 450))
    z('<path d="M30 380 Q210 345 390 380" stroke="#fff0b0" stroke-width="6" fill="none" opacity="0.8"/>')
    z.guardar()
    return _a(prefijo + "_plato")


def bascula_cocina(n="bascula_cocina"):
    """Báscula de cocina con plato plano y esfera redonda delante (sin números)."""
    w, h = 640, 520
    z = Lz(n, w, h, **SALA)
    cuerpo, plato = mat("#e8eef2", "#ffffff", "#98a4b0"), mat("#c8d0d8", "#ffffff", "#7a8490")
    sombra_suelo(z, 320, 500, 280, 24)
    forma(z, "M90 160 L550 160 L590 480 Q590 500 570 500 L70 500 Q50 500 50 480 Z", cuerpo, (50, 0), (590, 0))
    forma(z, "M30 120 Q320 90 610 120 L600 160 Q320 185 40 160 Z", plato, (0, 90), (0, 170))
    z('<circle cx="320" cy="340" r="120" fill="#3a404a"/>', f'<circle cx="320" cy="340" r="104" fill="{z.rad((290, 300), 140, [(0, "#ffffff"), (1, "#d8dee4")])}"/>')
    for k in range(12):
        a = math.radians(-120 + k * 22)
        z(f'<path d="M{F(320 + math.sin(a) * 84)} {F(340 - math.cos(a) * 84)} L{F(320 + math.sin(a) * 98)} {F(340 - math.cos(a) * 98)}" stroke="#3a404a" stroke-width="5"/>')
    z('<path d="M320 340 L380 270" stroke="#d62f22" stroke-width="8" stroke-linecap="round"/><circle cx="320" cy="340" r="12" fill="#3a404a"/>',
      '<path d="M235 280 A100 100 0 0 1 300 240" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.7" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def masa_bacterias(n="masa_bacterias"):
    """Montoncito verde brillante hecho de bacterias apiñadas (para ponerlo en la báscula)."""
    w, h = 560, 320
    z = Lz(n, w, h, **FRIO)
    d = "M30 300 C20 200 120 120 200 110 C260 40 360 50 400 110 C480 120 550 200 530 300 Z"
    z(f'<path d="{d}" fill="{z.lin((0, 60), (0, 300), [(0, "#9affd0"), (0.4, "#2ab08a"), (1, "#0c4a38")])}"/>')
    rr = random.Random(12)
    s = ""
    for _ in range(70):
        x, y = rr.uniform(60, 500), rr.uniform(130, 290)
        if y < 300 - (1 - abs(x - 280) / 260) * 220 + 20:
            continue
        a = rr.randint(0, 180)
        col = rr.choice(["#0c5a48", "#5ae0b0", "#1a8a6a", "#a85ad8", "#f08a2a"])
        s += f'<rect x="{F(x - 16)}" y="{F(y - 6)}" width="32" height="12" rx="6" fill="{col}" opacity="0.75" transform="rotate({a} {F(x)} {F(y)})"/>'
    z(s, '<path d="M120 170 C170 130 230 120 280 115" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.45" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def hoja_calculo(n="hoja_calculo"):
    """Hoja de papel amarillenta con operaciones garabateadas (sin letras ni números legibles) y un lápiz."""
    w, h = 620, 760
    z = Lz(n, w, h, **CALIDA)
    pap = mat("#f4e6c0", "#fffaf0", "#c8b07a")
    z('<path d="M70 60 L560 40 L580 700 L90 720 Z" fill="#000" opacity="0.2" transform="translate(10 14)"/>')
    forma(z, "M70 60 L560 40 L580 700 L90 720 Z", pap, (70, 40), (580, 720))
    rr = random.Random(72)
    for k in range(9):
        y = 130 + k * 62
        x0 = 120 + rr.uniform(0, 30)
        pts = [(x0 + i * 22, y + rr.uniform(-6, 6) + i * -0.6) for i in range(rr.randint(10, 17))]
        z(f'<path d="{suave(pts, False)}" stroke="#3a3a5a" stroke-width="5" fill="none" opacity="0.75" stroke-linecap="round"/>')
        if k in (3, 7):
            z(f'<path d="M{F(x0)} {y + 26} L{F(x0 + 300)} {y + 22}" stroke="#3a3a5a" stroke-width="5" opacity="0.8"/>')
    z('<ellipse cx="330" cy="640" rx="150" ry="46" fill="none" stroke="#c0392b" stroke-width="7" opacity="0.8" transform="rotate(-3 330 640)"/>')
    tubo(z, (600, 260), (420, 610), 20, 20, mat("#f2c230", "#ffe07a", "#a67a10"))
    z('<path d="M420 610 L405 650 L438 622 Z" fill="#3a2a1a"/>')
    z.guardar()
    return _a(n)


# ---------------------------------------------------------------- fondos 01
def bg_colon(L, sem=1901):
    """Interior del intestino grueso: túnel rosado con pliegues (haustras) en perspectiva y brillos húmedos."""
    w, h = L.w, L.h
    cx, cy = 540, 860
    L.add(L.rect(L.rgu(cx, cy, 900, 1300, (0, "#2a0610", 1), (0.35, "#6a1a2a", 1), (0.8, "#a83a4a", 1), (1, "#5a1220", 1))))
    r = random.Random(sem)
    for k in range(13, 0, -1):
        t = k / 13
        rx, ry = 70 + t ** 1.6 * 1100, 90 + t ** 1.6 * 1500
        ox, oy = math.sin(k * 0.7) * 30 * t, math.cos(k * 0.5) * 30 * t
        col = mix("#ff9aa8", "#5a1220", 1 - t)
        L.add(f'<ellipse cx="{cx + ox:.0f}" cy="{cy + oy:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="none" stroke="{col}" stroke-width="{8 + 50 * t:.0f}" opacity="{0.25 + 0.5 * t:.2f}"/>',
              f'<ellipse cx="{cx + ox - 6 * t:.0f}" cy="{cy + oy - 10 * t:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="none" stroke="#ffd8de" stroke-width="{2 + 6 * t:.0f}" opacity="{0.2 * t:.2f}"/>')
    L.add(L.brillo(cx, cy, 160, 200, "#05000a", 0.95))
    for _ in range(26):   # brillos húmedos
        a = r.uniform(0, 2 * math.pi)
        d = r.uniform(0.3, 1.0)
        x, y = cx + math.cos(a) * d * 600, cy + math.sin(a) * d * 900
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(8, 26) * d:.0f}" ry="{r.uniform(3, 8) * d:.0f}" fill="#ffffff" opacity="{r.uniform(0.2, 0.55):.2f}" transform="rotate({math.degrees(a) + 90:.0f} {x:.0f} {y:.0f})"/>')
    L.add(L.polvo(50, 0, 300, w, 1500, "#ffd0d8", 3.0, 0.5, sem))
    L.add(L.oscuridad(cx, cy, w * 0.95, h * 0.75, color="#1a0208", op=0.7, medio=0.2))
    return {}


def bg_sangre(L, sem=1902):
    """Dentro de un vaso sanguíneo: túnel rojo liso con luz al fondo."""
    w, h = L.w, L.h
    cx, cy = 540, 820
    L.add(L.rect(L.rgu(cx, cy, 900, 1300, (0, "#ffb0a0", 1), (0.25, "#c8303a", 1), (0.7, "#7a0a18", 1), (1, "#2a0208", 1))))
    for k in range(10, 0, -1):
        t = k / 10
        rx, ry = 100 + t ** 1.7 * 1000, 140 + t ** 1.7 * 1400
        L.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx:.0f}" ry="{ry:.0f}" fill="none" stroke="#ff8a80" stroke-width="{4 + 14 * t:.0f}" opacity="{0.08 + 0.15 * t:.2f}"/>')
    L.add(L.luz(cx, cy, 300, 400, "#ffd8c8", 0.6))
    L.add(L.polvo(60, 0, 300, w, 1500, "#ffd0c8", 3.5, 0.5, sem))
    L.add(L.oscuridad(cx, cy, w * 0.95, h * 0.75, color="#1a0206", op=0.75, medio=0.25))
    return {}


def bg_lab(L, sem=1903):
    """Laboratorio claro: pared azul grisácea, ventana con luz de día, estantes con frascos y mesa al fondo."""
    w, h = L.w, L.h
    ys = 1460
    L.add(L.rect(L.lg((0, "#b8c8d4"), (1, "#dfe8ee")), h=ys))
    L.add('<rect x="600" y="300" width="380" height="520" fill="#eaf6ff"/>', L.luz(790, 560, 520, 620, "#ffffff", 0.7),
          '<rect x="600" y="300" width="380" height="520" fill="none" stroke="#7a8a96" stroke-width="16"/><rect x="782" y="300" width="16" height="520" fill="#7a8a96"/>',
          f'<path d="M600 820 L380 {ys} L1080 {ys} L980 820 Z" fill="#ffffff" opacity="0.12"/>')
    r = random.Random(sem)
    for yy in (520, 760):   # estantes con frascos
        L.add(f'<rect x="60" y="{yy}" width="420" height="16" fill="#8a9aa6"/>')
        x = 80
        while x < 450:
            fw, fh = r.uniform(34, 60), r.uniform(60, 130)
            col = r.choice(["#6ad0e0", "#ffd23f", "#e86a8a", "#8ae06a", "#ffffff"])
            L.add(f'<rect x="{x:.0f}" y="{yy - fh:.0f}" width="{fw:.0f}" height="{fh:.0f}" rx="8" fill="#ffffff" opacity="0.5"/>'
                  f'<rect x="{x + 4:.0f}" y="{yy - fh * 0.55:.0f}" width="{fw - 8:.0f}" height="{fh * 0.55 - 4:.0f}" rx="5" fill="{col}" opacity="0.8"/>')
            x += fw + r.uniform(8, 20)
    # mesa de laboratorio al fondo
    L.add(f'<rect x="0" y="1080" width="{w}" height="40" fill="#3a4a56"/><rect x="0" y="1120" width="{w}" height="{ys - 1120}" fill="{L.lg((0, "#e8eef2"), (1, "#b0bcc6"))}"/>')
    for x in range(40, w, 260):
        L.add(f'<rect x="{x}" y="1150" width="220" height="{ys - 1180}" rx="6" fill="none" stroke="#8a9aa6" stroke-width="4"/><rect x="{x + 95}" y="1180" width="30" height="8" rx="4" fill="#5a6a76"/>')
    L.add(L.rect(L.lg((0, "#9aa8b4"), (1, "#5a6874")), y=ys, h=h - ys))
    for k in range(8):
        y = ys + 12 + k * k * 9
        L.add(f'<path d="M0 {y} L{w} {y}" stroke="#3a4650" stroke-width="3" opacity="0.35"/>')
    L.add(L.oscuridad(540, 900, w * 0.95, h * 0.75, color="#1a2a36", op=0.45, medio=0.1))
    return {}


def bg_bano(L, sem=1904):
    """Cuarto de baño: azulejos claros, ventanuco con luz, suelo de baldosas."""
    w, h = L.w, L.h
    ys = 1450
    L.add(L.rect(L.lg((0, "#d8e8ee"), (1, "#eef6f8")), h=ys))
    for y in range(300, ys, 90):
        L.add(f'<path d="M0 {y} L{w} {y}" stroke="#a8c0ca" stroke-width="3"/>')
    for x in range(0, w + 1, 90):
        L.add(f'<path d="M{x} 300 L{x} {ys}" stroke="#a8c0ca" stroke-width="3"/>')
    L.add(f'<rect x="0" y="0" width="{w}" height="300" fill="#c8dce4"/><rect x="0" y="292" width="{w}" height="14" fill="#7aa0b0"/>')
    L.add('<rect x="700" y="420" width="260" height="200" fill="#f4fbff"/>', L.luz(830, 520, 360, 300, "#ffffff", 0.7),
          '<rect x="700" y="420" width="260" height="200" fill="none" stroke="#7a8a96" stroke-width="12"/>')
    L.add('<rect x="80" y="700" width="200" height="16" rx="8" fill="#b8c0c8"/><rect x="120" y="716" width="120" height="180" fill="#5ab0d0" opacity="0.8"/>')
    L.add(L.rect(L.lg((0, "#8aa4b0"), (1, "#4a6470")), y=ys, h=h - ys))
    for k in range(8):
        L.add(f'<path d="M0 {ys + 14 + k * k * 9} L{w} {ys + 14 + k * k * 9}" stroke="#2a3a44" stroke-width="3" opacity="0.4"/>')
    L.add(L.oscuridad(540, 1000, w * 0.95, h * 0.75, color="#1a2a36", op=0.4, medio=0.1))
    return {}


# =========================================================================== 02 · el pie dormido
CRUZA = _pj(nombre="cruza", peinado="corto", pelo="#2a1a10", top=mat("#2f8a6a", "#5fc09a", "#174a3a"), prenda="polar",
            pant=mat("#3b5274", "#5f7aa0", "#1f2c42"), vaquero=True, calzado="zapato", bota=mat("#e8e4dc", "#ffffff", "#9a968e"),
            suela="#c0392b", edad=30, piel=PIEL2, iris="#3a2414")
U = 112


def _silla(z, x, y_asiento, suelo, ancho=2.3 * U):
    """Silla de madera vista en tres cuartos (asiento, respaldo y patas)."""
    mad = mat("#8a5a32", "#c08a52", "#4a2e16")
    for xx, dz in ((x - 0.1 * U, 0), (x + ancho * 0.85, 0)):
        z(f'<rect x="{F(xx)}" y="{F(y_asiento)}" width="{F(0.16 * U)}" height="{F(suelo - y_asiento)}" fill="{mad["s"]}"/>')
    forma(z, f"M{F(x - 0.2 * U)} {F(y_asiento - 0.1 * U)} L{F(x + ancho)} {F(y_asiento - 0.1 * U)} L{F(x + ancho + 0.1 * U)} {F(y_asiento + 0.18 * U)} L{F(x - 0.25 * U)} {F(y_asiento + 0.18 * U)} Z",
          mad, (0, y_asiento - 0.1 * U), (0, y_asiento + 0.18 * U))
    forma(z, f"M{F(x - 0.3 * U)} {F(y_asiento - 2.6 * U)} L{F(x - 0.08 * U)} {F(y_asiento - 2.6 * U)} L{F(x + 0.02 * U)} {F(y_asiento)} L{F(x - 0.2 * U)} {F(y_asiento)} Z",
          mad, (x - 0.3 * U, 0), (x, 0))


def _pierna(z, pj, Hh, K, A, lejos=False, pie_ang=0, dirx=1):
    """Pierna con pantalón y zapato, con el mismo acabado que `figura` (tubos con volumen, pliegue en la rodilla)."""
    mp = IP.oscuro(pj["pant"], 0.2) if lejos else pj["pant"]
    a2 = math.degrees(math.atan2(A[0] - K[0], A[1] - K[1]))
    bota(z, A, U, pj["bota"], dirx=dirx, vista="lado", ang=pie_ang, cana=0.05, tipo="zapato", oscura=0.2 if lejos else 0.0, suela=pj.get("suela", "#1e1a17"))
    Ab = ad(A, D(a2), 0.04 * U)
    tubo(z, K, Ab, 0.205 * U, 0.165 * U, mp, bul=0.04, tb=0.35)
    tubo(z, Hh, K, 0.33 * U, 0.21 * U, mp, bul=0.02)
    n1 = D(a2 + 90)
    pliegue(z, f"M{P(ad(K, n1, -0.13 * U))} Q{P(ad(ad(K, D(a2), 0.18 * U), n1, 0.0))} {P(ad(K, n1, 0.14 * U))}", mp, 0.022 * U, 0.5)


def _geo_sentado(cruzado=True):
    w, h = 900, 1000
    suelo = 975
    Pv = (330, suelo - 1.85 * U - 0.15 * U)
    Hn = ad(Pv, (0, 0), 0)
    Hn = (Pv[0] - 0.26 * U * 0.0 + 0.0, Pv[1] - 0.0)
    far_A = (Pv[0] + 1.75 * U, suelo - 0.29 * U)
    if cruzado:
        Kn = (Pv[0] + 1.62 * U, Pv[1] - 0.42 * U)
        An = (Kn[0] + 0.75 * U, Kn[1] + 1.38 * U)
    else:
        Kn = (Pv[0] + 1.68 * U, Pv[1] - 0.02 * U)
        An = (Kn[0] - 0.05 * U, suelo - 0.29 * U)
    return w, h, suelo, Pv, Kn, An, far_A


def sentado(n, cruzado=True, sin_pierna=False, ex="neutra", ang=0):
    """Persona sentada en una silla, en tres cuartos mirando a la derecha. `cruzado`: pierna de delante sobre la otra.
    `sin_pierna`: sin la pierna de delante (se monta aparte con `pierna_cruza`, que gira sobre la cadera)."""
    w, h, suelo, Pv, Kn, An, far_A = _geo_sentado(cruzado)
    z = IP._cuadro(n, w, h, SALA)
    sombra_suelo(z, 430, suelo - 6, 2.8 * U, 0.3 * U)
    _silla(z, Pv[0] - 0.9 * U, Pv[1] + 0.2 * U, suelo)
    piernas = [dict(lado="far", obj=far_A, flex=1, pie=dict(ang=0))]
    brazos = [dict(lado="near", obj=(Pv[0] + 1.15 * U, Pv[1] - 0.45 * U), flex=-1, ah=60, mano=dict(t="lado", c=0.5, pal=1), z=33),
              dict(lado="far", obj=(Pv[0] + 1.25 * U, Pv[1] - 0.35 * U), flex=-1, ah=40, mano=dict(t="lado", c=0.5, pal=1))]
    if not sin_pierna:
        def pn(z, J):
            _pierna(z, CRUZA, J["T"](0, -0.26), Kn, An, pie_ang=-20 if cruzado else 0)
        capas = [(30 if cruzado else 14, pn)]
    else:
        capas = []
    J = figura(z, Pv, U, CRUZA, "tq", tronco=176, cab=dict(ex=ex, ang=ang), brazos=brazos, piernas=piernas, capas=capas)
    z.guardar()
    return _a(n)


def pierna_cruza(n="pierna_cruza"):
    """La pierna de delante (cruzada) sola, en un lienzo centrado en la CADERA para girarla sobre ella al cruzar."""
    w0, h0, suelo, Pv, Kn, An, _ = _geo_sentado(True)
    up = D(176)
    Hh = (Pv[0] - up[1] * -0.26 * U, Pv[1] + up[0] * -0.26 * U)  # = T(0, -0.26) de `figura` (cadera de delante)
    R = 3.4 * U
    w = h = int(2 * R)
    z = IP._cuadro(n, w, h, SALA)
    dx, dy = w / 2 - Hh[0], h / 2 - Hh[1]
    _pierna(z, CRUZA, (Hh[0] + dx, Hh[1] + dy), (Kn[0] + dx, Kn[1] + dy), (An[0] + dx, An[1] + dy), pie_ang=-20)
    z.guardar()
    return _a(n)


def _pierna_lado_d():
    """Contorno de una pierna desnuda de lado (muslo arriba, rodilla, pantorrilla, pie a la derecha). Lienzo 700×1500."""
    return ("M210 40 C330 30 420 50 440 120 C450 300 420 520 400 640 C395 690 410 720 400 760 C380 880 400 1000 380 1150 "
            "C375 1230 380 1290 390 1330 C430 1340 540 1350 640 1380 C680 1395 690 1440 650 1450 L330 1455 C290 1455 280 1420 270 1380 "
            "C260 1300 250 1230 240 1150 C200 1000 180 880 200 770 C210 700 190 660 190 620 C170 500 150 300 160 120 C165 70 180 45 210 40 Z")


def pierna_rx(n="pierna_rx"):
    """Pierna de lado en «rayos X»: piel translúcida, hueso tenue (fémur, rodilla, tibia, pie)."""
    w, h = 700, 1500
    z = Lz(n, w, h, **SALA)
    d = _pierna_lado_d()
    z(f'<path d="{d}" fill="{z.lin((150, 0), (450, 0), [(0, "#f6cfae", 0.95), (0.5, "#e3b08c", 0.85), (1, "#b07656", 0.95)])}"/>')
    hueso = "#fff6e8"
    z(f'<path d="M300 80 C320 300 315 520 305 690" stroke="{hueso}" stroke-width="46" fill="none" opacity="0.45" stroke-linecap="round"/>',
      f'<ellipse cx="300" cy="715" rx="58" ry="34" fill="{hueso}" opacity="0.45"/>',
      f'<path d="M300 750 C300 900 310 1100 320 1320" stroke="{hueso}" stroke-width="38" fill="none" opacity="0.45" stroke-linecap="round"/>',
      f'<path d="M330 1390 C420 1395 520 1405 610 1420" stroke="{hueso}" stroke-width="26" fill="none" opacity="0.4" stroke-linecap="round"/>',
      f'<path d="{d}" fill="none" stroke="#8a5a3c" stroke-width="5" opacity="0.7"/>',
      '<path d="M190 160 C180 300 185 450 200 600" stroke="#ffffff" stroke-width="16" fill="none" opacity="0.35" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


NERVIO_PTS = [(255, 60), (245, 300), (240, 560), (225, 690), (205, 740), (230, 800), (262, 1000), (282, 1250), (300, 1380), (420, 1405), (600, 1425)]
VASO_PTS = [(350, 60), (360, 300), (350, 560), (320, 680), (300, 760), (335, 1000), (340, 1250), (350, 1370), (460, 1395), (590, 1412)]


def pierna_linea(n, pts, color, ancho, halo=None):
    """Línea que recorre la pierna (nervio amarillo o vaso rojo) en el mismo lienzo que `pierna_rx`."""
    w, h = 700, 1500
    z = Lz(n, w, h, **SALA)
    c = suave(pts, False)
    if halo:
        z(f'<path d="{c}" stroke="{halo}" stroke-width="{ancho * 3.2}" fill="none" opacity="0.4" stroke-linecap="round" filter="url(#blur20)"/>')
    z(f'<path d="{c}" stroke="{mix(color, "#000000", 0.45)}" stroke-width="{ancho + 6}" fill="none" stroke-linecap="round"/>',
      f'<path d="{c}" stroke="{color}" stroke-width="{ancho}" fill="none" stroke-linecap="round"/>',
      f'<path d="{c}" stroke="#ffffff" stroke-width="{ancho * 0.3}" fill="none" opacity="0.5" stroke-linecap="round" transform="translate(-3 -3)"/>')
    z.guardar(textura=False)
    return _a(n)


def seccion_nervio(n="seccion_nervio"):
    """Nervio cortado: funda con haces de fibras amarillas y dos vasitos rojos que lo alimentan."""
    w, h = 700, 700
    z = Lz(n, w, h, **SALA)
    z(f'<circle cx="350" cy="350" r="300" fill="{z.rad((280, 260), 400, [(0, "#fff0d0"), (0.7, "#e8c890"), (1, "#a8804a")])}"/>')
    rr = random.Random(21)
    for cx, cy, R in ((250, 260, 110), (450, 280, 100), (330, 460, 120), (500, 470, 70)):
        z(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#c89a50"/>')
        for _ in range(int(R * 0.35)):
            a, d = rr.uniform(0, 2 * math.pi), rr.uniform(0, R - 18)
            x, y = cx + math.cos(a) * d, cy + math.sin(a) * d
            z(f'<circle cx="{F(x)}" cy="{F(y)}" r="13" fill="#ffe24a"/><circle cx="{F(x - 3)}" cy="{F(y - 3)}" r="5" fill="#fff8c0"/>')
    for cx, cy, r in ((150, 420, 38), (560, 170, 30), (420, 600, 26)):
        z(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#7a0a14"/><circle cx="{cx}" cy="{cy}" r="{r - 9}" fill="#d8262e"/>')
    z('<circle cx="350" cy="350" r="300" fill="none" stroke="#fff6e0" stroke-width="12"/>',
      '<path d="M110 250 A260 260 0 0 1 300 70" stroke="#ffffff" stroke-width="18" fill="none" opacity="0.5" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def pie_descalzo(n="pie_descalzo"):
    """Pie descalzo de lado (punta a la derecha), grande, con dedos y uña."""
    w, h = 1000, 560
    z = Lz(n, w, h, **SALA)
    piel = mat(PIEL2["b"], PIEL2["l"], PIEL2["s"])
    sombra_suelo(z, 520, 530, 430, 30)
    d = ("M180 40 L360 40 C370 160 400 260 520 320 C640 360 780 380 880 400 C940 410 960 470 930 500 C900 520 800 520 700 515 "
         "L260 515 C170 515 120 470 130 400 C140 320 160 240 180 40 Z")
    forma(z, d, piel, (300, 80), (500, 520))
    for k, (x, y, r) in enumerate(((708, 440, 30), (752, 436, 34), (800, 432, 38), (850, 430, 42), (905, 438, 52))):
        z(f'<ellipse cx="{x}" cy="{y}" rx="{F(r * 0.9)}" ry="{r}" fill="{z.rad((x - r * 0.3, y - r * 0.4), r * 1.4, [(0, piel["l"]), (0.6, piel["b"]), (1, piel["s"])])}" stroke="{piel["s"]}" stroke-width="3"/>')
    z(f'<ellipse cx="925" cy="412" rx="20" ry="14" fill="#f6e0d0" stroke="{piel["s"]}" stroke-width="2"/>',
      f'<path d="M200 70 C210 200 240 300 330 360" stroke="{piel["l"]}" stroke-width="18" fill="none" opacity="0.6" stroke-linecap="round"/>',
      f'<path d="M150 470 C200 495 260 500 320 498" stroke="{piel["s"]}" stroke-width="8" fill="none" opacity="0.5"/>',
      f'<ellipse cx="330" cy="420" rx="40" ry="22" fill="{piel["s"]}" opacity="0.35"/>')
    z.guardar()
    return _a(n)


def alfiler(n="alfiler"):
    """Alfiler con cabeza roja."""
    w, h = 120, 520
    z = Lz(n, w, h, **SALA)
    z('<path d="M56 110 L64 110 L61 500 L59 500 Z" fill="#c8d0d8" stroke="#6a7480" stroke-width="2"/>',
      f'<circle cx="60" cy="70" r="52" fill="{z.rad((44, 52), 70, [(0, "#ff8a7a"), (0.6, "#d62f22"), (1, "#6a0a08")])}"/>',
      '<ellipse cx="44" cy="52" rx="16" ry="10" fill="#ffffff" opacity="0.7"/>')
    z.guardar(textura=False)
    return _a(n)


def cable(n="cable_cobre"):
    """Cable eléctrico cortado: funda amarilla y alma de hilos de cobre."""
    w, h = 1000, 260
    z = Lz(n, w, h, **SALA)
    tubo(z, (40, 130), (760, 130), 70, 70, mat("#f2c230", "#ffe07a", "#a67a10"))
    z('<ellipse cx="760" cy="130" rx="30" ry="70" fill="#7a5a10"/>')
    rr = random.Random(4)
    for k in range(14):
        y = 80 + k * 7.5
        z(f'<path d="M760 {y:.0f} C820 {y + rr.uniform(-8, 8):.0f} 880 {y + rr.uniform(-12, 12):.0f} {930 + rr.uniform(-20, 20):.0f} {y + rr.uniform(-20, 20):.0f}" stroke="#d8823a" stroke-width="7" fill="none" stroke-linecap="round"/>')
    z('<path d="M770 90 C840 95 880 98 920 100" stroke="#ffd8a0" stroke-width="4" fill="none" opacity="0.8"/>')
    z.guardar()
    return _a(n)


def bg_salon(L, sem=1905):
    """Salón por la tarde: pared cálida, ventana con atardecer, lámpara de pie encendida, suelo de madera y alfombra."""
    w, h = L.w, L.h
    ys = 1440
    L.add(L.rect(L.lg((0, "#c89a70"), (1, "#e8c49a")), h=ys))
    L.add(f'<rect x="0" y="{ys - 90}" width="{w}" height="90" fill="#a8784e"/><rect x="0" y="{ys - 96}" width="{w}" height="8" fill="#f0d8b8"/>')
    L.add(f'<rect x="560" y="360" width="400" height="560" fill="{L.lg((0, "#5a6ab0"), (0.6, "#ff9a6a"), (1, "#ffd08a"))}"/>',
          '<path d="M560 800 L650 740 L760 780 L860 720 L960 770 L960 920 L560 920 Z" fill="#3a3050" opacity="0.8"/>',
          '<rect x="560" y="360" width="400" height="560" fill="none" stroke="#f4e6d0" stroke-width="20"/><rect x="752" y="360" width="16" height="560" fill="#f4e6d0"/>',
          '<rect x="520" y="330" width="60" height="640" fill="#7a3a3a"/><rect x="940" y="330" width="60" height="640" fill="#7a3a3a"/>')
    L.add(L.luz(150, 600, 420, 520, "#ffd08a", 0.75))
    L.add(f'<rect x="146" y="560" width="10" height="{ys - 560}" fill="#3a2a1a"/><path d="M80 470 L220 470 L190 570 L110 570 Z" fill="#fff0c8"/>',
          f'<ellipse cx="150" cy="{ys}" rx="60" ry="12" fill="#3a2a1a"/>')
    L.add(L.rect(L.lg((0, "#8a5a32"), (1, "#4a2e16")), y=ys, h=h - ys))
    for k in range(-4, 12):
        L.add(f'<path d="M{k * 110} {ys} L{k * 150 - 200} {h}" stroke="#3a2410" stroke-width="3" opacity="0.45"/>')
    L.add(f'<ellipse cx="560" cy="{ys + 200}" rx="520" ry="110" fill="#7a2e3a" opacity="0.85"/><ellipse cx="560" cy="{ys + 200}" rx="470" ry="88" fill="none" stroke="#e8c070" stroke-width="6" opacity="0.6"/>')
    L.add(L.oscuridad(540, 900, w * 0.95, h * 0.75, color="#2a1408", op=0.5, medio=0.12))
    return {}


# =========================================================================== GENERAR
def generar(dirsvg):
    T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # 01
    bacilo(fot="a"); bacilo(fot="b"); coco(); espiral(); vibrio(fot="a"); vibrio(fot="b")
    globulo_rojo(); celula(); cuerpo_rx(); colon(); colon("colon_brillo", True)
    microscopio(); inodoro(); balanza(); bascula_cocina(); masa_bacterias(); hoja_calculo()
    # 02
    sentado("sentado_cruzado", True); sentado("sentado_recto", False); sentado("sentado_sin_pierna", True, sin_pierna=True)
    sentado("sentado_molesto", True, ex="entrecierra", ang=8)
    pierna_cruza()
    pierna_rx(); pierna_linea("pierna_nervio", NERVIO_PTS, "#ffd23f", 22); pierna_linea("pierna_nervio_on", NERVIO_PTS, "#fff27a", 26, "#ffe24a")
    pierna_linea("pierna_vaso", VASO_PTS, "#d8262e", 20)
    seccion_nervio(); alfiler(); cable()
    fondos = ((bg_colon, "bg_colon"), (bg_sangre, "bg_sangre"), (bg_lab, "bg_lab"), (bg_bano, "bg_bano"), (bg_salon, "bg_salon"))
    for i, (f, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9900 + i * 13)
        f(L)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
