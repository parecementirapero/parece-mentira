"""Ilustraciones del lote 2026-12-09-banco-k (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12)
y añade solo las piezas nuevas: 01 el microondas y la chocolatina · 02 el ornitorrinco que brilla · 03 el primer selfie (1839).
Personas genéricas (no son retratos de nadie real) y sin marcas.
Uso: python3 ilus_1209k.py DIR_SVG"""
import importlib.util, math, os, random, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_personajes as IP  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, figura, _pj, mat, F, sombra_suelo, pie_suelo, PIEL2, PIEL4, mix  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T03 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T03)
T25 = T03.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
LAB = dict(luz=(-0.5, -0.85), rim="#ffd9a0")
UV = dict(luz=(-0.4, -0.9), rim="#c89aff")
NOCHE = dict(luz=(-0.4, -0.9), rim="#9fc4ff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _leer(n):
    return open(os.path.join(ilus.OUT, n + ".svg")).read()


def _encima(src, dst, svg):
    t = _leer(src)
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


def _filtrada(src, dst, filtro):
    """Copia de la pieza `src` con todo su dibujo pasado por un filtro SVG (`filtro` = contenido de <filter id="ff">)."""
    t = _leer(src)
    m = re.search(r"<svg[^>]*>", t)
    i = t.rfind("</svg>")
    cuerpo = t[m.end():i]
    t2 = t[:m.end()] + f'<defs><filter id="ff{dst}" x="-15%" y="-15%" width="130%" height="130%" color-interpolation-filters="sRGB">{filtro}</filter></defs>' \
        + f'<g filter="url(#ff{dst})">{cuerpo}</g>' + t[i:]
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t2)
    return _a(dst)


def _hex(c):
    c = c.lstrip("#")
    return [int(c[k:k + 2], 16) / 255 for k in (0, 2, 4)]


def fluorescente(src, dst, color="#38ffd8", halo=14, fuerza=1.0):
    """La misma pieza vista con luz ultravioleta: el pelaje claro devuelve luz de `color` y brilla con un halo;
    lo oscuro (pico, ojos, nariz) se queda oscuro."""
    r, g, b = _hex(color)
    k = 2.1 * fuerza

    def fila(c):
        return f"{c * 0.30 * k:.3f} {c * 0.55 * k:.3f} {c * 0.15 * k:.3f} 0 {-0.17 * c:.3f}"
    filtro = (f'<feColorMatrix in="SourceGraphic" type="matrix" values="{fila(r)}  {fila(g)}  {fila(b)}  0 0 0 1 0" result="c"/>'
              f'<feGaussianBlur in="c" stdDeviation="{halo}" result="h"/>'
              '<feComponentTransfer in="h" result="h2"><feFuncA type="linear" slope="0.9"/></feComponentTransfer>'
              '<feMerge><feMergeNode in="h2"/><feMergeNode in="c"/></feMerge>')
    return _filtrada(src, dst, filtro)


def plata(src, dst):
    """La pieza como imagen de daguerrotipo: gris plateado, contraste suave y un velo azulado."""
    filtro = ('<feColorMatrix in="SourceGraphic" type="matrix" values="0.25 0.5 0.12 0 0.12  0.25 0.5 0.12 0 0.13  0.27 0.52 0.14 0 0.16  0 0 0 1 0"/>')
    return _filtrada(src, dst, filtro)


# =========================================================================== 01 · el microondas
def choco(n, derrite=0.0):
    """Barra de chocolate a medio desenvolver (sin marca), 700×420. `derrite` 0..1: la punta se ablanda, se dobla y gotea."""
    w, h = 700, 420
    z = Lz(n, w, h, **LAB)
    d = derrite
    sombra_suelo(z, 350, 360, 280, 26, op=0.35)
    # charco que crece bajo la punta
    if d > 0:
        z(f'<ellipse cx="{F(170 - 20 * d)}" cy="{F(352)}" rx="{F(40 + 90 * d)}" ry="{F(8 + 16 * d)}" fill="{z.rad((170, 350), 130, [(0, "#5a2e14"), (1, "#3a1a08")])}"/>')
    # envoltorio (papel rojo apagado y papel plata asomando)
    z(f'<path d="M330 150 L640 132 Q668 132 668 160 L668 292 Q668 318 640 318 L330 300 Z" fill="{z.lin((0, 132), (0, 318), [(0, "#e05a3a"), (0.45, "#b8301e"), (1, "#6a160c")])}"/>',
      '<path d="M340 160 L640 144" stroke="#ff9a80" stroke-width="8" opacity="0.6" stroke-linecap="round"/>',
      '<path d="M420 170 L420 296 M520 164 L520 304" stroke="#6a160c" stroke-width="3" opacity="0.45"/>',
      '<path d="M300 148 L350 140 L362 160 L340 176 L366 198 L338 222 L364 246 L336 270 L360 300 L300 306 Z" fill="#d8dce2"/>',
      '<path d="M306 152 L346 146 L352 160" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.8"/>')
    # chocolate: onzas; la punta izquierda se dobla hacia abajo al derretirse
    sag = 70 * d
    top = f"M80 {F(170 + sag * 0.9)} Q190 {F(150 + sag * 0.3)} 310 150 L310 300 Q190 {F(300 + sag * 0.5)} 80 {F(300 + sag)} Z"
    z(f'<path d="{top}" fill="{z.lin((0, 150), (0, 320), [(0, "#8a4a26"), (0.5, "#6a3418"), (1, "#3a1a0a")])}"/>')
    cl = z.clip(top)
    z(f'<g clip-path="{cl}">')
    for i in range(4):   # surcos de las onzas, cada vez más borrados
        x = 110 + i * 58
        z(f'<path d="M{x} 140 L{F(x - 6 * d)} 330" stroke="#3a1a0a" stroke-width="7" opacity="{0.7 * (1 - d):.2f}"/>',
          f'<path d="M{x + 6} 140 L{x + 6} 330" stroke="#b07048" stroke-width="3" opacity="{0.6 * (1 - d):.2f}"/>')
    z(f'<path d="M80 {F(175 + sag * 0.9)} Q190 {F(156 + sag * 0.3)} 310 156" stroke="#c88a5a" stroke-width="8" fill="none" opacity="0.7"/>',
      f'<ellipse cx="{F(150)}" cy="{F(220 + sag * 0.6)}" rx="{F(60 * d + 1)}" ry="{F(20 * d + 1)}" fill="#c89070" opacity="{0.55 * d:.2f}"/>',
      '</g>')
    # gotas que caen de la punta
    for j, (gx, lg) in enumerate(((95, 1.0), (140, 0.7), (190, 0.45), (240, 0.25))):
        L = lg * d * 70
        if L < 4:
            continue
        y0 = 300 + sag * (1 - (gx - 80) / 230) - 4
        z(f'<path d="M{gx - 12} {F(y0)} Q{gx - 10} {F(y0 + L)} {gx} {F(y0 + L + 16)} Q{gx + 10} {F(y0 + L)} {gx + 12} {F(y0)} Z" fill="#5a2a10"/>',
          f'<ellipse cx="{gx - 3}" cy="{F(y0 + L)}" rx="3" ry="6" fill="#c88a5a" opacity="0.7"/>')
    z.guardar(textura=True)
    return _a(n)


def magnetron(n="magnetron"):
    """Magnetrón: tubo de cobre con aletas de refrigeración, imanes y la salida de antena arriba (560×620)."""
    w, h = 560, 620
    z = Lz(n, w, h, **LAB)
    sombra_suelo(z, 280, 590, 220, 24, op=0.4)
    cobre = z.lin((120, 0), (440, 0), [(0, "#7a3a1a"), (0.3, "#e08a50"), (0.55, "#ffc08a"), (0.8, "#b05a2a"), (1, "#5a2a10")])
    # imanes (bloques grises arriba y abajo)
    for y in (150, 430):
        z(f'<rect x="110" y="{y}" width="340" height="70" rx="10" fill="{z.lin((110, 0), (450, 0), [(0, "#3a3e46"), (0.4, "#8a909a"), (1, "#2a2d33")])}"/>',
          f'<rect x="110" y="{y}" width="340" height="12" rx="6" fill="#c8ccd4" opacity="0.6"/>')
    # cuerpo de cobre
    z(f'<rect x="150" y="215" width="260" height="220" rx="18" fill="{cobre}"/>')
    for k in range(9):   # aletas
        y = 228 + k * 23
        z(f'<rect x="90" y="{y}" width="380" height="9" rx="4" fill="{cobre}"/>',
          f'<rect x="90" y="{y}" width="380" height="3" rx="2" fill="#ffe0c0" opacity="0.6"/>')
    # antena de salida y su brillo
    z('<rect x="262" y="40" width="36" height="115" rx="8" fill="#c8ccd4"/><rect x="268" y="40" width="10" height="115" fill="#ffffff" opacity="0.6"/>',
      '<rect x="246" y="20" width="68" height="34" rx="10" fill="#8a909a"/>',
      f'<circle cx="280" cy="30" r="70" fill="{z.rad((280, 30), 70, [(0, "#ffe9a0", 0.7), (1, "#ffe9a0", 0)])}"/>')
    # cables
    z('<path d="M450 400 Q530 420 540 520" stroke="#2a2a2a" stroke-width="12" fill="none"/><path d="M110 400 Q30 430 30 540" stroke="#8a2a1a" stroke-width="12" fill="none"/>')
    z.guardar(textura=True)
    return _a(n)


