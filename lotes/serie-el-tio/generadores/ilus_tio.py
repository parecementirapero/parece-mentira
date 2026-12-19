"""Ilustraciones de la serie «La leyenda del Tío» (Jorge con el agente, 2026-12-17), estilo del vídeo largo.
Reutiliza todo el arte anterior (`ilus_1204t.generar`) y añade: Mateo y don Aurelio (mineros con casco y lámpara),
la figura del Tío (barro, cuernos, ojos saltones, cigarro; versión normal, sin coca y en la oscuridad), ofrendas
(coca, cigarros, botella), pico, rocas, plata y tres fondos (galería de la mina con entibado, la misma a oscuras y el
Cerro Rico al amanecer). La figura es una versión propia, sin rasgos explícitos.
Uso: python3 ilus_tio.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
import ilus_personajes as IP  # noqa: E402
from ilus_personajes import busto, _pj, mat, figura, sombra_suelo, pie_suelo, PIEL2, PIEL3  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1204t", os.path.join(RAIZ, "lotes", "2026-12-04-tarde", "generadores", "ilus_1204t.py"))
T04 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T04)

MINA = dict(luz=(-0.6, -0.8), rim="#ffcf8a")
ABAJO = dict(luz=(0.15, 0.95), rim="#ff8a3a")   # luz de la brasa, desde abajo
CASCO_M = dict(b="#c9a23a", l="#f0d27a", s="#7a5c16")
CASCO_A = dict(b="#8a7a5a", l="#b8a682", s="#4a3f2a")
MATEO = _pj(nombre="mateo", peinado="corto", pelo="#1a120c", piel=PIEL2, edad=24, iris="#3a2414",
            top=mat("#6a6a5e", "#9a9a8a", "#34342c"), prenda="chaqueta", pant=mat("#3a4658", "#5a6a80", "#1c2430"),
            bota=mat("#2a1d14"), casco=CASCO_M)
AURELIO = _pj(nombre="aurelio", peinado="corto", pelo="#bdb6aa", barba="#cfc8bc", piel=PIEL3, edad=66, iris="#2a1a10",
              top=mat("#6a4a30", "#94704e", "#33220f"), prenda="chaqueta", pant=mat("#3a3530", "#5a524a", "#1a1714"),
              bota=mat("#1e1a16"), casco=CASCO_A)
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


# ------------------------------------------------------------------ personas
def de_pie(n, pj, pose=0, ex="neutra", ang=0, luz=MINA, frontal="on", w=520, h=940, u=108):
    """De pie de frente, con casco y lámpara (poses de T25.p_de_pie: 0 brazos caídos, 1 manos juntas, 3 brazo arriba)."""
    z = IP._cuadro(n, w, h, luz)
    suelo = h - 25
    Pv = (w / 2, suelo - pie_suelo(u))
    sombra_suelo(z, w / 2, suelo - 6, 1.3 * u)
    poses = [
        [dict(lado="L", a1=-7, a2=-3, mano=dict(t="lado", c=0.45, pal=1)), dict(lado="R", a1=7, a2=3, mano=dict(t="lado", c=0.45, pal=-1))],
        [dict(lado="L", obj=(Pv[0] + 0.3 * u, Pv[1] - 1.0 * u), flex=-1, ah=80, mano=dict(t="lado", c=0.5, pal=1)),
         dict(lado="R", obj=(Pv[0] - 0.25 * u, Pv[1] - 1.1 * u), flex=1, ah=-80, mano=dict(t="lado", c=0.5, pal=-1), z=31)],
        [dict(lado="L", a1=-7, a2=-3, mano=dict(t="lado", c=0.45, pal=1)),
         dict(lado="R", obj=(Pv[0] - 0.05 * u, Pv[1] - 2.55 * u), flex=1, ah=-100, mano=dict(t="plana", dorso=False, pulgar=1, abre=4, pul_ang=30), z=31)],
        [dict(lado="L", a1=-7, a2=-3, mano=dict(t="lado", c=0.45, pal=1)),
         dict(lado="R", a1=150, a2=165, ah=170, mano=dict(t="plana", dorso=False, pulgar=1, abre=8, pul_ang=45))],
    ]
    figura(z, Pv, u, pj, "frente", cab=dict(ex=ex, ang=ang, casco=True, frontal=frontal), brazos=poses[pose],
           piernas=[dict(lado="L", a1=-3, a2=-1, pie=dict(vista="frente")), dict(lado="R", a1=4, a2=1, pie=dict(vista="frente"))])
    z.guardar()
    return _a(n)


def camina(n, pj, fot, ex="neutra", luz=MINA):
    w, h, u = 700, 980, 108
    z = IP._cuadro(n, w, h, luz)
    suelo = h - 25
    Pv = (330, suelo - pie_suelo(u) + 0.07 * u)
    sombra_suelo(z, 340, suelo - 6, 1.6 * u)
    IP._camina(z, Pv, u, pj, fot, dict(ex=ex, ang=4, casco=True, frontal="on"))
    z.guardar()
    return _a(n)


# ------------------------------------------------------------------ el Tío
def tio(n="tio", coca=True, oscuro=False, brasa=True):
    """Figura de barro sentada en una peana de roca: cuernos con serpentinas, ojos saltones de cristal, sonrisa ancha,
    perilla, cigarro en la boca. `coca`: un puñado de hojas en las manos. `oscuro`: casi negra, solo brillan los ojos y la brasa."""
    w, h = 700, 980
    d, b = [], []
    d.append(ilus.lg(f"{n}_cu", (0, "#d07a4a"), (0.5, "#9a4a28"), (1, "#4a1a0c")))
    d.append(ilus.lg(f"{n}_pi", (0, "#6a5a4a"), (1, "#2a2018")))
    d.append(ilus.rg(f"{n}_cab", (0, "#e08a58", 1), (0.6, "#a8522e", 1), (1, "#5a2410", 1), cx=0.38, cy=0.32, r=0.7))
    d.append(ilus.rg(f"{n}_ojo", (0, "#ffffff", 1), (0.7, "#f2ece0", 1), (1, "#b8ae9a", 1), cx=0.35, cy=0.3, r=0.75))
    d.append(ilus.lg(f"{n}_cuer", (0, "#f2e6c8"), (0.5, "#c8b48a"), (1, "#6a5a3a")))
    d.append(ilus.rg(f"{n}_br", (0, "#fff4c0", 1), (0.3, "#ff9a2a", 0.9), (1, "#ff3a00", 0), r=0.5))
    # peana de roca
    b.append(f'<ellipse cx="350" cy="950" rx="300" ry="26" fill="#000" opacity="0.45"/>')
    b.append(f'<path d="M80 950 C70 860 110 790 200 770 L520 770 C600 790 640 860 630 950 Z" fill="url(#{n}_pi)"/>')
    r = random.Random(7)
    for _ in range(26):
        x, y = r.uniform(110, 600), r.uniform(800, 940)
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(2, 7):.1f}" fill="#1a140e" opacity="0.35"/>')
    # piernas cruzadas / rodillas
    b.append(f'<path d="M210 700 C180 760 190 800 250 805 L330 800 C340 760 330 720 300 700 Z" fill="url(#{n}_cu)"/>')
    b.append(f'<path d="M490 700 C520 760 510 800 450 805 L370 800 C360 760 370 720 400 700 Z" fill="url(#{n}_cu)"/>')
    b.append('<ellipse cx="265" cy="805" rx="60" ry="22" fill="#5a2410"/><ellipse cx="435" cy="805" rx="60" ry="22" fill="#5a2410"/>')
    # cuerpo
    b.append(f'<path d="M230 470 C200 560 200 660 230 720 L470 720 C500 660 500 560 470 470 C430 440 270 440 230 470 Z" fill="url(#{n}_cu)"/>')
    b.append('<path d="M350 480 L350 700" stroke="#5a2410" stroke-width="3" opacity="0.4"/>')
    # brazos sobre las rodillas
    b.append(f'<path d="M235 490 C180 540 170 620 220 690 L262 676 C232 620 240 560 270 520 Z" fill="url(#{n}_cu)"/>')
    b.append(f'<path d="M465 490 C520 540 530 620 480 690 L438 676 C468 620 460 560 430 520 Z" fill="url(#{n}_cu)"/>')
    for cx in (240, 460):
        b.append(f'<ellipse cx="{cx}" cy="690" rx="38" ry="28" fill="#a8522e"/>'
                 f'<path d="M{cx - 30} 700 q10 14 20 0 q10 14 20 0 q10 14 20 0" fill="none" stroke="#5a2410" stroke-width="3"/>')
    if coca:
        for k in range(9):
            x, y, a = 350 + r.uniform(-120, 120), 680 + r.uniform(-14, 18), r.uniform(-60, 60)
            b.append(f'<path transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})" d="M0 -26 C16 -14 16 14 0 26 C-16 14 -16 -14 0 -26 Z" fill="{r.choice(["#4f7a2a", "#6a9a3a", "#3a5a1e"])}" stroke="#2a3a12" stroke-width="1.5"/>')
    # serpentinas sobre los hombros
    for k, col in enumerate(("#e83a5a", "#2ab0e8", "#f2c230", "#5ad06a")):
        b.append(f'<path d="M{250 + k * 12} {300 + k * 6} C{200 + k * 10} {380 + k * 10} {280 - k * 8} {430} {226 + k * 8} {520 + k * 12}" fill="none" stroke="{col}" stroke-width="7" opacity="0.9"/>')
        b.append(f'<path d="M{450 - k * 12} {300 + k * 6} C{500 - k * 10} {380 + k * 10} {420 + k * 8} {430} {474 - k * 8} {520 + k * 12}" fill="none" stroke="{col}" stroke-width="7" opacity="0.9"/>')
    # cuernos
    b.append(f'<path d="M248 228 C200 170 196 100 232 40 C236 110 262 160 300 200 Z" fill="url(#{n}_cuer)"/>')
    b.append(f'<path d="M452 228 C500 170 504 100 468 40 C464 110 438 160 400 200 Z" fill="url(#{n}_cuer)"/>')
    for k in range(5):
        b.append(f'<path d="M{226 + k * 6} {80 + k * 26} l26 6 M{474 - k * 6} {80 + k * 26} l-26 6" stroke="#8a7a5a" stroke-width="3" opacity="0.6"/>')
    # cabeza
    b.append(f'<path d="M210 260 C200 170 270 140 350 140 C430 140 500 170 490 260 C488 360 450 440 350 450 C250 440 212 360 210 260 Z" fill="url(#{n}_cab)"/>')
    b.append('<path d="M200 250 C170 240 160 270 186 290 Z M500 250 C530 240 540 270 514 290 Z" fill="#a8522e"/>')
    # cejas gruesas y ojos saltones
    b.append('<path d="M232 220 C262 196 304 196 330 214 M370 214 C396 196 438 196 468 220" fill="none" stroke="#3a140a" stroke-width="14" stroke-linecap="round"/>')
    for cx in (282, 418):
        b.append(f'<circle cx="{cx}" cy="262" r="50" fill="url(#{n}_ojo)" stroke="#3a140a" stroke-width="5"/>'
                 f'<circle cx="{cx + 6}" cy="268" r="17" fill="#b8231a"/><circle cx="{cx + 6}" cy="268" r="9" fill="#120404"/>'
                 f'<circle cx="{cx - 16}" cy="244" r="10" fill="#ffffff" opacity="0.95"/><circle cx="{cx + 18}" cy="290" r="4" fill="#ffffff" opacity="0.7"/>')
    # nariz, sonrisa con dientes, perilla
    b.append('<path d="M335 300 C330 330 340 345 350 345 C360 345 370 330 365 300" fill="#8a3a1e"/>')
    b.append('<path d="M262 360 C300 410 400 410 438 360 C410 380 290 380 262 360 Z" fill="#2a0806"/>')
    for k in range(7):
        x = 284 + k * 22
        b.append(f'<path d="M{x} {371 + abs(3 - k) * -1} l10 18 l10 -18 Z" fill="#f4ecd8"/>')
    b.append('<path d="M320 440 C330 500 350 520 350 520 C350 520 370 500 380 440 Z" fill="#3a1a0c"/>')
    # cigarro en la comisura
    b.append('<path d="M420 372 L520 350" stroke="#f4f0e6" stroke-width="16" stroke-linecap="round"/>'
             '<path d="M420 372 L446 366" stroke="#c87a3a" stroke-width="17"/>')
    if brasa:
        b.append(f'<circle cx="522" cy="350" r="34" fill="url(#{n}_br)"/><circle cx="522" cy="350" r="9" fill="#ffd27a"/>'
                 '<path d="M524 330 C510 290 540 260 520 220 C506 190 530 160 520 130" fill="none" stroke="#d8d4cc" stroke-width="6" opacity="0.35"/>')
    # ofrendas a los pies: botella y cigarros
    b.append('<path d="M560 940 L560 860 C560 840 572 830 572 810 L572 780 L588 780 L588 810 C588 830 600 840 600 860 L600 940 Z" fill="#3a5a3a" opacity="0.92"/>'
             '<rect x="566" y="868" width="28" height="40" fill="#e8e0c8" opacity="0.9"/>')
    for k in range(4):
        b.append(f'<path d="M{120 + k * 26} 930 l18 -60" stroke="#f4f0e6" stroke-width="9" stroke-linecap="round"/>')
    b.append(ilus.grano(w, h).replace('fill="#888"', 'fill="#888" opacity="0.25"'))
    if oscuro:
        b.append(f'<rect width="{w}" height="{h}" fill="#05030a" opacity="0.86"/>')
        for cx in (282, 418):
            b.append(f'<circle cx="{cx}" cy="262" r="58" fill="#ff5a20" opacity="0.25"/><circle cx="{cx}" cy="262" r="46" fill="#ffe2b0" opacity="0.85"/>'
                     f'<circle cx="{cx + 6}" cy="268" r="15" fill="#b8231a"/><circle cx="{cx + 6}" cy="268" r="8" fill="#120404"/>')
        if brasa:
            b.append(f'<circle cx="522" cy="350" r="60" fill="url(#{n}_br)"/><circle cx="522" cy="350" r="11" fill="#fff0b0"/>')
    ilus.guardar(n, "".join(b), w, h, "".join(d))
    return _a(n)


def ojos_brasa(n="ojos_brasa"):
    """Negro total: dos ojos saltones que brillan y la brasa de un cigarro a su lado."""
    w, h = 900, 600
    d = ilus.rg("ob_br", (0, "#fff4c0", 1), (0.3, "#ff9a2a", 0.9), (1, "#ff3a00", 0)) + ilus.rg("ob_h", (0, "#ff6a20", 0.35), (1, "#ff6a20", 0))
    b = [f'<ellipse cx="450" cy="300" rx="420" ry="260" fill="url(#ob_h)"/>']
    for cx in (330, 520):
        b.append(f'<circle cx="{cx}" cy="250" r="66" fill="#ffe2b0" opacity="0.9"/><circle cx="{cx}" cy="250" r="72" fill="none" stroke="#ff8a3a" stroke-width="6" opacity="0.5"/>'
                 f'<circle cx="{cx + 8}" cy="256" r="22" fill="#b8231a"/><circle cx="{cx + 8}" cy="256" r="11" fill="#120404"/><circle cx="{cx - 20}" cy="228" r="12" fill="#ffffff"/>')
    b.append('<circle cx="700" cy="420" r="70" fill="url(#ob_br)"/><circle cx="700" cy="420" r="14" fill="#fff0b0"/>'
             '<path d="M640 432 L700 420" stroke="#e8e0d0" stroke-width="16" stroke-linecap="round" opacity="0.6"/>')
    ilus.guardar(n, "".join(b), w, h, d)
    return _a(n)


# ------------------------------------------------------------------ objetos
def coca(n="coca"):
    w, h = 500, 300
    r = random.Random(3)
    b = ['<ellipse cx="250" cy="260" rx="200" ry="26" fill="#000" opacity="0.35"/>']
    for k in range(34):
        x, y, a = 250 + r.gauss(0, 70), 210 - abs(r.gauss(0, 40)), r.uniform(0, 180)
        c = r.choice(["#4f7a2a", "#6a9a3a", "#3a5a1e", "#7aa84a"])
        b.append(f'<path transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})" d="M0 -36 C22 -20 22 20 0 36 C-22 20 -22 -20 0 -36 Z" fill="{c}" stroke="#24380e" stroke-width="2"/>'
                 f'<path transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})" d="M0 -34 L0 34" stroke="#2a3a12" stroke-width="1.5" opacity="0.7"/>')
    ilus.guardar(n, "".join(b), w, h)
    return _a(n)


def cigarro(n="cigarro"):
    w, h = 520, 360
    d = ilus.rg("ci_br", (0, "#fff4c0", 1), (0.3, "#ff9a2a", 0.9), (1, "#ff3a00", 0))
    b = ['<path d="M80 260 L420 200" stroke="#f4f0e6" stroke-width="30" stroke-linecap="round"/>',
         '<path d="M80 260 L150 248" stroke="#c87a3a" stroke-width="31"/>',
         '<circle cx="430" cy="198" r="70" fill="url(#ci_br)"/><circle cx="430" cy="198" r="16" fill="#ffd27a"/>',
         '<path d="M440 170 C410 120 460 90 430 40" fill="none" stroke="#d8d4cc" stroke-width="9" opacity="0.4"/>']
    ilus.guardar(n, "".join(b), w, h, d)
    return _a(n)


def pico(n="pico"):
    w, h = 700, 700
    d = ilus.lg("pc_m", (0, "#c8ccd2"), (0.5, "#7a8088"), (1, "#30343a")) + ilus.lg("pc_w", (0, "#a87a4a"), (1, "#5a3a1e"), x2=1, y2=0)
    b = ['<path d="M330 120 L370 120 L380 660 L320 660 Z" fill="url(#pc_w)"/>',
         '<path d="M60 170 C200 90 500 90 640 170 L630 200 C500 140 200 140 70 200 Z" fill="url(#pc_m)"/>',
         '<rect x="315" y="110" width="70" height="80" rx="10" fill="#4a4e56"/>']
    ilus.guardar(n, "".join(b), w, h, d)
    return _a(n)


def roca(n, sem, w=360, h=300, col=("#2a1c14", "#5a3e2a", "#8a6446")):
    r = random.Random(sem)
    pts = []
    for k in range(9):
        a = k / 9 * 2 * math.pi
        rad = r.uniform(0.75, 1.0)
        pts.append((w / 2 + math.cos(a) * w * 0.45 * rad, h / 2 + math.sin(a) * h * 0.43 * rad))
    dd = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z"
    g = ilus.lg(f"{n}_g", (0, col[2]), (0.5, col[1]), (1, col[0]))
    b = [f'<path d="{dd}" fill="url(#{n}_g)" stroke="{col[0]}" stroke-width="4"/>']
    for _ in range(5):
        x, y = r.uniform(w * 0.25, w * 0.75), r.uniform(h * 0.25, h * 0.75)
        b.append(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(-40, 40):.0f} {r.uniform(-30, 30):.0f}" stroke="{col[0]}" stroke-width="3" opacity="0.6"/>')
    ilus.guardar(n, "".join(b), w, h, g)
    return _a(n)


def botella(n="botella"):
    w, h = 220, 560
    g = ilus.lg("bo_v", (0, "#5a8a5a"), (0.5, "#2a5a32"), (1, "#123018"), x2=1, y2=0)
    b = ['<path d="M50 540 L50 260 C50 200 90 180 90 130 L90 40 L130 40 L130 130 C130 180 170 200 170 260 L170 540 Z" fill="url(#bo_v)" opacity="0.95"/>',
         '<rect x="84" y="20" width="52" height="34" rx="6" fill="#c8a060"/>',
         '<rect x="60" y="330" width="100" height="120" fill="#efe6cc"/><rect x="60" y="330" width="100" height="14" fill="#b8312a"/>',
         '<path d="M66 270 L66 520" stroke="#ffffff" stroke-width="8" opacity="0.35"/>']
    ilus.guardar(n, "".join(b), w, h, g)
    return _a(n)


def plata(n="plata"):
    w, h = 420, 340
    r = random.Random(5)
    g = ilus.lg("pl_r", (0, "#7a6a5a"), (1, "#2a221a")) + ilus.lg("pl_v", (0, "#ffffff"), (0.4, "#d8dde4"), (1, "#7a8494"))
    b = ['<path d="M40 220 C30 120 120 60 220 60 C320 60 400 120 390 230 C380 300 300 320 210 320 C110 320 50 290 40 220 Z" fill="url(#pl_r)"/>']
    for _ in range(14):
        x, y = r.uniform(90, 340), r.uniform(100, 280)
        b.append(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(20, 60):.0f} {r.uniform(-30, 30):.0f} l{r.uniform(-10, 20):.0f} {r.uniform(10, 30):.0f} Z" fill="url(#pl_v)"/>')
        b.append(f'<circle cx="{x + 10:.0f}" cy="{y:.0f}" r="3" fill="#ffffff"/>')
    ilus.guardar(n, "".join(b), w, h, g)
    return _a(n)


# ------------------------------------------------------------------ fondos
def bg_mina(L, oscura=False):
    """Galería del vídeo de la cueva convertida en mina: marcos de madera (entibado), vía de vagonetas y una lámpara."""
    info = IE.bg_cueva_galeria(L, sem=331)
    w = L.w
    ys = info["suelo"]
    for i, s in enumerate((0.34, 0.52, 0.8, 1.15)):
        cx, hh, ww = w / 2, 900 * s, 560 * s
        yb = 860 + (ys - 860) * min(1.0, s * 1.05) + 40 * s
        x0, x1, yt = cx - ww / 2, cx + ww / 2, yb - hh
        t = 34 * s
        col = L.lg((0, "#8a5a30"), (1, "#3a2210"))
        L.add(f'<rect x="{x0 - t:.0f}" y="{yt:.0f}" width="{t:.0f}" height="{hh:.0f}" fill="{col}"/>'
              f'<rect x="{x1:.0f}" y="{yt:.0f}" width="{t:.0f}" height="{hh:.0f}" fill="{col}"/>'
              f'<rect x="{x0 - t * 1.6:.0f}" y="{yt - t:.0f}" width="{ww + t * 3.2:.0f}" height="{t * 1.1:.0f}" fill="{col}"/>'
              f'<rect x="{x0 - t:.0f}" y="{yt:.0f}" width="{t * 0.3:.0f}" height="{hh:.0f}" fill="#c08a50" opacity="0.4"/>')
    for k in (-1, 1):
        L.add(f'<path d="M{w / 2 + k * 40} 900 L{w / 2 + k * 380} 1920" stroke="#6a6e76" stroke-width="12"/>')
    for k in range(10):
        y = 920 + k * k * 11
        hw = 50 + (y - 900) * 0.4
        L.add(f'<rect x="{w / 2 - hw:.0f}" y="{y:.0f}" width="{hw * 2:.0f}" height="{6 + k * 2}" fill="#3a2614"/>')
    L.add(L.luz(w / 2, 760, 180, 140, "#ffd08a", 0.5))
    if oscura:
        L.add(L.rect("#05030a", 0.8))
        L.add(L.luz(w / 2, 1300, 400, 300, "#ff7a2a", 0.12))
    return {"suelo": ys}


def bg_cerro(L, sem=401):
    """El Cerro Rico de Potosí al amanecer: cono rojizo enorme, bocamina con marco de madera y casitas de adobe."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#2a3a6a"), (0.45, "#e88a5a"), (0.7, "#f6c88a"), (1, "#f6c88a")), h=1100))
    L.add(L.luz(780, 900, 400, 200, "#fff0c0", 0.7))
    L.add(f'<path d="M-80 1250 L420 360 C470 300 560 300 620 360 L1180 1250 Z" fill="{L.lg((0, "#b8563a"), (0.5, "#8a3a26"), (1, "#5a2418"))}"/>')
    for _ in range(40):
        x = r.uniform(150, 950)
        y = r.uniform(520, 1200)
        L.add(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(-60, 60):.0f} {r.uniform(20, 80):.0f}" stroke="#4a1a10" stroke-width="{r.uniform(2, 6):.1f}" opacity="0.45"/>')
    for _ in range(12):
        x, y = r.uniform(250, 850), r.uniform(700, 1150)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(20, 50):.0f}" ry="{r.uniform(8, 18):.0f}" fill="#c87a4a" opacity="0.5"/>')
    L.add(f'<rect x="0" y="1200" width="{w}" height="{h - 1200}" fill="{L.lg((0, "#a8724a"), (1, "#4a2e1a"))}"/>')
    L.add('<path d="M380 1210 L380 960 L700 960 L700 1210" fill="none" stroke="#5a3a1e" stroke-width="40"/>'
          '<rect x="400" y="980" width="280" height="230" fill="#0a0604"/>'
          f'<rect x="340" y="935" width="400" height="40" fill="{L.lg((0, "#9a6a3a"), (1, "#4a2e14"))}"/>')
    for k, x in enumerate((60, 860)):
        L.add(f'<rect x="{x}" y="1080" width="170" height="130" fill="#c89a6a"/><path d="M{x - 15} 1085 L{x + 85} 1020 L{x + 185} 1085 Z" fill="#8a5a3a"/>'
              f'<rect x="{x + 70}" y="1140" width="34" height="70" fill="#3a2410"/>')
    L.add(L.polvo(40, 0, 1200, w, 1700, "#ffe6c0", 2.2, 0.4, sem))
    return {"suelo": 1420}


