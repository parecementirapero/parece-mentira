"""Ilustraciones del lote 2026-12-09-banco-e (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12)
y añade solo las piezas nuevas: 01 la Voyager 1 · 02 el dolor muscular no es ácido láctico · 03 la guerra de los emús.
Uso: python3 ilus_1209e.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_personajes as IP  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, figura, _pj, mat, F, sombra_suelo, pie_suelo, PIEL2, PIEL3, PIEL4, mix  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T03 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T03)
T25 = T03.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
NOCHE = dict(luz=(-0.4, -0.9), rim="#9fc4ff")
CAMPO = dict(luz=(-0.8, -0.6), rim="#fff0c8")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _encima(src, dst, svg):
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


# =========================================================================== 01 · la Voyager 1
def _voyager(z, cx=520, cy=300, s=1.0):
    """La sonda vista de tres cuartos por delante: antena parabólica grande, cuerpo de diez lados dorado, brazo del
    magnetómetro, brazo de los generadores (tres cilindros con aletas), brazo de instrumentos y dos antenas de látigo."""
    def X(v): return F(cx + (v - 520) * s)
    def Y(v): return F(cy + (v - 300) * s)
    def W(v): return F(v * s)
    # antenas de látigo (detrás de todo)
    z(f'<path d="M{X(480)} {Y(450)} L{X(120)} {Y(110)}" stroke="#c8d0d8" stroke-width="{W(3)}"/>',
      f'<path d="M{X(560)} {Y(450)} L{X(990)} {Y(170)}" stroke="#c8d0d8" stroke-width="{W(3)}"/>')
    # brazo del magnetómetro (celosía larga)
    z(f'<path d="M{X(430)} {Y(470)} L{X(10)} {Y(590)} M{X(430)} {Y(484)} L{X(10)} {Y(604)}" stroke="#9aa4b0" stroke-width="{W(4)}"/>')
    zz = "".join(f"L{X(430 - k * 21)} {Y((470 if k % 2 else 484) + k * 6)} " for k in range(1, 21))
    z(f'<path d="M{X(430)} {Y(470)} {zz}" stroke="#7a8490" stroke-width="{W(2.5)}" fill="none"/>',
      f'<circle cx="{X(14)}" cy="{Y(597)}" r="{W(12)}" fill="#d8dee6"/>')
    # brazo de los generadores (abajo a la izquierda)
    z(f'<path d="M{X(440)} {Y(500)} L{X(150)} {Y(720)}" stroke="#8a929c" stroke-width="{W(8)}"/>')
    for k in range(3):
        bx, by = 330 - k * 68, 583 + k * 52
        z(f'<g transform="translate({X(bx)} {Y(by)}) rotate(-37)">')
        for a in range(-3, 4):
            z(f'<rect x="{W(-30)}" y="{W(a * 7 - 2)}" width="{W(60)}" height="{W(4)}" fill="#5a626c"/>')
        z(f'<rect x="{W(-30)}" y="{W(-30)}" width="{W(60)}" height="{W(60)}" rx="{W(8)}" fill="{z.lin((0, -30 * s), (0, 30 * s), [(0, "#7a828c"), (0.4, "#4a525c"), (1, "#262a30")])}"/>',
          f'<rect x="{W(-34)}" y="{W(-46)}" width="{W(68)}" height="{W(18)}" rx="{W(4)}" fill="#3a4048"/><rect x="{W(-34)}" y="{W(28)}" width="{W(68)}" height="{W(18)}" rx="{W(4)}" fill="#3a4048"/>',
          f'<path d="M{W(-24)} {W(-24)} L{W(24)} {W(-24)}" stroke="#c8d0d8" stroke-width="{W(4)}" opacity="0.5"/></g>')
    # brazo de instrumentos (derecha) con la plataforma de cámaras
    z(f'<path d="M{X(640)} {Y(500)} L{X(880)} {Y(610)}" stroke="#8a929c" stroke-width="{W(9)}"/>',
      f'<rect x="{X(840)}" y="{Y(580)}" width="{W(110)}" height="{W(70)}" rx="{W(8)}" fill="{z.lin((0, cy + 280 * s), (0, cy + 350 * s), [(0, "#e0b85a"), (1, "#8a6420")])}"/>',
      f'<rect x="{X(880)}" y="{Y(530)}" width="{W(46)}" height="{W(60)}" rx="{W(6)}" fill="#e8ecf0"/><circle cx="{X(903)}" cy="{Y(530)}" r="{W(18)}" fill="#2a3440"/>',
      f'<circle cx="{X(903)}" cy="{Y(530)}" r="{W(8)}" fill="#6ab0e8"/><circle cx="{X(899)}" cy="{Y(526)}" r="{W(3)}" fill="#ffffff"/>',
      f'<rect x="{X(930)}" y="{Y(600)}" width="{W(40)}" height="{W(30)}" rx="{W(5)}" fill="#3a4048"/>')
    # cuerpo de diez lados (lámina dorada)
    pts = []
    for k in range(10):
        a = math.radians(k * 36 + 18)
        pts.append((520 + 120 * math.cos(a), 480 + 52 * math.sin(a)))
    d = "M" + " L".join(f"{X(x)} {Y(y)}" for x, y in pts) + " Z"
    z(f'<path d="{d}" fill="{z.lin((cx - 120 * s, 0), (cx + 120 * s, 0), [(0, "#f2cf6a"), (0.4, "#c8962e"), (0.75, "#8a5e18"), (1, "#5a3a0e")])}"/>',
      f'<rect x="{X(400)}" y="{Y(480)}" width="{W(240)}" height="{W(52)}" fill="{z.lin((cx - 120 * s, 0), (cx + 120 * s, 0), [(0, "#e0b450"), (0.45, "#a87424"), (1, "#4a300a")])}"/>')
    r = random.Random(77)
    for _ in range(26):   # arrugas de la lámina
        x, y = r.uniform(410, 630), r.uniform(470, 528)
        z(f'<path d="M{X(x)} {Y(y)} l{W(r.uniform(-14, 14))} {W(r.uniform(4, 12))}" stroke="#fff0b0" stroke-width="{W(1.6)}" opacity="0.45"/>')
    for x in (448, 496, 544, 592):
        z(f'<path d="M{X(x)} {Y(484)} L{X(x)} {Y(532)}" stroke="#5a3a0e" stroke-width="{W(2)}" opacity="0.6"/>')
    # el disco dorado en un costado
    z(f'<circle cx="{X(610)}" cy="{Y(505)}" r="{W(24)}" fill="{z.rad((cx + 84 * s, cy + 198 * s), 26 * s, [(0, "#fff2a8"), (0.6, "#e0a830"), (1, "#8a5a10")])}"/>',
      f'<circle cx="{X(610)}" cy="{Y(505)}" r="{W(7)}" fill="#c08820"/>')
    # antena parabólica grande (de frente, algo inclinada)
    z(f'<ellipse cx="{X(520)}" cy="{Y(318)}" rx="{W(236)}" ry="{W(214)}" fill="#6a747e"/>',
      f'<ellipse cx="{X(520)}" cy="{Y(300)}" rx="{W(232)}" ry="{W(210)}" fill="{z.rad((cx - 60 * s, cy - 60 * s), 260 * s, [(0, "#ffffff"), (0.55, "#e6ebf0"), (0.9, "#b8c2cc"), (1, "#8a96a2")])}"/>')
    for k in range(1, 4):
        z(f'<ellipse cx="{X(520)}" cy="{Y(300)}" rx="{W(232 * k / 4)}" ry="{W(210 * k / 4)}" fill="none" stroke="#a8b2bc" stroke-width="{W(2)}" opacity="0.6"/>')
    for k in range(12):
        a = math.radians(k * 30)
        z(f'<path d="M{X(520)} {Y(300)} L{X(520 + 232 * math.cos(a))} {Y(300 + 210 * math.sin(a))}" stroke="#b8c2cc" stroke-width="{W(1.6)}" opacity="0.5"/>')
    z(f'<ellipse cx="{X(520)}" cy="{Y(300)}" rx="{W(232)}" ry="{W(210)}" fill="none" stroke="#5a6470" stroke-width="{W(6)}"/>',
      f'<path d="M{X(330)} {Y(180)} Q{X(400)} {Y(110)} {X(520)} {Y(96)}" stroke="#ffffff" stroke-width="{W(12)}" fill="none" opacity="0.7" stroke-linecap="round"/>')
    # alimentador en el centro con sus tres patas
    for a in (210, 330, 90):
        ra = math.radians(a)
        z(f'<path d="M{X(520 + 200 * math.cos(ra))} {Y(300 + 180 * math.sin(ra))} L{X(520)} {Y(250)}" stroke="#4a525c" stroke-width="{W(5)}"/>')
    z(f'<ellipse cx="{X(520)}" cy="{Y(250)}" rx="{W(46)}" ry="{W(30)}" fill="{z.rad((cx - 10 * s, cy - 60 * s), 50 * s, [(0, "#ffffff"), (1, "#9aa4ae")])}"/>',
      f'<ellipse cx="{X(520)}" cy="{Y(300)}" rx="{W(26)}" ry="{W(22)}" fill="#3a424c"/>')


def voyager(n="voyager"):
    z = Lz(n, 1000, 760, **SOL)
    _voyager(z)
    z.guardar(textura=True)
    return _a(n)


def disco_oro(n="disco_oro"):
    """El disco dorado de la Voyager (sin letras ni dibujos copiados): surcos, etiqueta lisa y reflejo."""
    z = Lz(n, 640, 640, **SOL)
    z(f'<circle cx="320" cy="330" r="300" fill="#2a1a04" opacity="0.35"/>',
      f'<circle cx="320" cy="320" r="300" fill="{z.rad((240, 220), 360, [(0, "#fff4b8"), (0.35, "#f0c040"), (0.75, "#b07a14"), (1, "#5a3a06")])}"/>')
    for k in range(18):
        rr = 120 + k * 10
        z(f'<circle cx="320" cy="320" r="{rr}" fill="none" stroke="#7a5208" stroke-width="1.6" opacity="{0.25 + 0.15 * (k % 2)}"/>')
    z('<path d="M120 170 Q320 40 520 170 L470 220 Q320 120 170 220 Z" fill="#ffffff" opacity="0.28"/>',
      f'<circle cx="320" cy="320" r="110" fill="{z.rad((290, 290), 130, [(0, "#fff0a0"), (1, "#c89020")])}"/>',
      '<circle cx="320" cy="320" r="110" fill="none" stroke="#8a5e10" stroke-width="4"/>',
      '<circle cx="320" cy="320" r="16" fill="#2a1a04"/>',
      '<circle cx="320" cy="320" r="300" fill="none" stroke="#fff2b0" stroke-width="5" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def antena_dsn(n="antena_dsn"):
    """Antena parabólica gigante de seguimiento de sondas (genérica), apuntando arriba a la izquierda (900×1000, base abajo)."""
    w, h = 900, 1000
    z = Lz(n, w, h, **NOCHE)
    sombra_suelo(z, 470, 975, 300, 30, op=0.4)
    # pedestal y estructura
    z(f'<path d="M330 980 L370 720 L590 720 L630 980 Z" fill="{z.lin((330, 0), (630, 0), [(0, "#d8dce2"), (0.6, "#a8b0ba"), (1, "#6a727c")])}"/>',
      '<path d="M380 730 L420 600 L560 600 L590 730 Z" fill="#8a929c"/>',
      '<path d="M400 980 L400 800 L440 800 L440 980 Z" fill="#4a525c" opacity="0.7"/>',
      '<path d="M420 600 L380 520 M560 600 L600 520" stroke="#6a727c" stroke-width="16"/>')
    # cuenco (parte de atrás) y cara del plato
    z('<g transform="rotate(-28 450 420)">',
      f'<ellipse cx="450" cy="450" rx="380" ry="150" fill="#5a646e"/>',
      f'<path d="M70 420 Q450 720 830 420 Z" fill="{z.lin((0, 420), (0, 620), [(0, "#9aa4ae"), (1, "#4a525c")])}"/>',
      f'<ellipse cx="450" cy="410" rx="380" ry="150" fill="{z.rad((360, 380), 420, [(0, "#ffffff"), (0.6, "#e2e7ec"), (1, "#a8b2bc")])}"/>')
    for k in range(1, 5):
        z(f'<ellipse cx="450" cy="410" rx="{380 * k / 5:.0f}" ry="{150 * k / 5:.0f}" fill="none" stroke="#a8b2bc" stroke-width="2.5" opacity="0.7"/>')
    for k in range(16):
        a = math.radians(k * 22.5)
        z(f'<path d="M450 410 L{450 + 380 * math.cos(a):.0f} {410 + 150 * math.sin(a):.0f}" stroke="#b8c2cc" stroke-width="2" opacity="0.6"/>')
    z('<ellipse cx="450" cy="410" rx="380" ry="150" fill="none" stroke="#6a747e" stroke-width="7"/>')
    # cuatro patas hacia el alimentador
    for x, y in ((140, 360), (760, 360), (300, 540), (600, 540)):
        z(f'<path d="M{x} {y} L450 150" stroke="#5a646e" stroke-width="9"/>')
    z('<rect x="420" y="110" width="60" height="70" rx="8" fill="#e8ecf0"/><rect x="420" y="110" width="60" height="20" rx="6" fill="#ffffff"/>',
      '</g>')
    z.guardar(textura=True)
    return _a(n)


def burbuja_sol(n="burbuja_sol"):
    """La burbuja del Sol (heliosfera) vista de lado: el Sol dentro, la burbuja azulada con cola y su borde brillante."""
    w, h = 1000, 900
    z = Lz(n, w, h, **SOL)
    z(f'<path d="M640 120 Q260 100 170 450 Q260 800 640 780 Q860 760 1000 620 L1000 280 Q860 140 640 120 Z" fill="{z.rad((420, 450), 560, [(0, "#ffcf6a", 0.25), (0.5, "#3a8ad0", 0.22), (1, "#1a3a8a", 0.12)])}"/>',
      '<path d="M640 120 Q260 100 170 450 Q260 800 640 780" fill="none" stroke="#7ad8ff" stroke-width="10" opacity="0.8"/>',
      '<path d="M640 120 Q260 100 170 450 Q260 800 640 780" fill="none" stroke="#ffffff" stroke-width="3" opacity="0.9"/>')
    for k in range(5):   # viento solar que sale del Sol
        rr = 70 + k * 55
        z(f'<circle cx="470" cy="450" r="{rr}" fill="none" stroke="#ffd890" stroke-width="2" opacity="{0.35 - k * 0.05:.2f}" stroke-dasharray="14 12"/>')
    z(f'<circle cx="470" cy="450" r="120" fill="{z.rad((470, 450), 120, [(0, "#fff6c8", 0.9), (0.4, "#ffb040", 0.5), (1, "#ff8a20", 0)])}"/>',
      f'<circle cx="470" cy="450" r="38" fill="{z.rad((460, 440), 40, [(0, "#ffffff"), (0.5, "#ffe070"), (1, "#ff9a20")])}"/>')
    z.guardar(textura=False)
    return _a(n)


def cohete_voy(n="cohete_voy"):
    """Cohete genérico de los años setenta con dos aceleradores laterales y su llama (460×1400, la llama abajo)."""
    w, h = 460, 1400
    z = Lz(n, w, h, **SOL)
    # llama
    z(f'<path d="M150 1010 Q230 1400 230 1400 Q230 1400 310 1010 Z" fill="{z.lin((0, 1000), (0, 1400), [(0, "#ffffff"), (0.25, "#ffe07a"), (0.6, "#ff8a2a", 0.8), (1, "#ff4a1a", 0)])}"/>',
      f'<path d="M50 960 Q85 1280 85 1280 Q85 1280 120 960 Z" fill="{z.lin((0, 960), (0, 1280), [(0, "#ffffff"), (0.4, "#ffc04a"), (1, "#ff6a1a", 0)])}"/>',
      f'<path d="M340 960 Q375 1280 375 1280 Q375 1280 410 960 Z" fill="{z.lin((0, 960), (0, 1280), [(0, "#ffffff"), (0.4, "#ffc04a"), (1, "#ff6a1a", 0)])}"/>')
    cuerpo = z.lin((160, 0), (300, 0), [(0, "#ffffff"), (0.5, "#e2e6ea"), (1, "#8a929c")])
    z(f'<path d="M230 30 Q300 120 300 260 L300 1000 L160 1000 L160 260 Q160 120 230 30 Z" fill="{cuerpo}"/>',
      '<rect x="160" y="420" width="140" height="18" fill="#3a3f46"/><rect x="160" y="760" width="140" height="14" fill="#3a3f46"/>',
      '<path d="M160 1000 L140 1040 L320 1040 L300 1000 Z" fill="#4a525c"/>')
    for x0 in (40, 330):
        g = z.lin((x0, 0), (x0 + 90, 0), [(0, "#f2f4f6"), (1, "#8a929c")])
        z(f'<path d="M{x0 + 45} 520 Q{x0 + 90} 560 {x0 + 90} 620 L{x0 + 90} 960 L{x0} 960 L{x0} 620 Q{x0} 560 {x0 + 45} 520 Z" fill="{g}"/>',
          f'<rect x="{x0}" y="700" width="90" height="12" fill="#3a3f46"/>')
    z('<path d="M175 300 L175 980" stroke="#ffffff" stroke-width="10" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_espacio_hondo(L, sem=1251, sol_lejos=False):
    """Espacio entre las estrellas: negro azulado, nebulosa tenue por capas, muchas estrellas y el Sol como una estrella más."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#03040c"), (0.5, "#070a1c"), (1, "#020308"))))
    r = random.Random(sem)
    for cx, cy, rx, ry, c, op in ((300, 500, 700, 380, "#3a1a6a", 0.35), (800, 1300, 600, 420, "#0a3a6a", 0.35), (500, 900, 900, 260, "#6a2a5a", 0.18)):
        L.add(L.brillo(cx, cy, rx, ry, c, op, rot=r.uniform(-30, 30)))
    for _ in range(520):
        x, y = r.uniform(0, w), r.uniform(0, h)
        rr = r.choice((0.8, 1.0, 1.2, 1.6, 2.2)) if r.random() > 0.04 else r.uniform(2.6, 4)
        c = r.choice(("#ffffff", "#ffffff", "#cfe0ff", "#ffe6c8"))
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.1f}" fill="{c}" opacity="{r.uniform(0.35, 1):.2f}"/>')
    if sol_lejos:
        L.add(L.brillo(260, 1500, 120, 120, "#ffe6a0", 0.6), '<circle cx="260" cy="1500" r="7" fill="#ffffff"/>')
    return {}


