"""Ilustraciones del vídeo 02 («En el espacio las lágrimas NO caen») del lote 2026-11-24-tarde, redibujadas con el ESTILO DEL
VÍDEO LARGO (luz principal, degradados de volumen, luz de borde, grano, fondos por capas y personas de `ilus_personajes`).
Mismos nombres y lienzos que las piezas antiguas (`ilus_1124t.py` y las del 23-11 que usa el 02), para `gen_02_v2.py`.
El astronauta es genérico: pelo negro corto, sin bigote ni parecido con ningún astronauta real.
Uso: python3 ilus_1124t_v02.py DIR_SVG"""
import inspect, math, os, random, sys

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_escenarios import suave, linea_ruido, _nube, mezcla  # noqa: E402
import ilus_personajes as IP  # noqa: E402
from ilus_personajes import Lz, mat, F, mix, figura, _pj, PIEL2, pliegue  # noqa: E402

LED = dict(luz=(-0.55, -0.85), rim="#cfefff")      # luz blanca fría de los paneles del módulo
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
NOMBRES = []
# el astronauta del vídeo (genérico): pelo negro corto, afeitado, polo azul marino de la misión y pantalón caqui
ASTRO = _pj(nombre="astro", peinado="corto", pelo="#1c1612", iris="#3a2616", piel=PIEL2, labio="#a8604e", edad=40, fem=False,
            top=mat("#24406e", "#4a6fa6", "#121f38"), prenda="camisa", pant=mat("#7a7458", "#a39c7a", "#45412e"),
            calzado="zapato", bota=mat("#8e949e", "#c4c9d0", "#555a62"), suela="#3a3e44")
ASTRO_C = dict(ASTRO, prenda="camiseta", manga="corta", pantalon="corto", top=mat("#24406e", "#4a6fa6", "#121f38"),
               pant=mat("#2e3440", "#525b6b", "#191d25"))
# ojo izquierdo (el de la izquierda de la pantalla) de cara_astro, en px del lienzo 700×820: lo usa gen_02_v2
OJO = (275, 337)
CARA_U = 520


def _a(n):
    NOMBRES.append(n)
    return n


_guardar_lz = Lz.guardar


def _guardar(z, textura=True):
    z.b.insert(0, f'<rect width="{z.w}" height="{z.h}" fill="#000000" opacity="0"/>')
    _guardar_lz(z, textura)


# =========================================================================== agua (bola, lágrima)
def _agua(z, d, cx, cy, r, sem=1, rg=None, gc=None):
    """Relleno de agua transparente: cuerpo azulado semitransparente, borde refractado más oscuro, cáustica clara abajo a la
    derecha, reflejo grande arriba a la izquierda (ventana del módulo) y brillo puntual."""
    cl = z.clip(d)
    gx, gy = gc or (cx - r * 0.25, cy - r * 0.3)
    z(f'<path d="{d}" fill="{z.rad((gx, gy), rg or r * 1.25, [(0, "#f2fdff", 0.55), (0.45, "#9fdcff", 0.45), (0.8, "#3e9ee6", 0.62), (1, "#15558f", 0.9)])}"/>')
    z(f'<g clip-path="{cl}">',
      # mundo reflejado (módulo claro arriba, oscuro abajo), muy suave
      f'<rect x="{F(cx - r * 3)}" y="{F(cy - r * 3)}" width="{F(r * 6)}" height="{F(r * 6)}" fill="{z.lin((0, cy - r), (0, cy + r), [(0, "#ffffff", 0.18), (0.5, "#ffffff", 0), (0.62, "#0a2a4a", 0.12), (1, "#0a2a4a", 0.3)])}"/>',
      # cáustica (la luz atraviesa la bola y se concentra abajo a la derecha)
      f'<ellipse cx="{F(cx + r * 0.32)}" cy="{F(cy + r * 0.48)}" rx="{F(r * 0.52)}" ry="{F(r * 0.3)}" transform="rotate(-28 {F(cx + r * 0.32)} {F(cy + r * 0.48)})" '
      f'fill="{z.rad((cx + r * 0.32, cy + r * 0.5), r * 0.55, [(0, "#ffffff", 0.75), (0.5, "#c8f4ff", 0.35), (1, "#c8f4ff", 0)])}"/>',
      # anillo de refracción interior (luz de borde)
      f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(r * 0.97)}" fill="none" stroke="{z.lin((cx - r, cy - r), (cx + r, cy + r), [(0, "#ffffff", 0.0), (0.55, "#ffffff", 0.0), (1, "#e8fbff", 0.85)])}" stroke-width="{F(r * 0.08)}"/>',
      '</g>')
    # reflejo de ventana (rectángulo curvado) y brillos
    hx, hy = cx - r * 0.42, cy - r * 0.45
    z(f'<path d="M{F(hx - r * 0.22)} {F(hy + r * 0.1)} Q{F(hx - r * 0.18)} {F(hy - r * 0.2)} {F(hx + r * 0.12)} {F(hy - r * 0.24)} '
      f'Q{F(hx + r * 0.2)} {F(hy - r * 0.12)} {F(hx + r * 0.08)} {F(hy - r * 0.02)} Q{F(hx - r * 0.08)} {F(hy + r * 0.02)} {F(hx - r * 0.12)} {F(hy + r * 0.16)} '
      f'Q{F(hx - r * 0.2)} {F(hy + r * 0.24)} {F(hx - r * 0.22)} {F(hy + r * 0.1)} Z" fill="#ffffff" opacity="0.88"/>',
      f'<circle cx="{F(hx + r * 0.2)}" cy="{F(hy + r * 0.16)}" r="{F(r * 0.045)}" fill="#ffffff" opacity="0.9"/>',
      f'<circle cx="{F(cx + r * 0.55)}" cy="{F(cy - r * 0.38)}" r="{F(r * 0.03)}" fill="#ffffff" opacity="0.6"/>',
      f'<path d="{d}" fill="none" stroke="#1d5f9a" stroke-width="{F(max(1.5, r * 0.012))}" opacity="0.55"/>')


def bola_agua(n="bola_agua"):
    z = Lz(n, 400, 400, **LED)
    r = 180
    d = f"M{200 - r} 200 A{r} {r} 0 1 0 {200 + r} 200 A{r} {r} 0 1 0 {200 - r} 200 Z"
    z(f'<circle cx="200" cy="200" r="{r + 12}" fill="{z.rad((200, 200), r + 14, [(0.85, "#9fe4ff", 0.35), (1, "#9fe4ff", 0)])}"/>')
    _agua(z, d, 200, 200, r)
    z.guardar(textura=False)
    return _a(n)


def lagrima(n="lagrima"):
    z = Lz(n, 200, 300, **LED)
    d = "M100 18 C104 40 168 150 170 206 C172 254 140 286 100 286 C60 286 28 254 30 206 C32 150 96 40 100 18 Z"
    _agua(z, d, 100, 210, 74, rg=190, gc=(84, 150))
    z('<path d="M58 170 Q52 206 64 236" stroke="#ffffff" stroke-width="9" fill="none" stroke-linecap="round" opacity="0.7"/>')
    z.guardar(textura=False)
    return _a(n)