ROSA = _pj(nombre="rosa", fem=True, peinado="coleta", pelo="#1a100a", piel=PIEL2, edad=24, iris="#3a2414", labio="#a8524a",
           top=mat("#b8344a", "#e2607a", "#6a1424"), prenda="chaqueta", pant=mat("#2a3a6a", "#4a5a9a", "#141c36"),
           bota=mat("#2a1d14"), casco=CASCO_M)


def rosa_pie(n, pose=0, ex="sonrisa", casco=False, luz=MINA):
    z = IP._cuadro(n, 520, 940, luz)
    u, h, w = 104, 940, 520
    suelo = h - 25
    Pv = (w / 2, suelo - pie_suelo(u))
    sombra_suelo(z, w / 2, suelo - 6, 1.3 * u)
    br = [[dict(lado="L", a1=-7, a2=-3, mano=dict(t="lado", c=0.45, pal=1)), dict(lado="R", a1=7, a2=3, mano=dict(t="lado", c=0.45, pal=-1))],
          [dict(lado="L", obj=(Pv[0] + 0.3 * u, Pv[1] - 1.0 * u), flex=-1, ah=80, mano=dict(t="lado", c=0.5, pal=1)),
           dict(lado="R", obj=(Pv[0] - 0.25 * u, Pv[1] - 1.1 * u), flex=1, ah=-80, mano=dict(t="lado", c=0.5, pal=-1), z=31)]][pose]
    figura(z, Pv, u, ROSA, "frente", cab=dict(ex=ex, ang=0, casco=casco, frontal="off" if casco else None), brazos=br,
           piernas=[dict(lado="L", a1=-3, a2=-1, pie=dict(vista="frente")), dict(lado="R", a1=4, a2=1, pie=dict(vista="frente"))])
    z.guardar()
    return _a(n)


