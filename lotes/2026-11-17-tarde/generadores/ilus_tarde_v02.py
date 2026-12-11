"""Ilustraciones del vídeo 02 («Ese Sol ya es pasado») del lote 2026-11-17-tarde, redibujadas con el ESTILO DEL VÍDEO LARGO
(DECISIONS 2026-11-26: luz principal, degradados de volumen, luz de borde, grano, fondos por capas y personas de
`ilus_personajes`). Rehechas el 2026-12-11 para resubir el 02 (v4).
Mismos nombres y lienzos que las piezas antiguas de `ilus_tarde.py` que usa el 02 (sol_corte, foton, cara_perfil,
interruptor_on/off, neandertal, hoguera, bg_cueva, gente_estadio, ojo, termo_rayo, chispa) y piezas nuevas para
`gen_02_v4.py`: sol_v (el Sol de cerca), sol_apagado, tierra_v (la Tierra con día y noche), persona_arriba (una persona
vista desde arriba que se abre paso en la multitud) y bg_atardecer_mar (escenario para la persona que mira el Sol).
La persona del vídeo es siempre la misma (pelo corto negro, camiseta blanca de manga larga, la de `mira_sol`).
Uso: python3 -B ilus_tarde_v02.py DIR_SVG"""
import math, os, random, re, sys

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_escenarios import suave  # noqa: E402
import ilus_personajes as IP  # noqa: E402
from ilus_personajes import Lz, mat, F, figura, _pj, sombra_suelo, PIEL2, PIEL3  # noqa: E402

NOMBRES = []
CALOR = dict(luz=(0.75, -0.65), rim="#ffd27a")     # luz del Sol desde la derecha (cara_perfil)
FUEGO = dict(luz=(0.8, -0.35), rim="#ffb15e")      # la hoguera a la derecha (neandertal)
SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
# la persona del vídeo (la misma que `mira_sol`, lote 2026-11-27-tarde)
MIRADOR = _pj(nombre="mirador", peinado="corto", pelo="#20160e", top=mat("#e8e2d6", "#ffffff", "#9a9284"), prenda="camiseta", manga="larga",
              pant=mat("#3a3f4a"), calzado="zapato", bota=mat("#3a2a1e"), edad=32, piel=PIEL3)
NEANDER = _pj(nombre="neander", peinado="rizado", pelo="#3a2416", barba="#3a2416", piel=dict(b="#c98d66", s="#8e5a3c", l="#e2ae88"),
              iris="#3a2616", labio="#9a5a48", edad=35, fem=False, prenda="abrigo",
              top=mat("#7a5634", "#a8804e", "#43301c"), pant=mat("#5e4430", "#86664a", "#33241a"), bota=mat("#6a4a2e", "#94704a", "#3a2716"),
              calzado="bota")


def _a(n):
    NOMBRES.append(n)
    return n


def _circ(cx, cy, r):
    return f"M{F(cx - r)} {F(cy)} A{F(r)} {F(r)} 0 1 0 {F(cx + r)} {F(cy)} A{F(r)} {F(r)} 0 1 0 {F(cx - r)} {F(cy)} Z"


# =========================================================================== el Sol
def _granulos(z, cx, cy, R, sem, n=520, claro="#fff6c8", oscuro="#c2410c", op=(0.10, 0.22)):
    """Granulación: celdas pequeñas claras con borde oscuro, más pequeñas y apretadas hacia el borde (perspectiva)."""
    r = random.Random(sem)
    out = []
    for _ in range(n):
        a = r.uniform(0, 2 * math.pi)
        d = R * math.sqrt(r.uniform(0, 0.97))
        x, y = cx + d * math.cos(a), cy + d * math.sin(a)
        k = math.sqrt(max(0.05, 1 - (d / R) ** 2))
        s = r.uniform(9, 18) * (0.45 + 0.55 * k)
        out.append(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(s * (0.55 + 0.45 * k))}" ry="{F(s)}" transform="rotate({F(math.degrees(a))} {F(x)} {F(y)})" '
                   f'fill="{claro}" opacity="{r.uniform(*op):.2f}" stroke="{oscuro}" stroke-width="2" stroke-opacity="0.18"/>')
    z(*out)


def _protuberancia(z, cx, cy, R, ang, alto, ancho, col="#ff7a2a"):
    """Arco de plasma que sale del borde del Sol (luz de borde roja)."""
    a0, a1 = math.radians(ang - ancho / 2), math.radians(ang + ancho / 2)
    p0 = (cx + R * 0.98 * math.cos(a0), cy + R * 0.98 * math.sin(a0))
    p1 = (cx + R * 0.98 * math.cos(a1), cy + R * 0.98 * math.sin(a1))
    am = math.radians(ang)
    c0 = (cx + (R + alto * 1.3) * math.cos(am - 0.12), cy + (R + alto * 1.3) * math.sin(am - 0.12))
    c1 = (cx + (R + alto * 1.3) * math.cos(am + 0.12), cy + (R + alto * 1.3) * math.sin(am + 0.12))
    d = f"M{F(p0[0])} {F(p0[1])} C{F(c0[0])} {F(c0[1])} {F(c1[0])} {F(c1[1])} {F(p1[0])} {F(p1[1])}"
    z(f'<path d="{d}" stroke="{col}" stroke-width="{F(alto * 0.5)}" fill="none" opacity="0.45" filter="url(#blur20)" stroke-linecap="round"/>',
      f'<path d="{d}" stroke="#ffb04a" stroke-width="{F(alto * 0.2)}" fill="none" opacity="0.8" stroke-linecap="round"/>',
      f'<path d="{d}" stroke="#ffe6a0" stroke-width="{F(alto * 0.06)}" fill="none" opacity="0.9" stroke-linecap="round"/>')