def radar(n="radar"):
    """Antena de radar de los años 40: plato parabólico en un soporte (760×860)."""
    w, h = 760, 860
    z = Lz(n, w, h, **LAB)
    sombra_suelo(z, 380, 830, 260, 26, op=0.4)
    z(f'<path d="M300 830 L340 520 L420 520 L460 830 Z" fill="{z.lin((300, 0), (460, 0), [(0, "#4a5058"), (0.4, "#9aa2ac"), (1, "#3a4048")])}"/>',
      '<rect x="270" y="800" width="220" height="34" rx="8" fill="#2e3238"/>',
      '<rect x="360" y="420" width="40" height="120" fill="#6a7078"/>')
    z(f'<g transform="rotate(-18 380 330)"><ellipse cx="380" cy="330" rx="330" ry="150" fill="{z.lin((50, 0), (710, 0), [(0, "#cfd6de"), (0.5, "#8a96a4"), (1, "#4a5462")])}"/>'
      f'<ellipse cx="380" cy="320" rx="300" ry="122" fill="{z.rad((330, 300), 320, [(0, "#eef2f6"), (0.7, "#a8b2be"), (1, "#6a7480")])}"/>')
    for k in range(1, 6):
        z(f'<ellipse cx="380" cy="320" rx="{60 * k}" ry="{24 * k}" fill="none" stroke="#7a8490" stroke-width="2" opacity="0.5"/>')
    z('<path d="M380 320 L380 120" stroke="#4a5058" stroke-width="10"/><circle cx="380" cy="110" r="22" fill="#2e3238"/>',
      '<path d="M240 260 L380 120 L520 260" stroke="#4a5058" stroke-width="5" fill="none"/></g>')
    z.guardar(textura=True)
    return _a(n)


def bolsillo_bata(n, derretido=False):
    """Bolsillo de una bata blanca de laboratorio con la barra de chocolate asomando (640×700); `derretido`: mancha marrón."""
    w, h = 640, 700
    z = Lz(n, w, h, **LAB)
    z(f'<rect x="0" y="0" width="{w}" height="{h}" rx="30" fill="{z.lin((0, 0), (w, h), [(0, "#f6f4ee"), (0.6, "#e2ded4"), (1, "#bdb8ac")])}"/>')
    for k in range(7):   # pliegues de la tela
        x = 40 + k * 90
        z(f'<path d="M{x} 0 Q{x + 20} 350 {x - 10} 700" stroke="#c8c2b4" stroke-width="5" fill="none" opacity="0.4"/>')
    # la barra dentro del bolsillo
    z(f'<g transform="rotate(-8 330 260)"><rect x="230" y="120" width="190" height="300" rx="10" fill="{z.lin((230, 0), (420, 0), [(0, "#b8301e"), (0.5, "#e05a3a"), (1, "#6a160c")])}"/>'
      '<rect x="230" y="120" width="190" height="50" rx="10" fill="#d8dce2"/></g>')
    bol = "M110 300 L530 300 L520 640 Q320 680 120 640 Z"
    z(f'<path d="{bol}" fill="{z.lin((0, 300), (0, 660), [(0, "#fbfaf6"), (1, "#d6d0c4")])}"/>',
      '<path d="M110 300 L530 300" stroke="#a8a294" stroke-width="10"/>',
      '<path d="M128 318 L512 318 M126 330 L132 630 M514 330 L506 630" stroke="#b8b2a4" stroke-width="3" stroke-dasharray="14 10" fill="none"/>')
    if derretido:
        r = random.Random(3)
        cl = z.clip(bol)
        z(f'<g clip-path="{cl}"><path d="M240 300 Q330 330 420 300 L440 430 Q420 470 400 520 Q385 560 370 520 Q350 470 330 500 Q305 545 290 495 Q270 440 250 460 Q230 480 228 420 Z" '
          f'fill="{z.rad((330, 380), 200, [(0, "#4a200c", 0.95), (0.7, "#6a3418", 0.85), (1, "#8a5030", 0.4)])}"/>')
        for _ in range(8):
            z(f'<circle cx="{F(r.uniform(260, 420))}" cy="{F(r.uniform(340, 480))}" r="{F(r.uniform(3, 8))}" fill="#c88a5a" opacity="0.5"/>')
        z('</g>')
    z.guardar(textura=True)
    return _a(n)


def maiz(n="maiz"):
    """Grano de maíz amarillo (140×160)."""
    z = Lz(n, 140, 160, **LAB)
    z(f'<path d="M70 10 Q130 30 120 100 Q110 150 70 152 Q30 150 20 100 Q10 30 70 10 Z" fill="{z.rad((60, 60), 100, [(0, "#ffe27a"), (0.6, "#f2b020"), (1, "#a8700a")])}"/>',
      '<path d="M58 140 L70 152 L82 140 Q70 146 58 140 Z" fill="#fff4d0" opacity="0.9"/><ellipse cx="55" cy="50" rx="14" ry="22" fill="#ffffff" opacity="0.5"/>')
    z.guardar(textura=False)
    return _a(n)


def palomita(n="palomita", sem=1):
    """Palomita reventada: nube blanca crujiente con el centro amarillo (220×200)."""
    z = Lz(n, 220, 200, **LAB)
    r = random.Random(sem)
    for _ in range(9):
        x, y, rr = r.uniform(55, 165), r.uniform(55, 145), r.uniform(32, 50)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="{z.rad((x - rr * 0.3, y - rr * 0.3), rr * 1.2, [(0, "#ffffff"), (0.7, "#fbf2dc"), (1, "#d8c8a0")])}"/>')
    z('<path d="M120 150 l10 -14 l12 10 l-6 14 Z" fill="#e8a820" opacity="0.85"/>')
    z.guardar(textura=False)
    return _a(n)


def tetera(n="tetera"):
    """Tetera de metal con un agujero en un lado (por ahí entran las ondas), 640×560."""
    w, h = 640, 560
    z = Lz(n, w, h, **LAB)
    sombra_suelo(z, 320, 530, 230, 24, op=0.4)
    metal = z.lin((100, 0), (540, 0), [(0, "#4a5058"), (0.3, "#c8d0da"), (0.5, "#f2f6fa"), (0.75, "#8a94a0"), (1, "#3a4048")])
    z(f'<path d="M520 300 Q620 250 620 150 Q600 230 540 250 Z" fill="{metal}"/>',   # pitorro
      f'<path d="M120 520 Q90 300 180 220 Q320 160 460 220 Q550 300 520 520 Z" fill="{metal}"/>',
      f'<ellipse cx="320" cy="215" rx="140" ry="36" fill="#8a94a0"/><ellipse cx="320" cy="205" rx="40" ry="18" fill="#2e3238"/>',
      '<path d="M200 200 Q320 40 440 200" stroke="#2e3238" stroke-width="18" fill="none" stroke-linecap="round"/>',
      '<path d="M210 190 Q320 60 430 190" stroke="#8a94a0" stroke-width="5" fill="none" opacity="0.7"/>',
      '<path d="M160 280 Q150 380 175 480" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.5" stroke-linecap="round"/>')
    # el agujero recortado
    z('<ellipse cx="380" cy="380" rx="62" ry="54" fill="#141618"/><ellipse cx="380" cy="380" rx="62" ry="54" fill="none" stroke="#e8eef4" stroke-width="5"/>',
      '<path d="M322 360 L330 352 L338 362 M420 340 L430 334 L436 344" stroke="#e8eef4" stroke-width="3" fill="none"/>',
      f'<ellipse cx="385" cy="392" rx="28" ry="34" fill="{z.rad((378, 380), 34, [(0, "#fffaf0"), (1, "#d8ccb0")])}"/>')   # el huevo dentro
    z.guardar(textura=True)
    return _a(n)


def huevo(n="huevo"):
    z = Lz(n, 240, 300, **LAB)
    sombra_suelo(z, 120, 285, 80, 12, op=0.35)
    z(f'<path d="M120 20 Q210 30 215 170 Q210 275 120 280 Q30 275 25 170 Q30 30 120 20 Z" fill="{z.rad((95, 110), 200, [(0, "#fffaf0"), (0.6, "#f0e6d0"), (1, "#bfae8c")])}"/>',
      '<ellipse cx="85" cy="100" rx="22" ry="40" fill="#ffffff" opacity="0.7"/>')
    z.guardar(textura=True)
    return _a(n)


def explota(n="explota", sem=4):
    """Estallido del huevo: salpicadura amarilla y blanca con trozos de cáscara (700×600)."""
    w, h = 700, 600
    z = Lz(n, w, h, **LAB)
    r = random.Random(sem)
    pts = []
    for k in range(22):
        a = k / 22 * math.tau
        rr = r.uniform(150, 280) if k % 2 else r.uniform(90, 140)
        pts.append((350 + rr * math.cos(a), 300 + rr * 0.82 * math.sin(a)))
    d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts) + " Z"
    z(f'<path d="{d}" fill="#fff8e6" opacity="0.95"/>',
      f'<circle cx="350" cy="300" r="105" fill="{z.rad((330, 285), 110, [(0, "#ffe680"), (0.6, "#f6b81a"), (1, "#d08a0a")])}"/>',
      '<ellipse cx="320" cy="270" rx="34" ry="20" fill="#ffffff" opacity="0.6"/>')
    for _ in range(16):
        a = r.uniform(0, math.tau)
        rr = r.uniform(170, 300)
        x, y = 350 + rr * math.cos(a), 300 + rr * 0.8 * math.sin(a)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(8, 22))}" fill="{r.choice(("#f6b81a", "#fff8e6", "#ffe680"))}"/>')
    for _ in range(7):   # cáscara
        a = r.uniform(0, math.tau)
        rr = r.uniform(200, 300)
        x, y = 350 + rr * math.cos(a), 300 + rr * 0.8 * math.sin(a)
        z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(20, 36))} {F(r.uniform(-12, 12))} l{F(r.uniform(-10, 4))} {F(r.uniform(18, 30))} Z" fill="#efe2c4" stroke="#bfae8c" stroke-width="2"/>')
    z.guardar(textura=False)
    return _a(n)