def silueta(src, dst, color="0 0 0"):
    """La misma pieza, rellena de un color plano (la sombra que se queda atrás)."""
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i0 = t.index(">") + 1
    w, h = [float(x) for x in t.split('viewBox="0 0 ')[1].split('"')[0].split()]
    r, g, b = color.split()
    d = (f'<filter id="sil_{dst}" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="0 0 0 0 {r}  0 0 0 0 {g}  0 0 0 0 {b}  0 0 0 0.92 0"/>'
         f'<feGaussianBlur stdDeviation="3"/></filter>')
    cuerpo = f'<g filter="url(#sil_{dst})"><svg x="0" y="0" width="{w:.0f}" height="{h:.0f}" viewBox="0 0 {w:.0f} {h:.0f}">{t[i0:t.rfind("</svg>")]}</svg></g>'
    ilus.guardar(dst, cuerpo, w, h, d)
    return _a(dst)


def casa_potosi(n="casa_potosi"):
    """Casa colonial blanca de dos plantas con balcón de madera (la mejor de Potosí)."""
    w, h = 900, 760
    d = ilus.lg("cp_m", (0, "#f4ece0"), (1, "#c8bca8")) + ilus.lg("cp_t", (0, "#b8563a"), (1, "#6a2a18")) + ilus.lg("cp_w", (0, "#8a5a30"), (1, "#3a2210"))
    b = ['<ellipse cx="450" cy="745" rx="430" ry="16" fill="#000" opacity="0.35"/>',
         '<rect x="60" y="180" width="780" height="560" fill="url(#cp_m)"/>',
         '<path d="M30 190 L450 40 L870 190 Z" fill="url(#cp_t)"/>',
         '<rect x="150" y="300" width="600" height="40" fill="url(#cp_w)"/>']
    for x in (170, 330, 490, 650):
        b.append(f'<rect x="{x}" y="230" width="80" height="70" fill="#3a2a1e"/><rect x="{x + 6}" y="236" width="68" height="58" fill="#ffd890" opacity="0.8"/>')
    for k in range(13):
        b.append(f'<rect x="{160 + k * 46}" y="340" width="10" height="80" fill="#5a3a1e"/>')
    b.append('<rect x="150" y="415" width="600" height="14" fill="url(#cp_w)"/>')
    b.append('<path d="M370 740 L370 560 C370 500 530 500 530 560 L530 740 Z" fill="url(#cp_w)"/><circle cx="510" cy="650" r="8" fill="#e8c060"/>')
    for x in (120, 640):
        b.append(f'<rect x="{x}" y="520" width="130" height="120" fill="#3a2a1e"/><rect x="{x + 8}" y="528" width="114" height="104" fill="#ffd890" opacity="0.75"/>')
    ilus.guardar(n, "".join(b), w, h, d)
    return _a(n)


