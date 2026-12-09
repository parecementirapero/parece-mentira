"""Ilustraciones del lote 2026-12-09-banco-m (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12)
y añade solo las piezas nuevas: 01 el kétchup que se vendía como medicina · 02 el chicle que no se queda siete años
· 03 la Sagrada Familia (dibujo propio y simplificado de la basílica; arquitecto genérico, no es un retrato).
Uso: python3 ilus_1209m.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, _pj, mat, F, sombra_suelo, PIEL2, PIEL3, PIEL4, mix  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T03 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T03)
T25 = T03.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
CALIDA = dict(luz=(-0.7, -0.6), rim="#ffd8a0")
CUERPO = dict(luz=(-0.5, -0.8), rim="#ffd0d8")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _blob(cx, cy, rx, ry, r, n=14, amp=0.18):
    """Contorno blando e irregular (chicle, bola, setas)."""
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        f = 1 + r.uniform(-amp, amp)
        pts.append((cx + rx * f * math.cos(a), cy + ry * f * math.sin(a)))
    d = f"M{F((pts[-1][0] + pts[0][0]) / 2)} {F((pts[-1][1] + pts[0][1]) / 2)}"
    for i in range(n):
        p, q = pts[i], pts[(i + 1) % n]
        d += f" Q{F(p[0])} {F(p[1])} {F((p[0] + q[0]) / 2)} {F((p[1] + q[1]) / 2)}"
    return d + " Z"


# =========================================================================== 01 · el kétchup medicina
def botella_ketchup(n="botella_ketchup"):
    """Botella de vidrio antigua con kétchup, tapón de corcho atado y etiqueta de papel en blanco (360×900, base abajo)."""
    w, h = 360, 900
    z = Lz(n, w, h, **CALIDA)
    sombra_suelo(z, 180, 880, 150, 18, op=0.4)
    cuerpo = "M150 60 L210 60 L212 250 Q300 330 304 430 L304 840 Q304 878 266 878 L94 878 Q56 878 56 840 L56 430 Q60 330 148 250 Z"
    cl = z.clip(cuerpo)
    z(f'<path d="{cuerpo}" fill="#5a1a10" opacity="0.35"/>',
      f'<g clip-path="{cl}"><rect x="0" y="300" width="{w}" height="600" fill="{z.lin((56, 0), (304, 0), [(0, "#e04a2a"), (0.35, "#c0281a"), (0.8, "#8a140c"), (1, "#5a0c06")])}"/>',
      '<path d="M40 300 Q180 285 320 300 L320 312 Q180 298 40 312 Z" fill="#f06a4a" opacity="0.8"/>',
      '<path d="M60 600 Q90 640 70 700 M260 560 Q290 600 280 680" stroke="#ff8a6a" stroke-width="5" fill="none" opacity="0.35"/></g>',
      f'<path d="{cuerpo}" fill="none" stroke="#f4e0d0" stroke-width="5" opacity="0.6"/>')
    # etiqueta de papel sin letras, con un tomate dibujado
    z(f'<path d="M64 520 Q180 540 296 520 L296 740 Q180 760 64 740 Z" fill="{z.lin((64, 0), (296, 0), [(0, "#fbf2dc"), (0.6, "#efe2c0"), (1, "#c8b48c")])}"/>',
      '<path d="M64 520 Q180 540 296 520" stroke="#a8885a" stroke-width="3" fill="none"/>',
      '<path d="M64 740 Q180 760 296 740" stroke="#a8885a" stroke-width="3" fill="none"/>',
      f'<circle cx="180" cy="625" r="58" fill="{z.rad((160, 605), 70, [(0, "#ff7a5a"), (0.6, "#d83a22"), (1, "#8a1a0c")])}"/>',
      '<path d="M180 570 l-22 -14 l18 4 l4 -18 l6 18 l18 -6 l-14 16 Z" fill="#3a8a2a"/>',
      '<ellipse cx="160" cy="600" rx="16" ry="9" fill="#fff" opacity="0.5"/>',
      '<path d="M100 700 L260 700 M120 716 L240 716" stroke="#a8885a" stroke-width="4" opacity="0.5"/>')
    # cuello, cordel y corcho
    z(f'<rect x="146" y="10" width="68" height="62" rx="10" fill="{z.lin((146, 0), (214, 0), [(0, "#e0b07a"), (0.5, "#c08a52"), (1, "#7a5430")])}"/>',
      '<path d="M146 30 L214 30 M146 50 L214 50" stroke="#8a6038" stroke-width="2" opacity="0.6"/>',
      '<path d="M140 92 Q180 104 220 92" stroke="#c8a878" stroke-width="7" fill="none"/>',
      '<path d="M200 98 Q230 130 214 168 M206 100 Q246 120 240 150" stroke="#c8a878" stroke-width="5" fill="none"/>')
    # brillos del vidrio
    z('<path d="M86 440 Q82 600 92 820" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.45" stroke-linecap="round"/>',
      '<path d="M168 80 L168 230" stroke="#ffffff" stroke-width="7" opacity="0.5" stroke-linecap="round"/>',
      '<path d="M280 470 Q286 620 278 800" stroke="#ffffff" stroke-width="5" fill="none" opacity="0.25"/>')
    z.guardar(textura=True)
    return _a(n)


def frasco_pildoras(n="frasco_pildoras"):
    """Frasco de boticario de vidrio ámbar con píldoras, corcho y etiqueta en blanco con un tomate (440×560, base abajo)."""
    w, h = 440, 560
    z = Lz(n, w, h, **CALIDA)
    sombra_suelo(z, 220, 540, 190, 20, op=0.4)
    cuerpo = "M120 110 L320 110 L330 150 Q400 170 400 230 L400 500 Q400 536 364 536 L76 536 Q40 536 40 500 L40 230 Q40 170 110 150 Z"
    cl = z.clip(cuerpo)
    z(f'<path d="{cuerpo}" fill="{z.lin((40, 0), (400, 0), [(0, "#d08a3a"), (0.4, "#a8601e"), (1, "#5a2e0c")])}" opacity="0.92"/>',
      f'<g clip-path="{cl}">')
    r = random.Random(21)
    for _ in range(46):
        x, y = r.uniform(60, 380), r.uniform(300, 530)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="22" fill="#6a2e14" opacity="0.9"/><circle cx="{F(x - 6)}" cy="{F(y - 7)}" r="8" fill="#c88a5a" opacity="0.6"/>')
    z('</g>', f'<path d="{cuerpo}" fill="none" stroke="#ffe0b0" stroke-width="4" opacity="0.55"/>',
      f'<rect x="96" y="250" width="248" height="150" rx="10" fill="{z.lin((96, 0), (344, 0), [(0, "#fbf2dc"), (1, "#d8c49c")])}"/>',
      '<rect x="106" y="260" width="228" height="130" rx="6" fill="none" stroke="#8a6a3a" stroke-width="3"/>',
      f'<circle cx="220" cy="318" r="40" fill="{z.rad((205, 303), 50, [(0, "#ff7a5a"), (0.6, "#d83a22"), (1, "#8a1a0c")])}"/>',
      '<path d="M220 280 l-16 -10 l13 3 l3 -13 l4 13 l13 -4 l-10 11 Z" fill="#3a8a2a"/>',
      '<path d="M150 372 L290 372" stroke="#8a6a3a" stroke-width="4" opacity="0.6"/>',
      f'<rect x="130" y="40" width="180" height="84" rx="14" fill="{z.lin((130, 0), (310, 0), [(0, "#e0b07a"), (0.5, "#c08a52"), (1, "#7a5430")])}"/>',
      '<path d="M70 220 Q62 360 74 500" stroke="#fff4dc" stroke-width="12" fill="none" opacity="0.45" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def pildora(n="pildora"):
    """Una píldora redonda de tomate, de cerca (240×240)."""
    z = Lz(n, 240, 240, **CALIDA)
    sombra_suelo(z, 120, 214, 90, 14, op=0.35)
    z(f'<circle cx="120" cy="112" r="92" fill="{z.rad((92, 82), 120, [(0, "#d88a5a"), (0.45, "#a8461e"), (0.85, "#6a2410"), (1, "#3a1206")])}"/>',
      '<path d="M40 104 Q120 126 200 104" stroke="#4a1a08" stroke-width="6" fill="none" opacity="0.6"/>',
      '<ellipse cx="88" cy="70" rx="30" ry="16" fill="#ffe0c0" opacity="0.55" transform="rotate(-25 88 70)"/>')
    z.guardar(textura=True)
    return _a(n)


def pildora_rota(n="pildora_rota"):
    """La píldora partida en dos: por dentro, polvo gris y blanco (ni rastro de tomate). 520×300."""
    z = Lz(n, 520, 300, **CALIDA)
    sombra_suelo(z, 260, 270, 230, 18, op=0.35)
    for cx, rot in ((150, -14), (370, 14)):
        z(f'<g transform="rotate({rot} {cx} 150)">',
          f'<path d="M{cx - 100} 150 A100 100 0 0 1 {cx + 100} 150 Z" fill="{z.rad((cx - 30, 80), 140, [(0, "#d88a5a"), (0.6, "#a8461e"), (1, "#4a1608")])}"' + ("" if cx < 200 else ' transform="rotate(180 370 150)"') + "/>",
          f'<ellipse cx="{cx}" cy="150" rx="100" ry="30" fill="{z.rad((cx, 150), 100, [(0, "#f4f0e6"), (0.7, "#c8c2b4"), (1, "#8a8478")])}"/>')
        r = random.Random(cx)
        for _ in range(26):
            x, y = cx + r.uniform(-80, 80), 150 + r.uniform(-20, 20)
            z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(2, 5))}" fill="#7a746a" opacity="0.5"/>')
        z('</g>')
    r = random.Random(4)
    for _ in range(30):
        x, y = r.uniform(200, 320), r.uniform(150, 260)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(1.5, 4))}" fill="#e8e2d6" opacity="0.8"/>')
    z.guardar(textura=True)
    return _a(n)


def setas(n="setas"):
    """Tres setas de campo con sombrero marrón (600×440, base abajo)."""
    z = Lz(n, 600, 440, **CALIDA)
    sombra_suelo(z, 300, 420, 260, 22, op=0.4)
    for x, s, rot in ((170, 0.9, -10), (420, 0.8, 12), (300, 1.1, 0)):
        pie = f"M{x - 28 * s} 420 Q{x - 34 * s} {420 - 120 * s} {x - 22 * s} {420 - 190 * s} L{x + 22 * s} {420 - 190 * s} Q{x + 34 * s} {420 - 120 * s} {x + 28 * s} 420 Z"
        z(f'<g transform="rotate({rot} {x} 420)"><path d="{pie}" fill="{z.lin((x - 30 * s, 0), (x + 30 * s, 0), [(0, "#fbf4e6"), (1, "#c8b89a")])}"/>',
          f'<path d="M{x - 130 * s} {420 - 180 * s} Q{x - 120 * s} {420 - 330 * s} {x} {420 - 340 * s} Q{x + 120 * s} {420 - 330 * s} {x + 130 * s} {420 - 180 * s} Q{x} {420 - 200 * s} {x - 130 * s} {420 - 180 * s} Z" '
          f'fill="{z.lin((x - 130 * s, 0), (x + 130 * s, 0), [(0, "#c08a5a"), (0.45, "#8a5a32"), (1, "#4a2e18")])}"/>',
          f'<path d="M{x - 120 * s} {420 - 182 * s} Q{x} {420 - 160 * s} {x + 120 * s} {420 - 182 * s}" stroke="#e8d8bc" stroke-width="{F(8 * s)}" fill="none" opacity="0.8"/>',
          f'<ellipse cx="{x - 40 * s}" cy="{420 - 300 * s}" rx="{F(40 * s)}" ry="{F(14 * s)}" fill="#f0d0a8" opacity="0.45"/></g>')
    z.guardar(textura=True)
    return _a(n)


def cuenco_salsa(n="cuenco_salsa"):
    """Cuenco de barro con salsa oscura de pescado fermentado y una cola de pez asomando (560×360, base abajo)."""
    z = Lz(n, 560, 360, **CALIDA)
    sombra_suelo(z, 280, 340, 240, 20, op=0.4)
    z(f'<path d="M50 150 Q60 330 280 336 Q500 330 510 150 Z" fill="{z.lin((50, 0), (510, 0), [(0, "#d88a5a"), (0.5, "#b0602e"), (1, "#5a2e14")])}"/>',
      f'<ellipse cx="280" cy="150" rx="230" ry="56" fill="#7a3e1a"/>',
      f'<ellipse cx="280" cy="156" rx="212" ry="46" fill="{z.rad((240, 140), 220, [(0, "#8a5a2a"), (0.7, "#4a2a10"), (1, "#2a1606")])}"/>',
      '<path d="M380 150 L440 80 L470 110 L452 60 L410 90 Z" fill="#b8a070"/>',
      '<path d="M380 150 L440 80" stroke="#8a7048" stroke-width="4"/>',
      '<ellipse cx="220" cy="146" rx="60" ry="10" fill="#c89a5a" opacity="0.45"/>',
      '<path d="M90 190 Q120 290 220 314" stroke="#f0b080" stroke-width="10" fill="none" opacity="0.4" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def lupa(n="lupa"):
    """Lupa con mango de madera (520×520), el cristal arriba a la izquierda."""
    z = Lz(n, 520, 520, **SALA)
    z('<path d="M300 300 L470 470" stroke="#3a2414" stroke-width="56" stroke-linecap="round"/>',
      '<path d="M300 300 L470 470" stroke="#8a5a32" stroke-width="40" stroke-linecap="round"/>',
      '<path d="M310 300 L460 450" stroke="#c08a5a" stroke-width="10" stroke-linecap="round" opacity="0.7"/>',
      f'<circle cx="200" cy="200" r="160" fill="{z.lin((60, 60), (340, 340), [(0, "#f0d070"), (0.5, "#b8902a"), (1, "#6a4a10")])}"/>',
      f'<circle cx="200" cy="200" r="134" fill="{z.rad((160, 160), 180, [(0, "#eaf6ff", 0.55), (0.7, "#a8d0f0", 0.35), (1, "#5a8ab0", 0.5)])}"/>',
      '<path d="M110 150 Q140 90 210 80" stroke="#ffffff" stroke-width="16" fill="none" opacity="0.7" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def anuncio(n="anuncio"):
    """Cartel de 1838 en papel viejo, sin letras: un tomate radiante y píldoras (620×820)."""
    z = Lz(n, 620, 820, **CALIDA)
    z(f'<path d="M20 30 L600 14 L604 800 L16 806 Z" fill="{z.lin((0, 0), (620, 820), [(0, "#f6e8c8"), (0.6, "#e8d4a8"), (1, "#c8ac78")])}"/>',
      '<path d="M40 50 L580 38 L582 780 L38 786 Z" fill="none" stroke="#6a4a2a" stroke-width="5"/>',
      '<path d="M90 100 L530 96 M120 150 L500 146" stroke="#3a2414" stroke-width="22" opacity="0.85"/>')
    for k in range(16):
        a = math.radians(k * 22.5)
        z(f'<path d="M{F(310 + 110 * math.cos(a))} {F(360 + 110 * math.sin(a))} L{F(310 + 190 * math.cos(a))} {F(360 + 190 * math.sin(a))}" stroke="#a8461e" stroke-width="6" opacity="0.6"/>')
    z(f'<circle cx="310" cy="360" r="96" fill="{z.rad((285, 335), 110, [(0, "#ff7a5a"), (0.6, "#c8301a"), (1, "#7a1408")])}"/>',
      '<path d="M310 266 l-30 -18 l24 5 l6 -24 l8 24 l24 -8 l-20 22 Z" fill="#3a7a2a"/>')
    for x in (190, 310, 430):
        z(f'<circle cx="{x}" cy="600" r="34" fill="#7a2e14"/><circle cx="{x - 10}" cy="590" r="10" fill="#d89a6a" opacity="0.6"/>')
    z('<path d="M110 680 L510 676 M140 720 L480 716 M180 750 L440 748" stroke="#3a2414" stroke-width="9" opacity="0.6"/>')
    r = random.Random(8)
    for _ in range(30):
        z(f'<circle cx="{F(r.uniform(30, 590))}" cy="{F(r.uniform(30, 790))}" r="{F(r.uniform(3, 12))}" fill="#a07840" opacity="0.18"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_botica(L, sem=1251):
    """Botica de 1830: estanterías de madera con frascos de colores, mostrador y luz cálida de ventana; suelo a y≈1480."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#3a2416"), (0.5, "#5a3a22"), (1, "#2a1a10"))))
    L.add(L.luz(260, 500, 520, 700, "#ffcf8a", 0.55))
    for y0 in (430, 690, 950):   # baldas
        L.add(f'<rect x="-10" y="{y0 + 200}" width="{w + 20}" height="26" fill="#7a4a26"/><rect x="-10" y="{y0 + 226}" width="{w + 20}" height="10" fill="#2a160a" opacity="0.7"/>')
        x = 20
        while x < w - 40:
            fw = r.uniform(60, 110)
            fh = r.uniform(110, 180)
            col = r.choice(("#4a7a9a", "#8a3a2a", "#c08a3a", "#3a6a4a", "#d8c8a8", "#6a4a7a", "#a85a2a"))
            yb = y0 + 200
            L.add(f'<path d="M{x:.0f} {yb} L{x:.0f} {yb - fh + 30:.0f} Q{x + fw / 2:.0f} {yb - fh:.0f} {x + fw:.0f} {yb - fh + 30:.0f} L{x + fw:.0f} {yb} Z" fill="{col}" opacity="0.92"/>',
                  f'<rect x="{x + fw * 0.3:.0f}" y="{yb - fh - 14:.0f}" width="{fw * 0.4:.0f}" height="22" rx="4" fill="#c09060"/>',
                  f'<rect x="{x + 10:.0f}" y="{yb - fh * 0.6:.0f}" width="{fw - 20:.0f}" height="{fh * 0.3:.0f}" fill="#f2e6c8" opacity="0.85"/>',
                  f'<path d="M{x + 10:.0f} {yb - fh + 40:.0f} L{x + 10:.0f} {yb - 10}" stroke="#ffffff" stroke-width="5" opacity="0.35"/>')
            x += fw + r.uniform(8, 24)
    L.add(L.bruma(900, 900, "#ffcf8a", 0.12))
    # mostrador
    L.add(f'<rect x="-10" y="1240" width="{w + 20}" height="60" fill="#9a6034"/><rect x="-10" y="1300" width="{w + 20}" height="180" fill="{L.lg((0, "#6a3e1e"), (1, "#3a2010"))}"/>')
    for x in range(40, w, 180):
        L.add(f'<rect x="{x}" y="1320" width="140" height="140" fill="none" stroke="#2a1608" stroke-width="5" opacity="0.6"/>')
    L.add(f'<rect x="0" y="1480" width="{w}" height="{h - 1480}" fill="{L.lg((0, "#5a3a22"), (1, "#24160c"))}"/>')
    for k in range(12):
        L.add(f'<path d="M{k * 100 - 40} 1480 L{k * 160 - 400} {h}" stroke="#2a1608" stroke-width="4" opacity="0.5"/>')
    L.add(L.oscuridad(540, 960, 900, 1300, "#07090f", 0.55, 0.0, 0.6) if hasattr(L, "oscuridad") else "")
    L.add(L.polvo(60, 0, 300, w, 1400, "#ffe0a8", 2.2, 0.5, sem))
    return {}


