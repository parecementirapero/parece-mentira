"""Ilustraciones del vídeo 01 («Tu gato no nota el dulce») del lote 2026-11-24-tarde, redibujadas con el ESTILO DEL VÍDEO LARGO
(luz principal, degradados de volumen, luz de borde, sombra de contacto, grano y fondos por capas), para resubirlo a TikTok.
Mismos nombres y lienzos que `ilus_1124t.py` para las piezas que usa `gen_01.py`; no toca las que usan los vídeos 02 y 03
(`bg_estudio`, `banda_sub`…). Fondos y personas nuevos: `bg_celula`, `bg_papilas`, `cient_a`, `cient_b`.
Uso: python3 ilus_1124t_v01.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_escenarios import suave, linea_ruido  # noqa: E402
import ilus_personajes as IP  # noqa: E402
from ilus_personajes import Lz, mat, F, sombra_suelo, tubo, forma, mix, _pj, PIEL2, PIEL4  # noqa: E402

COCINA = dict(luz=(-0.6, -0.8), rim="#ffe2b0")
LAB = dict(luz=(-0.6, -0.8), rim="#dff6ff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _carga(nombre, lote):
    spec = importlib.util.spec_from_file_location(nombre + "_v01c", os.path.join(RAIZ, "lotes", lote, "generadores", nombre + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _z(n, w, h, luz=COCINA):
    return Lz(n, w, h, luz=luz["luz"], rim=luz["rim"])


def _guardar(z, textura=True):
    """Lz.guardar con un rectángulo invisible del tamaño del lienzo (la región del filtro de grano cubre todo)."""
    z.b.insert(0, f'<rect width="{z.w}" height="{z.h}" fill="#000000" opacity="0"/>')
    z.guardar(textura)
    return _a(z.n)


def borde_luz(z, d, color, p_osc, p_luz, w=14, op=0.85):
    """Luz de borde (rim) dentro de la forma `d`, visible solo hacia `p_luz`."""
    cl = z.clip(d)
    g = z.lin(p_osc, p_luz, [(0, color, 0), (0.6, color, 0), (1, color, op)])
    z(f'<g clip-path="{cl}"><path d="{d}" fill="none" stroke="{g}" stroke-width="{w}"/></g>')


def sombra_propia(z, d, p_luz, p_osc, color="#1a0e08", op=0.5):
    """Oscurece la forma hacia `p_osc` (sombra propia suave, sin contorno)."""
    cl = z.clip(d)
    g = z.lin(p_luz, p_osc, [(0, color, 0), (0.55, color, 0), (1, color, op)])
    z(f'<g clip-path="{cl}"><path d="{d}" fill="{g}"/></g>')


def brillo_esp(z, cx, cy, rx, ry, op=0.7, rot=0, color="#ffffff"):
    g = z.rad((cx, cy), max(rx, ry), [(0, color, op), (0.5, color, op * 0.4), (1, color, 0)])
    z(f'<ellipse cx="{F(cx)}" cy="{F(cy)}" rx="{F(rx)}" ry="{F(ry)}" fill="{g}" transform="rotate({F(rot)} {F(cx)} {F(cy)})"/>')


def elipse_peluda(cx, cy, rx, ry, n, amp, r, zonas=None):
    """Contorno de elipse con mechones (amp = fracción del radio) en las zonas de ángulo indicadas (grados)."""
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        g = math.degrees(a) % 360
        k = 1.0
        if zonas is None or any(a0 <= g <= a1 for a0, a1 in zonas):
            k = 1.0 + (amp if i % 2 == 0 else -amp * 0.15) * r.uniform(0.6, 1.2)
        pts.append((cx + math.cos(a) * rx * k, cy + math.sin(a) * ry * k))
    return suave(pts, True, 0.35)


def cinta(pts_fn, r0, r1, n=40):
    """Forma alargada que adelgaza de r0 a r1 a lo largo de la curva pts_fn(t) → (x, y)."""
    L, R = [], []
    for i in range(n + 1):
        t = i / n
        x, y = pts_fn(t)
        x2, y2 = pts_fn(min(1, t + 0.01))
        x1, y1 = pts_fn(max(0, t - 0.01))
        dx, dy = x2 - x1, y2 - y1
        m = math.hypot(dx, dy) or 1
        nx, ny = -dy / m, dx / m
        rr = r0 + (r1 - r0) * t
        L.append((x + nx * rr, y + ny * rr))
        R.append((x - nx * rr, y - ny * rr))
    return "M" + " L".join(f"{F(a)} {F(b)}" for a, b in L + R[::-1]) + " Z"


def bez(p0, p1, p2, p3):
    def f(t):
        u = 1 - t
        return (u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
                u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1])
    return f


# =========================================================================== GATOS (600×700, sentados de frente)
GATOS = {
    "gato": dict(pelo=mat("#e8873a", "#ffbe78", "#8a3e12"), vientre=mat("#f8e6cc", "#fffaf0", "#c8a880"), marca="#9a4210",
                 iris=("#f4f0a0", "#9ccf4a", "#3c6a1a"), patron="rayas", oreja="punta"),
    "gato_gris": dict(pelo=mat("#8e97a8", "#c8d0dc", "#3e4658"), vientre=mat("#eceef2", "#ffffff", "#a8aebc"), marca="#3e4658",
                      iris=("#fff4b0", "#f0c030", "#8a5a08"), patron="rayas", oreja="punta"),
    "tigre": dict(pelo=mat("#ef7e1e", "#ffb260", "#8a3608"), vientre=mat("#f8f2e6", "#ffffff", "#c8baa0"), marca="#1a120e",
                  iris=("#fff0a0", "#f0b428", "#8a4a08"), patron="tigre", oreja="redonda"),
    "guepardo": dict(pelo=mat("#e2ae5a", "#ffd890", "#8a5a1e"), vientre=mat("#f8ecd4", "#fffaf0", "#c8b088"), marca="#2a1a0e",
                     iris=("#fff0b0", "#e0a028", "#7a4a08"), patron="manchas", oreja="redonda"),
}


def _ojo_gato(z, cx, cy, rx, ry, iris, piel, lado, entorna=0.0):
    """Ojo de gato: iris con degradado y fibras, pupila vertical, párpado con sombra, dos brillos."""
    d = (f"M{F(cx - rx)} {F(cy + ry * 0.05)} C{F(cx - rx * 0.9)} {F(cy - ry * 0.95)} {F(cx + rx * 0.7)} {F(cy - ry * 1.12)} "
         f"{F(cx + rx)} {F(cy - ry * 0.2 * lado)} C{F(cx + rx * 0.95)} {F(cy + ry * 0.95)} {F(cx - rx * 0.6)} {F(cy + ry * 1.05)} "
         f"{F(cx - rx)} {F(cy + ry * 0.05)} Z")
    # cuenca: halo oscuro alrededor
    z(f'<path d="{d}" fill="none" stroke="{piel["s"]}" stroke-width="14" opacity="0.45" stroke-linejoin="round"/>')
    cl = z.clip(d)
    g = z.rad((cx - rx * 0.1, cy + ry * 0.35), rx * 1.25, [(0, iris[0]), (0.45, iris[1]), (0.85, iris[2]), (1, "#1a1206")])
    z(f'<g clip-path="{cl}"><rect x="{F(cx - rx * 1.3)}" y="{F(cy - ry * 1.3)}" width="{F(rx * 2.6)}" height="{F(ry * 2.6)}" fill="{g}"/>')
    r = random.Random(int(cx * 7 + cy))
    for k in range(34):   # fibras del iris
        a = 2 * math.pi * k / 34 + r.uniform(-0.05, 0.05)
        r0, r1 = rx * 0.32, rx * r.uniform(0.75, 0.95)
        z(f'<path d="M{F(cx + math.cos(a) * r0)} {F(cy + math.sin(a) * r0 * 1.1)} L{F(cx + math.cos(a) * r1)} {F(cy + math.sin(a) * r1 * 1.1)}" '
          f'stroke="{iris[2] if k % 2 else iris[0]}" stroke-width="1.6" opacity="0.35"/>')
    pw = rx * 0.26
    gp = z.lin((cx - pw, cy), (cx + pw, cy), [(0, "#2a1c10"), (0.4, "#07050a"), (1, "#000000")])
    z(f'<ellipse cx="{F(cx)}" cy="{F(cy)}" rx="{F(pw)}" ry="{F(ry * 0.82)}" fill="{gp}"/>')
    # sombra del párpado superior
    gl = z.lin((cx, cy - ry * 1.1), (cx, cy - ry * 0.1), [(0, "#000000", 0.75), (0.5, "#000000", 0.3), (1, "#000000", 0)])
    z(f'<rect x="{F(cx - rx * 1.3)}" y="{F(cy - ry * 1.3)}" width="{F(rx * 2.6)}" height="{F(ry * 1.3)}" fill="{gl}"/>')
    if entorna:
        z(f'<rect x="{F(cx - rx * 1.3)}" y="{F(cy - ry * 1.3)}" width="{F(rx * 2.6)}" height="{F(ry * (0.3 + entorna * 1.2))}" fill="{piel["b"]}"/>')
    z('</g>')
    # brillos
    z(f'<ellipse cx="{F(cx - rx * 0.32)}" cy="{F(cy - ry * 0.38)}" rx="{F(rx * 0.22)}" ry="{F(ry * 0.17)}" fill="#ffffff" opacity="0.95" '
      f'transform="rotate(-25 {F(cx - rx * 0.32)} {F(cy - ry * 0.38)})"/>',
      f'<circle cx="{F(cx + rx * 0.35)}" cy="{F(cy + ry * 0.42)}" r="{F(rx * 0.07)}" fill="#ffffff" opacity="0.75"/>')
    # línea del párpado: arriba más oscura y gruesa
    z(f'<path d="M{F(cx - rx)} {F(cy + ry * 0.05)} C{F(cx - rx * 0.9)} {F(cy - ry * 0.95)} {F(cx + rx * 0.7)} {F(cy - ry * 1.12)} {F(cx + rx)} {F(cy - ry * 0.2 * lado)}" '
      f'fill="none" stroke="#1e120a" stroke-width="5" stroke-linecap="round" opacity="0.9"/>',
      f'<path d="M{F(cx + rx)} {F(cy - ry * 0.2 * lado)} C{F(cx + rx * 0.95)} {F(cy + ry * 0.95)} {F(cx - rx * 0.6)} {F(cy + ry * 1.05)} {F(cx - rx)} {F(cy + ry * 0.05)}" '
      f'fill="none" stroke="#1e120a" stroke-width="2.5" opacity="0.6"/>')


def gato(nombre="gato", tipo="gato", lengua=False):
    p = GATOS[tipo]
    pelo, vien, marca = p["pelo"], p["vientre"], p["marca"]
    z = _z(nombre, 600, 700)
    r = random.Random(hash(nombre) % 1000 + 11)
    sombra_suelo(z, 300, 676, 240, 26, op=0.5)
    # ---- cola (detrás, sube por la derecha)
    fc = bez((410, 660), (540, 690), (585, 560), (535, 445))
    dcola = cinta(fc, 30, 18)
    forma(z, dcola, pelo, (470, 520), (600, 640))
    if p["patron"] in ("rayas", "tigre"):
        cl = z.clip(dcola)
        z(f'<g clip-path="{cl}">')
        for k in range(5):
            x, y = fc(0.25 + k * 0.16)
            z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="40" ry="{9 if p["patron"] == "rayas" else 11}" fill="{marca}" opacity="0.75" '
              f'transform="rotate({F(-40 + k * 18)} {F(x)} {F(y)})"/>')
        z('</g>')
    if p["patron"] == "manchas":
        for k in range(7):
            x, y = fc(0.2 + k * 0.11)
            z(f'<circle cx="{F(x + r.uniform(-6, 6))}" cy="{F(y)}" r="7" fill="{marca}" opacity="0.85"/>')
    borde_luz(z, dcola, z.rim, (500, 560), (600, 600), 10, 0.7)
    # ---- cuerpo
    dcu = ("M150 668 C118 560 150 430 220 392 C255 372 345 372 380 392 C450 430 482 560 450 668 Z")
    forma(z, dcu, pelo, (190, 420), (470, 660))
    # muslos (patas traseras plegadas)
    for sx in (-1, 1):
        cx = 300 + sx * 118
        dm = elipse_peluda(cx, 598, 82, 78, 36, 0.035, r, zonas=[(150, 360)] if sx < 0 else [(180, 390)])
        forma(z, dm, pelo, (cx - 60, 540), (cx + 70, 670))
        z(f'<path d="M{F(cx - sx * 55)} {F(560)} Q{F(cx - sx * 20)} 520 {F(cx + sx * 40)} 536" stroke="{pelo["s"]}" stroke-width="4" fill="none" opacity="0.5"/>')
    # rayas / manchas del cuerpo
    clc = z.clip(dcu)
    z(f'<g clip-path="{clc}">')
    if p["patron"] in ("rayas", "tigre"):
        gr = 12 if p["patron"] == "rayas" else 17
        for sx in (-1, 1):
            for k in range(5):
                y0 = 425 + k * 50
                x0 = 300 + sx * (170 + k * 8)
                z(f'<path d="M{F(x0 + sx * 20)} {F(y0)} Q{F(x0 - sx * 25)} {F(y0 + 16)} {F(x0 - sx * 55)} {F(y0 + 6 + r.uniform(-6, 6))}" '
                  f'stroke="{marca}" stroke-width="{gr}" fill="none" stroke-linecap="round" opacity="0.72"/>')
    if p["patron"] == "manchas":
        for k in range(60):
            x, y = r.uniform(140, 460), r.uniform(400, 670)
            if 230 < x < 370:
                continue
            z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(6, 10))}" ry="{F(r.uniform(5, 8))}" fill="{marca}" opacity="0.85"/>')
    # pelaje: trazos cortos
    for k in range(160):
        x, y = r.uniform(140, 460), r.uniform(395, 670)
        a = math.atan2(y - 300, x - 300) + r.uniform(-0.3, 0.3)
        c = pelo["l"] if (x < 300 and r.random() < 0.6) else pelo["s"]
        z(f'<path d="M{F(x)} {F(y)} l{F(math.cos(a) * 9)} {F(math.sin(a) * 12)}" stroke="{c}" stroke-width="1.6" opacity="0.35" stroke-linecap="round"/>')
    z('</g>')
    sombra_propia(z, dcu, (200, 420), (470, 680), op=0.35)
    borde_luz(z, dcu, z.rim, (300, 520), (470, 560), 14, 0.8)
    # pechera clara con borde de mechones
    pts = []
    for i in range(23):
        t = i / 22
        y = 390 + t * 270
        wv = 60 + 30 * math.sin(t * math.pi * 0.9)
        pts.append((300 - wv - (8 if i % 2 else 0), y))
    dpe = "M" + " L".join(f"{F(a)} {F(b)}" for a, b in pts) + " " + " L".join(f"{F(600 - a)} {F(b)}" for a, b in pts[::-1]) + " Z"
    dpe = suave(pts + [(600 - a, b) for a, b in pts[::-1]], True, 0.3)
    forma(z, dpe, vien, (250, 420), (360, 660), borde=False, rim=False)
    clp = z.clip(dpe)
    z(f'<g clip-path="{clp}">')
    for k in range(70):
        x, y = r.uniform(220, 380), r.uniform(400, 660)
        z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(-4, 4))} 11" stroke="{vien["s"]}" stroke-width="1.5" opacity="0.4" stroke-linecap="round"/>')
    z('</g>')
    # patas delanteras
    for sx in (-1, 1):
        A, B = (300 + sx * 48, 470), (300 + sx * 52, 650)
        tubo(z, A, B, 36, 31, pelo, bul=0.05, tb=0.4)
        g0 = z.lin((A[0] - 30, 0), (A[0] + 30, 0), [(0, vien["l"], 0.0), (0.5, vien["b"], 0.55), (1, vien["s"], 0.0)])
        z(f'<rect x="{F(A[0] - 36)}" y="{F(A[1] - 10)}" width="72" height="60" fill="{g0}" opacity="0.6"/>')
        if p["patron"] in ("rayas", "tigre"):
            for k in range(3):
                yy = 520 + k * 38
                z(f'<path d="M{F(A[0] - 30)} {F(yy)} q30 10 60 0" stroke="{marca}" stroke-width="{7 if tipo != "tigre" else 11}" fill="none" opacity="0.55" stroke-linecap="round"/>')
        # zarpa
        g = z.rad((B[0] - 10, B[1] - 12), 50, [(0, vien["l"]), (0.6, vien["b"]), (1, vien["s"])])
        z(f'<ellipse cx="{F(B[0])}" cy="{F(B[1] + 6)}" rx="44" ry="27" fill="{g}"/>')
        for dx in (-17, 0, 17):
            z(f'<path d="M{F(B[0] + dx)} {F(B[1] + 14)} l0 18" stroke="{vien["s"]}" stroke-width="3" stroke-linecap="round" opacity="0.8"/>')
    # ---- orejas
    for sx in (-1, 1):
        if p["oreja"] == "punta":
            base1, tip, base2 = (300 + sx * 185, 205), (300 + sx * 165, 38), (300 + sx * 55, 118)
            d = (f"M{F(base1[0])} {F(base1[1])} Q{F(tip[0] + sx * 10)} {F(tip[1] + 40)} {F(tip[0])} {F(tip[1])} "
                 f"Q{F(tip[0] - sx * 40)} {F(tip[1] + 20)} {F(base2[0])} {F(base2[1])} Z")
            di = (f"M{F(base1[0] - sx * 25)} {F(base1[1] - 20)} Q{F(tip[0] - sx * 2)} {F(tip[1] + 60)} {F(tip[0] - sx * 6)} {F(tip[1] + 30)} "
                  f"Q{F(tip[0] - sx * 40)} {F(tip[1] + 50)} {F(base2[0] + sx * 15)} {F(base2[1] + 18)} Z")
        else:
            c = (300 + sx * 150, 110)
            d = f"M{F(c[0] - 70)} {F(c[1] + 60)} C{F(c[0] - 80)} {F(c[1] - 70)} {F(c[0] + 80)} {F(c[1] - 70)} {F(c[0] + 70)} {F(c[1] + 60)} Z"
            di = f"M{F(c[0] - 45)} {F(c[1] + 55)} C{F(c[0] - 50)} {F(c[1] - 35)} {F(c[0] + 50)} {F(c[1] - 35)} {F(c[0] + 45)} {F(c[1] + 55)} Z"
        forma(z, d, pelo, (300 + sx * 120, 40), (300 + sx * 200, 200))
        gi = z.lin((300 + sx * 140, 60), (300 + sx * 120, 200), [(0, "#f4a2a8"), (0.6, "#d8747e"), (1, "#7a3a40")])
        z(f'<path d="{di}" fill="{gi}"/>')
        if p["oreja"] == "redonda":
            z(f'<path d="{di}" fill="{vien["b"]}" opacity="0.55"/>')
        for k in range(6):   # mechones del interior
            x0 = (300 + sx * 120) + sx * k * 6
            z(f'<path d="M{F(x0)} {F(190 - k * 4)} q{F(sx * 8)} -40 {F(sx * 22)} -62" stroke="#fff8ee" stroke-width="2" fill="none" opacity="0.6"/>')
        if sx > 0:
            borde_luz(z, d, z.rim, (380, 150), (500, 120), 10, 0.8)
    # ---- cabeza con carrillos peludos
    dca = elipse_peluda(300, 255, 196, 162, 64, 0.06, r, zonas=[(10, 70), (110, 170)])
    forma(z, dca, pelo, (180, 120), (450, 400))
    clh = z.clip(dca)
    z(f'<g clip-path="{clh}">')
    if p["patron"] in ("rayas", "tigre"):
        g2 = 11 if p["patron"] == "rayas" else 15
        z(f'<path d="M300 92 L300 160 M258 98 Q262 130 270 156 M342 98 Q338 130 330 156" stroke="{marca}" stroke-width="{g2}" stroke-linecap="round" opacity="0.8" fill="none"/>')
        for sx in (-1, 1):
            for k in range(3):
                y0 = 215 + k * 38
                z(f'<path d="M{F(300 + sx * 205)} {F(y0)} Q{F(300 + sx * 170)} {F(y0 + 8)} {F(300 + sx * 140)} {F(y0 + 2)}" stroke="{marca}" stroke-width="{g2 - 2}" fill="none" stroke-linecap="round" opacity="0.75"/>')
    if p["patron"] == "manchas":
        for k in range(40):
            x, y = r.uniform(110, 490), r.uniform(100, 230)
            if abs(x - 300) < 40 and y > 180:
                continue
            z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(4, 8))}" fill="{marca}" opacity="0.85"/>')
    for k in range(140):
        x, y = r.uniform(110, 490), r.uniform(95, 410)
        a = math.atan2(y - 255, x - 300) + r.uniform(-0.3, 0.3)
        c = pelo["l"] if x < 300 else pelo["s"]
        z(f'<path d="M{F(x)} {F(y)} l{F(math.cos(a) * 8)} {F(math.sin(a) * 8)}" stroke="{c}" stroke-width="1.5" opacity="0.35" stroke-linecap="round"/>')
    z('</g>')
    sombra_propia(z, dca, (200, 140), (460, 420), op=0.3)
    borde_luz(z, dca, z.rim, (300, 250), (480, 330), 14, 0.85)
    # hocico y mejillas claras
    blanco = vien
    if tipo in ("tigre",):
        z(f'<g clip-path="{clh}">')
        for sx in (-1, 1):
            gch = z.rad((300 + sx * 90, 320), 110, [(0, blanco["l"]), (0.75, blanco["b"]), (1, blanco["b"], 0)])
            z(f'<ellipse cx="{300 + sx * 100}" cy="325" rx="100" ry="70" fill="{gch}"/>',
              f'<ellipse cx="{300 + sx * 72}" cy="170" rx="30" ry="15" fill="{blanco["b"]}" opacity="0.85"/>')
        z('</g>')
    gm = z.rad((285, 315), 130, [(0, blanco["l"]), (0.6, blanco["b"]), (1, blanco["b"], 0)])
    z(f'<ellipse cx="300" cy="330" rx="125" ry="78" fill="{gm}"/>')
    for sx in (-1, 1):
        g = z.rad((300 + sx * 36 - 8, 318), 50, [(0, blanco["l"]), (0.7, blanco["b"]), (1, blanco["s"])])
        z(f'<ellipse cx="{300 + sx * 37}" cy="330" rx="44" ry="34" fill="{g}"/>')
        for k in range(3):
            for j in range(3):
                z(f'<circle cx="{F(300 + sx * (24 + j * 14))}" cy="{F(320 + k * 11 + j * 2)}" r="2.2" fill="{blanco["s"]}" opacity="0.8"/>')
    z(f'<ellipse cx="300" cy="372" rx="34" ry="18" fill="{blanco["b"]}"/>')
    if tipo == "guepardo":   # líneas de lágrima
        for sx in (-1, 1):
            z(f'<path d="M{F(300 + sx * 70)} 262 C{F(300 + sx * 66)} 300 {F(300 + sx * 52)} 330 {F(300 + sx * 44)} 360" stroke="{marca}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    # ojos
    for sx in (-1, 1):
        _ojo_gato(z, 300 + sx * 78, 238, 48, 44, p["iris"], pelo, sx, entorna=0.15 if lengua else 0.0)
    # nariz y boca
    gn = z.lin((288, 296), (312, 322), [(0, "#ffb2ba"), (0.6, "#e0707e"), (1, "#8a3a44")])
    z(f'<path d="M278 300 Q300 290 322 300 Q318 312 304 322 Q300 326 296 322 Q282 312 278 300 Z" fill="{gn}"/>',
      '<ellipse cx="292" cy="300" rx="7" ry="3.5" fill="#ffffff" opacity="0.7"/>',
      '<path d="M300 324 L300 344 M300 344 Q290 358 272 352 M300 344 Q310 358 328 352" stroke="#2a1810" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    if lengua:
        dl = "M283 350 C281 392 290 420 300 422 C310 420 319 392 317 350 Q300 360 283 350 Z"
        gl = z.lin((288, 350), (316, 420), [(0, "#ff9aac"), (0.6, "#ec5e7a"), (1, "#a8304a")])
        z(f'<path d="{dl}" fill="{gl}"/>', '<path d="M300 362 L300 408" stroke="#b83a56" stroke-width="2.5" opacity="0.7"/>',
          '<ellipse cx="292" cy="384" rx="4" ry="10" fill="#ffffff" opacity="0.55"/>')
    # bigotes
    for sx in (-1, 1):
        for k in range(4):
            y0 = 328 + k * 9
            z(f'<path d="M{F(300 + sx * 70)} {F(y0)} Q{F(300 + sx * 150)} {F(y0 - 12 + k * 6)} {F(300 + sx * (225 - k * 8))} {F(y0 - 4 + k * 12)}" '
              f'stroke="#ffffff" stroke-width="2" fill="none" opacity="0.8" stroke-linecap="round"/>')
        z(f'<path d="M{F(300 + sx * 60)} 196 q{F(sx * 30)} -40 {F(sx * 70)} -50" stroke="#ffffff" stroke-width="1.6" fill="none" opacity="0.55"/>')
    return _guardar(z)


# =========================================================================== COMIDA
def pastel(nombre="pastel"):
    """Porción de tarta de nata y fresa, vista de 3/4 (520×440). Apoyo: 0,93 de la altura."""
    z = _z(nombre, 520, 440)
    r = random.Random(7)
    sombra_suelo(z, 262, 410, 235, 22, op=0.5)
    frente = "M40 214 L478 124 L478 380 L40 404 Z"
    lado = "M478 124 L500 140 L500 384 L478 380 Z"
    # bizcocho
    g = z.lin((40, 200), (478, 404), [(0, "#ffe2a4"), (0.5, "#f0bd70"), (1, "#b07a36")])
    z(f'<path d="{frente}" fill="{g}"/>', f'<path d="{lado}" fill="#9a6a2e"/>')
    cl = z.clip(frente)
    z(f'<g clip-path="{cl}">')
    for k in range(260):   # miga
        x, y = r.uniform(40, 478), r.uniform(120, 404)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(1.5, 4))}" ry="{F(r.uniform(1, 2.5))}" fill="#a8702c" opacity="{F(r.uniform(0.2, 0.5))}"/>')
    # capas de nata y mermelada
    for y0, y1, c0, c1 in ((288, 318, "#fff6ee", "#f0d8c8"), (318, 334, "#e83a5a", "#9a1830")):
        z(f'<path d="M40 {y0 + 4} L478 {y0 - 46} L478 {y1 - 46} L40 {y1 + 4} Z" fill="{c0}"/>',
          f'<path d="M40 {y1 - 2} L478 {y1 - 52} L478 {y1 - 46} L40 {y1 + 4} Z" fill="{c1}" opacity="0.7"/>')
    for k in range(9):   # trozos de fresa en la crema
        x = 70 + k * 46 + r.uniform(-8, 8)
        y = 300 - (x - 40) * 0.114 + r.uniform(-2, 6)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="13" ry="8" fill="#e8405e"/><ellipse cx="{F(x - 3)}" cy="{F(y - 3)}" rx="5" ry="2.5" fill="#ffc0c8" opacity="0.7"/>')
    gs = z.lin((40, 0), (478, 0), [(0, "#ffffff", 0.25), (0.4, "#ffffff", 0), (1, "#000000", 0.3)])
    z(f'<rect x="0" y="0" width="520" height="440" fill="{gs}"/>', '</g>')
    borde_luz(z, frente, "#fff1d0", (300, 300), (478, 380), 10, 0.6)
    # cobertura de nata arriba, con gotas
    top = "M40 214 L478 124 Q502 108 486 92 L70 172 Q24 190 40 214 Z"
    gt = z.lin((60, 120), (480, 230), [(0, "#ffffff"), (0.6, "#fbeef0"), (1, "#d8c0c4")])
    z(f'<path d="{top}" fill="{gt}"/>')
    for k, x in enumerate((80, 150, 230, 300, 380, 440)):
        y = 214 - (x - 40) * 0.205
        L = 18 + (k % 3) * 12
        z(f'<path d="M{x - 12} {F(y - 2)} Q{x - 12} {F(y + L)} {x} {F(y + L + 4)} Q{x + 12} {F(y + L)} {x + 12} {F(y - 4)} Z" fill="#fbf2f2"/>',
          f'<ellipse cx="{x - 4}" cy="{F(y + L - 4)}" rx="3" ry="5" fill="#ffffff" opacity="0.9"/>')
    z('<path d="M70 176 L470 96" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.8"/>')
    # copete de nata y cereza
    for k, (cx, cy, rr) in enumerate(((392, 112, 40), (420, 100, 32), (370, 122, 30))):
        g = z.rad((cx - 12, cy - 14), rr * 1.3, [(0, "#ffffff"), (0.7, "#f6eaea"), (1, "#c8b0b4")])
        z(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="{g}"/>')
    gc = z.rad((402, 58), 50, [(0, "#ff8a90"), (0.4, "#e01e36"), (1, "#6a0412")])
    z('<path d="M412 44 Q420 10 452 4" stroke="#4a7a2a" stroke-width="7" fill="none" stroke-linecap="round"/>',
      f'<circle cx="412" cy="72" r="36" fill="{gc}"/>', '<ellipse cx="398" cy="58" rx="11" ry="7" fill="#ffffff" opacity="0.85" transform="rotate(-30 398 58)"/>')
    borde_luz(z, "M376 72 A36 36 0 1 0 448 72 A36 36 0 1 0 376 72 Z", z.rim, (400, 60), (446, 90), 8, 0.8)
    return _guardar(z)


def caramelo(nombre="caramelo"):
    """Caramelo envuelto en celofán, en horizontal (520×260)."""
    z = _z(nombre, 520, 260)
    for sx in (-1, 1):
        x0 = 260 + sx * 112
        d = f"M{x0} 130 L{260 + sx * 240} 34 Q{260 + sx * 220} 130 {260 + sx * 240} 226 Z"
        g = z.lin((x0, 40), (x0 + sx * 120, 220), [(0, "#ffb0d8"), (0.5, "#ff5aa8"), (1, "#a01e64")])
        z(f'<path d="{d}" fill="{g}"/>')
        for k in range(6):
            yy = 50 + k * 32
            z(f'<path d="M{x0 + sx * 8} 130 L{260 + sx * 232} {yy}" stroke="#ffffff" stroke-width="2" opacity="{0.25 + 0.1 * (k % 2)}"/>')
        z(f'<path d="M{x0 - sx * 4} 112 Q{x0 + sx * 14} 130 {x0 - sx * 4} 148" stroke="#c0306e" stroke-width="12" fill="none" stroke-linecap="round"/>')
    db = "M140 130 C140 60 380 60 380 130 C380 200 140 200 140 130 Z"
    g = z.rad((220, 95), 160, [(0, "#ffd0e6"), (0.45, "#ff78b8"), (1, "#a0185a")])
    z(f'<path d="{db}" fill="{g}"/>')
    cl = z.clip(db)
    z(f'<g clip-path="{cl}">')
    for k in range(5):
        x = 150 + k * 55
        z(f'<path d="M{x} 60 C{x + 50} 100 {x - 10} 160 {x + 40} 205" stroke="#fff6fb" stroke-width="16" fill="none" opacity="0.75"/>')
    z('</g>')
    brillo_esp(z, 210, 92, 55, 16, 0.9, -12)
    z('<path d="M175 160 Q260 190 350 150" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.35" stroke-linecap="round"/>')
    borde_luz(z, db, z.rim, (260, 100), (370, 170), 12, 0.8)
    return _guardar(z)


def helado(nombre="helado"):
    """Cucurucho con dos bolas (fresa y vainilla) y chocolate arriba (360×620). Punta abajo."""
    z = _z(nombre, 360, 620)
    dco = "M74 272 L180 606 L286 272 Z"
    g = z.lin((80, 280), (290, 420), [(0, "#f6cc86"), (0.5, "#dc9a4a"), (1, "#8a5420")])
    z(f'<path d="{dco}" fill="{g}"/>')
    cl = z.clip(dco)
    z(f'<g clip-path="{cl}">')
    for k in range(-8, 9):
        z(f'<path d="M{80 + k * 34} 260 l220 360" stroke="#8a5422" stroke-width="5" opacity="0.6"/>',
          f'<path d="M{280 + k * 34} 260 l-220 360" stroke="#8a5422" stroke-width="5" opacity="0.6"/>',
          f'<path d="M{83 + k * 34} 260 l220 360" stroke="#ffe2a8" stroke-width="2" opacity="0.45"/>')
    gs = z.lin((74, 0), (286, 0), [(0, "#000000", 0), (0.6, "#000000", 0.1), (1, "#000000", 0.45)])
    z(f'<rect width="360" height="620" fill="{gs}"/>', '</g>')
    borde_luz(z, dco, z.rim, (180, 400), (280, 300), 10, 0.7)

    def bola(cx, cy, R, c0, c1, c2, sem):
        rr = random.Random(sem)
        pts = []
        for i in range(28):
            a = 2 * math.pi * i / 28
            k = 1 + (0.06 * rr.uniform(-1, 1) if math.sin(a) > 0.2 else 0.02 * rr.uniform(-1, 1))
            pts.append((cx + math.cos(a) * R * k, cy + math.sin(a) * R * 0.95 * k + (10 if math.sin(a) > 0.6 and i % 2 else 0)))
        d = suave(pts, True, 0.45)
        gg = z.rad((cx - R * 0.35, cy - R * 0.4), R * 1.5, [(0, c0), (0.5, c1), (1, c2)])
        z(f'<path d="{d}" fill="{gg}"/>')
        brillo_esp(z, cx - R * 0.35, cy - R * 0.45, R * 0.35, R * 0.18, 0.75, -25)
        borde_luz(z, d, z.rim, (cx, cy), (cx + R, cy + R * 0.3), 10, 0.75)
        return d
    bola(122, 246, 82, "#ffe6ee", "#ff9abb", "#b8466a", 1)
    bola(238, 246, 82, "#fffaf0", "#f6e2b4", "#b89a60", 2)
    z('<path d="M96 306 q-2 38 12 42 q12 2 12 -32 Z" fill="#ff9abb"/><ellipse cx="104" cy="334" rx="3" ry="6" fill="#ffffff" opacity="0.8"/>',
      '<path d="M250 310 q0 26 10 28 q10 0 10 -24 Z" fill="#f6e2b4"/>')
    bola(180, 150, 90, "#b07a52", "#6a3a1c", "#2a1206", 3)
    rr = random.Random(5)
    for k in range(14):
        x, y = 180 + rr.uniform(-60, 60), 150 + rr.uniform(-60, 40)
        z(f'<rect x="{F(x)}" y="{F(y)}" width="12" height="4" rx="2" fill="{rr.choice(["#ffd23f", "#7df9ff", "#ff5aa8", "#7dff3a", "#ffffff"])}" transform="rotate({rr.randint(0, 180)} {F(x)} {F(y)})"/>')
    return _guardar(z)


def filete(nombre="filete"):
    """Filete crudo con vetas de grasa y borde de grasa, visto de 3/4 (560×380)."""
    z = _z(nombre, 560, 380)
    r = random.Random(12)
    sombra_suelo(z, 280, 350, 250, 26, op=0.5)
    top = "M60 170 C60 66 200 36 300 56 C440 76 520 140 500 216 C480 300 340 318 220 310 C100 300 60 258 60 170 Z"
    z('<path d="M60 170 C60 280 100 330 220 340 C340 348 480 330 500 246 L500 216 C480 300 340 318 220 310 C100 300 60 258 60 170 Z" fill="#7a1a1e"/>')
    g = z.rad((220, 140), 320, [(0, "#f0646a"), (0.5, "#c8303c"), (1, "#7a1420")])
    z(f'<path d="{top}" fill="{g}"/>')
    cl = z.clip(top)
    z(f'<g clip-path="{cl}">')
    for k in range(16):   # vetas de grasa
        x0, y0 = r.uniform(80, 420), r.uniform(80, 290)
        pts = [(x0, y0)]
        for j in range(5):
            x0 += r.uniform(15, 35)
            y0 += r.uniform(-14, 14)
            pts.append((x0, y0))
        z(f'<path d="{suave(pts, False)}" stroke="#ffd8d0" stroke-width="{F(r.uniform(2, 6))}" fill="none" opacity="0.7" stroke-linecap="round"/>')
    for k in range(120):
        x, y = r.uniform(60, 500), r.uniform(50, 320)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(1, 3))}" fill="#5a0a14" opacity="0.3"/>')
    z('</g>')
    # borde de grasa a la derecha
    z('<path d="M440 92 C520 140 528 220 470 290" stroke="#fff0e2" stroke-width="30" fill="none" stroke-linecap="round"/>',
      '<path d="M446 96 C516 142 520 220 468 284" stroke="#e8c8b4" stroke-width="8" fill="none" stroke-linecap="round" opacity="0.8"/>')
    brillo_esp(z, 190, 100, 70, 18, 0.6, -10)
    brillo_esp(z, 320, 230, 40, 10, 0.35, -5)
    borde_luz(z, top, z.rim, (280, 180), (480, 280), 12, 0.6)
    return _guardar(z)


def azucar(nombre="azucar"):
    """Terrón de azúcar granulado (320×320)."""
    z = _z(nombre, 320, 320)
    r = random.Random(3)
    top = "M60 108 L170 60 L280 108 L170 158 Z"
    izq = "M60 108 L170 158 L170 292 L60 242 Z"
    der = "M170 158 L280 108 L280 242 L170 292 Z"
    z('<ellipse cx="172" cy="292" rx="120" ry="14" fill="#000" opacity="0.25"/>')
    for d, c0, c1 in ((top, "#ffffff", "#f2f4f8"), (izq, "#eef1f6", "#c8d0dc"), (der, "#b8c2d2", "#8a96aa")):
        g = z.lin((60, 60), (280, 290), [(0, c0), (1, c1)])
        z(f'<path d="{d}" fill="{g}" stroke="{c1}" stroke-width="3" stroke-linejoin="round"/>')
    for d, cs in ((top, ("#ffffff", "#d8dee8")), (izq, ("#ffffff", "#a8b2c2")), (der, ("#dfe6f0", "#6a768a"))):
        cl = z.clip(d)
        z(f'<g clip-path="{cl}">')
        for k in range(150):
            x, y = r.uniform(55, 285), r.uniform(55, 295)
            s = r.uniform(3, 7)
            z(f'<rect x="{F(x)}" y="{F(y)}" width="{F(s)}" height="{F(s)}" fill="{r.choice(cs)}" opacity="0.8" transform="rotate({r.randint(0, 90)} {F(x)} {F(y)})"/>')
        z('</g>')
    for k in range(8):   # destellos de cristal
        x, y = r.uniform(80, 260), r.uniform(80, 150)
        z(f'<path d="M{F(x)} {F(y - 6)} L{F(x + 1.5)} {F(y)} L{F(x)} {F(y + 6)} L{F(x - 1.5)} {F(y)} Z M{F(x - 6)} {F(y)} L{F(x + 6)} {F(y)}" stroke="#ffffff" stroke-width="1.5" fill="#ffffff"/>')
    z('<path d="M60 108 L170 158 L280 108" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.9"/>')
    for k in range(6):   # granos sueltos
        x = r.uniform(40, 300)
        z(f'<rect x="{F(x)}" y="{F(r.uniform(286, 300))}" width="5" height="5" fill="#e8edf4" transform="rotate(30 {F(x)} 290)"/>')
    return _guardar(z)


def lengua(nombre="lengua"):
    """Lengua de gato vista desde arriba, con las papilas en gancho hacia atrás (640×820)."""
    z = _z(nombre, 640, 820)
    r = random.Random(9)
    d = "M60 60 L580 60 C620 380 560 760 320 790 C80 760 20 380 60 60 Z"
    g = z.rad((260, 420), 420, [(0, "#ffb0bc"), (0.5, "#f07890"), (1, "#a83a56")])
    z(f'<path d="{d}" fill="{g}"/>')
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">')
    z('<path d="M320 60 L320 640" stroke="#b03856" stroke-width="22" stroke-linecap="round" opacity="0.55"/>',
      '<path d="M312 60 L312 630" stroke="#ffc8d2" stroke-width="5" opacity="0.4"/>')
    for k in range(520):   # papilas en gancho
        x, y = r.uniform(70, 570), r.uniform(70, 760)
        if abs(x - 320) < 22:
            continue
        s = 5 + 6 * (y / 820)
        c = "#ffe0e6" if x < 340 else "#ffd0d8"
        z(f'<path d="M{F(x - s * 0.6)} {F(y + s * 0.4)} Q{F(x)} {F(y - s)} {F(x + s * 0.6)} {F(y + s * 0.4)}" stroke="{c}" stroke-width="{F(1.2 + s * 0.2)}" '
          f'fill="none" opacity="0.7" stroke-linecap="round"/>')
    for k in range(40):   # papilas grandes (las del gusto)
        x, y = r.uniform(110, 530), r.uniform(120, 700)
        if abs(x - 320) < 30:
            continue
        gp = z.rad((x - 3, y - 3), 10, [(0, "#ffe8ec"), (0.6, "#f490a4"), (1, "#c05470")])
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(7, 11))}" fill="{gp}"/>')
    gt = z.lin((0, 60), (0, 260), [(0, "#3a0818", 0.85), (1, "#3a0818", 0)])
    z(f'<rect width="640" height="300" fill="{gt}"/>')
    z('</g>')
    sombra_propia(z, d, (200, 300), (560, 700), "#4a0a20", 0.45)
    brillo_esp(z, 200, 380, 90, 34, 0.45, -70)
    brillo_esp(z, 240, 600, 60, 20, 0.35, -50)
    borde_luz(z, d, z.rim, (320, 400), (580, 560), 16, 0.7)
    return _guardar(z)


def cuenco(nombre="cuenco"):
    """Cuenco de cerámica con comida de gato (480×260). Sin letras."""
    z = _z(nombre, 480, 260)
    sombra_suelo(z, 240, 244, 210, 18, op=0.5)
    dext = "M30 84 L450 84 C440 196 360 238 240 238 C120 238 40 196 30 84 Z"
    g = z.lin((40, 90), (440, 230), [(0, "#7ad0d8"), (0.45, "#2a8a9a"), (1, "#0e3a48")])
    z(f'<path d="{dext}" fill="{g}"/>')
    cl = z.clip(dext)
    z(f'<g clip-path="{cl}"><path d="M40 150 Q240 200 440 150" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.35"/>'
      f'<path d="M40 168 Q240 218 440 168" stroke="#0e3a48" stroke-width="5" fill="none" opacity="0.4"/></g>')
    brillo_esp(z, 120, 130, 50, 16, 0.6, 15)
    borde_luz(z, dext, z.rim, (240, 150), (440, 170), 10, 0.7)
    gr = z.lin((30, 70), (450, 100), [(0, "#e6f6f8"), (1, "#7ab8c0")])
    z(f'<ellipse cx="240" cy="84" rx="212" ry="36" fill="{gr}"/>')
    gi = z.lin((0, 60), (0, 110), [(0, "#3a1c10"), (1, "#7a3e22")])
    z(f'<ellipse cx="240" cy="88" rx="190" ry="27" fill="{gi}"/>')
    r = random.Random(4)
    for k in range(40):   # trozos de comida
        a = r.uniform(0, 2 * math.pi)
        rr = r.uniform(0, 1) ** 0.6
        x, y = 240 + math.cos(a) * 170 * rr, 84 + math.sin(a) * 20 * rr
        gg = z.rad((x - 4, y - 4), 14, [(0, "#d8885a"), (0.6, "#9a4a26"), (1, "#5a2410")])
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(9, 15))}" ry="{F(r.uniform(6, 9))}" fill="{gg}"/>',
          f'<ellipse cx="{F(x - 3)}" cy="{F(y - 3)}" rx="3" ry="1.5" fill="#ffffff" opacity="0.6"/>')
    return _guardar(z)


# =========================================================================== CIENCIA
def pieza(nombre, base, lado="izq", rota=False):
    """Media pieza del receptor del dulce (proteína como pieza de puzle con volumen; 360×520)."""
    z = _z(nombre, 360, 520, LAB)
    r = random.Random(len(nombre) * 7 + (1 if rota else 0))
    if lado == "izq":
        d = "M60 50 Q40 50 40 70 L40 460 Q40 480 60 480 L280 480 Q300 480 300 460 L300 300 C362 306 362 194 300 200 L300 70 Q300 50 280 50 Z"
    else:
        d = "M80 50 Q60 50 60 70 L60 200 C122 194 122 306 60 300 L60 460 Q60 480 80 480 L300 480 Q320 480 320 460 L320 70 Q320 50 300 50 Z"
    m = mat(base, mix(base, "#ffffff", 0.55), mix(base, "#0a0a28", 0.6))
    if rota:   # le falta un trozo de la esquina de abajo a la izquierda
        z.defs.append(f'<clipPath id="{nombre}rt"><path d="M0 0 L360 0 L360 520 L150 520 L120 470 L140 430 L90 410 L60 440 L0 430 Z"/></clipPath>')
        z(f'<g clip-path="url(#{nombre}rt)">')
    forma(z, d, m, (60, 60), (320, 480), borde=False)
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">')
    for k in range(26):   # «átomos» del relieve de la proteína
        x, y = r.uniform(60, 300), r.uniform(70, 470)
        R = r.uniform(14, 30)
        g = z.rad((x - R * 0.4, y - R * 0.4), R * 1.4, [(0, mix(base, "#ffffff", 0.5), 0.55), (0.6, base, 0.15), (1, mix(base, "#000020", 0.5), 0.35)])
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(R)}" fill="{g}"/>')
    z(f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="16" opacity="0.18"/>', '</g>')
    sombra_propia(z, d, (80, 80), (330, 480), "#06061a", 0.45)
    borde_luz(z, d, "#e8fbff", (180, 260), (330, 470), 14, 0.9)
    brillo_esp(z, 120 if lado == "izq" else 140, 110, 60, 20, 0.7, -20)
    if rota:
        z('</g>')
        for pts in (((70, 150), (140, 210), (95, 262), (175, 330), (128, 384)), ((210, 120), (250, 168), (236, 214)), ((225, 360), (262, 404), (250, 450))):
            p = suave(list(pts), False, 0.2)
            z(f'<path d="{p}" stroke="#3a0624" stroke-width="7" fill="none" stroke-linejoin="round" stroke-linecap="round" opacity="0.9"/>',
              f'<path d="{p}" stroke="#ffffff" stroke-width="2.5" fill="none" opacity="0.5" transform="translate(-4 -3)"/>')
        for k, (x, y, s) in enumerate(((70, 470, 26), (40, 500, 16), (118, 500, 12))):   # esquirlas que caen
            g = z.lin((x - s, y - s), (x + s, y + s), [(0, m["l"]), (1, m["s"])])
            z(f'<path d="M{x - s} {y} L{x - s * 0.2} {y - s} L{x + s} {y - s * 0.3} L{x + s * 0.5} {y + s * 0.8} Z" fill="{g}" transform="rotate({k * 25} {x} {y})"/>')
    return _guardar(z)


def adn(nombre="adn", hueco=False):
    """Doble hélice con volumen y peldaños de colores (1000×360). hueco=True → le falta un trozo en el medio, con los
    extremos deshilachados en rojo."""
    z = _z(nombre, 1000, 360, LAB)
    cols = ["#ff5a6a", "#3a9aff", "#ffd23f", "#3ad06a"]
    r = random.Random(4)
    x0, x1, A, k = 40, 960, 118, 2 * math.pi / 330
    gap = (448, 552) if hueco else None

    def y(x, s):
        return 180 + s * A * math.sin((x - x0) * k)

    def zz(x, s):
        return s * math.cos((x - x0) * k)
    segs = []
    paso = 6
    for s in (1, -1):
        xa = x0
        while xa < x1:
            xb = min(x1, xa + paso)
            if not (gap and gap[0] < (xa + xb) / 2 < gap[1]):
                segs.append((zz((xa + xb) / 2, s), "seg", xa, xb, s))
            xa = xb
    for i in range(0, 34):
        x = x0 + 14 + i * 27.5
        if gap and gap[0] - 10 < x < gap[1] + 10:
            continue
        segs.append((-0.01, "pel", x, None, r.choice(range(4))))
    segs.sort(key=lambda t: t[0])
    for prof, tipo, xa, xb, s in segs:
        if tipo == "pel":
            ya, yb = y(xa, 1), y(xa, -1)
            ym = (ya + yb) / 2
            c1, c2 = cols[s], cols[(s + 2) % 4] if s in (0, 1) else cols[(s + 2) % 4]
            z(f'<path d="M{F(xa)} {F(ya)} L{F(xa)} {F(ym)}" stroke="{mix(c1, "#000000", 0.3)}" stroke-width="13" stroke-linecap="round"/>',
              f'<path d="M{F(xa)} {F(ym)} L{F(xa)} {F(yb)}" stroke="{mix(c2, "#000000", 0.3)}" stroke-width="13" stroke-linecap="round"/>',
              f'<path d="M{F(xa - 2.5)} {F(ya)} L{F(xa - 2.5)} {F(ym)}" stroke="{mix(c1, "#ffffff", 0.35)}" stroke-width="4" stroke-linecap="round"/>',
              f'<path d="M{F(xa - 2.5)} {F(ym)} L{F(xa - 2.5)} {F(yb)}" stroke="{mix(c2, "#ffffff", 0.35)}" stroke-width="4" stroke-linecap="round"/>')
            continue
        luz = (prof + 1) / 2
        base = "#6ae8ff" if s > 0 else "#ff7ae6"
        c = mix(mix(base, "#0a1030", 0.55), base, luz)
        z(f'<path d="M{F(xa)} {F(y(xa, s))} L{F(xb)} {F(y(xb, s))}" stroke="{c}" stroke-width="24" stroke-linecap="round"/>',
          f'<path d="M{F(xa)} {F(y(xa, s) - 6)} L{F(xb)} {F(y(xb, s) - 6)}" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="{F(0.15 + 0.5 * luz)}"/>')
    if hueco:
        for gx in gap:
            for s in (1, -1):
                yy = y(gx, s)
                z(f'<circle cx="{gx}" cy="{F(yy)}" r="22" fill="#ff3d3d" opacity="0.35"/>')
                for j in range(5):
                    a = r.uniform(-1, 1)
                    dx = 22 if gx == gap[0] else -22
                    z(f'<path d="M{gx} {F(yy)} q{F(dx * 0.6)} {F(a * 12)} {F(dx)} {F(a * 22)}" stroke="#ff6a6a" stroke-width="3" fill="none" stroke-linecap="round"/>')
        for j in range(6):   # letras sueltas que se pierden
            x, yy = r.uniform(470, 530), r.uniform(110, 260)
            z(f'<rect x="{F(x)}" y="{F(yy)}" width="10" height="26" rx="4" fill="{r.choice(cols)}" opacity="0.55" transform="rotate({r.randint(-60, 60)} {F(x)} {F(yy)})"/>')
    return _guardar(z)


def microscopio(nombre="microscopio"):
    """Microscopio óptico de laboratorio (420×620). Apoyo: 0,96 de la altura; ocular arriba a la izquierda."""
    z = _z(nombre, 420, 620, LAB)
    sombra_suelo(z, 210, 596, 180, 20, op=0.5)
    negro = mat("#2a3242", "#5a6880", "#0e1218")
    blanco = mat("#e6eaf0", "#ffffff", "#8a96a8")
    base = "M70 548 Q70 530 92 528 L330 528 Q352 530 352 548 L352 580 Q352 594 334 594 L88 594 Q70 594 70 580 Z"
    forma(z, base, negro, (90, 530), (340, 600))
    z('<path d="M80 534 L340 534" stroke="#9aa8c0" stroke-width="3" opacity="0.6"/>')
    brazo = "M232 530 C312 470 338 330 278 214 L240 238 C290 330 270 450 196 528 Z"
    forma(z, brazo, negro, (230, 260), (340, 520))
    borde_luz(z, brazo, z.rim, (250, 380), (330, 380), 10, 0.8)
    # platina con portaobjetos y luz
    z(f'<path d="M84 398 L300 398 L300 426 L84 426 Z" fill="{z.lin((84, 398), (84, 426), [(0, "#7a889e"), (1, "#2a3242")])}"/>',
      '<rect x="120" y="390" width="120" height="9" fill="#cfefff" opacity="0.85"/><rect x="150" y="391" width="40" height="7" fill="#ff9ab2" opacity="0.7"/>',
      '<ellipse cx="178" cy="440" rx="20" ry="6" fill="#7df9ff" opacity="0.9"/>')
    for x in (276, 300):   # mandos de enfoque
        g = z.rad((x - 6, 320), 26, [(0, "#9aa8c0"), (1, "#1a2030")])
        z(f'<circle cx="{x + 30}" cy="330" r="{24 if x == 276 else 14}" fill="{g}"/>')
    # tubo
    tubo_d = "M118 96 L196 70 L262 290 L190 316 Z"
    forma(z, tubo_d, blanco, (120, 90), (260, 300))
    borde_luz(z, tubo_d, z.rim, (180, 200), (262, 200), 10, 0.8)
    for t in (0.35, 0.7):
        xa, ya = 118 + (190 - 118) * t, 96 + (316 - 96) * t
        xb, yb = 196 + (262 - 196) * t, 70 + (290 - 70) * t
        z(f'<path d="M{F(xa)} {F(ya)} L{F(xb)} {F(yb)}" stroke="#7a889e" stroke-width="5"/>')
    z(f'<path d="M186 318 L266 292 L262 330 L198 352 Z" fill="{z.lin((186, 310), (266, 350), [(0, "#9aa8c0"), (1, "#2a3242")])}"/>',
      '<path d="M206 350 L232 342 L236 380 L216 386 Z" fill="#c8d2e0"/><path d="M216 386 L236 380 L232 392 Z" fill="#5a6880"/>')
    ocu = "M100 46 L176 20 L196 70 L118 96 Z"
    forma(z, ocu, negro, (110, 30), (196, 90))
    z('<path d="M104 52 L178 26" stroke="#9aa8c0" stroke-width="4" opacity="0.7"/>')
    return _guardar(z)


def lupa(nombre="lupa"):
    """Lupa con mango de madera (520×520); lente arriba a la izquierda."""
    z = _z(nombre, 520, 520, LAB)
    mango = cinta(bez((338, 338), (380, 380), (430, 430), (488, 488)), 22, 26)
    forma(z, mango, mat("#7a4a26", "#c08a5a", "#3a2010"), (340, 330), (500, 500))
    z('<path d="M326 326 L366 366" stroke="#9aa8c0" stroke-width="40" stroke-linecap="round"/><path d="M320 334 L356 370" stroke="#e8eef6" stroke-width="8" stroke-linecap="round" opacity="0.7"/>')
    g = z.rad((170, 170), 190, [(0, "#eaf8ff", 0.35), (0.7, "#a8d8f0", 0.35), (1, "#4a8ab0", 0.6)])
    z(f'<circle cx="210" cy="210" r="168" fill="{g}"/>')
    gr = z.lin((60, 60), (380, 380), [(0, "#ffffff"), (0.4, "#b8c4d4"), (1, "#3a4658")])
    z(f'<circle cx="210" cy="210" r="168" fill="none" stroke="{gr}" stroke-width="26"/>',
      '<circle cx="210" cy="210" r="182" fill="none" stroke="#1a2230" stroke-width="2" opacity="0.5"/>',
      '<path d="M100 150 A130 130 0 0 1 170 86" stroke="#ffffff" stroke-width="16" fill="none" stroke-linecap="round" opacity="0.8"/>',
      '<path d="M100 190 A120 120 0 0 1 104 170" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round" opacity="0.6"/>')
    return _guardar(z)


# =========================================================================== PERSONAS (investigadores genéricos, de frente)
CIENT_A = _pj(nombre="cienta", fem=True, peinado="mono", pelo="#3a2418", top=mat("#f2f4f8", "#ffffff", "#a4acba"), prenda="bata",
              pant=mat("#3a4a6a"), calzado="zapato", bota=mat("#2a2a2e"), edad=38, piel=PIEL2, iris="#4a3a22")
CIENT_B = _pj(nombre="cientb", peinado="corto", pelo="#6a6058", barba="#6a6058", top=mat("#f2f4f8", "#ffffff", "#a4acba"), prenda="bata",
              pant=mat("#4a4038"), calzado="zapato", bota=mat("#2a1d14"), edad=52, piel=PIEL4, iris="#3a5a7a")


def personas():
    T25 = _carga("ilus_1125t", "2026-11-25-tarde")
    T25.p_de_pie("cient_a", CIENT_A, 1, "neutra", 3, luz=LAB)
    T25.p_de_pie("cient_b", CIENT_B, 0, "sorpresa", -4, luz=LAB)
    _a("cient_a")
    _a("cient_b")


# =========================================================================== FONDOS
def bg_cocina(L, sem=1241):
    """Cocina de día: pared de azulejos con la luz de la ventana (izquierda), estantes con tarros, utensilios colgados y
    encimera de madera clara. Suelo de las piezas (encimera) en y≈1380; lo importante entre 420 y 1450."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#f4e2c4"), (0.5, "#ecd2aa"), (1, "#d8b688")), h=1300))
    # azulejos tipo metro, con juntas y brillo
    o = []
    for fila in range(0, 26):
        y = 150 + fila * 44
        if y > 1290:
            break
        off = 0 if fila % 2 else 45
        for x in range(-90 + off, w + 90, 90):
            o.append(f'<rect x="{x + 3}" y="{y + 3}" width="84" height="38" rx="6" fill="#fff6e4" opacity="0.5"/>')
            o.append(f'<path d="M{x + 8} {y + 8} l70 0" stroke="#ffffff" stroke-width="3" opacity="0.5"/>')
    L.add(*o)
    # ventana a la izquierda con luz de día
    L.add(f'<rect x="60" y="260" width="400" height="560" rx="8" fill="{L.lg((0, "#bfe4fa"), (0.7, "#e8f6ff"), (1, "#f8fcff"))}"/>')
    L.add(f'<path d="M60 640 Q160 560 260 610 T460 580 L460 820 L60 820 Z" fill="#8ac07a" opacity="0.55"/>',
          f'<path d="M60 700 Q200 640 320 690 T460 670 L460 820 L60 820 Z" fill="#5f9a58" opacity="0.6"/>')
    L.add(L.brillo(200, 420, 260, 220, "#ffffff", 0.8))
    L.add('<rect x="60" y="260" width="400" height="560" rx="8" fill="none" stroke="#f6f0e6" stroke-width="26"/>',
          '<path d="M260 260 L260 820 M60 540 L460 540" stroke="#f6f0e6" stroke-width="16"/>',
          '<rect x="40" y="816" width="440" height="34" rx="6" fill="#e8d8c0"/><rect x="40" y="846" width="440" height="10" fill="#b89a70" opacity="0.7"/>')
    # macetas en el alféizar
    for x, c, s in ((130, "#c8643a", 1.0), (380, "#d8d0c0", 0.8)):
        L.add(f'<path d="M{x - 40 * s} 816 L{x - 30 * s} {816 - 60 * s} L{x + 30 * s} {816 - 60 * s} L{x + 40 * s} 816 Z" fill="{c}"/>')
        for k in range(9):
            a = math.radians(-160 + k * 18)
            L.add(f'<path d="M{x} {816 - 60 * s} q{F(math.cos(a) * 40 * s)} {F(math.sin(a) * 70 * s - 20)} {F(math.cos(a) * 70 * s)} {F(math.sin(a) * 110 * s)}" stroke="#4a8a3a" stroke-width="{F(10 * s)}" fill="none" stroke-linecap="round"/>')
    # haz de sol que entra en diagonal
    L.add(f'<path d="M60 260 L460 260 L1080 1080 L1080 1300 L560 1300 Z" fill="{L.lg((0, "#fff4d0", 0.35), (1, "#fff4d0", 0), x1=0, y1=0, x2=1, y2=1)}" style="mix-blend-mode:screen"/>')
    # estante con tarros (derecha)
    L.add(f'<rect x="600" y="520" width="440" height="24" fill="{L.lg((0, "#c89a64"), (1, "#7a5230"))}"/>',
          '<rect x="600" y="544" width="440" height="14" fill="#000" opacity="0.15"/>')
    for k, (x, hh, c) in enumerate(((640, 120, "#e8b04a"), (720, 150, "#c84a3a"), (800, 100, "#7ab06a"), (880, 140, "#f2e6d0"), (960, 110, "#9a6a3a"))):
        g = L.lg((0, mix(c, "#ffffff", 0.35)), (0.5, c), (1, mix(c, "#000000", 0.35)), x1=0, y1=0, x2=1, y2=0)
        L.add(f'<rect x="{x}" y="{520 - hh}" width="64" height="{hh}" rx="10" fill="{g}" opacity="0.9"/>',
              f'<rect x="{x - 4}" y="{520 - hh - 18}" width="72" height="22" rx="5" fill="#6a4a30"/>',
              f'<rect x="{x + 8}" y="{520 - hh + 10}" width="8" height="{hh - 24}" rx="4" fill="#ffffff" opacity="0.45"/>')
    # barra con utensilios
    L.add('<rect x="620" y="760" width="400" height="10" rx="5" fill="#8a7a6a"/>')
    for k, x in enumerate((670, 760, 850, 940)):
        Lg = 180 + (k % 2) * 50
        L.add(f'<path d="M{x} 770 L{x} {770 + Lg}" stroke="{["#c8ccd4", "#7a5230", "#c8ccd4", "#a8603a"][k]}" stroke-width="12" stroke-linecap="round"/>')
        if k == 0:
            L.add(f'<ellipse cx="{x}" cy="{770 + Lg + 30}" rx="26" ry="36" fill="#b8bcc6"/>')
        elif k == 2:
            L.add(f'<rect x="{x - 26}" y="{770 + Lg}" width="52" height="64" rx="8" fill="#b8bcc6"/>')
        elif k == 3:
            L.add(f'<circle cx="{x}" cy="{770 + Lg + 50}" r="56" fill="#a8603a"/><circle cx="{x - 14}" cy="{770 + Lg + 36}" r="20" fill="#ffffff" opacity="0.25"/>')
    # bruma de profundidad sobre la pared
    L.add(L.rect(L.lg((0, "#fff4e0", 0.0), (1, "#fff4e0", 0.25)), h=1300))
    # encimera de madera clara en perspectiva
    L.add(f'<path d="M0 1290 L1080 1290 L1080 1400 L0 1400 Z" fill="{L.lg((0, "#e8c08a"), (1, "#c8945a"))}"/>')
    for k in range(18):
        y0 = 1296 + k * 6
        L.add(f'<path d="M0 {y0} Q540 {y0 + r.uniform(-3, 3)} 1080 {y0 + r.uniform(-2, 2)}" stroke="#a8743e" stroke-width="1.5" opacity="0.35" fill="none"/>')
    L.add(L.brillo(700, 1340, 420, 40, "#fff4d8", 0.55))
    L.add('<rect x="0" y="1290" width="1080" height="4" fill="#7a4a22" opacity="0.4"/>',
          f'<rect x="0" y="1400" width="1080" height="40" fill="{L.lg((0, "#f0cc96"), (1, "#a8743e"))}"/>')
    # muebles bajos
    L.add(f'<rect x="0" y="1440" width="1080" height="480" fill="{L.lg((0, "#6a8aa0"), (1, "#2e4252"))}"/>')
    for x in (20, 560):
        L.add(f'<rect x="{x}" y="1470" width="500" height="430" rx="10" fill="none" stroke="#24343e" stroke-width="6" opacity="0.6"/>',
              f'<rect x="{x + 6}" y="1476" width="488" height="4" fill="#9ab8cc" opacity="0.5"/>',
              f'<rect x="{x + (440 if x == 20 else 30)}" y="1600" width="16" height="110" rx="8" fill="#d8dce2"/>')
    L.add(L.rect(L.lg((0, "#000000", 0), (1, "#000000", 0.55)), y=1440, h=480))
    L.add(L.luz(220, 520, 700, 700, "#fff4d0", 0.35))
    L.add(L.oscuridad(560, 1000, 900, 1250, "#2a1608", 0.55, 0.0, 0.12))
    return {"suelo": 1380}