# =========================================================================== el astronauta (cara, cuerpo)
_CONT = dict(IP.CONTORNO)
_OREJA = list(IP.VISTA["frente"]["oreja"])
PUFF = ("M0 -50 C26 -50 42 -36 43 -10 C45 8 46 24 40 36 C31 49 16 54 0 54 C-16 54 -31 49 -40 36 "
        "C-46 24 -45 8 -43 -10 C-42 -36 -26 -50 0 -50 Z")
_tubo_orig = IP.tubo
_FINAS = [1.0]


def _tubo_piernas(z, A, B, r1, r2, m, **k):
    """`tubo` que adelgaza solo las piernas (las llamadas desde `dib_pierna`), para las «piernas de pájaro»."""
    if _FINAS[0] != 1.0 and inspect.stack()[1].function == "dib_pierna":
        r1, r2 = r1 * _FINAS[0], r2 * _FINAS[0]
    return _tubo_orig(z, A, B, r1, r2, m, **k)


def _hinchar(on):
    IP.CONTORNO["frente"] = PUFF if on else _CONT["frente"]
    IP.VISTA["frente"]["oreja"] = [(-42, 3, -1), (42, 3, 1)] if on else _OREJA


def _cascos(z, C, u):
    """Auriculares de comunicaciones: diadema por encima del pelo, cascos en las orejas y micrófono de varilla."""
    k = u / 100
    xl, xr, yo = C[0] - 38.5 * k, C[0] + 38.5 * k, C[1] + 2 * k
    top = C[1] - 57 * k
    z(f'<path d="M{F(xl)} {F(yo - 6 * k)} C{F(xl - 4 * k)} {F(top - 4 * k)} {F(xr + 4 * k)} {F(top - 4 * k)} {F(xr)} {F(yo - 6 * k)}" fill="none" '
      f'stroke="{z.lin((0, top), (0, yo), [(0, "#7a828e"), (0.4, "#3a3f48"), (1, "#1c1f24")])}" stroke-width="{F(5.5 * k)}" stroke-linecap="round"/>',
      f'<path d="M{F(xl)} {F(yo - 6 * k)} C{F(xl - 3 * k)} {F(top - 2 * k)} {F(C[0])} {F(top - 3.5 * k)} {F(C[0])} {F(top - 3.5 * k)}" fill="none" stroke="#c8d0da" stroke-width="{F(1.4 * k)}" opacity="0.6"/>')
    for x, s in ((xl, -1), (xr, 1)):
        g = z.rad((x - 3 * k, yo - 5 * k), 13 * k, [(0, "#5a616c"), (0.6, "#262a31"), (1, "#121418")])
        z(f'<ellipse cx="{F(x + s * 1.5 * k)}" cy="{F(yo)}" rx="{F(7.5 * k)}" ry="{F(12 * k)}" fill="{g}"/>',
          f'<ellipse cx="{F(x + s * 1.5 * k - 2 * k)}" cy="{F(yo - 4 * k)}" rx="{F(2.2 * k)}" ry="{F(4.5 * k)}" fill="#ffffff" opacity="0.25"/>')
    # micrófono: del casco izquierdo hacia la comisura
    z(f'<path d="M{F(xl + 2 * k)} {F(yo + 8 * k)} Q{F(xl + 4 * k)} {F(C[1] + 34 * k)} {F(C[0] - 13 * k)} {F(C[1] + 33 * k)}" fill="none" stroke="#24272d" stroke-width="{F(2.6 * k)}" stroke-linecap="round"/>',
      f'<ellipse cx="{F(C[0] - 13 * k)}" cy="{F(C[1] + 33 * k)}" rx="{F(4.2 * k)}" ry="{F(3.2 * k)}" fill="#2a2e35"/>',
      f'<ellipse cx="{F(C[0] - 14 * k)}" cy="{F(C[1] + 32 * k)}" rx="{F(1.6 * k)}" ry="{F(1.1 * k)}" fill="#ffffff" opacity="0.35"/>')


def cara_astro(n="cara_astro", hinchada=False):
    """Primerísimo plano del astronauta de frente (lienzo 700×820). El ojo de la izquierda de la pantalla está en OJO."""
    z = Lz(n, 700, 820, **LED)
    u = CARA_U
    C = (350, OJO[1] - 0.03 * u)
    Pv = (350, C[1] + 0.76 * u + 2.38 * u)
    _hinchar(hinchada)
    ex = dict(ojo=0.62, mira=(0, 0.15), ceja=(2, -3), boca="tensa", mejilla=2.4, ojeras=1) if hinchada else dict(ojo=1.05, mira=(0, 0), ceja=(-1, 0), boca="neutra")
    nariz = '<ellipse cx="0" cy="17" rx="7.5" ry="5.5" fill="#e0605a" opacity="0.42"/><ellipse cx="0" cy="18" rx="4" ry="3" fill="#ff7a70" opacity="0.35"/>' if hinchada else ""
    figura(z, Pv, u, ASTRO, "frente", cab=dict(ex=ex, ang=0, esc=1.0, extra_del=nariz),
           brazos=[dict(lado="L", a1=-14, a2=-6, mano=dict(t="nada")), dict(lado="R", a1=14, a2=6, mano=dict(t="nada"))])
    _hinchar(False)
    _cascos(z, C, u)
    z.guardar()
    return _a(n)


def _cuerpo(n, w, h, u, Pv, brazos, piernas, pj, ex="neutra", esc=1.07, finas=1.0, hinchada=False, ang=0, tronco=180, extra=None):
    z = Lz(n, w, h, **LED)
    _FINAS[0] = finas
    IP.tubo = _tubo_piernas
    _hinchar(hinchada)
    try:
        figura(z, Pv, u, pj, "frente", tronco=tronco, cab=dict(ex=ex, ang=ang, esc=esc), brazos=brazos, piernas=piernas)
    finally:
        IP.tubo = _tubo_orig
        _FINAS[0] = 1.0
        _hinchar(False)
    if extra:
        extra(z)
    z.guardar()
    return _a(n)


def cuerpo_flujo(n="cuerpo_flujo", espacio=False):
    """El astronauta de cuerpo entero, de frente, con camiseta y pantalón corto de hacer ejercicio (420×1000).
    espacio=True: cara hinchada y algo más grande, piernas finas («piernas de pájaro»)."""
    u = 116
    Pv = (210, 1000 - 20 - IP.pie_suelo(u))
    br = [dict(lado="L", a1=-12, a2=-5, mano=dict(t="lado", c=0.45, pal=1)), dict(lado="R", a1=12, a2=5, mano=dict(t="lado", c=0.45, pal=-1))]
    pi = [dict(lado="L", a1=-4, a2=-1, pie=dict(vista="frente")), dict(lado="R", a1=4, a2=1, pie=dict(vista="frente"))]
    return _cuerpo(n, 420, 1000, u, Pv, br, pi, ASTRO_C, ex="neutra" if not espacio else dict(ojo=0.78, mira=(0, 0), ceja=(1, -2), boca="neutra", mejilla=1.6),
                   esc=1.16 if espacio else 1.04, finas=0.5 if espacio else 1.0, hinchada=espacio)