def _superficie(z, cx, cy, R, sem=5, apagado=False):
    if apagado:
        cuerpo = [(0, "#5a2a14"), (0.55, "#3a160a"), (0.85, "#220a04"), (1, "#120402")]
    else:
        cuerpo = [(0, "#fffbe6"), (0.35, "#ffe27a"), (0.7, "#ffb02e"), (0.9, "#ff7a14"), (1, "#d8460a")]
    z(f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(R)}" fill="{z.rad((cx - R * 0.18, cy - R * 0.2), R * 1.12, cuerpo)}"/>')
    cl = z.clip(_circ(cx, cy, R))
    z(f'<g clip-path="{cl}">')
    if apagado:
        _granulos(z, cx, cy, R, sem, 300, "#8a3a1a", "#000000", (0.10, 0.25))
    else:
        _granulos(z, cx, cy, R, sem)
        rr = random.Random(sem + 1)
        # manchas solares (umbra y penumbra) y fáculas claras
        for _ in range(3):
            a, d = rr.uniform(0, 6.28), R * rr.uniform(0.2, 0.7)
            x, y, s = cx + d * math.cos(a), cy + d * math.sin(a), rr.uniform(7, 13)
            z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(s * 1.9)}" ry="{F(s * 1.5)}" fill="#c8560c" opacity="0.4"/>',
              f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(s)}" ry="{F(s * 0.8)}" fill="#5a1a04" opacity="0.7"/>')
        for _ in range(7):
            a, d = rr.uniform(0, 6.28), R * rr.uniform(0.75, 0.95)
            x, y = cx + d * math.cos(a), cy + d * math.sin(a)
            z(f'<path d="M{F(x)} {F(y)} q{F(rr.uniform(-30, 30))} {F(rr.uniform(-30, 30))} {F(rr.uniform(-50, 50))} {F(rr.uniform(-50, 50))}" stroke="#fff6c0" stroke-width="7" opacity="0.35" fill="none" stroke-linecap="round"/>')
    # oscurecimiento del borde y sombra del lado contrario a la cámara
    z(f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(R)}" fill="{z.rad((cx, cy), R, [(0.6, "#000000", 0), (0.92, "#7a1a00", 0.25 if not apagado else 0.3), (1, "#5a0e00", 0.6)])}"/>',
      '</g>')
    z(f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(R - 3)}" fill="none" stroke="{"#ffd27a" if not apagado else "#7a2a10"}" stroke-width="5" opacity="0.6"/>')


def sol_v(n="sol_v"):
    """El Sol de cerca (1000×1000, centro en 500,500, radio 360): granulación, manchas, protuberancias y corona."""
    z = Lz(n, 1000, 1000, luz=(-0.6, -0.7), rim="#fff1c8")
    cx = cy = 500
    R = 360
    z(f'<circle cx="500" cy="500" r="498" fill="{z.rad((500, 500), 498, [(0.6, "#ffcf6a", 0.75), (0.75, "#ff9a2a", 0.32), (1, "#ff7a1a", 0)])}"/>')
    rr = random.Random(9)
    for k in range(26):     # rayos de la corona, finos
        a = math.radians(k * 360 / 26 + rr.uniform(-5, 5))
        L = rr.uniform(70, 130)
        z(f'<path d="M{F(cx + (R - 5) * math.cos(a))} {F(cy + (R - 5) * math.sin(a))} L{F(cx + (R + L) * math.cos(a))} {F(cy + (R + L) * math.sin(a))}" '
          f'stroke="#ffe8a0" stroke-width="{F(rr.uniform(6, 14))}" opacity="0.28" stroke-linecap="round" filter="url(#blur8)"/>')
    for ang, alto, ancho in ((-40, 70, 16), (152, 90, 20), (70, 50, 12)):
        _protuberancia(z, cx, cy, R, ang, alto, ancho)
    _superficie(z, cx, cy, R)
    z.guardar(textura=True)
    return _a(n)


def sol_apagado(n="sol_apagado"):
    """El Sol «apagado» (mismo lienzo y radio que sol_v): bola oscura con rescoldos, sin corona."""
    z = Lz(n, 1000, 1000, luz=(-0.6, -0.7), rim="#7a2a10")
    z('<circle cx="500" cy="500" r="430" fill="#5a1a08" opacity="0.25" filter="url(#blur40)"/>')
    _superficie(z, 500, 500, 360, 5, apagado=True)
    z.guardar(textura=True)
    return _a(n)


# =========================================================================== la Tierra
def _continente(r, cx, cy, s, n=11):
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        rad = s * r.uniform(0.55, 1.0)
        pts.append((cx + rad * math.cos(a) * r.uniform(0.9, 1.4), cy + rad * math.sin(a)))
    return suave(pts)