DOC = _pj(nombre="doc1834", peinado="peinado60", pelo="#3a2416", top=mat("#3a2a20", "#6a4e3c", "#1a120c"), prenda="chaqueta",
          pant=mat("#5a5048", "#7e7266", "#2e2924"), calzado="zapato", bota=mat("#1e1610"), edad=33, piel=PIEL4, iris="#4a3a2a")
VEND_A = _pj(nombre="venda", peinado="calvo", pelo="#6a5a4a", barba="#6a5a4a", top=mat("#2f4a3a", "#4f7a5e", "#16241c"), prenda="chaqueta",
             pant=mat("#4a4038", "#6e6052", "#2a241e"), calzado="zapato", bota=mat("#1e1610"), edad=50, piel=PIEL2)
VEND_B = _pj(nombre="vendb", peinado="corto", pelo="#1e140c", top=mat("#6a2430", "#a04a58", "#3a1016"), prenda="chaqueta",
             pant=mat("#3a3a44", "#5a5a66", "#1e1e24"), calzado="zapato", bota=mat("#1e1610"), edad=38, piel=PIEL4, barba="#1e140c")


# =========================================================================== 02 · el chicle
def chicle(n="chicle", base=False):
    """Chicle mascado (420×320): rosa con pliegues y marcas de dientes; base=True, la goma base gris que queda sin digerir."""
    z = Lz(n, 420, 320, **SOL)
    r = random.Random(31)
    c0, c1, c2 = ("#ff9ac8", "#e0569a", "#9a2a64") if not base else ("#e8e6e0", "#b0aca4", "#6a665e")
    d = _blob(210, 160, 170, 120, r, 16, 0.14)
    sombra_suelo(z, 210, 290, 170, 18, op=0.3)
    z(f'<path d="{d}" fill="{z.rad((170, 120), 220, [(0, c0), (0.6, c1), (1, c2)])}"/>')
    for k in range(5):
        x0 = 90 + k * 55
        z(f'<path d="M{x0} {110 + r.uniform(-10, 10):.0f} Q{x0 + 30} {150 + r.uniform(-20, 20):.0f} {x0 + 10} {210 + r.uniform(-10, 10):.0f}" stroke="{c2}" stroke-width="6" fill="none" opacity="0.4" stroke-linecap="round"/>')
    for k in range(4):
        z(f'<ellipse cx="{140 + k * 45}" cy="{92 + (k % 2) * 6}" rx="14" ry="8" fill="{c2}" opacity="0.35"/>')
    z(f'<ellipse cx="150" cy="104" rx="56" ry="18" fill="#ffffff" opacity="0.45" transform="rotate(-12 150 104)"/>')
    z.guardar(textura=True)
    return _a(n)