def astro(n, pose=0):
    """El astronauta flotando dentro de la estación (420×760), de frente. pose 0: brazos abiertos, relajado; 1: brazos
    arriba y piernas abiertas (para girar)."""
    u = 88
    Pv = (210, 760 - 30 - IP.pie_suelo(u)) if pose == 0 else (210, 760 - 22 - IP.pie_suelo(u) * 0.97)
    if pose == 0:
        br = [dict(lado="L", a1=-42, a2=-58, ah=-20, mano=dict(t="plana", dorso=True, pulgar=1, abre=10, pul_ang=40)),
              dict(lado="R", a1=42, a2=58, ah=20, mano=dict(t="plana", dorso=True, pulgar=1, abre=10, pul_ang=40))]
        pi = [dict(lado="L", a1=-7, a2=2, pie=dict(vista="frente")), dict(lado="R", a1=9, a2=-1, pie=dict(vista="frente"))]
        ex = "sonrisa"
    else:
        br = [dict(lado="L", a1=-140, a2=-160, ah=-170, mano=dict(t="plana", dorso=False, pulgar=1, abre=10, pul_ang=40)),
              dict(lado="R", a1=140, a2=160, ah=170, mano=dict(t="plana", dorso=False, pulgar=1, abre=10, pul_ang=40))]
        pi = [dict(lado="L", a1=-16, a2=-10, pie=dict(vista="frente")), dict(lado="R", a1=16, a2=10, pie=dict(vista="frente"))]
        ex = "rie"
    return _cuerpo(n, 420, 760, u, Pv, br, pi, ASTRO, ex=ex, esc=1.08, ang=-4 if pose == 0 else 3)


# =========================================================================== objetos
def botella(n="botella"):
    """Botella de agua de la estación (220×480): plástico transparente, agua azul, tapón con válvula para beber."""
    z = Lz(n, 220, 480, **LED)
    cuerpo = "M48 118 Q48 92 78 86 L142 86 Q172 92 172 118 L176 440 Q176 466 150 466 L70 466 Q44 466 44 440 Z"
    cl = z.clip(cuerpo)
    z(f'<path d="{cuerpo}" fill="{z.lin((44, 0), (176, 0), [(0, "#dff2ff", 0.55), (0.3, "#ffffff", 0.35), (0.75, "#a9cfe8", 0.45), (1, "#5d87a8", 0.7)])}"/>',
      f'<g clip-path="{cl}"><path d="M30 200 Q110 188 190 200 L190 480 L30 480 Z" fill="{z.lin((44, 0), (176, 0), [(0, "#7cc8f2", 0.85), (0.35, "#4aa6e0", 0.8), (0.8, "#1f6fae", 0.9), (1, "#0f3f6e", 0.95)])}"/>',
      '<path d="M30 200 Q110 188 190 200" stroke="#e8fbff" stroke-width="5" fill="none" opacity="0.8"/>',
      f'<ellipse cx="120" cy="420" rx="46" ry="22" fill="{z.rad((120, 420), 50, [(0, "#ffffff", 0.6), (1, "#ffffff", 0)])}"/>',
      '</g>')
    for y in (150, 260, 370):   # anillos del plástico
        z(f'<path d="M46 {y} Q110 {y + 10} 174 {y}" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.4"/>')
    z(f'<rect x="62" y="16" width="96" height="74" rx="14" fill="{z.lin((62, 0), (158, 0), [(0, "#8ab0d8"), (0.3, "#3f6fae"), (0.85, "#1c3a66"), (1, "#7ab0e0")])}"/>',
      '<path d="M66 32 L154 32 M66 46 L154 46 M66 60 L154 60 M66 74 L154 74" stroke="#14294a" stroke-width="3" opacity="0.6"/>',
      f'<rect x="96" y="0" width="28" height="22" rx="8" fill="{z.lin((96, 0), (124, 0), [(0, "#f2f4f6"), (0.6, "#b8bec6"), (1, "#6a7078")])}"/>',
      '<path d="M64 110 L64 440" stroke="#ffffff" stroke-width="10" opacity="0.55" stroke-linecap="round"/>',
      '<path d="M84 104 L84 200" stroke="#ffffff" stroke-width="4" opacity="0.5" stroke-linecap="round"/>',
      f'<path d="{cuerpo}" fill="none" stroke="#5d87a8" stroke-width="2" opacity="0.6"/>')
    z.guardar(textura=False)
    return _a(n)


def molecula_agua(n="molecula_agua"):
    """Molécula de agua (300×240): oxígeno rojo y dos hidrógenos blancos, esferas con luz y brillo."""
    z = Lz(n, 300, 240, **LED)
    for x, y in ((62, 74), (238, 74)):
        z(f'<path d="M150 130 L{x} {y}" stroke="#d8dde4" stroke-width="22" stroke-linecap="round"/>')
    for x, y in ((62, 74), (238, 74)):
        z(f'<circle cx="{x}" cy="{y}" r="50" fill="{z.rad((x - 16, y - 18), 64, [(0, "#ffffff"), (0.5, "#e6eaf0"), (0.85, "#9aa3b2"), (1, "#6a7384")])}"/>',
          f'<circle cx="{x}" cy="{y}" r="48" fill="none" stroke="{z.lin((x - 50, y - 50), (x + 50, y + 50), [(0, "#cfefff", 0), (0.7, "#cfefff", 0), (1, "#cfefff", 0.9)])}" stroke-width="5"/>',
          f'<ellipse cx="{x - 16}" cy="{y - 20}" rx="14" ry="9" fill="#ffffff" opacity="0.9"/>')
    z(f'<circle cx="150" cy="134" r="86" fill="{z.rad((122, 104), 112, [(0, "#ff8a7a"), (0.4, "#e8392e"), (0.82, "#9a1a16"), (1, "#5a0c0a")])}"/>',
      f'<circle cx="150" cy="134" r="83" fill="none" stroke="{z.lin((70, 60), (230, 210), [(0, "#ffd0c0", 0), (0.7, "#ffd0c0", 0), (1, "#ffc0b0", 0.8)])}" stroke-width="7"/>',
      '<ellipse cx="120" cy="100" rx="28" ry="16" fill="#ffffff" opacity="0.75" transform="rotate(-25 120 100)"/>',
      '<circle cx="148" cy="118" r="5" fill="#ffffff" opacity="0.6"/>')
    z.guardar()
    return _a(n)


