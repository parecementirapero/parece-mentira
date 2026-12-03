"""Ilustraciones del lote 2026-12-03-tarde (Agente 20:00 (Jorge)), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1202t.generar`, que trae el del vídeo largo y los lotes 25-11..02-12) y añade solo
las piezas nuevas: 01 el planeta donde llueve vidrio · 02 la fresa no es una baya · 03 el impuesto sobre la orina.
Uso: python3 ilus_1203t.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL4, mix  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1202t", os.path.join(RAIZ, "lotes", "2026-12-02-tarde", "generadores", "ilus_1202t.py"))
T02 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T02)
T25 = T02.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _encima(src, dst, svg):
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


# =========================================================================== 01 · llueve vidrio de lado
def tierra_azul(n="tierra_azul"):
    """La Tierra de dibujo: océano azul, continentes verdes y nubes, con halo de atmósfera."""
    z = Lz(n, 800, 800, **SOL)
    R = 330
    cl = z.clip(f"M{400 - R} 400 A{R} {R} 0 1 0 {400 + R} 400 A{R} {R} 0 1 0 {400 - R} 400 Z")
    z(f'<circle cx="400" cy="400" r="{R + 36}" fill="{z.rad((400, 400), R + 36, [(0.85, "#7ac8ff", 0.5), (1, "#7ac8ff", 0)])}"/>',
      f'<circle cx="400" cy="400" r="{R}" fill="{z.rad((300, 300), R * 1.4, [(0, "#7ad0ff"), (0.55, "#2a7ad0"), (1, "#0a2a6a")])}"/>',
      f'<g clip-path="{cl}">',
      '<path d="M170 220 Q240 150 330 190 Q380 250 340 320 Q300 380 330 450 Q300 520 240 470 Q200 400 160 360 Q120 290 170 220 Z" fill="#4a9a4a"/>',
      '<path d="M470 170 Q560 150 640 210 Q700 280 650 330 Q600 360 560 320 Q520 270 470 260 Q430 220 470 170 Z" fill="#5aa84a"/>',
      '<path d="M520 420 Q600 400 650 470 Q660 560 590 620 Q540 660 520 600 Q500 520 520 420 Z" fill="#6aa84a"/>',
      '<path d="M120 300 Q260 260 400 300 M380 520 Q520 480 700 520 M200 600 Q320 570 460 610" stroke="#ffffff" stroke-width="26" fill="none" opacity="0.55" stroke-linecap="round"/>',
      f'<circle cx="400" cy="400" r="{R}" fill="{z.lin((200, 200), (700, 700), [(0, "#000000", 0), (0.55, "#000000", 0.05), (1, "#000010", 0.75)])}"/></g>')
    z.guardar(textura=False)
    return _a(n)


def dianoche(src="hd189", dst="hd189_dianoche"):
    """El planeta con una cara de día eterno (izquierda, al rojo) y otra de noche eterna (derecha, casi negra)."""
    R = 330
    s = (f'<defs><linearGradient id="dn_g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffb060" stop-opacity="0.55"/>'
         f'<stop offset="0.46" stop-color="#ff7a30" stop-opacity="0.15"/><stop offset="0.5" stop-color="#02040c" stop-opacity="0.0"/>'
         f'<stop offset="0.56" stop-color="#02040c" stop-opacity="0.85"/><stop offset="1" stop-color="#02040c" stop-opacity="0.95"/></linearGradient>'
         f'<clipPath id="dn_c"><circle cx="400" cy="400" r="{R}"/></clipPath></defs>'
         f'<rect x="70" y="70" width="660" height="660" fill="url(#dn_g)" clip-path="url(#dn_c)"/>'
         f'<path d="M400 70 Q430 400 400 730" stroke="#ffd8a0" stroke-width="5" fill="none" opacity="0.5" clip-path="url(#dn_c)"/>')
    return _encima(src, dst, s)


def gota_vidrio(n="gota_vidrio", larga=1.0):
    """Gota de vidrio fundido estirada por el viento (horizontal, punta a la izquierda): azul translúcida con brillos."""
    w, h = int(520 * larga), 200
    z = Lz(n, w, h, **FRIO)
    x1 = w - 90
    cuerpo = f"M20 100 Q{x1 * 0.5:.0f} 70 {x1} 48 Q{w - 10} 60 {w - 10} 100 Q{w - 10} 140 {x1} 152 Q{x1 * 0.5:.0f} 130 20 100 Z"
    z(f'<path d="M0 100 L{x1 - 40} 100" stroke="#bfefff" stroke-width="10" opacity="0.25" stroke-linecap="round"/>',
      f'<path d="{cuerpo}" fill="{z.lin((0, 40), (0, 160), [(0, "#e8faff", 0.95), (0.45, "#6ac8f0", 0.8), (1, "#1f6aa8", 0.85)])}"/>',
      f'<path d="M{x1 - 60} 70 Q{x1 + 20} 62 {w - 30} 84" stroke="#ffffff" stroke-width="12" fill="none" opacity="0.85" stroke-linecap="round"/>',
      f'<path d="{cuerpo}" fill="none" stroke="#e8faff" stroke-width="4" opacity="0.8"/>',
      f'<circle cx="{x1 + 20}" cy="118" r="10" fill="#ffffff" opacity="0.5"/>')
    z.guardar(textura=False)
    return _a(n)


def grano_silicato(n="grano_silicato"):
    """Granito de silicato: cristal pequeño de seis caras, azulado y brillante."""
    z = Lz(n, 300, 300, **FRIO)
    pts = [(150 + 120 * math.cos(math.radians(a)), 150 + 120 * math.sin(math.radians(a))) for a in range(-90, 270, 60)]
    d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts) + " Z"
    z(f'<path d="{d}" fill="{z.lin((40, 40), (260, 260), [(0, "#f4fcff"), (0.5, "#8ad0f0"), (1, "#2a6aa0")])}"/>')
    for x, y in pts:
        z(f'<path d="M150 150 L{F(x)} {F(y)}" stroke="#ffffff" stroke-width="4" opacity="0.45"/>')
    z(f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.8"/>',
      '<path d="M95 80 L150 50 L205 80" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.8" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def nube_silicato(n="nube_silicato"):
    """Nube alta y azulada llena de granitos que brillan."""
    w, h = 900, 480
    z = Lz(n, w, h, **FRIO)
    for cx, cy, rx, ry, op in ((250, 300, 220, 140, 0.85), (450, 230, 260, 180, 0.9), (660, 290, 220, 150, 0.85), (450, 340, 380, 110, 0.9)):
        z(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{z.rad((cx - rx * 0.3, cy - ry * 0.5), rx * 1.2, [(0, "#e8f6ff"), (0.6, "#7ab8e8"), (1, "#2a5aa8")])}" opacity="{op}"/>')
    r = random.Random(3)
    for _ in range(46):
        x, y = r.uniform(120, 780), r.uniform(150, 420)
        s = r.uniform(5, 13)
        z(f'<path d="M{F(x)} {F(y - s)} L{F(x + s * 0.6)} {F(y)} L{F(x)} {F(y + s)} L{F(x - s * 0.6)} {F(y)} Z" fill="#ffffff" opacity="{r.uniform(0.5, 0.95):.2f}"/>')
    z.guardar(textura=False)
    return _a(n)


def hubble(n="hubble_esp"):
    """Telescopio espacial: tubo plateado con lámina dorada, tapa abierta arriba y dos paneles solares azules."""
    w, h = 900, 900
    z = Lz(n, w, h, **SOL)
    pan = z.lin((0, 0), (1, 0), [(0, "#1a3a8a"), (0.5, "#3a6ad8"), (1, "#14286a")])
    for x0 in (40, 640):
        z(f'<rect x="{x0}" y="260" width="220" height="420" rx="8" fill="{pan}" stroke="#c8d0e0" stroke-width="8"/>')
        for k in range(1, 6):
            z(f'<path d="M{x0} {260 + k * 70} L{x0 + 220} {260 + k * 70}" stroke="#0a1a4a" stroke-width="4"/>')
        z(f'<path d="M{x0 + 110} 260 L{x0 + 110} 680" stroke="#0a1a4a" stroke-width="4"/>',
          f'<path d="M{x0 + 14} 274 L{x0 + 120} 274 L{x0 + 14} 420 Z" fill="#ffffff" opacity="0.15"/>')
    z('<path d="M260 470 L330 470 M570 470 L640 470" stroke="#9aa4b8" stroke-width="18"/>')
    tubo = z.lin((330, 0), (570, 0), [(0, "#7a8498"), (0.3, "#f2f6fc"), (0.65, "#c4ccdc"), (1, "#5a6478")])
    oro = z.lin((330, 0), (570, 0), [(0, "#a8741a"), (0.35, "#ffe08a"), (1, "#8a5a10")])
    z(f'<rect x="330" y="200" width="240" height="420" rx="18" fill="{tubo}"/>',
      f'<rect x="320" y="600" width="260" height="200" rx="16" fill="{oro}"/>',
      f'<path d="M330 330 L570 330 M330 460 L570 460" stroke="#5a6478" stroke-width="5"/>',
      f'<ellipse cx="450" cy="200" rx="120" ry="30" fill="#141a2a"/>',
      f'<path d="M330 196 Q310 90 420 60 L440 80 Q350 110 352 196 Z" fill="{tubo}"/>',
      f'<path d="M380 230 L380 590" stroke="#ffffff" stroke-width="14" opacity="0.5" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def bg_hd189(L, sem=1301):
    """Cielo del planeta azul: atmósfera azul oscura por capas, la estrella naranja enorme en el horizonte y nubes azules."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#020616"), (0.45, "#0a2a7a"), (0.8, "#1f5ad0"), (1, "#3a8ae8"))))
    L.add(L.luz(160, 1480, 520, 420, "#ff9a40", 0.75))
    L.add(f'<circle cx="160" cy="1500" r="260" fill="#ffcf8a" opacity="0.9"/><circle cx="160" cy="1500" r="200" fill="#fff2d0"/>')
    r = random.Random(sem)
    for k in range(7):
        y = 300 + k * 230 + r.uniform(-40, 40)
        L.add(f'<path d="M-40 {y:.0f} Q{w * 0.3:.0f} {y - 50:.0f} {w * 0.6:.0f} {y + 10:.0f} T{w + 40} {y - 20:.0f} L{w + 40} {y + 90:.0f} '
              f'Q{w * 0.5:.0f} {y + 140:.0f} -40 {y + 80:.0f} Z" fill="#7ab8f0" opacity="{0.08 + k * 0.025:.3f}"/>')
    for _ in range(60):
        x, y = r.uniform(0, w), r.uniform(0, h * 0.9)
        L.add(f'<path d="M{x:.0f} {y:.0f} L{x + r.uniform(90, 220):.0f} {y + r.uniform(-8, 8):.0f}" stroke="#cfefff" stroke-width="{r.uniform(2, 5):.1f}" opacity="{r.uniform(0.15, 0.45):.2f}" stroke-linecap="round"/>')
    L.add(L.bruma(1650, 260, "#3a8ae8", 0.5))
    L.add(f'<path d="M-20 1760 Q300 1700 600 1740 T{w + 20} 1730 L{w + 20} {h} L-20 {h} Z" fill="#081a4a" opacity="0.9"/>')
    return {}