def bola_chicle(n="bola_chicle"):
    """La bola de chicles pegados (620×560): una masa rosa y gris, apelmazada."""
    z = Lz(n, 620, 560, **CUERPO)
    r = random.Random(33)
    z(f'<path d="{_blob(310, 280, 270, 230, r, 18, 0.12)}" fill="{z.rad((250, 220), 330, [(0, "#f0a0c0"), (0.6, "#b0607e"), (1, "#5a2a3a")])}"/>')
    for _ in range(14):
        x, y = r.uniform(120, 500), r.uniform(120, 440)
        rr = r.uniform(40, 80)
        col = r.choice(("#ff9ac8", "#e0569a", "#c8c4bc", "#f2b0d0"))
        z(f'<path d="{_blob(x, y, rr, rr * 0.7, r, 10, 0.2)}" fill="{col}" opacity="0.75"/>')
    z('<ellipse cx="220" cy="160" rx="80" ry="26" fill="#ffffff" opacity="0.35" transform="rotate(-20 220 160)"/>',
      f'<path d="{_blob(310, 280, 270, 230, random.Random(33), 18, 0.12)}" fill="{z.rad((310, 280), 300, [(0.6, "#000000", 0), (1, "#2a0a14", 0.5)])}"/>')
    z.guardar(textura=True)
    return _a(n)


# El tubo digestivo de `cuerpo_tubo` (lienzo 900×1500): puntos por los que pasa el chicle (boca → esófago → estómago →
# intestino delgado → intestino grueso → salida). Los usa gen_02 para mover el chicle por dentro.
TUBO = [(450, 40), (452, 200), (448, 360), (440, 470), (400, 560), (380, 620), (470, 660), (560, 640), (600, 600),
        (580, 720), (470, 760), (360, 780), (330, 860), (420, 890), (540, 880), (600, 940), (520, 1000), (400, 1000),
        (330, 1060), (420, 1110), (560, 1100), (690, 1060), (700, 900), (690, 760), (600, 720)]