def bg_lab_claro(L, sem=1242):
    """Laboratorio luminoso: ventanal al fondo con la luz de la mañana, estantes con matraces desenfocados, mesa blanca
    en primer término (suelo de las piezas en y≈1380)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#bcd8e0"), (0.6, "#9cc0cc"), (1, "#86aab8")), h=1300))
    # ventanal (lejos, claro y azulado)
    L.add(f'<rect x="80" y="200" width="920" height="460" fill="{L.lg((0, "#d8f0ff"), (1, "#f4fbff"))}"/>')
    for k in range(8):   # edificios lejanos en la bruma
        x = 80 + k * 120 + r.uniform(-20, 20)
        hh = r.uniform(90, 220)
        L.add(f'<rect x="{F(x)}" y="{F(660 - hh)}" width="{F(r.uniform(70, 110))}" height="{F(hh)}" fill="#a8c4d4" opacity="0.5"/>')
    L.add('<path d="M80 200 L1000 200 L1000 660 L80 660 Z" fill="none" stroke="#f4f8fa" stroke-width="20"/>',
          '<path d="M386 200 L386 660 M692 200 L692 660" stroke="#f4f8fa" stroke-width="14"/>')
    L.add(L.brillo(540, 420, 420, 200, "#ffffff", 0.35))
    # estantes con matraces y frascos (borrosos)
    o = ['<g opacity="0.95">']
    for y in (820, 1040):
        o.append(f'<rect x="40" y="{y}" width="1000" height="18" fill="#9ab0bc"/>')
        for k in range(11):
            x = 70 + k * 90 + r.uniform(-10, 10)
            c = r.choice(["#7ad0e8", "#ff9ab8", "#b8e86a", "#ffd27a", "#e6f2f6"])
            hh = r.uniform(70, 140)
            if k % 3 == 0:
                o.append(f'<path d="M{F(x + 20)} {y} L{F(x - 10)} {y} L{F(x + 10)} {F(y - hh * 0.6)} L{F(x + 10)} {F(y - hh)} L{F(x + 30)} {F(y - hh)} L{F(x + 30)} {F(y - hh * 0.6)} L{F(x + 50)} {y} Z" fill="#ffffff" opacity="0.55"/>'
                         f'<path d="M{F(x - 4)} {y} L{F(x + 44)} {y} L{F(x + 36)} {F(y - hh * 0.3)} L{F(x + 4)} {F(y - hh * 0.3)} Z" fill="{c}" opacity="0.75"/>')
            else:
                o.append(f'<rect x="{F(x)}" y="{F(y - hh)}" width="44" height="{F(hh)}" rx="8" fill="#e8f4f8" opacity="0.45"/>'
                         f'<rect x="{F(x)}" y="{F(y - hh * 0.55)}" width="44" height="{F(hh * 0.55)}" rx="6" fill="{c}" opacity="0.7"/>'
                         f'<rect x="{F(x + 6)}" y="{F(y - hh + 6)}" width="6" height="{F(hh - 12)}" rx="3" fill="#ffffff" opacity="0.6"/>')
    o.append('</g>')
    L.add(*o)
    L.add(L.rect(L.lg((0, "#0e2a3a", 0.0), (1, "#0e2a3a", 0.18)), h=1300))
    # lámparas del techo
    for x in (270, 810):
        L.add(f'<rect x="{x - 120}" y="60" width="240" height="22" rx="10" fill="#f8fcff"/>', L.brillo(x, 90, 300, 120, "#ffffff", 0.6))
    # mesa de laboratorio
    L.add(f'<path d="M0 1290 L1080 1290 L1080 1400 L0 1400 Z" fill="{L.lg((0, "#f4f8fa"), (1, "#d8e2e8"))}"/>',
          L.brillo(560, 1330, 460, 36, "#ffffff", 0.7),
          f'<rect x="0" y="1400" width="1080" height="36" fill="{L.lg((0, "#c8d4dc"), (1, "#7a8a96"))}"/>',
          f'<rect x="0" y="1436" width="1080" height="484" fill="{L.lg((0, "#5a7488"), (1, "#24343e"))}"/>')
    for x in (30, 380, 730):
        L.add(f'<rect x="{x}" y="1470" width="320" height="200" rx="8" fill="none" stroke="#1e2c36" stroke-width="5" opacity="0.6"/>',
              f'<rect x="{x + 130}" y="1540" width="60" height="12" rx="6" fill="#d8dce2"/>')
    L.add(L.rect(L.lg((0, "#000000", 0), (1, "#000000", 0.5)), y=1436, h=484))
    L.add(L.oscuridad(540, 1000, 900, 1250, "#0e1a24", 0.5, 0.0, 0.1))
    return {"suelo": 1380}


def bg_celula(L, sem=1243):
    """Dentro de la lengua, a escala de célula: fondo azul violeta profundo, vesículas desenfocadas por capas, rayos de luz
    y la membrana (bicapa) que cruza abajo, donde se monta el receptor (y≈1380)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#0c0a2a"), (0.5, "#1c1450"), (1, "#0a0820"))))
    L.add(L.luz(540, 700, 800, 700, "#5a3ac8", 0.5))
    # capa lejana: vesículas grandes muy desenfocadas
    o = ['<g filter="url(#blur20)">']
    for k in range(14):
        x, y, R = r.uniform(0, w), r.uniform(300, 1300), r.uniform(60, 160)
        c = r.choice(["#2ff3ff", "#ff3df2", "#7a5aff"])
        o.append(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(R)}" fill="{c}" opacity="0.12"/><circle cx="{F(x)}" cy="{F(y)}" r="{F(R)}" fill="none" stroke="{c}" stroke-width="6" opacity="0.25"/>')
    o.append('</g>')
    L.add(*o)
    L.add(L.bruma(900, 500, "#2a1e6a", 0.4))
    # capa media: vesículas nítidas con borde de luz
    for k in range(9):
        x, y, R = r.uniform(40, w - 40), r.uniform(420, 1250), r.uniform(20, 55)
        c = r.choice(["#2ff3ff", "#ff3df2", "#9a7aff"])
        g = L.rgu(x - R * 0.3, y - R * 0.3, R * 1.3, R * 1.3, (0, c, 0.35), (0.7, c, 0.1), (1, c, 0.0))
        L.add(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(R)}" fill="{g}"/><circle cx="{F(x)}" cy="{F(y)}" r="{F(R)}" fill="none" stroke="{c}" stroke-width="2.5" opacity="0.6"/>')
    # filamentos
    for k in range(6):
        pts = linea_ruido(r, -40, r.uniform(400, 1200), w + 40, r.uniform(400, 1200), 8, 80, 0.6)
        L.add(f'<path d="{suave(pts, cerrado=False)}" stroke="#7a6aff" stroke-width="{F(r.uniform(2, 5))}" fill="none" opacity="0.25"/>')
    # rayos de luz desde arriba
    for k in range(5):
        x = 200 + k * 180
        L.add(f'<path d="M{x - 40} 0 L{x + 40} 0 L{x + 160} 1400 L{x - 20} 1400 Z" fill="{L.lg((0, "#b8a8ff", 0.14), (1, "#b8a8ff", 0))}" style="mix-blend-mode:screen"/>')
    # membrana: bicapa de lípidos curvada
    def ym(x, off):
        return 1390 + off + 30 * math.sin(x / 260)
    top = [(x, ym(x, -60)) for x in range(-40, w + 60, 20)]
    bot = [(x, ym(x, 70)) for x in range(w + 40, -60, -20)]
    dmem = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in top + bot) + " Z"
    L.add(f'<path d="{dmem}" fill="{L.lg((0, "#3a2a7a"), (0.5, "#24185a"), (1, "#3a2a7a"))}"/>')
    o = []
    for x in range(-20, w + 30, 22):
        for off, sgn in ((-52, 1), (62, -1)):
            yy = ym(x, off)
            o.append(f'<path d="M{x} {F(yy)} l-3 {F(sgn * 40)} M{x + 6} {F(yy)} l3 {F(sgn * 40)}" stroke="#8a7ad8" stroke-width="2.5" opacity="0.6"/>')
            o.append(f'<circle cx="{x + 3}" cy="{F(yy)}" r="10" fill="#c8a8ff"/><circle cx="{x}" cy="{F(yy - 3)}" r="3.5" fill="#ffffff" opacity="0.6"/>')
    L.add(*o)
    L.add(L.brillo(540, 1330, 600, 50, "#d8c8ff", 0.35))
    # debajo de la membrana: más oscuro
    L.add(f'<rect x="0" y="1480" width="{w}" height="{h - 1480}" fill="{L.lg((0, "#0a0820", 0.0), (0.3, "#0a0820", 0.7), (1, "#05040f", 1))}"/>')
    L.add(L.polvo(120, 0, 300, w, 1450, "#d8d0ff", 2.4, 0.6, sem=sem))
    L.add(L.oscuridad(540, 950, 820, 1150, "#05040f", 0.75, 0.0, 0.15))
    return {"suelo": 1340}


