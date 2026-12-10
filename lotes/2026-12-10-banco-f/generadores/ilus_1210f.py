"""Ilustraciones del lote 2026-12-10-banco-f (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
las piezas de los bancos del 2026-12-09 que se usan aquí (c, e, g, h, j, k, l: cargados por ruta, su `generar` entero)
y añade solo las piezas nuevas: 01 Marte oxidado · 02 las hormigas de la Tierra · 03 el dolor de cabeza del helado.
Uso: python3 ilus_1210f.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL4, mix  # noqa: E402


def _carga(nombre, ruta):
    sp = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


T03 = _carga("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T25 = T03.T25
BANCOS = "bcdefghijklm"   # bancos del 2026-12-09 de los que se reutilizan piezas

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
MARTE = dict(luz=(-0.7, -0.6), rim="#ffd8b0")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _pl(pts):
    return "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts)


# =========================================================================== 01 · Marte oxidado
def _rueda(z, cx, cy, r, oxido=0.0, radios=18, sem=1):
    rr = random.Random(sem)
    goma = mix("#1c1a18", "#5a3018", oxido * 0.3)
    out = (f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(r)}" fill="none" stroke="{goma}" stroke-width="{F(r * 0.12)}"/>'
           f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(r * 0.9)}" fill="none" stroke="{mix("#b8bcc2", "#9a4a1e", oxido)}" stroke-width="{F(r * 0.05)}"/>')
    for k in range(radios):
        a = math.radians(k * 360 / radios + 7)
        out += (f'<path d="M{F(cx)} {F(cy)} L{F(cx + r * 0.88 * math.cos(a))} {F(cy + r * 0.88 * math.sin(a))}" '
                f'stroke="{mix("#d8dce0", "#a05a2a", oxido * rr.uniform(0.6, 1.0))}" stroke-width="2.2"/>')
    out += f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(r * 0.1)}" fill="{mix("#c8ccd0", "#8a4a20", oxido)}"/>'
    if oxido:
        for _ in range(14):
            a = rr.uniform(0, 6.28)
            out += (f'<circle cx="{F(cx + r * 0.9 * math.cos(a))}" cy="{F(cy + r * 0.9 * math.sin(a))}" r="{F(rr.uniform(3, 8))}" '
                    f'fill="{rr.choice(("#8a3a14", "#c0602a", "#6a2a10"))}" opacity="0.85"/>')
    return out


def bici_oxidada(n="bici_oxidada"):
    """Bicicleta vieja de perfil, cubierta de óxido (800×520; ruedas apoyadas en y≈490)."""
    z = Lz(n, 800, 520, **SOL)
    r = random.Random(31)
    sombra_suelo(z, 400, 495, 360, 18, 0.4)
    z(_rueda(z, 175, 360, 130, 0.9, sem=2), _rueda(z, 625, 360, 130, 0.9, sem=3))
    tubo = z.lin((0, 180), (0, 380), [(0, "#d07a3a"), (0.5, "#a04a1c"), (1, "#6a2a10")])
    P = dict(rueda_t=(175, 360), rueda_d=(625, 360), pedal=(380, 380), sillin=(330, 170), manillar=(560, 150), cabeza=(545, 200))
    for a, b in (("rueda_t", "pedal"), ("pedal", "sillin"), ("sillin", "rueda_t"), ("sillin", "cabeza"), ("pedal", "cabeza"), ("cabeza", "rueda_d")):
        (x0, y0), (x1, y1) = P[a], P[b]
        z(f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{tubo}" stroke-width="22" stroke-linecap="round"/>',
          f'<path d="M{x0} {y0 - 6} L{x1} {y1 - 6}" stroke="#f0a070" stroke-width="5" stroke-linecap="round" opacity="0.5"/>')
    for _ in range(60):   # escamas de óxido
        a, b = r.choice(list(P.items())), r.choice(list(P.items()))
        t = r.uniform(0, 1)
        x, y = a[1][0] + (b[1][0] - a[1][0]) * t, a[1][1] + (b[1][1] - a[1][1]) * t
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(3, 9))}" ry="{F(r.uniform(2, 6))}" fill="{r.choice(("#5a200a", "#e08a48", "#7a3010"))}" opacity="0.8"/>')
    z('<path d="M290 160 Q330 140 380 160 L370 178 Q330 170 296 178 Z" fill="#3a2418"/>',   # sillín
      '<path d="M545 200 L560 150 L620 140" stroke="#7a3a1a" stroke-width="12" fill="none" stroke-linecap="round"/>',
      '<rect x="606" y="130" width="40" height="22" rx="9" fill="#2a1a12"/>',
      '<circle cx="380" cy="380" r="36" fill="none" stroke="#7a3412" stroke-width="10"/>',
      '<path d="M380 380 L420 420 M380 380 L345 345" stroke="#5a2a10" stroke-width="10" stroke-linecap="round"/>',
      '<path d="M200 300 Q260 380 380 400" stroke="#4a2410" stroke-width="5" fill="none" stroke-dasharray="6 5"/>')
    z.guardar(textura=True)
    return _a(n)


def rover(n, taladra=False):
    """Robot explorador de seis ruedas, genérico (sin logos), de perfil mirando a la derecha, con mástil de cámaras
    y un brazo que acaba en un taladro (1000×760; ruedas en y≈715). `taladra`: broca abajo y polvo gris."""
    z = Lz(n, 1000, 760, **MARTE)
    sombra_suelo(z, 470, 720, 420, 22, 0.45)
    # suspensión
    z('<path d="M170 650 L330 520 L470 650 M330 520 L560 520 L760 650" stroke="#6a6e74" stroke-width="18" fill="none" stroke-linejoin="round"/>',
      '<path d="M330 520 L560 520" stroke="#9aa0a8" stroke-width="6" fill="none"/>')
    for x in (170, 470, 760):
        z(f'<circle cx="{x}" cy="660" r="62" fill="{z.rad((x - 15, 645), 70, [(0, "#8a8e94"), (0.7, "#4a4e54"), (1, "#26282c")])}"/>',
          f'<circle cx="{x}" cy="660" r="62" fill="none" stroke="#2a2c30" stroke-width="10" stroke-dasharray="10 8"/>',
          f'<circle cx="{x}" cy="660" r="20" fill="#c8ccd2"/>')
    # cuerpo
    z(f'<path d="M260 380 L700 380 L720 500 L240 500 Z" fill="{z.lin((0, 380), (0, 500), [(0, "#f2f0ea"), (1, "#b8b4aa")])}"/>',
      '<path d="M260 380 L700 380 L705 400 L255 400 Z" fill="#ffffff" opacity="0.6"/>',
      f'<rect x="300" y="330" width="360" height="52" rx="6" fill="{z.lin((0, 330), (0, 382), [(0, "#e8c070"), (1, "#a07a30")])}"/>',
      '<path d="M310 345 L650 345" stroke="#fff0c0" stroke-width="4" opacity="0.6"/>',
      '<rect x="250" y="410" width="80" height="70" rx="6" fill="#8a8e94"/><rect x="560" y="420" width="120" height="50" rx="5" fill="#5a6068"/>')
    # mástil con cámaras
    z(f'<rect x="300" y="110" width="24" height="230" fill="{z.lin((300, 0), (324, 0), [(0, "#d8dce0"), (1, "#8a8e94")])}"/>',
      f'<rect x="250" y="60" width="130" height="64" rx="10" fill="{z.lin((0, 60), (0, 124), [(0, "#f4f2ec"), (1, "#a8a49a")])}"/>',
      '<circle cx="355" cy="92" r="16" fill="#1a2430"/><circle cx="355" cy="92" r="7" fill="#4a8ad0"/><circle cx="351" cy="88" r="3" fill="#fff"/>',
      '<circle cx="315" cy="92" r="12" fill="#1a2430"/><circle cx="313" cy="90" r="3" fill="#fff"/>')
    # antena
    z('<path d="M620 330 L620 250" stroke="#8a8e94" stroke-width="6"/><ellipse cx="620" cy="245" rx="34" ry="10" fill="#d8dce0"/>')
    # brazo con taladro
    yb = 640 if taladra else 600
    z('<path d="M720 450 L840 400 L900 470" stroke="#b8bcc2" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      '<path d="M720 444 L840 394 L898 462" stroke="#f0f2f4" stroke-width="6" fill="none" stroke-linecap="round" opacity="0.6"/>',
      f'<rect x="868" y="460" width="64" height="80" rx="10" fill="{z.lin((868, 0), (932, 0), [(0, "#e8e6e0"), (1, "#8a8680")])}"/>',
      f'<path d="M888 540 L912 540 L906 {yb} L900 {yb + 14} L894 {yb} Z" fill="#6a6e74"/>')
    for k in range(5):
        y = 548 + k * (yb - 548) / 5
        z(f'<path d="M889 {F(y)} L911 {F(y + 8)}" stroke="#c8ccd2" stroke-width="3"/>')
    if taladra:
        r = random.Random(7)
        for _ in range(26):
            x, y = 900 + r.uniform(-70, 70), yb + 10 + r.uniform(-30, 8)
            z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(4, 12))}" fill="{r.choice(("#9a9a98", "#7a7a7a", "#b4b2ae"))}" opacity="{r.uniform(0.5, 0.9):.2f}"/>')
    z.guardar(textura=True)
    return _a(n)


def roca_marte(n, agujero=False):
    """Roca de Marte cubierta de polvo rojizo (800×520, apoyo y≈480). `agujero`: hoyo de taladro con un montoncito de polvo gris."""
    z = Lz(n, 800, 520, **MARTE)
    sombra_suelo(z, 400, 482, 360, 26, 0.45)
    d = "M60 470 Q30 360 110 290 Q170 200 300 178 Q380 140 470 168 Q600 150 680 230 Q720 260 740 330 Q775 400 750 470 Z"
    cl = z.clip(d)
    z(f'<path d="{d}" fill="{z.lin((0, 150), (0, 470), [(0, "#d88a58"), (0.5, "#b0603a"), (1, "#6a3420")])}"/>',
      f'<g clip-path="{cl}">')
    r = random.Random(41)
    for k in range(8):   # estratos
        y = 230 + k * 32
        z(f'<path d="M0 {y} Q200 {y - 14} 400 {y + 6} T800 {y - 4}" stroke="#7a3a22" stroke-width="3" fill="none" opacity="0.45"/>')
    for _ in range(80):   # polvo rojo por encima
        z(f'<circle cx="{F(r.uniform(60, 740))}" cy="{F(r.uniform(150, 300))}" r="{F(r.uniform(2, 6))}" fill="{r.choice(("#e8a070", "#c8683a", "#f0b080"))}" opacity="0.7"/>')
    z(f'<path d="M60 470 Q60 300 200 220 L780 300 L780 470 Z" fill="#3a1a0e" opacity="0.18"/>', '</g>',
      '<path d="M140 245 Q260 165 420 160 Q560 162 660 230" stroke="#ffd0a8" stroke-width="8" fill="none" opacity="0.5" stroke-linecap="round"/>')
    if agujero:
        z('<ellipse cx="430" cy="255" rx="90" ry="26" fill="#8a8a88"/><ellipse cx="430" cy="250" rx="70" ry="18" fill="#a8a6a2"/>',
          '<ellipse cx="430" cy="250" rx="24" ry="12" fill="#1a1a1c"/><ellipse cx="430" cy="252" rx="16" ry="7" fill="#050506"/>')
        for _ in range(40):
            a = r.uniform(0, 6.28)
            rr = r.uniform(30, 100)
            z(f'<circle cx="{F(430 + rr * math.cos(a))}" cy="{F(252 + rr * 0.28 * math.sin(a))}" r="{F(r.uniform(2, 5))}" fill="{r.choice(("#9a9a98", "#bcbab4", "#7a7a78"))}"/>')
    z.guardar(textura=True)
    return _a(n)


def corte_suelo(n="corte_suelo_marte"):
    """Corte del suelo de Marte (1000×900): una capa roja finísima arriba y debajo roca gris (basalto) con capas y piedras."""
    z = Lz(n, 1000, 900, **MARTE)
    r = random.Random(51)
    z(f'<rect x="0" y="120" width="1000" height="780" fill="{z.lin((0, 120), (0, 900), [(0, "#7a7a7c"), (0.5, "#5a5a5e"), (1, "#3a3a3e")])}"/>')
    for k in range(9):
        y = 200 + k * 80 + r.uniform(-12, 12)
        z(f'<path d="M0 {F(y)} Q250 {F(y + r.uniform(-20, 20))} 500 {F(y)} T1000 {F(y + r.uniform(-15, 15))}" stroke="#4a4a4e" stroke-width="{F(r.uniform(2, 5))}" fill="none" opacity="0.6"/>')
    for _ in range(40):
        x, y, s = r.uniform(20, 980), r.uniform(180, 880), r.uniform(10, 36)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(s)}" ry="{F(s * 0.6)}" fill="{r.choice(("#8a8a8c", "#6a6a6e", "#9a9896"))}"/>',
          f'<ellipse cx="{F(x - s * 0.2)}" cy="{F(y - s * 0.2)}" rx="{F(s * 0.5)}" ry="{F(s * 0.25)}" fill="#b4b2b0" opacity="0.5"/>')
    # capa roja fina
    d = "M0 104 Q120 96 250 106 Q400 116 520 102 Q700 92 820 108 Q920 116 1000 104 L1000 132 Q880 140 760 130 Q600 122 480 134 Q300 144 160 130 Q60 124 0 132 Z"
    z(f'<path d="{d}" fill="{z.lin((0, 96), (0, 140), [(0, "#f0a070"), (0.5, "#c8623a"), (1, "#9a4426")])}"/>')
    for _ in range(90):
        z(f'<circle cx="{F(r.uniform(0, 1000))}" cy="{F(r.uniform(100, 128))}" r="{F(r.uniform(1.5, 3.5))}" fill="{r.choice(("#ffc090", "#a84a26"))}" opacity="0.8"/>')
    z(f'<rect x="0" y="0" width="1000" height="104" fill="{z.lin((0, 0), (0, 104), [(0, "#e8b890", 0), (1, "#e8b890", 0.35)])}"/>')
    z.guardar(textura=True)
    return _a(n)


# =========================================================================== 02 · hormigas
HORMIGA = ("#3a1a10", "#7a3a22", "#a8603a")   # sombra, base, luz (hormiga rojiza oscura)


def _seg(z, cx, cy, rx, ry, rot=0, col=HORMIGA):
    s, b, l = col
    g = z.rad((cx - rx * 0.35, cy - ry * 0.45), max(rx, ry) * 1.25, [(0, l), (0.55, b), (1, s)])
    return (f'<ellipse cx="{F(cx)}" cy="{F(cy)}" rx="{F(rx)}" ry="{F(ry)}" fill="{g}" transform="rotate({rot} {F(cx)} {F(cy)})"/>'
            f'<ellipse cx="{F(cx - rx * 0.3)}" cy="{F(cy - ry * 0.5)}" rx="{F(rx * 0.35)}" ry="{F(ry * 0.18)}" fill="#ffe0c8" opacity="0.45" transform="rotate({rot} {F(cx)} {F(cy)})"/>')


def hormiga(n, fase=0, col=HORMIGA):
    """Hormiga obrera de perfil mirando a la derecha (700×420; patas apoyadas en y≈380). `fase` 0/1 alterna las patas al andar."""
    z = Lz(n, 700, 420, **SOL)
    sombra_suelo(z, 360, 385, 260, 14, 0.35)
    s, b, l = col
    # patas (tres pares: el par lejano más oscuro, detrás)
    caderas = [(330, 250), (360, 255), (390, 250)]
    for lado, osc in ((1, 0.35), (0, 0.0)):
        for k, (hx, hy) in enumerate(caderas):
            sg = 1 if (k + fase + lado) % 2 == 0 else -1
            dx = (k - 1) * 110 + sg * 34 + (14 if lado else -6)
            rod = (hx + dx * 0.55, hy - 55)
            pie = (hx + dx, 380)
            c = mix(b, "#000000", osc)
            z(f'<path d="M{hx} {hy} L{F(rod[0])} {F(rod[1])} L{F(pie[0])} {pie[1]}" stroke="{c}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
              f'<path d="M{F(rod[0])} {F(rod[1])} L{F(pie[0])} {pie[1]}" stroke="{mix(l, "#000", osc)}" stroke-width="3" fill="none" opacity="0.5"/>')
    # gáster, pecíolo, tórax, cabeza
    z(_seg(z, 175, 225, 120, 82, -12, col),
      '<path d="M120 190 Q175 170 240 190" stroke="#2a1008" stroke-width="3" fill="none" opacity="0.4"/>'
      '<path d="M105 225 Q170 205 250 222" stroke="#2a1008" stroke-width="3" fill="none" opacity="0.35"/>',
      _seg(z, 292, 232, 24, 26, 0, col),
      _seg(z, 375, 222, 78, 36, -14, col),
      _seg(z, 500, 185, 66, 58, 8, col))
    # mandíbulas, ojo, antenas
    z(f'<path d="M556 214 Q600 230 610 206 Q590 214 562 200 Z" fill="{s}"/>',
      '<ellipse cx="520" cy="168" rx="16" ry="13" fill="#0a0604"/><circle cx="514" cy="163" r="5" fill="#ffffff" opacity="0.8"/>',
      f'<path d="M520 136 Q560 60 600 54 Q650 50 680 {80 + fase * 12}" stroke="{b}" stroke-width="6" fill="none" stroke-linecap="round"/>',
      f'<path d="M500 132 Q520 70 560 40 Q600 18 640 {26 + fase * 10}" stroke="{mix(b, "#000", 0.35)}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def hormiga_arriba(n="hormiga_arriba", col=HORMIGA):
    """Hormiga vista desde arriba, cabeza hacia arriba (240×340), para enjambres."""
    z = Lz(n, 240, 340, **SOL)
    s, b, l = col
    for k, y in enumerate((150, 172, 194)):
        for sg in (-1, 1):
            z(f'<path d="M120 {y} L{120 + sg * 60} {y - 30 + k * 30} L{120 + sg * 100} {y - 50 + k * 60}" stroke="{b}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    z(_seg(z, 120, 255, 52, 70, 0, col), _seg(z, 120, 190, 14, 14, 0, col), _seg(z, 120, 160, 24, 40, 0, col), _seg(z, 120, 92, 34, 32, 0, col),
      f'<path d="M106 70 Q80 30 60 20 M134 70 Q160 30 180 20" stroke="{b}" stroke-width="5" fill="none" stroke-linecap="round"/>',
      '<circle cx="98" cy="84" r="7" fill="#0a0604"/><circle cx="142" cy="84" r="7" fill="#0a0604"/>')
    z.guardar(textura=True)
    return _a(n)


def trampa(n="trampa_suelo"):
    """Trampa de caída vista en corte (800×700): un vaso enterrado a ras de suelo con hojarasca encima y hormigas dentro."""
    z = Lz(n, 800, 700, **SOL)
    r = random.Random(61)
    z(f'<rect x="0" y="200" width="800" height="500" fill="{z.lin((0, 200), (0, 700), [(0, "#6a4a2e"), (1, "#3a2616")])}"/>')
    for _ in range(70):
        z(f'<ellipse cx="{F(r.uniform(0, 800))}" cy="{F(r.uniform(220, 690))}" rx="{F(r.uniform(4, 14))}" ry="{F(r.uniform(3, 8))}" fill="{r.choice(("#7a5a3a", "#4a3220", "#8a6a48"))}" opacity="0.7"/>')
    # vaso
    z(f'<path d="M270 200 L530 200 L500 600 L300 600 Z" fill="{z.lin((270, 0), (530, 0), [(0, "#dfe8ee", 0.75), (0.5, "#ffffff", 0.55), (1, "#b8c8d4", 0.8)])}"/>',
      '<path d="M270 200 L530 200 L500 600 L300 600 Z" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.8"/>',
      '<path d="M300 220 L320 580" stroke="#ffffff" stroke-width="8" opacity="0.6"/>',
      '<ellipse cx="400" cy="200" rx="130" ry="18" fill="#2a1a10" opacity="0.6"/>')
    for k in range(7):   # hormigas caídas dentro del vaso
        x, y, a = r.uniform(330, 470), r.uniform(430, 580), r.uniform(0, 360)
        z(f'<g transform="translate({F(x)} {F(y)}) rotate({F(a)})">'
          '<path d="M-14 -6 L14 6 M-14 6 L14 -6 M0 -10 L0 10" stroke="#3a1a10" stroke-width="3"/>'
          '<ellipse cx="-12" cy="0" rx="10" ry="7" fill="#5a2a18"/><ellipse cx="2" cy="0" rx="6" ry="4" fill="#6a3420"/>'
          '<ellipse cx="13" cy="0" rx="6" ry="6" fill="#5a2a18"/></g>')
    # hojarasca en superficie
    for _ in range(26):
        x = r.choice((r.uniform(0, 250), r.uniform(550, 800)))
        a = r.uniform(-40, 40)
        c = r.choice(("#a8702a", "#8a5a22", "#c8902e", "#6a7a2a"))
        z(f'<ellipse cx="{F(x)}" cy="{F(195 + r.uniform(-10, 6))}" rx="{F(r.uniform(28, 50))}" ry="{F(r.uniform(9, 15))}" fill="{c}" transform="rotate({F(a)} {F(x)} 195)"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_suelo_macro(L, sem=1401):
    """El suelo visto a ras de tierra, como lo ve una hormiga: plantas enormes desenfocadas, luz cálida y hojarasca; suelo a y≈1350."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#a8d0a0"), (0.5, "#6a9a5a"), (1, "#3a5a2a")), h=1400))
    L.add(L.luz(780, 420, 520, 520, "#fff4c8", 0.9))
    for _ in range(26):   # bokeh
        x, y, rr = r.uniform(0, w), r.uniform(80, 1100), r.uniform(30, 90)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.0f}" fill="{r.choice(("#fff8d8", "#e8f4c0", "#c8e8a8"))}" opacity="{r.uniform(0.12, 0.35):.2f}"/>')
    for k in range(9):   # tallos y briznas gigantes desenfocados
        x = r.uniform(-40, w + 40)
        c = r.choice(("#3a6a2a", "#4a7a32", "#2a5a22"))
        L.add(f'<path d="M{x:.0f} 1400 Q{x + r.uniform(-120, 120):.0f} 800 {x + r.uniform(-200, 200):.0f} {r.uniform(100, 600):.0f}" stroke="{c}" stroke-width="{r.uniform(26, 60):.0f}" fill="none" opacity="0.55" stroke-linecap="round"/>')
    L.add(L.bruma(1150, 260, "#e8f0d0", 0.45))
    L.add(L.rect(L.lg((0, "#7a5a36"), (0.4, "#5a3e24"), (1, "#2e1e10")), y=1340, h=h - 1340))
    for _ in range(70):   # hojarasca y granos
        x, y = r.uniform(-40, w + 40), r.uniform(1340, h)
        c = r.choice(("#a8702a", "#8a5a22", "#c8902e", "#5a3a1a", "#6a7a2a"))
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(20, 70):.0f}" ry="{r.uniform(8, 22):.0f}" fill="{c}" opacity="0.85" transform="rotate({r.uniform(-30, 30):.0f} {x:.0f} {y:.0f})"/>')
    L.add(L.polvo(40, 0, 200, w, 1300, "#fff8d8", 2.4, 0.6, sem))
    return {}