def bg_antena_noche(L, sem=1252):
    """Llanura de noche con colinas suaves y cielo estrellado (para la antena gigante); suelo a y≈1380."""
    w, h = L.w, L.h
    ys = 1380
    L.add(L.rect(L.lg((0, "#050a1e"), (0.55, "#14264a"), (0.8, "#3a4a6a"), (1, "#5a5a6a")), h=ys + 20))
    r = random.Random(sem)
    for _ in range(260):
        x, y = r.uniform(0, w), r.uniform(0, 1000)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice((0.9, 1.2, 1.6, 2.2)):.1f}" fill="#ffffff" opacity="{r.uniform(0.3, 1):.2f}"/>')
    L.add(L.brillo(540, 1250, 700, 200, "#8a9ac8", 0.35))
    L.add(f'<path d="M-20 1220 Q200 1150 420 1200 Q700 1130 1100 1210 L1100 {ys} L-20 {ys} Z" fill="#1e2a44"/>',
          f'<path d="M-20 1290 Q300 1240 620 1280 Q860 1250 1100 1290 L1100 {ys} L-20 {ys} Z" fill="#141c30"/>')
    L.add(L.rect(L.lg((0, "#1a1e2a"), (1, "#07090f")), y=ys, h=h - ys))
    for _ in range(50):
        x, y = r.uniform(-30, w), r.uniform(ys + 10, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} q12 -18 24 0" stroke="#3a4458" stroke-width="3" fill="none" opacity="0.6"/>')
    return {}