def micro_1947(n="micro_1947"):
    """El primer horno de microondas: un armario de metal de casi dos metros con puerta, mandos y tubos de agua (520×1100)."""
    w, h = 520, 1100
    z = Lz(n, w, h, **LAB)
    sombra_suelo(z, 260, 1080, 230, 22, op=0.4)
    caja = z.lin((40, 0), (480, 0), [(0, "#5a6a74"), (0.25, "#a8b8c2"), (0.5, "#cdd8de"), (0.8, "#7a8a94"), (1, "#3a4a54")])
    z(f'<rect x="40" y="40" width="440" height="1030" rx="16" fill="{caja}"/>',
      '<rect x="40" y="40" width="440" height="18" rx="9" fill="#e8f0f4" opacity="0.6"/>')
    # puerta del horno con ventanilla
    z(f'<rect x="80" y="420" width="360" height="300" rx="10" fill="{z.lin((80, 0), (440, 0), [(0, "#6a7a84"), (0.5, "#b8c6ce"), (1, "#5a6a74")])}"/>',
      f'<rect x="120" y="460" width="280" height="200" rx="8" fill="{z.lin((0, 460), (0, 660), [(0, "#2a3238"), (1, "#141a1e")])}"/>',
      '<path d="M140 480 L220 480 L150 600 Z" fill="#ffffff" opacity="0.12"/>',
      '<rect x="380" y="540" width="40" height="60" rx="10" fill="#3a4048"/>')
    # panel de mandos arriba
    z('<rect x="80" y="90" width="360" height="280" rx="10" fill="#4a5860"/>')
    for i, (x, y) in enumerate(((150, 170), (260, 170), (370, 170))):
        z(f'<circle cx="{x}" cy="{y}" r="40" fill="#e8ecef"/><circle cx="{x}" cy="{y}" r="32" fill="#2a2e34"/>'
          f'<path d="M{x} {y} L{x + 18 * math.cos(i * 1.4):.0f} {y - 22}" stroke="#ff5a3a" stroke-width="5"/>')
    for i, x in enumerate((140, 210, 280, 350)):
        z(f'<circle cx="{x}" cy="290" r="14" fill="{("#ff5a3a", "#5dff8a", "#ffd23f", "#e8ecef")[i]}"/>')
    # rejillas abajo y tubos del agua de refrigeración
    for k in range(8):
        z(f'<rect x="100" y="{780 + k * 26}" width="320" height="10" rx="5" fill="#3a4a54"/>')
    z('<path d="M480 260 Q520 260 515 400 L515 1060" stroke="#4a7a9a" stroke-width="18" fill="none"/><path d="M480 320 Q505 320 500 420 L500 1060" stroke="#2a5a7a" stroke-width="12" fill="none"/>')
    z.guardar(textura=True)
    return _a(n)


def micro_hoy(n="micro_hoy"):
    """Microondas de hoy, de encimera (760×460), sin marca."""
    w, h = 760, 460
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 380, 440, 330, 20, op=0.35)
    z(f'<rect x="30" y="40" width="700" height="390" rx="26" fill="{z.lin((0, 40), (0, 430), [(0, "#f4f6f8"), (1, "#bcc4cc")])}"/>',
      f'<rect x="60" y="70" width="480" height="330" rx="16" fill="{z.lin((60, 0), (540, 0), [(0, "#20262c"), (1, "#3a444c")])}"/>',
      '<path d="M90 90 L250 90 L110 300 Z" fill="#ffffff" opacity="0.1"/>',
      f'<ellipse cx="300" cy="360" rx="160" ry="22" fill="#5a646c" opacity="0.8"/>',
      '<rect x="570" y="80" width="130" height="50" rx="8" fill="#142018"/><rect x="580" y="90" width="110" height="30" rx="4" fill="#2a3a2a"/>')
    for i in range(3):
        for j in range(3):
            z(f'<rect x="{580 + j * 40}" y="{160 + i * 50}" width="30" height="30" rx="6" fill="#d8dee4"/>')
    z('<circle cx="635" cy="360" r="34" fill="#d8dee4"/><circle cx="635" cy="360" r="24" fill="#c0c8d0"/>')
    z.guardar(textura=True)
    return _a(n)