def tierra_v(n="tierra_v"):
    """La Tierra (800×800, centro 400,400, radio 330) iluminada desde la IZQUIERDA (de donde viene el Sol en el vídeo):
    océanos, continentes con relieve, nubes, lado de noche con luces de ciudades y atmósfera azul en el borde."""
    z = Lz(n, 800, 800, luz=(-0.8, -0.4), rim="#9fd8ff")
    cx = cy = 400
    R = 330
    r = random.Random(21)
    z(f'<circle cx="400" cy="400" r="{R + 40}" fill="{z.rad((370, 400), R + 40, [(0.86, "#5ab8ff", 0.55), (1, "#5ab8ff", 0)])}"/>',
      f'<circle cx="400" cy="400" r="{R}" fill="{z.rad((300, 320), R * 1.25, [(0, "#5cc4ff"), (0.45, "#1f78c8"), (1, "#0a2a66")])}"/>')
    cl = z.clip(_circ(cx, cy, R))
    z(f'<g clip-path="{cl}">')
    tierra = []
    for (x, y, s) in ((250, 250, 120), (300, 470, 95), (520, 230, 105), (560, 470, 120), (420, 640, 70), (150, 420, 60)):
        d = _continente(r, x, y, s)
        tierra.append((x, y, s, d))
        z(f'<path d="{d}" fill="{z.lin((x - s, y - s), (x + s, y + s), [(0, "#8fbf5a"), (0.5, "#4f8f3a"), (1, "#2e5a26")])}"/>')
        # desiertos y montañas
        z(f'<path d="{_continente(r, x + s * 0.1, y + s * 0.1, s * 0.45)}" fill="#b89a5a" opacity="0.45"/>',
          f'<path d="{d}" fill="none" stroke="#a8d8a0" stroke-width="3" opacity="0.35"/>')
    # casquete polar
    # nubes en remolino
    for _ in range(16):
        x, y = r.uniform(80, 720), r.uniform(100, 720)
        L = r.uniform(60, 150)
        z(f'<path d="M{F(x)} {F(y)} q{F(L * 0.5)} {F(-L * 0.25)} {F(L)} {F(r.uniform(-15, 15))}" stroke="#ffffff" stroke-width="{F(r.uniform(10, 22))}" '
          f'fill="none" opacity="{r.uniform(0.45, 0.8):.2f}" stroke-linecap="round"/>')
    # noche: lado derecho; luces de ciudades sobre los continentes de ese lado
    z(f'<rect x="0" y="0" width="800" height="800" fill="{z.lin((280, 0), (640, 0), [(0, "#000814", 0), (0.45, "#000814", 0.55), (1, "#000510", 0.92)])}"/>')
    for (x, y, s, d) in tierra:
        if x < 430:
            continue
        for _ in range(int(s * 0.6)):
            a, q = r.uniform(0, 6.28), s * math.sqrt(r.uniform(0, 0.55))
            px, py = x + q * math.cos(a), y + q * math.sin(a)
            if math.hypot(px - cx, py - cy) < R - 6 and px > 470:
                z(f'<circle cx="{F(px)}" cy="{F(py)}" r="{F(r.uniform(1.6, 3.4))}" fill="#ffd27a" opacity="{r.uniform(0.55, 0.95):.2f}"/>')
    z('</g>')
    # brillo especular del océano (lado del Sol) y borde de atmósfera
    z(f'<ellipse cx="250" cy="330" rx="80" ry="55" fill="#ffffff" opacity="0.22" filter="url(#blur20)"/>',
      f'<path d="M{F(cx - 10)} {F(cy - R + 2)} A{R - 2} {R - 2} 0 0 0 {F(cx - 10)} {F(cy + R - 2)}" stroke="#bfe8ff" stroke-width="9" fill="none" opacity="0.75"/>')
    z.guardar(textura=False)
    return _a(n)


# =========================================================================== el fotón y el destello
def foton(n="foton"):
    """Partícula de luz (200×200): núcleo blanco, halo dorado y destello de cuatro puntas."""
    z = Lz(n, 200, 200, luz=(-0.6, -0.8), rim="#ffffff")
    z(f'<circle cx="100" cy="100" r="98" fill="{z.rad((100, 100), 98, [(0, "#ffffff", 1), (0.18, "#fff6c0", 0.95), (0.45, "#ffcf4a", 0.45), (1, "#ff9a1a", 0)])}"/>')
    for a, L, wd in ((0, 96, 7), (90, 96, 7), (45, 60, 4), (135, 60, 4)):
        t = math.radians(a)
        dx, dy = math.cos(t), math.sin(t)
        px, py = -dy, dx
        z(f'<path d="M{F(100 - dx * L)} {F(100 - dy * L)} L{F(100 + px * wd)} {F(100 + py * wd)} L{F(100 + dx * L)} {F(100 + dy * L)} L{F(100 - px * wd)} {F(100 - py * wd)} Z" fill="#fffbe6" opacity="0.85"/>')
    z('<circle cx="100" cy="100" r="20" fill="#ffffff"/>', '<circle cx="94" cy="94" r="7" fill="#ffffff" opacity="0.9"/>')
    z.guardar(textura=False)
    return _a(n)


def chispa(n="chispa"):
    """Destello de choque dentro del Sol (300×300): blanco y dorado (antes verde)."""
    z = Lz(n, 300, 300, luz=(-0.6, -0.8), rim="#ffffff")
    z(f'<circle cx="150" cy="150" r="148" fill="{z.rad((150, 150), 148, [(0, "#ffffff", 1), (0.22, "#fff0a0", 0.9), (0.6, "#ffb02e", 0.35), (1, "#ff7a1a", 0)])}"/>')
    rr = random.Random(3)
    for k in range(12):
        a = math.radians(k * 30 + rr.uniform(-8, 8))
        L = rr.uniform(90, 145)
        z(f'<path d="M150 150 L{F(150 + L * math.cos(a))} {F(150 + L * math.sin(a))}" stroke="#fffbe6" stroke-width="{F(rr.uniform(3, 7))}" stroke-linecap="round" opacity="0.85"/>')
    z('<circle cx="150" cy="150" r="30" fill="#ffffff"/>')
    z.guardar(textura=False)
    return _a(n)