TUBO_GRUESO = [(240, 1200), (210, 1050), (210, 820), (240, 720), (450, 700), (660, 720), (690, 820), (690, 1060), (640, 1200), (500, 1260), (450, 1330), (450, 1460)]


def _camino(pts):
    d = f"M{pts[0][0]} {pts[0][1]}"
    for i in range(1, len(pts) - 1):
        p, q = pts[i], pts[i + 1]
        d += f" Q{p[0]} {p[1]} {(p[0] + q[0]) / 2} {(p[1] + q[1]) / 2}"
    return d + f" L{pts[-1][0]} {pts[-1][1]}"


def cuerpo_tubo(n="cuerpo_tubo"):
    """Torso en sección, de frente (900×1500): esófago, estómago, intestino delgado enrollado y el grueso como un marco."""
    w, h = 900, 1500
    z = Lz(n, w, h, **CUERPO)
    sil = ("M380 0 L520 0 L530 120 Q700 150 780 260 Q820 420 800 700 Q790 900 820 1100 Q830 1300 760 1460 L140 1460 "
           "Q70 1300 80 1100 Q110 900 100 700 Q80 420 120 260 Q200 150 370 120 Z")
    z(f'<path d="{sil}" fill="{z.lin((80, 0), (820, 0), [(0, "#f0c8a8", 0.55), (0.5, "#e0aa88", 0.45), (1, "#a8705a", 0.6)])}"/>',
      f'<path d="{sil}" fill="none" stroke="#ffe0d0" stroke-width="6" opacity="0.6"/>')
    # intestino grueso (marco) y delgado (enrollado)
    z(f'<path d="{_camino(TUBO_GRUESO)}" stroke="#a8506a" stroke-width="92" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<path d="{_camino(TUBO_GRUESO)}" stroke="#d88aa0" stroke-width="70" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<path d="{_camino(TUBO_GRUESO)}" stroke="#ffc8d8" stroke-width="12" fill="none" stroke-dasharray="18 40" opacity="0.7"/>')
    delg = TUBO[9:22]
    z(f'<path d="{_camino(delg)}" stroke="#b0566e" stroke-width="56" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<path d="{_camino(delg)}" stroke="#f0a0b4" stroke-width="40" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<path d="{_camino(delg)}" stroke="#ffe0ea" stroke-width="8" fill="none" opacity="0.6" stroke-linecap="round"/>')
    # esófago
    z(f'<path d="{_camino(TUBO[:5])}" stroke="#a8506a" stroke-width="46" fill="none" stroke-linecap="round"/>',
      f'<path d="{_camino(TUBO[:5])}" stroke="#e88aa0" stroke-width="30" fill="none" stroke-linecap="round"/>')
    # estómago (en J)
    est = "M430 470 Q520 440 600 500 Q660 560 620 660 Q560 760 440 720 Q360 690 350 620 Q350 560 410 540 Z"
    z(f'<path d="{est}" fill="{z.rad((520, 560), 200, [(0, "#ffb0c0"), (0.6, "#e06a88"), (1, "#a03a58")])}" stroke="#8a2a48" stroke-width="8"/>',
      '<path d="M420 600 Q480 580 540 620 M430 650 Q500 640 560 670 M470 540 Q530 540 580 570" stroke="#b04060" stroke-width="5" fill="none" opacity="0.6"/>',
      '<ellipse cx="500" cy="520" rx="50" ry="16" fill="#ffffff" opacity="0.35"/>')
    z(f'<path d="{sil}" fill="{z.rad((450, 700), 600, [(0.7, "#000000", 0), (1, "#3a0a1a", 0.35)])}"/>')
    z.guardar(textura=True)
    return _a(n)