def toalla(n="toalla"):
    """Toalla naranja doblada y algo arrugada, flotando (460×380): rizo de tela, pliegues y dos franjas blancas."""
    z = Lz(n, 460, 380, **LED)
    m = mat("#f08a3a", "#ffb878", "#a84a14")
    d = "M40 70 Q120 34 230 52 Q330 40 422 66 Q430 160 410 250 Q420 300 402 336 Q300 360 230 344 Q140 362 58 336 Q44 280 52 220 Q30 150 40 70 Z"
    IP.forma(z, d, m, (60, 40), (420, 360))
    cl = z.clip(d)
    r = random.Random(7)
    z(f'<g clip-path="{cl}">')
    for k in range(6):   # pliegues verticales suaves
        x = 90 + k * 58 + r.uniform(-10, 10)
        pliegue(z, f"M{F(x)} 60 Q{F(x + r.uniform(-30, 30))} 200 {F(x + r.uniform(-14, 14))} 350", m, 9, 0.45)
    for y in (268, 300):
        z(f'<path d="M30 {y} Q140 {y + 16} 230 {y + 4} Q330 {y - 8} 440 {y + 10} L440 {y + 18} Q330 {y} 230 {y + 14} Q140 {y + 26} 30 {y + 10} Z" fill="#fff4e6" opacity="0.92"/>')
    pts = "".join(f'<circle cx="{F(r.uniform(40, 430))}" cy="{F(r.uniform(40, 360))}" r="{F(r.uniform(1.2, 2.6))}" fill="{r.choice(["#ffd2a8", "#a84a14"])}" opacity="0.35"/>' for _ in range(420))
    z(pts, f'<rect width="460" height="380" fill="{z.lin((40, 40), (420, 360), [(0, "#ffffff", 0.18), (0.5, "#000000", 0), (1, "#3a1400", 0.25)])}"/></g>')
    # borde enrollado arriba con luz
    z('<path d="M40 70 Q120 34 230 52 Q330 40 422 66" fill="none" stroke="#ffd2a8" stroke-width="8" stroke-linecap="round" opacity="0.8"/>')
    z.guardar()
    return _a(n)


def panuelo(n="panuelo"):
    """Pañuelo de papel blanco, algo arrugado (320×300)."""
    z = Lz(n, 320, 300, **LED)
    m = mat("#eef3f8", "#ffffff", "#a9b6c6")
    d = "M34 62 Q90 40 160 50 Q230 34 292 46 Q280 110 290 160 Q272 214 276 262 Q200 270 150 284 Q96 268 46 278 Q52 220 38 170 Q50 116 34 62 Z"
    IP.forma(z, d, m, (40, 40), (290, 280))
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">')
    for a, b, c in (((60, 70), (150, 160), (110, 270)), ((240, 60), (170, 150), (250, 260)), ((40, 170), (150, 160), (290, 170))):
        pliegue(z, f"M{F(a[0])} {F(a[1])} Q{F(b[0])} {F(b[1])} {F(c[0])} {F(c[1])}", m, 7, 0.5)
    z('<path d="M40 228 Q150 216 284 222" stroke="#cfe2f2" stroke-width="5" fill="none" opacity="0.8" stroke-dasharray="3 6"/>',
      f'<rect width="320" height="300" fill="{z.lin((0, 0), (320, 300), [(0, "#ffffff", 0.3), (0.6, "#000", 0), (1, "#4a6a8a", 0.22)])}"/></g>')
    z.guardar()
    return _a(n)


# --------------------------------------------------------------------------- la Estación Espacial (genérica)
def _panel_solar(z, x, y, w, h):
    y0, y1 = (y, y + h) if h > 0 else (y + h, y)
    g = z.lin((x - w / 2, y0), (x + w / 2, y1), [(0, "#e8a446"), (0.45, "#b8742a"), (1, "#6a3c12")])
    z(f'<rect x="{F(x - w / 2)}" y="{F(y0)}" width="{F(w)}" height="{F(y1 - y0)}" fill="{g}" stroke="#3a2008" stroke-width="3"/>')
    for k in range(1, 12):
        yy = y0 + (y1 - y0) * k / 12
        z(f'<path d="M{F(x - w / 2)} {F(yy)} L{F(x + w / 2)} {F(yy)}" stroke="#4a2a0c" stroke-width="2" opacity="0.7"/>')
    z(f'<path d="M{F(x)} {F(y0)} L{F(x)} {F(y1)}" stroke="#d8d8d8" stroke-width="5"/>',
      f'<rect x="{F(x - w / 2)}" y="{F(y0)}" width="{F(w * 0.35)}" height="{F(y1 - y0)}" fill="#fff6d8" opacity="0.18"/>')