def maleta(n="maleta"):
    """Maleta de viaje con pegatinas y asa."""
    w, h = 600, 520
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 300, 500, 230, 18)
    m = mat("#c0392b", "#e86a5a", "#6a1712")
    z(f'<path d="M230 120 L230 70 Q230 50 250 50 L350 50 Q370 50 370 70 L370 120" stroke="#3a2a1a" stroke-width="22" fill="none"/>',
      f'<rect x="60" y="110" width="480" height="380" rx="36" fill="{z.lin((0, 110), (0, 490), [(0, m["l"]), (0.5, m["b"]), (1, m["s"])])}"/>',
      f'<path d="M180 110 L180 490 M420 110 L420 490" stroke="#4a1010" stroke-width="16" opacity="0.6"/>',
      f'<circle cx="300" cy="230" r="58" fill="#2ff3ff" opacity="0.9"/><circle cx="300" cy="230" r="36" fill="#1f5ad0"/>',
      f'<rect x="230" y="330" width="140" height="70" rx="10" fill="#ffd23f" transform="rotate(-8 300 365)"/>',
      f'<path d="M80 140 L80 460" stroke="#ffffff" stroke-width="12" opacity="0.35" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


# =========================================================================== 02 · la fresa no es una baya
def _aquenio(x, y, s=1.0, a=0):
    return (f'<g transform="rotate({a} {F(x)} {F(y)})"><ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(11 * s)}" ry="{F(7 * s)}" fill="#7a1010" opacity="0.6"/>'
            f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(7 * s)}" ry="{F(4.5 * s)}" fill="#f4d04a"/>'
            f'<ellipse cx="{F(x - 2 * s)}" cy="{F(y - 1.5 * s)}" rx="{F(2.5 * s)}" ry="{F(1.5 * s)}" fill="#fff6c0"/></g>')


FRESA = "M300 140 Q470 120 520 250 Q560 380 440 520 Q370 600 300 640 Q230 600 160 520 Q40 380 80 250 Q130 120 300 140 Z"