# =========================================================================== 02 · el dolor muscular
DEPORTISTA = _pj(nombre="dep", peinado="corto", pelo="#2a1a10", top=mat("#e8682a", "#ff9a5a", "#9a3a10"), prenda="camiseta", manga="corta",
                 pantalon="corto", pant=mat("#2a3a5a", "#4a5e88", "#141e30"), calzado="zapato", bota=mat("#e8ecf0", "#ffffff", "#9aa2ac"),
                 suela="#3a6ad0", edad=28, piel=PIEL2, iris="#3a2414")


def _pesa(z, c, ang=0, s=1.0, frente=False):
    """Mancuerna: barra con dos discos (centro c, girada `ang`)."""
    x, y = c
    out = f'<g transform="translate({F(x)} {F(y)}) rotate({F(ang)}) scale({s:.3f})">'
    out += f'<rect x="-70" y="-7" width="140" height="14" rx="5" fill="{z.lin((0, -7), (0, 7), [(0, "#e0e4e8"), (1, "#5a626c")])}"/>'
    for sx in (-1, 1):
        out += (f'<rect x="{-58 if sx > 0 else -92 + 0}" y="-34" width="0" height="0"/>'
                f'<rect x="{F(sx * 62 - 14)}" y="-36" width="28" height="72" rx="8" fill="{z.lin((0, -36), (0, 36), [(0, "#4a525c"), (0.4, "#2a2e34"), (1, "#121418")])}"/>'
                f'<rect x="{F(sx * 62 - 10)}" y="-30" width="6" height="60" rx="3" fill="#ffffff" opacity="0.3"/>')
    return out + "</g>"


def _dep_curl(n, arriba):
    w, h, u = 560, 960, 108
    z = IP._cuadro(n, w, h, SALA)
    suelo = h - 25
    Pv = (w / 2, suelo - pie_suelo(u))
    sombra_suelo(z, w / 2, suelo - 6, 1.3 * u)
    if arriba:   # codo pegado al cuerpo y antebrazo arriba
        br_r = dict(lado="R", a1=20, a2=150, ah=-110, mano=dict(t="lado", c=0.95, pal=1), z=31)
        ex, dirm = "concentrada", (-0.34, -0.94)
    else:
        br_r = dict(lado="R", a1=12, a2=8, ah=95, mano=dict(t="lado", c=0.95, pal=-1), z=31)
        ex, dirm = "neutra", (-0.09, 1.0)
    br_l = dict(lado="L", a1=-8, a2=-4, mano=dict(t="lado", c=0.45, pal=1))
    piernas = [dict(lado="L", a1=-4, a2=-1, pie=dict(vista="frente")), dict(lado="R", a1=5, a2=1, pie=dict(vista="frente"))]
    # primero, dónde queda la muñeca (lienzo de prueba)
    zp = IP._cuadro(n + "_tmp", w, h, SALA)
    J = figura(zp, Pv, u, DEPORTISTA, "frente", cab=dict(ex=ex), brazos=[br_l, br_r], piernas=piernas)
    m = J["mun_R"]
    pc = (m[0] + dirm[0] * 0.2 * u, m[1] + dirm[1] * 0.2 * u)
    figura(z, Pv, u, DEPORTISTA, "frente", cab=dict(ex=ex), brazos=[br_l, br_r], piernas=piernas)
    z(_pesa(z, pc, 0, 0.62))
    z.guardar()
    return _a(n)


def _dep_dolor(n):
    """De pie, con la mano izquierda apretándose el brazo derecho y cara de dolor."""
    w, h, u = 560, 960, 108
    z = IP._cuadro(n, w, h, SALA)
    suelo = h - 25
    Pv = (w / 2, suelo - pie_suelo(u))
    sombra_suelo(z, w / 2, suelo - 6, 1.3 * u)
    figura(z, Pv, u, DEPORTISTA, "frente", cab=dict(ex="entrecierra", ang=8),
           brazos=[dict(lado="L", obj=(Pv[0] + 0.72 * u, Pv[1] - 1.5 * u), flex=-1, ah=-10, mano=dict(t="plana", dorso=True, pulgar=1, abre=4, pul_ang=30), z=32),
                   dict(lado="R", a1=8, a2=4, mano=dict(t="lado", c=0.5, pal=-1))],
           piernas=[dict(lado="L", a1=-4, a2=-1, pie=dict(vista="frente")), dict(lado="R", a1=5, a2=1, pie=dict(vista="frente"))])
    z.guardar()
    return _a(n)


def _dep_corre(n, fot):
    """Corriendo de perfil hacia la derecha (dos fotogramas)."""
    w, h, u = 760, 1000, 100
    z = IP._cuadro(n, w, h, SALA)
    suelo = h - 25
    Pv = (360, suelo - pie_suelo(u) * 0.86 - 0.2 * u)
    sombra_suelo(z, 370, suelo - 6, 1.7 * u)
    if fot == "a":
        br = [dict(lado="near", a1=-40, a2=40, ah=60, mano=dict(t="lado", c=0.8, pal=1)),
              dict(lado="far", a1=40, a2=130, ah=150, mano=dict(t="lado", c=0.8, pal=1))]
        pi = [dict(lado="near", a1=58, a2=-5, pie=dict(ang=10)), dict(lado="far", a1=-28, a2=-80, pie=dict(ang=-60))]
    else:
        br = [dict(lado="near", a1=40, a2=130, ah=150, mano=dict(t="lado", c=0.8, pal=1)),
              dict(lado="far", a1=-40, a2=40, ah=60, mano=dict(t="lado", c=0.8, pal=1))]
        pi = [dict(lado="near", a1=-28, a2=-80, pie=dict(ang=-60)), dict(lado="far", a1=58, a2=-5, pie=dict(ang=10))]
    figura(z, Pv, u, DEPORTISTA, "perfil", tronco=168, cab=dict(ex="concentrada", ang=12), brazos=br, piernas=pi)
    z.guardar()
    return _a(n)


FIBRA_R = "#c8343a"


def _fibra(z, x0, x1, y, r, roto=False, sem=0, tono=0.0):
    """Una fibra muscular: cilindro rojo con rayas (sarcómeros) y luz arriba; roto = una grieta clara en zigzag."""
    rr = random.Random(sem)
    base = mix(FIBRA_R, "#7a1018", tono)
    g = z.lin((0, y - r), (0, y + r), [(0, mix(base, "#ffffff", 0.35)), (0.35, base), (1, mix(base, "#000000", 0.45))])
    cl = z.clip(f"M{F(x0)} {F(y - r)} L{F(x1)} {F(y - r)} Q{F(x1 + r * 0.6)} {F(y)} {F(x1)} {F(y + r)} L{F(x0)} {F(y + r)} Q{F(x0 - r * 0.6)} {F(y)} {F(x0)} {F(y - r)} Z")
    z(f'<g clip-path="{cl}"><rect x="{F(x0 - r)}" y="{F(y - r)}" width="{F(x1 - x0 + 2 * r)}" height="{F(2 * r)}" fill="{g}"/>')
    x = x0
    while x < x1:
        z(f'<path d="M{F(x)} {F(y - r)} Q{F(x + 3)} {F(y)} {F(x)} {F(y + r)}" stroke="#6a0c12" stroke-width="{F(max(1.5, r * 0.08))}" opacity="0.45"/>')
        x += r * 0.42 + rr.uniform(-1, 1)
    z(f'<path d="M{F(x0)} {F(y - r * 0.55)} L{F(x1)} {F(y - r * 0.55)}" stroke="#ffd0c8" stroke-width="{F(r * 0.14)}" opacity="0.45"/>')
    if roto:
        xm = (x0 + x1) / 2 + rr.uniform(-40, 40)
        pts = [(xm + rr.uniform(-r * 0.4, r * 0.4), y - r - 2 + k * (2 * r + 4) / 6) for k in range(7)]
        dd = "M" + " L".join(f"{F(px)} {F(py)}" for px, py in pts)
        z(f'<ellipse cx="{F(xm)}" cy="{F(y)}" rx="{F(r * 1.6)}" ry="{F(r * 1.1)}" fill="{z.rad((xm, y), r * 1.6, [(0, "#ffb040", 0.8), (1, "#ff6a20", 0)])}"/>',
          f'<path d="{dd}" stroke="#fff2c8" stroke-width="{F(r * 0.42)}" fill="none" stroke-linejoin="round"/>',
          f'<path d="{dd}" stroke="#ffe080" stroke-width="{F(r * 0.12)}" fill="none" opacity="0.9"/>')
    z('</g>')


