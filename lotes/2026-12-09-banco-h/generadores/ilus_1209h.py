"""Ilustraciones del lote 2026-12-09-banco-h (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12)
y añade solo las piezas nuevas: 01 la basura de la Luna · 02 la tortuga que respira por la cola · 03 la señal Wow!.
Uso: python3 ilus_1209h.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, PIEL2, PIEL3, PIEL4, NINO  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T03 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T03)
T25 = T03.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
NOCHE = dict(luz=(-0.4, -0.9), rim="#9fc4ff")
LUNA = dict(luz=(-0.8, -0.5), rim="#ffffff")
AGUA = dict(luz=(-0.3, -0.95), rim="#bff4ff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


# =========================================================================== 01 · la basura de la Luna
def bolsa_residuos(n="bolsa_residuos", sem=1, ang=0):
    """Bolsa blanca de tela plastificada, cerrada con cordón (como las que dejaron los astronautas). 420×480, apoyo abajo."""
    w, h = 420, 480
    z = Lz(n, w, h, **LUNA)
    r = random.Random(sem)
    cuerpo = "M90 200 Q60 300 80 400 Q100 455 210 458 Q320 455 340 400 Q362 300 330 200 Q300 150 250 130 L170 130 Q120 150 90 200 Z"
    z(f'<ellipse cx="210" cy="462" rx="150" ry="14" fill="#000" opacity="0.35" filter="url(#blur8)"/>',
      f'<g transform="rotate({ang} 210 300)">',
      f'<path d="{cuerpo}" fill="{z.rad((150, 250), 300, [(0, "#ffffff"), (0.55, "#e6e4de"), (1, "#9e9a92")])}"/>')
    cl = z.clip(cuerpo)
    z(f'<g clip-path="{cl}">')
    for _ in range(9):   # arrugas
        x = r.uniform(100, 320)
        y = r.uniform(190, 420)
        z(f'<path d="M{F(x)} {F(y)} q{F(r.uniform(-30, 30))} {F(r.uniform(20, 50))} {F(r.uniform(-20, 20))} {F(r.uniform(40, 80))}" stroke="#a8a49c" stroke-width="{F(r.uniform(3, 6))}" fill="none" opacity="0.55"/>',
          f'<path d="M{F(x + 6)} {F(y)} q{F(r.uniform(-30, 30))} {F(r.uniform(20, 50))} {F(r.uniform(-20, 20))} {F(r.uniform(40, 80))}" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.6"/>')
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 130), (420, 460), [(0, "#ffffff", 0.0), (0.6, "#000", 0.0), (1, "#2a2620", 0.35)])}"/>',
      '<path d="M86 330 L336 330" stroke="#c9c4b8" stroke-width="10" opacity="0.6"/></g>')
    # cuello fruncido y cordón
    z('<path d="M170 130 Q180 90 160 60 Q210 75 260 60 Q240 90 250 130 Z" fill="#dcd8d0"/>',
      '<path d="M175 120 Q210 110 245 120" stroke="#7a7468" stroke-width="10" fill="none" stroke-linecap="round"/>',
      '<path d="M200 118 Q170 140 150 170 M222 118 Q260 140 270 175" stroke="#7a7468" stroke-width="6" fill="none" stroke-linecap="round"/>',
      '<path d="M182 70 L186 120 M210 66 L210 118 M238 70 L234 120" stroke="#b8b2a6" stroke-width="3"/>',
      '<path d="M100 230 Q90 320 110 400" stroke="#ffffff" stroke-width="12" fill="none" opacity="0.5" stroke-linecap="round"/>',
      '</g>')
    z.guardar(textura=True)
    return _a(n)


def bolsas_pila(n="bolsas_pila"):
    """Montón de bolsas blancas sobre polvo lunar (1000×520, apoyo abajo)."""
    w, h = 1000, 520
    z = Lz(n, w, h, **LUNA)
    z(f'<ellipse cx="500" cy="490" rx="470" ry="34" fill="#000" opacity="0.45" filter="url(#blur8)"/>',
      f'<ellipse cx="500" cy="480" rx="440" ry="26" fill="{z.rad((500, 480), 440, [(0, "#a8a6a0"), (1, "#6e6c68", 0)])}"/>')
    r = random.Random(7)
    pos = [(170, 400, 0.85, -14), (330, 420, 0.95, 8), (520, 410, 1.0, -4), (700, 420, 0.9, 12), (850, 405, 0.8, -10),
           (260, 300, 0.8, 18), (450, 290, 0.9, -12), (640, 300, 0.85, 6), (360, 190, 0.75, -8), (560, 185, 0.7, 14)]
    for i, (x, y, s, a) in enumerate(pos):
        cuerpo = "M-120 -60 Q-150 40 -120 110 Q-60 150 0 150 Q60 150 120 110 Q150 40 120 -60 Q80 -110 30 -120 L-30 -120 Q-80 -110 -120 -60 Z"
        g = z.rad((-50, -40), 220, [(0, "#ffffff"), (0.6, "#dedbd4"), (1, "#8e8a82")])
        z(f'<g transform="translate({x} {y}) rotate({a}) scale({s})">',
          f'<path d="{cuerpo}" fill="{g}"/>',
          '<path d="M-30 -120 Q-20 -150 -40 -170 Q0 -158 40 -170 Q20 -150 30 -120 Z" fill="#d6d2c8"/>',
          '<path d="M-28 -124 Q0 -132 28 -124" stroke="#7a7468" stroke-width="8" fill="none"/>',
          f'<path d="M{F(r.uniform(-80, -20))} -40 q20 60 0 130 M{F(r.uniform(20, 80))} -60 q-20 60 10 140" stroke="#a8a49c" stroke-width="5" fill="none" opacity="0.6"/>',
          '<path d="M-100 -40 Q-118 40 -96 100" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.55" stroke-linecap="round"/>',
          f'<path d="{cuerpo}" fill="#2a2620" opacity="{0.05 + 0.04 * (i % 3):.2f}"/>',
          '</g>')
    z.guardar(textura=True)
    return _a(n)


def _rueda(z, cx, cy, R):
    out = (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#3a3a3c"/>'
           f'<circle cx="{cx}" cy="{cy}" r="{R - 8}" fill="{z.rad((cx - 20, cy - 20), R, [(0, "#b8b8b4"), (0.7, "#7a7a76"), (1, "#4a4a48")])}"/>')
    for k in range(18):   # malla de alambre y galones de titanio
        a = math.radians(k * 20)
        out += f'<path d="M{F(cx + (R - 8) * math.cos(a))} {F(cy + (R - 8) * math.sin(a))} L{F(cx + R * 0.45 * math.cos(a + 0.2))} {F(cy + R * 0.45 * math.sin(a + 0.2))}" stroke="#d8d8d2" stroke-width="3" opacity="0.6"/>'
    for k in range(12):
        a = math.radians(k * 30)
        out += f'<rect x="{F(cx + (R - 4) * math.cos(a) - 7)}" y="{F(cy + (R - 4) * math.sin(a) - 4)}" width="14" height="8" fill="#2a2a2a" transform="rotate({k * 30 + 90} {F(cx + (R - 4) * math.cos(a))} {F(cy + (R - 4) * math.sin(a))})"/>'
    out += (f'<circle cx="{cx}" cy="{cy}" r="{R * 0.3}" fill="#5a5a58"/><circle cx="{cx}" cy="{cy}" r="{R * 0.16}" fill="#c8a040"/>'
            f'<path d="M{cx - R * 0.6} {cy - R * 0.55} Q{cx - R * 0.2} {cy - R * 0.85} {cx + R * 0.4} {cy - R * 0.7}" stroke="#ffffff" stroke-width="5" fill="none" opacity="0.5"/>')
    return out


def rover(n="rover"):
    """Coche lunar (vehículo de dos plazas genérico, sin marcas): ruedas de malla, guardabarros dorados, asientos, antena de paraguas
    y cámara. 1200×640, mira a la derecha, apoyo abajo (y≈620)."""
    w, h = 1200, 640
    z = Lz(n, w, h, **LUNA)
    z(f'<ellipse cx="600" cy="612" rx="520" ry="22" fill="#000" opacity="0.5" filter="url(#blur8)"/>')
    # chasis
    z(f'<path d="M150 430 L1060 430 L1080 470 L130 470 Z" fill="{z.lin((0, 430), (0, 470), [(0, "#c8c8c4"), (1, "#6a6a66")])}"/>',
      '<path d="M150 432 L1060 432" stroke="#ffffff" stroke-width="4" opacity="0.7"/>')
    # asientos y barras
    for x in (470, 640):
        z(f'<path d="M{x} 430 L{x} 330 Q{x} 310 {x + 20} 310 L{x + 110} 310 L{x + 110} 430" fill="none" stroke="#8a8a86" stroke-width="10"/>',
          f'<rect x="{x + 5}" y="390" width="105" height="34" rx="6" fill="#5a6a7a"/><rect x="{x + 5}" y="318" width="22" height="80" rx="6" fill="#5a6a7a"/>')
    # consola delantera, cámara y antena
    z('<rect x="860" y="330" width="90" height="100" rx="8" fill="#9a9a96"/><rect x="872" y="342" width="66" height="34" rx="4" fill="#2a2a2e"/>',
      '<circle cx="890" cy="400" r="7" fill="#e0a92e"/><circle cx="915" cy="400" r="7" fill="#c84a3a"/>',
      '<path d="M960 430 L980 250" stroke="#7a7a76" stroke-width="10"/><rect x="955" y="215" width="70" height="44" rx="6" fill="#d8d8d2"/><circle cx="1030" cy="237" r="14" fill="#2a2a2e"/>',
      '<path d="M820 430 L820 170" stroke="#7a7a76" stroke-width="9"/>',
      f'<path d="M700 160 Q820 60 940 160 Z" fill="{z.lin((700, 90), (940, 160), [(0, "#ffffff"), (1, "#a8a8a2")])}"/>',
      '<path d="M700 160 L940 160" stroke="#6a6a66" stroke-width="5"/><path d="M820 160 L820 90 M760 160 L790 98 M880 160 L850 98" stroke="#9a9a96" stroke-width="3"/>',
      '<rect x="180" y="380" width="240" height="50" rx="8" fill="#b8b8b2"/><rect x="190" y="388" width="100" height="34" rx="4" fill="#e8e4d8"/>',
      '<path d="M260 380 L240 300 L300 300" stroke="#8a8a86" stroke-width="8" fill="none"/>')
    # guardabarros dorados y ruedas
    for cx in (270, 940):
        z(f'<path d="M{cx - 125} 470 Q{cx - 120} 360 {cx} 355 Q{cx + 120} 360 {cx + 125} 470 Z" fill="{z.lin((cx - 125, 360), (cx + 125, 470), [(0, "#fff0b0"), (0.4, "#e0a92e"), (1, "#8a5a10")])}"/>',
          _rueda(z, cx, 515, 100),
          f'<path d="M{cx - 120} 465 Q{cx - 112} 372 {cx} 366" stroke="#fff6d0" stroke-width="5" fill="none" opacity="0.7"/>')
    z.guardar(textura=True)
    return _a(n)


def bandera_blanca(n="bandera_blanca"):
    """Mástil con travesaño y una bandera lisa, descolorida por el sol (sin dibujo). 520×800, apoyo abajo."""
    w, h = 520, 800
    z = Lz(n, w, h, **LUNA)
    z('<ellipse cx="90" cy="782" rx="60" ry="10" fill="#000" opacity="0.45" filter="url(#blur8)"/>',
      f'<rect x="80" y="40" width="18" height="745" fill="{z.lin((80, 0), (98, 0), [(0, "#ffffff"), (1, "#8a8a86")])}"/>',
      '<rect x="80" y="62" width="420" height="12" fill="#c8c8c4"/>')
    d = "M98 74 L498 74 L496 330 Q440 350 380 330 Q310 306 240 338 Q170 360 98 334 Z"
    z(f'<path d="{d}" fill="{z.lin((98, 74), (498, 340), [(0, "#fbfaf6"), (0.5, "#e8e6e0"), (1, "#c4c0b8")])}"/>')
    for x in (180, 290, 400):
        z(f'<path d="M{x} 80 Q{x - 20} 200 {x + 10} 330" stroke="#b0aca2" stroke-width="10" fill="none" opacity="0.45"/>',
          f'<path d="M{x + 14} 80 Q{x - 6} 200 {x + 24} 330" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def pelota_golf(n="pelota_golf"):
    z = Lz(n, 240, 240, **LUNA)
    z(f'<circle cx="120" cy="120" r="100" fill="{z.rad((85, 80), 130, [(0, "#ffffff"), (0.6, "#e6e6e2"), (1, "#8a8a86")])}"/>')
    r = random.Random(3)
    for k in range(70):   # hoyuelos
        a, rr = r.uniform(0, 2 * math.pi), 95 * math.sqrt(r.uniform(0, 1))
        x, y = 120 + rr * math.cos(a), 120 + rr * math.sin(a)
        f = 1 - (rr / 100) ** 2
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(7 * (0.5 + 0.5 * f))}" ry="{F(7 * (0.4 + 0.6 * f))}" fill="#b8b8b2" opacity="0.6" transform="rotate({F(math.degrees(a))} {F(x)} {F(y)})"/>')
    z('<ellipse cx="88" cy="78" rx="26" ry="16" fill="#ffffff" opacity="0.8"/>')
    z.guardar(textura=False)
    return _a(n)


def palo_golf(n="palo_golf"):
    """Palo de golf corto con la cabeza de hierro (220×900, empuñadura arriba, cabeza abajo a la derecha)."""
    z = Lz(n, 220, 900, **LUNA)
    z(f'<rect x="86" y="20" width="34" height="220" rx="14" fill="{z.lin((86, 0), (120, 0), [(0, "#4a4a4e"), (1, "#1a1a1e")])}"/>',
      f'<path d="M103 230 L118 800" stroke="{z.lin((0, 0), (20, 0), [(0, "#f0f0ec"), (1, "#8a8a86")])}" stroke-width="12" stroke-linecap="round"/>',
      f'<path d="M100 790 L200 800 Q214 830 196 870 L96 866 Q84 830 100 790 Z" fill="{z.lin((96, 790), (210, 870), [(0, "#ffffff"), (0.5, "#b8b8b4"), (1, "#5a5a58")])}"/>',
      '<path d="M110 810 L190 818 M108 828 L192 836 M106 846 L194 852" stroke="#7a7a76" stroke-width="3"/>')
    z.guardar(textura=True)
    return _a(n)


def roca_lunar(n="roca_lunar"):
    z = Lz(n, 360, 260, **LUNA)
    d = "M40 200 Q20 140 70 100 Q120 50 200 60 Q290 70 320 140 Q340 200 290 230 Q200 250 110 240 Q60 235 40 200 Z"
    z('<ellipse cx="180" cy="236" rx="150" ry="14" fill="#000" opacity="0.45" filter="url(#blur8)"/>',
      f'<path d="{d}" fill="{z.rad((140, 100), 220, [(0, "#b8b6b0"), (0.6, "#7a7874"), (1, "#3a3936")])}"/>')
    r = random.Random(9)
    for _ in range(26):
        z(f'<circle cx="{F(r.uniform(70, 300))}" cy="{F(r.uniform(90, 220))}" r="{F(r.uniform(2, 7))}" fill="{r.choice(("#4a4946", "#d8d6d0", "#5a5854"))}" opacity="0.7"/>')
    z('<path d="M80 110 Q130 70 200 72" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def foto_marco(n="foto_marco"):
    """Foto en funda de plástico: borde blanco con ventana TRANSPARENTE (620×760; ventana 60..560 × 60..600) y reflejo de la funda."""
    w, h = 620, 760
    z = Lz(n, w, h, **SOL)
    z(f'<path d="M0 0 H{w} V{h} H0 Z M60 60 V600 H560 V60 Z" fill="#f6f2e8" fill-rule="evenodd"/>',
      f'<path d="M0 0 H{w} V{h} H0 Z M60 60 V600 H560 V60 Z" fill="{z.lin((0, 0), (w, h), [(0, "#ffffff", 0.0), (1, "#8a8070", 0.35)])}" fill-rule="evenodd"/>',
      '<path d="M60 60 V600 H560 V60 Z" fill="none" stroke="#c8c0b0" stroke-width="3"/>',
      f'<path d="M0 0 L240 0 L0 300 Z" fill="#ffffff" opacity="0.35"/>',
      f'<path d="M380 {h} L{w} 420 L{w} 520 L470 {h} Z" fill="#ffffff" opacity="0.25"/>',
      f'<rect x="4" y="4" width="{w - 8}" height="{h - 8}" rx="10" fill="none" stroke="#ffffff" stroke-width="8" opacity="0.6"/>')
    z.guardar(textura=False)
    return _a(n)


def foto_fondo(n="foto_fondo"):
    """Fondo de la foto familiar: jardín soleado de los años setenta, colores cálidos (500×540)."""
    w, h = 500, 540
    z = Lz(n, w, h, **SOL)
    z(f'<rect width="{w}" height="{h}" fill="{z.lin((0, 0), (0, h), [(0, "#8ac0e0"), (0.5, "#cfe4e8"), (0.62, "#9ab86a"), (1, "#5a7a3a")])}"/>',
      '<ellipse cx="90" cy="300" rx="120" ry="90" fill="#5a7a4a"/><ellipse cx="420" cy="290" rx="130" ry="100" fill="#4e6e40"/>',
      '<rect x="0" y="330" width="500" height="30" fill="#e8dcc0" opacity="0.6"/>',
      f'<rect width="{w}" height="{h}" fill="#e8b060" opacity="0.18"/>')
    z.guardar(textura=True)
    return _a(n)


def mensaje_dorso(n="mensaje_dorso"):
    """El dorso de la foto con líneas manuscritas (ilegibles, dibujo propio) y una firma (620×760)."""
    w, h = 620, 760
    z = Lz(n, w, h, **SOL)
    z(f'<rect x="4" y="4" width="{w - 8}" height="{h - 8}" rx="10" fill="{z.lin((0, 0), (w, h), [(0, "#fbf8f0"), (1, "#ddd6c6")])}"/>')
    r = random.Random(12)
    y = 140
    for k in range(7):
        x = 70
        d = f"M{x} {y}"
        while x < 540 - (120 if k == 6 else 0):
            dx = r.uniform(14, 26)
            d += f" q{F(dx / 2)} {F(r.uniform(-16, 6))} {F(dx)} {F(r.uniform(-3, 3))}"
            x += dx
            if r.random() < 0.15:
                x += 18
                d += f" m18 0"
        z(f'<path d="{d}" stroke="#1e2a6a" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.85"/>')
        y += 70
    z('<path d="M330 660 q30 -50 60 -10 q20 30 50 -20 q30 -30 60 10" stroke="#1e2a6a" stroke-width="6" fill="none"/>',
      f'<path d="M0 0 L260 0 L0 280 Z" fill="#ffffff" opacity="0.3"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_luna_tierra(L, sem=1221):
    """Superficie de la Luna con la Tierra en el cielo negro: horizonte a y≈1150, regolito gris con cráteres y piedras."""
    w, h = L.w, L.h
    ys = 1150
    L.add(L.rect("#020306", h=ys + 20))
    r = random.Random(sem)
    for _ in range(160):
        L.add(f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, ys - 40):.0f}" r="{r.uniform(0.6, 2.2):.1f}" fill="#ffffff" opacity="{r.uniform(0.3, 0.9):.2f}"/>')
    L.add(L.luz(800, 520, 200, 200, "#5aa0ff", 0.35))
    L.add('<circle cx="800" cy="520" r="92" fill="#1e5aa8"/>',
          '<path d="M740 470 Q780 450 800 480 Q790 520 760 530 Q730 510 740 470 Z M820 540 Q860 520 870 560 Q850 590 820 580 Z" fill="#3e8a4a"/>',
          '<path d="M720 500 Q780 490 860 500 M730 560 Q800 548 880 556" stroke="#ffffff" stroke-width="7" fill="none" opacity="0.7"/>',
          '<path d="M800 428 A92 92 0 0 0 800 612 A60 92 0 0 1 800 428 Z" fill="#000" opacity="0.55"/>')
    L.add(f'<path d="M-20 {ys} Q200 {ys - 30} 420 {ys - 10} Q700 {ys - 40} 1100 {ys - 6} L1100 {h} L-20 {h} Z" fill="{L.lg((0, "#8a8884"), (0.4, "#5e5c58"), (1, "#2a2926"))}"/>')
    for _ in range(26):
        x, y = r.uniform(-40, w), r.uniform(ys + 20, h)
        rx = r.uniform(30, 130) * (0.5 + (y - ys) / (h - ys))
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.0f}" ry="{rx * 0.22:.0f}" fill="#3a3936" opacity="0.7"/>',
              f'<path d="M{x - rx:.0f} {y:.0f} A{rx:.0f} {rx * 0.22:.0f} 0 0 0 {x + rx:.0f} {y:.0f}" stroke="#b8b6b0" stroke-width="3" fill="none" opacity="0.6"/>')
    for _ in range(60):
        x, y = r.uniform(0, w), r.uniform(ys + 10, h)
        s = r.uniform(3, 12) * (0.5 + (y - ys) / (h - ys))
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{s:.1f}" ry="{s * 0.6:.1f}" fill="#a8a6a0"/><ellipse cx="{x + s * 0.4:.0f}" cy="{y + s * 0.5:.0f}" rx="{s:.1f}" ry="{s * 0.3:.1f}" fill="#000" opacity="0.4"/>')
    L.add(L.polvo(30, 0, ys, w, h, "#e8e6e0", 2.0, 0.4, sem))
    return {}


# =========================================================================== 02 · la tortuga del río Fitzroy
CAP = "M180 250 Q200 130 380 100 Q560 80 700 140 Q790 190 800 270 Q700 300 500 305 Q300 305 180 250 Z"


def _tortuga(z, fase=0, col=("#8a6a3e", "#5e4426", "#c49a62", "#3a2a18"), piel=("#7a6a4e", "#a8946c", "#4a3e2a"), corte=False):
    """Tortuga de río de perfil, nadando hacia la derecha (lienzo 1000×460). fase 0/1 = patas adelante/atrás."""
    cb, cs, cl, co = col
    pb, pl, ps = piel
    gpiel = z.lin((0, 220), (0, 340), [(0, pl), (0.5, pb), (1, ps)])
    s = 1 if fase == 0 else -1
    # patas traseras (al fondo), cola y cuello
    z(f'<path d="M260 280 Q{200 - 30 * s} {330 + 10 * s} {150 - 40 * s} {350 + 20 * s} Q{170 - 30 * s} {370 + 10 * s} 280 310 Z" fill="{ps}"/>',
      f'<path d="M640 280 Q{700 + 30 * s} {340 - 10 * s} {760 + 30 * s} {370 - 10 * s} Q{730 + 20 * s} {380} 610 300 Z" fill="{ps}"/>',
      f'<path d="M190 260 Q130 270 70 300 Q120 300 200 285 Z" fill="{gpiel}"/>',
      f'<path d="M760 230 Q850 210 900 220 Q960 230 965 255 Q955 280 900 282 Q840 285 770 285 Z" fill="{gpiel}"/>')
    # cabeza: hocico, ojo con anillo claro
    z('<ellipse cx="905" cy="250" rx="62" ry="40" fill="' + gpiel + '"/>',
      '<path d="M960 250 Q975 262 962 272" stroke="#3a2e1e" stroke-width="4" fill="none"/>',
      '<path d="M905 275 Q940 278 965 266" stroke="#3a2e1e" stroke-width="4" fill="none"/>',
      '<circle cx="925" cy="240" r="15" fill="#f4f0e4"/><circle cx="927" cy="240" r="9" fill="#1a1410"/><circle cx="923" cy="236" r="3.5" fill="#ffffff"/>',
      '<path d="M906 228 Q925 220 944 228" stroke="#4a3e2a" stroke-width="4" fill="none"/>')
    for k in range(10):   # motas del cuello
        z(f'<circle cx="{820 + k * 11}" cy="{262 + (k % 3) * 6}" r="4" fill="{ps}" opacity="0.6"/>')
    # plastrón y caparazón
    z(f'<path d="M190 260 Q450 330 790 268 Q700 310 500 312 Q300 312 190 260 Z" fill="#d8c08a"/>',
      f'<path d="{CAP}" fill="{z.rad((380, 130), 520, [(0, cl), (0.45, cb), (1, cs)])}"/>')
    cl_ = z.clip(CAP)
    z(f'<g clip-path="{cl_}">')
    for x0, x1 in ((180, 330), (330, 480), (480, 630), (630, 800)):   # escudos
        z(f'<path d="M{x0 + 20} 280 Q{(x0 + x1) / 2} 120 {x1 - 10} 280" stroke="{co}" stroke-width="5" fill="none" opacity="0.55"/>')
    for x in (300, 460, 620):
        z(f'<path d="M{x} 110 L{x + 10} 300" stroke="{co}" stroke-width="4" opacity="0.45"/>')
    z('<path d="M200 270 Q450 220 795 265" stroke="' + co + '" stroke-width="5" fill="none" opacity="0.5"/>',
      f'<path d="{CAP}" fill="{z.lin((0, 90), (0, 310), [(0, "#ffffff", 0.22), (0.4, "#ffffff", 0.0), (1, "#000", 0.35)])}"/></g>',
      '<path d="M240 190 Q380 110 560 112" stroke="#fff4d8" stroke-width="9" fill="none" opacity="0.5" stroke-linecap="round"/>')
    # patas delanteras (aleta) delante
    z(f'<path d="M700 280 Q{760 + 60 * s} {330 + 30 * s} {800 + 70 * s} {370 + 40 * s} Q{770 + 40 * s} {395 + 20 * s} 690 315 Z" fill="{gpiel}"/>',
      f'<path d="M300 285 Q{250 - 40 * s} {340 + 10 * s} {210 - 50 * s} {380 + 10 * s} Q{240 - 40 * s} {395} 320 312 Z" fill="{gpiel}"/>')
    if corte:
        # cloaca (bajo la cola) y dos bolsas (bursas) dentro, en sección
        z('<circle cx="190" cy="282" r="10" fill="#3a1a14"/>',
          f'<path d="{CAP}" fill="#000" opacity="0.15"/>',
          f'<path d="{CAP}" fill="#2a1410" opacity="0.25"/>',
          f'<ellipse cx="320" cy="200" rx="80" ry="40" fill="{z.rad((300, 185), 90, [(0, "#ffb0a0"), (0.6, "#e06a60"), (1, "#a03a34")])}" stroke="#7a2a24" stroke-width="5"/>',
          f'<ellipse cx="350" cy="252" rx="66" ry="28" fill="{z.rad((330, 242), 76, [(0, "#ffb0a0"), (0.6, "#e06a60"), (1, "#a03a34")])}" stroke="#7a2a24" stroke-width="5"/>',
          '<path d="M196 280 Q230 250 252 222 M196 282 Q250 272 290 258" stroke="#a03a34" stroke-width="12" fill="none" stroke-linecap="round"/>')
        r = random.Random(4)
        for cx, cy, rx, ry in ((320, 200, 80, 40), (350, 252, 66, 28)):
            for _ in range(22):
                a, rr = r.uniform(0, 2 * math.pi), math.sqrt(r.uniform(0, 0.8))
                x, y = cx + rx * rr * math.cos(a), cy + ry * rr * math.sin(a)
                z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(3, 6))}" fill="#ffd8cc" opacity="0.8"/>')


def tortuga(n, fase=0, **k):
    z = Lz(n, 1000, 460, **AGUA)
    _tortuga(z, fase, **k)
    z.guardar(textura=True)
    return _a(n)


def papilas(n="papilas"):
    """Primer plano del interior de una bursa: pared rosada llena de papilas como dedos, con capilares rojos dentro (1000×800)."""
    w, h = 1000, 800
    z = Lz(n, w, h, **AGUA)
    z(f'<rect width="{w}" height="{h}" rx="60" fill="{z.rad((500, 300), 700, [(0, "#ffc8b8"), (0.6, "#d86a5e"), (1, "#6a1e1a")])}"/>')
    r = random.Random(21)
    for fila, (y0, esc) in enumerate(((760, 1.2), (640, 1.0), (520, 0.85), (420, 0.7))):
        x = -20 + fila * 30
        while x < w + 40:
            alto = r.uniform(200, 300) * esc
            an = r.uniform(46, 64) * esc
            d = (f"M{F(x - an / 2)} {F(y0)} C{F(x - an / 2 - 8)} {F(y0 - alto * 0.5)} {F(x - an * 0.6)} {F(y0 - alto)} {F(x)} {F(y0 - alto)} "
                 f"C{F(x + an * 0.6)} {F(y0 - alto)} {F(x + an / 2 + 8)} {F(y0 - alto * 0.5)} {F(x + an / 2)} {F(y0)} Z")
            z(f'<path d="{d}" fill="{z.lin((x - an / 2, 0), (x + an / 2, 0), [(0, "#c8504a"), (0.4, "#ffb4a4"), (1, "#a8322e")])}"/>',
              f'<path d="M{F(x - 4)} {F(y0 - 10)} Q{F(x - 10)} {F(y0 - alto * 0.5)} {F(x)} {F(y0 - alto * 0.9)}" stroke="#b01e22" stroke-width="{F(4 * esc)}" fill="none" opacity="0.8"/>',
              f'<path d="M{F(x + 6)} {F(y0 - 10)} Q{F(x + 12)} {F(y0 - alto * 0.5)} {F(x + 2)} {F(y0 - alto * 0.88)}" stroke="#4a5ad0" stroke-width="{F(3 * esc)}" fill="none" opacity="0.6"/>',
              f'<ellipse cx="{F(x - an * 0.15)}" cy="{F(y0 - alto * 0.75)}" rx="{F(an * 0.14)}" ry="{F(alto * 0.12)}" fill="#ffffff" opacity="0.55"/>')
            x += an * 1.25
    z(f'<rect width="{w}" height="{h}" rx="60" fill="{z.rad((500, 400), 650, [(0.6, "#000", 0), (1, "#2a0806", 0.7)])}"/>')
    z.guardar(textura=True)
    return _a(n)


def mapa_australia(n="mapa_australia"):
    """Silueta sencilla de Australia (sin texto) con un río marcado en el este (900×760). El punto del río está en (735, 330)."""
    w, h = 900, 760
    z = Lz(n, w, h, **SOL)
    d = ("M120 300 Q150 240 230 220 Q280 160 360 170 Q400 120 460 140 Q500 90 540 120 L600 150 Q630 90 660 60 Q690 120 700 170 "
         "Q740 220 770 260 Q820 300 830 360 Q850 430 810 500 Q770 560 720 600 Q660 640 600 620 Q560 580 520 590 Q470 540 430 530 "
         "Q380 500 320 520 Q240 540 180 560 Q130 520 110 460 Q90 380 120 300 Z")
    z(f'<path d="{d}" fill="#000" opacity="0.3" transform="translate(10 16)" filter="url(#blur8)"/>',
      f'<path d="{d}" fill="{z.rad((400, 300), 600, [(0, "#e8b070"), (0.6, "#c8803e"), (1, "#8a4e22")])}"/>',
      '<path d="M640 700 Q660 680 690 690 Q700 720 670 735 Q640 730 640 700 Z" fill="#c8803e"/>',
      f'<path d="{d}" fill="none" stroke="#fff0d0" stroke-width="5" opacity="0.6"/>',
      '<path d="M660 380 Q700 360 720 340 Q740 330 790 330" stroke="#2a8ad0" stroke-width="9" fill="none" stroke-linecap="round"/>',
      '<path d="M680 420 Q700 380 720 345" stroke="#2a8ad0" stroke-width="6" fill="none" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def presa(n="presa"):
    """Presa de hormigón que corta el río (1080×620; el agua quieta arriba, abajo el cauce casi seco)."""
    w, h = 1080, 620
    z = Lz(n, w, h, **SOL)
    z(f'<path d="M0 120 L1080 120 L1080 230 L0 230 Z" fill="{z.lin((0, 120), (0, 230), [(0, "#4a7a8a"), (1, "#2a4a5a")])}"/>',
      f'<path d="M0 220 L1080 220 L1040 520 L40 520 Z" fill="{z.lin((0, 220), (0, 520), [(0, "#d8d4c8"), (0.5, "#b8b2a4"), (1, "#7a7468")])}"/>')
    for x in range(80, 1040, 120):
        z(f'<path d="M{x} 222 L{x - 4} 518" stroke="#8a8476" stroke-width="4" opacity="0.6"/>')
    z('<rect x="0" y="206" width="1080" height="22" fill="#e8e4d8"/>',
      f'<path d="M40 520 L1040 520 L1080 620 L0 620 Z" fill="{z.lin((0, 520), (0, 620), [(0, "#8a7a5a"), (1, "#5a4a32")])}"/>',
      '<path d="M480 540 Q540 560 600 545 Q560 580 500 575 Z" fill="#5a7a7a" opacity="0.7"/>',
      '<path d="M60 240 L60 500" stroke="#ffffff" stroke-width="8" opacity="0.35"/>')
    z.guardar(textura=True)
    return _a(n)


BUCEO = _pj(nombre="buceo", fem=True, peinado="coleta", pelo="#2a1a10", top=mat("#2a7f9e", "#5fb3cf", "#174a5e"), prenda="camiseta", manga="corta",
            pant=mat("#2e3440"), edad=26, piel=PIEL2, iris="#3a2a1a")


def bg_rio_fondo(L, sem=1231):
    """Bajo el agua de un río: superficie con luz arriba, rayos, gravilla y arena abajo, troncos y plantas; suelo a y≈1500."""
    w, h = L.w, L.h
    ys = 1500
    L.add(L.rect(L.lg((0, "#7ac8c0"), (0.25, "#2e8a8a"), (0.7, "#155a5e"), (1, "#0a2e32"))))
    r = random.Random(sem)
    L.add('<path d="M-20 70 Q140 40 300 70 Q460 100 620 66 Q800 36 1100 70 L1100 0 L-20 0 Z" fill="#c8f0e8" opacity="0.6"/>')
    for _ in range(9):   # rayos de sol
        x = r.uniform(0, w)
        L.add(f'<path d="M{x:.0f} 60 L{x - 140:.0f} 1500 L{x - 40:.0f} 1500 L{x + 40:.0f} 60 Z" fill="#dffff6" opacity="{r.uniform(0.05, 0.12):.2f}"/>')
    L.add(L.bruma(900, 400, "#3a9a92", 0.35))
    # orilla lejana borrosa
    L.add(f'<path d="M-20 1200 Q300 1150 600 1190 Q850 1160 1100 1200 L1100 {ys} L-20 {ys} Z" fill="#2a5a4a" opacity="0.6"/>')
    L.add(f'<path d="M-20 {ys} Q300 {ys - 40} 600 {ys - 10} Q850 {ys - 40} 1100 {ys} L1100 {h} L-20 {h} Z" fill="{L.lg((0, "#b89a6a"), (0.4, "#7a6440"), (1, "#3a3020"))}"/>')
    for _ in range(140):
        x, y = r.uniform(-20, w), r.uniform(ys - 10, h)
        s = r.uniform(4, 16) * (0.5 + (y - ys) / (h - ys))
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{s:.1f}" ry="{s * 0.6:.1f}" fill="{r.choice(("#c8b088", "#8a7454", "#a89070", "#5e4e36"))}"/>')
    # tronco sumergido y plantas
    L.add('<path d="M-40 1420 Q300 1380 560 1440 L560 1490 Q300 1440 -40 1480 Z" fill="#3a2a1a"/>',
          '<path d="M-40 1424 Q300 1384 560 1444" stroke="#6a4e30" stroke-width="6" fill="none"/>')
    for x in (700, 760, 980, 120, 860):
        for k in range(5):
            L.add(f'<path d="M{x + k * 8} {ys + 10} Q{x + k * 8 + r.uniform(-50, 50):.0f} {ys - 150:.0f} {x + k * 12 + r.uniform(-30, 60):.0f} {ys - r.uniform(220, 380):.0f}" '
                  f'stroke="#3a7a3a" stroke-width="8" fill="none" stroke-linecap="round" opacity="0.85"/>')
    L.add(L.oscuridad(540, 960, 900, 1300, "#03181a", 0.6, 0.0, 0.35))
    return {}


def bg_rio_orilla(L, sem=1232):
    """Río australiano visto desde la orilla: cielo azul, eucaliptos, barrancos rojizos y agua verde que corre (línea del agua y≈1240)."""
    w, h = L.w, L.h
    yw = 1240
    L.add(L.rect(L.lg((0, "#3a8ad8"), (0.5, "#9ad0f0"), (1, "#e8f2f0")), h=yw))
    L.add(L.luz(820, 300, 360, 360, "#fff6d8", 0.8))
    r = random.Random(sem)
    L.add(f'<path d="M-20 {yw} L-20 860 Q160 820 320 880 Q480 830 640 870 Q820 820 1100 860 L1100 {yw} Z" fill="#b8643a"/>',
          f'<path d="M-20 {yw} L-20 960 Q300 920 600 960 Q860 930 1100 960 L1100 {yw} Z" fill="#9a4e2a"/>')
    for x in (80, 260, 520, 760, 960):   # eucaliptos
        hgt = r.uniform(300, 460)
        L.add(f'<path d="M{x} 900 Q{x + 14} {900 - hgt * 0.6:.0f} {x - 10} {900 - hgt:.0f}" stroke="#e8e0d0" stroke-width="30" fill="none"/>',
              f'<path d="M{x + 8} 900 Q{x + 22} {900 - hgt * 0.6:.0f} {x - 2} {900 - hgt:.0f}" stroke="#a8a090" stroke-width="10" fill="none" opacity="0.6"/>',
              f'<path d="M{x - 4} {900 - hgt * 0.7:.0f} L{x - 70} {900 - hgt * 0.9:.0f} M{x + 4} {900 - hgt * 0.8:.0f} L{x + 80} {900 - hgt * 1.0:.0f}" stroke="#e8e0d0" stroke-width="12"/>')
        for _ in range(14):
            cx, cy = x + r.uniform(-150, 150), 900 - hgt + r.uniform(-90, 110)
            L.add(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{r.uniform(60, 120):.0f}" ry="{r.uniform(40, 70):.0f}" fill="{r.choice(("#5a7a4a", "#4a6a3e", "#7a9468", "#6a8a5a"))}" opacity="0.92"/>')
    L.add(L.bruma(880, 160, "#f0f6f0", 0.4))
    L.add(L.rect(L.lg((0, "#5a8a6a"), (0.5, "#2e6a5a"), (1, "#123a32")), y=yw, h=h - yw))
    for _ in range(70):
        x, y = r.uniform(-40, w), r.uniform(yw + 10, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} q40 -8 80 0" stroke="#c8f0e0" stroke-width="3" fill="none" opacity="{r.uniform(0.2, 0.6):.2f}"/>')
    return {}


# =========================================================================== 03 · la señal Wow!
def big_ear(n="big_ear"):
    """Radiotelescopio de reflector plano y reflector curvo (genérico): suelo de aluminio entre un reflector plano inclinado
    (izquierda) y una pared curva (derecha), con la caseta de las bocinas en medio. 1600×700, apoyo abajo."""
    w, h = 1600, 700
    z = Lz(n, w, h, **NOCHE)
    z(f'<path d="M80 600 L1520 600 L1380 430 L240 430 Z" fill="{z.lin((0, 430), (0, 600), [(0, "#8a9ab0"), (0.6, "#c8d4e0"), (1, "#5a6a80")])}"/>')
    for k in range(14):
        x0, x1 = 240 + k * 81.5, 80 + k * 103
        z(f'<path d="M{F(x0)} 430 L{F(x1)} 600" stroke="#5a6a80" stroke-width="2" opacity="0.6"/>')
    for y in (470, 520, 565):
        z(f'<path d="M{F(240 - (y - 430) * 0.94)} {y} L{F(1380 + (y - 430) * 0.82)} {y}" stroke="#ffffff" stroke-width="2" opacity="0.3"/>')
    # reflector plano inclinado (izquierda): rejilla sobre una estructura
    z(f'<path d="M60 600 L240 430 L240 40 L60 140 Z" fill="{z.lin((60, 0), (240, 0), [(0, "#3a4a60"), (1, "#7a8aa0")])}"/>')
    for k in range(1, 12):
        y0 = 140 + (600 - 140) * k / 12
        y1 = 40 + (430 - 40) * k / 12
        z(f'<path d="M60 {F(y0)} L240 {F(y1)}" stroke="#a8b8cc" stroke-width="2" opacity="0.6"/>')
    for k in range(1, 6):
        x = 60 + 36 * k
        z(f'<path d="M{x} {F(140 - 20 * k)} L{x} {F(600 - 34 * k)}" stroke="#2a3446" stroke-width="5"/>')
    # pared curva (derecha), como un trozo de parábola
    z(f'<path d="M1380 430 Q1470 220 1440 20 L1570 0 Q1600 300 1520 600 Z" fill="{z.lin((1380, 0), (1560, 0), [(0, "#9aaac0"), (1, "#3a4a60")])}"/>')
    for k in range(1, 9):
        t = k / 9
        z(f'<path d="M{F(1380 + 60 * t)} {F(430 - 340 * t)} Q{F(1470 + 40 * t)} {F(300 - 230 * t)} {F(1520 + 40 * t)} {F(600 - 540 * t)}" stroke="#cfdcea" stroke-width="2" fill="none" opacity="0.5"/>')
    # caseta con bocinas
    z('<rect x="740" y="470" width="120" height="70" fill="#d8d4c8"/><path d="M740 470 L800 440 L860 470 Z" fill="#8a3a2a"/>',
      '<path d="M770 470 L760 420 L790 420 Z M830 470 L820 420 L850 420 Z" fill="#e0e4e8"/>',
      '<rect x="785" y="500" width="30" height="40" fill="#5a4a3a"/><rect x="750" y="485" width="22" height="16" fill="#ffd27a"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_campo_noche(L, sem=1241):
    """Campo llano de noche (Medio Oeste): cielo estrellado con la Vía Láctea, árboles lejanos y hierba; horizonte a y≈1250."""
    w, h = L.w, L.h
    yh = 1250
    L.add(L.rect(L.lg((0, "#03040e"), (0.6, "#0c1438"), (1, "#24306a")), h=yh + 10))
    r = random.Random(sem)
    L.add(L.luz(400, 500, 260, 900, "#8a7ac8", 0.25, rot=-25))
    L.add(L.luz(420, 520, 120, 700, "#ffe8d0", 0.15, rot=-25))
    for _ in range(260):
        L.add(f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, yh - 40):.0f}" r="{r.uniform(0.6, 2.6):.1f}" fill="#ffffff" opacity="{r.uniform(0.3, 0.95):.2f}"/>')
    x = -20
    d = f"M-20 {yh}"
    while x < w + 40:
        d += f" Q{x + 30:.0f} {yh - r.uniform(40, 110):.0f} {x + 60:.0f} {yh - r.uniform(10, 40):.0f}"
        x += 60
    L.add(f'<path d="{d} L1100 {yh + 20} L-20 {yh + 20} Z" fill="#0a1020"/>')
    L.add(L.rect(L.lg((0, "#14203a"), (0.5, "#0c1426"), (1, "#05080e")), y=yh, h=h - yh))
    for _ in range(120):
        x, y = r.uniform(0, w), r.uniform(yh + 20, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(-6, 6):.0f} -{r.uniform(10, 30):.0f}" stroke="#2a3a5a" stroke-width="3" opacity="0.7"/>')
    return {}


SIMB = "123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def hoja_impresa(n="hoja_impresa", largo=1700):
    """Papel continuo de impresora (dibujo propio, no copia): bandas verdes, agujeros de arrastre en los bordes y columnas de
    caracteres; en la columna 3 (x≈300), de y=700 a y=1000, se lee 6 E Q U J 5 en vertical. 760×largo."""
    w, h = 760, largo
    z = Lz(n, w, h, **SALA)
    z(f'<rect width="{w}" height="{h}" fill="#f6f4ec"/>')
    for y in range(0, h, 120):
        z(f'<rect x="70" y="{y}" width="{w - 140}" height="60" fill="#d8ecd4" opacity="0.8"/>')
    for x in (35, w - 35):
        for y in range(25, h, 50):
            z(f'<circle cx="{x}" cy="{y}" r="11" fill="#c8c4b8"/>')
    z(f'<path d="M70 0 V{h} M{w - 70} 0 V{h}" stroke="#c8c4b8" stroke-width="2" stroke-dasharray="6 6"/>')
    r = random.Random(77)
    cols = [130, 190, 300, 360, 420, 480, 540, 600]
    for fila, y in enumerate(range(80, h - 20, 50)):
        for c, x in enumerate(cols):
            if c == 2 and 700 <= y <= 1000:
                ch = "6EQUJ5"[(y - 700) // 50] if (y - 700) // 50 < 6 else " "
            else:
                ch = r.choice("1111112   1 21 13 ") if r.random() < 0.85 else " "
            if ch.strip():
                z(f'<text x="{x}" y="{y + 16}" font-family="DejaVu Sans Mono, monospace" font-size="38" fill="#2a2a34" text-anchor="middle">{ch}</text>')
    z.guardar(textura=True)
    return _a(n)


def wow_tinta(n="wow_tinta"):
    """«Wow!» escrito a mano con tinta roja (dibujo propio con trazos, 520×240)."""
    z = Lz(n, 520, 240, **SALA)
    s = 'stroke="#d0201e" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    z(f'<path d="M30 50 Q50 150 70 190 Q90 120 110 90 Q130 140 150 190 Q175 120 190 40" {s}/>',
      f'<path d="M260 120 Q225 120 222 160 Q222 195 255 195 Q288 192 288 158 Q286 120 260 120" {s}/>',
      f'<path d="M310 120 Q322 170 335 195 Q350 150 362 128 Q376 165 390 195 Q404 160 420 118" {s}/>',
      f'<path d="M470 30 Q466 100 462 150" {s}/><circle cx="460" cy="196" r="11" fill="#d0201e"/>')
    z.guardar(textura=False)
    return _a(n)


def impresora(n="impresora"):
    """Impresora de líneas de los años setenta (genérica, sin marcas): caja beige con tapa ahumada y ranura de salida (900×560)."""
    w, h = 900, 560
    z = Lz(n, w, h, **SALA)
    z('<ellipse cx="450" cy="540" rx="420" ry="18" fill="#000" opacity="0.4" filter="url(#blur8)"/>',
      f'<path d="M60 220 L840 220 L860 530 L40 530 Z" fill="{z.lin((0, 220), (0, 530), [(0, "#e8dcc0"), (1, "#a8987a")])}"/>',
      f'<path d="M90 90 L810 90 L840 220 L60 220 Z" fill="{z.lin((0, 90), (0, 220), [(0, "#5a5a62"), (1, "#2a2a32")])}" opacity="0.92"/>',
      '<path d="M100 100 L400 100 L380 210 L80 210 Z" fill="#ffffff" opacity="0.12"/>',
      '<rect x="120" y="205" width="660" height="18" fill="#141418"/>',
      '<rect x="640" y="300" width="160" height="80" rx="8" fill="#cbbd9e"/><circle cx="670" cy="340" r="12" fill="#3ac06a"/><circle cx="710" cy="340" r="12" fill="#e0a92e"/>',
      '<rect x="760" y="325" width="26" height="30" rx="4" fill="#8a7a5a"/>',
      '<path d="M60 230 L840 230" stroke="#ffffff" stroke-width="5" opacity="0.6"/>',
      '<rect x="80" y="420" width="740" height="12" fill="#8a7a5a" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def sagitario(n="sagitario"):
    """Estrellas de una constelación con forma de tetera (dibujo propio, sin nombres) unidas con líneas (900×700)."""
    w, h = 900, 700
    z = Lz(n, w, h, **NOCHE)
    pts = [(160, 420), (300, 300), (420, 350), (430, 500), (300, 540), (560, 230), (640, 330), (760, 260), (700, 460), (560, 470)]
    lineas = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (2, 5), (5, 6), (6, 7), (6, 9), (9, 3), (9, 8), (8, 7), (2, 9)]
    for a, b in lineas:
        z(f'<path d="M{pts[a][0]} {pts[a][1]} L{pts[b][0]} {pts[b][1]}" stroke="#9ad8ff" stroke-width="4" opacity="0.55"/>')
    for i, (x, y) in enumerate(pts):
        rr = 14 if i % 3 == 0 else 10
        z(f'<circle cx="{x}" cy="{y}" r="{rr * 3}" fill="{z.rad((x, y), rr * 3, [(0, "#cfeaff", 0.7), (1, "#cfeaff", 0)])}"/>',
          f'<circle cx="{x}" cy="{y}" r="{rr * 0.6}" fill="#ffffff"/>')
    z.guardar(textura=False)
    return _a(n)


def nube_hidrogeno(n="nube_hidrogeno", encendida=False):
    """Nube fría de gas en el espacio (950×700); `encendida` = brilla de golpe con un núcleo intenso."""
    w, h = 950, 700
    z = Lz(n, w, h, **NOCHE)
    r = random.Random(31)
    base = ("#5a3a9a", "#3a5ab8", "#7a4ab0") if not encendida else ("#c050ff", "#40c8ff", "#ff60d0")
    z('<g filter="url(#blur20)">')
    for _ in range(26):
        x, y = r.uniform(180, 770), r.uniform(170, 530)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(80, 200))}" ry="{F(r.uniform(50, 130))}" fill="{r.choice(base)}" opacity="{r.uniform(0.15, 0.35) * (1.6 if encendida else 1):.2f}"/>')
    z('</g>')
    if encendida:
        z(f'<ellipse cx="475" cy="350" rx="260" ry="170" fill="{z.rad((475, 350), 260, [(0, "#ffffff", 0.95), (0.3, "#c8f4ff", 0.7), (1, "#c050ff", 0)])}"/>')
    for _ in range(40):
        z(f'<circle cx="{F(r.uniform(100, 850))}" cy="{F(r.uniform(80, 620))}" r="{F(r.uniform(1, 3))}" fill="#ffffff" opacity="{r.uniform(0.3, 0.8):.2f}"/>')
    z.guardar(textura=False)
    return _a(n)


def magnetar(n="magnetar"):
    """Estrella muerta pequeña y muy brillante con sus líneas de campo y dos haces (700×700)."""
    w, h = 700, 700
    z = Lz(n, w, h, **NOCHE)
    for k in range(1, 6):
        rx = 60 + k * 45
        z(f'<ellipse cx="{350 - rx}" cy="350" rx="{rx}" ry="{rx * 0.6}" fill="none" stroke="#7ad8ff" stroke-width="3" opacity="{0.5 - k * 0.06:.2f}"/>',
          f'<ellipse cx="{350 + rx}" cy="350" rx="{rx}" ry="{rx * 0.6}" fill="none" stroke="#7ad8ff" stroke-width="3" opacity="{0.5 - k * 0.06:.2f}"/>')
    z(f'<path d="M335 340 L250 0 L450 0 L365 340 Z" fill="{z.lin((0, 340), (0, 0), [(0, "#ffffff", 0.9), (1, "#ff60d0", 0)])}"/>',
      f'<path d="M335 360 L250 700 L450 700 L365 360 Z" fill="{z.lin((0, 360), (0, 700), [(0, "#ffffff", 0.9), (1, "#ff60d0", 0)])}"/>',
      f'<circle cx="350" cy="350" r="120" fill="{z.rad((350, 350), 120, [(0, "#ffffff", 1), (0.25, "#c8f0ff", 0.8), (1, "#40a0ff", 0)])}"/>',
      '<circle cx="350" cy="350" r="26" fill="#ffffff"/>')
    z.guardar(textura=False)
    return _a(n)


def antena(n="antena"):
    """Antena parabólica grande de radioastronomía (genérica), apuntando arriba a la izquierda (760×900, apoyo abajo)."""
    w, h = 760, 900
    z = Lz(n, w, h, **NOCHE)
    z('<ellipse cx="380" cy="880" rx="220" ry="16" fill="#000" opacity="0.5" filter="url(#blur8)"/>',
      f'<path d="M300 880 L340 520 L420 520 L460 880 Z" fill="{z.lin((300, 0), (460, 0), [(0, "#c8ccd4"), (1, "#6a7080")])}"/>',
      '<rect x="320" y="470" width="120" height="70" rx="10" fill="#9aa0ac"/>',
      '<g transform="rotate(-35 380 420)">',
      f'<path d="M80 420 Q380 600 680 420 Q380 520 80 420 Z" fill="{z.lin((0, 420), (0, 560), [(0, "#f0f2f6"), (1, "#9aa0ac")])}"/>',
      f'<path d="M80 420 Q380 520 680 420 Q380 470 80 420 Z" fill="{z.lin((80, 0), (680, 0), [(0, "#ffffff"), (1, "#c8ccd4")])}"/>',
      '<path d="M380 470 L380 160 M200 445 L380 160 M560 445 L380 160" stroke="#8a90a0" stroke-width="7"/>',
      '<rect x="360" y="130" width="40" height="50" rx="6" fill="#d8dce4"/>',
      '</g>')
    z.guardar(textura=True)
    return _a(n)


def pantalla_pico(n, pico=False):
    """Monitor antiguo de fósforo verde con una línea de ruido; con `pico`, una aguja enorme en el centro (760×600)."""
    w, h = 760, 600
    z = Lz(n, w, h, **SALA)
    z('<ellipse cx="380" cy="585" rx="300" ry="14" fill="#000" opacity="0.4" filter="url(#blur8)"/>',
      f'<rect x="20" y="20" width="720" height="540" rx="40" fill="{z.lin((0, 20), (0, 560), [(0, "#d8ccae"), (1, "#8a7a5a")])}"/>',
      f'<rect x="70" y="70" width="620" height="420" rx="40" fill="{z.rad((380, 280), 380, [(0, "#0e3a1e"), (1, "#020a06")])}"/>')
    r = random.Random(5)
    pts, x = [], 90
    while x <= 670:
        y = 400 + r.uniform(-12, 12)
        if pico and 340 < x < 420:
            y = 400 - 280 * math.exp(-((x - 380) / 18) ** 2)
        pts.append((x, y))
        x += 6
    d = "M" + " L".join(f"{F(a)} {F(b)}" for a, b in pts)
    z(f'<path d="{d}" stroke="#5dff8a" stroke-width="12" fill="none" opacity="0.25"/>',
      f'<path d="{d}" stroke="#b8ffc8" stroke-width="4" fill="none"/>',
      '<path d="M70 120 Q380 60 690 120 L690 70 L70 70 Z" fill="#ffffff" opacity="0.06"/>')
    z.guardar(textura=True)
    return _a(n)


def atomo_h(n="atomo_h"):
    """Átomo de hidrógeno: un protón y un electrón en su órbita (600×600)."""
    z = Lz(n, 600, 600, **NOCHE)
    z('<ellipse cx="300" cy="300" rx="250" ry="110" fill="none" stroke="#7ad8ff" stroke-width="6" opacity="0.8" transform="rotate(-25 300 300)"/>',
      f'<circle cx="300" cy="300" r="70" fill="{z.rad((280, 280), 80, [(0, "#ffb0a0"), (0.6, "#e04a3a"), (1, "#8a1a14")])}"/>',
      '<circle cx="280" cy="278" r="18" fill="#ffffff" opacity="0.6"/>',
      f'<circle cx="527" cy="195" r="30" fill="{z.rad((520, 188), 34, [(0, "#d8f4ff"), (0.6, "#40a0ff"), (1, "#1a4a8a")])}"/>')
    z.guardar(textura=False)
    return _a(n)


ASTR77 = _pj(nombre="astr77", peinado="peinado60", pelo="#5a3a22", top=mat("#c8a86a", "#e8cc90", "#8a6a3a"), prenda="camisa",
             pant=mat("#4a3a2a"), calzado="zapato", bota=mat("#2a1d14"), edad=37, piel=dict(b="#e6b593", s="#b47c5a", l="#f6d0b0"), iris="#4a5a6a")
PADRE = _pj(nombre="padre", peinado="corto", pelo="#3a2a1e", top=mat("#2f6fb0", "#5f9fe0", "#173a60"), prenda="camisa", pant=mat("#4a4e58"),
            calzado="zapato", bota=mat("#2a1d14"), edad=36)
MADRE = _pj(nombre="madre", fem=True, peinado="melena", pelo="#c9a26b", top=mat("#e0a92e", "#ffd060", "#8a6010"), prenda="camisa",
            pant=mat("#3b5274"), calzado="zapato", bota=mat("#5a3a24"), edad=33, piel=PIEL4, iris="#3d6a5a")
NINO2 = dict(NINO, nombre="nino2", top=mat("#c0392b", "#e66a58", "#6a1712"), pelo="#c9a26b")


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # 01
    bolsa_residuos(); bolsa_residuos("bolsa_residuos_b", sem=4, ang=12); bolsas_pila(); rover(); bandera_blanca()
    pelota_golf(); palo_golf(); roca_lunar(); foto_marco(); foto_fondo(); mensaje_dorso()
    T25.p_de_pie("padre_foto", PADRE, 0, "sonrisa", 0, luz=SOL)
    T25.p_de_pie("madre_foto", MADRE, 0, "sonrisa", 0, luz=SOL)
    T25.p_de_pie("nino_foto", NINO, 0, "sonrisa", 0, luz=SOL)
    T25.p_de_pie("nino2_foto", NINO2, 3, "rie", 0, luz=SOL)
    # 02
    tortuga("tortuga_a", 0); tortuga("tortuga_b", 1); tortuga("tortuga_corte", 0, corte=True)
    gris = dict(col=("#4a5248", "#2a302a", "#7a8274", "#1a1e1a"), piel=("#5a6250", "#8a9478", "#2e3428"))
    tortuga("tortuga_gris_a", 0, **gris); tortuga("tortuga_gris_b", 1, **gris)
    papilas(); mapa_australia(); presa()
    _a(busto("cara_aguanta", BUCEO, "agobio", luz=AGUA))
    _a(busto("cara_aguanta_ok", BUCEO, "cerrados", luz=AGUA))
    # 03
    big_ear(); hoja_impresa(); wow_tinta(); impresora(); sagitario(); nube_hidrogeno(); nube_hidrogeno("nube_hidrogeno_on", True)
    magnetar(); antena(); pantalla_pico("pantalla_ruido"); pantalla_pico("pantalla_pico", True); atomo_h()
    _a(busto("cara_astr77", ASTR77, "sorpresa", ang=-3, luz=SALA))
    _a(busto("cara_astr77_mira", ASTR77, "concentrada", ang=2, luz=SALA))
    T25.p_mira_arriba("astr77_mira", ASTR77, ang=24, luz=NOCHE)
    fondos = ((bg_luna_tierra, {}, "bg_luna_tierra"), (bg_rio_fondo, {}, "bg_rio_fondo"), (bg_rio_orilla, {}, "bg_rio_orilla"),
              (bg_campo_noche, {}, "bg_campo_noche"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9950 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