def patente(n="patente"):
    """Hoja de patente con el dibujo técnico de una caja con ondas y palomitas, y un sello (620×800). Sin letras."""
    w, h = 620, 800
    z = Lz(n, w, h, **SALA)
    z(f'<path d="M30 20 L590 30 L585 780 L35 770 Z" fill="{z.lin((0, 0), (620, 800), [(0, "#fbf6e8"), (1, "#e2d6b8")])}"/>',
      '<path d="M30 20 L590 30 L585 780 L35 770 Z" fill="none" stroke="#c8b890" stroke-width="3"/>')
    for k in range(4):
        z(f'<path d="M80 {70 + k * 22} L{F(540 - k * 60)} {70 + k * 22}" stroke="#7a6a4a" stroke-width="5" opacity="0.6"/>')
    z('<rect x="140" y="220" width="340" height="250" fill="none" stroke="#2a3a6a" stroke-width="5"/>',
      '<path d="M140 220 L200 180 L540 180 L480 220 M540 180 L540 420 L480 470" stroke="#2a3a6a" stroke-width="4" fill="none"/>')
    for k in range(3):
        z(f'<path d="M{170 + k * 18} {300 + k * 40} q20 -16 40 0 t40 0 t40 0" stroke="#2a3a6a" stroke-width="3" fill="none"/>')
    for x, y in ((330, 420), (380, 410), (420, 430)):
        z(f'<circle cx="{x}" cy="{y}" r="16" fill="none" stroke="#2a3a6a" stroke-width="3"/><circle cx="{x + 12}" cy="{y - 8}" r="11" fill="none" stroke="#2a3a6a" stroke-width="3"/>')
    for k in range(6):
        z(f'<path d="M80 {540 + k * 26} L{F(540 - (k % 3) * 40)} {540 + k * 26}" stroke="#7a6a4a" stroke-width="3" opacity="0.5"/>')
    z(f'<circle cx="480" cy="700" r="54" fill="{z.rad((470, 690), 56, [(0, "#e05a3a"), (1, "#8a1a0a")])}"/>',
      '<circle cx="480" cy="700" r="40" fill="none" stroke="#ffb090" stroke-width="3" stroke-dasharray="6 5"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_lab_1945(L, sem=1301):
    """Laboratorio de radares de los años 40: paredes verde grisáceo, bancos con aparatos, lámparas colgantes; suelo a y≈1420."""
    w, h = L.w, L.h
    ys = 1420
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#2a3832"), (0.6, "#4a5e54"), (1, "#5a6a5e")), h=ys))
    L.add(L.rect(L.lg((0, "#6a5a48"), (1, "#2a2018")), y=ys, h=h - ys))
    for k in range(9):   # tablas del suelo
        L.add(f'<path d="M-20 {ys + 20 + k * k * 7} L{w + 20} {ys + 20 + k * k * 7}" stroke="#2a2018" stroke-width="3" opacity="0.5"/>')
    L.add(f'<rect x="0" y="{ys - 380}" width="{w}" height="12" fill="#2a3832" opacity="0.6"/>')
    # ventanas altas con luz
    for x in (140, 560, 940):
        L.add(f'<rect x="{x - 110}" y="260" width="220" height="380" fill="#cfe4d8" opacity="0.5"/>',
              f'<path d="M{x} 260 L{x} 640 M{x - 110} 450 L{x + 110} 450" stroke="#2a3832" stroke-width="10"/>')
    L.add(L.luz(540, 400, 700, 400, "#fff2c8", 0.35))
    # estanterías y bancos con aparatos (osciloscopios, cajas, tubos)
    for x0 in (-20, 620):
        L.add(f'<rect x="{x0}" y="{ys - 330}" width="480" height="40" fill="#5a4636"/><rect x="{x0 + 20}" y="{ys - 290}" width="30" height="290" fill="#3a2c20"/>'
              f'<rect x="{x0 + 420}" y="{ys - 290}" width="30" height="290" fill="#3a2c20"/>')
        for j in range(3):
            bx = x0 + 40 + j * 140
            bh = r.uniform(120, 220)
            L.add(f'<rect x="{bx}" y="{ys - 330 - bh:.0f}" width="120" height="{bh:.0f}" rx="8" fill="{r.choice(("#3a4a44", "#4a4a52", "#5a5040"))}"/>',
                  f'<circle cx="{bx + 40}" cy="{ys - 330 - bh * 0.6:.0f}" r="26" fill="#9adf8a" opacity="0.55"/>'
                  f'<circle cx="{bx + 90}" cy="{ys - 330 - bh * 0.3:.0f}" r="10" fill="#e8d8b8"/>')
    for x in (300, 780):   # lámparas colgantes
        L.add(f'<path d="M{x} 0 L{x} 150" stroke="#1a1a1a" stroke-width="4"/><path d="M{x - 60} 190 Q{x} 130 {x + 60} 190 Z" fill="#2a3a30"/>',
              f'<ellipse cx="{x}" cy="192" rx="40" ry="10" fill="#fff2c8"/>')
        L.add(L.luz(x, 400, 260, 360, "#ffe9b0", 0.3))
    L.add(L.polvo(50, 0, 200, w, ys, "#fff1c8", 2.2, 0.45, sem))
    L.add(L.oscuridad(540, 900, 900, 1300, "#0a0e0c", 0.6, 0.0, 0.2))
    return {}


SPENCER = _pj(nombre="spencer", peinado="peinado60", pelo="#a8a49c", top=mat("#f2f0ea", "#ffffff", "#b8b4aa"), prenda="abrigo",
              pant=mat("#3a3a40"), calzado="zapato", bota=mat("#2a1d14"), edad=50, piel=PIEL4, iris="#4a6a8a")
COMPA = _pj(nombre="compa", peinado="corto", pelo="#2a1a10", top=mat("#f2f0ea", "#ffffff", "#b8b4aa"), prenda="abrigo",
            pant=mat("#3a3a40"), calzado="zapato", bota=mat("#2a1d14"), edad=32, piel=PIEL2)


def _yema_cara():
    """Huevo en la cara del compañero (coordenadas del busto 900×900)."""
    return ('<path d="M330 330 Q380 260 470 290 Q560 270 590 350 Q620 420 560 450 Q540 520 470 500 Q400 540 360 480 Q300 450 330 330 Z" fill="#fff8e6" opacity="0.92"/>'
            '<circle cx="470" cy="390" r="62" fill="#f6b81a"/><ellipse cx="452" cy="372" rx="20" ry="12" fill="#ffffff" opacity="0.6"/>'
            '<path d="M400 480 Q395 560 410 600 Q420 560 418 490 Z M540 460 Q550 520 540 560 Q530 520 528 470 Z" fill="#f6c84a"/>'
            '<path d="M300 300 l24 -8 l-6 22 Z M620 330 l20 6 l-16 14 Z" fill="#efe2c4" stroke="#bfae8c" stroke-width="2"/>')


# =========================================================================== 02 · el ornitorrinco que brilla
def _orni(z, pata=0, ox=0, oy=0):
    """Ornitorrinco nadando de perfil hacia la izquierda (lienzo 1300×560). `pata` alterna la brazada."""
    piel = mat("#6a4a30", "#9a7450", "#3a2616")

    def T(x, y): return F(x + ox), F(y + oy)
    # cola de castor (plana) detrás
    z(f'<path d="M1000 300 Q1150 250 1260 290 Q1290 320 1260 350 Q1150 380 1000 340 Z" fill="{z.lin((1000, 250), (1000, 380), [(0, "#7a5638"), (1, "#3a2616")])}"/>',
      '<path d="M1040 300 Q1150 270 1250 300" stroke="#a88a68" stroke-width="5" fill="none" opacity="0.5"/>')
    # pata trasera (palmeada)
    a = 18 if pata else -14
    z(f'<g transform="rotate({a} 900 380)"><path d="M880 360 L960 470 L1010 450 L985 490 L930 500 L880 470 Z" fill="#4a3424"/></g>')
    # cuerpo
    cuerpo = "M300 300 Q330 200 520 190 Q760 175 920 220 Q1040 255 1030 320 Q1010 400 860 410 Q640 430 470 410 Q320 390 300 300 Z"
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 180), (0, 430), [(0, "#9a7450"), (0.4, "#7a5636"), (1, "#3a2616")])}"/>')
    cl = z.clip(cuerpo)
    r = random.Random(11)
    z(f'<g clip-path="{cl}">')
    for _ in range(260):   # pelaje
        x, y = r.uniform(300, 1040), r.uniform(185, 420)
        l = r.uniform(10, 22)
        z(f'<path d="M{F(x)} {F(y)} l{F(l)} {F(r.uniform(-3, 3))}" stroke="{r.choice(("#b8906a", "#5a3c24", "#8a6644"))}" stroke-width="2.5" opacity="0.55"/>')
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 180), (0, 300), [(0, "#ffffff", 0.22), (1, "#ffffff", 0)])}"/>', '</g>')
    # vientre más claro
    z('<path d="M420 395 Q640 420 860 400 Q700 435 470 420 Z" fill="#c8a47a" opacity="0.7"/>')
    # pata delantera (remo)
    a = -25 if pata else 20
    z(f'<g transform="rotate({a} 470 380)"><path d="M450 370 L400 480 L350 500 L380 510 L360 530 L420 520 L470 470 L500 380 Z" fill="#4a3424"/>'
      '<path d="M380 505 L430 470 M372 522 L440 480" stroke="#7a5a40" stroke-width="3"/></g>')
    # cabeza y pico de pato
    z(f'<path d="M190 300 Q200 250 300 240 Q330 300 300 360 Q220 350 190 300 Z" fill="#7a5636"/>',
      f'<path d="M40 290 Q60 255 200 262 Q215 300 200 338 Q60 345 40 315 Q30 302 40 290 Z" fill="{z.lin((0, 255), (0, 345), [(0, "#4a4a50"), (0.5, "#2e2e34"), (1, "#18181c")])}"/>',
      '<path d="M60 300 Q130 302 196 300" stroke="#101014" stroke-width="4" fill="none"/>',
      '<ellipse cx="70" cy="288" rx="6" ry="3" fill="#101014"/><path d="M60 272 Q120 262 190 268" stroke="#8a8a94" stroke-width="5" fill="none" opacity="0.6"/>',
      '<circle cx="238" cy="282" r="9" fill="#0e0a08"/><circle cx="235" cy="279" r="3" fill="#ffffff"/>')


def orni(n, pata=0):
    z = Lz(n, 1300, 560, **NOCHE)
    _orni(z, pata)
    z.guardar(textura=True)
    return _a(n)


def orni_piel(n="orni_piel"):
    """Ornitorrinco de museo, visto desde arriba, tumbado en el cajón con su etiqueta (520×1000)."""
    w, h = 520, 1000
    z = Lz(n, w, h, **SALA)
    r = random.Random(21)
    z(f'<path d="M200 640 Q260 980 320 640 Z" fill="#5a3c24"/>',   # cola
      f'<path d="M260 120 Q420 180 410 420 Q400 640 260 680 Q120 640 110 420 Q100 180 260 120 Z" fill="{z.lin((100, 0), (420, 0), [(0, "#4a3220"), (0.5, "#8a6644"), (1, "#3a2616")])}"/>')
    for _ in range(220):
        x, y = r.uniform(130, 390), r.uniform(150, 660)
        z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(-3, 3))} {F(r.uniform(10, 20))}" stroke="{r.choice(("#b8906a", "#4a3220", "#9a7450"))}" stroke-width="2.5" opacity="0.5"/>')
    for sx in (-1, 1):   # patas
        z(f'<path d="M{260 + sx * 140} 260 l{sx * 70} -30 l{sx * 10} 40 Z M{260 + sx * 130} 560 l{sx * 70} 30 l{sx * -10} 40 Z" fill="#3a2a1e"/>')
    z(f'<path d="M200 140 Q190 30 260 20 Q330 30 320 140 Z" fill="{z.lin((190, 0), (330, 0), [(0, "#2e2e34"), (0.5, "#5a5a64"), (1, "#18181c")])}"/>',
      '<rect x="300" y="760" width="160" height="90" rx="6" fill="#f2ead0" transform="rotate(12 380 800)"/>',
      '<path d="M310 780 L440 806 M306 800 L420 824 M302 820 L400 840" stroke="#7a6a4a" stroke-width="4" transform="rotate(0)" opacity="0.6"/>',
      '<path d="M300 700 Q330 740 330 770" stroke="#e8dcc0" stroke-width="3" fill="none"/>')
    z.guardar(textura=True)
    return _a(n)


def ardilla(n="ardilla"):
    """Ardilla voladora planeando, vista desde abajo y algo de lado, con la membrana extendida (820×640)."""
    w, h = 820, 640
    z = Lz(n, w, h, **NOCHE)
    mem = "M150 160 Q410 215 670 160 Q600 315 650 470 Q410 410 170 470 Q220 315 150 160 Z"
    z(f'<path d="M410 470 Q420 600 440 630 Q470 600 450 470 Z" fill="#7a6a5a"/>',   # cola plana
      f'<path d="{mem}" fill="{z.rad((400, 280), 420, [(0, "#d8ccbc"), (0.6, "#a8927a"), (1, "#5a4636")])}"/>',
      '<path d="M150 160 Q410 215 670 160 M170 470 Q410 410 650 470 M670 160 Q600 315 650 470 M150 160 Q220 315 170 470" stroke="#3a2a1e" stroke-width="6" fill="none" opacity="0.6"/>')
    z(f'<ellipse cx="410" cy="310" rx="110" ry="170" fill="{z.rad((400, 290), 170, [(0, "#f6efe4"), (1, "#c8b8a0")])}"/>')
    for x, y in ((150, 160), (670, 160), (170, 470), (650, 470)):
        z(f'<circle cx="{x}" cy="{y}" r="18" fill="#5a4636"/>')
    z('<ellipse cx="410" cy="150" rx="74" ry="64" fill="#b8a48a"/><ellipse cx="410" cy="170" rx="44" ry="34" fill="#f2ead8"/>',
      '<circle cx="380" cy="138" r="14" fill="#0e0a08"/><circle cx="440" cy="138" r="14" fill="#0e0a08"/>',
      '<circle cx="376" cy="134" r="5" fill="#ffffff"/><circle cx="436" cy="134" r="5" fill="#ffffff"/>',
      '<path d="M350 100 l-14 -40 l34 22 Z M470 100 l14 -40 l-34 22 Z" fill="#a8927a"/><ellipse cx="410" cy="172" rx="8" ry="6" fill="#3a2a1e"/>')
    z.guardar(textura=True)
    return _a(n)