def bg_selva(L, sem=1402):
    """Selva tropical húmeda: troncos, lianas, capas de verde con bruma y luz que entra desde arriba; suelo a y≈1450."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#cfe8c0"), (0.35, "#7aa86a"), (1, "#1e3a1a")), h=h))
    L.add(L.luz(560, 200, 420, 500, "#fffbe0", 0.8))
    for capa, (c, op, y0) in enumerate((("#5a8a4a", 0.5, 300), ("#3a6a32", 0.7, 500), ("#24502a", 0.9, 700))):
        for _ in range(7):
            x = r.uniform(-60, w + 60)
            wt = 30 + capa * 22
            L.add(f'<path d="M{x:.0f} {h} L{x + r.uniform(-20, 20):.0f} {y0 - 300}" stroke="{mix(c, "#2a1a10", 0.4)}" stroke-width="{wt}" opacity="{op}"/>')
        for _ in range(18):
            x, y = r.uniform(-80, w + 80), r.uniform(y0 - 340, y0 + 120)
            L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(90, 180):.0f}" ry="{r.uniform(50, 100):.0f}" fill="{c}" opacity="{op}"/>')
        L.add(L.bruma(y0 + 200, 260, "#e0f0d0", 0.35))
    for _ in range(6):   # lianas
        x = r.uniform(0, w)
        L.add(f'<path d="M{x:.0f} 0 Q{x + r.uniform(-120, 120):.0f} 500 {x + r.uniform(-60, 60):.0f} {r.uniform(700, 1100):.0f}" stroke="#2a4a1e" stroke-width="7" fill="none" opacity="0.8"/>')
    L.add(L.rect(L.lg((0, "#3a2a16"), (1, "#140c06")), y=1450, h=h - 1450))
    for _ in range(40):   # helechos y hojas del primer plano
        x = r.uniform(-60, w + 60)
        a = r.uniform(-60, 60)
        L.add(f'<ellipse cx="{x:.0f}" cy="{1450 + r.uniform(-20, 120):.0f}" rx="{r.uniform(60, 130):.0f}" ry="{r.uniform(14, 26):.0f}" fill="{r.choice(("#2e5a22", "#3e6e2a", "#1e4018"))}" transform="rotate({a:.0f} {x:.0f} 1460)"/>')
    L.add(L.polvo(50, 0, 0, w, 1400, "#fffbe0", 2.0, 0.55, sem))
    return {}


# =========================================================================== 03 · el dolor de cabeza del helado
CABEZA = ("M300 80 C420 40 600 50 680 150 C740 225 745 300 740 360 C738 395 760 430 790 470 C805 495 790 505 770 508 "
          "C772 530 778 548 770 566 C760 578 752 584 760 600 C768 622 758 642 745 652 C736 670 742 700 730 730 C716 770 660 790 600 790 "
          "L560 790 L540 920 L250 920 L260 760 C190 720 150 640 140 560 C110 520 100 430 120 330 C140 210 200 120 300 80 Z")


def cabeza_corte(n, lengua_arriba=False):
    """Cabeza en corte de perfil mirando a la derecha (900×960): cerebro, cráneo, fosas nasales, paladar marcado, lengua
    (abajo o apretada contra el paladar) y boca abierta. El paladar está en x≈480–700, y≈585; la frente en x≈650, y≈230."""
    z = Lz(n, 900, 960, **SALA)
    cl = z.clip(CABEZA)
    z(f'<path d="{CABEZA}" fill="{z.lin((0, 60), (0, 920), [(0, "#f0c6a4"), (1, "#c88e6a")])}"/>', f'<g clip-path="{cl}">')
    # cráneo y cerebro
    z(f'<path d="M180 470 C150 330 210 150 380 110 C530 80 660 130 705 260 C720 320 700 380 660 420 L520 450 L300 520 Z" fill="#f4ead8"/>',
      f'<path d="M205 450 C185 330 230 180 385 140 C520 112 640 150 675 265 C688 315 672 365 640 395 L510 425 L300 490 Z" fill="{z.rad((400, 260), 300, [(0, "#f6b8c4"), (0.7, "#e08898"), (1, "#b05a6a")])}"/>')
    r = random.Random(71)
    for _ in range(22):
        x, y = r.uniform(240, 640), r.uniform(170, 420)
        z(f'<path d="M{F(x)} {F(y)} q20 -18 40 0 t40 0" stroke="#b05468" stroke-width="5" fill="none" opacity="0.55"/>')
    # fosas nasales y senos
    z('<path d="M560 450 C640 440 720 450 760 480 L748 520 C700 515 620 520 560 535 Z" fill="#c87a6a"/>',
      '<path d="M580 470 Q660 462 730 485" stroke="#e8a090" stroke-width="5" fill="none"/>')
    # paladar (techo de la boca)
    z('<path d="M470 560 C540 545 640 545 700 560 L700 590 C640 578 540 580 470 600 Z" fill="#f4ead8"/>',
      '<path d="M470 600 C540 582 640 580 700 592" stroke="#e86a80" stroke-width="10" fill="none"/>')
    # boca y garganta
    z('<path d="M470 600 C560 590 660 590 760 600 L760 720 C660 725 560 720 470 700 L420 760 L380 920 L300 920 L330 740 C360 680 420 630 470 600 Z" fill="#5a1a22"/>')
    if lengua_arriba:
        z(f'<path d="M430 690 C470 620 560 595 640 598 C690 600 720 615 715 640 C700 680 600 700 520 715 C480 722 450 720 430 690 Z" fill="{z.rad((560, 630), 200, [(0, "#f2909a"), (1, "#c05868")])}"/>',
          '<path d="M520 612 C580 600 650 602 700 616" stroke="#ffd0d6" stroke-width="5" fill="none" opacity="0.7"/>')
    else:
        z(f'<path d="M430 720 C480 680 580 670 660 680 C710 686 735 700 728 720 C715 745 600 752 520 750 C480 748 450 740 430 720 Z" fill="{z.rad((560, 700), 200, [(0, "#f2909a"), (1, "#c05868")])}"/>',
          '<path d="M520 688 C580 680 650 682 700 692" stroke="#ffd0d6" stroke-width="5" fill="none" opacity="0.7"/>')
    # dientes y mandíbula
    z('<path d="M700 590 L760 596 L758 618 L702 612 Z" fill="#ffffff"/><path d="M700 720 L756 716 L754 738 L702 742 Z" fill="#ffffff"/>',
      '<path d="M470 740 C560 760 660 760 760 740 L760 790 C650 800 560 800 470 790 Z" fill="#f4ead8"/>')
    z('</g>', f'<path d="{CABEZA}" fill="none" stroke="#9a6248" stroke-width="5" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def escarcha(n="escarcha"):
    """Estallido de frío: cristales de hielo en estrella (700×700)."""
    z = Lz(n, 700, 700, **SOL)
    z(f'<circle cx="350" cy="350" r="330" fill="{z.rad((350, 350), 330, [(0, "#e8fbff", 0.85), (0.5, "#9ae0ff", 0.35), (1, "#5ab8ff", 0)])}"/>')
    r = random.Random(81)
    for k in range(12):
        a = math.radians(k * 30 + r.uniform(-6, 6))
        L = r.uniform(200, 300)
        x1, y1 = 350 + L * math.cos(a), 350 + L * math.sin(a)
        z(f'<path d="M350 350 L{F(x1)} {F(y1)}" stroke="#ffffff" stroke-width="{F(r.uniform(6, 12))}" stroke-linecap="round"/>')
        for t in (0.45, 0.7):
            bx, by = 350 + L * t * math.cos(a), 350 + L * t * math.sin(a)
            for sg in (-1, 1):
                b = a + sg * 0.7
                z(f'<path d="M{F(bx)} {F(by)} L{F(bx + 50 * math.cos(b))} {F(by + 50 * math.sin(b))}" stroke="#dff6ff" stroke-width="5" stroke-linecap="round"/>')
    z('<circle cx="350" cy="350" r="40" fill="#ffffff"/>')
    z.guardar(textura=False)
    return _a(n)


CHICA = _pj(nombre="chica_helado", fem=True, peinado="melena", pelo="#3a2216", top=mat("#2a9ad0", "#5ac0ec", "#14608a"), prenda="camiseta",
            manga="corta", edad=24, piel=PIEL2, iris="#3a2414")


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    marca = os.path.join(dirsvg, ".bancos_1209")
    if not os.path.exists(marca):   # piezas de los bancos del 2026-12-09 (rover, animales, laboratorio, Marte…), solo la primera vez
        for l in BANCOS:
            _carga("ilus_1209" + l, os.path.join(RAIZ, "lotes", f"2026-12-09-banco-{l}", "generadores", f"ilus_1209{l}.py")).generar(dirsvg)
        open(marca, "w").write("ok")
    ilus.OUT = dirsvg
    # 01
    bici_oxidada(); rover("rover_marte_a"); rover("rover_marte_b", True); roca_marte("roca_marte"); roca_marte("roca_agujero", True); corte_suelo()
    # 02
    hormiga("hormiga_a", 0); hormiga("hormiga_b", 1); hormiga_arriba(); trampa()
    for nombre, col in (("negra", ("#0e0c0c", "#2a2624", "#5a5450")), ("verde", ("#3a5a10", "#7aa82a", "#c8e070")), ("amarilla", ("#7a4a08", "#c8881a", "#f0c050"))):
        hormiga(f"hormiga_{nombre}_a", 0, col); hormiga(f"hormiga_{nombre}_b", 1, col); hormiga_arriba(f"hormiga_arriba_{nombre}", col)
    # 03
    cabeza_corte("cabeza_corte_a"); cabeza_corte("cabeza_corte_b", True); escarcha()
    _a(busto("chica_helado", CHICA, "sonrisa", luz=SALA))
    _a(busto("chica_dolor", CHICA, "agobio", luz=SALA))
    _a(busto("chica_alivio", CHICA, "feliz_ojos", luz=SALA))
    fondos = ((bg_suelo_macro, {}, "bg_suelo_macro"), (bg_selva, {}, "bg_selva"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9970 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