def _modulo(z, x0, y0, x1, y1, r, col="#e6e8ea"):
    a = math.atan2(y1 - y0, x1 - x0)
    nx, ny = -math.sin(a) * r, math.cos(a) * r
    pts = [(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)]
    g = z.lin((x0 - nx, y0 - ny), (x0 + nx, y0 + ny), [(0, "#ffffff"), (0.35, col), (0.8, "#8a9098"), (1, "#4a5058")])
    z(f'<path d="M{F(pts[0][0])} {F(pts[0][1])} L{F(pts[1][0])} {F(pts[1][1])} L{F(pts[2][0])} {F(pts[2][1])} L{F(pts[3][0])} {F(pts[3][1])} Z" fill="{g}"/>')
    L = math.hypot(x1 - x0, y1 - y0)
    for k in range(1, int(L // 40)):
        t = k * 40 / L
        cx, cy = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        z(f'<path d="M{F(cx + nx)} {F(cy + ny)} L{F(cx - nx)} {F(cy - ny)}" stroke="#7a8088" stroke-width="2" opacity="0.5"/>')
    for (cx, cy) in ((x0, y0), (x1, y1)):
        z(f'<ellipse cx="{F(cx)}" cy="{F(cy)}" rx="{F(r * 0.32)}" ry="{F(r)}" transform="rotate({F(math.degrees(a))} {F(cx)} {F(cy)})" fill="#c8ccd2" stroke="#6a7078" stroke-width="2"/>')


def estacion(n="estacion"):
    """Estación espacial genérica vista desde arriba (1000×520): viga, ocho alas de paneles ámbar, módulos blancos,
    radiadores y brazo robótico. Sin banderas ni logotipos (dibujo de 1600×820 escalado al lienzo antiguo)."""
    z = Lz(n, 1000, 520, **SOL)
    z('<g transform="scale(0.625 0.634)">')
    z('<rect x="70" y="392" width="1460" height="36" fill="#9aa0a8"/><rect x="70" y="392" width="1460" height="10" fill="#e6e8ea"/>')
    for x in range(80, 1530, 36):
        z(f'<path d="M{x} 394 L{x + 36} 426 M{x + 36} 394 L{x} 426" stroke="#5a6068" stroke-width="2.5"/>')
    for x in (170, 400, 1200, 1430):
        _panel_solar(z, x, 380, 150, -350)
        _panel_solar(z, x, 440, 150, 350)
        z(f'<rect x="{x - 26}" y="380" width="52" height="60" fill="#5a6068"/>')
    for x, s in ((640, -1), (960, 1)):
        z(f'<path d="M{x} 430 L{x + s * 60} 700 L{x + s * 140} 700 L{x + s * 80} 430 Z" fill="#f2f4f6" stroke="#9aa0a8" stroke-width="3"/>')
        for k in range(1, 6):
            yy = 430 + k * 45
            z(f'<path d="M{F(x + s * (k * 10))} {yy} L{F(x + s * (80 + k * 11))} {yy}" stroke="#b8bec6" stroke-width="2"/>')
    _modulo(z, 800, 120, 800, 380, 52)
    _modulo(z, 800, 440, 800, 760, 52)
    _modulo(z, 690, 230, 910, 230, 40)
    _modulo(z, 690, 610, 910, 610, 40)
    _modulo(z, 760, 700, 640, 800, 30)
    z('<circle cx="800" cy="410" r="62" fill="#d8dce2" stroke="#7a8088" stroke-width="3"/>',
      '<circle cx="800" cy="410" r="30" fill="#5a6a7a"/><circle cx="790" cy="400" r="10" fill="#cfe8ff" opacity="0.8"/>',
      '<path d="M860 300 L1000 220 L1060 280" stroke="#e8e8e8" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      '<path d="M860 300 L1000 220 L1060 280" stroke="#7a8088" stroke-width="3" fill="none"/>')
    # luz del sol de lado (borde izquierdo de cada cosa más claro) y luces de posición
    z('<circle cx="80" cy="410" r="7" fill="#ff5a4a"/><circle cx="1520" cy="410" r="7" fill="#5aff8a"/>', "</g>")
    z.guardar(textura=True)
    return _a(n)


# =========================================================================== la Tierra
def _tierra_disco(L, cx, cy, R, r, noche=0.35, sem=5):
    """Disco de la Tierra en un Lienzo: océano, continentes genéricos, nubes, terminador y atmósfera."""
    cl = L.clip(f"M{cx - R:.0f} {cy:.0f} A{R:.0f} {R:.0f} 0 1 0 {cx + R:.0f} {cy:.0f} A{R:.0f} {R:.0f} 0 1 0 {cx - R:.0f} {cy:.0f} Z")
    L.add(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{R * 1.045:.0f}" fill="{L.rgu(cx, cy, R * 1.045, R * 1.045, (0.9, "#6ab8ff", 0.0), (0.955, "#7ac8ff", 0.85), (1, "#7ac8ff", 0))}"/>',
          f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{R:.0f}" fill="{L.rgu(cx - R * 0.25, cy - R * 0.3, R * 1.2, R * 1.2, (0, "#4aa6e8", 1), (0.55, "#1a5aa8", 1), (1, "#06204a", 1))}"/>',
          f'<g clip-path="{cl}">')
    for _ in range(9):
        x = cx + r.uniform(-0.8, 0.8) * R
        y = cy + r.uniform(-0.85, 0.3) * R
        rr = r.uniform(0.12, 0.3) * R
        pts = [(x + rr * (1 + r.uniform(-0.35, 0.35)) * math.cos(2 * math.pi * k / 10), y + rr * 0.7 * (1 + r.uniform(-0.35, 0.35)) * math.sin(2 * math.pi * k / 10)) for k in range(10)]
        L.add(f'<path d="{suave(pts)}" fill="{L.rgu(x - rr * 0.3, y - rr * 0.3, rr * 1.3, rr * 1.0, (0, "#a8b868", 1), (0.5, "#5a8a3a", 1), (1, "#b08a52", 1))}"/>')
    for _ in range(40):
        x, y = cx + r.uniform(-1, 1) * R, cy + r.uniform(-1, 0.6) * R
        ln = r.uniform(0.08, 0.3) * R
        L.add(f'<path d="M{x:.0f} {y:.0f} q{ln * 0.5:.0f} {r.uniform(-8, 8):.0f} {ln:.0f} {r.uniform(-4, 4):.0f}" stroke="#ffffff" stroke-width="{r.uniform(5, 16):.0f}" '
              f'fill="none" opacity="{r.uniform(0.45, 0.85):.2f}" stroke-linecap="round"/>')
    # lado de noche a la derecha con luces de ciudades
    L.add(f'<rect x="{cx - R:.0f}" y="{cy - R:.0f}" width="{2 * R:.0f}" height="{2 * R:.0f}" fill="{L.lg((0, "#ffffff", 0.1), (0.5, "#000000", 0), (0.78, "#010614", noche + 0.25), (1, "#010614", 0.95), x2=1, y2=0)}"/>')
    for _ in range(60):
        x, y = cx + r.uniform(0.45, 0.95) * R, cy + r.uniform(-0.6, 0.6) * R
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(1, 3):.1f}" fill="#ffd27a" opacity="{r.uniform(0.3, 0.8):.2f}"/>')
    L.add("</g>")


def tierra_arco(n="tierra_arco"):
    """Arco de la Tierra vista desde la órbita (1080×900, transparente arriba): el borde curvo con la atmósfera azul."""
    L = IE.Lienzo(n, 1080, 900, 731)
    r = random.Random(731)
    R = 1500
    cx, cy = 540, 170 + R
    L.add(f'<circle cx="{cx}" cy="{cy}" r="{R + 70}" fill="{L.rgu(cx, cy, R + 70, R + 70, (0.94, "#5ab0ff", 0), (0.975, "#7ac8ff", 0.55), (1, "#7ac8ff", 0))}"/>')
    cl = L.clip(f"M{cx - R} {cy} A{R} {R} 0 1 0 {cx + R} {cy} A{R} {R} 0 1 0 {cx - R} {cy} Z")
    L.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{L.lg((0, "#5ab4f0"), (0.12, "#2a78c8"), (0.4, "#124a8e"), (1, "#05183a"))}"/>', f'<g clip-path="{cl}">')
    for x, y, rr in ((180, 420, 260), (760, 330, 200), (620, 760, 300)):
        pts = [(x + rr * (1 + r.uniform(-0.3, 0.3)) * math.cos(2 * math.pi * k / 14), y + rr * 0.32 * (1 + r.uniform(-0.3, 0.3)) * math.sin(2 * math.pi * k / 14)) for k in range(14)]
        L.add(f'<path d="{suave(pts)}" fill="{L.lg((0, "#a8b878"), (0.5, "#5a8a42"), (1, "#9a7a50"))}" opacity="0.8"/>')
    L.add('<g filter="url(#blur8)">')
    for _ in range(46):
        x, y = r.uniform(-50, 1080), r.uniform(200, 880)
        ln = r.uniform(80, 300)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{ln * 0.5:.0f} {r.uniform(-6, 6):.0f} {ln:.0f} {r.uniform(-3, 3):.0f}" stroke="#ffffff" stroke-width="{r.uniform(6, 22) * (0.5 + (y - 200) / 700):.0f}" '
              f'fill="none" opacity="{r.uniform(0.4, 0.85):.2f}" stroke-linecap="round"/>')
    L.add("</g>")
    L.add(L.rect(L.lg((0, "#bfe6ff", 0.55), (0.06, "#7ac8ff", 0.2), (0.3, "#000000", 0), (1, "#000814", 0.35)), y=170, h=730), "</g>")
    L.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#d8f2ff" stroke-width="5" opacity="0.8"/>',
          L.brillo(300, 190, 380, 60, "#ffffff", 0.35))
    L.guardar(ilus.OUT, n)
    return _a(n)