def musculo(n, roto=False):
    """Un músculo (vientre rojo con tendones blancos a los lados) abierto por la derecha: se ven los haces de fibras."""
    w, h = 1100, 620
    z = Lz(n, w, h, **SALA)
    cuerpo = "M120 310 Q250 120 560 110 Q860 120 980 310 Q860 500 560 510 Q250 500 120 310 Z"
    z(f'<path d="M20 300 Q70 296 130 302 L130 318 Q70 324 20 320 Z" fill="#f2ead8"/>',
      f'<path d="M970 302 Q1030 296 1080 300 L1080 320 Q1030 324 970 318 Z" fill="#f2ead8"/>',
      f'<path d="{cuerpo}" fill="{z.rad((480, 230), 520, [(0, "#ff7a6a"), (0.45, "#c8343a"), (1, "#5a0a12")])}"/>')
    cl = z.clip(cuerpo)
    z(f'<g clip-path="{cl}">')
    r = random.Random(3)
    for k in range(26):   # estrías largas
        yy = 120 + k * 15.5
        z(f'<path d="M100 {F(yy + 190 * 0)} Q560 {F(yy + (yy - 310) * 0.05)} 1000 {F(yy)}" stroke="#7a1018" stroke-width="2.4" fill="none" opacity="0.4"/>')
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 110), (0, 510), [(0, "#ffffff", 0.22), (0.4, "#ffffff", 0), (1, "#200000", 0.35)])}"/>', '</g>')
    # corte a la derecha: haces de fibras (círculos)
    z(f'<ellipse cx="820" cy="310" rx="70" ry="168" fill="#f2d8c8"/>')
    for _ in range(34):
        a, rad = r.uniform(0, 6.283), r.uniform(0, 1) ** 0.5
        cx, cy = 820 + 54 * rad * math.cos(a), 310 + 150 * rad * math.sin(a)
        z(f'<ellipse cx="{F(cx)}" cy="{F(cy)}" rx="{F(r.uniform(9, 14))}" ry="{F(r.uniform(14, 20))}" fill="{z.rad((cx - 3, cy - 4), 18, [(0, "#ff8a7a"), (1, "#a82028")])}"/>')
    z('<ellipse cx="820" cy="310" rx="70" ry="168" fill="none" stroke="#fff2e8" stroke-width="5"/>')
    if roto:
        for _ in range(9):   # microrroturas brillantes
            x, y = r.uniform(240, 720), r.uniform(200, 420)
            pts = [(x + k * 9, y + (r.uniform(-9, 9))) for k in range(6)]
            d = "M" + " L".join(f"{F(px)} {F(py)}" for px, py in pts)
            z(f'<ellipse cx="{F(x + 22)}" cy="{F(y)}" rx="46" ry="30" fill="{z.rad((x + 22, y), 46, [(0, "#ffb040", 0.7), (1, "#ff6a20", 0)])}"/>',
              f'<path d="{d}" stroke="#fff6c8" stroke-width="5" fill="none" stroke-linejoin="round"/>')
    z('<path d="M220 200 Q480 120 760 150" stroke="#ffffff" stroke-width="12" fill="none" opacity="0.35" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def fibras(n, roto=False):
    """Primer plano de cinco fibras musculares en paralelo; roto = dos con microrroturas."""
    w, h = 1100, 700
    z = Lz(n, w, h, **SALA)
    for i, y in enumerate((120, 240, 360, 480, 600)):
        _fibra(z, 40 + (i % 2) * 30, 1060 - (i % 3) * 20, y, 56, roto and i in (1, 3), sem=i, tono=0.1 * (i % 3))
    z.guardar(textura=True)
    return _a(n)


def celula_rep(n="celula_rep"):
    """Célula de reparación (de defensa): blanda, violeta clara, con brazos cortos y núcleo."""
    z = Lz(n, 360, 340, **SALA)
    r = random.Random(4)
    pts = []
    for k in range(14):
        a = k * 2 * math.pi / 14
        rr = 120 + (36 if k % 3 == 0 else 0) + r.uniform(-10, 10)
        pts.append((180 + rr * math.cos(a), 170 + rr * 0.85 * math.sin(a)))
    d = IP.suave(pts) if hasattr(IP, "suave") else "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts) + " Z"
    z(f'<path d="{d}" fill="{z.rad((150, 130), 170, [(0, "#f0d8ff"), (0.6, "#b88ae0"), (1, "#6a3aa0")])}" opacity="0.95"/>',
      f'<path d="M150 150 Q120 190 160 220 Q210 240 230 200 Q240 160 200 140 Q170 130 150 150 Z" fill="{z.rad((180, 170), 70, [(0, "#8a4ac8"), (1, "#4a1a7a")])}"/>')
    for _ in range(14):
        x, y = r.uniform(90, 270), r.uniform(80, 260)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(4, 9))}" fill="#ffffff" opacity="0.35"/>')
    z('<path d="M110 110 Q160 70 230 80" stroke="#ffffff" stroke-width="8" fill="none" opacity="0.5" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def mol_lactico(n="mol_lactico"):
    """Molécula de ácido láctico de bolas y palos: tres carbonos negros, tres oxígenos rojos y seis hidrógenos blancos."""
    z = Lz(n, 620, 520, **SALA)
    C = [(200, 270), (330, 230), (460, 270)]
    O = [(330, 110), (540, 200), (500, 380)]
    H = [(110, 220), (150, 360), (230, 170), (380, 320), (270, 70), (590, 420)]
    enl = [(C[0], C[1]), (C[1], C[2]), (C[1], O[0]), (C[2], O[1]), (C[2], O[2]), (C[0], H[0]), (C[0], H[1]), (C[0], H[2]), (C[1], H[3]), (O[0], H[4]), (O[2], H[5])]
    for a, b in enl:
        z(f'<path d="M{a[0]} {a[1]} L{b[0]} {b[1]}" stroke="#b8bcc4" stroke-width="16" stroke-linecap="round"/>')
    z('<path d="M470 285 L512 220" stroke="#b8bcc4" stroke-width="10" transform="translate(14 8)"/>')
    for (x, y), r_, c in [(p, 58, "#2a2e36") for p in C] + [(p, 52, "#d83a30") for p in O] + [(p, 34, "#f2f4f6") for p in H]:
        z(f'<circle cx="{x}" cy="{y}" r="{r_}" fill="{z.rad((x - r_ * 0.35, y - r_ * 0.35), r_ * 1.3, [(0, mix(c, "#ffffff", 0.6)), (0.5, c), (1, mix(c, "#000000", 0.5))])}"/>')
    z.guardar(textura=True)
    return _a(n)


def vaso_sangre(n="vaso_sangre"):
    """Vaso sanguíneo abierto de lado, con glóbulos rojos dentro (900×340); se pone encima `gota_lactato` que viaja."""
    w, h = 1100, 360
    z = Lz(n, w, h, **SALA)
    z(f'<rect x="0" y="40" width="{w}" height="280" rx="40" fill="{z.lin((0, 40), (0, 320), [(0, "#e88a8a"), (0.12, "#a82a30"), (0.88, "#6a0a14"), (1, "#c86a6a")])}"/>',
      f'<rect x="0" y="70" width="{w}" height="220" fill="{z.lin((0, 70), (0, 290), [(0, "#5a0a12"), (0.5, "#8a1a22"), (1, "#4a0610")])}"/>')
    r = random.Random(11)
    for _ in range(22):
        x, y = r.uniform(30, w - 30), r.uniform(100, 260)
        a = r.uniform(-40, 40)
        z(f'<g transform="translate({F(x)} {F(y)}) rotate({F(a)})"><ellipse rx="34" ry="24" fill="{z.rad((-8, -6), 38, [(0, "#ff7a6a"), (0.6, "#d02a2a"), (1, "#7a0a12")])}"/>'
          f'<ellipse rx="16" ry="10" fill="#9a1018" opacity="0.6"/></g>')
    z('<path d="M20 60 L1080 60" stroke="#ffd0d0" stroke-width="6" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def gota_lactato(n="gota_lactato"):
    """Bolita amarilla brillante (el lactato que la sangre se lleva)."""
    z = Lz(n, 200, 200, **SALA)
    z(f'<circle cx="100" cy="100" r="90" fill="{z.rad((100, 100), 90, [(0, "#fff6a8", 0.5), (1, "#ffd23f", 0)])}"/>',
      f'<circle cx="100" cy="100" r="44" fill="{z.rad((86, 84), 50, [(0, "#fffbe0"), (0.5, "#ffd23f"), (1, "#c89010")])}"/>')
    z.guardar(textura=False)
    return _a(n)


def pesa(n="pesa"):
    z = Lz(n, 520, 220, **SALA)
    sombra_suelo(z, 260, 200, 200, 16, op=0.35)
    z(_pesa(z, (260, 110), 0, 1.6))
    z.guardar(textura=True)
    return _a(n)


def bg_gimnasio(L, sem=1253):
    """Gimnasio: pared gris azulada con espejo, ventanales con luz, estante de mancuernas y suelo de goma; suelo a y≈1420."""
    w, h = L.w, L.h
    ys = 1420
    L.add(L.rect(L.lg((0, "#3a4656"), (0.6, "#5a6878"), (1, "#7a8898")), h=ys))
    for x in (60, 400, 740):   # ventanales
        L.add(f'<rect x="{x}" y="260" width="280" height="560" fill="{L.lg((0, "#cfe8ff"), (1, "#8ab8e0"))}"/>',
              f'<rect x="{x}" y="260" width="280" height="560" fill="none" stroke="#2a323c" stroke-width="16"/>',
              f'<path d="M{x + 140} 260 L{x + 140} 820" stroke="#2a323c" stroke-width="10"/>',
              f'<path d="M{x + 30} 300 L{x + 110} 300 L{x + 30} 500 Z" fill="#ffffff" opacity="0.35"/>')
    L.add(f'<path d="M60 820 L340 820 L520 {ys} L-200 {ys} Z" fill="#ffffff" opacity="0.08"/>',
          f'<path d="M740 820 L1020 820 L1300 {ys} L700 {ys} Z" fill="#ffffff" opacity="0.08"/>')
    L.add(f'<rect x="0" y="900" width="{w}" height="40" fill="#2a323c"/>')
    # estante con mancuernas
    L.add(f'<rect x="80" y="1080" width="920" height="22" fill="#1e242c"/><rect x="80" y="1240" width="920" height="22" fill="#1e242c"/>',
          f'<rect x="100" y="1080" width="20" height="{ys - 1080}" fill="#1e242c"/><rect x="960" y="1080" width="20" height="{ys - 1080}" fill="#1e242c"/>')
    r = random.Random(sem)
    for fila, y in ((0, 1050), (1, 1210)):
        for k in range(6):
            x = 170 + k * 140
            s = 0.8 + 0.05 * k
            L.add(f'<g transform="translate({x} {y}) scale({s:.2f})"><rect x="-40" y="-5" width="80" height="10" fill="#9aa2ac"/>'
                  f'<rect x="-52" y="-26" width="20" height="52" rx="6" fill="#1a1c20"/><rect x="32" y="-26" width="20" height="52" rx="6" fill="#1a1c20"/>'
                  f'<rect x="-48" y="-22" width="5" height="44" fill="#ffffff" opacity="0.25"/></g>')
    L.add(L.rect(L.lg((0, "#2a2e34"), (1, "#121418")), y=ys, h=h - ys))
    for _ in range(40):
        x, y = r.uniform(0, w), r.uniform(ys + 20, h)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(1, 3):.1f}" fill="#4a5058" opacity="0.6"/>')
    L.add(f'<rect x="0" y="{ys}" width="{w}" height="10" fill="#ffffff" opacity="0.12"/>')
    L.add(L.luz(540, 600, 700, 500, "#fff2d8", 0.25))
    return {}


def bg_cuesta(L, sem=1254):
    """Camino de tierra que baja en diagonal por una colina (de izquierda arriba a derecha abajo), cielo de mañana."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#4a9ad8"), (0.45, "#a8d4f0"), (0.6, "#f2e8d0"))))
    L.add(L.luz(220, 420, 380, 360, "#fff4d0", 0.8), '<circle cx="220" cy="420" r="60" fill="#fffbe8"/>')
    L.add('<path d="M-20 1000 Q260 900 520 960 Q800 880 1100 950 L1100 1300 L-20 1300 Z" fill="#9ab8a0" opacity="0.7"/>')
    L.add(L.bruma(1000, 200, "#e8f4ff", 0.5))
    colina = "M-20 860 Q300 880 640 1180 Q860 1380 1100 1460 L1100 1940 L-20 1940 Z"
    L.add(f'<path d="{colina}" fill="{L.lg((0, "#7aa84a"), (1, "#3a6a2a"))}"/>')
    camino = "M-20 900 Q300 930 620 1240 Q840 1450 1100 1540 L1100 1640 Q820 1560 580 1330 Q300 1050 -20 1010 Z"
    L.add(f'<path d="{camino}" fill="{L.lg((0, "#e0c890"), (1, "#b8945a"))}"/>',
          '<path d="M-20 905 Q300 935 620 1245 Q840 1455 1100 1545" stroke="#fff0c8" stroke-width="5" fill="none" opacity="0.6"/>')
    r = random.Random(sem)
    for _ in range(60):
        x = r.uniform(0, w)
        y = r.uniform(1100, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} l-6 -18 M{x:.0f} {y:.0f} l4 -20 M{x:.0f} {y:.0f} l10 -14" stroke="#2e5a22" stroke-width="3" opacity="0.7"/>')
    return {}


def bg_musculo(L, sem=1255):
    """Dentro del músculo: fondo rojo oscuro con haces de fibras desenfocados y motas de luz."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#2a0608"), (0.5, "#4a0a10"), (1, "#1a0204"))))
    r = random.Random(sem)
    for k in range(14):
        y = r.uniform(0, h)
        L.add(f'<path d="M-60 {y:.0f} Q540 {y + r.uniform(-120, 120):.0f} 1140 {y + r.uniform(-60, 60):.0f}" stroke="#8a1a22" stroke-width="{r.uniform(40, 110):.0f}" fill="none" opacity="{r.uniform(0.2, 0.45):.2f}" filter="url(#blur20)"/>')
    for _ in range(40):
        x, y = r.uniform(0, w), r.uniform(0, h)
        L.add(L.brillo(x, y, r.uniform(10, 40), r.uniform(10, 40), "#ff8a7a", r.uniform(0.1, 0.35)))
    L.add(L.oscuridad(540, 960, 800, 1200, "#0a0002", 0.7, 0.0, 0.3))
    return {}