def fresa(n="fresa"):
    """Fresa grande: carne roja brillante con los aquenios amarillos por fuera y el cáliz verde."""
    w, h = 600, 680
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 300, 650, 200, 18, op=0.3)
    z(f'<path d="{FRESA}" fill="{z.rad((230, 260), 420, [(0, "#ff7a6a"), (0.45, "#e0201a"), (1, "#7a0606")])}"/>')
    r = random.Random(11)
    for fila in range(9):
        y = 200 + fila * 48
        semi = 200 - abs(fila - 2.5) * 22 if fila < 6 else 160 - (fila - 6) * 55
        for k in range(-4, 5):
            x = 300 + k * semi / 4 + (fila % 2) * semi / 8
            if abs(x - 300) < semi and 150 < y < 610:
                z(_aquenio(x + r.uniform(-6, 6), y + r.uniform(-6, 6), 1.0 - abs(x - 300) / (semi * 2.5), r.uniform(-20, 20)))
    z('<path d="M150 230 Q160 180 210 160" stroke="#ffffff" stroke-width="20" fill="none" opacity="0.45" stroke-linecap="round"/>')
    for a in (-70, -35, 0, 35, 70):
        z(f'<path d="M300 150 Q{300 + 90 * math.sin(math.radians(a)):.0f} {150 - 40 + abs(a):.0f} {300 + 170 * math.sin(math.radians(a)):.0f} {150 + 10 + abs(a) * 0.4:.0f} '
          f'Q{300 + 70 * math.sin(math.radians(a)):.0f} {160:.0f} 300 160 Z" fill="#3a9a2a" stroke="#1e5a14" stroke-width="4"/>')
    z('<path d="M300 150 Q310 90 290 40" stroke="#3a7a1a" stroke-width="20" fill="none" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def fresa_corte(n="fresa_corte"):
    """Fresa cortada por la mitad: por dentro es el receptáculo de la flor (rosa con haces blancos) y los aquenios quedan en el borde."""
    w, h = 600, 680
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 300, 650, 200, 18, op=0.3)
    z(f'<path d="{FRESA}" fill="#c81414"/>',
      f'<path d="M300 168 Q450 150 492 258 Q525 375 420 500 Q360 568 300 604 Q240 568 180 500 Q75 375 108 258 Q150 150 300 168 Z" fill="{z.rad((300, 330), 330, [(0, "#ffe8e0"), (0.5, "#ff9a90"), (1, "#e0302a")])}"/>',
      '<path d="M300 180 Q280 360 300 580" stroke="#ffffff" stroke-width="22" fill="none" opacity="0.8" stroke-linecap="round"/>')
    for k in range(-3, 4):
        if k:
            z(f'<path d="M300 200 Q{300 + k * 50} 360 {300 + k * 62} {520 - abs(k) * 40}" stroke="#ffffff" stroke-width="7" fill="none" opacity="0.55"/>')
    for t in range(0, 24):
        a = math.radians(-160 + t * (140 / 23) * 2.3)
        x, y = 300 + 210 * math.cos(a) * 1.0, 380 + 230 * math.sin(a)
        if 150 < y < 620:
            z(_aquenio(x, y, 1.1, math.degrees(a)))
    for a in (-60, -25, 25, 60):
        z(f'<path d="M300 150 Q{300 + 90 * math.sin(math.radians(a)):.0f} {110 + abs(a):.0f} {300 + 170 * math.sin(math.radians(a)):.0f} {160 + abs(a) * 0.4:.0f} Q{300 + 70 * math.sin(math.radians(a)):.0f} 160 300 160 Z" fill="#3a9a2a" stroke="#1e5a14" stroke-width="4"/>')
    z.guardar()
    return _a(n)


def aquenio_zoom(n="aquenio_zoom"):
    """Un aquenio enorme cortado: piel amarilla dura y dentro una sola semilla clara."""
    w, h = 520, 600
    z = Lz(n, w, h, **SALA)
    z(f'<path d="M260 40 Q420 120 420 330 Q410 520 260 570 Q110 520 100 330 Q100 120 260 40 Z" fill="{z.lin((100, 0), (420, 0), [(0, "#f8e070"), (0.5, "#e0b030"), (1, "#8a5a10")])}"/>',
      f'<path d="M260 100 Q370 170 368 330 Q360 480 260 516 Q160 480 152 330 Q150 170 260 100 Z" fill="#7a4a14"/>',
      f'<ellipse cx="260" cy="320" rx="80" ry="140" fill="{z.rad((240, 280), 160, [(0, "#fff8e0"), (0.7, "#f0d8a0"), (1, "#b08a40")])}"/>',
      f'<path d="M260 200 Q240 320 260 440" stroke="#c8a060" stroke-width="5" fill="none"/>',
      f'<path d="M180 90 Q140 140 130 220" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.5" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def platano(n="platano"):
    """Plátano (banana) maduro y curvo, con puntas oscuras."""
    w, h = 900, 420
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 450, 395, 330, 20, op=0.3)
    cu = "M60 120 Q90 90 130 120 Q300 300 560 290 Q760 280 830 180 Q860 160 870 190 Q820 360 560 370 Q260 380 90 180 Q60 150 60 120 Z"
    z(f'<path d="{cu}" fill="{z.lin((0, 120), (0, 380), [(0, "#fff28a"), (0.45, "#f4c820"), (1, "#a87a10")])}"/>',
      '<path d="M110 150 Q320 330 600 318 Q760 300 850 200" stroke="#c89a10" stroke-width="6" fill="none" opacity="0.7"/>',
      '<path d="M150 150 Q320 280 560 270" stroke="#ffffff" stroke-width="16" fill="none" opacity="0.5" stroke-linecap="round"/>',
      '<path d="M50 112 L76 96 L96 128 Z" fill="#3a2a10"/><circle cx="870" cy="186" r="12" fill="#3a2a10"/>')
    for x, y in ((380, 300), (520, 330), (660, 310)):
        z(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="5" fill="#6a4a10" opacity="0.5"/>')
    z.guardar()
    return _a(n)


def platano_corte(n="platano_corte", salvaje=False):
    """Rodaja de plátano: el de casa con puntitos negros en el centro; el salvaje lleno de semillas duras."""
    w = h = 560
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 280, 520, 210, 18, op=0.3)
    z(f'<circle cx="280" cy="270" r="230" fill="#e8c040"/>',
      f'<circle cx="280" cy="270" r="214" fill="{z.rad((240, 230), 260, [(0, "#fffbe8"), (0.7, "#f8eec0"), (1, "#e8d490")])}"/>')
    for a in (90, 210, 330):
        z(f'<path d="M280 270 L{280 + 120 * math.cos(math.radians(a)):.0f} {270 + 120 * math.sin(math.radians(a)):.0f}" stroke="#e0c880" stroke-width="5"/>')
    r = random.Random(4 if salvaje else 5)
    if salvaje:
        for k in range(16):
            a = math.radians(k * 360 / 16)
            rr = 70 + (k % 2) * 55
            x, y = 280 + rr * math.cos(a), 270 + rr * math.sin(a)
            z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="26" ry="20" fill="{z.rad((x - 6, y - 6), 30, [(0, "#5a5a5a"), (1, "#0a0a0a")])}" transform="rotate({k * 22} {F(x)} {F(y)})"/>')
    else:
        for k in range(14):
            a = math.radians(r.uniform(0, 360))
            rr = r.uniform(25, 90)
            z(f'<circle cx="{F(280 + rr * math.cos(a))}" cy="{F(270 + rr * math.sin(a))}" r="{r.uniform(3, 5.5):.1f}" fill="#2a1a0a"/>')
    z('<path d="M120 170 Q150 110 220 80" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.5" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def uvas(n="uvas"):
    """Racimo de uvas moradas con tallo y hoja."""
    w, h = 560, 720
    z = Lz(n, w, h, **SALA)
    z('<path d="M280 40 Q300 90 280 140" stroke="#5a3a14" stroke-width="16" fill="none" stroke-linecap="round"/>',
      '<path d="M290 80 Q400 20 470 90 Q420 150 300 110 Z" fill="#4a9a2a" stroke="#1e5a14" stroke-width="4"/>')
    filas = [(5, 170), (5, 250), (4, 330), (4, 410), (3, 490), (2, 570), (1, 640)]
    for nf, y in filas:
        for k in range(nf):
            x = 280 + (k - (nf - 1) / 2) * 82
            z(f'<circle cx="{F(x)}" cy="{y}" r="46" fill="{z.rad((x - 14, y - 16), 60, [(0, "#b88ad8"), (0.5, "#6a2a8a"), (1, "#2a0a3a")])}"/>',
              f'<ellipse cx="{F(x - 16)}" cy="{y - 18}" rx="10" ry="7" fill="#ffffff" opacity="0.55"/>')
    z.guardar()
    return _a(n)


def tomate(n="tomate"):
    w, h = 560, 540
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 280, 515, 210, 18, op=0.3)
    z(f'<path d="M280 110 Q470 100 500 280 Q500 470 280 495 Q60 470 60 280 Q90 100 280 110 Z" fill="{z.rad((210, 220), 330, [(0, "#ff8a6a"), (0.5, "#e02a14"), (1, "#7a0a04")])}"/>',
      '<path d="M140 220 Q170 160 230 140" stroke="#ffffff" stroke-width="18" fill="none" opacity="0.5" stroke-linecap="round"/>')
    for a in range(0, 360, 60):
        x, y = 280 + 90 * math.cos(math.radians(a)), 115 + 28 * math.sin(math.radians(a))
        z(f'<path d="M280 115 Q{F((280 + x) / 2)} {F(y - 30)} {F(x)} {F(y)}" stroke="#2a7a1a" stroke-width="16" fill="none" stroke-linecap="round"/>')
    z('<path d="M280 115 L280 60" stroke="#2a7a1a" stroke-width="16" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def kiwi_corte(n="kiwi_corte"):
    w, h = 560, 560
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 280, 530, 210, 18, op=0.3)
    z('<ellipse cx="280" cy="275" rx="240" ry="232" fill="#7a5a2a"/>',
      f'<ellipse cx="280" cy="275" rx="226" ry="218" fill="{z.rad((280, 275), 230, [(0, "#f4fbd8"), (0.35, "#b8e060"), (1, "#4a9a1a")])}"/>',
      '<ellipse cx="280" cy="275" rx="62" ry="54" fill="#fbfde8"/>')
    for k in range(40):
        a = math.radians(k * 9)
        rr = 82 + (k % 3) * 9
        z(f'<ellipse cx="{F(280 + rr * math.cos(a))}" cy="{F(275 + rr * math.sin(a))}" rx="7" ry="4" fill="#141008" transform="rotate({k * 9} {F(280 + rr * math.cos(a))} {F(275 + rr * math.sin(a))})"/>')
    for k in range(18):
        a = math.radians(k * 20)
        z(f'<path d="M{F(280 + 64 * math.cos(a))} {F(275 + 56 * math.sin(a))} L{F(280 + 200 * math.cos(a))} {F(275 + 190 * math.sin(a))}" stroke="#ffffff" stroke-width="3" opacity="0.35"/>')
    z.guardar()
    return _a(n)