# =========================================================================== el Sol por dentro
def sol_corte(n="sol_corte"):
    """El Sol cortado por la mitad (1000×1000, centro 500,500): borde de superficie con granulación, zona convectiva con
    celdas que suben y bajan, zona radiativa con capas (donde la luz rebota) y núcleo blanco."""
    z = Lz(n, 1000, 1000, luz=(-0.6, -0.7), rim="#fff1c8")
    cx = cy = 500
    R = 440
    z(f'<circle cx="500" cy="500" r="498" fill="{z.rad((500, 500), 498, [(0.82, "#ffb02e", 0.55), (1, "#ff7a1a", 0)])}"/>')
    _protuberancia(z, cx, cy, R, -55, 50, 12)
    _protuberancia(z, cx, cy, R, 140, 60, 14)
    # labio de superficie (el corte se ve como un disco con un borde de piel del Sol)
    z(f'<circle cx="500" cy="500" r="{R}" fill="{z.rad((430, 420), R * 1.1, [(0, "#ffe27a"), (0.8, "#ff9a1a"), (1, "#c8400a")])}"/>')
    cl = z.clip(_circ(cx, cy, R))
    z(f'<g clip-path="{cl}">')
    _granulos(z, cx, cy, R, 11, 260, op=(0.12, 0.25))
    z('</g>')
    Rc = R - 26
    z(f'<circle cx="500" cy="500" r="{Rc}" fill="{z.rad((500, 500), Rc, [(0.6, "#ffb02e"), (0.85, "#ff7a14"), (1, "#c8380a")])}"/>')
    # celdas de convección (anillo exterior): bucles que suben (claros) y bajan (oscuros)
    rr = random.Random(7)
    R2 = 285
    ncel = 18
    for k in range(ncel):
        a0 = 2 * math.pi * k / ncel
        a1 = 2 * math.pi * (k + 1) / ncel
        am = (a0 + a1) / 2
        r_in, r_out = R2 + 12, Rc - 14
        p = lambda rad, a: (cx + rad * math.cos(a), cy + rad * math.sin(a))
        A, B, C, Dd = p(r_in, a0 + 0.04), p(r_out, a0 + 0.04), p(r_out, a1 - 0.04), p(r_in, a1 - 0.04)
        z(f'<path d="M{F(A[0])} {F(A[1])} L{F(B[0])} {F(B[1])} A{F(r_out)} {F(r_out)} 0 0 1 {F(C[0])} {F(C[1])} L{F(Dd[0])} {F(Dd[1])} '
          f'A{F(r_in)} {F(r_in)} 0 0 0 {F(A[0])} {F(A[1])} Z" fill="{z.rad(p((r_in + r_out) / 2, am), (r_out - r_in) * 0.8, [(0, "#ffd65a", 0.7), (1, "#ff8a1a", 0.0)])}"/>')
        m1, m2 = p(r_in + 18, am), p(r_out - 16, am)
        z(f'<path d="M{F(m1[0])} {F(m1[1])} L{F(m2[0])} {F(m2[1])}" stroke="#fff0a0" stroke-width="6" opacity="0.5" stroke-linecap="round"/>',
          f'<path d="M{F(p(r_out - 16, am)[0])} {F(p(r_out - 16, am)[1])} A{F(r_out - 16)} {F(r_out - 16)} 0 0 1 {F(p(r_out - 16, a1 - 0.08)[0])} {F(p(r_out - 16, a1 - 0.08)[1])}" stroke="#ffe08a" stroke-width="4" fill="none" opacity="0.4"/>')
    # zona radiativa: capas concéntricas y puntitos (fotones atrapados)
    z(f'<circle cx="500" cy="500" r="{R2}" fill="{z.rad((480, 470), R2, [(0, "#fff6c0"), (0.45, "#ffe066"), (1, "#ffae2a")])}"/>')
    for k, rad in enumerate(range(150, R2, 26)):
        z(f'<circle cx="500" cy="500" r="{rad}" fill="none" stroke="#fff6c8" stroke-width="2.5" opacity="{0.35 - k * 0.03:.2f}"/>')
    for _ in range(110):
        a, d = rr.uniform(0, 6.28), rr.uniform(150, R2 - 8)
        z(f'<circle cx="{F(cx + d * math.cos(a))}" cy="{F(cy + d * math.sin(a))}" r="{F(rr.uniform(2, 4))}" fill="#ffffff" opacity="{rr.uniform(0.35, 0.8):.2f}"/>')
    z(f'<circle cx="500" cy="500" r="{R2}" fill="none" stroke="#c8500a" stroke-width="5" opacity="0.6"/>',
      f'<circle cx="500" cy="500" r="{R2 - 6}" fill="none" stroke="#fff6c8" stroke-width="3" opacity="0.5" stroke-dasharray="16 12"/>')
    # núcleo
    z(f'<circle cx="500" cy="500" r="150" fill="{z.rad((500, 500), 150, [(0, "#ffffff"), (0.5, "#fffbe0"), (0.85, "#fff0a0"), (1, "#ffd84a")])}"/>',
      '<circle cx="500" cy="500" r="160" fill="#ffffff" opacity="0.35" filter="url(#blur20)"/>',
      '<circle cx="500" cy="500" r="150" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.8"/>')
    # sombra suave en la parte de abajo a la derecha del corte (volumen)
    z(f'<circle cx="500" cy="500" r="{R}" fill="{z.lin((200, 200), (860, 860), [(0, "#000000", 0), (0.6, "#000000", 0), (1, "#3a0a00", 0.35)])}"/>')
    z.guardar(textura=True)
    return _a(n)


# =========================================================================== termómetro
def termo_rayo(n="termo_rayo"):
    """Termómetro de cristal al máximo (300×1000; el bulbo abajo en 150,870)."""
    z = Lz(n, 300, 1000, luz=(-0.6, -0.8), rim="#ffffff")
    sombra_suelo(z, 150, 980, 110, 14)
    z(f'<rect x="100" y="56" width="100" height="790" rx="50" fill="{z.lin((100, 0), (200, 0), [(0, "#cfd8e6"), (0.35, "#f4f8ff"), (1, "#8e9aae")])}"/>',
      f'<circle cx="150" cy="870" r="100" fill="{z.lin((50, 0), (250, 0), [(0, "#cfd8e6"), (0.35, "#f4f8ff"), (1, "#8e9aae")])}"/>',
      f'<circle cx="150" cy="870" r="80" fill="{z.rad((120, 840), 100, [(0, "#ff8a8a"), (0.5, "#e8202a"), (1, "#8a0a12")])}"/>',
      f'<rect x="128" y="80" width="44" height="780" rx="22" fill="{z.lin((128, 0), (172, 0), [(0, "#ff6a6a"), (0.4, "#e8202a"), (1, "#8a0a12")])}"/>',
      '<rect x="134" y="86" width="10" height="760" rx="5" fill="#ffd0d0" opacity="0.6"/>',
      '<circle cx="122" cy="840" r="20" fill="#ffffff" opacity="0.55"/>',
      *[f'<path d="M200 {y} l{26 if k % 2 == 0 else 14} 0" stroke="#3a4458" stroke-width="5" stroke-linecap="round"/>' for k, y in enumerate(range(140, 820, 68))],
      '<rect x="108" y="70" width="14" height="760" rx="7" fill="#ffffff" opacity="0.55"/>',
      '<rect x="100" y="56" width="100" height="790" rx="50" fill="none" stroke="#5a6478" stroke-width="3" opacity="0.6"/>')
    z.guardar(textura=False)
    return _a(n)


