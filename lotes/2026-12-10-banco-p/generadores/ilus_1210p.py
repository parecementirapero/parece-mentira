"""Ilustraciones del lote 2026-12-10-banco-p (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
algunas piezas de los bancos del 2026-12-09 y 2026-12-10 (cargadas por ruta) y añade solo las piezas nuevas:
01 las uñas de manos y pies · 02 por qué pica el agua con gas · 03 Darvaza, el cráter de gas que arde.
Uso: python3 ilus_1210p.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
import ilus_personajes as IP  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL3, PIEL4, mix, figura, pie_suelo, mochila_frente  # noqa: E402


def _carga(nombre, lote):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(RAIZ, "lotes", lote, "generadores", nombre + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


T03 = _carga("ilus_1203t", "2026-12-03-tarde")

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
FUEGO = dict(luz=(0.3, 0.9), rim="#ffb060")
DIA = dict(luz=(-0.7, -0.7), rim="#fff0c8")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _suave(pts, k=0.5):
    """Contorno cerrado suave (Catmull-Rom → Bézier) por los puntos."""
    n = len(pts)
    d = f"M{F(pts[0][0])} {F(pts[0][1])}"
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 3, p1[1] + (p2[1] - p0[1]) * k / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 3, p2[1] - (p3[1] - p1[1]) * k / 3)
        d += f" C{F(c1[0])} {F(c1[1])} {F(c2[0])} {F(c2[1])} {F(p2[0])} {F(p2[1])}"
    return d + " Z"


# =========================================================================== 01 · uñas
PIEL = dict(b="#d29a72", s="#9c6644", l="#f0c39e")
UNA = ("#f4c9c0", "#e6aaa0", "#fff1ea")   # lecho rosado, sombra, luz
BORDE = "#fbf4ea"                         # borde libre (blanco)


def _dedo(z, base, ang, largo, ancho, borde_libre, una=True, uk=0.36, piel=PIEL):
    """Dedo visto por el dorso, desde `base` (nudillo) hacia arriba girado `ang` grados; uña con borde libre de `borde_libre` px."""
    x, y = base
    w2 = ancho / 2
    z(f'<g transform="rotate({F(ang)} {F(x)} {F(y)})">')
    d = (f"M{F(x - w2)} {F(y + 30)} L{F(x - w2 * 0.96)} {F(y - largo + w2)} "
         f"A{F(w2 * 0.96)} {F(w2 * 1.05)} 0 0 1 {F(x + w2 * 0.96)} {F(y - largo + w2)} L{F(x + w2)} {F(y + 30)} Z")
    g = z.lin((x - w2, 0), (x + w2, 0), [(0, piel["l"]), (0.45, piel["b"]), (1, piel["s"])])
    z(f'<path d="{d}" fill="{g}" stroke="{mix(piel["s"], "#3a2010", 0.3)}" stroke-width="2.5"/>')
    # arrugas de los nudillos
    for k, yy in enumerate((y - largo * 0.36, y - largo * 0.64)):
        a = 0.55 if k == 0 else 0.4
        z(f'<path d="M{F(x - w2 * 0.5)} {F(yy)} Q{F(x)} {F(yy - 12)} {F(x + w2 * 0.5)} {F(yy)}" stroke="{piel["s"]}" stroke-width="3" fill="none" opacity="{a}"/>',
          f'<path d="M{F(x - w2 * 0.35)} {F(yy + 10)} Q{F(x)} {F(yy + 2)} {F(x + w2 * 0.35)} {F(yy + 10)}" stroke="{piel["s"]}" stroke-width="2" fill="none" opacity="{a * 0.7}"/>')
    z(f'<path d="M{F(x - w2 * 0.9)} {F(y)} L{F(x - w2 * 0.88)} {F(y - largo + w2)}" stroke="{piel["l"]}" stroke-width="6" opacity="0.5"/>',
      f'<path d="M{F(x + w2 * 0.92)} {F(y - 20)} L{F(x + w2 * 0.9)} {F(y - largo + w2)}" stroke="{z.rim}" stroke-width="4" opacity="0.45"/>')
    if una:
        nw = ancho * 0.66
        top = y - largo + w2 * 0.35          # donde acaba la yema
        nl = largo * uk
        b0 = top + nl                         # base de la uña (cutícula)
        # borde libre: sobresale por encima de la yema
        if borde_libre > 0:
            ytop = top - borde_libre
            z(f'<path d="M{F(x - nw / 2)} {F(top + 8)} L{F(x - nw / 2 * 0.97)} {F(ytop + nw * 0.25)} Q{F(x)} {F(ytop - nw * 0.12)} {F(x + nw / 2 * 0.97)} {F(ytop + nw * 0.25)} L{F(x + nw / 2)} {F(top + 8)} Z" '
              f'fill="{z.lin((x - nw / 2, 0), (x + nw / 2, 0), [(0, "#ffffff"), (0.5, BORDE), (1, "#d8cfc4")])}" stroke="#c8b8a8" stroke-width="2"/>',
              f'<path d="M{F(x - nw * 0.3)} {F(ytop + nw * 0.25)} Q{F(x)} {F(ytop + nw * 0.05)} {F(x + nw * 0.15)} {F(ytop + nw * 0.15)}" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.9"/>')
        nd = (f"M{F(x - nw / 2)} {F(b0)} L{F(x - nw / 2 * 0.98)} {F(top + nw * 0.3)} Q{F(x)} {F(top - nw * 0.08)} {F(x + nw / 2 * 0.98)} {F(top + nw * 0.3)} "
              f"L{F(x + nw / 2)} {F(b0)} Q{F(x)} {F(b0 + nw * 0.22)} {F(x - nw / 2)} {F(b0)} Z")
        z(f'<path d="{nd}" fill="{z.lin((x - nw / 2, 0), (x + nw / 2, 0), [(0, UNA[2]), (0.4, UNA[0]), (1, UNA[1])])}" stroke="{mix(UNA[1], "#5a2a20", 0.3)}" stroke-width="2"/>',
          f'<path d="M{F(x - nw * 0.38)} {F(top + 2)} Q{F(x)} {F(top - nw * 0.02)} {F(x + nw * 0.38)} {F(top + 2)}" stroke="{BORDE}" stroke-width="{F(nw * 0.09)}" fill="none" opacity="0.9"/>',
          f'<path d="M{F(x - nw * 0.3)} {F(b0 - 2)} Q{F(x)} {F(b0 - nw * 0.28)} {F(x + nw * 0.3)} {F(b0 - 2)}" fill="#fbeee8" opacity="0.85"/>',   # lúnula
          f'<path d="M{F(x - nw * 0.42)} {F(b0 + 2)} Q{F(x)} {F(b0 + nw * 0.24)} {F(x + nw * 0.42)} {F(b0 + 2)}" stroke="{piel["s"]}" stroke-width="5" fill="none" opacity="0.7"/>',   # cutícula
          f'<path d="M{F(x - nw * 0.22)} {F(b0 - nl * 0.25)} L{F(x - nw * 0.2)} {F(top + nw * 0.4)}" stroke="#ffffff" stroke-width="{F(nw * 0.1)}" stroke-linecap="round" opacity="0.6"/>')
    z('</g>')


def mano_unas(n, borde=0):
    """Mano derecha vista por el dorso, dedos arriba, con las cinco uñas (900×1300). `borde` = largo del borde libre (px).
    Las variantes (_a, _b, _c) comparten caja: solo cambia lo que asoma la uña. Muñeca con puño de camisa abajo."""
    z = Lz(n, 900, 1300, **SALA)
    # dorso de la mano
    dorso = _suave([(255, 760), (330, 700), (450, 690), (580, 700), (690, 730), (735, 820), (720, 980), (660, 1110), (620, 1200), (330, 1200), (290, 1080), (240, 930)])
    z(f'<path d="{dorso}" fill="{z.lin((240, 0), (735, 0), [(0, PIEL["l"]), (0.5, PIEL["b"]), (1, PIEL["s"])])}" stroke="{mix(PIEL["s"], "#3a2010", 0.3)}" stroke-width="2.5"/>')
    for x0, x1 in ((330, 420), (450, 470), (565, 520), (668, 580)):   # tendones
        z(f'<path d="M{x0} 760 Q{(x0 + x1) / 2:.0f} 900 {x1} 1080" stroke="{PIEL["l"]}" stroke-width="10" fill="none" opacity="0.35"/>',
          f'<path d="M{x0 + 10} 760 Q{(x0 + x1) / 2 + 10:.0f} 900 {x1 + 10} 1080" stroke="{PIEL["s"]}" stroke-width="4" fill="none" opacity="0.25"/>')
    z('<path d="M300 1000 Q360 1040 420 1020" stroke="#8a90c8" stroke-width="6" fill="none" opacity="0.25"/>',
      '<path d="M560 940 Q600 1000 590 1080" stroke="#8a90c8" stroke-width="6" fill="none" opacity="0.22"/>')
    # pulgar (a la izquierda, mano derecha por el dorso)
    _dedo(z, (285, 940), -42, 330, 128, borde, uk=0.42)
    # dedos: índice, medio, anular, meñique
    for (x, ang, L, wd) in ((330, -8, 440, 112), (450, -1, 490, 116), (568, 6, 455, 110), (672, 15, 350, 96)):
        _dedo(z, (x, 760), ang, L, wd, borde)
    for x in (330, 450, 568, 672):   # nudillos
        z(f'<ellipse cx="{x}" cy="745" rx="34" ry="20" fill="{PIEL["l"]}" opacity="0.55"/>',
          f'<path d="M{x - 26} 752 Q{x} 740 {x + 26} 752" stroke="{PIEL["s"]}" stroke-width="3" fill="none" opacity="0.5"/>')
    # puño de la camisa
    z(f'<path d="M300 1170 L650 1170 L668 1300 L284 1300 Z" fill="{z.lin((284, 0), (668, 0), [(0, "#6f9fd8"), (0.5, "#3f6fb0"), (1, "#22406e")])}"/>',
      '<path d="M300 1170 L650 1170" stroke="#9fc4f0" stroke-width="6"/>',
      '<path d="M330 1210 L640 1210" stroke="#22406e" stroke-width="3" opacity="0.6"/>',
      '<circle cx="610" cy="1240" r="12" fill="#e8eef6"/>')
    z.guardar(textura=True)
    return _a(n)


def _dedo_pie(z, cx, cy, rx, ry, borde, una_k=0.62, ang=0):
    """Dedo del pie visto desde arriba (óvalo) con su uña."""
    z(f'<g transform="rotate({F(ang)} {F(cx)} {F(cy)})">')
    z(f'<ellipse cx="{F(cx)}" cy="{F(cy)}" rx="{F(rx)}" ry="{F(ry)}" fill="{z.lin((cx - rx, 0), (cx + rx, 0), [(0, PIEL["l"]), (0.5, PIEL["b"]), (1, PIEL["s"])])}" stroke="{mix(PIEL["s"], "#3a2010", 0.3)}" stroke-width="2.5"/>')
    nw, nh = rx * 2 * una_k, ry * 0.9
    top = cy - ry * 0.82
    if borde > 0:
        z(f'<path d="M{F(cx - nw / 2)} {F(top + 10)} Q{F(cx)} {F(top - borde - 6)} {F(cx + nw / 2)} {F(top + 10)} Z" fill="{BORDE}" stroke="#c8b8a8" stroke-width="2"/>')
    z(f'<path d="M{F(cx - nw / 2)} {F(top + nh)} L{F(cx - nw / 2)} {F(top + nw * 0.25)} Q{F(cx)} {F(top - nw * 0.1)} {F(cx + nw / 2)} {F(top + nw * 0.25)} L{F(cx + nw / 2)} {F(top + nh)} Q{F(cx)} {F(top + nh + nw * 0.18)} {F(cx - nw / 2)} {F(top + nh)} Z" '
      f'fill="{z.lin((cx - nw / 2, 0), (cx + nw / 2, 0), [(0, UNA[2]), (0.4, UNA[0]), (1, UNA[1])])}" stroke="{mix(UNA[1], "#5a2a20", 0.3)}" stroke-width="2"/>',
      f'<path d="M{F(cx - nw * 0.25)} {F(top + nh * 0.75)} L{F(cx - nw * 0.22)} {F(top + nw * 0.3)}" stroke="#ffffff" stroke-width="{F(nw * 0.1)}" stroke-linecap="round" opacity="0.55"/>')
    z('</g>')


def pie_unas(n, borde=0):
    """Pie derecho visto desde arriba, dedos arriba (900×1200), con el bajo del pantalón abajo. `borde`: lo que asoma la uña."""
    z = Lz(n, 900, 1200, **SALA)
    pie = _suave([(240, 470), (330, 420), (470, 410), (600, 430), (720, 480), (760, 600), (720, 780), (650, 960), (610, 1120), (360, 1120), (300, 960), (220, 720)])
    z(f'<path d="{pie}" fill="{z.lin((220, 0), (760, 0), [(0, PIEL["l"]), (0.5, PIEL["b"]), (1, PIEL["s"])])}" stroke="{mix(PIEL["s"], "#3a2010", 0.3)}" stroke-width="2.5"/>')
    for x0 in (330, 440, 540, 630):   # tendones del empeine
        z(f'<path d="M{x0} 520 Q{x0 + 20} 700 {(x0 + 480) / 2:.0f} 960" stroke="{PIEL["l"]}" stroke-width="9" fill="none" opacity="0.3"/>')
    z(f'<ellipse cx="280" cy="700" rx="40" ry="90" fill="{PIEL["s"]}" opacity="0.25"/>')
    # dedos (del gordo al pequeño)
    for (cx, cy, rx, ry, ang, uk) in ((300, 370, 95, 130, -6, 0.66), (450, 345, 58, 92, 0, 0.58), (552, 362, 54, 84, 6, 0.56), (642, 398, 50, 76, 12, 0.54), (720, 452, 44, 64, 20, 0.52)):
        _dedo_pie(z, cx, cy, rx, ry, borde * (1 if rx > 60 else 0.5), uk, ang)
    z(f'<path d="M330 1090 L640 1090 L660 1200 L310 1200 Z" fill="{z.lin((310, 0), (660, 0), [(0, "#5a6070"), (0.5, "#3a3f4a"), (1, "#1e2128")])}"/>',
      '<path d="M330 1090 L640 1090" stroke="#7a8090" stroke-width="6"/>')
    z.guardar(textura=True)
    return _a(n)


def dedo_corte(n="dedo_corte"):
    """Punta de un dedo cortada de lado (1100×560): hueso, lecho de la uña, la uña y su raíz (matriz) bajo el pliegue, que brilla."""
    w, h = 1100, 560
    z = Lz(n, w, h, **SALA)
    piel = "M0 150 Q420 110 760 130 Q960 145 1030 250 Q1060 330 1010 400 Q930 470 760 460 Q400 470 0 450 Z"
    z(f'<path d="{piel}" fill="{z.lin((0, 120), (0, 470), [(0, "#f0b8a0"), (0.5, "#d88a76"), (1, "#a85a4a")])}" stroke="#7a3a2a" stroke-width="3"/>')
    cl = z.clip(piel)
    z(f'<g clip-path="{cl}">',
      f'<path d="M0 190 Q400 160 740 180 Q900 196 960 260 Q980 320 940 370 Q880 420 740 420 Q400 430 0 420 Z" fill="{z.lin((0, 180), (0, 420), [(0, "#e88a82"), (1, "#c05a56")])}" opacity="0.9"/>')
    r = random.Random(3)
    for _ in range(14):   # vasos sanguíneos
        x = r.uniform(80, 900)
        y = r.uniform(220, 400)
        z(f'<path d="M{F(x)} {F(y)} q{F(r.uniform(30, 70))} {F(r.uniform(-20, 20))} {F(r.uniform(80, 140))} {F(r.uniform(-10, 10))}" stroke="#a8202a" stroke-width="{F(r.uniform(3, 6))}" fill="none" opacity="0.55"/>')
    # hueso (falange)
    z(f'<path d="M0 270 Q300 250 600 262 Q760 270 820 300 Q850 320 820 345 Q760 370 600 362 Q300 370 0 360 Z" fill="{z.lin((0, 250), (0, 370), [(0, "#fbf2de"), (0.6, "#e8d6b4"), (1, "#c8ae86")])}" stroke="#a88a62" stroke-width="3"/>')
    z('</g>')
    # uña (encima): de la raíz (x≈470, bajo el pliegue) a la punta
    z(f'<path d="M470 150 Q700 118 930 150 Q1010 166 1058 214 L1046 226 Q990 184 920 170 Q700 146 486 172 Z" fill="{z.lin((470, 0), (1058, 0), [(0, "#f2b0a8"), (0.7, "#f8d0c8"), (0.86, "#fbe8e2"), (1, BORDE)])}" stroke="#9a5a4a" stroke-width="4"/>',
      '<path d="M486 174 Q700 150 920 172" stroke="#c8303a" stroke-width="8" fill="none" opacity="0.7"/>',
      '<path d="M560 140 Q760 122 930 150" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.8"/>')
    # pliegue de piel sobre la raíz
    z(f'<path d="M380 128 Q470 118 560 140 Q520 160 470 170 Q420 160 380 150 Z" fill="{PIEL["b"]}" stroke="#7a3a2a" stroke-width="2"/>')
    # raíz (matriz): brilla en cian
    z(f'<ellipse cx="455" cy="178" rx="70" ry="22" fill="{z.rad((455, 178), 90, [(0, "#bff8ff", 0.95), (0.5, "#2ff3ff", 0.6), (1, "#2ff3ff", 0)])}"/>')
    for k in range(9):
        z(f'<circle cx="{F(400 + k * 13)}" cy="{F(178 + (k % 2) * 6)}" r="5" fill="#ffffff" opacity="0.85"/>')
    z(f'<path d="{piel}" fill="none" stroke="{z.rim}" stroke-width="5" opacity="0.4" stroke-dasharray="0 0"/>')
    z.guardar(textura=True)
    return _a(n)


def teclado(n="teclado"):
    """Teclado genérico sin letras (900×380), un poco en perspectiva."""
    z = Lz(n, 900, 380, **SALA)
    z(f'<path d="M60 80 L840 80 L890 340 L10 340 Z" fill="{z.lin((0, 80), (0, 340), [(0, "#4a4e58"), (1, "#22252c")])}"/>',
      '<path d="M10 340 L890 340 L890 360 L10 360 Z" fill="#15171c"/>',
      '<path d="M60 80 L840 80" stroke="#8a90a0" stroke-width="4"/>')
    for fila in range(5):
        y0 = 100 + fila * 46
        k = fila / 5
        x0, x1 = 70 - k * 50, 830 + k * 50
        nteclas = 13 if fila < 4 else 7
        if fila == 4:
            anchos = [1, 1, 1, 5, 1, 1, 1]
        else:
            anchos = [1] * nteclas
        tot = sum(anchos)
        x = x0
        for a in anchos:
            tw = (x1 - x0) * a / tot - 8
            z(f'<rect x="{F(x + 4)}" y="{F(y0)}" width="{F(tw)}" height="38" rx="6" fill="#e8eaef"/>',
              f'<rect x="{F(x + 4)}" y="{F(y0 + 30)}" width="{F(tw)}" height="8" rx="4" fill="#a8acb6"/>',
              f'<rect x="{F(x + 8)}" y="{F(y0 + 4)}" width="{F(tw - 8)}" height="6" rx="3" fill="#ffffff" opacity="0.8"/>')
            x += tw + 8
    z.guardar(textura=True)
    return _a(n)


def martillo(n="martillo"):
    """Martillo de carpintero genérico (560×260), mango de madera a la izquierda."""
    z = Lz(n, 560, 260, **SALA)
    z(f'<path d="M20 150 L400 132 L404 172 L22 184 Q6 168 20 150 Z" fill="{z.lin((0, 130), (0, 184), [(0, "#e0a868"), (0.5, "#b8783a"), (1, "#7a4a20")])}"/>',
      '<path d="M40 156 L380 140" stroke="#f6d0a0" stroke-width="4" opacity="0.6"/>')
    z(f'<path d="M390 70 L470 70 L470 230 L390 230 Z" fill="{z.lin((390, 0), (470, 0), [(0, "#dfe4ea"), (0.5, "#8a929c"), (1, "#4a5058")])}"/>',
      f'<path d="M470 100 L545 92 L545 196 L470 192 Z" fill="{z.lin((0, 92), (0, 196), [(0, "#c8ced6"), (1, "#5a6068")])}"/>',
      f'<path d="M390 80 Q330 40 300 10 Q350 30 400 70 Z" fill="#6a7078"/>',
      '<path d="M398 78 L398 222" stroke="#ffffff" stroke-width="5" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def bandera_meta(n="bandera_meta"):
    """Bandera de cuadros de meta en un mástil (520×640), ondeando."""
    z = Lz(n, 520, 640, **SALA)
    z(f'<rect x="40" y="20" width="18" height="610" rx="8" fill="{z.lin((40, 0), (58, 0), [(0, "#e8eaef"), (1, "#6a7078")])}"/>')
    cols, filas, x0, y0, cw, chh = 6, 4, 58, 40, 70, 62
    for i in range(cols):
        for j in range(filas):
            def p(xx, yy):
                return xx, yy + 22 * math.sin((xx - x0) / 140 * math.pi)
            a, b = p(x0 + i * cw, y0 + j * chh), p(x0 + (i + 1) * cw, y0 + j * chh)
            c, d = p(x0 + (i + 1) * cw, y0 + (j + 1) * chh), p(x0 + i * cw, y0 + (j + 1) * chh)
            col = "#1a1c22" if (i + j) % 2 == 0 else "#f6f6f2"
            z(f'<path d="M{F(a[0])} {F(a[1])} L{F(b[0])} {F(b[1])} L{F(c[0])} {F(c[1])} L{F(d[0])} {F(d[1])} Z" fill="{col}"/>')
    for i in range(cols):
        xx = x0 + i * cw + cw / 2
        z(f'<rect x="{F(xx - cw / 2)}" y="30" width="{cw}" height="{filas * chh + 40}" fill="#000000" opacity="{0.12 if math.cos((xx - x0) / 140 * math.pi) < 0 else 0}"/>')
    z.guardar(textura=True)
    return _a(n)


MEDICO = _pj(nombre="medj", peinado="corto", pelo="#3a2a1e", top=mat("#f2f4f6", "#ffffff", "#a8b0bc"), prenda="camisa", edad=32,
              piel=dict(b="#e3b08c", s="#b07656", l="#f4cfae"), iris="#4b3221")
MEDICO_V = dict(MEDICO, nombre="medv", pelo="#c8c4bc", edad=67)


# =========================================================================== 02 · agua con gas
def vaso_gas(n, fase=0):
    """Vaso de agua con gas de frente (600×900): burbujas que suben (la `fase` mueve las burbujas entre fotogramas)
    y gotitas que saltan sobre la superficie."""
    w, h = 600, 900
    z = Lz(n, w, h, **FRIO)
    vaso = "M90 60 L510 60 L470 860 Q300 880 130 860 Z"
    agua = "M100 230 L500 230 L470 860 Q300 880 130 860 Z"
    z(f'<ellipse cx="300" cy="868" rx="200" ry="20" fill="#000000" opacity="0.25"/>',
      f'<path d="{agua}" fill="{z.lin((0, 230), (0, 870), [(0, "#cfefff", 0.75), (0.5, "#8ccdf0", 0.65), (1, "#4a9ad0", 0.8)])}"/>')
    cl = z.clip(agua)
    r = random.Random(7)
    z(f'<g clip-path="{cl}">')
    for k in range(70):
        x = r.uniform(130, 470)
        y0 = r.uniform(240, 880)
        y = 240 + ((y0 - 240) - fase * 70) % 640
        s = r.uniform(4, 14) * (0.6 + 0.4 * (880 - y) / 640)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(s)}" fill="#ffffff" fill-opacity="0.15" stroke="#ffffff" stroke-width="{F(max(1.5, s * 0.22))}" opacity="0.85"/>',
          f'<circle cx="{F(x - s * 0.35)}" cy="{F(y - s * 0.35)}" r="{F(s * 0.28)}" fill="#ffffff"/>')
    for k in range(5):   # columnas de burbujas desde el fondo
        x = 170 + k * 70
        for j in range(8):
            y = 850 - ((j * 80 + fase * 40 + k * 17) % 600)
            z(f'<circle cx="{F(x + math.sin(j + k) * 6)}" cy="{F(y)}" r="{F(3 + j * 0.6)}" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.7"/>')
    z('</g>')
    # superficie con espuma fina
    z('<ellipse cx="300" cy="230" rx="200" ry="16" fill="#e8f8ff" opacity="0.9"/>')
    r2 = random.Random(20 + fase)
    for k in range(16):   # gotitas que saltan
        x = r2.uniform(130, 470)
        y = r2.uniform(130, 222)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r2.uniform(3, 7))}" fill="#dff6ff" opacity="0.9"/>')
    # cristal
    z(f'<path d="{vaso}" fill="{z.lin((90, 0), (510, 0), [(0, "#ffffff", 0.25), (0.15, "#ffffff", 0.05), (0.85, "#ffffff", 0.03), (1, "#ffffff", 0.2)])}" stroke="#eaf6ff" stroke-width="6"/>',
      '<path d="M120 90 L150 820" stroke="#ffffff" stroke-width="14" opacity="0.5" stroke-linecap="round"/>',
      '<path d="M470 100 L452 760" stroke="#ffffff" stroke-width="6" opacity="0.35" stroke-linecap="round"/>',
      '<ellipse cx="300" cy="60" rx="210" ry="16" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.8"/>')
    z.guardar(textura=True)
    return _a(n)


def burbuja(n="burbuja"):
    z = Lz(n, 200, 200, **FRIO)
    z(f'<circle cx="100" cy="100" r="88" fill="{z.rad((100, 100), 90, [(0, "#ffffff", 0.0), (0.8, "#cfefff", 0.2), (1, "#ffffff", 0.8)])}" stroke="#ffffff" stroke-width="5"/>',
      '<ellipse cx="70" cy="66" rx="22" ry="14" fill="#ffffff" transform="rotate(-35 70 66)"/>',
      '<path d="M150 120 Q140 150 112 160" stroke="#ffffff" stroke-width="5" fill="none" opacity="0.7"/>')
    z.guardar(textura=False)
    return _a(n)


def _atomo(z, x, y, r, c1, c2, c3):
    z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r)}" fill="{z.rad((x - r * 0.35, y - r * 0.4), r * 1.3, [(0, c3), (0.35, c1), (1, c2)])}"/>',
      f'<ellipse cx="{F(x - r * 0.38)}" cy="{F(y - r * 0.42)}" rx="{F(r * 0.28)}" ry="{F(r * 0.18)}" fill="#ffffff" opacity="0.75" transform="rotate(-30 {F(x - r * 0.38)} {F(y - r * 0.42)})"/>')


ROJO_O = ("#e0302a", "#7a1010", "#ff9a8a")
GRIS_C = ("#3a3c42", "#0e0f12", "#8a8e98")
BLANCO_H = ("#e6e8ee", "#8a8e98", "#ffffff")


def mol_co2(n="mol_co2"):
    """Molécula de dióxido de carbono (700×280): O=C=O."""
    z = Lz(n, 700, 280, **FRIO)
    for x in (210, 490):
        z(f'<rect x="{min(x, 350)}" y="122" width="140" height="14" fill="#c8ccd4"/><rect x="{min(x, 350)}" y="146" width="140" height="14" fill="#c8ccd4"/>')
    _atomo(z, 130, 140, 105, *ROJO_O)
    _atomo(z, 570, 140, 105, *ROJO_O)
    _atomo(z, 350, 140, 92, *GRIS_C)
    z.guardar(textura=True)
    return _a(n)


def mol_h2co3(n="mol_h2co3"):
    """Ácido carbónico (700×620): C en el centro, O arriba (doble enlace) y dos OH abajo."""
    z = Lz(n, 700, 620, **FRIO)
    z('<path d="M350 300 L350 120" stroke="#c8ccd4" stroke-width="16"/><path d="M330 300 L330 120" stroke="#c8ccd4" stroke-width="12" opacity="0"/>',
      '<path d="M350 300 L190 410 M350 300 L510 410 M190 410 L90 520 M510 410 L610 520" stroke="#c8ccd4" stroke-width="16"/>')
    _atomo(z, 350, 120, 90, *ROJO_O)
    _atomo(z, 190, 410, 90, *ROJO_O)
    _atomo(z, 510, 410, 90, *ROJO_O)
    _atomo(z, 90, 525, 58, *BLANCO_H)
    _atomo(z, 610, 525, 58, *BLANCO_H)
    _atomo(z, 350, 300, 82, *GRIS_C)
    z.guardar(textura=True)
    return _a(n)


def proton(n="proton"):
    """Protón (H⁺, lo que hace ácido): bola roja que brilla con un signo más (280×280)."""
    z = Lz(n, 280, 280, **FUEGO)
    z(f'<circle cx="140" cy="140" r="132" fill="{z.rad((140, 140), 132, [(0, "#ff6a3a", 0.6), (1, "#ff6a3a", 0)])}"/>')
    _atomo(z, 140, 140, 84, "#ff4a2a", "#8a1408", "#ffc0a0")
    z('<rect x="104" y="130" width="72" height="20" rx="6" fill="#ffffff"/><rect x="130" y="104" width="20" height="72" rx="6" fill="#ffffff"/>')
    z.guardar(textura=False)
    return _a(n)


def enzima(n="enzima", abierta=True):
    """La anhidrasa carbónica dibujada como una proteína (720×600): masa verde azulada con hélices y un hueco activo arriba
    donde entra el CO₂ (con un brillo de zinc)."""
    z = Lz(n, 720, 600, **FRIO)
    cuerpo = _suave([(120, 300), (150, 180), (260, 120), (330, 200), (390, 200), (460, 110), (590, 170), (640, 300), (600, 450), (470, 540), (300, 545), (170, 470)])
    z(f'<path d="{cuerpo}" fill="{z.rad((300, 260), 420, [(0, "#7af0c8"), (0.55, "#22a88a"), (1, "#0c4a44")])}" stroke="#0a3a34" stroke-width="4"/>')
    cl = z.clip(cuerpo)
    r = random.Random(9)
    z(f'<g clip-path="{cl}">')
    for k in range(7):   # hélices (cintas en zigzag)
        x0, y0 = r.uniform(170, 520), r.uniform(240, 480)
        a = r.uniform(-40, 40)
        pts = " ".join(f"{F(x0 + i * 18 * math.cos(math.radians(a)) + (12 if i % 2 else -12) * math.sin(math.radians(a)))},{F(y0 + i * 18 * math.sin(math.radians(a)) - (12 if i % 2 else -12) * math.cos(math.radians(a)))}" for i in range(9))
        z(f'<polyline points="{pts}" fill="none" stroke="#c8fff0" stroke-width="12" stroke-linejoin="round" opacity="0.55"/>',
          f'<polyline points="{pts}" fill="none" stroke="#0e6a58" stroke-width="4" stroke-linejoin="round" opacity="0.6"/>')
    for k in range(5):   # hojas plegadas (flechas anchas)
        x0, y0 = r.uniform(200, 520), r.uniform(330, 500)
        z(f'<path d="M{F(x0)} {F(y0)} l90 -14 l0 -12 l30 24 l-30 24 l0 -12 l-90 14 Z" fill="#f0e070" opacity="0.5"/>')
    z('</g>')
    # hueco activo
    z(f'<path d="M262 128 Q300 250 360 250 Q420 250 456 116 Q410 200 360 200 Q310 200 262 128 Z" fill="#06302a" opacity="0.8"/>',
      f'<circle cx="360" cy="215" r="20" fill="{z.rad((360, 215), 40, [(0, "#ffffff"), (0.4, "#bff8ff"), (1, "#2ff3ff", 0)])}"/>')
    z(f'<path d="{cuerpo}" fill="none" stroke="{z.rim}" stroke-width="6" opacity="0.35"/>')
    z.guardar(textura=True)
    return _a(n)


def lengua(n="lengua"):
    """Lengua vista desde arriba (700×960), la punta abajo; papilas en puntitos y el surco del centro."""
    z = Lz(n, 700, 960, **SALA)
    d = _suave([(110, 120), (350, 70), (590, 120), (640, 380), (600, 640), (500, 860), (350, 920), (200, 860), (100, 640), (60, 380)])
    z(f'<path d="{d}" fill="{z.rad((330, 420), 520, [(0, "#f6a6a8"), (0.6, "#e07a80"), (1, "#a8444e")])}" stroke="#8a2a36" stroke-width="3"/>')
    cl = z.clip(d)
    r = random.Random(5)
    z(f'<g clip-path="{cl}">')
    for _ in range(420):
        x, y = r.uniform(60, 640), r.uniform(80, 920)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(3, 7))}" fill="{r.choice(("#ffc8cc", "#f8b0b6", "#d86a74"))}" opacity="0.7"/>')
    for _ in range(26):   # papilas grandes (fungiformes)
        x, y = r.uniform(110, 590), r.uniform(450, 880)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(8, 13))}" fill="#ff8a96" stroke="#c84a58" stroke-width="2"/>')
    z('<path d="M350 110 Q340 450 350 860" stroke="#b04a56" stroke-width="16" fill="none" opacity="0.5"/>',
      '<path d="M362 110 Q352 450 362 860" stroke="#ffd0d4" stroke-width="5" fill="none" opacity="0.5"/>',
      f'<rect x="0" y="0" width="700" height="260" fill="{z.lin((0, 0), (0, 260), [(0, "#3a0a14", 0.85), (1, "#3a0a14", 0)])}"/>')
    z('</g>')
    z('<path d="M190 300 Q260 250 300 340" stroke="#ffffff" stroke-width="12" fill="none" opacity="0.35" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def boton_gustativo(n="boton_gustativo", agrias_on=False):
    """Botón gustativo en corte (900×1100): la superficie de la lengua arriba con el poro, la «cebolla» de células
    (las que notan lo agrio en verde lima si `agrias_on`) y los nervios que bajan."""
    z = Lz(n, 900, 1100, **SALA)
    z(f'<rect x="0" y="0" width="900" height="1100" fill="{z.lin((0, 0), (0, 1100), [(0, "#f2a0a6"), (0.3, "#d86a76"), (1, "#7a2a3a")])}"/>')
    r = random.Random(12)
    for k in range(40):   # células del epitelio
        x, y = r.uniform(0, 900), r.uniform(120, 1100)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(30, 60))}" ry="{F(r.uniform(18, 34))}" fill="#ffb8c0" opacity="0.25" stroke="#b04a58" stroke-width="2"/>')
    z(f'<path d="M0 0 L900 0 L900 130 Q600 150 470 160 L450 210 L430 160 Q300 150 0 130 Z" fill="{z.lin((0, 0), (0, 160), [(0, "#ffd8dc"), (1, "#f0a0a8")])}"/>')
    # cebolla
    cx, cy, rx, ry = 450, 520, 230, 330
    z(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#f6d8ea" stroke="#8a4a7a" stroke-width="4"/>')
    for k in range(-4, 5):
        a = k * 0.21
        agria = k in (-3, 0, 3)
        col = ("#b8ff6a" if agrias_on else "#e6c6f0") if agria else "#e6c6f0"
        bx = cx + math.sin(a) * rx * 0.95
        path = f"M{F(cx + math.sin(a) * 12)} {F(cy - ry + 30)} Q{F(bx)} {F(cy)} {F(cx + math.sin(a) * rx * 0.55)} {F(cy + ry - 20)}"
        z(f'<path d="{path}" stroke="#8a4a7a" stroke-width="46" fill="none" stroke-linecap="round" opacity="0.9"/>',
          f'<path d="{path}" stroke="{col}" stroke-width="38" fill="none" stroke-linecap="round"/>',
          f'<circle cx="{F(cx + math.sin(a) * rx * 0.72)}" cy="{F(cy + 60 + abs(k) * 6)}" r="11" fill="#6a2a5a" opacity="0.7"/>')
        if agria and agrias_on:
            z(f'<path d="{path}" stroke="#eaffc0" stroke-width="10" fill="none" stroke-linecap="round" opacity="0.7"/>')
    # nervios
    for k, x in enumerate((360, 420, 480, 540)):
        z(f'<path d="M{x} {cy + ry - 40} Q{x + (k - 1.5) * 40} 960 {x + (k - 1.5) * 110} 1110" stroke="#ffd23f" stroke-width="12" fill="none" opacity="0.9"/>',
          f'<path d="M{x} {cy + ry - 40} Q{x + (k - 1.5) * 40} 960 {x + (k - 1.5) * 110} 1110" stroke="#fff4b0" stroke-width="4" fill="none" opacity="0.8"/>')
    z(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{z.rim}" stroke-width="6" opacity="0.35"/>')
    z.guardar(textura=True)
    return _a(n)


def chispa(n="chispa"):
    """Rayo de dolor (300×520) amarillo con brillo."""
    z = Lz(n, 300, 520, **FUEGO)
    d = "M170 10 L60 280 L140 280 L90 510 L250 200 L160 200 L230 10 Z"
    z(f'<path d="{d}" fill="{z.lin((0, 0), (300, 520), [(0, "#fff6b0"), (0.5, "#ffd23f"), (1, "#ff8a1a")])}" stroke="#a85a00" stroke-width="5"/>',
      '<path d="M180 30 L90 260" stroke="#ffffff" stroke-width="8" opacity="0.7"/>')
    z.guardar(textura=False)
    return _a(n)


def camara_presion(n="camara_presion"):
    """Cámara a presión genérica (1100×640): cilindro de acero horizontal con escotillas iluminadas, puerta con volante y patas."""
    z = Lz(n, 1100, 640, **FRIO)
    z('<ellipse cx="560" cy="610" rx="480" ry="22" fill="#000000" opacity="0.3"/>')
    for x in (260, 860):
        z(f'<path d="M{x - 50} 600 L{x - 30} 480 L{x + 30} 480 L{x + 50} 600 Z" fill="#3a3e46"/>')
    cuerpo = "M170 120 L930 120 Q1010 120 1010 320 Q1010 520 930 520 L170 520 Q90 520 90 320 Q90 120 170 120 Z"
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 120), (0, 520), [(0, "#e8ecf2"), (0.3, "#b8c0ca"), (0.75, "#6a7480"), (1, "#3a4048")])}" stroke="#2a2e36" stroke-width="4"/>')
    for x in range(200, 920, 120):   # costuras y remaches
        z(f'<path d="M{x} 124 L{x} 516" stroke="#5a626c" stroke-width="4" opacity="0.6"/>')
        for y in range(150, 510, 50):
            z(f'<circle cx="{x + 8}" cy="{y}" r="4" fill="#dfe4ea"/>')
    for x in (430, 650):   # escotillas
        z(f'<circle cx="{x}" cy="300" r="62" fill="#2a2e36"/>',
          f'<circle cx="{x}" cy="300" r="48" fill="{z.rad((x, 300), 60, [(0, "#fff4c8"), (0.6, "#ffcf6a"), (1, "#a8641a")])}"/>',
          f'<path d="M{x - 30} {270} Q{x - 10} 258 {x + 8} 262" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.8"/>')
    # puerta frontal con volante
    z(f'<ellipse cx="1000" cy="320" rx="70" ry="200" fill="{z.lin((930, 0), (1070, 0), [(0, "#8a929c"), (1, "#dfe4ea")])}" stroke="#2a2e36" stroke-width="4"/>',
      '<circle cx="1010" cy="320" r="56" fill="none" stroke="#c8302a" stroke-width="12"/>',
      '<path d="M1010 264 L1010 376 M954 320 L1066 320" stroke="#c8302a" stroke-width="10"/>')
    z('<path d="M170 140 L930 140" stroke="#ffffff" stroke-width="8" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def pastilla(n="pastilla"):
    """Pastilla blanca genérica (320×200), sin letras, con una ranura."""
    z = Lz(n, 320, 200, **FRIO)
    z('<ellipse cx="160" cy="118" rx="140" ry="62" fill="#8a909c" opacity="0.5"/>',
      f'<ellipse cx="160" cy="100" rx="140" ry="70" fill="{z.rad((120, 80), 170, [(0, "#ffffff"), (0.7, "#e6e8ee"), (1, "#b8bcc6")])}" stroke="#9aa0aa" stroke-width="3"/>',
      '<path d="M40 100 L280 100" stroke="#a8acb6" stroke-width="5"/>',
      '<ellipse cx="110" cy="72" rx="40" ry="12" fill="#ffffff" opacity="0.8"/>')
    z.guardar(textura=False)
    return _a(n)


MONTANERO = _pj(nombre="mont", peinado="corto", pelo="#2a1a10", top=mat("#d8402a", "#f07a5a", "#7a1a10"), prenda="parka",
                 pant=mat("#2e3440", "#4a5262", "#161a20"), bota=mat("#5a3a22"), edad=38, gorro="#2a6a9a",
                 piel=dict(b="#c98d66", s="#94603f", l="#e5b48e"), iris="#3a2a1a", barba="#2a1a10")


def p_montanero(n="montanero"):
    """Montañero genérico de frente (560×980) con parka roja, gorro y mochila, una botella en la mano."""
    w, h, u = 560, 980, 108
    z = IP._cuadro(n, w, h, FRIO)
    suelo = h - 25
    Pv = (w / 2, suelo - pie_suelo(u))
    sombra_suelo(z, w / 2, suelo - 6, 1.4 * u)
    figura(z, Pv, u, MONTANERO, "frente", cab=dict(ex="sorpresa", ang=-4),
           brazos=[dict(lado="L", a1=-8, a2=-3, mano=dict(t="lado", c=0.45, pal=1)),
                   dict(lado="R", obj=(Pv[0] + 0.55 * u, Pv[1] - 1.6 * u), flex=-1, ah=-80, mano=dict(t="lado", c=0.5, pal=-1), z=31)],
           piernas=[dict(lado="L", a1=-5, a2=-1, pie=dict(vista="frente")), dict(lado="R", a1=5, a2=1, pie=dict(vista="frente"))])
    x, y = Pv[0] + 0.55 * u, Pv[1] - 1.6 * u
    z(f'<rect x="{F(x - 22)}" y="{F(y - 90)}" width="44" height="120" rx="12" fill="{z.lin((x - 22, 0), (x + 22, 0), [(0, "#cfefff"), (1, "#6aa0c8")])}" opacity="0.9"/>',
      f'<rect x="{F(x - 12)}" y="{F(y - 108)}" width="24" height="20" rx="4" fill="#2a8a5a"/>')
    for k in range(5):
        z(f'<circle cx="{F(x - 8 + (k % 2) * 14)}" cy="{F(y + 10 - k * 18)}" r="4" fill="none" stroke="#ffffff" stroke-width="2"/>')
    z.guardar()
    return _a(n)


# =========================================================================== 03 · Darvaza
def _llama(z, x, y, alto, ancho, r, op=1.0):
    """Llama en forma de lágrima, en tres capas (rojo, naranja y núcleo amarillo), un poco inclinada."""
    t = alto
    inc = r.uniform(-0.25, 0.25) * ancho
    for k, (col, sw, sh, o) in enumerate((("#d8301a", 1.0, 1.0, 0.75), ("#ff7a1a", 0.72, 0.82, 0.95), ("#ffe070", 0.38, 0.5, 1.0))):
        a, hh = ancho * sw, t * sh
        d = (f"M{F(x - a / 2)} {F(y)} Q{F(x - a * 0.62)} {F(y - hh * 0.45)} {F(x + inc * sh)} {F(y - hh)} "
             f"Q{F(x + a * 0.62)} {F(y - hh * 0.45)} {F(x + a / 2)} {F(y)} Q{F(x)} {F(y + a * 0.3)} {F(x - a / 2)} {F(y)} Z")
        z(f'<path d="{d}" fill="{col}" opacity="{op * o:.2f}"/>')


def crater_fuego(n, fot=0):
    """El cráter de Darvaza visto desde el borde, en diagonal (1080×780): paredes de roca por capas y cientos de llamas
    en el fondo y en las paredes; brillo naranja. Los fotogramas (fot 0..2) cambian solo la altura de las llamas."""
    w, h = 1080, 780
    z = Lz(n, w, h, **FUEGO)
    cx, cy = 540, 400
    z(f'<g transform="translate({cx} {cy}) scale(1 0.62)"><circle cx="0" cy="0" r="540" fill="{z.rad((0, 0), 540, [(0, "#ff9a3a", 0.6), (0.6, "#ff6a1a", 0.22), (1, "#ff6a1a", 0)])}"/></g>')
    # arena del borde
    z(f'<ellipse cx="{cx}" cy="{cy + 20}" rx="530" ry="250" fill="{z.lin((0, 150), (0, 680), [(0, "#b07a48"), (1, "#3a2414")])}"/>')
    # boca del cráter
    boca = f"M{cx - 470} {cy} Q{cx - 460} {cy - 190} {cx} {cy - 200} Q{cx + 460} {cy - 190} {cx + 470} {cy} Q{cx + 460} {cy + 200} {cx} {cy + 205} Q{cx - 460} {cy + 200} {cx - 470} {cy} Z"
    z(f'<path d="{boca}" fill="#1a0a06"/>')
    cl = z.clip(boca)
    r = random.Random(31)
    z(f'<g clip-path="{cl}">')
    # pared del fondo (la de enfrente, que se ve): capas de roca iluminadas desde abajo
    for k in range(9):
        y = cy - 200 + k * 34
        z(f'<path d="M{cx - 480} {y + 40} Q{cx} {y - 6} {cx + 480} {y + 40} L{cx + 480} {y + 80} Q{cx} {y + 30} {cx - 480} {y + 80} Z" '
          f'fill="{("#5a2e18", "#7a3e1e", "#4a2412")[k % 3]}" opacity="0.95"/>')
        z(f'<path d="M{cx - 480} {y + 40} Q{cx} {y - 6} {cx + 480} {y + 40}" stroke="#ffb060" stroke-width="3" fill="none" opacity="{0.15 + k * 0.06:.2f}"/>')
    # fondo del cráter (más abajo, en la parte de delante del óvalo)
    z(f'<ellipse cx="{cx}" cy="{cy + 110}" rx="360" ry="100" fill="#5a1a08"/>',
      f'<ellipse cx="{cx}" cy="{cy + 110}" rx="300" ry="80" fill="#ffb04a" filter="url(#blur20)" opacity="0.9"/>')
    for _ in range(26):   # bloques de roca en las paredes
        x, y = r.uniform(cx - 450, cx + 450), r.uniform(cy - 170, cy + 60)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(18, 50))}" ry="{F(r.uniform(8, 18))}" fill="#2a1208" opacity="0.7"/>',
          f'<path d="M{F(x - 20)} {F(y + 8)} q20 6 40 0" stroke="#ffa050" stroke-width="3" fill="none" opacity="0.6"/>')
    rr = random.Random(77 + fot * 5)
    pos = [(r.uniform(cx - 330, cx + 330), r.uniform(cy + 50, cy + 190)) for _ in range(90)]
    pos += [(r.uniform(cx - 450, cx + 450), r.uniform(cy - 150, cy + 40)) for _ in range(60)]
    pos.sort(key=lambda p: p[1])
    for (x, y) in pos:
        base = 22 + (y - (cy - 150)) * 0.2
        _llama(z, x, y, base * rr.uniform(0.6, 1.8), base * rr.uniform(0.45, 0.75), rr, 0.95)
    z(f'<ellipse cx="{cx}" cy="{cy + 60}" rx="380" ry="140" fill="#ff9a3a" filter="url(#blur40)" opacity="0.35"/>')
    # pared de delante (la que tapa el borde cercano), oscura
    z(f'<path d="M{cx - 480} {cy + 140} Q{cx} {cy + 250} {cx + 480} {cy + 140} L{cx + 480} {cy + 260} L{cx - 480} {cy + 260} Z" fill="#2a1208" opacity="0.85"/>')
    z('</g>')
    # labio del cráter iluminado
    z(f'<path d="{boca}" fill="none" stroke="#ffb060" stroke-width="7" opacity="0.8"/>',
      f'<path d="M{cx - 470} {cy} Q{cx - 460} {cy + 200} {cx} {cy + 205} Q{cx + 460} {cy + 200} {cx + 470} {cy}" stroke="#3a1a0a" stroke-width="16" fill="none" opacity="0.7"/>')
    for _ in range(40):   # piedras del borde
        a = r.uniform(0, 2 * math.pi)
        x, y = cx + 500 * math.cos(a), cy + 20 + 230 * math.sin(a)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(8, 22))}" ry="{F(r.uniform(5, 12))}" fill="{r.choice(("#8a6a42", "#5a4028", "#b08a5a"))}"/>')
    # chispas
    for _ in range(30):
        x, y = rr.uniform(cx - 400, cx + 400), rr.uniform(40, cy)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr.uniform(2, 5))}" fill="#ffd87a" opacity="{rr.uniform(0.4, 0.9):.2f}"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_karakum_noche(L, sem=1401):
    """Desierto de Karakum de noche: cielo estrellado azul, dunas por capas y un resplandor naranja en el centro
    (el cráter está detrás de la última duna); suelo a y≈1380."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#05081a"), (0.4, "#131a40"), (0.62, "#3a2a50"), (0.72, "#8a4a3a"), (1, "#1a0e0a"))))
    for _ in range(260):
        x, y = r.uniform(0, w), r.uniform(0, 1050)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(0.8, 2.6):.1f}" fill="#ffffff" opacity="{r.uniform(0.3, 1):.2f}"/>')
    L.add(L.luz(400, 500, 700, 260, "#6a7ad8", 0.25, rot=-30))
    L.add(L.luz(540, 1180, 600, 300, "#ff8a3a", 0.9))
    capas = [(1080, "#3a2a2a", "#2a1a1a", 0.9), (1200, "#4a2e22", "#24140e", 1.0), (1330, "#5a3420", "#1e100a", 1.0)]
    for i, (y0, cl, cs, op) in enumerate(capas):
        pts = [(-40, y0 + 50)]
        x = -40
        while x < w + 80:
            x += r.uniform(200, 340)
            pts.append((x, y0 + r.uniform(-80, 30)))
        d = f"M{pts[0][0]:.0f} {pts[0][1]:.0f}"
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            d += f" Q{(xa + xb) / 2:.0f} {min(ya, yb) - 50:.0f} {xb:.0f} {yb:.0f}"
        d += f" L{w + 80} {h} L-40 {h} Z"
        L.add(f'<path d="{d}" fill="{L.lg((0, cl), (1, cs))}" opacity="{op}"/>')
        L.add(f'<path d="{d}" fill="{L.lg((0, "#ffb060", 0.0), (0.02, "#ffb060", 0.45), (0.1, cs, 0.0))}" opacity="0.8"/>')
    for _ in range(60):
        x, y = r.uniform(-40, w), r.uniform(1420, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} q40 -10 80 0" stroke="#8a5a3a" stroke-width="3" fill="none" opacity="{r.uniform(0.2, 0.5):.2f}"/>')
    for _ in range(10):   # matojos
        x, y = r.uniform(0, w), r.uniform(1400, 1800)
        L.add("".join(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(-30, 30):.0f} {-r.uniform(20, 50):.0f}" stroke="#2a1a10" stroke-width="3"/>' for _ in range(7)))
    L.add(L.polvo(40, 0, 900, w, 1400, "#ffcf8a", 2.4, 0.6, sem))
    return {}


def bg_karakum_dia(L, sem=1402):
    """Karakum de día, llano de arena y matojos hasta el horizonte, con cielo blanquecino; suelo a y≈1380."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#7ab4e0"), (0.45, "#d8e8f0"), (0.56, "#f2e2c4"), (1, "#c89a62"))))
    L.add(L.luz(820, 360, 380, 380, "#fffbe8", 0.8), '<circle cx="820" cy="360" r="58" fill="#fffbe8"/>')
    L.add(f'<path d="M-20 1060 Q300 1030 540 1050 Q800 1070 1100 1040 L1100 1940 L-20 1940 Z" fill="{L.lg((0, "#e0c08a"), (0.4, "#c89a62"), (1, "#8a6038"))}"/>')
    L.add(L.bruma(1050, 80, "#fff4dc", 0.5))
    for _ in range(90):
        x, y = r.uniform(-40, w), r.uniform(1080, h)
        s = (y - 1000) / 900
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{8 + 30 * s:.0f}" ry="{4 + 12 * s:.0f}" fill="{r.choice(("#7a7a4a", "#5a6038", "#8a8a5a"))}" opacity="0.8"/>')
    for _ in range(50):
        x, y = r.uniform(-40, w), r.uniform(1100, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} q40 -8 80 0" stroke="#f2d8a8" stroke-width="3" fill="none" opacity="0.5"/>')
    L.add(L.polvo(40, 0, 800, w, 1400, "#fff4d8", 2.0, 0.4, sem))
    return {}


def torre_perf(n="torre_perf"):
    """Torre de perforación genérica (560×1160): celosía de acero que se estrecha hacia arriba, plataforma y caseta."""
    w, h = 560, 1160
    z = Lz(n, w, h, **DIA)
    z('<ellipse cx="280" cy="1135" rx="250" ry="20" fill="#000000" opacity="0.3"/>')
    z(f'<rect x="60" y="1000" width="440" height="40" fill="{z.lin((0, 1000), (0, 1040), [(0, "#9a8a7a"), (1, "#4a4038")])}"/>',
      f'<rect x="80" y="1040" width="400" height="90" fill="#3a342e"/>',
      f'<rect x="360" y="900" width="140" height="100" fill="{z.lin((360, 0), (500, 0), [(0, "#c8b078"), (1, "#8a6a3a")])}"/>',
      '<rect x="390" y="925" width="50" height="40" fill="#2a3a4a"/>')
    L0, R0, L1, R1, ytop, ybot = 110, 450, 250, 310, 60, 1000
    col = "#8a3a22"
    col2 = "#c8643a"
    def xl(y): return L0 + (L1 - L0) * (ybot - y) / (ybot - ytop)
    def xr(y): return R0 + (R1 - R0) * (ybot - y) / (ybot - ytop)
    z(f'<path d="M{L0} {ybot} L{L1} {ytop}" stroke="{col}" stroke-width="16"/>', f'<path d="M{R0} {ybot} L{R1} {ytop}" stroke="{col}" stroke-width="16"/>',
      f'<path d="M{L0 + 6} {ybot} L{L1 + 4} {ytop}" stroke="{col2}" stroke-width="5"/>')
    ys = [ybot - k * 94 for k in range(11)]
    for a, b in zip(ys, ys[1:]):
        z(f'<path d="M{F(xl(a))} {a} L{F(xr(a))} {a}" stroke="{col}" stroke-width="9"/>',
          f'<path d="M{F(xl(a))} {a} L{F(xr(b))} {b} M{F(xr(a))} {a} L{F(xl(b))} {b}" stroke="{col}" stroke-width="6"/>')
    z(f'<rect x="230" y="30" width="100" height="40" fill="#5a5048"/>',
      '<path d="M280 70 L280 880" stroke="#3a3a3a" stroke-width="5"/>',
      '<rect x="262" y="600" width="36" height="70" fill="#6a6a6a"/>',
      '<rect x="180" y="870" width="200" height="22" fill="#6a5a4a"/>')
    z.guardar(textura=True)
    return _a(n)


def crater_corte_gas(n, fuego=False, sem=41):
    """El suelo cortado (1000×1100): capas de arena y roca, una bolsa de gas abajo con burbujas, grietas que suben
    y el agujero del cráter arriba. `fuego`: llamas en el fondo del cráter."""
    w, h = 1000, 1100
    z = Lz(n, w, h, **(FUEGO if fuego else DIA))
    r = random.Random(sem)
    z(f'<rect x="0" y="0" width="{w}" height="260" fill="{z.lin((0, 0), (0, 260), ([(0, "#0a0e24"), (1, "#3a2a40")] if fuego else [(0, "#7ab4e0"), (1, "#e8e0cc")]))}"/>')
    sup = "M0 260 L300 260 Q330 262 340 300 L380 470 Q500 500 620 470 L660 300 Q670 262 700 260 L1000 260 L1000 1100 L0 1100 Z"
    z(f'<path d="{sup}" fill="{z.lin((0, 260), (0, 1100), [(0, "#d8b07a"), (0.3, "#a87a4a"), (0.6, "#6a4a32"), (1, "#3a2a20")])}"/>')
    cl = z.clip(sup)
    z(f'<g clip-path="{cl}">')
    for k in range(14):
        y = 300 + k * 52
        z(f'<path d="M0 {y} Q250 {y + r.uniform(-12, 12):.0f} 500 {y + 18} T1000 {y + r.uniform(-8, 8):.0f}" stroke="{("#c89a62", "#7a5a3a", "#5a4030")[k % 3]}" stroke-width="{F(r.uniform(3, 8))}" fill="none" opacity="0.6"/>')
    # bolsa de gas
    bolsa = "M80 820 Q200 740 500 750 Q820 740 920 830 Q900 960 500 970 Q120 960 80 820 Z"
    z(f'<path d="{bolsa}" fill="{z.rad((500, 860), 460, [(0, "#9ad8ff", 0.65), (1, "#4a7aa8", 0.35)])}" stroke="#bfe8ff" stroke-width="4" opacity="0.95"/>')
    for _ in range(60):
        x, y = r.uniform(130, 870), r.uniform(770, 950)
        s = r.uniform(5, 16)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(s)}" fill="none" stroke="#e8f8ff" stroke-width="2.5" opacity="0.8"/>')
    # grietas que suben hasta el cráter
    for x0, x1 in ((420, 450), (560, 540), (500, 500)):
        z(f'<path d="M{x0} 760 L{x0 + 30} 680 L{x0 - 10} 600 L{(x0 + x1) / 2 + 20:.0f} 540 L{x1} 480" stroke="#1a120c" stroke-width="7" fill="none"/>')
    for _ in range(14):   # burbujas de gas subiendo por las grietas
        y = r.uniform(500, 740)
        x = r.uniform(440, 560)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(5, 10))}" fill="#bfe8ff" opacity="0.75"/>')
    z('</g>')
    # sombra dentro del cráter
    z('<path d="M340 300 L380 470 Q500 500 620 470 L660 300 Q500 320 340 300 Z" fill="#000000" opacity="0.25"/>')
    if fuego:
        z(f'<ellipse cx="500" cy="440" rx="260" ry="140" fill="{z.rad((500, 440), 260, [(0, "#ff9a3a", 0.7), (1, "#ff6a1a", 0)])}"/>')
        rr = random.Random(5)
        for k in range(22):
            x = 380 + k * 11.5 + rr.uniform(-6, 6)
            y = 480 - abs(x - 500) * 0.12
            _llama(z, x, y, rr.uniform(60, 150), 40, rr)
        for k in range(10):
            _llama(z, 350 + k * 4, 300 + k * 17, rr.uniform(30, 60), 22, rr, 0.9)
            _llama(z, 650 - k * 4, 300 + k * 17, rr.uniform(30, 60), 22, rr, 0.9)
    z.guardar(textura=True)
    return _a(n)


def antorcha(n="antorcha"):
    """Antorcha encendida (240×640): palo de madera, trapo atado y llama."""
    z = Lz(n, 240, 640, **FUEGO)
    r = random.Random(3)
    z(f'<circle cx="120" cy="170" r="120" fill="{z.rad((120, 170), 120, [(0, "#ffb060", 0.6), (1, "#ff6a1a", 0)])}"/>')
    z(f'<path d="M108 240 L132 240 L128 630 L112 630 Z" fill="{z.lin((108, 0), (132, 0), [(0, "#c8884a"), (1, "#6a3a1a")])}"/>',
      f'<path d="M86 210 Q120 190 154 210 L146 290 Q120 300 94 290 Z" fill="{z.lin((86, 0), (154, 0), [(0, "#8a7a5a"), (1, "#3a3020")])}"/>',
      '<path d="M90 240 L150 236 M92 266 L148 262" stroke="#2a2010" stroke-width="5"/>')
    _llama(z, 120, 215, 190, 110, r)
    _llama(z, 100, 210, 120, 60, r)
    _llama(z, 142, 212, 130, 60, r)
    z.guardar(textura=False)
    return _a(n)


ING = _pj(nombre="ing", peinado="corto", pelo="#3a2a1e", top=mat("#3a5a8a", "#6a8ac0", "#1a2a48"), prenda="chaqueta",
           pant=mat("#3a5a8a", "#6a8ac0", "#1a2a48"), bota=mat("#2a2018"), edad=40, casco=dict(b="#e8e8e0", l="#ffffff", s="#9a9a90"),
           piel=dict(b="#e3b08c", s="#b07656", l="#f4cfae"), iris="#4a5a6a", barba="#3a2a1e")
GEO = _pj(nombre="geo", peinado="corto", pelo="#1a120c", top=mat("#8a7a4a", "#b8a870", "#4a3e20"), prenda="chaqueta",
           pant=mat("#4a4030", "#6a5a44", "#24200a"), bota=mat("#5a3a22"), edad=50, piel=dict(b="#c98d66", s="#94603f", l="#e5b48e"),
           iris="#2a1a10")
TRAJE = _pj(nombre="traje", peinado="corto", pelo="#3a2a1e", top=mat("#b8bec8", "#f2f4f8", "#5a606a"), prenda="rescate",
             pant=mat("#b8bec8", "#f2f4f8", "#5a606a"), bota=mat("#6a6e78"), edad=45, casco=dict(b="#d8dce2", l="#ffffff", s="#7a8088"),
             piel=dict(b="#e3b08c", s="#b07656", l="#f4cfae"), iris="#4a5a6a")


def p_ingeniero(n="ingeniero"):
    """Ingeniero genérico de frente con casco blanco y mono azul (sin insignias), señalando con una mano (560×980)."""
    w, h, u = 560, 980, 108
    z = IP._cuadro(n, w, h, DIA)
    suelo = h - 25
    Pv = (w / 2, suelo - pie_suelo(u))
    sombra_suelo(z, w / 2, suelo - 6, 1.4 * u)
    figura(z, Pv, u, ING, "frente", cab=dict(ex="concentrada", ang=3, casco=True, frontal=None),
           brazos=[dict(lado="L", a1=-8, a2=-3, mano=dict(t="lado", c=0.45, pal=1)),
                   dict(lado="R", a1=60, a2=90, ah=100, mano=dict(t="lado", c=0.6, pal=-1))],
           piernas=[dict(lado="L", a1=-5, a2=-1, pie=dict(vista="frente")), dict(lado="R", a1=5, a2=1, pie=dict(vista="frente"))])
    z.guardar()
    return _a(n)


def p_geologo(n="geologo"):
    """Geólogo genérico de frente con chaqueta caqui y una libreta (560×980)."""
    w, h, u = 560, 980, 108
    z = IP._cuadro(n, w, h, DIA)
    suelo = h - 25
    Pv = (w / 2, suelo - pie_suelo(u))
    sombra_suelo(z, w / 2, suelo - 6, 1.4 * u)
    obj = (Pv[0] + 0.05 * u, Pv[1] - 1.45 * u)
    figura(z, Pv, u, GEO, "frente", cab=dict(ex="habla", ang=-3),
           brazos=[dict(lado="L", obj=(obj[0] - 0.3 * u, obj[1]), flex=1, ah=60, mano=dict(t="lado", c=0.5, pal=1)),
                   dict(lado="R", obj=(obj[0] + 0.3 * u, obj[1]), flex=-1, ah=-60, mano=dict(t="lado", c=0.5, pal=-1), z=31)],
           piernas=[dict(lado="L", a1=-5, a2=-1, pie=dict(vista="frente")), dict(lado="R", a1=5, a2=1, pie=dict(vista="frente"))])
    x, y = obj
    z(f'<rect x="{F(x - 60)}" y="{F(y - 70)}" width="120" height="90" rx="6" fill="#f2ead8" stroke="#8a7a5a" stroke-width="3"/>',
      f'<path d="M{F(x - 40)} {F(y - 45)} L{F(x + 40)} {F(y - 45)} M{F(x - 40)} {F(y - 25)} L{F(x + 30)} {F(y - 25)} M{F(x - 40)} {F(y - 5)} L{F(x + 20)} {F(y - 5)}" stroke="#a89a7a" stroke-width="3"/>')
    z.guardar()
    return _a(n)


def p_explorador(n="explorador"):
    """Explorador con traje plateado contra el calor, casco y arnés, colgado de una cuerda con las dos manos arriba (560×1200)."""
    w, h, u = 560, 1200, 108
    z = IP._cuadro(n, w, h, FUEGO)
    Pv = (w / 2, 820)
    manos = (Pv[0], Pv[1] - 4.55 * u)
    z(f'<path d="M{F(manos[0])} 0 L{F(manos[0])} {F(Pv[1] - 0.2 * u)}" stroke="#d8c8a0" stroke-width="12"/>',
      f'<path d="M{F(manos[0])} 0 L{F(manos[0])} {F(Pv[1] - 0.2 * u)}" stroke="#7a6a4a" stroke-width="4" stroke-dasharray="10 10"/>')
    figura(z, Pv, u, TRAJE, "frente", cab=dict(ex="concentrada", ang=0, casco=True, frontal="on"),
           brazos=[dict(lado="L", obj=(manos[0] - 0.12 * u, manos[1] + 0.2 * u), flex=1, ah=90, mano=dict(t="lado", c=0.6, pal=1)),
                   dict(lado="R", obj=(manos[0] + 0.12 * u, manos[1] - 0.2 * u), flex=-1, ah=-90, mano=dict(t="lado", c=0.6, pal=-1), z=31)],
           piernas=[dict(lado="L", a1=-14, a2=8, pie=dict(vista="frente")), dict(lado="R", a1=10, a2=-4, pie=dict(vista="frente"))])
    # arnés
    z(f'<path d="M{F(Pv[0] - 0.55 * u)} {F(Pv[1] - 0.1 * u)} Q{F(Pv[0])} {F(Pv[1] + 0.25 * u)} {F(Pv[0] + 0.55 * u)} {F(Pv[1] - 0.1 * u)}" stroke="#e8a020" stroke-width="16" fill="none"/>',
      f'<path d="M{F(Pv[0] - 0.4 * u)} {F(Pv[1] - 1.9 * u)} L{F(Pv[0])} {F(Pv[1] - 0.05 * u)} L{F(Pv[0] + 0.4 * u)} {F(Pv[1] - 1.9 * u)}" stroke="#e8a020" stroke-width="12" fill="none"/>',
      f'<circle cx="{F(Pv[0])}" cy="{F(Pv[1] - 0.05 * u)}" r="14" fill="#c8ccd4" stroke="#5a606a" stroke-width="4"/>')
    # visera reflectante dorada
    z.guardar()
    return _a(n)


def carpeta(n="carpeta"):
    """Carpeta de archivo abierta (760×560) con hojas en blanco: no hay documentos."""
    z = Lz(n, 760, 560, **SALA)
    z('<ellipse cx="380" cy="530" rx="340" ry="22" fill="#000000" opacity="0.25"/>',
      f'<path d="M40 90 L360 70 L380 500 L60 520 Z" fill="{z.lin((40, 0), (380, 0), [(0, "#e8c88a"), (1, "#b8945a")])}"/>',
      f'<path d="M400 70 L720 90 L700 520 L380 500 Z" fill="{z.lin((380, 0), (720, 0), [(0, "#c8a46a"), (1, "#f0d098")])}"/>',
      '<path d="M380 70 L380 500" stroke="#8a6a3a" stroke-width="6"/>')
    for k in range(3):
        z(f'<path d="M{410 + k * 6} {100 + k * 6} L{690 - k * 4} {116 + k * 6} L{672 - k * 4} {490 - k * 4} L{396 + k * 6} {474 - k * 4} Z" fill="#fbf8f0" stroke="#d8d0c0" stroke-width="2"/>')
    z('<path d="M80 110 L340 94 L356 470 L96 488 Z" fill="#fbf8f0" stroke="#d8d0c0" stroke-width="2"/>')
    z.guardar(textura=True)
    return _a(n)


def pozo_gas(n="pozo_gas"):
    """Cabeza de pozo de gas genérica (620×760): tubo vertical con válvulas rojas, tubería que sale de lado, sobre una losa."""
    z = Lz(n, 620, 760, **DIA)
    z('<ellipse cx="310" cy="730" rx="280" ry="22" fill="#000000" opacity="0.3"/>',
      f'<rect x="80" y="650" width="460" height="70" fill="{z.lin((0, 650), (0, 720), [(0, "#c8c0b0"), (1, "#6a6458")])}"/>')
    g = z.lin((0, 0), (1, 0), [(0, "#dfe4ea"), (0.5, "#8a929c"), (1, "#4a5058")])
    z(f'<rect x="270" y="120" width="80" height="540" fill="{z.lin((270, 0), (350, 0), [(0, "#dfe4ea"), (0.5, "#8a929c"), (1, "#4a5058")])}"/>',
      f'<rect x="350" y="380" width="270" height="60" fill="{z.lin((0, 380), (0, 440), [(0, "#dfe4ea"), (0.5, "#8a929c"), (1, "#4a5058")])}"/>')
    for y in (200, 330, 520):
        z(f'<rect x="240" y="{y}" width="140" height="40" rx="6" fill="#5a626c"/>')
    for (x, y) in ((310, 150), (310, 290), (480, 350)):
        z(f'<circle cx="{x}" cy="{y}" r="44" fill="none" stroke="#c8302a" stroke-width="12"/>',
          f'<path d="M{x - 44} {y} L{x + 44} {y} M{x} {y - 44} L{x} {y + 44}" stroke="#c8302a" stroke-width="8"/>',
          f'<circle cx="{x}" cy="{y}" r="10" fill="#8a1a14"/>')
    z('<rect x="560" y="370" width="30" height="80" rx="4" fill="#5a626c"/>',
      '<path d="M282 130 L282 650" stroke="#ffffff" stroke-width="6" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def llamita(n, fot=0):
    """Llamas pequeñas sobre un trozo de suelo (600×400): lo que queda hoy."""
    z = Lz(n, 600, 400, **FUEGO)
    r = random.Random(50 + fot)
    z(f'<ellipse cx="300" cy="330" rx="280" ry="60" fill="{z.rad((300, 330), 280, [(0, "#5a2a14"), (1, "#1a0a06", 0)])}"/>',
      f'<ellipse cx="300" cy="300" rx="200" ry="90" fill="{z.rad((300, 300), 200, [(0, "#ff8a3a", 0.5), (1, "#ff6a1a", 0)])}"/>')
    for x in (190, 260, 330, 400):
        _llama(z, x + r.uniform(-8, 8), 330, r.uniform(70, 130), 50, r)
    for _ in range(20):
        z(f'<ellipse cx="{F(r.uniform(40, 560))}" cy="{F(r.uniform(320, 380))}" rx="{F(r.uniform(10, 26))}" ry="{F(r.uniform(5, 10))}" fill="{r.choice(("#3a2a1a", "#5a4028", "#2a1a10"))}"/>')
    z.guardar(textura=True)
    return _a(n)


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # piezas y fondos de los bancos del 2026-12-09 y 2026-12-10 (cargados por ruta)
    if not os.path.exists(os.path.join(dirsvg, "bg_desierto.svg")):
        Bc = _carga("ilus_1209c", "2026-12-09-banco-c")
        Bh = _carga("ilus_1209h", "2026-12-09-banco-h")
        Bj = _carga("ilus_1209j", "2026-12-09-banco-j")
        Bf = _carga("ilus_1209f", "2026-12-09-banco-f")
        Bi = _carga("ilus_1210i", "2026-12-10-banco-i")
        Be = _carga("ilus_1210e", "2026-12-10-banco-e")
        ilus.OUT = dirsvg
        Bh.papilas(); Bj.metano_mol(); Bf.revista()
        Bc.bacilo("bact_calor", "a", ("#ffc88a", "#e07a2a", "#7a3010"))
        Bc.bacilo("bact_calor", "b", ("#ffc88a", "#e07a2a", "#7a3010"))
        for i, (f, nombre) in enumerate(((Bi.bg_desierto, "bg_desierto"), (Bc.bg_lab, "bg_lab"), (Be.bg_cumbre_noche, "bg_cumbre_noche"))):
            L = IE.Lienzo(nombre, 1080, 1920, 9800 + i * 13)
            f(L)
            L.guardar(dirsvg, nombre)
    ilus.OUT = dirsvg
    # 01
    for k, b in zip("abc", (0, 26, 58)):
        mano_unas(f"mano_unas_{k}", b)
    pie_unas("pie_unas_a", 0); pie_unas("pie_unas_b", 12)
    dedo_corte(); teclado(); martillo(); bandera_meta()
    _a(busto("medico_joven", MEDICO, "concentrada", luz=SALA))
    _a(busto("medico_viejo", MEDICO_V, "sorpresa", luz=SALA))
    # 02
    for k in range(3):
        vaso_gas(f"vaso_gas_{'abc'[k]}", k)
    burbuja(); mol_co2(); mol_h2co3(); proton(); enzima(); lengua()
    boton_gustativo(); boton_gustativo("boton_gustativo_on", True); chispa(); camara_presion(); pastilla(); p_montanero()
    # 03
    for k in range(3):
        crater_fuego(f"crater_fuego_{'abc'[k]}", k)
    torre_perf(); crater_corte_gas("crater_corte_gas"); crater_corte_gas("crater_corte_fuego", True); antorcha()
    p_ingeniero(); p_geologo(); p_explorador(); carpeta(); pozo_gas(); llamita("llamita_a", 0); llamita("llamita_b", 1)
    fondos = ((bg_karakum_noche, {}, "bg_karakum_noche"), (bg_karakum_dia, {}, "bg_karakum_dia"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9960 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