# =========================================================================== 03 · la guerra de los emús
PLUMA = ("#3a2e24", "#5a4636", "#7a6450", "#2a2018", "#8a735c")


def _emu(z, piernas, cuello=0.0, cabeza=(700, 120), sem=1, sombra=True):
    """Emú de perfil mirando a la derecha. `piernas` = [(cadera, rodilla, pie, adelante?)…] en px del lienzo 900×1000."""
    r = random.Random(sem)
    if sombra:
        sombra_suelo(z, 440, 975, 230, 24, op=0.35)
    hx, hy = cabeza
    # pierna de atrás (más oscura) primero
    for i, (A, K, P, _) in enumerate(piernas):
        osc = i == 0
        c1, c2 = ("#4a4038", "#2e2620") if osc else ("#6e6052", "#463a30")
        z(f'<path d="M{A[0]} {A[1]} L{K[0]} {K[1]}" stroke="{c2}" stroke-width="58" stroke-linecap="round"/>',
          f'<path d="M{K[0]} {K[1]} L{P[0]} {P[1]}" stroke="{c1}" stroke-width="32" stroke-linecap="round"/>')
        for k in range(1, 8):   # escamas
            t = k / 8
            x, y = K[0] + (P[0] - K[0]) * t, K[1] + (P[1] - K[1]) * t
            z(f'<path d="M{F(x - 10)} {F(y)} L{F(x + 10)} {F(y + 3)}" stroke="{c2}" stroke-width="2.5"/>')
        dx = 1 if P[0] >= K[0] - 40 else 1
        for a in (-24, 0, 24):   # tres dedos hacia delante
            ra = math.radians(a + (10 if P[1] < 940 else 0))
            z(f'<path d="M{P[0]} {P[1]} L{F(P[0] + dx * 62 * math.cos(ra))} {F(P[1] + 62 * math.sin(ra) * 0.35 + 8)}" stroke="{c2}" stroke-width="15" stroke-linecap="round"/>')
    # cuello (detrás del cuerpo arriba)
    cx0, cy0 = 590, 420
    ctrl = (650 + cuello * 60, 260)
    z(f'<path d="M{cx0 - 40} {cy0 + 40} Q{ctrl[0] - 20} {ctrl[1]} {hx - 30} {hy + 30} L{hx + 6} {hy + 44} Q{ctrl[0] + 30} {ctrl[1] + 30} {cx0 + 50} {cy0 + 30} Z" '
      f'fill="{z.lin((cx0, 0), (hx + 40, 0), [(0, "#4a5a6a"), (0.5, "#7a8ea2"), (1, "#5a6a7e")])}"/>')
    for _ in range(40):   # plumitas del cuello
        t = r.uniform(0.15, 0.95)
        x = (1 - t) ** 2 * cx0 + 2 * (1 - t) * t * ctrl[0] + t * t * hx + r.uniform(-16, 16)
        y = (1 - t) ** 2 * cy0 + 2 * (1 - t) * t * ctrl[1] + t * t * hy + r.uniform(-12, 18)
        z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(-8, 4))} {F(r.uniform(6, 14))}" stroke="#2a2420" stroke-width="2" opacity="0.6"/>')
    # cuerpo: masa de plumas lacias que cuelgan
    cuerpo = "M170 470 Q220 300 430 290 Q600 290 660 420 Q690 520 620 600 Q520 680 380 690 Q240 680 170 600 Q130 540 170 470 Z"
    z(f'<path d="{cuerpo}" fill="{z.rad((420, 380), 340, [(0, "#8a735c"), (0.5, "#5a4636"), (1, "#2a2018")])}"/>')
    cl = z.clip(cuerpo + " M150 560 L680 560 L680 760 L150 760 Z")
    for _ in range(420):
        x, y = r.uniform(150, 680), r.uniform(290, 700)
        ln = r.uniform(30, 80)
        c = r.choice(PLUMA)
        z(f'<path d="M{F(x)} {F(y)} q{F(r.uniform(-12, 6))} {F(ln * 0.5)} {F(r.uniform(-20, -4))} {F(ln)}" stroke="{c}" stroke-width="{F(r.uniform(2.5, 5))}" fill="none" opacity="0.8" stroke-linecap="round"/>')
    for _ in range(70):   # flecos de abajo (la «falda»)
        x = r.uniform(180, 640)
        y = 600 + 70 * math.sin((x - 170) / 470 * math.pi) * 0.9 + r.uniform(-8, 6)
        z(f'<path d="M{F(x)} {F(y - 20)} q{F(r.uniform(-10, 4))} 30 {F(r.uniform(-18, -6))} {F(r.uniform(40, 70))}" stroke="{r.choice(PLUMA)}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    z('<path d="M260 340 Q420 285 580 330" stroke="#c8b49a" stroke-width="10" fill="none" opacity="0.45" stroke-linecap="round"/>')
    # cola caída hacia atrás
    for _ in range(26):
        y = r.uniform(430, 560)
        z(f'<path d="M190 {F(y)} q-40 20 -50 {F(r.uniform(50, 90))}" stroke="{r.choice(PLUMA)}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    # cabeza
    z(f'<ellipse cx="{hx}" cy="{hy}" rx="58" ry="44" fill="{z.rad((hx - 10, hy - 14), 66, [(0, "#8aa0b4"), (0.6, "#5a6e84"), (1, "#3a4a5c")])}"/>')
    for _ in range(26):
        x, y = hx + r.uniform(-50, 30), hy + r.uniform(-40, 10)
        z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(-6, 2))} {F(r.uniform(5, 10))}" stroke="#1e1a18" stroke-width="2.2" opacity="0.7"/>')
    z(f'<path d="M{hx + 40} {hy - 8} Q{hx + 100} {hy - 4} {hx + 112} {hy + 8} Q{hx + 96} {hy + 16} {hx + 42} {hy + 16} Z" fill="{z.lin((0, hy - 8), (0, hy + 16), [(0, "#5a5048"), (1, "#2a2420")])}"/>',
      f'<path d="M{hx + 44} {hy + 4} L{hx + 104} {hy + 8}" stroke="#1a1612" stroke-width="2.5"/>',
      f'<circle cx="{hx + 16}" cy="{hy - 8}" r="15" fill="#f2e2c8"/><circle cx="{hx + 18}" cy="{hy - 8}" r="11" fill="#b8602a"/>',
      f'<circle cx="{hx + 19}" cy="{hy - 8}" r="5.5" fill="#120c08"/><circle cx="{hx + 15}" cy="{hy - 12}" r="3.5" fill="#ffffff"/>',
      f'<path d="M{hx} {hy - 20} Q{hx + 16} {hy - 28} {hx + 34} {hy - 20}" stroke="#2a2420" stroke-width="4" fill="none"/>')