# =========================================================================== la persona (perfil al sol)
def cara_perfil(n="cara_perfil"):
    """Primer plano de perfil (900×1300) de la persona del vídeo, mirando a la DERECHA con los ojos cerrados y la cara al
    Sol (luz cálida desde la derecha). La cara ocupa la mitad de arriba; el cuello y el hombro se funden abajo."""
    w, h, u = 900, 1300, 620
    z = Lz(n, w, h, **CALOR)
    N = (400, 960)
    Pv = (N[0], N[1] + 2.38 * u)
    z.defs.append('<linearGradient id="cpfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0.82" stop-color="#fff"/><stop offset="0.995" stop-color="#000"/></linearGradient>'
                  f'<mask id="cpm" maskUnits="userSpaceOnUse" x="0" y="0" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="url(#cpfade)"/></mask>')
    z('<g mask="url(#cpm)">')
    ex = dict(IP.EXP["cerrados"], boca="serena")
    figura(z, Pv, u, MIRADOR, "perfil", tronco=182, cab=dict(ex=ex, ang=-10, esc=1.0),
           brazos=[dict(lado="near", a1=-4, a2=0, mano=dict(t="nada")), dict(lado="far", a1=6, a2=4, mano=dict(t="nada"))])
    z('</g>')
    # baño de luz dorada en el lado de la cara que mira al Sol
    z.guardar()
    return _a(n)


# =========================================================================== interruptor
def interruptor(n, encendido):
    """Interruptor de pared (400×600): placa con bisel y tornillos, tecla basculante y piloto naranja."""
    z = Lz(n, 400, 600, luz=(-0.6, -0.8), rim="#ffffff")
    z('<rect x="58" y="50" width="290" height="520" rx="34" fill="#000" opacity="0.35" filter="url(#blur20)"/>',
      f'<rect x="50" y="36" width="300" height="520" rx="34" fill="{z.lin((50, 36), (350, 556), [(0, "#ffffff"), (0.5, "#eceae4"), (1, "#b9b5ab")])}"/>',
      f'<rect x="62" y="48" width="276" height="496" rx="26" fill="{z.lin((0, 48), (0, 544), [(0, "#f6f4ef"), (1, "#d6d2c8")])}"/>')
    for y in (86, 506):
        z(f'<circle cx="200" cy="{y}" r="13" fill="{z.rad((196, y - 4), 15, [(0, "#ffffff"), (1, "#9a968c")])}"/>',
          f'<path d="M190 {y} L210 {y}" stroke="#6a665e" stroke-width="3"/>')
    z(f'<rect x="118" y="140" width="164" height="320" rx="20" fill="{z.lin((0, 140), (0, 460), [(0, "#9a968c"), (1, "#c9c5bb")])}"/>')
    if encendido:   # parte de arriba hundida, abajo saliente
        z(f'<path d="M126 150 L274 150 L274 300 L126 300 Z" fill="{z.lin((0, 150), (0, 300), [(0, "#d8d4ca"), (1, "#f4f2ec")])}"/>',
          f'<path d="M126 300 L274 300 L268 450 L132 450 Z" fill="{z.lin((0, 300), (0, 450), [(0, "#ffffff"), (1, "#dcd8ce")])}"/>',
          '<path d="M126 300 L274 300" stroke="#ffffff" stroke-width="4"/>',
          f'<circle cx="200" cy="410" r="14" fill="{z.rad((200, 410), 30, [(0, "#fff0b0"), (0.4, "#ff9a1a"), (1, "#ff9a1a", 0)])}"/>',
          '<circle cx="200" cy="410" r="40" fill="#ffb02e" opacity="0.35" filter="url(#blur8)"/>')
    else:
        z(f'<path d="M132 150 L268 150 L274 300 L126 300 Z" fill="{z.lin((0, 150), (0, 300), [(0, "#dcd8ce"), (1, "#ffffff")])}"/>',
          f'<path d="M126 300 L274 300 L274 450 L126 450 Z" fill="{z.lin((0, 300), (0, 450), [(0, "#f4f2ec"), (1, "#d0ccc2")])}"/>',
          '<path d="M126 300 L274 300" stroke="#8a867c" stroke-width="4"/>',
          '<circle cx="200" cy="410" r="12" fill="#5a4a3a"/>')
    z.guardar(textura=False)
    return _a(n)