def bg_calle_noche(L, sem=421, abierta=False):
    """Calle de Potosí de noche: casas de adobe con balcones, farol, cerro al fondo y, en el centro, la puerta de Mateo.
    Suelo: y = 1420. `abierta`: la puerta abierta, sin nadie, con luz de dentro."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#060a1c"), (0.6, "#1a2448"), (1, "#2a3050")), h=1000))
    for _ in range(60):
        L.add(f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, 600):.0f}" r="{r.uniform(1, 2.4):.1f}" fill="#ffffff" opacity="{r.uniform(0.3, 0.9):.2f}"/>')
    L.add(f'<path d="M100 900 L470 380 C510 340 570 340 610 380 L980 900 Z" fill="#1a1020" opacity="0.9"/>')
    for x0, ww, hh, col in ((-40, 360, 820, "#5a4a5a"), (720, 400, 860, "#4a3e52")):
        L.add(f'<rect x="{x0}" y="{1420 - hh}" width="{ww}" height="{hh}" fill="{col}"/>')
        for k in range(3):
            L.add(f'<rect x="{x0 + 60 + k * 100}" y="{1420 - hh + 120}" width="60" height="90" fill="#ffd890" opacity="{r.choice([0.15, 0.6, 0.8])}"/>')
        L.add(f'<rect x="{x0 + 30}" y="{1420 - hh + 260}" width="{ww - 60}" height="24" fill="#3a2210"/>')
    L.add(f'<rect x="300" y="620" width="480" height="800" fill="{L.lg((0, "#8a7a8a"), (1, "#5a4a5a"))}"/>')
    L.add(f'<path d="M280 630 L540 520 L800 630 Z" fill="#4a1e18"/>')
    if abierta:
        L.add('<path d="M440 1420 L440 1080 C440 1010 640 1010 640 1080 L640 1420 Z" fill="#ffcf8a"/>')
        L.add('<path d="M440 1420 L440 1080 C440 1040 470 1020 470 1020 L470 1420 Z" fill="#3a2210"/>')
        L.add(L.luz(540, 1300, 260, 200, "#ffcf8a", 0.6))
    else:
        L.add(f'<path d="M440 1420 L440 1080 C440 1010 640 1010 640 1080 L640 1420 Z" fill="{L.lg((0, "#7a4a24"), (1, "#3a2210"))}"/>'
              '<circle cx="610" cy="1250" r="10" fill="#e8c060"/>')
    L.add('<rect x="380" y="760" width="90" height="110" fill="#ffd890" opacity="0.7"/><rect x="610" y="760" width="90" height="110" fill="#ffd890" opacity="0.25"/>')
    L.add(f'<rect x="0" y="1420" width="{w}" height="{h - 1420}" fill="{L.lg((0, "#3a3440"), (1, "#141018"))}"/>')
    for k in range(14):
        y = 1430 + k * k * 2.6
        L.add(f'<path d="M0 {y:.0f} L{w} {y:.0f}" stroke="#0a080c" stroke-width="2" opacity="0.5"/>')
    L.add('<rect x="900" y="980" width="14" height="440" fill="#1a1414"/><path d="M880 960 L934 960 L924 1000 L890 1000 Z" fill="#2a2020"/>')
    L.add(L.luz(907, 990, 220, 260, "#ffcf8a", 0.55))
    L.add(L.oscuridad(540, 1100, 900, 1200, color="#03020a", op=0.55, medio=0.3))
    return {"suelo": 1420}


def generar_p2(dirsvg):
    ilus.OUT = dirsvg
    rosa_pie("rosa_pie", 0, "sonrisa", luz=dict(luz=(-0.7, -0.7), rim="#ffffff"))
    rosa_pie("rosa_casco", 1, "sonrisa", casco=True, luz=dict(luz=(-0.5, -0.8), rim="#ffcf8a"))
    _a(busto("rosa_cara", ROSA, "sonrisa", luz=dict(luz=(-0.7, -0.7), rim="#ffffff")))
    _a(busto("rosa_casco_cara", ROSA, "sonrisa", casco=True, frontal="off", luz=dict(luz=(-0.5, -0.8), rim="#ffcf8a")))
    de_pie("mateo_feliz", MATEO, 0, "sonrisa")
    de_pie("mateo_plata", MATEO, 1, "sonrisa", luz=dict(luz=(-0.7, -0.7), rim="#ffffff"), frontal="off")
    _a(busto("mateo_serio", MATEO, "pensativo", casco=True, frontal="on", luz=MINA))
    _a(busto("mateo_susto", MATEO, "sorpresa", casco=False, luz=dict(luz=(-0.4, -0.9), rim="#9fc4ff")))
    _a(busto("mateo_vela", MATEO, "cansado", casco=False, luz=ABAJO))
    silueta("mateo_pie", "mateo_sombra")
    casa_potosi()
    for i, (k, nombre) in enumerate((({}, "bg_calle_noche"), ({"abierta": True}, "bg_calle_puerta"))):
        L = IE.Lienzo(nombre, 1080, 1920, 9800 + i * 13)
        bg_calle_noche(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


def generar(dirsvg):
    T04.generar(dirsvg)
    ilus.OUT = dirsvg
    de_pie("mateo_pie", MATEO, 0, "neutra")
    de_pie("mateo_rie_pie", MATEO, 2, "rie")
    de_pie("aurelio_pie", AURELIO, 1, "concentrada")
    de_pie("aurelio_cruz", AURELIO, 2, "pensativo", luz=dict(luz=(-0.7, -0.7), rim="#ffffff"))
    camina("mateo_camina_a", MATEO, "a"); camina("mateo_camina_b", MATEO, "b")
    _a(busto("mateo_cara", MATEO, "sonrisa", casco=True, frontal="on", luz=MINA))
    _a(busto("mateo_rie", MATEO, "rie", casco=True, frontal="on", luz=MINA))
    _a(busto("mateo_miedo", MATEO, "miedo", casco=True, frontal="off", luz=ABAJO))
    _a(busto("mateo_grita", MATEO, "agobio", casco=True, frontal="off", luz=ABAJO))
    _a(busto("mateo_piensa", MATEO, "pensativo", casco=True, frontal="off", luz=ABAJO))
    _a(busto("aurelio_cara", AURELIO, "concentrada", casco=True, frontal="on", luz=MINA))
    _a(busto("aurelio_habla", AURELIO, "habla", casco=True, frontal="on", luz=MINA))
    tio(); tio("tio_sin_coca", coca=False, brasa=False); tio("tio_oscuro", coca=False, oscuro=True)
    ojos_brasa(); coca(); cigarro(); pico(); plata(); botella()
    roca("roca_a", 1); roca("roca_b", 2, 300, 260); roca("roca_c", 3, 420, 330)
    for i, (f, k, nombre) in enumerate(((bg_mina, {}, "bg_mina"), (bg_mina, {"oscura": True}, "bg_mina_oscura"), (bg_cerro, {}, "bg_cerro"))):
        L = IE.Lienzo(nombre, 1080, 1920, 9700 + i * 13)
        info = f(L, **k)
        L.guardar(dirsvg, nombre)
        print(nombre, info)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