def linterna_uv(n="linterna_uv"):
    """Linterna de luz ultravioleta (560×220), la luz sale por la derecha."""
    z = Lz(n, 560, 220, **UV)
    z(f'<rect x="40" y="70" width="330" height="80" rx="30" fill="{z.lin((0, 70), (0, 150), [(0, "#6a6e78"), (0.4, "#2a2c32"), (1, "#121316")])}"/>',
      f'<path d="M360 60 L470 40 L470 180 L360 160 Z" fill="{z.lin((0, 40), (0, 180), [(0, "#7a7e88"), (0.5, "#3a3c44"), (1, "#1a1b1f")])}"/>',
      f'<ellipse cx="470" cy="110" rx="22" ry="70" fill="{z.rad((470, 110), 70, [(0, "#f0d8ff"), (0.5, "#a65aff"), (1, "#5a1a9a")])}"/>',
      f'<circle cx="490" cy="110" r="90" fill="{z.rad((490, 110), 90, [(0, "#c890ff", 0.7), (1, "#c890ff", 0)])}"/>',
      '<rect x="150" y="96" width="40" height="28" rx="8" fill="#a65aff"/><path d="M60 84 L350 84" stroke="#ffffff" stroke-width="5" opacity="0.35"/>')
    for k in range(6):
        z(f'<path d="M{70 + k * 16} 72 L{70 + k * 16} 148" stroke="#0a0a0c" stroke-width="5" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def cajon(n="cajon"):
    """Cajón de museo abierto visto desde arriba: madera oscura y fondo claro (1000×760)."""
    w, h = 1000, 760
    z = Lz(n, w, h, **SALA)
    z(f'<rect x="20" y="20" width="960" height="720" rx="10" fill="{z.lin((0, 0), (1000, 0), [(0, "#5a3a22"), (0.5, "#8a5e3a"), (1, "#4a2e1a")])}"/>',
      f'<rect x="60" y="60" width="880" height="640" fill="{z.lin((0, 60), (0, 700), [(0, "#e8e2d4"), (1, "#c8c0ae")])}"/>',
      '<path d="M60 60 L940 60 L920 80 L80 80 Z" fill="#000000" opacity="0.18"/>',
      '<rect x="430" y="700" width="140" height="30" rx="10" fill="#c8a060"/>')
    z.guardar(textura=True)
    return _a(n)


def rapaz(n="rapaz"):
    """Ave rapaz nocturna en vuelo, alas abiertas, vista desde delante y abajo (900×520)."""
    w, h = 900, 520
    z = Lz(n, w, h, **NOCHE)
    for sx in (-1, 1):
        pts = f"M450 240 Q{450 + sx * 200} 120 {450 + sx * 430} 160 Q{450 + sx * 380} 230 {450 + sx * 420} 260 Q{450 + sx * 300} 280 {450 + sx * 340} 320 Q{450 + sx * 200} 320 450 300 Z"
        z(f'<path d="{pts}" fill="{z.lin((450, 120), (450, 330), [(0, "#8a7a68"), (1, "#3a3028")])}"/>')
        for k in range(5):
            x = 450 + sx * (250 + k * 34)
            z(f'<path d="M{x} {170 + k * 4} L{x + sx * 30} {250 + k * 10}" stroke="#2a221c" stroke-width="4" opacity="0.5"/>')
    z(f'<ellipse cx="450" cy="300" rx="70" ry="120" fill="{z.rad((440, 280), 120, [(0, "#c8b498"), (1, "#6a5a48")])}"/>',
      '<circle cx="450" cy="190" r="62" fill="#a8947a"/>',
      '<circle cx="425" cy="185" r="20" fill="#ffc83a"/><circle cx="475" cy="185" r="20" fill="#ffc83a"/>',
      '<circle cx="425" cy="185" r="10" fill="#0e0a08"/><circle cx="475" cy="185" r="10" fill="#0e0a08"/>',
      '<circle cx="421" cy="181" r="4" fill="#ffffff"/><circle cx="471" cy="181" r="4" fill="#ffffff"/>',
      '<path d="M440 205 L450 230 L460 205 Z" fill="#3a3028"/>',
      '<path d="M420 410 L400 450 M440 415 L435 455 M480 410 L500 450 M460 415 L465 455" stroke="#e0b040" stroke-width="7" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def koala(n="koala"):
    """Koala sentado abrazado a una rama (560×700)."""
    w, h = 560, 700
    z = Lz(n, w, h, **NOCHE)
    z(f'<path d="M400 0 Q380 350 420 700 L470 700 Q430 350 460 0 Z" fill="{z.lin((380, 0), (470, 0), [(0, "#5a4a3a"), (1, "#2a2018")])}"/>')
    z(f'<ellipse cx="300" cy="470" rx="150" ry="180" fill="{z.rad((270, 430), 200, [(0, "#c8c4c0"), (0.7, "#8a8480"), (1, "#4a4644")])}"/>',
      '<ellipse cx="300" cy="530" rx="80" ry="100" fill="#ece8e0"/>',
      '<path d="M380 380 Q460 380 460 420 Q420 440 380 430 Z M370 560 Q450 560 450 600 Q410 620 370 610 Z" fill="#7a7470"/>')
    z(f'<ellipse cx="290" cy="230" rx="140" ry="120" fill="{z.rad((270, 200), 150, [(0, "#d0ccc8"), (1, "#7a7470")])}"/>')
    for sx in (-1, 1):
        z(f'<circle cx="{290 + sx * 140}" cy="150" r="70" fill="#8a8480"/><circle cx="{290 + sx * 140}" cy="155" r="48" fill="#f2ece4"/>')
    z('<ellipse cx="290" cy="250" rx="38" ry="52" fill="#2a2628"/><ellipse cx="280" cy="232" rx="10" ry="16" fill="#6a6668"/>',
      '<circle cx="230" cy="215" r="12" fill="#0e0a08"/><circle cx="350" cy="215" r="12" fill="#0e0a08"/><circle cx="227" cy="211" r="4" fill="#fff"/><circle cx="347" cy="211" r="4" fill="#fff"/>')
    z.guardar(textura=True)
    return _a(n)


def wombat(n="wombat"):
    """Wombat de perfil, mirando a la izquierda (820×520)."""
    w, h = 820, 520
    z = Lz(n, w, h, **NOCHE)
    sombra_suelo(z, 420, 490, 320, 22, op=0.4)
    cuerpo = "M150 300 Q170 140 400 120 Q660 110 740 260 Q770 400 680 450 Q420 480 210 450 Q140 400 150 300 Z"
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 110), (0, 470), [(0, "#a89a88"), (0.5, "#7a6c5c"), (1, "#3a3028")])}"/>')
    r = random.Random(31)
    cl = z.clip(cuerpo)
    z(f'<g clip-path="{cl}">')
    for _ in range(180):
        x, y = r.uniform(150, 760), r.uniform(120, 470)
        z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(8, 16))} {F(r.uniform(-2, 4))}" stroke="{r.choice(("#c8baa8", "#5a4c3e"))}" stroke-width="2.5" opacity="0.5"/>')
    z('</g>')
    for x in (250, 380, 560, 680):
        z(f'<path d="M{x - 30} 430 L{x - 34} 490 L{x + 34} 490 L{x + 30} 430 Z" fill="#4a3e32"/>')
    z(f'<ellipse cx="170" cy="280" rx="110" ry="100" fill="{z.rad((160, 260), 120, [(0, "#a89a88"), (1, "#5a4c3e")])}"/>',
      '<path d="M180 190 l10 -50 l30 40 Z M230 200 l24 -44 l20 50 Z" fill="#7a6c5c"/>',
      '<ellipse cx="80" cy="300" rx="34" ry="30" fill="#2a2428"/><circle cx="150" cy="250" r="10" fill="#0e0a08"/><circle cx="147" cy="247" r="3" fill="#fff"/>')
    z.guardar(textura=True)
    return _a(n)