# =========================================================================== neandertal, hoguera y cueva
def neandertal(n="neandertal"):
    """Neandertal de cuerpo entero (700×1000), de perfil mirando a la DERECHA (a la hoguera), con ropa de pieles, barba y
    lanza. Pies en y≈975 (0,975 de la altura), centrado en x≈330. Luz del fuego desde la derecha."""
    w, h, u = 700, 1000, 118
    z = Lz(n, w, h, **FUEGO)
    suelo = 975
    Pv = (330, suelo - IP.pie_suelo(u) + 0.05 * u)
    sombra_suelo(z, 340, suelo - 4, 1.7 * u)

    def lanza(z, J):
        M = J["mano_near"]
        z(f'<path d="M{F(M[0] + 6)} {F(suelo - 10)} L{F(M[0] - 2)} {F(M[1] - 3.6 * u)}" stroke="{z.lin((0, suelo), (0, M[1] - 3.6 * u), [(0, "#3a2414"), (1, "#7a5232")])}" stroke-width="15" stroke-linecap="round"/>',
          f'<path d="M{F(M[0] - 2)} {F(M[1] - 3.6 * u)} l-16 -10 l12 -78 l16 74 Z" fill="{z.lin((0, M[1] - 3.6 * u - 90), (0, M[1] - 3.6 * u), [(0, "#c9c2b8"), (1, "#5a5650")])}"/>',
          f'<path d="M{F(M[0] - 10)} {F(M[1] - 3.6 * u + 6)} l20 -8" stroke="#8a6a3a" stroke-width="6"/>')

    def pieles(z, J):
        """Capa de piel sobre los hombros con borde de pelo."""
        S = J["hombro_near"]
        N = J["N"]
        x0, y0 = N[0] - 0.75 * u, N[1] + 0.05 * u
        d = (f"M{F(x0)} {F(y0)} Q{F(N[0])} {F(N[1] - 0.25 * u)} {F(N[0] + 0.7 * u)} {F(y0 + 0.1 * u)} L{F(N[0] + 0.62 * u)} {F(y0 + 1.15 * u)} "
             f"Q{F(N[0])} {F(y0 + 1.45 * u)} {F(x0 + 0.05 * u)} {F(y0 + 1.1 * u)} Z")
        z(f'<path d="{d}" fill="{z.lin((x0, 0), (N[0] + 0.7 * u, 0), [(0, "#4a3320"), (0.6, "#8a6844"), (1, "#c9a070")])}"/>')
        rr = random.Random(4)
        for k in range(26):
            t = k / 25
            x = x0 + 0.05 * u + t * (1.3 * u)
            y = y0 + 1.1 * u + math.sin(t * math.pi) * 0.33 * u
            z(f'<path d="M{F(x)} {F(y - 8)} l{F(rr.uniform(-6, 6))} {F(rr.uniform(14, 26))}" stroke="{rr.choice(["#5a4028", "#8a6844", "#3a2818"])}" stroke-width="5" stroke-linecap="round"/>')
        for k in range(14):
            x, y = x0 + rr.uniform(0.1, 1.3) * u, y0 + rr.uniform(0.1, 1.0) * u
            z(f'<path d="M{F(x)} {F(y)} q4 10 -2 20" stroke="#2e2014" stroke-width="3" fill="none" opacity="0.4"/>')
        del S

    ex = dict(ojo=0.85, mira=(0.6, 0.1), ceja=(3, 1), boca="neutra")
    figura(z, Pv, u, NEANDER, "perfil", tronco=176, cab=dict(ex=ex, ang=4, esc=1.05),
           brazos=[dict(lado="near", obj=(Pv[0] + 1.45 * u, Pv[1] - 0.95 * u), flex=1, ah=-80, mano=dict(t="lado", c=0.8, pal=1)), dict(lado="far", a1=-8, a2=6, mano=dict(t="lado", c=0.5, pal=1))],
           piernas=[dict(lado="near", a1=10, a2=4, pie=dict(ang=0)), dict(lado="far", a1=-12, a2=-6, pie=dict(ang=0))],
           capas=[(30, lanza), (12, pieles)], ancho=1.12)
    z.guardar()
    return _a(n)


def hoguera(n="hoguera"):
    """Hoguera (400×400; base de los troncos en y≈330): piedras, troncos con corteza, llamas en tres capas y brasas."""
    z = Lz(n, 400, 400, luz=(0, -1), rim="#ffcf8a")
    z(f'<circle cx="200" cy="230" r="196" fill="{z.rad((200, 230), 196, [(0, "#ffcf6a", 0.6), (0.5, "#ff8a2a", 0.22), (1, "#ff6a1a", 0)])}"/>',
      '<ellipse cx="200" cy="342" rx="150" ry="22" fill="#000" opacity="0.45" filter="url(#blur8)"/>')
    rr = random.Random(2)
    for k in range(9):     # piedras
        a = math.pi * (0.05 + 0.9 * k / 8)
        x, y = 200 - 140 * math.cos(a), 330 + 18 * math.sin(a) - 4
        s = rr.uniform(22, 30)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(s)}" ry="{F(s * 0.62)}" fill="{z.rad((x - 6, y - 8), s * 1.2, [(0, "#9a8a7a"), (0.5, "#5a4e44"), (1, "#2a2420")])}"/>',
          f'<path d="M{F(x - s * 0.6)} {F(y - s * 0.4)} q{F(s * 0.5)} {F(-s * 0.3)} {F(s)} 0" stroke="#ffcf8a" stroke-width="3" fill="none" opacity="0.6"/>')
    for (x0, y0, x1, y1) in ((92, 336, 300, 292), (300, 340, 104, 296), (150, 345, 250, 290)):
        g = z.lin((0, min(y0, y1) - 20), (0, max(y0, y1) + 20), [(0, "#a8784a"), (0.5, "#5a3a22"), (1, "#2a1a10")])
        z(f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{g}" stroke-width="30" stroke-linecap="round"/>',
          f'<path d="M{x0} {y0 - 8} L{x1} {y1 - 8}" stroke="#ffb15e" stroke-width="4" opacity="0.5" stroke-linecap="round"/>',
          f'<circle cx="{x1}" cy="{y1}" r="13" fill="#ff8a2a" opacity="0.8"/>')
    llamas = [("M200 40 C250 130 316 190 282 288 C262 330 140 330 120 288 C88 200 170 150 200 40 Z", [(0, "#ffde6a"), (0.5, "#ff8a1a"), (1, "#d8340a")]),
              ("M160 120 C180 170 150 220 165 290 L120 290 C100 230 130 180 160 120 Z", [(0, "#ffb02e"), (1, "#e8501a")]),
              ("M204 120 C232 190 262 230 238 290 C226 316 176 316 166 290 C148 240 190 200 204 120 Z", [(0, "#fffbe0"), (0.5, "#ffe27a"), (1, "#ffb02e")]),
              ("M202 210 C214 246 226 264 214 292 C206 304 192 304 186 292 C178 270 196 248 202 210 Z", [(0, "#ffffff"), (1, "#fff3b0")])]
    for d, st in llamas:
        z(f'<path d="{d}" fill="{z.lin((0, 40), (0, 320), st)}"/>')
    for _ in range(16):
        x, y = rr.uniform(120, 290), rr.uniform(40, 220)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr.uniform(2, 4.5))}" fill="#ffd27a" opacity="{rr.uniform(0.5, 0.95):.2f}"/>')
    z.guardar(textura=False)
    return _a(n)