def berenjena(n="berenjena"):
    w, h = 460, 820
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 230, 795, 160, 16, op=0.3)
    z(f'<path d="M230 170 Q360 200 380 430 Q400 700 230 770 Q60 700 80 430 Q100 200 230 170 Z" fill="{z.rad((170, 350), 460, [(0, "#a86ad0"), (0.45, "#4a1a6a"), (1, "#1a0626")])}"/>',
      '<path d="M140 320 Q130 450 160 600" stroke="#ffffff" stroke-width="18" fill="none" opacity="0.4" stroke-linecap="round"/>',
      '<path d="M130 210 Q230 120 330 210 Q300 250 280 230 Q250 270 230 230 Q200 270 180 230 Q160 250 130 210 Z" fill="#3a8a2a" stroke="#1e5a14" stroke-width="5"/>',
      '<path d="M230 150 L230 60" stroke="#3a7a1a" stroke-width="22" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def sandia_corte(n="sandia_corte"):
    """Tajada de sandía: corteza verde, carne roja y semillas negras."""
    w, h = 820, 480
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 410, 455, 330, 18, op=0.3)
    z('<path d="M40 60 L780 60 Q760 420 410 440 Q60 420 40 60 Z" fill="#2a7a1a"/>',
      '<path d="M64 60 L756 60 Q736 400 410 416 Q84 400 64 60 Z" fill="#d8f0b0"/>',
      f'<path d="M84 60 L736 60 Q716 380 410 394 Q104 380 84 60 Z" fill="{z.lin((0, 60), (0, 390), [(0, "#ff5a5a"), (1, "#d8141e")])}"/>')
    r = random.Random(8)
    for _ in range(18):
        x, y = r.uniform(170, 650), r.uniform(110, 300)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="8" ry="13" fill="#141008" transform="rotate({r.uniform(-30, 30):.0f} {F(x)} {F(y)})"/>')
    z('<path d="M40 60 L780 60" stroke="#ffffff" stroke-width="6" opacity="0.4"/>')
    z.guardar()
    return _a(n)


def frambuesa(n="frambuesa"):
    """Frambuesa: un montón de frutitos redondos pegados (drupas), cada uno con su brillo."""
    w, h = 520, 600
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 260, 575, 170, 16, op=0.3)
    r = random.Random(6)
    for fila in range(7):
        y = 150 + fila * 58
        ancho = 170 - abs(fila - 2.6) * 30
        nk = max(2, int(ancho / 32))
        for k in range(nk + 1):
            x = 260 - ancho + k * (2 * ancho / max(1, nk)) + (fila % 2) * 14
            z(f'<circle cx="{F(x)}" cy="{F(y + r.uniform(-4, 4))}" r="34" fill="{z.rad((x - 10, y - 12), 44, [(0, "#ff9ab0"), (0.5, "#d8204a"), (1, "#6a0418")])}"/>',
              f'<circle cx="{F(x - 10)}" cy="{F(y - 12)}" r="7" fill="#ffffff" opacity="0.6"/>')
    z('<path d="M200 120 Q260 80 320 120 Q290 140 260 130 Q230 140 200 120 Z" fill="#3a8a2a"/>')
    z.guardar()
    return _a(n)