def gato_blanco(n="gato_blanco"):
    """Gato blanco sentado de frente (520×700)."""
    w, h = 520, 700
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 260, 680, 180, 18, op=0.4)
    z('<path d="M380 640 Q500 620 470 520 Q460 600 380 610 Z" fill="#e8e6e2"/>',
      f'<path d="M130 680 Q100 420 180 330 L340 330 Q420 420 390 680 Z" fill="{z.lin((100, 0), (420, 0), [(0, "#c8c6c4"), (0.45, "#ffffff"), (1, "#b8b6b4")])}"/>',
      f'<ellipse cx="260" cy="260" rx="150" ry="130" fill="{z.rad((240, 230), 160, [(0, "#ffffff"), (1, "#c8c6c4")])}"/>',
      '<path d="M130 200 L140 60 L230 150 Z M390 200 L380 60 L290 150 Z" fill="#f2f0ee"/><path d="M150 170 L155 95 L205 150 Z M370 170 L365 95 L315 150 Z" fill="#f0b8b8"/>',
      '<ellipse cx="200" cy="250" rx="24" ry="30" fill="#7ac0e0"/><ellipse cx="320" cy="250" rx="24" ry="30" fill="#7ac0e0"/>',
      '<ellipse cx="200" cy="252" rx="7" ry="24" fill="#0e0a08"/><ellipse cx="320" cy="252" rx="7" ry="24" fill="#0e0a08"/>',
      '<circle cx="194" cy="240" r="5" fill="#fff"/><circle cx="314" cy="240" r="5" fill="#fff"/>',
      '<path d="M250 300 L270 300 L260 314 Z" fill="#f0a0a0"/><path d="M260 314 Q245 330 232 322 M260 314 Q275 330 288 322" stroke="#a89a98" stroke-width="3" fill="none"/>',
      '<path d="M190 300 L90 290 M190 310 L95 320 M330 300 L430 290 M330 310 L425 320" stroke="#c8c6c4" stroke-width="2"/>',
      '<path d="M200 680 L200 600 M320 680 L320 600" stroke="#c8c6c4" stroke-width="4"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_museo_noche(L, sem=1302):
    """Almacén de un museo de noche: filas de armarios de cajones y luz violeta; suelo a y≈1450."""
    w, h = L.w, L.h
    ys = 1450
    L.add(L.rect(L.lg((0, "#0a0818"), (0.6, "#1a1236"), (1, "#22183e")), h=ys))
    L.add(L.rect(L.lg((0, "#1a1430"), (1, "#06040e")), y=ys, h=h - ys))
    for fila, (y0, alto, esc, op) in enumerate(((560, 820, 0.6, 0.55), (420, 1030, 1.0, 1.0))):
        for k in range(6 if fila == 0 else 3):
            x0 = (-60 + k * 220) if fila == 0 else (-120 + k * 460)
            ancho = 200 if fila == 0 else 360
            L.add(f'<rect x="{x0}" y="{y0}" width="{ancho}" height="{alto}" fill="{L.lg((0, "#3a3050"), (1, "#1a1428"))}" opacity="{op}"/>')
            n = 9 if fila == 0 else 8
            for j in range(n):
                yy = y0 + 20 + j * (alto - 40) / n
                L.add(f'<rect x="{x0 + 14}" y="{yy:.0f}" width="{ancho - 28}" height="{(alto - 40) / n - 10:.0f}" fill="#2a2240" opacity="{op}"/>'
                      f'<rect x="{x0 + ancho / 2 - 20:.0f}" y="{yy + 10:.0f}" width="40" height="10" rx="4" fill="#8a7aa8" opacity="{op}"/>')
        L.add(L.bruma(y0 + alto * 0.4, 300, "#2a1a50", 0.4))
    L.add(L.luz(540, 700, 600, 700, "#8a4aff", 0.25))
    L.add(L.polvo(60, 0, 200, w, ys, "#c8a8ff", 2.0, 0.4, sem))
    L.add(L.oscuridad(540, 960, 900, 1300, "#04020a", 0.7, 0.0, 0.25))
    return {}


def bg_rio_noche(L, sem=1303):
    """Riachuelo de Australia de noche: luna, eucaliptos en silueta y agua oscura; superficie del agua a y≈820."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#060a1e"), (0.4, "#14204a"), (0.42, "#0e1a3a"), (1, "#020612"))))
    L.add(L.polvo(90, 0, 0, w, 700, "#ffffff", 2.0, 0.8, sem))
    L.add('<circle cx="800" cy="300" r="70" fill="#f6f2dc"/>', L.luz(800, 300, 300, 300, "#cfe0ff", 0.5))
    r = random.Random(sem)
    L.add('<path d="M-20 820 Q200 700 400 760 Q600 690 820 750 Q960 720 1100 760 L1100 830 L-20 830 Z" fill="#0a1020"/>')
    for x in (120, 330, 900):   # eucaliptos
        L.add(f'<path d="M{x} 820 Q{x + 10} 600 {x - 20} 420" stroke="#0a0e18" stroke-width="26" fill="none"/>')
        for _ in range(7):
            cx, cy = x + r.uniform(-130, 110), r.uniform(330, 560)
            L.add(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{r.uniform(60, 110):.0f}" ry="{r.uniform(30, 50):.0f}" fill="#0c1422"/>')
    L.add(L.rect(L.lg((0, "#14264a"), (0.3, "#0a1630"), (1, "#020610")), y=820, h=h - 820))
    L.add('<path d="M760 830 L840 830 L900 1300 L700 1300 Z" fill="#cfe0ff" opacity="0.12"/>')
    for _ in range(50):
        x, y = r.uniform(-40, w), r.uniform(830, 1500)
        L.add(f'<path d="M{x:.0f} {y:.0f} q30 -5 60 0" stroke="#5a7ab0" stroke-width="2.5" fill="none" opacity="{r.uniform(0.2, 0.5):.2f}"/>')
    L.add(L.polvo(70, 0, 840, w, h, "#9ac8ff", 2.2, 0.35, sem + 1))
    L.add(L.oscuridad(540, 1000, 900, 1300, "#01030a", 0.6, 0.0, 0.2))
    return {}


CIENTIFICA = _pj(nombre="cient", fem=True, peinado="melena", pelo="#5a3420", top=mat("#3a6a8a", "#6a9aba", "#1a3a50"), prenda="polar",
                 pant=mat("#2e3440"), calzado="zapato", bota=mat("#2a1d14"), edad=40, piel=PIEL4, iris="#3d6a5a")


# =========================================================================== 03 · el primer selfie (1839)
def camara_1839(n="camara_1839", tapa=True):
    """Cámara casera de 1839: caja de madera con el objetivo de latón al frente, sobre una mesita (720×900).
    El objetivo apunta al espectador (un poco a la derecha). `tapa`: con la tapa puesta."""
    w, h = 720, 900
    z = Lz(n, w, h, **SOL)
    sombra_suelo(z, 360, 875, 260, 24, op=0.4)
    m = mat("#8a5a30", "#b8845a", "#4a2e16")
    # mesita
    z(f'<rect x="150" y="560" width="420" height="40" rx="6" fill="{z.lin((0, 560), (0, 600), [(0, "#7a5030"), (1, "#3a2414")])}"/>')
    for x in (180, 520):
        z(f'<path d="M{x} 600 L{x - 20 if x < 300 else x + 20} 875" stroke="#4a2e18" stroke-width="22" stroke-linecap="round"/>')
    # caja: frente y lado
    z(f'<path d="M140 250 L470 250 L470 560 L140 560 Z" fill="{z.lin((140, 0), (470, 0), [(0, m["l"]), (1, m["b"])])}"/>',
      f'<path d="M470 250 L600 200 L600 510 L470 560 Z" fill="{m["s"]}"/>',
      f'<path d="M140 250 L270 200 L600 200 L470 250 Z" fill="{mix(m["l"], "#ffffff", 0.15)}"/>')
    for y in (300, 360, 420, 480):   # vetas
        z(f'<path d="M150 {y} Q300 {y - 8} 460 {y + 4}" stroke="#5a3818" stroke-width="2" fill="none" opacity="0.4"/>')
    z('<path d="M140 250 L470 250 L470 560" stroke="#3a2210" stroke-width="5" fill="none" opacity="0.6"/>',
      '<rect x="470" y="300" width="14" height="40" fill="#c89a40"/><rect x="470" y="470" width="14" height="40" fill="#c89a40"/>')
    # objetivo de latón (de unos prismáticos de teatro)
    lat = z.lin((230, 0), (380, 0), [(0, "#7a5a18"), (0.35, "#f2d27a"), (0.6, "#c8a040"), (1, "#5a4010")])
    z(f'<ellipse cx="305" cy="405" rx="90" ry="90" fill="#3a2a14"/>',
      f'<ellipse cx="305" cy="405" rx="70" ry="70" fill="{lat}"/>',
      f'<ellipse cx="305" cy="405" rx="52" ry="52" fill="{z.rad((295, 395), 52, [(0, "#8ab0d0"), (0.5, "#1a2a3a"), (1, "#0a0e14")])}"/>',
      '<ellipse cx="288" cy="388" rx="14" ry="10" fill="#ffffff" opacity="0.7"/>')
    if tapa:
        z(_tapa_svg(305, 405, 1.0))
    z.guardar(textura=True)
    return _a(n)


def _tapa_svg(cx, cy, s):
    return (f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(74 * s)}" fill="#1a1612"/>'
            f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(60 * s)}" fill="#2a241e"/>'
            f'<path d="M{F(cx - 44 * s)} {F(cy - 30 * s)} Q{F(cx)} {F(cy - 58 * s)} {F(cx + 40 * s)} {F(cy - 34 * s)}" stroke="#6a5a4a" stroke-width="{F(6 * s)}" fill="none" opacity="0.7"/>'
            f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(16 * s)}" fill="#c8a040"/>')


def tapa_lente(n="tapa_lente"):
    z = Lz(n, 200, 200, **SOL)
    z(_tapa_svg(100, 100, 1.25))
    z.guardar(textura=True)
    return _a(n)


def prismaticos(n="prismaticos"):
    """Prismáticos de teatro de latón y nácar vistos de frente: dos objetivos redondos y la rueda de enfoque (680×400)."""
    w, h = 680, 400
    z = Lz(n, w, h, **SALA)
    lat = z.lin((0, 40), (0, 360), [(0, "#f6e0a0"), (0.4, "#c8a040"), (1, "#5a4010")])
    nac = z.lin((0, 60), (0, 340), [(0, "#fbf6f0"), (0.5, "#d8d0e8"), (1, "#a8a0b8")])
    for cx in (180, 500):   # cuerpo de nácar detrás (se ve el cañón de lado)
        z(f'<ellipse cx="{cx + 18}" cy="214" rx="150" ry="150" fill="{nac}"/>')
    z(f'<rect x="300" y="150" width="80" height="60" rx="10" fill="{lat}"/><circle cx="340" cy="120" r="44" fill="{lat}"/>',
      '<circle cx="340" cy="120" r="18" fill="#7a5a18"/>')
    for k in range(10):
        a = k * 36
        z(f'<path d="M{340 + 44 * math.cos(math.radians(a)):.1f} {120 + 44 * math.sin(math.radians(a)):.1f} L{340 + 34 * math.cos(math.radians(a)):.1f} {120 + 34 * math.sin(math.radians(a)):.1f}" stroke="#7a5a18" stroke-width="4"/>')
    for cx in (180, 500):
        z(f'<circle cx="{cx}" cy="210" r="150" fill="{lat}"/><circle cx="{cx}" cy="210" r="124" fill="#5a4010"/>',
          f'<circle cx="{cx}" cy="210" r="112" fill="{z.rad((cx - 30, 180), 120, [(0, "#a8c8e0"), (0.5, "#2a3a4a"), (1, "#0a0e14")])}"/>',
          f'<ellipse cx="{cx - 40}" cy="170" rx="34" ry="20" fill="#ffffff" opacity="0.6"/>',
          f'<path d="M{cx - 120} 150 A150 150 0 0 1 {cx + 40} 64" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def placa(n, con_retrato=None):
    """Estuche de daguerrotipo abierto (980×700): tapa de terciopelo a la izquierda, placa de plata con marco de latón a la derecha.
    `con_retrato` = nombre de una pieza que se ve dentro de la placa (en plata)."""
    w, h = 980, 700
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 490, 670, 440, 26, op=0.4)
    cuero = z.lin((0, 40), (0, 660), [(0, "#5a2a1a"), (1, "#2a120a")])
    z(f'<rect x="30" y="40" width="450" height="620" rx="18" fill="{cuero}"/><rect x="500" y="40" width="450" height="620" rx="18" fill="{cuero}"/>',
      f'<rect x="60" y="70" width="390" height="560" rx="10" fill="{z.rad((240, 300), 360, [(0, "#a8283a"), (1, "#4a0a14")])}"/>')
    for k in range(9):   # dibujo del terciopelo
        z(f'<circle cx="255" cy="350" r="{30 + k * 26}" fill="none" stroke="#c8485a" stroke-width="2" opacity="0.25"/>')
    # placa de plata
    z(f'<rect x="530" y="70" width="390" height="560" rx="8" fill="{z.lin((530, 70), (920, 630), [(0, "#e8ecf0"), (0.4, "#9aa4ae"), (0.7, "#d8dee4"), (1, "#7a848e")])}"/>')
    if con_retrato:
        t = _leer(con_retrato)
        m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', t)
        vw, vh = float(m.group(1)), float(m.group(2))
        cuerpo = t[t.find(">", t.find("<svg")) + 1:t.rfind("</svg>")]
        cl = z.clip("M725 110 C850 110 880 250 880 350 C880 470 830 590 725 590 C620 590 570 470 570 350 C570 250 600 110 725 110 Z")
        z(f'<g clip-path="{cl}"><svg x="545" y="150" width="360" height="{F(360 * vh / vw)}" viewBox="0 0 {F(vw)} {F(vh)}">{cuerpo}</svg>'
          f'<rect x="530" y="70" width="390" height="560" fill="{z.rad((725, 350), 300, [(0, "#ffffff", 0), (0.7, "#c8d0d8", 0.15), (1, "#3a3028", 0.55)])}"/></g>')
    # marco de latón con ventana ovalada
    lat = z.lin((530, 70), (920, 630), [(0, "#f2d27a"), (0.4, "#b8902a"), (0.7, "#f6e0a0"), (1, "#7a5a18")])
    z(f'<path d="M530 70 L920 70 L920 630 L530 630 Z M725 110 C600 110 570 250 570 350 C570 470 620 590 725 590 C830 590 880 470 880 350 C880 250 850 110 725 110 Z" fill="{lat}" fill-rule="evenodd"/>',
      '<path d="M725 118 C606 118 578 252 578 350 C578 466 626 582 725 582 C824 582 872 466 872 350 C872 252 844 118 725 118 Z" fill="none" stroke="#7a5a18" stroke-width="4"/>',
      '<path d="M560 100 L890 100" stroke="#ffffff" stroke-width="4" opacity="0.5"/>',
      '<path d="M600 200 L660 150 L640 420 Z" fill="#ffffff" opacity="0.12"/>')
    z.guardar(textura=True)
    return _a(n)


def quinque(n="quinque"):
    """Lámpara de aceite de 1830 con tulipa de cristal (320×700)."""
    w, h = 320, 700
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 160, 685, 110, 14, op=0.35)
    lat = z.lin((80, 0), (240, 0), [(0, "#7a5a18"), (0.4, "#f2d27a"), (1, "#6a4a10")])
    z(f'<path d="M90 680 L230 680 L200 640 L120 640 Z" fill="{lat}"/><rect x="146" y="420" width="28" height="220" fill="{lat}"/>',
      f'<ellipse cx="160" cy="400" rx="80" ry="40" fill="{lat}"/>',
      f'<path d="M110 390 Q100 200 140 120 L180 120 Q220 200 210 390 Z" fill="{z.lin((100, 0), (220, 0), [(0, "#fff6e0", 0.5), (0.5, "#ffffff", 0.2), (1, "#e8d8b8", 0.5)])}" stroke="#d8c8a8" stroke-width="3"/>',
      f'<circle cx="160" cy="300" r="120" fill="{z.rad((160, 300), 120, [(0, "#ffd88a", 0.7), (1, "#ffb15e", 0)])}"/>',
      '<path d="M160 340 Q140 300 160 250 Q180 300 160 340 Z" fill="#ffe9a0"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_patio_1839(L, sem=1304):
    """Patio trasero de una tienda en 1839: muros de ladrillo, puerta y ventanas, valla de madera; suelo a y≈1400, luz de día."""
    w, h = L.w, L.h
    ys = 1400
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#6aa8d8"), (0.5, "#b8d8ee"), (1, "#e8f0f2")), h=700))
    L.add('<ellipse cx="200" cy="260" rx="140" ry="40" fill="#ffffff" opacity="0.8"/><ellipse cx="260" cy="236" rx="90" ry="38" fill="#ffffff" opacity="0.85"/>')
    L.add(L.luz(900, 160, 300, 300, "#fff6d8", 0.9), '<circle cx="900" cy="160" r="60" fill="#fffbe8"/>')
    # edificio de ladrillo al fondo
    L.add(f'<rect x="-20" y="520" width="{w + 40}" height="{ys - 520}" fill="{L.lg((0, "#a85a3a"), (1, "#6a3220"))}"/>')
    for row in range(0, 40):
        y = 530 + row * 22
        off = 0 if row % 2 else 30
        L.add(f'<path d="M-20 {y} L{w + 20} {y}" stroke="#5a2a18" stroke-width="2" opacity="0.4"/>')
        for x in range(-20 + off, w, 60):
            L.add(f'<path d="M{x} {y} L{x} {y + 22}" stroke="#5a2a18" stroke-width="2" opacity="0.3"/>')
    for x in (170, 860):   # ventanas
        L.add(f'<rect x="{x - 90}" y="600" width="180" height="260" fill="#2a3a4a"/><rect x="{x - 90}" y="600" width="180" height="260" fill="none" stroke="#f2ead6" stroke-width="12"/>'
              f'<path d="M{x} 600 L{x} 860 M{x - 90} 730 L{x + 90} 730" stroke="#f2ead6" stroke-width="8"/><path d="M{x - 80} 610 L{x - 20} 610 L{x - 80} 700 Z" fill="#ffffff" opacity="0.2"/>'
              f'<rect x="{x - 105}" y="860" width="210" height="18" fill="#d8d0c0"/>')
    L.add('<rect x="430" y="880" width="220" height="520" fill="#4a3020"/><rect x="430" y="880" width="220" height="520" fill="none" stroke="#f2ead6" stroke-width="12"/>',
          '<rect x="455" y="910" width="170" height="200" fill="#5a3a26"/><rect x="455" y="1140" width="170" height="230" fill="#5a3a26"/><circle cx="615" cy="1140" r="10" fill="#c8a040"/>')
    # valla de madera a la izquierda y barriles
    for k in range(5):
        x = -20 + k * 60
        L.add(f'<rect x="{x}" y="1050" width="52" height="{ys - 1050}" fill="#7a5a38"/><path d="M{x} 1050 L{x + 26} 1020 L{x + 52} 1050 Z" fill="#7a5a38"/>')
    L.add(f'<ellipse cx="900" cy="{ys - 10}" rx="90" ry="22" fill="#3a2414"/><rect x="810" y="{ys - 220}" width="180" height="210" rx="30" fill="#7a4a24"/>'
          f'<path d="M810 {ys - 170} L990 {ys - 170} M810 {ys - 60} L990 {ys - 60}" stroke="#3a3028" stroke-width="10"/>')
    L.add(L.rect(L.lg((0, "#b8a888"), (1, "#7a6a52")), y=ys, h=h - ys))
    for _ in range(40):
        x, y = r.uniform(-30, w), r.uniform(ys + 10, h)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(10, 30):.0f}" ry="{r.uniform(4, 9):.0f}" fill="#8a7a62" opacity="0.6"/>')
    L.add(L.polvo(40, 0, 700, w, ys, "#fff4d8", 2.2, 0.45, sem))
    return {}


def bg_calle_1839(L, sem=1305):
    """Calle de casas de ladrillo de 1839 (Filadelfia): aceras, farolas de gas apagadas, coches de caballos lejos; suelo a y≈1420."""
    w, h = L.w, L.h
    ys = 1420
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#7ab4e0"), (0.6, "#cfe4f2"), (1, "#f2e8d8")), h=900))
    L.add(L.luz(780, 220, 300, 300, "#fff6d8", 0.8))
    for k, (x0, ancho, alto, col) in enumerate(((-40, 330, 760, "#9a4a30"), (290, 280, 820, "#b06040"), (570, 300, 720, "#8a4028"), (870, 260, 800, "#a85a3a"))):
        top = ys - alto
        L.add(f'<rect x="{x0}" y="{top}" width="{ancho}" height="{alto}" fill="{col}"/>',
              f'<rect x="{x0 - 8}" y="{top - 20}" width="{ancho + 16}" height="26" fill="#e8e0d0"/>')
        for j in range(3):
            for i in range(2):
                wx, wy = x0 + 50 + i * (ancho - 160), top + 70 + j * 190
                if wy > ys - 260:
                    continue
                L.add(f'<rect x="{wx}" y="{wy}" width="70" height="120" fill="#2a3a4a"/><rect x="{wx}" y="{wy}" width="70" height="120" fill="none" stroke="#f2ead6" stroke-width="6"/>'
                      f'<path d="M{wx + 35} {wy} L{wx + 35} {wy + 120} M{wx} {wy + 60} L{wx + 70} {wy + 60}" stroke="#f2ead6" stroke-width="4"/>')
        L.add(f'<rect x="{x0 + ancho / 2 - 40:.0f}" y="{ys - 200}" width="80" height="200" fill="#3a2418"/><path d="M{x0 + ancho / 2 - 60:.0f} {ys - 200} L{x0 + ancho / 2 + 60:.0f} {ys - 200}" stroke="#e8e0d0" stroke-width="12"/>')
    for x in (150, 700):   # farolas
        L.add(f'<rect x="{x - 6}" y="{ys - 330}" width="12" height="330" fill="#1a1a1a"/><path d="M{x - 30} {ys - 330} L{x + 30} {ys - 330} L{x + 20} {ys - 400} L{x - 20} {ys - 400} Z" fill="#2a2a2a"/>'
              f'<path d="M{x - 24} {ys - 336} L{x + 24} {ys - 336} L{x + 16} {ys - 394} L{x - 16} {ys - 394} Z" fill="#f2e8c8" opacity="0.6"/>')
    L.add(L.rect(L.lg((0, "#a8a094"), (1, "#6a645a")), y=ys, h=h - ys))
    for _ in range(60):
        x, y = r.uniform(-30, w), r.uniform(ys + 30, h)
        L.add(f'<rect x="{x:.0f}" y="{y:.0f}" width="{r.uniform(30, 60):.0f}" height="14" rx="5" fill="#5a544a" opacity="0.5"/>')
    L.add(L.bruma(1200, 300, "#f2e8d8", 0.35))
    return {}


CORNELIUS = _pj(nombre="corn", peinado="corto", pelo="#4a3020", top=mat("#4a3426", "#7a5a44", "#24180f"), prenda="abrigo",
                pant=mat("#6a5a48", "#9a8670", "#3a2e22"), calzado="zapato", bota=mat("#1e1610"), edad=30, piel=PIEL4, iris="#5a3a22")
SOL1839 = dict(luz=(-0.7, -0.7), rim="#fff6dc")


def _corbatin():
    """Cuello de camisa blanco y lazo de seda negro de 1839 sobre el busto (coordenadas del busto 900×900)."""
    return ('<path d="M396 596 L440 640 L400 652 Z M504 596 L460 640 L500 652 Z" fill="#f6f2ea" stroke="#c8c0b0" stroke-width="2"/>'
            '<path d="M450 650 L360 618 Q350 650 362 690 Z M450 650 L540 618 Q550 650 538 690 Z" fill="#141216"/>'
            '<path d="M372 630 L440 652 M528 630 L460 652" stroke="#4a4650" stroke-width="4" opacity="0.7"/>'
            '<ellipse cx="450" cy="652" rx="24" ry="20" fill="#1e1c22"/><ellipse cx="444" cy="645" rx="8" ry="5" fill="#5a5660" opacity="0.7"/>')


def cornelius_corre(n="cornelius_corre"):
    """Cornelius corriendo de perfil hacia la derecha (como `nino_corre`, adulto)."""
    w, h, u = 820, 980, 108
    z = IP._cuadro(n, w, h, SOL1839)
    suelo = 955
    Pv = (390, suelo - pie_suelo(u) * 0.86 - 0.3 * u)
    sombra_suelo(z, 400, suelo - 6, 1.7 * u)
    figura(z, Pv, u, CORNELIUS, "perfil", tronco=168, cab=dict(ex="sonrisa_d", ang=10),
           brazos=[dict(lado="near", a1=-45, a2=45, ah=60, mano=dict(t="lado", c=0.8, pal=1)),
                   dict(lado="far", a1=40, a2=125, ah=150, mano=dict(t="lado", c=0.8, pal=1))],
           piernas=[dict(lado="near", a1=55, a2=-5, pie=dict(ang=10)), dict(lado="far", a1=-30, a2=-80, pie=dict(ang=-60))])
    z.guardar()
    return _a(n)


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # 01
    for i, d in enumerate((0.0, 0.45, 1.0)):
        choco(f"choco_{'abc'[i]}", d)
    magnetron(); radar(); bolsillo_bata("bolsillo_bata"); bolsillo_bata("bolsillo_bata_derretido", True)
    maiz(); palomita("palomita", 1); palomita("palomita_b", 5); tetera(); huevo(); explota()
    micro_1947(); micro_hoy(); patente()
    T25.p_de_pie("spencer_pie", SPENCER, 0, "neutra", 0, luz=LAB)
    _a(busto("spencer_cara", SPENCER, "pensativo", ang=4, luz=LAB, gafas="vista"))
    _a(busto("spencer_sorpresa", SPENCER, "sorpresa", ang=-4, luz=LAB, gafas="vista"))
    _a(busto("compa_cara", COMPA, "neutra", ang=3, luz=LAB))
    _encima("compa_cara", "compa_huevo", _yema_cara())
    # 02
    orni("orni_a", 0); orni("orni_b", 1)
    fluorescente("orni_a", "orni_uv_a"); fluorescente("orni_b", "orni_uv_b")
    orni_piel(); fluorescente("orni_piel", "orni_piel_uv")
    ardilla(); fluorescente("ardilla", "ardilla_uv", "#ff6ad8")
    linterna_uv(); cajon(); rapaz()
    koala(); fluorescente("koala", "koala_uv", "#6ad8ff")
    wombat(); fluorescente("wombat", "wombat_uv", "#7affc8", fuerza=1.15)
    gato_blanco(); fluorescente("gato_blanco", "gato_blanco_uv", "#8ab8ff")
    fluorescente("murcielago_a", "murcielago_uv", "#ffb05a", fuerza=1.2)
    _a(busto("cient_sorpresa", CIENTIFICA, "sorpresa", ang=-4, luz=UV))
    _a(busto("cient_neutra", CIENTIFICA, "pensativo", ang=3, luz=UV))
    # 03
    camara_1839("camara_1839", True); camara_1839("camara_1839_abierta", False); tapa_lente(); prismaticos()
    cornelius_corre()
    T25.p_de_pie("cornelius_pie", CORNELIUS, 0, "neutra", 0, luz=SOL1839)
    busto("cornelius_cara0", CORNELIUS, "neutra", ang=0, luz=SOL1839)
    busto("cornelius_aguanta0", CORNELIUS, "entrecierra", ang=0, luz=SOL1839)
    _encima("cornelius_cara0", "cornelius_cara", _corbatin())
    _encima("cornelius_aguanta0", "cornelius_aguanta", _corbatin())
    plata("cornelius_cara", "cornelius_plata")
    placa("placa_vacia"); placa("placa_retrato", "cornelius_plata")
    quinque()
    fondos = ((bg_lab_1945, {}, "bg_lab_1945"), (bg_museo_noche, {}, "bg_museo_noche"), (bg_rio_noche, {}, "bg_rio_noche"),
              (bg_patio_1839, {}, "bg_patio_1839"), (bg_calle_1839, {}, "bg_calle_1839"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9950 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