def bg_cueva(n="bg_cueva", dirsvg=None):
    """Cueva de piedra con la luz cálida de una hoguera (fuera de la pieza) en el suelo, a la derecha: la sala del vídeo
    largo (`ilus_escenarios._sala`, roca con vetas, techo con estalactitas, suelo con piedras), más una boca al fondo con
    el cielo del atardecer. Suelo en y≈1300 (donde se posan el neandertal y la hoguera)."""
    L = IE.Lienzo(n, 1080, 1920, 2117)
    IE._sala(L, "calida", sem=23)
    # resplandor de fuego en el suelo y en las paredes de la derecha
    L.add(L.luz(720, 1320, 520, 260, "#ff9a3a", 0.55), L.luz(860, 900, 380, 600, "#ff8a2a", 0.22))
    L.guardar(dirsvg, n)
    return _a(n)


# =========================================================================== el estadio lleno, visto desde arriba
_ROPA = [("#a8402e", "#d0664e", "#5e2016"), ("#2f5a9e", "#557ec4", "#162c52"), ("#3a7a48", "#5aa06a", "#1c4224"),
         ("#6a3a6a", "#92608e", "#381a38"), ("#3a3a4a", "#5a5a6e", "#1a1a24"), ("#2a7a7a", "#4aa2a2", "#144444"),
         ("#7a5a3a", "#a07a54", "#42301c")]
_PELO = [("#2a1a10", "#5a3a24"), ("#0e0a08", "#3a3028"), ("#8a5a2a", "#c08a4a"), ("#c9a26b", "#f0d29a"), ("#6a6a6a", "#a8a8a8")]


def _persona_arriba(z, x, y, s, ropa, pelo, grads, ang=0, brazos=0.0):
    """Una persona de la grada vista desde arriba y por detrás (mira al campo, hacia el fondo de la pantalla): espalda con
    luz de arriba a la izquierda, cuello, orejas y nuca con pelo; brazos=1 los levanta (celebra), brazos<0 los abre a los
    lados (se abre paso)."""
    gr, gp = grads
    z(f'<g transform="translate({F(x)} {F(y)}) rotate({F(ang)}) scale({s:.3f})">')
    if brazos > 0:
        for sg in (-1, 1):
            z(f'<path d="M{sg * 34} 6 Q{sg * 52} -30 {sg * 44} {-60 - 10 * brazos}" stroke="{ropa[2]}" stroke-width="15" fill="none" stroke-linecap="round"/>',
              f'<circle cx="{sg * 44}" cy="{-64 - 10 * brazos}" r="8" fill="#c98d66"/>')
    elif brazos < 0:
        for sg in (-1, 1):
            z(f'<path d="M{sg * 36} 8 Q{sg * 66} 4 {sg * 78} -16" stroke="{ropa[2]}" stroke-width="15" fill="none" stroke-linecap="round"/>',
              f'<circle cx="{sg * 80}" cy="-20" r="8" fill="#c98d66"/>')
    z(f'<path d="M-46 80 L-46 22 C-46 0 -30 -8 0 -8 C30 -8 46 0 46 22 L46 80 Z" fill="{gr}"/>',
      f'<path d="M-40 6 Q0 -10 40 6" stroke="{ropa[1]}" stroke-width="4" fill="none" opacity="0.7"/>',
      f'<path d="M0 0 L0 70" stroke="{ropa[2]}" stroke-width="3" opacity="0.45"/>',
      '<rect x="-10" y="-26" width="20" height="22" rx="6" fill="#a86c4c"/>',
      '<ellipse cx="-21" cy="-40" rx="5" ry="8" fill="#c98d66"/><ellipse cx="21" cy="-40" rx="5" ry="8" fill="#b07656"/>',
      f'<path d="M-21 -36 C-23 -56 -12 -64 0 -64 C12 -64 23 -56 21 -36 C18 -24 10 -20 0 -20 C-10 -20 -18 -24 -21 -36 Z" fill="{gp}"/>',
      f'<path d="M-11 -54 Q-2 -60 8 -56" stroke="{pelo[1]}" stroke-width="3" fill="none" opacity="0.8"/>',
      '</g>')


def gente_estadio(n="gente_estadio"):
    """Multitud de un estadio vista desde arriba (1080×1920): gradas de cemento y cientos de personas con ropa de colores,
    cabezas con pelo, sombra propia y luz desde arriba a la izquierda. Sin pasillos: no hay por dónde salir."""
    z = Lz(n, 1080, 1920, luz=(-0.6, -0.8), rim="#fff1d8")
    z(f'<rect width="1080" height="1920" fill="{z.lin((0, 0), (0, 1920), [(0, "#3a3e48"), (1, "#24262e")])}"/>')
    for y in range(0, 1920, 132):   # escalones de la grada
        z(f'<rect x="0" y="{y}" width="1080" height="10" fill="#6a6e78" opacity="0.5"/>', f'<rect x="0" y="{y + 10}" width="1080" height="6" fill="#111318" opacity="0.5"/>')
    gr = [z.lin((0, -10), (0, 80), [(0, c[1]), (0.35, c[0]), (1, c[2])]) for c in _ROPA]
    gp = [z.rad((-8, -56), 30, [(0, p[1]), (1, p[0])]) for p in _PELO]
    rr = random.Random(12)
    for fila, y in enumerate(range(-20, 2000, 74)):
        x = -40 + (fila % 2) * 52
        while x < 1120:
            i, j = rr.randrange(len(_ROPA)), rr.randrange(len(_PELO))
            _persona_arriba(z, x + rr.uniform(-8, 8), y + rr.uniform(-5, 5), rr.uniform(0.95, 1.08), _ROPA[i], _PELO[j], (gr[i], gp[j]),
                            ang=rr.uniform(-6, 6), brazos=1.0 if rr.random() < 0.08 else 0.0)
            x += 104 + rr.uniform(-6, 6)
    z(f'<rect width="1080" height="1920" fill="{z.rad((540, 960), 1150, [(0.55, "#000000", 0), (1, "#000000", 0.55)])}"/>')
    z.guardar(textura=True)
    return _a(n)