def flor_corte(n="flor_corte", muchos=False):
    """Flor en sección: pétalos, estambres y en el centro UN ovario (o, con `muchos`, la de la fresa con muchos ovarios)."""
    w, h = 800, 820
    z = Lz(n, w, h, **SALA)
    z('<path d="M400 820 L400 600" stroke="#3a8a2a" stroke-width="26"/>',
      '<path d="M400 700 Q300 640 230 690 Q300 740 400 720 Z" fill="#4a9a2a"/>')
    for a in (-1, 1):
        z(f'<path d="M400 560 Q{400 + a * 260} 520 {400 + a * 330} 300 Q{400 + a * 200} 300 {400 + a * 90} 480 Z" fill="{z.lin((400, 0), (400 + a * 330, 0), [(0, "#ffd8e8"), (1, "#ff8ab8")])}"/>')
    z(f'<path d="M290 560 Q400 640 510 560 Q480 610 400 620 Q320 610 290 560 Z" fill="#3a9a2a"/>')
    if muchos:
        z(f'<path d="M260 560 Q400 300 540 560 Z" fill="#f8e070"/>')
        r = random.Random(2)
        for _ in range(40):
            x, y = r.uniform(300, 500), r.uniform(420, 550)
            if abs(x - 400) < (y - 380) * 0.9:
                z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="12" ry="16" fill="#8ac83a" stroke="#4a7a1a" stroke-width="3"/>',
                  f'<path d="M{F(x)} {F(y - 14)} l0 -22" stroke="#c8a020" stroke-width="3"/>')
    else:
        z(f'<ellipse cx="400" cy="510" rx="70" ry="60" fill="{z.rad((380, 490), 80, [(0, "#d8ff8a"), (1, "#4a9a1a")])}"/>',
          '<path d="M400 450 L400 290" stroke="#6ab83a" stroke-width="22" stroke-linecap="round"/>',
          '<ellipse cx="400" cy="285" rx="34" ry="20" fill="#f8e070"/>')
        for x, y in ((380, 500), (420, 520), (395, 530), (410, 490)):
            z(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="12" fill="#fff6d0"/>')
    for k in range(-3, 4):
        if k:
            x = 400 + k * 52
            z(f'<path d="M{x * 0.3 + 400 * 0.7:.0f} 540 Q{x} 420 {x} 330" stroke="#f4e8c0" stroke-width="7" fill="none"/>',
              f'<ellipse cx="{x}" cy="324" rx="16" ry="11" fill="#e8a020"/>')
    z.guardar()
    return _a(n)


# =========================================================================== 03 · el impuesto sobre la orina
def moneda_romana(n="moneda_romana"):
    """Moneda romana de plata inventada (no copia ninguna): borde irregular, perfil genérico con corona de laurel y puntos."""
    w, h = 640, 640
    z = Lz(n, w, h, **SOL)
    r = random.Random(9)
    pts = [(320 + (270 + r.uniform(-12, 10)) * math.cos(math.radians(a)), 320 + (270 + r.uniform(-12, 10)) * math.sin(math.radians(a))) for a in range(0, 360, 15)]
    d = "M" + " ".join(f"{F(x)} {F(y)}" for x, y in pts) + " Z"
    z(f'<path d="{d}" fill="{z.rad((240, 220), 380, [(0, "#ffffff"), (0.45, "#c8ccd4"), (1, "#5a5e68")])}"/>',
      f'<path d="{d}" fill="none" stroke="#3a3e48" stroke-width="8" opacity="0.6"/>',
      '<circle cx="320" cy="320" r="222" fill="none" stroke="#6a6e78" stroke-width="6" stroke-dasharray="4 14"/>')
    z('<path d="M270 520 Q262 450 282 420 Q228 400 230 320 Q228 200 330 190 Q420 190 424 280 Q426 306 446 330 L420 342 Q424 370 416 382 Q418 418 376 422 Q360 460 372 520 Z" fill="#7a7e88"/>',
      '<path d="M300 220 Q330 200 360 220" stroke="#d8dce4" stroke-width="6" fill="none"/>')
    for i in range(8):
        a = -160 + i * 20
        x, y = 328 + 110 * math.cos(math.radians(a)), 285 + 100 * math.sin(math.radians(a))
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="26" ry="10" fill="#9aa0aa" stroke="#4a4e58" stroke-width="3" transform="rotate({a + 60} {F(x)} {F(y)})"/>')
    for i in range(18):
        a = math.radians(200 + i * 8.5)
        z(f'<rect x="{F(320 + 245 * math.cos(a) - 5)}" y="{F(320 + 245 * math.sin(a) - 9)}" width="10" height="18" fill="#4a4e58" transform="rotate({math.degrees(a) + 90:.0f} {F(320 + 245 * math.cos(a))} {F(320 + 245 * math.sin(a))})"/>')
    z('<path d="M120 230 A210 210 0 0 1 250 110" stroke="#ffffff" stroke-width="18" fill="none" stroke-linecap="round" opacity="0.7"/>')
    z.guardar(textura=False)
    return _a(n)


def olor(n="olor", color="#9adf4a"):
    """Tres ondas de olor que suben."""
    z = Lz(n, 400, 560, **SALA)
    for k, x in enumerate((110, 200, 290)):
        z(f'<path d="M{x} 520 Q{x - 50} 440 {x} 360 T{x} 200 T{x} 50" stroke="{color}" stroke-width="20" fill="none" opacity="{0.9 - k * 0.15:.2f}" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def anfora(n="anfora"):
    """Ánfora/vasija de barro con dos asas."""
    w, h = 400, 820
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 200, 795, 140, 16)
    b = z.lin((60, 0), (340, 0), [(0, "#e8a870"), (0.4, "#c8743a"), (1, "#6a3414")])
    z(f'<path d="M150 60 L250 60 L240 150 Q350 200 350 420 Q345 640 230 760 L170 760 Q55 640 50 420 Q50 200 160 150 Z" fill="{b}"/>',
      '<path d="M140 60 L260 60" stroke="#6a3414" stroke-width="22" stroke-linecap="round"/>',
      '<path d="M160 120 Q80 110 90 220" stroke="#a85a28" stroke-width="22" fill="none" stroke-linecap="round"/>',
      '<path d="M240 120 Q320 110 310 220" stroke="#a85a28" stroke-width="22" fill="none" stroke-linecap="round"/>',
      '<path d="M90 380 Q200 410 310 380" stroke="#6a3414" stroke-width="6" fill="none" opacity="0.6"/>',
      '<path d="M100 300 Q95 450 150 640" stroke="#ffffff" stroke-width="16" fill="none" opacity="0.3" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def cuba(n="cuba", frente=False):
    """Tina de piedra del lavandero con agua amarillenta; `frente` es solo el borde de delante (tapa las piernas)."""
    w, h = 760, 420
    z = Lz(n, w, h, **SALA)
    pie = z.lin((0, 0), (0, 420), [(0, "#d8c8a8"), (1, "#8a7a5a")])
    if not frente:
        sombra_suelo(z, 380, 405, 330, 20)
        z(f'<ellipse cx="380" cy="120" rx="350" ry="80" fill="#8a7a5a"/>',
          f'<ellipse cx="380" cy="130" rx="320" ry="64" fill="{z.rad((330, 110), 340, [(0, "#f8e8a0"), (1, "#b89a3a")])}"/>')
        for k in range(6):
            z(f'<ellipse cx="{220 + k * 60}" cy="{120 + (k % 2) * 16}" rx="16" ry="6" fill="#ffffff" opacity="0.45"/>')
    else:
        z(f'<path d="M30 130 Q380 230 730 130 L700 380 Q380 440 60 380 Z" fill="{pie}"/>',
          '<path d="M30 130 Q380 230 730 130" stroke="#f4ecd8" stroke-width="12" fill="none"/>',
          '<path d="M120 210 L110 370 M380 230 L380 410 M640 210 L650 370" stroke="#6a5a3a" stroke-width="5" opacity="0.5"/>')
    z.guardar()
    return _a(n)


def toga_tela(n="toga_tela", sucia=False):
    """Tela de lana de una toga, colgada: limpia (blanca y brillante) o sucia (grisácea con manchas)."""
    w, h = 760, 560
    z = Lz(n, w, h, **SALA)
    z('<path d="M40 40 L720 40" stroke="#6a4a2a" stroke-width="18" stroke-linecap="round"/>')
    c = ("#c8bca0", "#9a8e74", "#6a604a") if sucia else ("#ffffff", "#ece6d8", "#b8ae98")
    z(f'<path d="M80 46 Q70 300 120 520 Q240 490 380 530 Q520 490 640 520 Q690 300 680 46 Z" fill="{z.lin((80, 0), (680, 0), [(0, c[2]), (0.3, c[0]), (0.6, c[1]), (1, c[2])])}"/>')
    for x in (200, 320, 440, 560):
        z(f'<path d="M{x} 60 Q{x - 20} 300 {x + 10} 500" stroke="{c[2]}" stroke-width="8" fill="none" opacity="0.5"/>')
    z(f'<path d="M86 470 Q380 500 674 470" stroke="#7a1a5a" stroke-width="26" fill="none" opacity="0.85"/>')
    if sucia:
        r = random.Random(2)
        for _ in range(12):
            z(f'<ellipse cx="{r.uniform(130, 630):.0f}" cy="{r.uniform(100, 440):.0f}" rx="{r.uniform(20, 50):.0f}" ry="{r.uniform(12, 30):.0f}" fill="#5a4a2a" opacity="0.35"/>')
    else:
        for x, y in ((250, 160), (470, 240), (380, 380)):
            z(f'<path d="M{x} {y - 24} L{x + 8} {y} L{x} {y + 24} L{x - 8} {y} Z M{x - 24} {y} L{x + 24} {y}" fill="#ffffff" stroke="#ffffff" stroke-width="4"/>')
    z.guardar()
    return _a(n)


def cuero(n="cuero"):
    """Piel de animal estirada en un bastidor de madera (taller de curtidor)."""
    w, h = 700, 760
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 350, 735, 280, 18)
    z('<path d="M60 40 L640 40 M60 680 L640 680 M80 20 L80 740 M620 20 L620 740" stroke="#6a4424" stroke-width="28" stroke-linecap="round"/>')
    piel = "M180 120 Q350 90 520 120 Q590 220 560 360 Q600 500 520 600 Q350 640 180 600 Q100 500 140 360 Q110 220 180 120 Z"
    z(f'<path d="{piel}" fill="{z.rad((330, 300), 330, [(0, "#e8c090"), (0.6, "#b8804a"), (1, "#6a4020")])}"/>')
    for x, y in ((180, 120), (520, 120), (560, 360), (520, 600), (180, 600), (140, 360)):
        xx = 80 if x < 350 else 620
        yy = 40 if y < 200 else (680 if y > 500 else y)
        z(f'<path d="M{x} {y} L{xx if y == 360 else x} {yy}" stroke="#d8c8a0" stroke-width="5"/>')
    z(f'<path d="{piel}" fill="none" stroke="#5a3418" stroke-width="5" opacity="0.6"/>')
    z.guardar()
    return _a(n)


def mol_amoniaco(n="mol_amoniaco"):
    """Molécula de amoníaco: un nitrógeno azul y tres hidrógenos blancos."""
    z = Lz(n, 500, 460, **SOL)
    hs = ((130, 340), (370, 340), (250, 410))
    for x, y in hs:
        z(f'<path d="M250 210 L{x} {y}" stroke="#d8dce4" stroke-width="22"/>')
    z(f'<circle cx="250" cy="200" r="120" fill="{z.rad((210, 160), 160, [(0, "#9ab8ff"), (0.6, "#2a5ad0"), (1, "#0a1a5a")])}"/>',
      '<circle cx="210" cy="160" r="26" fill="#ffffff" opacity="0.5"/>')
    for x, y in hs:
        z(f'<circle cx="{x}" cy="{y}" r="62" fill="{z.rad((x - 20, y - 20), 80, [(0, "#ffffff"), (1, "#a8aeb8")])}"/>')
    z.guardar(textura=False)
    return _a(n)


def cofre(n="cofre_vacio"):
    """Cofre del tesoro abierto y vacío (con una telaraña)."""
    w, h = 760, 640
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 380, 615, 320, 20)
    mad = z.lin((0, 0), (0, 1), [(0, "#a8743e"), (1, "#5a3414")])
    z(f'<path d="M100 140 Q380 0 660 140 L660 280 L100 280 Z" fill="#7a4a22"/>',
      f'<path d="M120 160 Q380 40 640 160 L640 270 L120 270 Z" fill="#2a1608"/>',
      f'<rect x="80" y="280" width="600" height="320" rx="14" fill="{mad}"/>',
      f'<rect x="100" y="290" width="560" height="60" fill="#1a0e06"/>',
      '<path d="M80 380 L680 380 M80 520 L680 520" stroke="#c8a040" stroke-width="20"/>',
      '<rect x="345" y="400" width="70" height="90" rx="10" fill="#c8a040"/><circle cx="380" cy="440" r="12" fill="#3a2410"/>',
      '<path d="M160 170 L250 270 M160 170 L210 270 M160 170 L180 270 M170 200 Q200 215 230 205 M175 230 Q205 248 240 238" stroke="#e8e8e8" stroke-width="3" fill="none" opacity="0.7"/>')
    z.guardar()
    return _a(n)