def _estrellas(L, r, n, y0=0, y1=None, rmax=2.4):
    y1 = y1 or L.h
    out = []
    for _ in range(n):
        x, y, rr = r.uniform(0, L.w), r.uniform(y0, y1), r.uniform(0.5, rmax)
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.1f}" fill="#ffffff" opacity="{r.uniform(0.25, 0.95):.2f}"/>')
    for _ in range(n // 18):
        x, y = r.uniform(0, L.w), r.uniform(y0, y1)
        out.append(f'<path d="M{x - 9:.0f} {y:.0f} L{x + 9:.0f} {y:.0f} M{x:.0f} {y - 9:.0f} L{x:.0f} {y + 9:.0f}" stroke="#ffffff" stroke-width="1.4" opacity="0.7"/>'
                   f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.6" fill="#ffffff"/>')
    L.add("".join(out))


def bg_amanecer_orbital(n="bg_amanecer_orbital"):
    """Amanecer en órbita (1080×1920): espacio con estrellas y nebulosa muy tenue arriba; la Tierra abajo con su arco de
    atmósfera, nubes y el Sol asomando por el borde (destello). Lo importante (estación) va entre y=500 y 1150."""
    L = IE.Lienzo(n, 1080, 1920, 811)
    r = random.Random(811)
    L.add(L.rect(L.lg((0, "#02030a"), (0.45, "#060c22"), (0.62, "#0c1a3e"), (1, "#0a1430"))))
    L.add(L.brillo(820, 380, 520, 300, "#3a2a6a", 0.35, rot=-20), L.brillo(220, 760, 420, 240, "#1a3a6a", 0.35, rot=15))
    _estrellas(L, r, 260, 0, 1300)
    R = 2300
    cx, cy = 540, 1330 + R
    L.add(f'<circle cx="{cx}" cy="{cy}" r="{R + 120}" fill="{L.rgu(cx, cy, R + 120, R + 120, (0.94, "#ff9a4a", 0), (0.975, "#ffb060", 0.35), (0.99, "#ffd090", 0.2), (1, "#ffd090", 0))}"/>',
          f'<circle cx="{cx}" cy="{cy}" r="{R + 46}" fill="{L.rgu(cx, cy, R + 46, R + 46, (0.97, "#4aa8ff", 0), (0.99, "#8ad4ff", 0.75), (1, "#8ad4ff", 0))}"/>')
    cl = L.clip(f"M{cx - R} {cy} A{R} {R} 0 1 0 {cx + R} {cy} A{R} {R} 0 1 0 {cx - R} {cy} Z")
    L.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#0a2a5a"/>', f'<g clip-path="{cl}">',
          L.rect(L.lg((0, "#3a7ac8"), (0.1, "#1a4a8a"), (0.5, "#0a2350"), (1, "#041030")), y=1320, h=600))
    L.add('<g filter="url(#blur8)">')
    for k in range(60):
        y = r.uniform(1340, 1920)
        x = r.uniform(-100, 1080)
        ln = r.uniform(120, 380) * (0.6 + (y - 1330) / 600)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{ln * 0.5:.0f} {r.uniform(-6, 6):.0f} {ln:.0f} 0" stroke="#e8f2ff" stroke-width="{r.uniform(5, 18) * (0.5 + (y - 1330) / 500):.0f}" '
              f'fill="none" opacity="{r.uniform(0.25, 0.6):.2f}" stroke-linecap="round"/>')
    L.add("</g>")
    for _ in range(140):   # ciudades en el lado de noche (derecha)
        x, y = r.uniform(560, 1080), r.uniform(1380, 1920)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(1, 3.2):.1f}" fill="#ffcf7a" opacity="{r.uniform(0.3, 0.85):.2f}"/>')
    L.add(L.rect(L.lg((0, "#ffb070", 0.35), (0.45, "#000000", 0), (1, "#000000", 0.45), x2=1, y2=0), y=1320, h=600), "</g>")
    L.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#bfe8ff" stroke-width="6" opacity="0.85"/>')
    # Sol asomando por el borde, a la izquierda
    sx, sy = 260, 1352
    L.add(L.luz(sx, sy, 900, 420, "#ffb060", 0.55), L.brillo(sx, sy, 160, 160, "#fff4d8", 1.0, nucleo=0.12),
          f'<path d="M{sx - 520} {sy} L{sx + 520} {sy}" stroke="#fff4d8" stroke-width="3" opacity="0.7"/>',
          f'<path d="M{sx} {sy - 220} L{sx} {sy + 160}" stroke="#fff4d8" stroke-width="2" opacity="0.5"/>')
    L.add(L.oscuridad(540, 1000, 900, 1300, "#02030a", 0.5, 0, 0.1))
    L.guardar(ilus.OUT, n)
    return _a(n)


def bg_cielo_dia(n="bg_cielo_dia"):
    """Cielo de día en la Tierra (1080×1920): azul con nubes por capas, colinas lejanas azuladas y prado cerca."""
    L = IE.Lienzo(n, 1080, 1920, 821)
    r = random.Random(821)
    L.add(L.rect(L.lg((0, "#3f8fd6"), (0.45, "#6fb6e8"), (0.75, "#b8dcf4"), (1, "#d6eefa"))))
    L.add(L.luz(260, 300, 700, 600, "#fff6d8", 0.5))
    for i, (y, s, op) in enumerate(((520, 1.1, 0.95), (820, 0.8, 0.85), (1100, 0.6, 0.75))):
        for _ in range(3 - i // 2):
            L.add(_nube(L, r.uniform(80, 1000), y + r.uniform(-120, 120), s * r.uniform(0.8, 1.2), r, op=op))
    cols = ["#9cc0d8", "#7aa6c0", "#5a8a6a", "#3e7a3e"]
    for i, c in enumerate(cols):
        y0 = 1300 + i * 110
        pts = linea_ruido(r, -60, y0, 1140, y0 + r.uniform(-30, 30), 9, 50 - i * 6, 0.4)
        L.add(f'<path d="{suave(pts, cerrado=False)} L1140 1990 L-60 1990 Z" fill="{L.lg((0, mezcla(c, "#ffffff", 0.15)), (1, mezcla(c, "#000000", 0.15)))}"/>')
        if i < 2:
            L.add(L.bruma(y0 + 60, 120, "#d6eefa", 0.5))
    hierba = []
    for _ in range(320):
        x, y = r.uniform(0, 1080), r.uniform(1650, 1920)
        hl = r.uniform(10, 30)
        hierba.append(f'<path d="M{x:.0f} {y:.0f} q{r.uniform(-4, 4):.0f} {-hl / 2:.0f} {r.uniform(-8, 8):.0f} {-hl:.0f}" stroke="{r.choice(["#2f6a2a", "#5a9a3a", "#8ac04a"])}" stroke-width="2.5" fill="none"/>')
    L.add("".join(hierba))
    L.guardar(ilus.OUT, n)
    return _a(n)


def bg_estudio(n="bg_estudio"):
    """Fondo de estudio oscuro azulado (1080×1920): pared con paneles, luz cenital en el centro, suelo brillante."""
    L = IE.Lienzo(n, 1080, 1920, 831)
    r = random.Random(831)
    L.add(L.rect(L.lg((0, "#0a1426"), (0.7, "#14284a"), (1, "#0a1222"))))
    for k in range(7):
        x = 40 + k * 160
        L.add(f'<rect x="{x}" y="200" width="140" height="1180" rx="10" fill="{L.lg((0, "#1c3458"), (1, "#0e1c34"))}" opacity="0.7"/>',
              f'<rect x="{x}" y="200" width="6" height="1180" fill="#6aa8e8" opacity="0.15"/>')
    L.add(f'<path d="M0 1400 L1080 1400 L1080 1920 L0 1920 Z" fill="{L.lg((0, "#1a2c48"), (1, "#060a14"))}"/>',
          '<path d="M0 1400 L1080 1400" stroke="#6aa8e8" stroke-width="3" opacity="0.4"/>')
    L.add(L.luz(540, 900, 520, 900, "#5ab0ff", 0.35), L.brillo(540, 1460, 420, 70, "#9fd4ff", 0.45))
    L.add(L.polvo(70, 0, 300, 1080, 1400, "#cfe8ff", 2, 0.4, sem=832))
    L.add(L.oscuridad(540, 1000, 800, 1200, "#02040a", 0.9, 0, 0.35))
    L.guardar(ilus.OUT, n)
    return _a(n)


# =========================================================================== el módulo por dentro
VP = (540, 880)
BACK = (372, 690, 708, 1070)   # pared del fondo (escotilla): x0, y0, x1, y1


def _f(s):
    return (1 - 1 / (1 + 3 * s)) / 0.75


def _pared(lado, s, v):
    """Punto de la pared lateral (lado -1 izq / 1 der) a profundidad s (0 delante, 1 fondo) y altura v (0 arriba, 1 abajo)."""
    f = _f(s)
    x = (BACK[0] * f) if lado < 0 else (1080 - (1080 - BACK[2]) * f)
    yt = BACK[1] * f
    yb = 1920 - (1920 - BACK[3]) * f
    return (x, yt + v * (yb - yt))


def _techo(s, h, abajo=False):
    """Punto del techo (o del suelo) a profundidad s y posición horizontal h (0 izq, 1 der)."""
    xl, xr = _pared(-1, s, 0)[0], _pared(1, s, 0)[0]
    y = _pared(-1, s, 1 if abajo else 0)[1]
    return (xl + h * (xr - xl), y)


def _q(*p):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in p) + " Z"