def persona_arriba(n="persona_arriba"):
    """La persona que intenta salir del estadio (200×200), vista como la grada (desde arriba y por detrás), con chaqueta amarilla y los brazos abiertos abriéndose paso."""
    z = Lz(n, 200, 200, luz=(-0.6, -0.8), rim="#ffffff")
    ropa = ("#ffd23f", "#fff09a", "#b8860b")
    gr = z.lin((0, -10), (0, 80), [(0, ropa[1]), (0.35, ropa[0]), (1, ropa[2])])
    gp = z.rad((-8, -56), 30, [(0, "#5a3a24"), (1, "#2a1a10")])
    z('<circle cx="100" cy="100" r="90" fill="#ffd23f" opacity="0.25" filter="url(#blur8)"/>')
    _persona_arriba(z, 100, 104, 1.05, ropa, _PELO[0], (gr, gp), ang=0, brazos=-1)
    z.guardar(textura=False)
    return _a(n)


# =========================================================================== el ojo
def ojo(n="ojo", dirsvg=None):
    """Ojo de cerca (900×520): el ojo del vídeo largo (`ilus_objetos_mundo.ojo`, 780×480) centrado en el lienzo antiguo."""
    import ilus_objetos_mundo as IOM
    IOM.ojo()   # escribe "ojo" (780×480) en ilus.OUT
    ruta = os.path.join(dirsvg, "ojo.svg")
    t = open(ruta, encoding="utf-8").read()
    t = re.sub(r"<\?xml[^>]*\?>", "", t)
    t = re.sub(r"<svg\b[^>]*>", '<svg x="60" y="20" width="780" height="480" viewBox="0 0 780 480">', t, count=1)
    piel = ('<defs><radialGradient id="ojv_p" cx="450" cy="250" r="470" gradientUnits="userSpaceOnUse">'
            '<stop offset="0" stop-color="#d89a76"/><stop offset="1" stop-color="#d89a76"/></radialGradient></defs>'
            '<rect width="900" height="520" fill="url(#ojv_p)"/>')
    open(ruta, "w", encoding="utf-8").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="900" height="520" viewBox="0 0 900 520">{piel}{t}</svg>')
    return _a(n)


# =========================================================================== escenario: atardecer sobre el mar
def bg_atardecer_mar(n="bg_atardecer_mar", dirsvg=None):
    """Atardecer sobre el mar (1080×1920) SIN el Sol (el Sol es una pieza aparte que se mueve): cielo naranja y violeta en
    capas, nubes con borde dorado, mar con reflejo, costa con rocas en primer plano oscuro. Horizonte en y=1180, suelo de
    las rocas de delante en y≈1560 (para posar a la persona)."""
    L = IE.Lienzo(n, 1080, 1920, 3311)
    r = random.Random(33)
    L.add(f'<rect width="1080" height="1920" fill="{L.lg((0, "#2a1a4a"), (0.35, "#7a3a6a"), (0.55, "#e8704a"), (0.62, "#ffb05a"))}"/>')
    L.add(L.luz(540, 1180, 700, 380, "#ffd27a", 0.75), L.luz(540, 1180, 260, 140, "#fff3c0", 0.8))
    for k in range(7):   # nubes alargadas con borde dorado
        y = r.uniform(380, 1040)
        x = r.uniform(-100, 900)
        wn = r.uniform(260, 520)
        hn = r.uniform(26, 50)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{wn * 0.3:.0f} {-hn:.0f} {wn * 0.6:.0f} {-hn * 0.4:.0f} q{wn * 0.25:.0f} {-hn * 0.8:.0f} {wn * 0.4:.0f} {hn * 0.4:.0f} z" fill="#5a2a5a" opacity="0.7"/>',
              f'<path d="M{x + wn * 0.05:.0f} {y + 4:.0f} L{x + wn * 0.95:.0f} {y + 4:.0f}" stroke="#ffb05a" stroke-width="5" opacity="0.75" stroke-linecap="round"/>')
    # mar
    L.add(f'<rect x="0" y="1180" width="1080" height="740" fill="{L.lg((0, "#e8804a"), (0.15, "#7a3a5a"), (1, "#1a1030"))}"/>')
    for k in range(60):   # reflejo del Sol en el agua
        y = 1190 + k * 9 + r.uniform(-2, 2)
        wr = max(20, 260 - k * 3.4) * r.uniform(0.6, 1.2)
        L.add(f'<path d="M{540 - wr / 2 + r.uniform(-30, 30):.0f} {y:.0f} l{wr:.0f} 0" stroke="#ffd27a" stroke-width="{max(1.5, 5 - k * 0.06):.1f}" opacity="{max(0.12, 0.85 - k * 0.012):.2f}" stroke-linecap="round"/>')
    L.add('<rect x="0" y="1176" width="1080" height="6" fill="#ffe6a0" opacity="0.6"/>')
    # rocas de primer plano (oscuras, con borde cálido)
    pts = [(-20, 1600), (160, 1540), (320, 1565), (520, 1550), (700, 1570), (880, 1535), (1100, 1580), (1100, 1940), (-20, 1940)]
    L.add(f'<path d="{suave(pts)}" fill="{L.lg((0, "#3a2030"), (0.3, "#1a0e18"), (1, "#08050a"))}"/>',
          f'<path d="{suave(pts[:7], cerrado=False)}" stroke="#ff9a5a" stroke-width="5" fill="none" opacity="0.55"/>')
    L.add(L.polvo(40, 0, 300, 1080, 1150, "#ffe6c0", 2.2, 0.5, sem=7))
    L.guardar(dirsvg, n)
    return _a(n)


# =========================================================================== todo
def generar(dirsvg):
    os.makedirs(dirsvg, exist_ok=True)
    ilus.OUT = dirsvg
    sol_v(); sol_apagado(); tierra_v(); foton(); chispa(); sol_corte(); termo_rayo()
    cara_perfil(); interruptor("interruptor_on", True); interruptor("interruptor_off", False)
    neandertal(); hoguera(); bg_cueva(dirsvg=dirsvg); gente_estadio(); persona_arriba()
    ilus.OUT = dirsvg
    ojo(dirsvg=dirsvg)
    bg_atardecer_mar(dirsvg=dirsvg)
    ilus.OUT = dirsvg
    return list(NOMBRES)


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