def emu(n, fot="a"):
    z = Lz(n, 900, 1000, **CAMPO)
    if fot == "a":     # zancada: pierna de delante estirada, la de atrás recogida
        pi = [((400, 640), (300, 780), (210, 880), 0), ((460, 640), (560, 760), (650, 960), 1)]
        cab = (720, 140)
    elif fot == "b":
        pi = [((400, 640), (520, 760), (610, 950), 0), ((460, 640), (380, 790), (300, 870), 1)]
        cab = (712, 128)
    else:             # de pie, tranquilo
        pi = [((410, 640), (440, 790), (420, 960), 0), ((470, 640), (510, 790), (500, 960), 1)]
        cab = (690, 90)
    _emu(z, pi, cabeza=cab, sem={"a": 1, "b": 2, "c": 3}[fot])
    z.guardar(textura=True)
    return _a(n)


def emu_cara(n="emu_cara"):
    """Cabeza del emú de cerca, de perfil a la derecha y algo girada hacia nosotros (700×800)."""
    w, h = 700, 800
    z = Lz(n, w, h, **CAMPO)
    r = random.Random(8)
    z(f'<path d="M150 800 Q170 560 260 430 L470 450 Q380 600 400 800 Z" fill="{z.lin((150, 0), (470, 0), [(0, "#3a4a5a"), (0.5, "#7a8ea2"), (1, "#4a5a6e")])}"/>')
    for _ in range(160):
        x, y = r.uniform(160, 440), r.uniform(460, 800)
        z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(-10, 4))} {F(r.uniform(10, 24))}" stroke="#1e1a18" stroke-width="2.6" opacity="0.55"/>')
    z(f'<ellipse cx="330" cy="330" rx="200" ry="160" fill="{z.rad((290, 270), 230, [(0, "#9ab0c4"), (0.55, "#5a6e84"), (1, "#2a3a4c")])}"/>')
    for _ in range(220):
        a = r.uniform(0, 6.283)
        rr = r.uniform(0.2, 1.0) ** 0.6
        x, y = 330 + 190 * rr * math.cos(a), 330 + 150 * rr * math.sin(a)
        if x > 420 and abs(y - 320) < 60:
            continue
        z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(-10, 4))} {F(r.uniform(8, 18))}" stroke="#1a1614" stroke-width="2.6" opacity="0.6"/>')
    z(f'<path d="M470 290 Q590 298 620 334 Q590 360 470 366 Z" fill="{z.lin((0, 290), (0, 366), [(0, "#7a6a5a"), (0.5, "#4a4038"), (1, "#2a2420")])}"/>',
      '<path d="M480 330 L612 336" stroke="#1a1612" stroke-width="5"/>',
      '<ellipse cx="540" cy="306" rx="12" ry="6" fill="#1a1612"/>',
      '<path d="M500 296 Q570 298 606 324" stroke="#ffffff" stroke-width="5" fill="none" opacity="0.35"/>')
    # ojo grande
    z('<ellipse cx="400" cy="270" rx="58" ry="52" fill="#2a2420"/>',
      '<circle cx="404" cy="270" r="46" fill="#f2e6d0"/>',
      f'<circle cx="408" cy="270" r="36" fill="{z.rad((400, 262), 40, [(0, "#f0a060"), (0.6, "#b8602a"), (1, "#6a3010")])}"/>',
      '<circle cx="410" cy="270" r="17" fill="#0e0806"/><circle cx="396" cy="256" r="10" fill="#ffffff"/><circle cx="420" cy="284" r="4" fill="#ffffff" opacity="0.7"/>',
      '<path d="M342 236 Q400 200 460 238" stroke="#1a1612" stroke-width="9" fill="none" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


SOLDADO = _pj(nombre="sold32", peinado="corto", pelo="#3a2a1e", top=mat("#8a7a4e", "#b0a070", "#4a4026"), prenda="chaqueta",
              pant=mat("#7a6c46", "#9e8e62", "#3e3622"), calzado="bota", bota=mat("#4a3020", "#6a4a30", "#22160c"), edad=30, piel=PIEL4)
COMANDANTE = _pj(nombre="coman", peinado="corto", pelo="#5a4030", top=mat("#8a7a4e", "#b0a070", "#4a4026"), prenda="chaqueta",
                 pant=mat("#7a6c46", "#9e8e62", "#3e3622"), calzado="bota", bota=mat("#4a3020", "#6a4a30", "#22160c"), edad=45,
                 piel=dict(b="#e6b593", s="#b47c5a", l="#f6d0b0"), iris="#4a5a6a")
GRANJERO = _pj(nombre="granj", peinado="corto", pelo="#6a4a30", barba="#6a4a30", top=mat("#9ab4cc", "#c8dcec", "#5a7088"), prenda="camisa",
               pant=mat("#6a5038", "#8e7050", "#3a2a1a"), calzado="bota", bota=mat("#4a3020"), edad=40, piel=PIEL2)


def _sombrero(cx, cy, k, plegado=True, col=("#7a6a4a", "#a8946a", "#4a3e28"), banda="#3a2e20", gid="sh"):
    """Sombrero de ala ancha de fieltro (`plegado`: con el ala levantada a un lado, como el de los soldados australianos).
    cx, cy = centro de la cabeza; k = alto de la cabeza / 100."""
    b, l, s = col
    def X(v): return F(cx + v * k)
    def Y(v): return F(cy + v * k)
    out = (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{l}"/><stop offset="0.55" stop-color="{b}"/>'
           f'<stop offset="1" stop-color="{s}"/></linearGradient></defs>')
    out += f'<ellipse cx="{X(0)}" cy="{Y(-28)}" rx="{F(80 * k)}" ry="{F(16 * k)}" fill="{s}"/>'
    out += f'<ellipse cx="{X(0)}" cy="{Y(-31)}" rx="{F(80 * k)}" ry="{F(15 * k)}" fill="url(#{gid})"/>'
    out += f'<path d="M{X(-42)} {Y(-30)} Q{X(-46)} {Y(-78)} {X(-14)} {Y(-84)} Q{X(0)} {Y(-74)} {X(14)} {Y(-84)} Q{X(46)} {Y(-78)} {X(42)} {Y(-30)} Z" fill="url(#{gid})"/>'
    out += f'<path d="M{X(-42)} {Y(-40)} Q{X(0)} {Y(-48)} {X(42)} {Y(-40)} L{X(42)} {Y(-30)} Q{X(0)} {Y(-38)} {X(-42)} {Y(-30)} Z" fill="{banda}"/>'
    if plegado:   # ala izquierda levantada contra la copa
        out += f'<path d="M{X(-80)} {Y(-31)} Q{X(-72)} {Y(-70)} {X(-44)} {Y(-82)} Q{X(-40)} {Y(-56)} {X(-42)} {Y(-30)} Z" fill="{s}"/>'
        out += f'<path d="M{X(-76)} {Y(-36)} Q{X(-68)} {Y(-66)} {X(-46)} {Y(-78)}" stroke="{l}" stroke-width="{F(2.5 * k)}" fill="none" opacity="0.7"/>'
    out += f'<path d="M{X(-30)} {Y(-70)} Q{X(-10)} {Y(-80)} {X(10)} {Y(-76)}" stroke="#ffffff" stroke-width="{F(3 * k)}" fill="none" opacity="0.25"/>'
    return out


def _de_pie_sombrero(n, pj, pose, ex, plegado, col=None, ang=0):
    w, h, u = 520, 980, 108
    z = IP._cuadro(n, w, h, CAMPO)
    suelo = h - 25
    Pv = (w / 2, suelo - pie_suelo(u))
    sombra_suelo(z, w / 2, suelo - 6, 1.3 * u)
    poses = [
        [dict(lado="L", a1=-7, a2=-3, mano=dict(t="lado", c=0.45, pal=1)), dict(lado="R", a1=7, a2=3, mano=dict(t="lado", c=0.45, pal=-1))],
        # manos a la cintura (en jarras)
        [dict(lado="L", obj=(Pv[0] - 0.62 * u, Pv[1] - 0.2 * u), flex=1, ah=60, mano=dict(t="lado", c=0.6, pal=1)),
         dict(lado="R", obj=(Pv[0] + 0.62 * u, Pv[1] - 0.2 * u), flex=-1, ah=120, mano=dict(t="lado", c=0.6, pal=-1))],
        # brazo derecho en alto (señala)
        [dict(lado="L", a1=-7, a2=-3, mano=dict(t="lado", c=0.45, pal=1)),
         dict(lado="R", a1=150, a2=165, ah=170, mano=dict(t="plana", dorso=False, pulgar=1, abre=8, pul_ang=45))],
    ]
    J = figura(z, Pv, u, pj, "frente", cab=dict(ex=ex, ang=ang), brazos=poses[pose],
               piernas=[dict(lado="L", a1=-3, a2=-1, pie=dict(vista="frente")), dict(lado="R", a1=4, a2=1, pie=dict(vista="frente"))])
    C = J["C"]
    z(_sombrero(C[0], C[1], u * 1.07 / 100, plegado, **({"col": col} if col else {}), gid="sh" + n))
    z.guardar()
    return _a(n)


def _busto_sombrero(n, pj, ex, plegado=True, bigote=True, ang=0):
    busto(n + "0", pj, ex, luz=CAMPO, ang=ang)
    cx, cy, k = 450, 570 - 0.76 * 300, 3.0
    s = _sombrero(cx, cy, k, plegado, gid="sh" + n)
    if bigote:
        s += (f'<path d="M{F(cx - 52)} {F(cy + 82)} Q{F(cx - 26)} {F(cy + 64)} {F(cx)} {F(cy + 74)} Q{F(cx + 26)} {F(cy + 64)} {F(cx + 52)} {F(cy + 82)} '
              f'Q{F(cx + 26)} {F(cy + 90)} {F(cx)} {F(cy + 82)} Q{F(cx - 26)} {F(cy + 90)} {F(cx - 52)} {F(cy + 82)} Z" fill="#6a4a30"/>')
    return _encima(n + "0", n, s)


def ametralladora(n="ametralladora", humo=False):
    """Ametralladora ligera de los años treinta sobre su bípode (genérica, sin marcas), cañón a la derecha (1000×440)."""
    w, h = 1000, 440
    z = Lz(n, w, h, **CAMPO)
    sombra_suelo(z, 520, 420, 360, 20, op=0.35)
    m = z.lin((0, 150), (0, 250), [(0, "#7a828c"), (0.35, "#3a4048"), (1, "#14181c")])
    z('<path d="M620 250 L560 410 M640 250 L720 410" stroke="#2a2e34" stroke-width="14" stroke-linecap="round"/>',
      f'<path d="M60 230 L260 200 L300 260 L120 300 Q60 300 60 230 Z" fill="{z.lin((60, 0), (300, 0), [(0, "#8a5a2a"), (1, "#5a3a1a")])}"/>',
      f'<rect x="260" y="170" width="520" height="90" rx="20" fill="{m}"/>')
    for x in range(300, 760, 22):
        z(f'<path d="M{x} 172 L{x} 258" stroke="#1a1e22" stroke-width="5" opacity="0.6"/>')
    z(f'<rect x="770" y="196" width="200" height="30" rx="8" fill="{m}"/>',
      f'<ellipse cx="460" cy="160" rx="120" ry="34" fill="{z.lin((0, 126), (0, 194), [(0, "#6a727c"), (1, "#22262a")])}"/>',
      '<ellipse cx="460" cy="152" rx="40" ry="11" fill="#14181c"/>',
      '<path d="M300 260 L330 320 L370 320 L350 260 Z" fill="#2a2e34"/>',
      '<path d="M280 184 L760 184" stroke="#c8d0d8" stroke-width="6" opacity="0.5"/>')
    if humo:
        r = random.Random(5)
        for _ in range(9):
            x, y, rr = 470 + r.uniform(-90, 90), 100 + r.uniform(-80, 30), r.uniform(30, 60)
            z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="{z.rad((x, y), rr, [(0, "#d8d8d8", 0.85), (1, "#a8a8a8", 0)])}"/>')
    z.guardar(textura=True)
    return _a(n)


def camion(n="camion"):
    """Camión de plataforma de los años treinta, de perfil hacia la derecha, con la ametralladora atada detrás (1100×600)."""
    w, h = 1100, 600
    z = Lz(n, w, h, **CAMPO)
    sombra_suelo(z, 560, 575, 480, 26, op=0.4)
    verde = z.lin((0, 220), (0, 470), [(0, "#7a8a5a"), (0.4, "#4e5e36"), (1, "#26301a")])
    # plataforma de madera
    z(f'<rect x="60" y="360" width="560" height="60" fill="{z.lin((0, 360), (0, 420), [(0, "#a87a48"), (1, "#5a3a1a")])}"/>',
      '<path d="M60 380 L620 380 M60 400 L620 400" stroke="#4a2e14" stroke-width="3" opacity="0.6"/>',
      '<rect x="60" y="300" width="14" height="70" fill="#5a3a1a"/><rect x="606" y="300" width="14" height="70" fill="#5a3a1a"/>',
      '<path d="M60 304 L620 304" stroke="#6a4a24" stroke-width="10"/>')
    # cabina y capó
    z(f'<path d="M620 420 L620 200 Q620 180 640 180 L790 180 Q810 180 812 200 L830 300 L1010 310 Q1050 314 1052 350 L1056 440 L620 440 Z" fill="{verde}"/>',
      '<path d="M650 200 L780 200 L796 290 L650 290 Z" fill="#a8c8d8"/>', '<path d="M660 210 L700 210 L668 280 Z" fill="#ffffff" opacity="0.5"/>',
      '<path d="M840 320 L1040 326" stroke="#c8d0a0" stroke-width="5" opacity="0.5"/>',
      '<rect x="1036" y="330" width="26" height="80" rx="6" fill="#2a2e22"/>',
      '<circle cx="1030" cy="330" r="22" fill="#f2e8c8"/><circle cx="1030" cy="330" r="14" fill="#fffbe0"/>',
      '<path d="M890 312 L890 430 M940 314 L940 430 M990 316 L990 430" stroke="#2a321c" stroke-width="3" opacity="0.6"/>')
    # guardabarros y ruedas
    for x in (230, 900):
        z(f'<path d="M{x - 120} 450 Q{x} 330 {x + 120} 450 Z" fill="#26301a"/>',
          f'<circle cx="{x}" cy="490" r="86" fill="#141414"/><circle cx="{x}" cy="490" r="50" fill="{z.rad((x - 10, 480), 56, [(0, "#a8a898"), (1, "#4a4a40")])}"/>')
        for k in range(8):
            a = math.radians(k * 45)
            z(f'<path d="M{x} 490 L{F(x + 46 * math.cos(a))} {F(490 + 46 * math.sin(a))}" stroke="#2a2a24" stroke-width="5"/>')
        z(f'<circle cx="{x}" cy="490" r="12" fill="#2a2a24"/>')
    # la ametralladora encima, apuntando hacia atrás
    z('<g transform="translate(330 300) scale(-0.42 0.42) translate(-520 -300)">')
    for s in ('<path d="M620 250 L560 410 M640 250 L720 410" stroke="#2a2e34" stroke-width="14" stroke-linecap="round"/>',
              '<rect x="260" y="170" width="520" height="90" rx="20" fill="#2a2e34"/>', '<rect x="770" y="196" width="200" height="30" rx="8" fill="#2a2e34"/>',
              '<ellipse cx="460" cy="160" rx="120" ry="34" fill="#3a4048"/>'):
        z(s)
    z('</g>')
    z.guardar(textura=True)
    return _a(n)


def mapa_australia(n="mapa_australia"):
    """Australia (contorno simplificado) en un mar azul, con el oeste marcado (900×780)."""
    w, h = 900, 780
    z = Lz(n, w, h, **SOL)
    z(f'<rect x="0" y="0" width="{w}" height="{h}" rx="30" fill="{z.rad((450, 390), 560, [(0, "#3a8ad0"), (1, "#0e3a70")])}"/>')
    pts = [(120, 330), (180, 250), (260, 220), (320, 170), (380, 200), (420, 150), (470, 140), (520, 200), (570, 230), (610, 130), (650, 170),
           (680, 260), (740, 320), (800, 420), (800, 500), (760, 590), (700, 650), (640, 670), (590, 640), (540, 600), (500, 560), (440, 560),
           (380, 590), (300, 600), (220, 630), (160, 610), (130, 540), (110, 450)]
    d = IP.suave(pts) if hasattr(IP, "suave") else "M" + " L".join(f"{x} {y}" for x, y in pts) + " Z"
    z(f'<path d="{d}" fill="{z.lin((0, 130), (0, 670), [(0, "#e8c48a"), (1, "#c08a4a")])}" stroke="#fff2d8" stroke-width="6"/>')
    cl = z.clip(d)
    z(f'<g clip-path="{cl}"><rect x="0" y="0" width="420" height="{h}" fill="#d8642a" opacity="0.55"/>',
      '<path d="M420 0 L420 780" stroke="#fff2d8" stroke-width="4" stroke-dasharray="16 12"/></g>',
      '<path d="M690 700 Q700 730 720 720 Q730 700 710 690 Z" fill="#c08a4a"/>')
    r = random.Random(2)
    for _ in range(40):
        x, y = r.uniform(200, 760), r.uniform(220, 600)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(3, 9))}" fill="#a86a3a" opacity="0.3"/>')
    z.guardar(textura=True)
    return _a(n)