def bg_modulo(n="bg_modulo", variante="a"):
    """Interior de un módulo de la estación (1080×1920) en perspectiva: paredes de armarios blancos con asideros, bolsas de
    tela, cables y pantallas; paneles de luz en el techo; ojo de buey con la Tierra en la pared derecha; escotilla al fondo
    con otro módulo más lejos (azulado y desenfocado). Luz blanca fría desde arriba."""
    sem = 841 if variante == "a" else 857
    L = IE.Lienzo(n, 1080, 1920, sem)
    r = random.Random(sem)
    if variante != "a":   # b: el mismo módulo visto desde el otro lado (ojo de buey a la izquierda), luz algo más cálida
        L.add('<g transform="translate(1080 0) scale(-1 1)">')
    L.add(L.rect("#c9d0da"))
    prof = [0, 0.12, 0.27, 0.45, 0.68, 1.0]
    # --- paredes laterales: armarios
    for lado in (-1, 1):
        base = "#e6e9ee" if lado < 0 else "#cfd4dc"
        osc = "#a9b0bb" if lado < 0 else "#949ba8"
        for i in range(len(prof) - 1):
            s0, s1 = prof[i], prof[i + 1]
            for j, (v0, v1) in enumerate(((0.06, 0.34), (0.36, 0.64), (0.66, 0.94))):
                p = [_pared(lado, s0, v0), _pared(lado, s1, v0), _pared(lado, s1, v1), _pared(lado, s0, v1)]
                a, b = p[0], p[1]
                L.add(f'<path d="{_q(*p)}" fill="{L.lg((0, base), (1, osc), x1=a[0], y1=a[1], x2=b[0], y2=b[1], units=1)}" stroke="#8a929e" stroke-width="{3 - s0 * 2:.1f}"/>')
                # interior del armario: tapa, bolsa o pantalla
                c = [((p[0][0] * (1 - t) + p[1][0] * t), 0) for t in (0.5,)]
                tipo = r.choice(["tapa", "bolsa", "tapa", "bolsa", "pantalla"]) if not (lado > 0 and i in (0, 1) and j == 1) else "ventana"
                if tipo == "ventana":
                    continue
                ins = [_pared(lado, s0 + (s1 - s0) * 0.12, v0 + 0.03), _pared(lado, s0 + (s1 - s0) * 0.88, v0 + 0.03),
                       _pared(lado, s0 + (s1 - s0) * 0.88, v1 - 0.03), _pared(lado, s0 + (s1 - s0) * 0.12, v1 - 0.03)]
                if tipo == "tapa":
                    L.add(f'<path d="{_q(*ins)}" fill="none" stroke="#9aa2ae" stroke-width="{2.2 - s0 * 1.5:.1f}"/>')
                    m = _pared(lado, s0 + (s1 - s0) * 0.5, (v0 + v1) / 2)
                    L.add(f'<circle cx="{m[0]:.0f}" cy="{m[1]:.0f}" r="{9 * (1 - s0 * 0.7):.1f}" fill="#7a828e"/>')
                elif tipo == "bolsa":
                    col = r.choice(["#e8dcc0", "#d8ccb0", "#c8d6e0", "#e0d0b8"])
                    L.add(f'<path d="{_q(*ins)}" fill="{col}" stroke="#a89a7a" stroke-width="2" stroke-linejoin="round"/>')
                    m0, m1 = _pared(lado, s0 + (s1 - s0) * 0.12, (v0 + v1) / 2), _pared(lado, s0 + (s1 - s0) * 0.88, (v0 + v1) / 2)
                    L.add(f'<path d="M{m0[0]:.0f} {m0[1]:.0f} L{m1[0]:.0f} {m1[1]:.0f}" stroke="#6a7a96" stroke-width="{7 * (1 - s0 * 0.7):.1f}"/>')
                else:
                    L.add(f'<path d="{_q(*ins)}" fill="#12161e" stroke="#3a3f48" stroke-width="3"/>')
                    sc = [_pared(lado, s0 + (s1 - s0) * 0.2, v0 + 0.06), _pared(lado, s0 + (s1 - s0) * 0.8, v0 + 0.06),
                          _pared(lado, s0 + (s1 - s0) * 0.8, v1 - 0.08), _pared(lado, s0 + (s1 - s0) * 0.2, v1 - 0.08)]
                    L.add(f'<path d="{_q(*sc)}" fill="{L.lg((0, "#2a6ab8"), (1, "#0e2a5a"))}" opacity="0.9"/>')
            # asidero horizontal a media altura (azul) en cada tramo
            h0, h1 = _pared(lado, s0 + 0.01, 0.355), _pared(lado, s1 - 0.01, 0.355)
            L.add(f'<path d="M{h0[0]:.0f} {h0[1]:.0f} L{h1[0]:.0f} {h1[1]:.0f}" stroke="#5a7ab0" stroke-width="{12 * (1 - s0 * 0.75):.1f}" stroke-linecap="round"/>'
                  f'<path d="M{h0[0]:.0f} {h0[1] - 3:.0f} L{h1[0]:.0f} {h1[1] - 3:.0f}" stroke="#bcd0f0" stroke-width="{3 * (1 - s0 * 0.75):.1f}" stroke-linecap="round"/>')
    # --- techo y suelo
    for abajo in (False, True):
        for i in range(len(prof) - 1):
            s0, s1 = prof[i], prof[i + 1]
            p = [_techo(s0, 0, abajo), _techo(s0, 1, abajo), _techo(s1, 1, abajo), _techo(s1, 0, abajo)]
            col = ("#dfe3ea", "#b9c0cb") if not abajo else ("#aab2be", "#8a929f")
            L.add(f'<path d="{_q(*p)}" fill="{L.lg((0, col[0]), (1, col[1]), x1=p[0][0], y1=p[0][1], x2=p[3][0], y2=p[3][1], units=1)}" stroke="#7a828e" stroke-width="2"/>')
            if not abajo:   # panel de luz
                lp = [_techo(s0 + (s1 - s0) * 0.15, 0.3), _techo(s0 + (s1 - s0) * 0.15, 0.7), _techo(s0 + (s1 - s0) * 0.85, 0.7), _techo(s0 + (s1 - s0) * 0.85, 0.3)]
                L.add(f'<path d="{_q(*lp)}" fill="#ffffff"/>', f'<path d="{_q(*lp)}" fill="none" stroke="#eaf6ff" stroke-width="10" opacity="0.6"/>')
            else:   # rejilla y cajas en el suelo
                lp = [_techo(s0 + (s1 - s0) * 0.2, 0.18, True), _techo(s0 + (s1 - s0) * 0.2, 0.42, True), _techo(s0 + (s1 - s0) * 0.8, 0.42, True), _techo(s0 + (s1 - s0) * 0.8, 0.18, True)]
                L.add(f'<path d="{_q(*lp)}" fill="#7a828e" opacity="0.6"/>')
    # --- cables que cuelgan en las esquinas
    for lado, col in ((-1, "#c0392b"), (-1, "#2a5ab8"), (1, "#e0a030"), (1, "#2a8a5a")):
        pts = [_pared(lado, s, 0.02 + 0.015 * (col == "#2a5ab8" or col == "#2a8a5a")) for s in (0.0, 0.3, 0.7)]
        sag = 40
        L.add(f'<path d="M{pts[0][0]:.0f} {pts[0][1]:.0f} Q{(pts[0][0] + pts[1][0]) / 2:.0f} {(pts[0][1] + pts[1][1]) / 2 + sag:.0f} {pts[1][0]:.0f} {pts[1][1]:.0f} '
              f'Q{(pts[1][0] + pts[2][0]) / 2:.0f} {(pts[1][1] + pts[2][1]) / 2 + sag * 0.5:.0f} {pts[2][0]:.0f} {pts[2][1]:.0f}" stroke="{col}" stroke-width="6" fill="none"/>')
    # --- ojo de buey con la Tierra (pared derecha, cerca)
    wc = _pared(1, 0.12, 0.5)
    rx, ry = 120, 165
    L.add(f'<ellipse cx="{wc[0]:.0f}" cy="{wc[1]:.0f}" rx="{rx + 26}" ry="{ry + 30}" fill="{L.lg((0, "#e8ecf2"), (1, "#7a828e"), x2=1, y2=1)}"/>',
          f'<ellipse cx="{wc[0]:.0f}" cy="{wc[1]:.0f}" rx="{rx}" ry="{ry}" fill="#02040e"/>')
    cl = L.clip(f"M{wc[0] - rx:.0f} {wc[1]:.0f} A{rx} {ry} 0 1 0 {wc[0] + rx:.0f} {wc[1]:.0f} A{rx} {ry} 0 1 0 {wc[0] - rx:.0f} {wc[1]:.0f} Z")
    L.add(f'<g clip-path="{cl}">')
    _estrellas(L, r, 14, wc[1] - ry, wc[1])
    _tierra_disco(L, wc[0] + 40, wc[1] + 330, 300, r, 0.2)
    L.add(f'<rect x="{wc[0] - rx:.0f}" y="{wc[1] - ry:.0f}" width="{2 * rx}" height="{2 * ry}" fill="{L.lg((0, "#ffffff", 0.22), (0.4, "#ffffff", 0), x2=1, y2=1)}"/></g>',
          f'<ellipse cx="{wc[0]:.0f}" cy="{wc[1]:.0f}" rx="{rx}" ry="{ry}" fill="none" stroke="#3a404a" stroke-width="8"/>')
    for k in range(8):
        a = k * math.pi / 4
        L.add(f'<circle cx="{wc[0] + (rx + 14) * math.cos(a):.0f}" cy="{wc[1] + (ry + 16) * math.sin(a):.0f}" r="5" fill="#6a727e"/>')
    # --- fondo: escotilla y el módulo siguiente (lejos, azulado y desenfocado)
    x0, y0, x1, y1 = BACK
    L.add(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#aeb8c6"/>')
    hc = ((x0 + x1) / 2, (y0 + y1) / 2)
    L.add(f'<g filter="url(#blur8)"><ellipse cx="{hc[0]:.0f}" cy="{hc[1]:.0f}" rx="130" ry="150" fill="#d8e2ee"/>'
          f'<ellipse cx="{hc[0]:.0f}" cy="{hc[1]:.0f}" rx="96" ry="112" fill="{L.lg((0, "#f4f8ff"), (1, "#b8c8dc"))}"/>'
          f'<rect x="{hc[0] - 50:.0f}" y="{hc[1] - 60:.0f}" width="100" height="22" fill="#ffffff"/>'
          f'<rect x="{hc[0] - 70:.0f}" y="{hc[1] + 10:.0f}" width="34" height="60" fill="#c8b890"/><rect x="{hc[0] + 30:.0f}" y="{hc[1] - 10:.0f}" width="30" height="70" fill="#8aa0c0"/></g>')
    L.add(f'<ellipse cx="{hc[0]:.0f}" cy="{hc[1]:.0f}" rx="148" ry="170" fill="none" stroke="#8a94a2" stroke-width="22"/>',
          f'<ellipse cx="{hc[0]:.0f}" cy="{hc[1]:.0f}" rx="148" ry="170" fill="none" stroke="#e8eef6" stroke-width="5" transform="translate(-4 -6)"/>')
    # --- luz y aire: bruma clara al fondo, luz desde arriba, viñeta suave
    L.add(L.brillo(VP[0], VP[1], 520, 640, "#eef6ff", 0.55))
    L.add(L.luz(540, 300, 900, 700, "#ffffff", 0.35))
    L.add(L.oscuridad(540, 900, 820, 1250, "#1a2433", 0.55, 0, 0.12))
    L.add(L.polvo(40, 100, 500, 980, 1500, "#ffffff", 2.2, 0.5, sem=842))
    if variante != "a":
        L.add("</g>", L.luz(300, 500, 900, 900, "#ffe2b0", 0.3))
    L.guardar(ilus.OUT, n)
    return _a(n)


# =========================================================================== generar
def generar(dirsvg):
    os.makedirs(dirsvg, exist_ok=True)
    ilus.OUT = dirsvg
    Lz.guardar = _guardar
    try:
        cara_astro()
        cara_astro("cara_hinchada", hinchada=True)
        bola_agua(); lagrima(); estacion(); molecula_agua(); toalla(); panuelo(); botella()
        cuerpo_flujo(); cuerpo_flujo("cuerpo_espacio", espacio=True)
        astro("astro_c0", 0); astro("astro_c1", 1)
        bg_modulo(); bg_modulo("bg_modulo_b", "b"); tierra_arco(); bg_amanecer_orbital(); bg_cielo_dia(); bg_estudio()
    finally:
        Lz.guardar = _guardar_lz
    return NOMBRES


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