def espadas(n="espadas"):
    """Dos espadas cortas romanas cruzadas (guerra civil)."""
    z = Lz(n, 640, 640, **SOL)
    for a in (-45, 45):
        z(f'<g transform="rotate({a} 320 320)">',
          f'<path d="M300 40 L340 40 L350 430 L320 470 L290 430 Z" fill="{z.lin((290, 0), (350, 0), [(0, "#8a9098"), (0.5, "#f4f8fc"), (1, "#6a7078")])}"/>',
          '<rect x="250" y="470" width="140" height="30" rx="10" fill="#b8862a"/>',
          '<rect x="302" y="500" width="36" height="90" rx="8" fill="#6a3a1a"/><circle cx="320" cy="600" r="24" fill="#b8862a"/></g>')
    z.guardar(textura=False)
    return _a(n)


def vespasiana(n="vespasiana"):
    """Urinario público de calle, de hierro verde, redondo y con tejadillo (genérico, sin marcas)."""
    w, h = 560, 960
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 280, 940, 230, 18)
    v = z.lin((60, 0), (500, 0), [(0, "#1a3a2a"), (0.35, "#4a8a5a"), (1, "#0e2418")])
    z('<path d="M120 260 L120 120 Q280 30 440 120 L440 260" fill="#2a5a3a"/>',
      '<path d="M90 130 Q280 20 470 130 L470 160 Q280 60 90 160 Z" fill="#1a3a2a"/>',
      '<path d="M280 40 L280 0" stroke="#1a3a2a" stroke-width="14"/><circle cx="280" cy="0" r="14" fill="#1a3a2a"/>',
      f'<path d="M70 300 L490 300 L480 900 L80 900 Z" fill="{v}"/>',
      '<path d="M70 300 L490 300" stroke="#6ab87a" stroke-width="14"/>')
    for k in range(6):
        x = 120 + k * 64
        z(f'<rect x="{x}" y="340" width="36" height="200" rx="18" fill="#0e2418" opacity="0.7"/>')
    z('<path d="M70 600 L490 600 M70 760 L490 760" stroke="#6ab87a" stroke-width="8" opacity="0.6"/>',
      '<path d="M100 320 L106 880" stroke="#ffffff" stroke-width="12" opacity="0.25" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def bg_calle_roma(L, sem=1303, tarde=False):
    """Calle de la Roma antigua: casas de ladrillo y estuco con tejas, pórtico con columnas y suelo de losas."""
    w, h = L.w, L.h
    ys = 1380
    cielo = ((0, "#ff9a5a"), (0.6, "#ffd8a0"), (1, "#ffe8c0")) if tarde else ((0, "#5ab0f0"), (0.7, "#bfe6ff"), (1, "#f0f6fa"))
    L.add(L.rect(L.lg(*cielo), h=ys))
    L.add(L.luz(800, 300, 400, 300, "#fff6d0", 0.5))
    r = random.Random(sem)
    # casas del fondo
    for k, (x0, x1, top, col) in enumerate(((-40, 300, 520, "#e0a070"), (280, 620, 430, "#f0d0a0"), (600, 1120, 560, "#d88a5a"))):
        L.add(f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{ys - top}" fill="{col}"/>',
              f'<path d="M{x0 - 30} {top} L{(x0 + x1) / 2:.0f} {top - 90} L{x1 + 30} {top} Z" fill="#a84a2a"/>',
              f'<path d="M{x0 - 30} {top} L{x1 + 30} {top}" stroke="#7a2a14" stroke-width="12"/>')
        for j in range(3):
            wx = x0 + 60 + j * (x1 - x0 - 120) / 2
            L.add(f'<rect x="{wx - 28:.0f}" y="{top + 90}" width="56" height="90" fill="#3a2010" opacity="0.8"/>')
        L.add(f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{ys - top}" fill="#000000" opacity="{0.05 * k:.2f}"/>')
    # pórtico
    L.add('<rect x="0" y="830" width="1080" height="60" fill="#f4ecd8"/><rect x="0" y="880" width="1080" height="20" fill="#c8b890"/>')
    for x in (60, 300, 540, 780, 1020):
        L.add(f'<rect x="{x - 34}" y="900" width="68" height="480" fill="{L.lg((0, "#c8b890"), (0.4, "#fffaf0"), (1, "#a89870"), x2=1, y2=0)}"/>',
              f'<rect x="{x - 50}" y="900" width="100" height="26" fill="#e8dcc0"/><rect x="{x - 50}" y="1356" width="100" height="26" fill="#e8dcc0"/>')
    L.add(f'<rect x="0" y="900" width="1080" height="480" fill="#3a2010" opacity="0.15"/>')
    # suelo de losas
    L.add(L.rect(L.lg((0, "#b8a48a"), (1, "#6a5a48")), y=ys, h=h - ys))
    for j in range(9):
        y = ys + 20 + j * (j + 4) * 8
        L.add(f'<path d="M0 {y} L{w} {y}" stroke="#4a3a2a" stroke-width="4" opacity="0.5"/>')
        for i in range(-2, 9):
            x = i * 160 + (j % 2) * 80 + (i - 3) * j * 6
            L.add(f'<path d="M{x} {y} L{x + (i - 3) * 14} {y + (j + 5) * 8}" stroke="#4a3a2a" stroke-width="3" opacity="0.4"/>')
    L.add(L.bruma(ys - 40, 80, "#fff0d0", 0.25))
    return {}


def bg_taller_roma(L, sem=1304):
    """Taller de lavandero (fullonica): pared de estuco con arcos, luz de una ventana alta, suelo de piedra."""
    w, h = L.w, L.h
    ys = 1400
    L.add(L.rect(L.lg((0, "#8a5a3a"), (1, "#c89a6a")), h=ys))
    for x in (180, 540, 900):
        L.add(f'<path d="M{x - 150} {ys} L{x - 150} 760 Q{x} 560 {x + 150} 760 L{x + 150} {ys} Z" fill="#4a2a18" opacity="0.55"/>')
    L.add('<rect x="460" y="200" width="160" height="220" rx="80" fill="#fff4d0"/>')
    L.add(f'<path d="M460 300 L220 {ys} L900 {ys} L620 300 Z" fill="#fff4d0" opacity="0.12"/>')
    L.add(L.rect(L.lg((0, "#8a7a62"), (1, "#4a3e30")), y=ys, h=h - ys))
    for j in range(7):
        L.add(f'<path d="M0 {ys + 30 + j * j * 10} L{w} {ys + 30 + j * j * 10}" stroke="#2a2018" stroke-width="4" opacity="0.4"/>')
    L.add(L.polvo(40, 300, 300, 800, ys, "#fff4d0", 2.4, 0.5, sem))
    return {}


VESP = _pj(nombre="vesp", peinado="calvo", pelo="#8a847a", top=mat("#ece6d8", "#ffffff", "#b8ae98"), prenda="abrigo",
           pant=mat("#ece6d8"), edad=62, piel=PIEL2, iris="#4a3020")
TITO = _pj(nombre="tito", peinado="corto", pelo="#2a1a10", top=mat("#ece6d8", "#ffffff", "#b8ae98"), prenda="abrigo",
           pant=mat("#ece6d8"), edad=30, piel=PIEL2, iris="#3a2414")
LAV = _pj(nombre="lav", peinado="corto", pelo="#3a2414", top=mat("#c8b890", "#e8dcc0", "#8a7a58"), prenda="camiseta", manga="corta",
          pant=mat("#c8b890"), edad=28, piel=PIEL2, calzado="zapato", bota=mat("#6a4a2a"))
CURT = _pj(nombre="curt", peinado="corto", pelo="#4a3020", barba="#4a3020", top=mat("#8a5a3a", "#b07a50", "#4a2a14"), prenda="camiseta", manga="corta",
           pant=mat("#6a4a2a"), edad=40, piel=PIEL2, calzado="zapato", bota=mat("#4a3020"))


def _toga(cx, y0, ancho, alto, gid="tg", purpura=True):
    """Toga blanca de lana en diagonal sobre el hombro izquierdo, con franja púrpura."""
    a = ancho / 2
    s = (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#b8ae98"/>'
         f'<stop offset="0.4" stop-color="#ffffff"/><stop offset="1" stop-color="#c8bea8"/></linearGradient></defs>'
         f'<path d="M{F(cx - a)} {F(y0 + alto)} L{F(cx - a * 0.9)} {F(y0 + alto * 0.1)} Q{F(cx - a * 0.4)} {F(y0 - alto * 0.05)} {F(cx - a * 0.1)} {F(y0 + alto * 0.05)} '
         f'L{F(cx + a)} {F(y0 + alto)} Z" fill="url(#{gid})"/>')
    for k in range(4):
        x = cx - a * 0.75 + k * a * 0.32
        s += f'<path d="M{F(x)} {F(y0 + alto * 0.12)} Q{F(x + a * 0.25)} {F(y0 + alto * 0.5)} {F(x + a * 0.55)} {F(y0 + alto)}" stroke="#a89e88" stroke-width="{F(ancho * 0.012)}" fill="none" opacity="0.7"/>'
    if purpura:
        s += f'<path d="M{F(cx - a * 0.1)} {F(y0 + alto * 0.05)} L{F(cx + a)} {F(y0 + alto)}" stroke="#6a1a5a" stroke-width="{F(ancho * 0.05)}" opacity="0.9"/>'
    return s


def _laurel(cx, cy, rx, ry, gid="lau"):
    s = ""
    for lado in (-1, 1):
        for i in range(8):
            a = math.radians(200 + i * 17) if lado < 0 else math.radians(-20 - i * 17)
            x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
            rot = math.degrees(a) + (90 if lado < 0 else -90)
            s += (f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(rx * 0.16)}" ry="{F(rx * 0.06)}" fill="#4a8a2a" stroke="#1e4a10" stroke-width="3" '
                  f'transform="rotate({rot:.0f} {F(x)} {F(y)})"/>')
    return s


def bg_paris(L, sem=1305):
    """Acera de una ciudad europea con árboles y edificios de piedra claros (para el urinario de calle)."""
    w, h = L.w, L.h
    ys = 1440
    L.add(L.rect(L.lg((0, "#8ab8e0"), (1, "#e0eef6")), h=ys))
    for x0, x1, top in ((-40, 380, 380), (360, 760, 300), (740, 1120, 420)):
        L.add(f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{ys - top}" fill="#e8dcc4"/>',
              f'<rect x="{x0}" y="{top - 60}" width="{x1 - x0}" height="70" fill="#5a6a7a"/>')
        for fy in range(top + 60, ys - 200, 170):
            for k in range(3):
                wx = x0 + 50 + k * (x1 - x0 - 100) / 2
                L.add(f'<rect x="{wx - 30:.0f}" y="{fy}" width="60" height="110" fill="#4a5a6a"/><rect x="{wx - 40:.0f}" y="{fy + 110}" width="80" height="10" fill="#2a2a2a"/>')
    L.add(L.rect(L.lg((0, "#9a9a9a"), (1, "#5a5a5a")), y=ys, h=h - ys))
    L.add(f'<rect x="0" y="{ys}" width="{w}" height="20" fill="#c8c8c8"/>')
    for x in (120, 960):
        L.add(f'<rect x="{x - 14}" y="900" width="28" height="{ys - 900}" fill="#4a3a2a"/>',
              f'<ellipse cx="{x}" cy="820" rx="190" ry="170" fill="#4a8a3a" opacity="0.95"/><ellipse cx="{x - 50}" cy="770" rx="90" ry="70" fill="#7ab85a" opacity="0.8"/>')
    return {}


# =========================================================================== GENERAR
def generar(dirsvg):
    T02.generar(dirsvg)
    ilus.OUT = dirsvg
    # 01
    T02.planeta("hd189", "#9ae0ff", "#1f6ae0", "#06103a"); dianoche()
    T02.planeta("jupiter", "#f8e4c0", "#d0985a", "#5a3418")
    tierra_azul(); gota_vidrio("gota_vidrio"); gota_vidrio("gota_vidrio_larga", 1.5); grano_silicato(); nube_silicato(); hubble(); maleta()
    # 02
    fresa(); fresa_corte(); aquenio_zoom(); platano(); platano_corte(); platano_corte("platano_salvaje", True)
    uvas(); tomate(); kiwi_corte(); berenjena(); sandia_corte(); frambuesa(); flor_corte(); flor_corte("flor_fresa", True)
    # 03
    moneda_romana(); olor(); anfora(); cuba("cuba"); cuba("cuba_frente", True); toga_tela(); toga_tela("toga_sucia", True)
    cuero(); mol_amoniaco(); cofre(); espadas(); vespasiana()
    _a(busto("vesp_cara0", VESP, "neutra", luz=SALA)); _a(busto("vesp_sonrie0", VESP, "sonrisa", luz=SALA))
    _a(busto("tito_asco0", TITO, "entrecierra", luz=SALA)); _a(busto("tito_huele0", TITO, "concentrada", luz=SALA))
    _a(busto("tito_sorpresa0", TITO, "sorpresa", luz=SALA))
    toga_b = _toga(450, 700, 620, 200)
    _encima("vesp_cara0", "vesp_cara", toga_b + _laurel(450, 330, 190, 150))
    _encima("vesp_sonrie0", "vesp_sonrie", toga_b.replace('id="tg"', 'id="tg2"').replace("url(#tg)", "url(#tg2)") + _laurel(450, 330, 190, 150))
    for i, nm in enumerate(("tito_asco", "tito_huele", "tito_sorpresa")):
        _encima(nm + "0", nm, _toga(450, 700, 620, 200, f"tgt{i}", purpura=False))
    T25.p_de_pie("lavandero", LAV, 1, "concentrada", 0, luz=SALA)
    T25.p_de_pie("curtidor", CURT, 0, "neutra", 0, luz=SALA)
    fondos = ((bg_hd189, {}, "bg_hd189"), (bg_calle_roma, {}, "bg_calle_roma"), (bg_calle_roma, {"tarde": True}, "bg_calle_roma_tarde"),
              (bg_taller_roma, {}, "bg_taller_roma"), (bg_paris, {}, "bg_paris"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9300 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