def bg_papilas(L, sem=1244):
    """La superficie de la lengua del gato vista de cerca, como un paisaje: papilas en gancho que se pierden en la bruma
    rosada, luz desde arriba y brillos de humedad. Suelo en y≈1400."""
    w, h = L.w, L.h
    r = random.Random(sem)
    yh = 760
    L.add(L.rect(L.lg((0, "#1a0610"), (0.6, "#4a1428"), (1, "#8a3048")), h=yh + 40))
    L.add(L.luz(540, 300, 700, 500, "#ff9ab0", 0.35))
    L.add(f'<rect x="0" y="{yh}" width="{w}" height="{h - yh}" fill="{L.lg((0, "#c8607a"), (0.4, "#e67e94"), (1, "#a8405a"))}"/>')
    L.add(L.bruma(yh + 20, 160, "#f0a0b4", 0.7))
    filas = 16
    for f in range(filas):
        t = f / (filas - 1)
        y = yh + 20 + (h - yh) * (t ** 1.7)
        s = 0.15 + 1.6 * t ** 1.4
        n = int(28 - 20 * t)
        for k in range(n + 1):
            x = (k + (0.5 if f % 2 else 0) + r.uniform(-0.3, 0.3)) * w / n
            y = yh + 20 + (h - yh) * (t ** 1.7) + r.uniform(-12, 12) * s
            q = r.uniform(0.7, 1.3)
            hh, ww = 60 * s * q, 34 * s * r.uniform(0.8, 1.2)
            c1 = mix("#ffd0dc", "#f0a8b8", 1 - t)
            c2 = mix("#b84a66", "#d88a9c", 1 - t)
            g = L.lg((0, c1), (1, c2), x1=0, y1=0, x2=1, y2=1)
            d = f"M{F(x - ww)} {F(y)} Q{F(x - ww * 0.5)} {F(y - hh)} {F(x + ww * 0.5)} {F(y - hh * 1.05)} Q{F(x + ww * 0.1)} {F(y - hh * 0.6)} {F(x + ww)} {F(y)} Z"
            L.add(f'<ellipse cx="{F(x)}" cy="{F(y + 3 * s)}" rx="{F(ww * 1.1)}" ry="{F(6 * s)}" fill="#6a1a30" opacity="{F(0.25 + 0.2 * t)}"/>',
                  f'<path d="{d}" fill="{g}" opacity="{F(0.55 + 0.45 * t)}"/>')
            if t > 0.4:
                L.add(f'<path d="M{F(x - ww * 0.55)} {F(y - hh * 0.4)} Q{F(x - ww * 0.3)} {F(y - hh * 0.9)} {F(x + ww * 0.3)} {F(y - hh)}" stroke="#ffffff" stroke-width="{F(2 * s)}" fill="none" opacity="0.5" stroke-linecap="round"/>')
        L.add(L.bruma(y - 10, 40 + 60 * (1 - t), "#f6b0c0", 0.18 * (1 - t)))
    for k in range(40):   # gotas de humedad brillantes
        x, y = r.uniform(0, w), r.uniform(yh + 100, h)
        L.add(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(2, 6))}" fill="#ffffff" opacity="0.6"/>')
    L.add(L.luz(540, 900, 600, 500, "#fff0f4", 0.3))
    L.add(L.oscuridad(540, 1000, 820, 1150, "#1a0410", 0.75, 0.0, 0.12))
    return {"suelo": 1400}