def tanque(n="tanque"):
    """Carro de combate antiguo (de la Primera Guerra Mundial), de perfil, en verde oliva (900×460)."""
    w, h = 900, 460
    z = Lz(n, w, h, **CAMPO)
    sombra_suelo(z, 450, 440, 400, 20, op=0.35)
    rombo = "M40 330 Q60 120 260 80 L700 80 Q840 120 860 330 Q840 420 700 430 L200 430 Q60 420 40 330 Z"
    z(f'<path d="{rombo}" fill="{z.lin((0, 80), (0, 430), [(0, "#8a9a6a"), (0.5, "#5a6a3e"), (1, "#2a321c")])}"/>',
      f'<path d="M80 330 Q100 170 270 130 L690 130 Q800 170 820 330 Q800 390 690 395 L210 395 Q100 390 80 330 Z" fill="#4a5a32"/>')
    z(f'<path d="{rombo}" fill="none" stroke="#2a2e22" stroke-width="26"/>',
      f'<path d="{rombo}" fill="none" stroke="#5a5e4a" stroke-width="22" stroke-dasharray="10 16"/>')
    for x in (220, 360, 500, 640):
        z(f'<circle cx="{x}" cy="300" r="10" fill="#2a321c"/>')
    z('<rect x="360" y="180" width="160" height="90" rx="10" fill="#6a7a4a"/><rect x="380" y="200" width="60" height="14" fill="#1a1e14"/>',
      '<path d="M120 200 Q300 110 700 110" stroke="#c8d0a0" stroke-width="8" fill="none" opacity="0.4"/>')
    z.guardar(textura=True)
    return _a(n)