def estomago(n="estomago"):
    """Estómago en sección, grande (800×760): pared rosa, pliegues dentro, esófago arriba a la izquierda y salida abajo a la derecha.
    El hueco está hacia (400, 430)."""
    w, h = 800, 760
    z = Lz(n, w, h, **CUERPO)
    ext = "M250 40 L330 40 L340 160 Q520 120 660 230 Q780 360 700 540 Q600 720 380 700 Q170 680 120 520 Q90 380 200 280 Q250 230 250 160 Z"
    dentro = "M290 150 Q300 220 280 270 Q190 360 200 500 Q250 640 390 650 Q590 660 660 520 Q720 380 610 270 Q500 190 330 210 Q320 170 315 150 Z"
    z(f'<path d="{ext}" fill="{z.rad((380, 300), 520, [(0, "#ffb8c8"), (0.55, "#e06a88"), (1, "#8a2a48")])}"/>',
      f'<path d="{dentro}" fill="{z.rad((420, 440), 340, [(0, "#7a1a34"), (0.7, "#5a1026"), (1, "#3a0816")])}"/>')
    r = random.Random(41)
    for k in range(9):   # pliegues de la pared
        y = 280 + k * 40
        z(f'<path d="M{220 + r.uniform(-10, 10):.0f} {y} Q{420:.0f} {y + r.uniform(-30, 30):.0f} {660 - abs(k - 4) * 10:.0f} {y + r.uniform(-10, 10):.0f}" stroke="#c8506e" stroke-width="7" fill="none" opacity="0.45"/>')
    z(f'<path d="M640 600 Q720 640 760 720 L700 740 Q670 680 610 650 Z" fill="#c05070"/>',
      f'<path d="{ext}" fill="none" stroke="#ffd0dc" stroke-width="6" opacity="0.55"/>',
      '<path d="M170 380 Q160 480 210 560" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.35" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def capsula(n="capsula"):
    """Cápsula con cámara de las que se tragan para mirar por dentro (420×220), la lente a la derecha encendida."""
    z = Lz(n, 420, 220, **SOL)
    z(f'<rect x="30" y="40" width="360" height="140" rx="70" fill="{z.lin((0, 40), (0, 180), [(0, "#ffffff"), (0.4, "#d8dee6"), (1, "#7a8494")])}"/>',
      '<path d="M210 40 L210 180" stroke="#9aa4b4" stroke-width="4"/>',
      f'<path d="M320 40 A70 70 0 0 1 320 180 Z" fill="{z.rad((340, 100), 80, [(0, "#ffffe0", 0.95), (0.5, "#a8f0ff", 0.7), (1, "#3a7a9a", 0.8)])}"/>',
      '<circle cx="350" cy="110" r="18" fill="#1a2a3a"/><circle cx="345" cy="104" r="6" fill="#ffffff"/>',
      '<path d="M80 62 L300 62" stroke="#ffffff" stroke-width="10" opacity="0.7" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def azucar(n="azucar"):
    """Cristales de azúcar y sabor que se deshacen (360×300)."""
    z = Lz(n, 360, 300, **SOL)
    r = random.Random(51)
    for _ in range(26):
        x, y, s = r.uniform(30, 330), r.uniform(30, 270), r.uniform(10, 26)
        a = r.uniform(0, 90)
        z(f'<rect x="{F(x - s / 2)}" y="{F(y - s / 2)}" width="{F(s)}" height="{F(s)}" fill="#ffffff" opacity="{r.uniform(0.6, 0.95):.2f}" transform="rotate({a:.0f} {F(x)} {F(y)})"/>',
          f'<rect x="{F(x - s / 2)}" y="{F(y - s / 2)}" width="{F(s * 0.5)}" height="{F(s * 0.5)}" fill="#ffd8ec" opacity="0.6" transform="rotate({a:.0f} {F(x)} {F(y)})"/>')
    z.guardar(textura=False)
    return _a(n)


def bg_cuerpo(L, sem=1261):
    """Por dentro del cuerpo: rojo oscuro con vasos, pliegues y motas de luz (todo el lienzo)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#2a0612"), (0.5, "#5a1024"), (1, "#24040e"))))
    L.add(L.luz(540, 900, 700, 900, "#ff6a88", 0.35))
    for _ in range(14):
        x0, y0 = r.uniform(-100, w), r.uniform(0, h)
        pts = [(x0, y0)]
        for _ in range(5):
            x0 += r.uniform(-160, 160)
            y0 += r.uniform(80, 260)
            pts.append((x0, y0))
        d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
        L.add(f'<path d="{d}" stroke="#8a1a34" stroke-width="{r.uniform(6, 20):.0f}" fill="none" opacity="0.5" stroke-linejoin="round" stroke-linecap="round"/>')
    for k in range(9):
        y = 200 + k * 200
        L.add(f'<path d="M-40 {y} Q270 {y + r.uniform(-90, 90):.0f} 540 {y + r.uniform(-40, 40):.0f} T1120 {y + r.uniform(-60, 60):.0f}" stroke="#c84a6a" stroke-width="10" fill="none" opacity="0.18"/>')
    for _ in range(30):
        x, y, rr = r.uniform(0, w), r.uniform(0, h), r.uniform(10, 40)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.0f}" fill="#ff9ab0" opacity="{r.uniform(0.05, 0.18):.2f}"/>')
    L.add(L.polvo(80, 0, 0, w, h, "#ffc0d0", 2.6, 0.5, sem))
    return {}


NINO4 = _pj(nombre="nino4", peinado="nino", pelo="#3a2416", piel=PIEL2, top=mat("#3a9a6a", "#6ac89a", "#1d5a3a"), prenda="camiseta",
            manga="corta", pantalon="corto", pant=mat("#3a5a9a", "#6a8ad0", "#1d2e5a"), calzado="zapato", bota=mat("#e8e4dc", "#ffffff", "#9a968e"),
            suela="#c0392b", edad=5, iris="#4a2a1a")
MASCA = _pj(nombre="masca", fem=True, peinado="melena", pelo="#2a1a10", top=mat("#e0a92e", "#f7cf6a", "#9a6f17"), prenda="polar",
            pant=mat("#3b5274"), edad=26, piel=PIEL2, iris="#4a2a1a")


# =========================================================================== 03 · la Sagrada Familia (dibujo propio, simplificado)
PIEDRA = ("#e8d0a4", "#c8a676", "#8a6a48")     # luz, medio, sombra (piedra antigua, dorada)
PIEDRA_N = ("#f2ead8", "#d6cab2", "#9a8e78")   # piedra nueva, más clara y gris


def _torre(z, x, yb, yt, wb, cols=PIEDRA, remate="mosaico", aguj=True):
    """Campanario en huso: ancho `wb` en la base (yb), se estrecha hasta yt; remate de mosaico de colores, o 'parcial' (en obras)."""
    luz, med, som = cols
    hh = yb - yt
    wt = wb * 0.32
    d = (f"M{F(x - wb / 2)} {F(yb)} L{F(x - wb / 2)} {F(yb - hh * 0.35)} Q{F(x - wb * 0.46)} {F(yb - hh * 0.8)} {F(x - wt / 2)} {F(yt + hh * 0.08)} "
         f"Q{F(x)} {F(yt - wb * 0.1)} {F(x + wt / 2)} {F(yt + hh * 0.08)} Q{F(x + wb * 0.46)} {F(yb - hh * 0.8)} {F(x + wb / 2)} {F(yb - hh * 0.35)} L{F(x + wb / 2)} {F(yb)} Z")
    z(f'<path d="{d}" fill="{z.lin((x - wb / 2, 0), (x + wb / 2, 0), [(0, luz), (0.45, med), (1, som)])}"/>')
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">')
    if aguj:   # ventanas en ranura, en espiral
        k = 0
        y = yb - 30
        while y > yt + hh * 0.18:
            fr = (y - yt) / hh
            ww = wb * (0.32 + 0.68 * min(1, fr * 1.4))
            for j in (-1, 0, 1):
                xx = x + j * ww * 0.25 + (k % 2) * ww * 0.06
                z(f'<rect x="{F(xx - ww * 0.04)}" y="{F(y - 26 * (0.6 + fr))}" width="{F(ww * 0.08)}" height="{F(22 * (0.6 + fr))}" rx="{F(ww * 0.04)}" fill="#3a2414" opacity="0.75"/>')
            y -= 34 * (0.6 + fr)
            k += 1
    z(f'<rect x="{F(x - wb / 2)}" y="{F(yt - 20)}" width="{F(wb * 0.22)}" height="{F(hh + 40)}" fill="#ffffff" opacity="0.15"/></g>')
    if remate == "mosaico":
        r = wt * 0.75
        cy = yt + hh * 0.02
        z(f'<path d="M{F(x - r)} {F(cy + r * 0.6)} Q{F(x)} {F(cy - r * 2.6)} {F(x + r)} {F(cy + r * 0.6)} Z" fill="{z.lin((x - r, 0), (x + r, 0), [(0, "#fff4d8"), (1, "#c8b48a")])}"/>',
          f'<circle cx="{F(x)}" cy="{F(cy - r * 1.6)}" r="{F(r * 0.85)}" fill="{z.rad((x - r * 0.3, cy - r * 1.9), r, [(0, "#ffffff"), (0.4, "#e8c030"), (1, "#a8301e")])}"/>',
          f'<circle cx="{F(x - r * 0.3)}" cy="{F(cy - r * 1.8)}" r="{F(r * 0.2)}" fill="#c8301e"/><circle cx="{F(x + r * 0.3)}" cy="{F(cy - r * 1.5)}" r="{F(r * 0.2)}" fill="#ffffff"/>')
    elif remate == "estrella":
        r = wt * 1.1
        cy = yt - r * 0.6
        pts = " ".join(f"{F(x + (r if k % 2 == 0 else r * 0.45) * math.cos(math.radians(k * 30 - 90)))},{F(cy + (r if k % 2 == 0 else r * 0.45) * math.sin(math.radians(k * 30 - 90)))}" for k in range(12))
        z(f'<polygon points="{pts}" fill="{z.rad((x - r * 0.3, cy - r * 0.3), r * 1.3, [(0, "#ffffff"), (0.5, "#dfe8f2"), (1, "#8aa0b8")])}"/>')
    elif remate == "parcial":   # en obras: corte recto y andamio
        z(f'<rect x="{F(x - wb * 0.55)}" y="{F(yt - 6)}" width="{F(wb * 1.1)}" height="12" fill="{som}"/>')
        for k in range(6):
            yy = yt + k * 40
            z(f'<path d="M{F(x - wb * 0.62)} {F(yy)} L{F(x + wb * 0.62)} {F(yy)}" stroke="#6a5a48" stroke-width="3" opacity="0.8"/>')
        for xx in (x - wb * 0.62, x + wb * 0.62):
            z(f'<path d="M{F(xx)} {F(yt - 30)} L{F(xx)} {F(yt + 250)}" stroke="#6a5a48" stroke-width="4" opacity="0.8"/>')


def cruz_svg(z, x, y, s):
    """Cruz de cuatro brazos de la torre de Jesucristo (cristal blanco con nervios), centrada en (x, y), brazo = s."""
    a = s * 0.34
    out = []
    for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        bx, by = x + dx * s * 0.55, y + dy * s * 0.55
        ww, hh = (a, s * 0.75) if dx == 0 else (s * 0.75, a)
        out.append(f'<rect x="{F(bx - ww / 2)}" y="{F(by - hh / 2)}" width="{F(ww)}" height="{F(hh)}" fill="{z.lin((bx - ww / 2, 0), (bx + ww / 2, 0), [(0, "#ffffff"), (0.5, "#e8eef4"), (1, "#a8b4c4")])}" stroke="#c8a64a" stroke-width="{F(s * 0.025)}"/>')
    out.append(f'<rect x="{F(x - a * 0.6)}" y="{F(y - a * 0.6)}" width="{F(a * 1.2)}" height="{F(a * 1.2)}" fill="#ffffff" stroke="#c8a64a" stroke-width="{F(s * 0.03)}"/>')
    for k in range(3):   # nervios del cristal
        yy = y - s * 0.9 + k * s * 0.18
        out.append(f'<path d="M{F(x - a / 2)} {F(yy)} L{F(x + a / 2)} {F(yy)}" stroke="#c8d4e0" stroke-width="{F(s * 0.012)}"/>')
    z(*out)


def _torre_jesus(z, x, yb, yt, wb, cruz=True, cols=PIEDRA_N):
    """La torre más alta: huso ancho con nervios, la parte alta de cerámica blanca y la cruz encima (si cruz)."""
    luz, med, som = cols
    hh = yb - yt
    wt = wb * 0.22
    d = (f"M{F(x - wb / 2)} {F(yb)} L{F(x - wb / 2)} {F(yb - hh * 0.3)} Q{F(x - wb * 0.44)} {F(yb - hh * 0.85)} {F(x - wt / 2)} {F(yt)} "
         f"L{F(x + wt / 2)} {F(yt)} Q{F(x + wb * 0.44)} {F(yb - hh * 0.85)} {F(x + wb / 2)} {F(yb - hh * 0.3)} L{F(x + wb / 2)} {F(yb)} Z")
    z(f'<path d="{d}" fill="{z.lin((x - wb / 2, 0), (x + wb / 2, 0), [(0, luz), (0.45, med), (1, som)])}"/>')
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">',
      f'<rect x="{F(x - wb)}" y="{F(yt)}" width="{F(wb * 2)}" height="{F(hh * 0.28)}" fill="{z.lin((x - wb / 2, 0), (x + wb / 2, 0), [(0, "#ffffff"), (0.5, "#e8eef0"), (1, "#a8b0b8")])}"/>')
    for j in range(-3, 4):   # nervios verticales (doce caras)
        z(f'<path d="M{F(x + j * wb * 0.13)} {F(yb)} Q{F(x + j * wb * 0.1)} {F(yb - hh * 0.7)} {F(x + j * wt * 0.12)} {F(yt)}" stroke="{som}" stroke-width="{F(wb * 0.012)}" fill="none" opacity="0.6"/>')
    for k in range(14):   # anillos de ventanas
        y = yb - hh * 0.08 - k * hh * 0.05
        z(f'<path d="M{F(x - wb)} {F(y)} L{F(x + wb)} {F(y)}" stroke="#3a2a1e" stroke-width="{F(wb * 0.02)}" stroke-dasharray="{F(wb * 0.03)} {F(wb * 0.06)}" opacity="0.55"/>')
    z(f'<rect x="{F(x - wb / 2)}" y="{F(yt)}" width="{F(wb * 0.18)}" height="{F(hh)}" fill="#ffffff" opacity="0.18"/></g>')
    if cruz:
        cruz_svg(z, x, yt - wb * 0.42, wb * 0.42)


def basilica(n, fase="2026"):
    """La basílica de frente, simplificada (1000×1400, base abajo en y≈1370). fase: '1926' (solo el ábside y la fachada del
    Nacimiento con una torre acabada), '2026' (catorce torres, la central con la cruz), 'grua' (2026 sin la cruz) o
    'completa' (con la fachada de la Gloria: cuatro torres más y la escalinata)."""
    w, h = 1000, 1400
    z = Lz(n, w, h, **SOL)
    yb = 1370
    sombra_suelo(z, 500, yb, 470, 26, op=0.35)
    hay = fase in ("2026", "grua", "completa")
    if hay:
        _torre_jesus(z, 500, 900, 110, 150, cruz=(fase != "grua"))
        _torre(z, 330, 950, 360, 76, PIEDRA_N, "estrella")                       # torre de la Virgen
        for x, yt in ((405, 300), (595, 300), (440, 330), (560, 330)):            # evangelistas
            _torre(z, x, 980, yt, 84, PIEDRA_N)
    # nave y ábside
    nave = "M190 1370 L190 960 Q500 880 810 960 L810 1370 Z" if hay else "M330 1370 L330 1120 Q500 1080 670 1120 L670 1370 Z"
    z(f'<path d="{nave}" fill="{z.lin((190, 0), (810, 0), [(0, PIEDRA[0]), (0.5, PIEDRA[1]), (1, PIEDRA[2])])}"/>')
    xs = range(230, 790, 56) if hay else range(360, 660, 56)
    for x in xs:
        y0 = 1010 if hay else 1150
        z(f'<path d="M{x} 1340 L{x} {y0 + 40} Q{x + 18} {y0} {x + 36} {y0 + 40} L{x + 36} 1340 Z" fill="#4a3424" opacity="0.8"/>',
          f'<path d="M{x + 4} {y0 + 50} L{x + 4} 1330" stroke="#ffd890" stroke-width="3" opacity="0.4"/>')
    # fachada del Nacimiento (izquierda) y de la Pasión (derecha)
    grupos = [("izq", (70, 130, 200, 260))]
    if hay:
        grupos.append(("der", (740, 800, 870, 930)))
    for lado, xs4 in grupos:
        for i, x in enumerate(xs4):
            alto = 520 + (60 if i in (1, 2) else 0)
            if fase == "1926" and lado == "izq":
                if i == 0:
                    _torre(z, x, 1370, 1370 - alto, 58)
                else:
                    _torre(z, x, 1370, 1370 - alto * (0.35 + 0.12 * i), 58, remate="parcial")
            else:
                _torre(z, x, 1370, 1370 - alto, 58, PIEDRA if lado == "izq" else PIEDRA_N)
        x0, x1 = xs4[0] - 30, xs4[-1] + 30
        cols = PIEDRA if lado == "izq" else PIEDRA_N
        z(f'<path d="M{x0} 1370 L{x0} 1130 Q{(x0 + x1) / 2} 1010 {x1} 1130 L{x1} 1370 Z" fill="{z.lin((x0, 0), (x1, 0), [(0, cols[0]), (0.5, cols[1]), (1, cols[2])])}"/>',
          f'<path d="M{(x0 + x1) / 2 - 50} 1370 L{(x0 + x1) / 2 - 50} 1220 Q{(x0 + x1) / 2} 1150 {(x0 + x1) / 2 + 50} 1220 L{(x0 + x1) / 2 + 50} 1370 Z" fill="#3a2414"/>')
        if lado == "izq":   # la fachada del Nacimiento, toda labrada
            r = random.Random(61)
            for _ in range(40):
                xx, yy = r.uniform(x0 + 10, x1 - 10), r.uniform(1150, 1360)
                z(f'<circle cx="{F(xx)}" cy="{F(yy)}" r="{F(r.uniform(4, 10))}" fill="{cols[2]}" opacity="0.5"/>')
            z(f'<path d="M{(x0 + x1) / 2} 1060 L{(x0 + x1) / 2 - 20} 1110 L{(x0 + x1) / 2 + 20} 1110 Z" fill="#5a8a4a" opacity="0.8"/>')
    if fase == "completa":   # fachada de la Gloria: delante, en el centro
        for x, yt in ((360, 520), (430, 470), (570, 470), (640, 520)):
            _torre(z, x, 1300, yt, 66, ("#fffaf0", "#e8e0d0", "#b0a898"))
        z(f'<path d="M300 1370 L300 1180 Q500 1080 700 1180 L700 1370 Z" fill="{z.lin((300, 0), (700, 0), [(0, "#fffaf0"), (0.5, "#e8e0d0"), (1, "#b0a898")])}"/>')
        for k in range(8):
            z(f'<path d="M{300 - k * 18} {1300 + k * 9} L{700 + k * 18} {1300 + k * 9}" stroke="#a89a84" stroke-width="3" opacity="0.7"/>')
        for x in range(340, 680, 60):
            z(f'<rect x="{x}" y="1210" width="22" height="90" fill="#b0a898"/>')
    z.guardar(textura=True)
    return _a(n)


def torre_jesus(n="torre_jesus", cruz=False):
    """La torre de Jesucristo de cerca (700×1600, base abajo): sin la cruz (se le pone aparte) o con ella."""
    z = Lz(n, 700, 1600, **SOL)
    _torre_jesus(z, 350, 1600, 300 if cruz else 200, 420, cruz=cruz)
    z.guardar(textura=True)
    return _a(n)


def cruz(n="cruz"):
    """La cruz de cuatro brazos, sola (600×700); su base a y≈640."""
    z = Lz(n, 600, 700, **SOL)
    z(f'<circle cx="300" cy="330" r="290" fill="{z.rad((300, 330), 290, [(0, "#fff6d8", 0.5), (1, "#fff6d8", 0)])}"/>')
    cruz_svg(z, 300, 330, 300)
    z.guardar(textura=True)
    return _a(n)


def grua(n="grua"):
    """Grúa torre amarilla (720×1500): mástil a la izquierda (x≈160), pluma hacia la derecha y gancho colgando en x≈600."""
    w, h = 720, 1500
    z = Lz(n, w, h, **SOL)
    am, os_ = "#f2c230", "#a67a10"
    x0, x1 = 130, 190
    z(f'<rect x="{x0}" y="200" width="{x1 - x0}" height="1300" fill="none" stroke="{am}" stroke-width="10"/>')
    for k in range(26):
        y = 200 + k * 50
        z(f'<path d="M{x0} {y} L{x1} {y + 50} M{x1} {y} L{x0} {y + 50}" stroke="{os_}" stroke-width="5"/>')
    z(f'<path d="M20 200 L710 200 L710 240 L20 240 Z" fill="none" stroke="{am}" stroke-width="9"/>')
    for k in range(17):
        x = 20 + k * 41
        z(f'<path d="M{x} 240 L{x + 20} 200 L{x + 41} 240" stroke="{os_}" stroke-width="5" fill="none"/>')
    z(f'<path d="M160 200 L160 90 L20 200 M160 90 L520 200" stroke="{am}" stroke-width="7" fill="none"/>',
      f'<rect x="10" y="240" width="90" height="80" fill="#6a6a70"/>',
      f'<rect x="120" y="240" width="80" height="70" rx="6" fill="{am}"/><rect x="130" y="250" width="50" height="34" fill="#a8d8f0"/>',
      '<rect x="560" y="236" width="80" height="24" fill="#4a4a50"/>',
      '<path d="M600 260 L600 900" stroke="#3a3a40" stroke-width="5"/>',
      '<path d="M600 900 Q600 950 570 950 Q550 950 552 930" stroke="#3a3a40" stroke-width="10" fill="none"/>')
    z.guardar(textura=True)
    return _a(n)


def planos_basilica(n="planos_basilica"):
    """Plano azul con el alzado de la basílica dibujado en líneas blancas (800×600), sin letras."""
    z = Lz(n, 800, 600, **SALA)
    z(f'<rect x="20" y="20" width="760" height="560" fill="{z.lin((0, 0), (800, 600), [(0, "#3a6ab8"), (1, "#1e3a78")])}"/>',
      '<rect x="40" y="40" width="720" height="520" fill="none" stroke="#cfe0ff" stroke-width="3" opacity="0.7"/>')
    for k in range(1, 20):
        z(f'<path d="M{20 + k * 40} 20 L{20 + k * 40} 580" stroke="#ffffff" stroke-width="1" opacity="0.12"/>')
    for k in range(1, 14):
        z(f'<path d="M20 {20 + k * 40} L780 {20 + k * 40}" stroke="#ffffff" stroke-width="1" opacity="0.12"/>')
    for x, yt, wb in ((150, 260, 36), (190, 230, 36), (240, 230, 36), (280, 260, 36), (400, 140, 44), (450, 90, 60), (500, 140, 44),
                      (620, 260, 36), (660, 230, 36), (700, 260, 36)):
        z(f'<path d="M{x - wb / 2} 520 L{x - wb / 2} {yt + 120} Q{x - wb * 0.4} {yt + 30} {x} {yt} Q{x + wb * 0.4} {yt + 30} {x + wb / 2} {yt + 120} L{x + wb / 2} 520" stroke="#ffffff" stroke-width="3" fill="none"/>')
    z('<path d="M120 520 L740 520 M220 520 L220 420 Q450 360 680 420 L680 520" stroke="#ffffff" stroke-width="3" fill="none"/>',
      '<path d="M450 90 L450 60 M436 72 L464 72" stroke="#ffffff" stroke-width="3"/>',
      '<path d="M60 540 L760 540" stroke="#ffffff" stroke-width="2" stroke-dasharray="10 8" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def entrada(n="entrada"):
    """Entrada de papel con un campanario dibujado (560×280), sin letras."""
    z = Lz(n, 560, 280, **SALA)
    z(f'<path d="M20 30 L540 30 L540 110 Q520 140 540 170 L540 250 L20 250 L20 170 Q40 140 20 110 Z" fill="{z.lin((0, 0), (560, 0), [(0, "#fff4d8"), (1, "#e8c88a")])}"/>',
      '<path d="M400 40 L400 240" stroke="#a8884a" stroke-width="4" stroke-dasharray="10 8"/>',
      '<path d="M90 230 L90 140 Q100 80 120 60 Q140 80 150 140 L150 230 Z M160 230 L160 120 Q172 60 190 40 Q208 60 220 120 L220 230 Z" fill="#c8302a"/>',
      '<path d="M250 90 L370 90 M250 130 L350 130 M250 170 L370 170" stroke="#8a6a3a" stroke-width="10" opacity="0.6"/>',
      '<circle cx="470" cy="140" r="34" fill="none" stroke="#c8302a" stroke-width="6"/>')
    z.guardar(textura=True)
    return _a(n)


def escalinata(n="escalinata"):
    """Escalinata monumental vista de frente (1080×560): peldaños de piedra clara que suben hacia el fondo."""
    z = Lz(n, 1080, 560, **SOL)
    for k in range(18):
        y = 540 - k * 28
        x0, x1 = 20 + k * 22, 1060 - k * 22
        c = mix("#f2ead8", "#b0a490", k / 20)
        z(f'<rect x="{x0}" y="{y - 28}" width="{x1 - x0}" height="28" fill="{c}"/>',
          f'<path d="M{x0} {y - 28} L{x1} {y - 28}" stroke="#ffffff" stroke-width="3" opacity="0.6"/>',
          f'<path d="M{x0} {y} L{x1} {y}" stroke="#8a7e6a" stroke-width="3" opacity="0.6"/>')
    for x in (60, 1020):
        z(f'<rect x="{x - 26}" y="120" width="52" height="420" fill="{z.lin((x - 26, 0), (x + 26, 0), [(0, "#fff4e0"), (1, "#a89a80")])}"/>',
          f'<circle cx="{x}" cy="110" r="34" fill="#f2d878"/>')
    z.guardar(textura=True)
    return _a(n)


def viviendas(n="viviendas"):
    """Bloque de viviendas de los años setenta (700×900, base abajo) con balcones y ventanas."""
    z = Lz(n, 700, 900, **SOL)
    sombra_suelo(z, 350, 890, 330, 16, op=0.35)
    z(f'<rect x="30" y="60" width="640" height="830" fill="{z.lin((30, 0), (670, 0), [(0, "#e8cca0"), (0.5, "#c8a478"), (1, "#8a6a48")])}"/>',
      '<rect x="20" y="40" width="660" height="30" fill="#7a5a3a"/>')
    r = random.Random(71)
    for fila in range(9):
        y = 100 + fila * 88
        for col in range(5):
            x = 60 + col * 124
            luz = r.random() < 0.3
            z(f'<rect x="{x}" y="{y}" width="80" height="58" fill="{"#ffd890" if luz else "#4a5a6a"}"/>',
              f'<rect x="{x - 8}" y="{y + 58}" width="96" height="16" fill="#a8845a"/>',
              f'<path d="M{x - 8} {y + 44} L{x + 88} {y + 44}" stroke="#5a4028" stroke-width="3"/>')
            if r.random() < 0.3:
                z(f'<rect x="{x + 6}" y="{y + 8}" width="68" height="36" fill="#b85a3a" opacity="0.8"/>')
    z(f'<rect x="270" y="790" width="160" height="100" fill="#3a2a1e"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_barcelona(L, sem=1271):
    """Ciudad mediterránea desde lo alto: cielo limpio, mar al fondo, colina a la izquierda y manzanas de casas con
    chaflanes en filas que se alejan; la calle (suelo de la basílica) a y≈1400."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#2f7ac8"), (0.45, "#8cc4ec"), (0.62, "#e8f2f6"), (1, "#f2e4c8")), h=1000))
    L.add(L.luz(860, 300, 400, 400, "#fff6d8", 0.8))
    L.add(f'<path d="M-20 900 L1100 900 L1100 960 L-20 960 Z" fill="{L.lg((0, "#5a9ac8"), (1, "#8ab8d8"))}"/>')
    L.add('<path d="M-20 960 L-20 820 Q120 760 240 800 Q330 840 380 900 L380 960 Z" fill="#7a9a8a" opacity="0.85"/>')
    L.add(f'<rect x="0" y="930" width="{w}" height="480" fill="{L.lg((0, "#b8a890"), (1, "#7a6248"))}"/>')
    for k in range(10):   # manzanas que se alejan
        y = 940 + k * k * 5.2 + k * 14
        alto = 14 + k * 6
        x = -60 + (k % 2) * 40
        while x < w + 60:
            ww = 70 + k * 26
            c = mix("#e8d8bc", "#c89a6a", r.random() * 0.6)
            L.add(f'<path d="M{x + ww * 0.12:.0f} {y - alto:.0f} L{x + ww * 0.88:.0f} {y - alto:.0f} L{x + ww:.0f} {y - alto * 0.6:.0f} L{x + ww:.0f} {y:.0f} L{x:.0f} {y:.0f} L{x:.0f} {y - alto * 0.6:.0f} Z" fill="{c}" opacity="{0.55 + k * 0.045:.2f}"/>',
                  f'<path d="M{x:.0f} {y - alto * 0.6:.0f} L{x + ww:.0f} {y - alto * 0.6:.0f}" stroke="#b06a3a" stroke-width="{1 + k * 0.4:.1f}" opacity="0.5"/>')
            if k > 4 and r.random() < 0.5:
                L.add(f'<rect x="{x + ww * 0.3:.0f}" y="{y - alto * 0.5:.0f}" width="{ww * 0.4:.0f}" height="{alto * 0.3:.0f}" fill="#5a8a4a" opacity="0.6"/>')
            x += ww + 14 + k * 4
    L.add(L.bruma(960, 160, "#f6f0e6", 0.6))
    L.add(f'<rect x="0" y="1400" width="{w}" height="{h - 1400}" fill="{L.lg((0, "#a89880"), (1, "#5a4a3a"))}"/>')
    for x in (60, 300, 780, 1020):   # árboles de la calle
        L.add(f'<circle cx="{x}" cy="1400" r="70" fill="#4a6a3a"/><circle cx="{x - 20}" cy="1380" r="40" fill="#6a8a4a"/>')
    L.add(L.polvo(30, 0, 400, w, 1400, "#ffffff", 2.0, 0.4, sem))
    return {}


