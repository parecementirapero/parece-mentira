"""Ilustraciones del lote 2026-12-09-banco-f (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
tres piezas del banco-a (`corazon`, `huracan`, `bg_mar_arriba`, cargadas por ruta de `ilus_1209a`) y añade solo las piezas
nuevas: 01 el eclipse perfecto · 02 el corazón del colibrí · 03 el triángulo de las Bermudas.
Uso: python3 ilus_1209f.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
import ilus_personajes as IP  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, mix, figura, pie_suelo  # noqa: E402


def _carga(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


T03 = _carga("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
A09 = _carga("ilus_1209a", os.path.join(RAIZ, "lotes", "2026-12-09-banco-a", "generadores", "ilus_1209a.py"))
T25 = T03.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
NOCHE = dict(luz=(-0.4, -0.9), rim="#9fc4ff")
ECLIPSE = dict(luz=(0.2, -1.0), rim="#e8f0ff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


# =========================================================================== 01 · el eclipse perfecto
R_DISCO = 330   # radio común del Sol, la Luna oscura y la corona (lienzos de 900×900): mismo `ancho` → mismo tamaño aparente


def sol_disco(n="sol_disco"):
    """El Sol de cerca: halo, disco con oscurecimiento del borde, granulación, tres manchas y dos protuberancias (900×900)."""
    z = Lz(n, 900, 900, **SOL)
    c, R = (450, 450), R_DISCO
    z(f'<circle cx="450" cy="450" r="445" fill="{z.rad(c, 445, [(0.66, "#ffb040", 0.75), (0.78, "#ff8a20", 0.3), (1, "#ff7a10", 0)])}"/>')
    # protuberancias (detrás del borde)
    for a, s in ((-35, 1.0), (150, 0.8), (205, 0.6)):
        x, y = 450 + (R - 6) * math.cos(math.radians(a)), 450 + (R - 6) * math.sin(math.radians(a))
        z(f'<g transform="translate({F(x)} {F(y)}) rotate({a + 90}) scale({s})"><path d="M-40 0 Q-50 -70 0 -80 Q50 -70 40 0" stroke="#ff6a2a" stroke-width="16" fill="none" opacity="0.85"/>'
          f'<path d="M-40 0 Q-50 -70 0 -80 Q50 -70 40 0" stroke="#ffd0a0" stroke-width="5" fill="none" opacity="0.7"/></g>')
    z(f'<circle cx="450" cy="450" r="{R}" fill="{z.rad((430, 420), R * 1.02, [(0, "#fffbe0"), (0.45, "#ffd65a"), (0.8, "#ff9a24"), (1, "#e85a10")])}"/>')
    cl = z.clip(f"M{450 - R} 450 A{R} {R} 0 1 0 {450 + R} 450 A{R} {R} 0 1 0 {450 - R} 450 Z")
    r = random.Random(41)
    z(f'<g clip-path="{cl}">')
    for _ in range(380):   # granulación
        a, d = r.uniform(0, 6.283), R * math.sqrt(r.random())
        x, y = 450 + d * math.cos(a), 450 + d * math.sin(a)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(6, 15))}" fill="{r.choice(("#fff4c0", "#ffb848", "#ffe08a"))}" opacity="{r.uniform(0.15, 0.35):.2f}"/>')
    for x, y, s in ((360, 520, 1.0), (395, 535, 0.6), (560, 360, 0.8)):   # manchas solares
        z(f'<ellipse cx="{x}" cy="{y}" rx="{F(26 * s)}" ry="{F(20 * s)}" fill="#c8601a" opacity="0.7"/><ellipse cx="{x}" cy="{y}" rx="{F(13 * s)}" ry="{F(10 * s)}" fill="#5a2208" opacity="0.85"/>')
    z(f'<circle cx="450" cy="450" r="{R}" fill="{z.rad(c, R, [(0, "#000", 0), (0.7, "#000", 0), (1, "#7a1a00", 0.4)])}"/></g>',
      f'<path d="M{450 - R * 0.62} {450 - R * 0.5} Q450 {450 - R * 0.98} {450 + R * 0.5} {450 - R * 0.72}" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.35" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def luna_negra(n="luna_negra", tierra=0.0):
    """La Luna por su cara oscura, tal como se ve delante del Sol (900×900, radio R_DISCO). `tierra`: luz cenicienta tenue."""
    z = Lz(n, 900, 900, **ECLIPSE)
    R = R_DISCO
    z(f'<circle cx="450" cy="450" r="{R}" fill="{z.rad((430, 430), R, [(0, mix("#0a0c12", "#5a6070", tierra)), (1, "#020204")])}"/>')
    cl = z.clip(f"M{450 - R} 450 A{R} {R} 0 1 0 {450 + R} 450 A{R} {R} 0 1 0 {450 - R} 450 Z")
    r = random.Random(7)
    z(f'<g clip-path="{cl}">')
    for _ in range(26):   # cráteres apenas visibles
        a, d = r.uniform(0, 6.283), R * math.sqrt(r.random())
        x, y, rr = 450 + d * math.cos(a), 450 + d * math.sin(a), r.uniform(10, 46)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="#000" opacity="{0.18 + 0.2 * tierra:.2f}"/>'
          f'<path d="M{F(x - rr * 0.8)} {F(y + rr * 0.5)} A{F(rr)} {F(rr)} 0 0 0 {F(x + rr * 0.8)} {F(y + rr * 0.5)}" stroke="#8a90a0" stroke-width="2" fill="none" opacity="{0.08 + 0.25 * tierra:.2f}"/>')
    z('</g>', f'<circle cx="450" cy="450" r="{R - 1}" fill="none" stroke="#3a4050" stroke-width="3" opacity="0.6"/>')
    z.guardar(textura=False)   # el grano gris aclararía el negro
    return _a(n)


def corona(n="corona"):
    """La corona del Sol en un eclipse total: anillo blanco nacarado con chorros, hueco en el centro (900×900)."""
    z = Lz(n, 900, 900, **SOL)
    R = R_DISCO
    z(f'<circle cx="450" cy="450" r="440" fill="{z.rad((450, 450), 440, [(0, "#ffffff", 0), (0.72, "#ffffff", 0), (0.75, "#ffffff", 0.95), (0.82, "#e8f0ff", 0.55), (0.92, "#c8d8ff", 0.18), (1, "#c8d8ff", 0)])}"/>')
    r = random.Random(13)
    z('<g filter="url(#blur8)">')
    for k in range(26):
        a = k * 360 / 26 + r.uniform(-6, 6)
        L = r.uniform(60, 120) * (1.6 if k % 6 == 0 else 1.0)
        a1, a2 = math.radians(a - 3), math.radians(a + 3)
        p0 = (450 + R * math.cos(a1), 450 + R * math.sin(a1))
        p1 = (450 + (R + L) * math.cos(math.radians(a)), 450 + (R + L) * math.sin(math.radians(a)))
        p2 = (450 + R * math.cos(a2), 450 + R * math.sin(a2))
        z(f'<path d="M{F(p0[0])} {F(p0[1])} L{F(p1[0])} {F(p1[1])} L{F(p2[0])} {F(p2[1])} Z" fill="#f4f8ff" opacity="{r.uniform(0.35, 0.7):.2f}"/>')
    z('</g>', f'<circle cx="450" cy="450" r="{R + 4}" fill="none" stroke="#ffffff" stroke-width="10" opacity="0.95"/>',
      f'<circle cx="450" cy="450" r="{R + 14}" fill="none" stroke="#ff7aa0" stroke-width="5" opacity="0.5"/>')
    z.guardar(textura=False)
    return _a(n)


def planeta(n, c1, c2, c3, sem, bandas=False, R=220):
    """Planeta rocoso pequeño (500×500): Mercurio gris y lleno de cráteres, Venus de nubes crema."""
    z = Lz(n, 500, 500, **SOL)
    z(f'<circle cx="250" cy="250" r="{R + 20}" fill="{z.rad((250, 250), R + 20, [(0.85, c2, 0.35), (1, c2, 0)])}"/>',
      f'<circle cx="250" cy="250" r="{R}" fill="{z.rad((200, 190), R * 1.2, [(0, c1), (0.55, c2), (1, c3)])}"/>')
    cl = z.clip(f"M{250 - R} 250 A{R} {R} 0 1 0 {250 + R} 250 A{R} {R} 0 1 0 {250 - R} 250 Z")
    r = random.Random(sem)
    z(f'<g clip-path="{cl}">')
    if bandas:
        for k in range(9):
            y = 60 + k * 45 + r.uniform(-10, 10)
            z(f'<path d="M0 {F(y)} Q125 {F(y - 22)} 250 {F(y)} T500 {F(y)}" stroke="{r.choice((c1, "#fff6dc", c3))}" stroke-width="{F(r.uniform(10, 26))}" fill="none" opacity="0.45"/>')
    else:
        for _ in range(40):
            x, y, rr = r.uniform(40, 460), r.uniform(40, 460), r.uniform(5, 26)
            z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="{c3}" opacity="0.35"/><path d="M{F(x - rr)} {F(y)} A{F(rr)} {F(rr)} 0 0 1 {F(x + rr)} {F(y)}" stroke="{c1}" stroke-width="2.5" fill="none" opacity="0.6"/>')
    z(f'<circle cx="250" cy="250" r="{R}" fill="{z.rad((180, 170), R * 1.5, [(0, "#fff", 0.2), (0.45, "#000", 0), (1, "#000", 0.75)])}"/></g>',
      f'<path d="M{250 - R * 0.7} {250 - R * 0.45} Q{250 - R * 0.3} {250 - R * 0.95} {250 + R * 0.3} {250 - R * 0.9}" stroke="#fff" stroke-width="8" fill="none" opacity="0.4" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def lunita(n, w, h, sem):
    """Luna pequeña e irregular (Fobos, Deimos): roca gris con forma de patata."""
    z = Lz(n, w, h, **SOL)
    r = random.Random(sem)
    pts = []
    for k in range(14):
        a = k * 2 * math.pi / 14
        pts.append((w / 2 + (w * 0.44) * math.cos(a) * r.uniform(0.85, 1.05), h / 2 + (h * 0.42) * math.sin(a) * r.uniform(0.82, 1.06)))
    m0 = ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2)
    d = f"M{F(m0[0])} {F(m0[1])} " + " ".join(f"Q{F(pts[k % 14][0])} {F(pts[k % 14][1])} {F((pts[k % 14][0] + pts[(k + 1) % 14][0]) / 2)} {F((pts[k % 14][1] + pts[(k + 1) % 14][1]) / 2)}" for k in range(1, 15)) + " Z"
    z(f'<path d="{d}" fill="{z.rad((w * 0.35, h * 0.3), w * 0.7, [(0, "#c8b8a8"), (0.5, "#8a7a6c"), (1, "#3a3028")])}"/>')
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">')
    for _ in range(9):
        x, y, rr = r.uniform(0.15, 0.85) * w, r.uniform(0.2, 0.8) * h, r.uniform(0.04, 0.12) * w
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="#3a3028" opacity="0.45"/><path d="M{F(x - rr)} {F(y)} A{F(rr)} {F(rr)} 0 0 1 {F(x + rr)} {F(y)}" stroke="#e0d4c4" stroke-width="2" fill="none" opacity="0.6"/>')
    z('</g>')
    z.guardar(textura=True)
    return _a(n)


def bg_paisaje(L, sem=1301, eclipse=False):
    """Campo abierto con colinas y árboles (suelo a y≈1400). eclipse=True: el mismo campo en la totalidad (cielo azul noche,
    estrellas y un resplandor de atardecer en todo el horizonte)."""
    w, h = L.w, L.h
    ys = 1400
    if eclipse:
        L.add(L.rect(L.lg((0, "#04081a"), (0.45, "#0c1638"), (0.62, "#3a3050"), (0.7, "#c86a40"), (0.74, "#f0a060")), h=ys + 20))
        L.add(L.polvo(120, 0, 0, w, 900, "#ffffff", 2.4, 0.8, sem))
    else:
        L.add(L.rect(L.lg((0, "#2a78c8"), (0.5, "#7ab8e8"), (0.74, "#d8eef8")), h=ys + 20))
        for x, y in ((160, 520), (820, 380), (620, 760)):
            L.add(f'<ellipse cx="{x}" cy="{y}" rx="130" ry="36" fill="#ffffff" opacity="0.8"/><ellipse cx="{x + 40}" cy="{y - 24}" rx="80" ry="34" fill="#ffffff" opacity="0.85"/>')
    lejos, medio, cerca = (("#2a2a48", "#1c1e34", "#0e1020") if eclipse else ("#8aa8c0", "#5a8a5a", "#3a6a34"))
    L.add(f'<path d="M-20 1220 Q160 1120 340 1170 Q520 1090 720 1160 Q900 1110 1100 1170 L1100 {ys} L-20 {ys} Z" fill="{lejos}" opacity="0.85"/>')
    L.add(L.bruma(1220, 160, "#f0a060" if eclipse else "#e8f4ff", 0.35))
    L.add(f'<path d="M-20 1300 Q260 1240 520 1290 Q800 1240 1100 1290 L1100 {ys} L-20 {ys} Z" fill="{medio}"/>')
    r = random.Random(sem)
    for x in (90, 250, 870, 990):   # árboles
        s = r.uniform(0.8, 1.2)
        L.add(f'<rect x="{x - 8 * s:.0f}" y="{1290 - 90 * s:.0f}" width="{16 * s:.0f}" height="{100 * s:.0f}" fill="{"#0a0a14" if eclipse else "#4a3420"}"/>',
              f'<ellipse cx="{x}" cy="{1290 - 130 * s:.0f}" rx="{70 * s:.0f}" ry="{80 * s:.0f}" fill="{"#0c0e1a" if eclipse else "#3a6a2e"}"/>',
              "" if eclipse else f'<ellipse cx="{x - 20 * s:.0f}" cy="{1290 - 160 * s:.0f}" rx="{36 * s:.0f}" ry="{30 * s:.0f}" fill="#5a8a3a" opacity="0.8"/>')
    L.add(L.rect(L.lg((0, cerca), (1, "#05060c" if eclipse else "#22401e")), y=ys, h=h - ys))
    for _ in range(80):
        x, y = r.uniform(-20, w), r.uniform(ys + 10, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} l6 -22 l6 22" stroke="{"#1a1c2a" if eclipse else "#5a8a3a"}" stroke-width="3" fill="none" opacity="0.7"/>')
    if eclipse:
        L.add(L.oscuridad(540, 700, 900, 1300, "#020410", 0.6, 0.0, 0.2))
    return {}


OBSERVADOR = _pj(nombre="obse", peinado="corto", pelo="#1e1410", top=mat("#c8602a", "#e88a50", "#7a3410"), prenda="chaqueta",
                 pant=mat("#2e3440", "#525b6b", "#191d25"), calzado="zapato", bota=mat("#4a3020"), edad=30, piel=IP.PIEL2)


def p_mira_eclipse(n="mira_eclipse", pj=OBSERVADOR, u=112, ang=34, gafas=True):
    """Persona de perfil mirando al cielo (hacia la derecha) con gafas oscuras de eclipse (620×980, pies a 25 px del borde)."""
    w, h = 620, 980
    z = IP._cuadro(n, w, h, NOCHE)
    suelo = h - 25
    Pv = (300, suelo - pie_suelo(u) + 0.07 * u)
    sombra_suelo(z, 300, suelo - 6, 1.5 * u)
    figura(z, Pv, u, pj, "perfil", tronco=184, cab=dict(ex="sorpresa", ang=ang, gafas="sol" if gafas else None),
           brazos=[dict(lado="near", a1=-8, a2=25, ah=40, mano=dict(t="lado", c=0.6, pal=1)),
                   dict(lado="far", a1=-12, a2=20, mano=dict(t="lado", c=0.6, pal=1))],
           piernas=[dict(lado="near", a1=6, a2=2, pie=dict(ang=0)), dict(lado="far", a1=-6, a2=-2, pie=dict(ang=0))])
    z.guardar()
    return _a(n)


# =========================================================================== 02 · el corazón del colibrí
def _colibri(z, ala, ox=0, oy=0):
    """Colibrí de perfil (mira a la izquierda), suspendido en el aire. `ala`: 'arriba' | 'abajo' (700×520)."""
    verde = mat("#2a9a5a", "#7af0a0", "#0e4a2a")
    def T(x, y): return f"{F(x + ox)} {F(y + oy)}"
    # cola en abanico
    z(f'<path d="M{T(470, 300)} L{T(640, 400)} Q{T(650, 430)} {T(620, 440)} L{T(560, 420)} L{T(600, 460)} Q{T(590, 480)} {T(560, 470)} L{T(455, 330)} Z" '
      f'fill="{z.lin((470, 300), (640, 460), [(0, "#1e6a40"), (1, "#0a2a18")])}"/>',
      f'<path d="M{T(600, 410)} L{T(640, 420)} M{T(575, 445)} L{T(600, 462)}" stroke="#ffffff" stroke-width="6" opacity="0.6" stroke-linecap="round"/>')
    if ala == "abajo":   # el ala de atrás (abajo) va detrás del cuerpo
        z(f'<g filter="url(#blur8)" opacity="0.55"><path d="M{T(360, 250)} Q{T(470, 380)} {T(430, 500)} Q{T(380, 470)} {T(330, 280)} Z" fill="#c8e8f0"/></g>')
    # cuerpo
    cuerpo = f"M{T(250, 210)} Q{T(300, 170)} {T(380, 190)} Q{T(480, 220)} {T(500, 310)} Q{T(470, 350)} {T(400, 340)} Q{T(300, 320)} {T(260, 270)} Q{T(235, 245)} {T(250, 210)} Z"
    z(f'<path d="{cuerpo}" fill="{z.lin((300, 180), (340, 340), [(0, verde["l"]), (0.35, verde["b"]), (0.7, "#d8e8d0"), (1, "#f4f8f0")])}"/>')
    cl = z.clip(cuerpo)
    r = random.Random(3)
    z(f'<g clip-path="{cl}">')
    for _ in range(40):   # plumas
        x, y = r.uniform(270, 490), r.uniform(190, 290)
        z(f'<path d="M{T(x, y)} q8 6 16 0" stroke="{r.choice(("#b8ffd0", "#0e4a2a"))}" stroke-width="2.5" fill="none" opacity="0.5"/>')
    # garganta de rubí (gorguera)
    z(f'<path d="M{T(240, 230)} Q{T(270, 300)} {T(330, 300)} Q{T(300, 250)} {T(300, 215)} Z" fill="{z.lin((250, 220), (320, 300), [(0, "#ff4a6a"), (0.5, "#d0103a"), (1, "#6a0818")])}"/>',
      f'<path d="M{T(258, 245)} Q{T(280, 280)} {T(310, 285)}" stroke="#ffb0c0" stroke-width="5" fill="none" opacity="0.8"/>',
      '</g>')
    # cabeza
    z(f'<circle cx="{F(250 + ox)}" cy="{F(200 + oy)}" r="52" fill="{z.rad((235, 180), 60, [(0, verde["l"]), (0.6, verde["b"]), (1, verde["s"])])}"/>',
      f'<path d="M{T(204, 196)} L{T(30, 168)} L{T(32, 176)} L{T(205, 212)} Z" fill="{z.lin((30, 170), (205, 200), [(0, "#1a1a1a"), (1, "#3a3a3a")])}"/>',   # pico largo
      f'<path d="M{T(200, 198)} L{T(60, 173)}" stroke="#8a8a8a" stroke-width="2" opacity="0.6"/>',
      f'<circle cx="{F(232 + ox)}" cy="{F(192 + oy)}" r="11" fill="#0a0a0a"/><circle cx="{F(228 + ox)}" cy="{F(188 + oy)}" r="3.6" fill="#ffffff"/>',
      f'<path d="M{T(244, 202)} Q{T(260, 208)} {T(276, 200)}" stroke="#ffffff" stroke-width="4" opacity="0.8" fill="none" stroke-linecap="round"/>',
      f'<path d="M{T(212, 172)} Q{T(240, 150)} {T(275, 160)}" stroke="#ffffff" stroke-width="5" opacity="0.4" fill="none" stroke-linecap="round"/>')
    # patitas recogidas
    z(f'<path d="M{T(390, 335)} l-6 20 l-10 4 M{T(410, 336)} l-4 18 l-10 4" stroke="#2a2a2a" stroke-width="4" fill="none" stroke-linecap="round"/>')
    # ala de delante, borrosa por la velocidad
    if ala == "arriba":
        z(f'<g opacity="0.85"><path d="M{T(370, 220)} Q{T(470, 80)} {T(640, 20)} Q{T(560, 140)} {T(410, 250)} Z" fill="{z.lin((370, 220), (640, 20), [(0, "#4a8a6a"), (0.5, "#a8d8c8"), (1, "#e8f8ff", 0.4)])}"/></g>',
          f'<g filter="url(#blur8)" opacity="0.45"><path d="M{T(370, 220)} Q{T(440, 60)} {T(560, 0)} Q{T(620, 60)} {T(640, 40)} Q{T(540, 160)} {T(410, 250)} Z" fill="#d8f4ff"/></g>')
    else:
        z(f'<g opacity="0.85"><path d="M{T(370, 240)} Q{T(470, 340)} {T(600, 470)} Q{T(500, 430)} {T(400, 280)} Z" fill="{z.lin((370, 240), (600, 470), [(0, "#4a8a6a"), (0.5, "#a8d8c8"), (1, "#e8f8ff", 0.4)])}"/></g>',
          f'<g filter="url(#blur8)" opacity="0.45"><path d="M{T(370, 240)} Q{T(500, 330)} {T(640, 440)} Q{T(600, 500)} {T(560, 500)} Q{T(470, 400)} {T(400, 280)} Z" fill="#d8f4ff"/></g>')


def colibri(n, ala):
    z = Lz(n, 700, 520, **SOL)
    _colibri(z, ala)
    z.guardar(textura=True)
    return _a(n)


def colibri_letargo(n="colibri_letargo", escarcha=False):
    """Colibrí en letargo sobre una ramita: plumas ahuecadas, ojo cerrado y el pico hacia arriba (520×640; rama a y≈520)."""
    z = Lz(n, 520, 640, **NOCHE)
    verde = mat("#2a8a5a", "#6ad8a0", "#0e3a24")
    z(f'<path d="M0 525 Q260 505 520 530" stroke="{z.lin((0, 500), (0, 540), [(0, "#8a6a4a"), (1, "#3a2414")])}" stroke-width="26" fill="none" stroke-linecap="round"/>',
      '<path d="M380 522 Q420 470 470 455" stroke="#5a3e24" stroke-width="10" fill="none" stroke-linecap="round"/>',
      '<ellipse cx="476" cy="452" rx="26" ry="12" fill="#3a6a2e" transform="rotate(-25 476 452)"/>')
    # cola que cae hacia abajo
    z(f'<path d="M260 470 L230 610 Q250 630 275 612 L290 470 Z" fill="{z.lin((240, 470), (280, 620), [(0, "#1e5a3a"), (1, "#0a2414")])}"/>')
    # cuerpo redondo y ahuecado
    cuerpo = "M140 350 Q130 215 265 200 Q395 200 400 345 Q402 480 270 500 Q140 492 140 350 Z"
    z(f'<path d="{cuerpo}" fill="{z.lin((200, 180), (300, 500), [(0, verde["l"]), (0.4, verde["b"]), (0.65, "#c8d8c8"), (1, "#e8f0e8")])}"/>')
    cl = z.clip(cuerpo)
    r = random.Random(8)
    z(f'<g clip-path="{cl}">')
    for _ in range(90):   # plumas ahuecadas
        x, y = r.uniform(150, 390), r.uniform(180, 500)
        z(f'<path d="M{F(x)} {F(y)} q10 10 22 0" stroke="{r.choice(("#a8f0c8", "#0e3a24", "#ffffff"))}" stroke-width="3" fill="none" opacity="0.45"/>')
    z(f'<path d="{cuerpo}" fill="{z.lin((150, 0), (390, 0), [(0, "#ffffff", 0.18), (0.5, "#000", 0), (1, "#000", 0.35)])}"/></g>')
    # cabeza hundida y pico hacia arriba
    z(f'<circle cx="250" cy="190" r="58" fill="{z.rad((235, 170), 64, [(0, verde["l"]), (0.6, verde["b"]), (1, verde["s"])])}"/>',
      f'<path d="M234 148 L160 22 L170 16 L252 142 Z" fill="{z.lin((160, 20), (250, 150), [(0, "#1a1a1a"), (1, "#3a3a3a")])}"/>',
      '<path d="M220 196 Q236 206 252 196" stroke="#0a0a0a" stroke-width="5" fill="none" stroke-linecap="round"/>',   # ojo cerrado
      '<path d="M210 232 Q240 262 278 238" fill="#c0203a" opacity="0.85"/>',
      f'<path d="M206 170 Q230 140 270 150" stroke="#ffffff" stroke-width="5" opacity="0.35" fill="none" stroke-linecap="round"/>',
      '<path d="M250 495 l-6 28 M280 492 l4 28" stroke="#2a2a2a" stroke-width="5" stroke-linecap="round"/>')
    if escarcha:
        for _ in range(40):
            x, y = r.uniform(150, 400), r.uniform(150, 520)
            z(f'<path d="M{F(x - 6)} {F(y)} L{F(x + 6)} {F(y)} M{F(x)} {F(y - 6)} L{F(x)} {F(y + 6)}" stroke="#e8f8ff" stroke-width="2" opacity="0.8"/>')
    z.guardar(textura=True)
    return _a(n)


def flor_tubo(n="flor_tubo"):
    """Flores tubulares rojas en un tallo (de las que liban los colibríes), con hojas (520×900, base abajo)."""
    z = Lz(n, 520, 900, **SOL)
    z('<path d="M260 900 Q250 600 270 200" stroke="#3a6a2e" stroke-width="14" fill="none"/>')
    for y, lado, s in ((760, -1, 1.0), (620, 1, 0.9), (480, -1, 0.8)):
        z(f'<path d="M262 {y} Q{262 + lado * 160} {y - 60} {262 + lado * 220} {y - 10} Q{262 + lado * 140} {y + 30} 262 {y} Z" fill="{z.lin((262, y), (262 + lado * 220, y), [(0, "#3a7a34"), (1, "#7ab85a")])}"/>',
          f'<path d="M262 {y} Q{262 + lado * 140} {y - 30} {262 + lado * 210} {y - 10}" stroke="#aee08a" stroke-width="3" fill="none" opacity="0.6"/>')
    r = random.Random(5)
    for k in range(9):   # flores en espiga, abiertas hacia los lados
        y = 210 + k * 34
        lado = -1 if k % 2 else 1
        x0 = 268
        ang = lado * r.uniform(48, 70)
        z(f'<g transform="translate({x0} {y}) rotate({F(ang)})">'
          f'<path d="M-9 0 Q-12 -70 -16 -120 Q0 -138 16 -120 Q12 -70 9 0 Z" fill="{z.lin((-16, 0), (16, 0), [(0, "#ff5a4a"), (0.5, "#e01e2a"), (1, "#8a0a14")])}"/>'
          f'<path d="M-16 -120 Q-30 -140 -10 -146 M16 -120 Q30 -140 10 -146" stroke="#ff7a6a" stroke-width="8" fill="none" stroke-linecap="round"/>'
          f'<path d="M-4 -10 Q-6 -70 -8 -110" stroke="#ffb0a0" stroke-width="4" fill="none" opacity="0.7"/></g>')
    z.guardar(textura=True)
    return _a(n)


def bg_jardin(L, sem=1302):
    """Jardín de flores de día, desenfocado detrás (bokeh) y hojas grandes delante a los lados (suelo a y≈1500)."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#7ac0e8"), (0.35, "#b8e0c8"), (0.6, "#5a9a4a"), (1, "#1e4a1e"))))
    L.add(L.luz(780, 360, 520, 460, "#fff6c8", 0.8))
    r = random.Random(sem)
    for _ in range(46):   # bokeh de flores y hojas
        x, y, rr = r.uniform(-40, w + 40), r.uniform(600, 1500), r.uniform(30, 90)
        c = r.choice(("#ff6a8a", "#ffd23f", "#ff8a3a", "#c88aff", "#8ad86a", "#5aa84a"))
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.0f}" fill="{c}" opacity="{r.uniform(0.18, 0.45):.2f}" filter="url(#blur20)"/>')
    L.add(L.bruma(900, 400, "#e8fff0", 0.3))
    for lado in (-1, 1):   # hojas grandes delante
        x0 = 0 if lado < 0 else w
        for k in range(3):
            y = 1300 + k * 200
            L.add(f'<path d="M{x0} {y} Q{x0 - lado * 260} {y - 180} {x0 - lado * 420} {y - 60} Q{x0 - lado * 240} {y + 60} {x0} {y} Z" fill="{["#1e5a24", "#2a6a2e", "#18441a"][k]}"/>',
                  f'<path d="M{x0} {y} Q{x0 - lado * 220} {y - 100} {x0 - lado * 410} {y - 62}" stroke="#5a9a4a" stroke-width="5" fill="none" opacity="0.6"/>')
    L.add(L.oscuridad(540, 900, 900, 1300, "#0a1a0a", 0.55, 0.0, 0.15))
    return {}


def bg_andes_noche(L, sem=1303):
    """Los Andes de noche: picos nevados a la luz de la luna, bosque de niebla oscuro y escarcha (suelo a y≈1450)."""
    w, h = L.w, L.h
    ys = 1450
    L.add(L.rect(L.lg((0, "#020616"), (0.4, "#0c1a3a"), (0.62, "#2a3a60")), h=ys))
    L.add(L.polvo(140, 0, 0, w, 800, "#ffffff", 2.2, 0.85, sem))
    L.add('<circle cx="820" cy="330" r="62" fill="#f4f6ff"/>', L.luz(820, 330, 300, 300, "#c8d8ff", 0.6))
    L.add('<path d="M-20 1100 L150 760 L260 880 L430 640 L600 900 L740 700 L900 920 L1100 760 L1100 1250 L-20 1250 Z" fill="#3a4a72"/>',
          '<path d="M150 760 L200 830 L170 840 L120 820 Z M430 640 L490 730 L450 720 L400 700 Z M740 700 L800 790 L760 780 L700 760 Z M1100 760 L1060 800 L1020 790 Z" fill="#e8f0ff"/>',
          '<path d="M430 640 L470 700 L520 760 L600 900" stroke="#c8d8f0" stroke-width="6" fill="none" opacity="0.6"/>')
    L.add(L.bruma(1180, 220, "#8aa0d0", 0.5))
    r = random.Random(sem)
    L.add(f'<path d="M-20 1300 Q200 1240 420 1280 Q700 1230 1100 1290 L1100 {ys} L-20 {ys} Z" fill="#141e36"/>')
    for _ in range(26):   # árboles del bosque de niebla
        x, s = r.uniform(-20, w + 20), r.uniform(0.6, 1.2)
        L.add(f'<ellipse cx="{x:.0f}" cy="{1300 - 60 * s:.0f}" rx="{50 * s:.0f}" ry="{70 * s:.0f}" fill="#0c1426"/>')
    L.add(L.bruma(1320, 120, "#a8b8e0", 0.35))
    L.add(L.rect(L.lg((0, "#0a1020"), (1, "#03050c")), y=ys, h=h - ys))
    L.add(L.polvo(70, 0, ys, w, h, "#d8e8ff", 2.0, 0.5, sem + 1))
    L.add(L.oscuridad(540, 900, 900, 1300, "#01030a", 0.65, 0.0, 0.2))
    return {}


REPOSO = _pj(nombre="repo", fem=True, peinado="coleta", pelo="#2a1a10", top=mat("#d8a83a", "#f2cc6a", "#8a6418"), prenda="camiseta", manga="corta",
             pant=mat("#2e3440"), edad=28, piel=IP.PIEL2)


# =========================================================================== 03 · el triángulo de las Bermudas
VERT = dict(miami=(300, 1180), sanjuan=(800, 1500), bermuda=(830, 560))


def bg_atlantico(L, sem=1304):
    """Mapa dibujado del Atlántico occidental (sin letras): costa de EE. UU. y Florida a la izquierda, Bahamas, Cuba, La Española
    y Puerto Rico abajo, Bermudas arriba a la derecha. Vértices del triángulo en VERT."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#0a2a52"), (0.5, "#0e3a6e"), (1, "#082244"))))
    for k in range(0, w + 1, 120):   # cuadrícula de carta náutica
        L.add(f'<path d="M{k} 0 L{k} {h}" stroke="#4a7ab0" stroke-width="1.5" opacity="0.35"/>')
    for k in range(0, h + 1, 120):
        L.add(f'<path d="M0 {k} L{w} {k}" stroke="#4a7ab0" stroke-width="1.5" opacity="0.35"/>')
    r = random.Random(sem)
    for _ in range(80):
        x, y = r.uniform(0, w), r.uniform(0, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} q20 -5 40 0" stroke="#6a9ad0" stroke-width="2" fill="none" opacity="0.35"/>')
    tierra = L.lg((0, "#c8b47a"), (1, "#8a9a5a"))
    costa = ("M-20 0 L300 0 Q260 200 220 380 Q180 560 230 720 Q270 860 250 960 Q300 1060 320 1150 Q330 1230 290 1290 "
             "Q250 1300 230 1240 Q200 1140 170 1080 Q120 1020 -20 1000 Z")   # costa este de EE. UU. y Florida
    L.add(f'<path d="{costa}" fill="{tierra}"/>', f'<path d="{costa}" fill="none" stroke="#f2e6c0" stroke-width="5" opacity="0.7"/>')
    islas = ["M120 1560 Q300 1500 480 1540 Q560 1560 600 1600 Q480 1610 300 1600 Q180 1600 120 1560 Z",   # Cuba
             "M640 1580 Q720 1550 780 1570 Q790 1600 740 1620 Q680 1620 640 1580 Z",   # La Española
             "M800 1500 Q830 1490 860 1500 Q850 1515 805 1512 Z"]   # Puerto Rico
    for d in islas:
        L.add(f'<path d="{d}" fill="{tierra}"/>', f'<path d="{d}" fill="none" stroke="#f2e6c0" stroke-width="4" opacity="0.7"/>')
    for _ in range(18):   # Bahamas
        x, y = r.uniform(360, 620), r.uniform(1250, 1470)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(6, 20):.0f}" ry="{r.uniform(3, 8):.0f}" fill="#c8b47a" transform="rotate({r.uniform(-40, 10):.0f} {x:.0f} {y:.0f})"/>')
    bx, by = VERT["bermuda"]
    L.add(f'<ellipse cx="{bx}" cy="{by}" rx="16" ry="7" fill="#c8b47a" transform="rotate(-30 {bx} {by})"/><circle cx="{bx}" cy="{by}" r="30" fill="none" stroke="#f2e6c0" stroke-width="3" opacity="0.6"/>')
    # rosa de los vientos
    L.add('<g transform="translate(900 1760)" opacity="0.6"><circle r="70" fill="none" stroke="#f2e6c0" stroke-width="3"/>'
          '<path d="M0 -90 L12 0 L0 90 L-12 0 Z M-90 0 L0 12 L90 0 L0 -12 Z" fill="#f2e6c0"/></g>')
    L.add(L.oscuridad(560, 1000, 900, 1300, "#02081a", 0.55, 0.0, 0.15))
    return {}


def bg_mar_abierto(L, sem=1305, tormenta=False):
    """Mar abierto con el horizonte a y≈860: de día (azul y nubes) o con tormenta (gris oscuro, lluvia)."""
    w, h = L.w, L.h
    yh = 860
    if tormenta:
        L.add(L.rect(L.lg((0, "#14181e"), (0.6, "#2e3640"), (1, "#5a6470")), h=yh + 10))
        r = random.Random(sem)
        for _ in range(12):
            x, y = r.uniform(-100, w), r.uniform(100, 700)
            L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(160, 320):.0f}" ry="{r.uniform(50, 90):.0f}" fill="{r.choice(("#0c1014", "#3a424c", "#262c34"))}" opacity="0.7" filter="url(#blur20)"/>')
        L.add(L.rect(L.lg((0, "#3a4a54"), (0.3, "#1e2a34"), (1, "#05080c")), y=yh, h=h - yh))
        for _ in range(140):
            x, y = r.uniform(-50, w + 50), r.uniform(0, h)
            L.add(f'<path d="M{x:.0f} {y:.0f} l-18 60" stroke="#b8c8d8" stroke-width="2" opacity="{r.uniform(0.15, 0.4):.2f}"/>')
    else:
        L.add(L.rect(L.lg((0, "#2a7ac8"), (0.6, "#8ac4ec"), (1, "#e0f2fc")), h=yh + 10))
        for x, y in ((180, 380), (760, 260), (930, 560), (420, 640)):
            L.add(f'<ellipse cx="{x}" cy="{y}" rx="140" ry="38" fill="#ffffff" opacity="0.85"/><ellipse cx="{x + 40}" cy="{y - 26}" rx="80" ry="36" fill="#ffffff" opacity="0.9"/>')
        L.add(L.luz(300, 300, 400, 400, "#fff6d8", 0.6))
        L.add(L.rect(L.lg((0, "#3a8ac8"), (0.25, "#1a5a9a"), (1, "#062448")), y=yh, h=h - yh))
    r = random.Random(sem + 1)
    for k in range(70):   # olas (más grandes cerca)
        y = yh + 10 + (k / 70) ** 1.6 * (h - yh)
        x = r.uniform(-60, w)
        s = 1 + 5 * (y - yh) / (h - yh)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{18 * s:.0f} {-6 * s:.0f} {36 * s:.0f} 0" stroke="{"#9ab0c0" if tormenta else "#cfefff"}" stroke-width="{1.5 + s * 0.6:.1f}" fill="none" opacity="{r.uniform(0.35, 0.7):.2f}"/>')
    L.add(f'<rect x="0" y="{yh}" width="{w}" height="6" fill="{"#8a9aa8" if tormenta else "#e8f8ff"}" opacity="0.7"/>')
    L.add(L.oscuridad(540, 1000, 900, 1300, "#01040c", 0.55 if tormenta else 0.4, 0.0, 0.15))
    return {}


def carguero(n="carguero"):
    """Buque de carga genérico de perfil (proa a la izquierda), con contenedores de colores y puente a popa. Sin letras ni banderas
    (1400×520; línea de flotación a y≈430)."""
    w, h = 1400, 520
    z = Lz(n, w, h, **SOL)
    casco = "M30 330 L1360 330 L1330 470 Q1300 500 1240 500 L150 500 Q90 500 60 440 Z"
    z(f'<path d="{casco}" fill="{z.lin((0, 330), (0, 500), [(0, "#2a3a5a"), (0.6, "#1a2438"), (1, "#0e1420")])}"/>',
      f'<path d="M60 440 L1330 440 L1320 470 Q1300 500 1240 500 L150 500 Q90 500 60 440 Z" fill="#a83228"/>',
      '<path d="M30 330 L1360 330" stroke="#e8ecf0" stroke-width="8"/>',
      '<path d="M40 340 Q30 300 70 300 L120 330 Z" fill="#2a3a5a"/>')
    r = random.Random(4)
    cols = ("#c8402a", "#2a6ab0", "#e0a02a", "#3a8a4a", "#d8d8d8", "#8a3a8a")
    for fila in range(3):   # contenedores
        for k in range(14):
            x = 140 + k * 68
            if x > 1060:
                continue
            c = r.choice(cols)
            y = 330 - (fila + 1) * 44
            z(f'<rect x="{x}" y="{y}" width="64" height="42" fill="{c}"/>',
              f'<path d="M{x + 8} {y + 4} L{x + 8} {y + 38} M{x + 20} {y + 4} L{x + 20} {y + 38} M{x + 32} {y + 4} L{x + 32} {y + 38} M{x + 44} {y + 4} L{x + 44} {y + 38} M{x + 56} {y + 4} L{x + 56} {y + 38}" stroke="#000" stroke-width="2" opacity="0.25"/>',
              f'<rect x="{x}" y="{y}" width="64" height="8" fill="#ffffff" opacity="0.25"/>')
    z(f'<rect x="1110" y="150" width="190" height="180" fill="{z.lin((1110, 0), (1300, 0), [(0, "#f2f4f6"), (1, "#a8b0b8")])}"/>',
      '<rect x="1090" y="140" width="230" height="22" fill="#d8dde2"/>')
    for k in range(5):
        z(f'<rect x="{1125 + k * 34}" y="172" width="24" height="18" fill="#1e3a5a"/>')
    for fila in range(3):
        for k in range(5):
            z(f'<rect x="{1125 + k * 34}" y="{215 + fila * 36}" width="20" height="14" fill="#3a5a7a" opacity="0.8"/>')
    z('<rect x="1230" y="70" width="50" height="80" fill="#2a2e34"/><rect x="1230" y="70" width="50" height="14" fill="#c8402a"/>',
      '<path d="M1180 140 L1180 60 M1160 80 L1200 80" stroke="#3a3e44" stroke-width="5"/>')
    z(f'<path d="{casco}" fill="{z.lin((0, 330), (0, 500), [(0, "#ffffff", 0.15), (0.3, "#fff", 0)])}"/>')
    z.guardar(textura=True)
    return _a(n)


def avion(n="avion"):
    """Avión de pasajeros genérico de perfil (morro a la izquierda), blanco con franja azul, sin letras ni logotipos (1000×340)."""
    w, h = 1000, 340
    z = Lz(n, w, h, **SOL)
    z('<path d="M820 150 L900 20 L960 20 L930 160 Z" fill="#2a6ab0"/>',   # deriva
      '<path d="M840 170 L960 150 L960 175 L860 190 Z" fill="#c8d0d8"/>')   # estabilizador
    fus = "M60 180 Q60 130 140 125 L860 120 Q930 125 960 150 Q930 200 860 210 L140 215 Q60 215 60 180 Z"
    z(f'<path d="{fus}" fill="{z.lin((0, 120), (0, 215), [(0, "#ffffff"), (0.55, "#e2e8ee"), (1, "#8a96a4")])}"/>',
      '<path d="M70 190 L940 175" stroke="#2a6ab0" stroke-width="12" opacity="0.9"/>')
    for k in range(22):
        z(f'<rect x="{200 + k * 28}" y="145" width="14" height="16" rx="5" fill="#2a3a50"/>')
    z('<path d="M80 165 Q95 140 130 138 L130 160 Z" fill="#2a3a50"/>',
      f'<path d="M380 190 L620 190 L460 320 L400 320 Z" fill="{z.lin((380, 190), (460, 320), [(0, "#d8dee4"), (1, "#8a96a4")])}"/>',
      '<rect x="430" y="232" width="110" height="38" rx="18" fill="#6a7684"/><rect x="430" y="232" width="110" height="10" rx="5" fill="#ffffff" opacity="0.4"/>',
      '<path d="M120 132 L860 126" stroke="#ffffff" stroke-width="6" opacity="0.8"/>')
    z.guardar(textura=True)
    return _a(n)


def revista(n="revista"):
    """Revista antigua de bolsillo (1964): portada pintada con un barco engullido por un remolino dentro de un triángulo.
    Las letras son barras sin texto (600×820)."""
    w, h = 600, 820
    z = Lz(n, w, h, **SALA)
    z(f'<rect x="20" y="20" width="560" height="780" rx="6" fill="{z.lin((0, 20), (0, 800), [(0, "#f2d890"), (1, "#c8a050")])}"/>',
      '<rect x="40" y="40" width="520" height="110" fill="#b8301e"/>',
      '<rect x="70" y="70" width="320" height="30" fill="#f2e6c0"/><rect x="70" y="110" width="200" height="18" fill="#f2e6c0" opacity="0.8"/>',
      '<rect x="420" y="66" width="110" height="64" fill="#1e2a3a"/>')
    z(f'<rect x="40" y="170" width="520" height="520" fill="{z.lin((0, 170), (0, 690), [(0, "#1a2a4a"), (0.5, "#2a4a7a"), (1, "#0a1a30")])}"/>')
    z('<g transform="translate(300 450)">')
    for k in range(6):
        z(f'<ellipse rx="{200 - k * 30}" ry="{70 - k * 10}" fill="none" stroke="#8ac0e8" stroke-width="6" opacity="{0.25 + k * 0.1:.2f}" transform="rotate({k * 14})"/>')
    z('</g>', '<path d="M300 220 L520 640 L80 640 Z" fill="none" stroke="#ffd23f" stroke-width="10" opacity="0.9"/>',
      '<g transform="translate(300 450) rotate(-25)"><path d="M-70 0 L70 0 L50 30 L-55 30 Z" fill="#3a2a1a"/><rect x="-20" y="-40" width="10" height="40" fill="#3a2a1a"/>'
      '<path d="M-10 -38 L30 -10 L-10 -10 Z" fill="#f2e6c0"/></g>',
      '<path d="M120 260 L160 200 L170 260 Z M440 280 L480 230 L470 290 Z" fill="#ffffff" opacity="0.5"/>')
    z('<rect x="40" y="710" width="400" height="26" fill="#1e2a3a"/><rect x="40" y="748" width="300" height="18" fill="#1e2a3a" opacity="0.7"/>',
      '<path d="M20 20 L580 20 L580 800 L20 800 Z" fill="none" stroke="#6a4a20" stroke-width="4" opacity="0.6"/>',
      '<path d="M500 800 Q560 760 580 700 L580 800 Z" fill="#a8803a" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def poliza(n="poliza"):
    """Póliza de seguro genérica (sin letras: renglones) con un sello verde de visto bueno (560×740)."""
    w, h = 560, 740
    z = Lz(n, w, h, **SALA)
    z('<rect x="40" y="40" width="500" height="680" rx="8" fill="#000" opacity="0.25" transform="translate(10 12)"/>',
      f'<rect x="30" y="30" width="500" height="680" rx="8" fill="{z.lin((30, 0), (530, 0), [(0, "#fbf8f0"), (1, "#e2dccc")])}"/>',
      '<rect x="70" y="70" width="260" height="30" fill="#2a3a5a"/><rect x="70" y="115" width="180" height="16" fill="#2a3a5a" opacity="0.6"/>')
    for k in range(11):
        y = 180 + k * 34
        z(f'<rect x="70" y="{y}" width="{420 if k % 4 else 300}" height="10" rx="5" fill="#8a8a8a" opacity="0.55"/>')
    z('<path d="M80 640 Q120 600 150 640 T220 630 T280 640" stroke="#1e3a8a" stroke-width="4" fill="none"/>',
      '<g transform="translate(400 590) rotate(-14)"><circle r="78" fill="none" stroke="#2aa85a" stroke-width="10"/><circle r="62" fill="none" stroke="#2aa85a" stroke-width="3"/>'
      '<path d="M-34 0 L-8 26 L38 -28" stroke="#2aa85a" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    z.guardar(textura=True)
    return _a(n)


def lupa2(n="lupa2"):
    """Lupa de mango de madera (500×500, mango abajo a la derecha)."""
    z = Lz(n, 500, 500, **SALA)
    z('<path d="M300 300 L460 460" stroke="#5a3a1e" stroke-width="44" stroke-linecap="round"/>',
      '<path d="M300 300 L440 440" stroke="#a8743a" stroke-width="14" stroke-linecap="round" opacity="0.7"/>',
      f'<circle cx="200" cy="200" r="150" fill="{z.rad((160, 160), 170, [(0, "#e8f8ff", 0.35), (1, "#8ac0e8", 0.25)])}"/>',
      '<circle cx="200" cy="200" r="150" fill="none" stroke="#3a3e44" stroke-width="22"/><circle cx="200" cy="200" r="150" fill="none" stroke="#c8ccd2" stroke-width="6"/>',
      '<path d="M110 150 Q140 90 210 80" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.7" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


GUARDACOSTAS = _pj(nombre="guar", peinado="corto", pelo="#1a120c", top=mat("#1e2e4e", "#3a5a8a", "#0e1628"), prenda="chaqueta",
                   pant=mat("#1e2e4e", "#3a4a6a", "#0e1628"), calzado="zapato", bota=mat("#1a1a1a"), edad=40, piel=IP.PIEL2)


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # del banco-a (mismo acabado): el corazón, el huracán visto desde arriba y el mar con la costa
    A09.corazon(); A09.huracan()
    # 01
    sol_disco(); luna_negra(); luna_negra("luna_ceniza", 0.5); corona()
    planeta("mercurio", "#c8c0b8", "#8a827a", "#3a3632", 31)
    planeta("venus", "#fff0c8", "#e8c888", "#8a6a30", 32, bandas=True)
    lunita("fobos", 300, 220, 5); lunita("deimos", 220, 180, 9)
    p_mira_eclipse()
    p_mira_eclipse("mira_totalidad", gafas=False, ang=30)
    # 02
    colibri("colibri_a", "arriba"); colibri("colibri_b", "abajo")
    colibri_letargo(); colibri_letargo("colibri_escarcha", True)
    flor_tubo()
    _a(busto("cara_reposo", REPOSO, "sonrisa", ang=-4, luz=SALA))
    # 03
    carguero(); avion(); revista(); poliza(); lupa2()
    T25.p_de_pie("guardacostas", GUARDACOSTAS, 1, "concentrada", 0, luz=SALA)
    fondos = ((bg_paisaje, {}, "bg_paisaje_dia"), (bg_paisaje, {"eclipse": True}, "bg_paisaje_eclipse"),
              (bg_jardin, {}, "bg_jardin"), (bg_andes_noche, {}, "bg_andes_noche"),
              (bg_atlantico, {}, "bg_atlantico"), (bg_mar_abierto, {}, "bg_mar_abierto"), (bg_mar_abierto, {"tormenta": True}, "bg_mar_tormenta"),
              (A09.bg_mar_arriba, {}, "bg_mar_arriba"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9950 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