def bg_jungla(L, sem=1245):
    """Selva tropical por capas: árboles lejanos en la bruma verde azulada, troncos medios, rayos de sol, helechos y
    hojas grandes oscuras en primer término. Suelo en y≈1400."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#c8e8c0"), (0.5, "#8ac0a0"), (1, "#4a8a6a"))))
    L.add(L.luz(700, 300, 700, 600, "#fff8d0", 0.6))
    capas = [("#8ab8a0", 0.6, 0.25, 1100), ("#5a9070", 0.8, 0.45, 1220), ("#2e6a48", 1.0, 0.7, 1330)]
    for ci, (col, op, s, yb) in enumerate(capas):
        for k in range(7 + ci * 2):   # troncos
            x = r.uniform(-20, w + 20)
            ww = 20 + 50 * s
            L.add(f'<path d="M{F(x - ww / 2)} {yb} L{F(x - ww * 0.35)} -20 L{F(x + ww * 0.35)} -20 L{F(x + ww / 2)} {yb} Z" fill="{mix(col, "#1a2a1a", 0.3)}" opacity="{op}"/>')
        for k in range(22 + ci * 6):   # copas
            x, y = r.uniform(-60, w + 60), r.uniform(-40, yb - 500)
            R = r.uniform(70, 160) * (0.7 + s)
            L.add(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(R)}" ry="{F(R * 0.7)}" fill="{col}" opacity="{op * 0.9:.2f}"/>')
        pts = linea_ruido(r, -40, yb - 80, w + 40, yb - 60, 14, 50, 0.7)
        L.add(f'<path d="{suave(pts, cerrado=False)} L{w + 40} {yb + 40} L-40 {yb + 40} Z" fill="{col}" opacity="{op}"/>')
        L.add(L.bruma(yb - 40, 160, "#d8f0d0", 0.35 - ci * 0.1))
    for k in range(6):   # rayos de sol
        x = 380 + k * 110
        L.add(f'<path d="M{x} -20 L{x + 50} -20 L{x - 300} 1420 L{x - 420} 1420 Z" fill="{L.lg((0, "#fff8d0", 0.28), (1, "#fff8d0", 0))}" style="mix-blend-mode:screen"/>')
    # suelo de la selva
    L.add(f'<rect x="0" y="1360" width="{w}" height="{h - 1360}" fill="{L.lg((0, "#3a5a2a"), (0.4, "#26401c"), (1, "#0e1a0a"))}"/>')
    L.add(L.brillo(600, 1400, 500, 50, "#e8f0a0", 0.35))
    for k in range(40):   # helechos
        x, y = r.uniform(-20, w + 20), r.uniform(1380, 1900)
        s = 0.5 + (y - 1380) / 520 * 1.4
        c = mix("#5a8a3a", "#0e1a0a", (y - 1380) / 700)
        for j in range(7):
            a = math.radians(-150 + j * 20)
            L.add(f'<path d="M{F(x)} {F(y)} q{F(math.cos(a) * 30 * s)} {F(math.sin(a) * 50 * s)} {F(math.cos(a) * 70 * s)} {F(math.sin(a) * 60 * s + 20 * s)}" stroke="{c}" stroke-width="{F(5 * s)}" fill="none" stroke-linecap="round"/>')
    # hojas grandes oscuras en los bordes (primer término)
    for x, y, a, s in ((-30, 620, 30, 1.4), (1110, 760, 150, 1.5), (-40, 1650, -10, 1.6), (1120, 1700, 190, 1.7)):
        d = f"M0 0 Q{180 * s} {-90 * s} {360 * s} 0 Q{180 * s} {90 * s} 0 0 Z"
        L.add(f'<g transform="translate({x} {y}) rotate({a})"><path d="{d}" fill="#0e2a14"/><path d="M0 0 L{340 * s} 0" stroke="#2a5a2a" stroke-width="{4 * s}"/></g>')
    L.add(L.polvo(70, 0, 200, w, 1400, "#fff8d0", 2.4, 0.6, sem=sem))
    L.add(L.oscuridad(560, 1000, 900, 1200, "#061008", 0.6, 0.0, 0.12))
    return {"suelo": 1400}


def generar(dirsvg):
    NOMBRES.clear()
    os.makedirs(dirsvg, exist_ok=True)
    ilus.OUT = dirsvg
    sabana = _carga("ilus_1120m_v01", "2026-11-20-manana").bg_sabana
    fondos = ((bg_cocina, {}, "bg_cocina"), (bg_lab_claro, {}, "bg_lab_claro"), (bg_celula, {}, "bg_celula"),
              (bg_papilas, {}, "bg_papilas"), (bg_jungla, {}, "bg_jungla"), (sabana, {"hora": "tarde", "rio": True}, "bg_paisaje"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 1240 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
        _a(nombre)
    ilus.OUT = dirsvg
    gato("gato", "gato"); gato("gato_lengua", "gato", lengua=True); gato("gato_gris", "gato_gris")
    gato("tigre", "tigre"); gato("guepardo", "guepardo")
    pastel(); caramelo(); helado(); filete(); azucar(); lengua(); cuenco()
    pieza("pieza_a", "#3a7aff", "izq"); pieza("pieza_b", "#ff4a9a", "der"); pieza("pieza_b_rota", "#ff4a9a", "der", rota=True)
    adn(); adn("adn_roto", hueco=True); microscopio(); lupa()
    personas()
    ilus.OUT = dirsvg
    return list(NOMBRES)


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