def bg_campo_1882(L, sem=1281):
    """Las afueras en 1882: campo de tierra, huertos y alguna casa baja, cielo cálido algo velado; suelo a y≈1400."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#a8b8c0"), (0.5, "#e8dcc0"), (1, "#f0dcb0")), h=1100))
    L.add(L.luz(300, 420, 420, 380, "#fff0c8", 0.7))
    L.add('<path d="M-20 1100 L-20 960 Q200 900 420 950 Q700 890 1100 960 L1100 1100 Z" fill="#9aa890" opacity="0.7"/>')
    L.add(f'<rect x="0" y="1040" width="{w}" height="{h - 1040}" fill="{L.lg((0, "#c8a878"), (0.4, "#b08a58"), (1, "#6a4e30"))}"/>')
    for k in range(9):
        y = 1060 + k * k * 6 + k * 12
        L.add(f'<path d="M-20 {y} Q540 {y - 12} 1100 {y}" stroke="#8a6a40" stroke-width="{2 + k:.0f}" fill="none" opacity="0.4"/>')
    for x, s in ((140, 0.8), (880, 1.0), (640, 0.6)):   # casas de campo
        yy = 1080
        L.add(f'<rect x="{x - 70 * s:.0f}" y="{yy - 80 * s:.0f}" width="{140 * s:.0f}" height="{80 * s:.0f}" fill="#f0e4cc"/>',
              f'<path d="M{x - 80 * s:.0f} {yy - 80 * s:.0f} L{x:.0f} {yy - 130 * s:.0f} L{x + 80 * s:.0f} {yy - 80 * s:.0f} Z" fill="#b8583a"/>',
              f'<rect x="{x - 15 * s:.0f}" y="{yy - 50 * s:.0f}" width="{30 * s:.0f}" height="{50 * s:.0f}" fill="#5a3a22"/>')
    for _ in range(18):
        x, y = r.uniform(0, w), r.uniform(1060, 1300)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(14, 30):.0f}" fill="#6a7a3a" opacity="0.8"/>')
    L.add(L.bruma(1050, 200, "#fff4dc", 0.5))
    L.add(L.polvo(50, 0, 500, w, 1500, "#fff4d8", 2.2, 0.5, sem))
    return {}


ARQ = _pj(nombre="arq1883", peinado="corto", pelo="#4a3020", barba="#4a3020", top=mat("#2a2a34", "#4a4a5a", "#121218"), prenda="chaqueta",
          pant=mat("#3a3a44", "#5a5a66", "#1e1e24"), calzado="zapato", bota=mat("#141414"), edad=31, piel=PIEL4, iris="#3a4a5a")
VISITA = _pj(nombre="visita", fem=True, peinado="melena", pelo="#5a3420", top=mat("#2a7f9e", "#5fb3cf", "#174a5e"), prenda="polar",
             pant=mat("#3b5274", "#5f7aa0", "#1f2c42"), vaquero=True, calzado="zapato", bota=mat("#e8e4dc"), edad=30, piel=PIEL2)


# =========================================================================== generar
def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # 01
    botella_ketchup(); frasco_pildoras(); pildora(); pildora_rota(); setas(); cuenco_salsa(); lupa(); anuncio()
    T25.p_de_pie("doctor_habla", DOC, 3, "habla", 0, luz=CALIDA)
    T25.p_de_pie("doctor_pie", DOC, 1, "neutra", 0, luz=CALIDA)
    T25.p_de_pie("vendedor_a", VEND_A, 3, "habla", 0, luz=CALIDA)
    T25.p_de_pie("vendedor_b", VEND_B, 3, "agobio", 0, luz=CALIDA)
    # 02
    chicle(); chicle("chicle_base", base=True); bola_chicle(); cuerpo_tubo(); estomago(); capsula(); azucar()
    T25.p_de_pie("nino4", NINO4, 0, "neutra", 0, luz=SALA, u=78, h=720)
    # 03
    for f in ("1926", "2026", "grua", "completa"):
        basilica("basilica_" + f, f)
    _sa = importlib.util.spec_from_file_location("ilus_1209a", os.path.join(RAIZ, "lotes", "2026-12-09-banco-a", "generadores", "ilus_1209a.py"))
    A09 = importlib.util.module_from_spec(_sa)
    _sa.loader.exec_module(A09)
    ilus.OUT = dirsvg
    A09.catedral()   # la catedral gótica del banco-a (misma pieza), para comparar alturas
    torre_jesus(); cruz(); grua(); planos_basilica(); entrada(); escalinata(); viviendas()
    T25.p_de_pie("arquitecto", ARQ, 1, "pensativo", 0, luz=SOL)
    T25.p_mira_arriba("visitante", VISITA, ang=28, luz=SOL)
    fondos = ((bg_botica, "bg_botica"), (bg_cuerpo, "bg_cuerpo"), (bg_barcelona, "bg_barcelona"), (bg_campo_1882, "bg_campo_1882"))
    for i, (f, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9800 + i * 13)
        f(L)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