def bala(n="bala"):
    """Cartucho de latón (vertical, 140×420)."""
    z = Lz(n, 140, 420, **SOL)
    z(f'<rect x="30" y="140" width="80" height="260" rx="6" fill="{z.lin((30, 0), (110, 0), [(0, "#fff0a0"), (0.35, "#e0a830"), (1, "#7a5208")])}"/>',
      '<rect x="24" y="380" width="92" height="22" rx="4" fill="#b07a18"/>',
      f'<path d="M34 140 Q34 40 70 14 Q106 40 106 140 Z" fill="{z.lin((34, 0), (106, 0), [(0, "#e8a878"), (0.4, "#b8683a"), (1, "#5a2a10")])}"/>',
      '<path d="M44 150 L44 380" stroke="#ffffff" stroke-width="8" opacity="0.4"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_trigal(L, sem=1256, tarde=False):
    """Campo de trigo del oeste de Australia: cielo grande, eucaliptos lejanos, valla de postes y trigo dorado; suelo a y≈1380."""
    w, h = L.w, L.h
    ys = 1380
    cielo = ((0, "#2a6ab0"), (0.5, "#7ab4e0"), (0.72, "#f2e2b8")) if not tarde else ((0, "#2a2a5a"), (0.45, "#b85a4a"), (0.7, "#f2a860"))
    L.add(L.rect(L.lg(*cielo), h=ys))
    sx, sy = (820, 380) if not tarde else (300, 1000)
    L.add(L.luz(sx, sy, 420, 420, "#fff2c8", 0.8), f'<circle cx="{sx}" cy="{sy}" r="64" fill="#fffbe8"/>')
    r = random.Random(sem)
    if not tarde:
        for x, y in ((200, 300), (640, 220), (930, 520)):
            L.add(f'<ellipse cx="{x}" cy="{y}" rx="130" ry="30" fill="#ffffff" opacity="0.85"/><ellipse cx="{x + 40}" cy="{y - 20}" rx="70" ry="30" fill="#ffffff" opacity="0.9"/>')
    lej = "#6a8a6a" if not tarde else "#4a3a4a"
    for _ in range(18):   # eucaliptos lejanos
        x = r.uniform(-40, w + 40)
        s = r.uniform(0.6, 1.1)
        L.add(f'<path d="M{x:.0f} 1110 L{x + 4:.0f} {1110 - 90 * s:.0f}" stroke="#8a7a6a" stroke-width="{5 * s:.1f}"/>',
              f'<ellipse cx="{x:.0f}" cy="{1110 - 110 * s:.0f}" rx="{50 * s:.0f}" ry="{36 * s:.0f}" fill="{lej}" opacity="0.85"/>')
    L.add(f'<rect x="0" y="1100" width="{w}" height="40" fill="{"#c8b078" if not tarde else "#8a5a3a"}"/>')
    L.add(L.bruma(1060, 120, "#fff4dc" if not tarde else "#f2a860", 0.4))
    trigo = L.lg((0, "#f2d27a"), (0.5, "#d8a848"), (1, "#8a6420")) if not tarde else L.lg((0, "#f2b060"), (1, "#6a3a18"))
    L.add(f'<rect x="0" y="1130" width="{w}" height="{h - 1130}" fill="{trigo}"/>')
    for _ in range(900):   # espigas
        y = r.uniform(1130, h)
        k = (y - 1130) / (h - 1130)
        x = r.uniform(-20, w + 20)
        ln = 10 + 70 * k
        c = r.choice(("#fff0b0", "#e8c060", "#b8862e", "#c89a40")) if not tarde else r.choice(("#ffd090", "#e09050", "#9a5a28"))
        L.add(f'<path d="M{x:.0f} {y:.0f} q{r.uniform(-6, 6):.0f} {-ln * 0.5:.0f} {r.uniform(-8, 8):.0f} {-ln:.0f}" stroke="{c}" stroke-width="{1 + 3 * k:.1f}" fill="none" opacity="0.85"/>')
    for k in range(7):   # valla de postes
        x = 60 + k * 170
        L.add(f'<rect x="{x}" y="1060" width="14" height="110" fill="#5a4030"/>')
    L.add('<path d="M60 1080 L1080 1080 M60 1110 L1080 1110" stroke="#4a3a2a" stroke-width="3"/>')
    return {}


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # 01
    voyager(); disco_oro(); antena_dsn(); burbuja_sol(); cohete_voy()
    # 02
    _dep_curl("dep_curl_a", False); _dep_curl("dep_curl_b", True); _dep_dolor("dep_dolor")
    _dep_corre("dep_corre_a", "a"); _dep_corre("dep_corre_b", "b")
    _a(busto("dep_cara_dolor", DEPORTISTA, "entrecierra", luz=SALA, ang=6)); _a(busto("dep_cara_sorpresa", DEPORTISTA, "sorpresa", luz=SALA))
    musculo("musculo"); musculo("musculo_roto", True); fibras("fibras"); fibras("fibras_rotas", True)
    celula_rep(); mol_lactico(); vaso_sangre(); gota_lactato(); pesa()
    # 03
    emu("emu_a", "a"); emu("emu_b", "b"); emu("emu_pie", "c"); emu_cara()
    _de_pie_sombrero("soldado_aus", SOLDADO, 0, "neutra", True)
    _de_pie_sombrero("granjero", GRANJERO, 0, "entrecierra", False, col=("#c8a870", "#e8d0a0", "#8a6a40"))
    _busto_sombrero("comandante", COMANDANTE, "neutra")
    _busto_sombrero("comandante_sorpresa", COMANDANTE, "sorpresa")
    ametralladora(); ametralladora("ametralladora_humo", True); camion(); mapa_australia(); tanque(); bala()
    fondos = ((bg_espacio_hondo, {}, "bg_espacio_hondo"), (bg_antena_noche, {}, "bg_antena_noche"), (bg_gimnasio, {}, "bg_gimnasio"),
              (bg_cuesta, {}, "bg_cuesta"), (bg_musculo, {}, "bg_musculo"), (bg_trigal, {}, "bg_trigal"), (bg_trigal, {"tarde": True}, "bg_trigal_tarde"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9950 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    for f in os.listdir(dirsvg):   # lienzos de prueba
        if f.endswith("_tmp.svg"):
            os.remove(os.path.join(dirsvg, f))
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
