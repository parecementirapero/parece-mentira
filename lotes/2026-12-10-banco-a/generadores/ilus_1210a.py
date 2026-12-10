"""Ilustraciones del lote 2026-12-10-banco-a (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
algunas piezas de los bancos del 2026-12-09 (cargadas por ruta) y añade solo las piezas nuevas:
01 el hielo de los cráteres de la Luna · 02 la nutria marina y su piedra · 03 los muros sin mortero de Machu Picchu.
Uso: python3 ilus_1210a.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
import ilus_personajes as IP  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL3, mix, figura, pie_suelo  # noqa: E402


def _carga(nombre, lote):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(RAIZ, "lotes", lote, "generadores", nombre + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


T03 = _carga("ilus_1203t", "2026-12-03-tarde")
T25 = T03.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
NOCHE = dict(luz=(-0.4, -0.9), rim="#9fc4ff")
ANDES = dict(luz=(-0.7, -0.7), rim="#fff0c8")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _encima(src, dst, svg):
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


def _poli(pts):
    return "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts) + " Z"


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


# =========================================================================== 01 · hielo en la Luna
def _crateres(z, cx, cy, R, r, n, rmin, rmax, zona=None):
    out = []
    for _ in range(n):
        a, rr = r.uniform(0, 2 * math.pi), R * math.sqrt(r.uniform(0, 0.92))
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        if zona and not zona(x, y):
            continue
        c = r.uniform(rmin, rmax)
        out.append(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(c)}" fill="#8a8984" opacity="0.55"/>'
                   f'<circle cx="{F(x + c * 0.18)}" cy="{F(y + c * 0.18)}" r="{F(c * 0.82)}" fill="#6a6a66" opacity="0.55"/>'
                   f'<path d="M{F(x - c * 0.8)} {F(y + c * 0.4)} A{F(c)} {F(c)} 0 0 0 {F(x + c * 0.5)} {F(y + c * 0.85)}" stroke="#e8e6de" stroke-width="{F(max(1.5, c * 0.12))}" fill="none" opacity="0.6"/>')
    z(*out)


def luna_polos(n="luna_polos"):
    """La Luna (800×800, radio 340) iluminada de lado; en los dos polos, cráteres con el fondo negro (sombra eterna)."""
    z = Lz(n, 800, 800, **FRIO)
    R, cx, cy = 340, 400, 400
    cl = z.clip(f"M{cx - R} {cy} A{R} {R} 0 1 0 {cx + R} {cy} A{R} {R} 0 1 0 {cx - R} {cy} Z")
    z(f'<circle cx="{cx}" cy="{cy}" r="{R + 30}" fill="{z.rad((cx, cy), R + 30, [(0.88, "#dfe6ee", 0.35), (1, "#dfe6ee", 0)])}"/>',
      f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((300, 330), R * 1.2, [(0, "#efede6"), (0.6, "#c9c7c0"), (1, "#8e8d88")])}"/>',
      f'<g clip-path="{cl}">')
    r = random.Random(11)
    for (mx, my, rx, ry) in ((330, 300, 120, 80), (470, 420, 90, 70), (300, 470, 70, 50), (520, 260, 60, 40)):   # mares
        z(f'<ellipse cx="{mx}" cy="{my}" rx="{rx}" ry="{ry}" fill="#9a9a96" opacity="0.45"/>')
    _crateres(z, cx, cy, R, r, 90, 5, 22)
    # polos: cráteres en sombra eterna (fondo negro, borde iluminado)
    for py, sg in ((cy + R - 40, -1), (cy - R + 40, 1)):
        for k in range(7):
            x = cx + r.uniform(-150, 150)
            y = py + sg * r.uniform(0, 45)
            c = r.uniform(16, 34)
            z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(c)}" ry="{F(c * 0.45)}" fill="#05070c"/>',
              f'<path d="M{F(x - c)} {F(y)} A{F(c)} {F(c * 0.45)} 0 0 1 {F(x + c)} {F(y)}" stroke="#f4f2ea" stroke-width="3" fill="none" opacity="0.8"/>')
    # terminador: la mitad derecha en sombra
    z(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.lin((cx - R, 0), (cx + R, 0), [(0, "#000000", 0), (0.55, "#000000", 0.0), (0.78, "#06080e", 0.55), (1, "#06080e", 0.88)])}"/>',
      '</g>',
      f'<path d="M{cx - R * 0.8} {cy - R * 0.45} Q{cx - R * 0.6} {cy - R * 0.85} {cx - R * 0.1} {cy - R * 0.97}" stroke="#ffffff" stroke-width="8" fill="none" opacity="0.35" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def crater_corte(n="crater_corte", hielo=False):
    """Cráter de un polo de la Luna cortado por la mitad (1000×640). El sol rasante de la izquierda solo toca el borde derecho:
    el fondo queda en sombra para siempre. `hielo`: brillos de agua helada en el fondo."""
    w, h = 1000, 640
    z = Lz(n, w, h, **FRIO)
    sup = "M0 210 L130 205 Q200 190 240 200 Q330 250 380 420 Q430 520 500 530 Q580 532 640 440 Q700 300 760 190 Q800 170 860 196 L1000 200 L1000 640 L0 640 Z"
    z(f'<path d="{sup}" fill="{z.lin((0, 200), (0, 640), [(0, "#8d8b86"), (0.4, "#5e5d5a"), (1, "#2a2a2c")])}"/>')
    cl = z.clip(sup)
    r = random.Random(4)
    z(f'<g clip-path="{cl}">')
    for k in range(9):   # estratos del suelo
        y = 300 + k * 38
        z(f'<path d="M0 {y} Q250 {y + r.uniform(-14, 14)} 500 {y + 40} T1000 {y + r.uniform(-10, 10)}" stroke="#3a3a3c" stroke-width="{F(r.uniform(2, 5))}" fill="none" opacity="0.5"/>')
    for _ in range(70):
        x, y = r.uniform(0, w), r.uniform(260, 640)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(3, 14))}" ry="{F(r.uniform(2, 7))}" fill="{r.choice(("#9a9894", "#2e2e30", "#6a6966"))}" opacity="0.6"/>')
    z('</g>')
    # sombra eterna: el cuenco por debajo del rayo rasante que entra desde el borde izquierdo
    z(f'<path d="M240 200 Q330 250 380 420 Q430 520 500 530 Q580 532 640 440 Q690 330 724 258 Z" fill="{z.lin((240, 200), (600, 530), [(0, "#0a0e1a", 0.92), (1, "#04060c", 0.97)])}"/>',
      '<path d="M380 420 Q430 520 500 530 Q580 532 640 440" stroke="#1a2236" stroke-width="5" fill="none"/>')
    # pared derecha iluminada (rasante) y borde
    z(f'<path d="M724 258 Q740 222 760 190 Q800 170 860 196 L1000 200 L1000 214 L860 210 Q810 190 772 212 Q752 236 736 266 Z" fill="#f2efe6" opacity="0.85"/>',
      '<path d="M0 210 L130 205 Q200 190 240 200" stroke="#cfcdc6" stroke-width="5" fill="none" opacity="0.7"/>')
    if hielo:
        for _ in range(46):
            x = r.uniform(330, 660)
            y = 520 - 0.0024 * (x - 500) ** 2 + r.uniform(-30, 8)
            s = r.uniform(3, 9)
            z(f'<path d="M{F(x - s)} {F(y)} L{F(x)} {F(y - s * 1.6)} L{F(x + s)} {F(y)} L{F(x)} {F(y + s * 1.6)} Z" fill="{r.choice(("#bff8ff", "#7fe8ff", "#ffffff"))}" opacity="{r.uniform(0.6, 1):.2f}"/>')
        z(f'<ellipse cx="500" cy="505" rx="150" ry="34" fill="{z.rad((500, 505), 150, [(0, "#4fe6ff", 0.55), (1, "#4fe6ff", 0)])}"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_polo_luna(L, sem=1301):
    """Polo sur de la Luna: cielo negro con estrellas, el Sol rozando el horizonte (izquierda), sombras larguísimas y un cráter negro delante."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect("#020308"), L.polvo(260, 0, 0, w, 1000, "#ffffff", 2.2, 0.8, sem))
    L.add(L.brillo(60, 1000, 380, 260, "#fff2c8", 0.55), L.brillo(60, 1000, 60, 60, "#ffffff", 1.0, nucleo=0.5))
    # horizonte lejano y colinas
    L.add(f'<path d="M-20 1010 Q200 960 420 990 Q640 1020 820 970 Q960 940 1100 980 L1100 1940 L-20 1940 Z" fill="{L.lg((0, "#9a9892"), (0.25, "#6a6964"), (1, "#3a3a3a"))}"/>')
    L.add(f'<path d="M-20 1010 Q200 960 420 990 Q640 1020 820 970 Q960 940 1100 980" stroke="#fff2d8" stroke-width="5" fill="none" opacity="0.8"/>')
    for k in range(14):   # sombras largas de las piedras hacia la derecha
        x, y = r.uniform(0, 900), r.uniform(1030, 1150)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(6, 16):.0f}" ry="{r.uniform(4, 8):.0f}" fill="#d8d6ce"/>',
              f'<path d="M{x + 8:.0f} {y - 3:.0f} L{x + r.uniform(120, 300):.0f} {y + 2:.0f} L{x + 8:.0f} {y + 6:.0f} Z" fill="#0a0b10" opacity="0.7"/>')
    # gran cráter delante: borde lejano iluminado, dentro negro
    L.add(f'<path d="M-40 1240 Q540 1110 1120 1240 L1120 1940 L-40 1940 Z" fill="{L.lg((0, "#5a5955"), (1, "#2a2a2a"))}"/>',
          f'<ellipse cx="540" cy="1420" rx="520" ry="190" fill="#04060b"/>',
          f'<path d="M20 1420 Q60 1240 540 1230 Q1020 1240 1060 1420" stroke="#e8e4d8" stroke-width="6" fill="none" opacity="0.55"/>',
          f'<path d="M560 1232 Q900 1240 1040 1360 L1000 1370 Q880 1270 560 1256 Z" fill="#cfcbc0" opacity="0.6"/>')
    L.add(L.polvo(60, 0, 1600, w, 1920, "#8a8984", 6, 0.6, sem + 1))
    L.add(L.oscuridad(540, 1100, 900, 1300, "#020308", 0.6, 0.0, 0.2))
    return {}


def nube_impacto(n="nube_impacto"):
    """Nube que levanta el impacto (900×900): abanico de polvo gris desde abajo, con granos de hielo que brillan."""
    w, h = 900, 900
    z = Lz(n, w, h, **FRIO)
    r = random.Random(7)
    z(f'<path d="M450 880 L60 120 Q450 -40 840 120 Z" fill="{z.rad((450, 880), 820, [(0, "#d8d4ca", 0.95), (0.5, "#a8a49a", 0.55), (1, "#a8a49a", 0)])}"/>')
    z('<g filter="url(#blur8)">')
    for _ in range(26):
        a = math.radians(r.uniform(-62, 62) - 90)
        d = r.uniform(250, 760)
        x, y = 450 + d * math.cos(a), 880 + d * math.sin(a)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(40, 90))}" fill="#bdb8ac" opacity="{r.uniform(0.25, 0.5):.2f}"/>')
    z('</g>')
    for _ in range(26):   # rayos de material
        a = math.radians(r.uniform(-58, 58) - 90)
        d = r.uniform(400, 800)
        z(f'<path d="M450 880 L{F(450 + d * math.cos(a))} {F(880 + d * math.sin(a))}" stroke="#e8e4da" stroke-width="{F(r.uniform(2, 6))}" opacity="0.35"/>')
    for _ in range(110):   # granos de hielo
        a = math.radians(r.uniform(-60, 60) - 90)
        d = r.uniform(120, 780)
        x, y = 450 + d * math.cos(a), 880 + d * math.sin(a)
        s = r.uniform(3, 9)
        z(f'<path d="M{F(x - s)} {F(y)} L{F(x)} {F(y - s * 1.5)} L{F(x + s)} {F(y)} L{F(x)} {F(y + s * 1.5)} Z" fill="{r.choice(("#bff8ff", "#7fe8ff", "#ffffff"))}" opacity="{r.uniform(0.6, 1):.2f}"/>')
    z(f'<ellipse cx="450" cy="860" rx="160" ry="40" fill="{z.rad((450, 860), 160, [(0, "#fff4d8", 0.9), (1, "#fff4d8", 0)])}"/>')
    z.guardar(textura=False)
    return _a(n)


def avion_telescopio(n="avion_telescopio", abierto=True):
    """Avión de pasajeros grande, de perfil y hacia la izquierda (1400×560), con una compuerta abierta detrás del ala
    por la que asoma un telescopio. Blanco con franja azul, sin letras ni marcas."""
    w, h = 1400, 560
    z = Lz(n, w, h, **SOL)
    fus = "M60 300 Q70 250 150 235 Q220 180 330 175 L470 175 Q520 200 560 212 L1180 212 Q1260 214 1330 160 L1370 150 L1340 300 Q1300 330 1180 340 L200 340 Q90 338 60 300 Z"
    z('<path d="M1180 214 L1250 40 L1330 40 L1300 214 Z" fill="#2a5aa0"/>',   # deriva
      '<path d="M1180 290 L1370 250 L1390 280 L1200 320 Z" fill="#c8ccd2"/>')   # estabilizador
    z(f'<path d="{fus}" fill="{z.lin((0, 175), (0, 340), [(0, "#ffffff"), (0.55, "#eef1f5"), (1, "#a8b0bc")])}"/>',
      '<path d="M90 302 L1320 302" stroke="#2a5aa0" stroke-width="12"/>',
      '<path d="M110 262 Q130 246 165 244 L178 262 Z" fill="#1a2a40"/>')
    for k in range(26):   # ventanillas
        x = 240 + k * 34
        if 760 < x < 900:
            continue
        z(f'<rect x="{x}" y="250" width="14" height="18" rx="6" fill="#2a3a52"/>')
    if abierto:   # compuerta con el telescopio
        z('<path d="M770 216 L900 216 L900 296 L770 296 Z" fill="#0c1420"/>',
          '<path d="M900 216 L940 150 L960 160 L912 222 Z" fill="#dfe3e8"/>',
          '<g transform="rotate(-28 835 262)"><rect x="770" y="232" width="190" height="62" rx="10" fill="#3a4250"/>'
          '<rect x="940" y="228" width="34" height="70" rx="6" fill="#2a2f3a"/><ellipse cx="974" cy="263" rx="8" ry="32" fill="#7fe8ff" opacity="0.8"/></g>')
    # ala y motores
    z(f'<path d="M520 300 L760 300 L980 440 L900 446 Z" fill="{z.lin((520, 300), (980, 446), [(0, "#c8ccd2"), (1, "#8a929e")])}"/>',
      f'<path d="M640 336 Q640 316 700 316 L790 316 Q800 336 790 356 L700 356 Q640 356 640 336 Z" fill="{z.lin((0, 316), (0, 356), [(0, "#d8dde4"), (1, "#7a8290")])}"/>',
      '<ellipse cx="644" cy="336" rx="8" ry="18" fill="#222"/>',
      f'<path d="M780 376 Q780 360 830 360 L900 360 Q908 376 900 392 L830 392 Q780 392 780 376 Z" fill="{z.lin((0, 360), (0, 392), [(0, "#d8dde4"), (1, "#7a8290")])}"/>',
      '<ellipse cx="784" cy="376" rx="7" ry="15" fill="#222"/>',
      '<path d="M150 238 Q300 180 470 178" stroke="#ffffff" stroke-width="5" fill="none" opacity="0.8"/>')
    z.guardar(textura=True)
    return _a(n)


def surtidor(n="surtidor"):
    """Surtidor de combustible del futuro (420×820): cuerpo blanco con franja cian, pantalla, manguera y boquerel. Sin letras."""
    w, h = 420, 820
    z = Lz(n, w, h, **FRIO)
    sombra_suelo(z, 190, 790, 170)
    z(f'<rect x="60" y="120" width="260" height="670" rx="30" fill="{z.lin((60, 0), (320, 0), [(0, "#ffffff"), (0.6, "#e2e8ee"), (1, "#9aa6b4")])}"/>',
      f'<rect x="60" y="120" width="260" height="70" rx="30" fill="#2ff3ff" opacity="0.9"/>',
      f'<rect x="96" y="230" width="188" height="130" rx="14" fill="{z.lin((0, 230), (0, 360), [(0, "#0b2a3a"), (1, "#04121c")])}"/>',
      '<path d="M190 262 Q160 300 160 320 Q160 345 190 345 Q220 345 220 320 Q220 300 190 262 Z" fill="#2ff3ff"/>',
      '<rect x="96" y="400" width="188" height="16" rx="8" fill="#c8d0da"/>',
      '<rect x="60" y="740" width="260" height="50" rx="10" fill="#7a8698"/>',
      '<path d="M320 470 Q400 480 390 600 Q380 700 330 720" stroke="#1e2630" stroke-width="20" fill="none" stroke-linecap="round"/>',
      '<path d="M300 440 L345 440 L360 470 L340 500 L300 500 Z" fill="#2a3440"/>',
      '<path d="M84 140 L84 760" stroke="#ffffff" stroke-width="6" opacity="0.7"/>')
    z.guardar(textura=True)
    return _a(n)


def molecula2(n, color, luzc, r_=90):
    """Molécula de dos átomos iguales (O₂ en rojo, H₂ en blanco), 420×260."""
    z = Lz(n, 420, 260, **SOL)
    for x in (140, 280):
        z(f'<circle cx="{x}" cy="130" r="{r_}" fill="{z.rad((x - 30, 100), r_ * 1.1, [(0, luzc), (0.7, color), (1, mix(color, "#000000", 0.4))])}"/>',
          f'<ellipse cx="{x - 28}" cy="{130 - r_ * 0.45}" rx="{r_ * 0.35}" ry="{r_ * 0.2}" fill="#ffffff" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


# =========================================================================== 02 · la nutria marina
PELO_N = "#4a3324"
PELO_L = "#7a5a40"
PELO_S = "#2a1c12"
CARA_N = "#cfc3b2"


def _bigotes(z, x, y, lado=-1, n=5, largo=90):
    for k in range(n):
        a = math.radians(170 + (k - n / 2) * 9) if lado < 0 else math.radians(10 + (k - n / 2) * 9)
        z(f'<path d="M{F(x)} {F(y + k * 3)} Q{F(x + math.cos(a) * largo * 0.5)} {F(y + math.sin(a) * largo * 0.5 + 4)} {F(x + math.cos(a) * largo)} {F(y + math.sin(a) * largo + 10)}" '
          f'stroke="#f4f0e6" stroke-width="2.2" fill="none" opacity="0.85"/>')


def _pelaje(z, d, r, n=140, x0=0, x1=1000, y0=0, y1=1000, c1="#6a4a34", c2="#2a1c12"):
    cl = z.clip(d)
    s = f'<g clip-path="{cl}">'
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        a = r.uniform(-0.4, 0.4)
        s += f'<path d="M{F(x)} {F(y)} q{F(6 + a * 10)} {F(-10)} {F(14)} {F(-16)}" stroke="{r.choice((c1, c2))}" stroke-width="2.4" fill="none" opacity="{r.uniform(0.3, 0.6):.2f}"/>'
    z(s + "</g>")


def _cabeza_nutria(z, cx, cy, R, mira=-1, ang=0):
    """Cabeza de nutria marina de perfil (mira a la izquierda si mira=-1): cara clara, hocico, nariz, ojo, oreja y bigotes."""
    z(f'<g transform="rotate({ang} {F(cx)} {F(cy)})">')
    z(f'<ellipse cx="{F(cx - mira * R * 0.55)}" cy="{F(cy - R * 0.62)}" rx="{F(R * 0.16)}" ry="{F(R * 0.12)}" fill="#6a5a48"/>',
      f'<ellipse cx="{F(cx)}" cy="{F(cy)}" rx="{F(R)}" ry="{F(R * 0.86)}" fill="{z.rad((cx + mira * R * 0.3, cy - R * 0.35), R * 1.5, [(0, "#f2eadc"), (0.55, CARA_N), (1, "#7a6a58")])}"/>')
    hx, hy = cx + mira * R * 0.78, cy + R * 0.22
    z(f'<ellipse cx="{F(hx)}" cy="{F(hy)}" rx="{F(R * 0.48)}" ry="{F(R * 0.38)}" fill="{z.rad((hx, hy - R * 0.1), R * 0.5, [(0, "#fbf6ee"), (1, "#bfb09c")])}"/>',
      f'<ellipse cx="{F(hx + mira * R * 0.3)}" cy="{F(hy - R * 0.14)}" rx="{F(R * 0.16)}" ry="{F(R * 0.12)}" fill="#1a120c"/>',
      f'<path d="M{F(hx + mira * R * 0.3)} {F(hy - R * 0.02)} L{F(hx + mira * R * 0.28)} {F(hy + R * 0.14)} Q{F(hx + mira * R * 0.1)} {F(hy + R * 0.24)} {F(hx - mira * R * 0.06)} {F(hy + R * 0.16)}" stroke="#3a2a1e" stroke-width="{F(R * 0.035)}" fill="none"/>')
    ex, ey = cx + mira * R * 0.3, cy - R * 0.22
    z(f'<ellipse cx="{F(ex)}" cy="{F(ey)}" rx="{F(R * 0.12)}" ry="{F(R * 0.14)}" fill="#120c08"/>',
      f'<circle cx="{F(ex + mira * R * 0.03)}" cy="{F(ey - R * 0.05)}" r="{F(R * 0.045)}" fill="#ffffff"/>')
    _bigotes(z, hx + mira * R * 0.05, hy + R * 0.02, mira, 5, R * 0.95)
    z("</g>")


def nutria_espalda(n, fot="a"):
    """Nutria marina flotando boca arriba (1400×620), cabeza a la izquierda, con una piedra sobre el pecho.
    fot a: las patas arriba con la almeja · b: la almeja golpea la piedra (con chispas) · c: sin almeja, come tranquila."""
    w, h = 1400, 620
    z = Lz(n, w, h, **SOL)
    r = random.Random(21)
    agua = 400
    # cola y patas traseras (a la derecha)
    z(f'<path d="M1150 380 Q1260 350 1340 372 Q1350 392 1330 404 Q1250 410 1150 410 Z" fill="{PELO_S}"/>')
    for k, (x, a) in enumerate(((1080, -20), (1140, 10))):
        z(f'<g transform="rotate({a} {x} 330)"><path d="M{x - 30} 340 Q{x - 40} 260 {x - 20} 230 Q{x} 200 {x + 30} 230 Q{x + 46} 270 {x + 30} 340 Z" fill="{z.lin((x - 40, 0), (x + 40, 0), [(0, "#3a281c"), (1, "#5a4030")])}"/>'
          f'<path d="M{x - 18} 236 L{x - 10} 300 M{x} 226 L{x} 300 M{x + 18} 236 L{x + 10} 300" stroke="#20150e" stroke-width="3" opacity="0.6"/></g>')
    # cuerpo
    cuerpo = _suave([(200, 330), (320, 215), (540, 195), (800, 215), (1010, 260), (1170, 330), (1180, 400), (1000, 450), (700, 465), (420, 460), (260, 430)])
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 240), (0, 455), [(0, PELO_L), (0.45, PELO_N), (1, PELO_S)])}"/>')
    z(f'<path d="{_suave([(230, 300), (340, 220), (520, 205), (660, 228), (560, 280), (380, 300)])}" fill="{z.lin((200, 0), (640, 0), [(0, "#e0d4c2"), (0.6, "#bba88f", 0.8), (1, "#8a6a4e", 0)])}"/>')   # pecho claro
    _pelaje(z, cuerpo, r, 220, 160, 1180, 230, 460)
    z(f'<path d="M330 220 Q540 200 800 218 Q980 240 1110 300" stroke="#a88a6a" stroke-width="7" fill="none" opacity="0.6"/>')
    # piedra en el pecho
    z(f'<ellipse cx="470" cy="200" rx="74" ry="36" fill="{z.rad((450, 222), 80, [(0, "#b8b4aa"), (0.7, "#7c786e"), (1, "#4a4740")])}"/>',
      '<ellipse cx="448" cy="186" rx="26" ry="8" fill="#ffffff" opacity="0.35"/>')
    # cabeza
    _cabeza_nutria(z, 200, 268, 150, mira=-1, ang=-22)
    # brazos y almeja
    hombro = (360, 240)
    if fot == "a":
        mano = (500, 70)
    elif fot == "b":
        mano = (480, 150)
    else:
        mano = (330, 120)
    for dx in (-14, 14):
        z(f'<path d="M{hombro[0] + dx} {hombro[1]} Q{F((hombro[0] + mano[0]) / 2 + dx - 30)} {F(min(hombro[1], mano[1]) - 10)} {mano[0] + dx} {mano[1] + 10}" stroke="{PELO_N}" stroke-width="40" fill="none" stroke-linecap="round"/>')
    z(f'<ellipse cx="{mano[0] - 12}" cy="{mano[1] + 14}" rx="24" ry="20" fill="#3a281c"/><ellipse cx="{mano[0] + 16}" cy="{mano[1] + 14}" rx="24" ry="20" fill="#3a281c"/>')
    if fot in ("a", "b"):
        ax, ay = mano[0] + 2, mano[1] - 14 + (16 if fot == "b" else 0)
        z(f'<path d="M{ax - 46} {ay} Q{ax} {ay - 52} {ax + 46} {ay} Q{ax} {ay + 20} {ax - 46} {ay} Z" fill="{z.lin((0, ay - 40), (0, ay + 16), [(0, "#e8dcc4"), (1, "#8a7a5e")])}"/>',
          f'<path d="M{ax - 30} {ay - 8} Q{ax} {ay - 30} {ax + 30} {ay - 8} M{ax - 20} {ay - 18} Q{ax} {ay - 36} {ax + 20} {ay - 18}" stroke="#7a6a50" stroke-width="2.5" fill="none"/>')
        if fot == "b":
            for k in range(7):
                a = math.radians(200 + k * 22)
                z(f'<path d="M{F(470 + 80 * math.cos(a))} {F(180 + 60 * math.sin(a))} L{F(470 + 130 * math.cos(a))} {F(180 + 100 * math.sin(a))}" stroke="#fff6c8" stroke-width="7" stroke-linecap="round"/>')
            for k in range(5):
                z(f'<path d="M{420 + k * 26} {120 - (k % 2) * 18} l10 -14 l8 12 Z" fill="#d8ccb2"/>')
    else:
        z('<ellipse cx="330" cy="104" rx="30" ry="12" fill="#ffd2b0"/>')
    # agua delante (franja translúcida con olas)
    olas = "M0 {0} " + " ".join(f"Q{x + 35} {{1}} {x + 70} {{0}}" for x in range(0, 1400, 70))
    z(f'<path d="{olas.format(agua, agua - 14)} L1400 620 L0 620 Z" fill="{z.lin((0, agua), (0, 620), [(0, "#3a8ac0", 0.6), (0.6, "#1c5a90", 0.75), (1, "#0c3a6a", 0.0)])}"/>',
      f'<path d="{olas.format(agua, agua - 14)}" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def nutria_nada(n="nutria_nada"):
    """Nutria marina buceando hacia la izquierda y hacia abajo (1300×520), con burbujas."""
    w, h = 1300, 520
    z = Lz(n, w, h, **FRIO)
    r = random.Random(23)
    cuerpo = _suave([(180, 250), (330, 180), (600, 170), (900, 200), (1080, 240), (1100, 290), (900, 330), (600, 350), (330, 340), (200, 300)])
    z(f'<path d="M1060 250 Q1200 230 1280 260 Q1290 280 1270 290 Q1180 300 1060 300 Z" fill="{PELO_S}"/>',
      f'<path d="M1000 300 Q1080 380 1180 400 Q1190 420 1160 424 Q1060 420 970 330 Z" fill="#3a281c"/>')
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 170), (0, 350), [(0, PELO_L), (0.5, PELO_N), (1, PELO_S)])}"/>')
    _pelaje(z, cuerpo, r, 200, 170, 1100, 160, 360)
    z(f'<path d="M380 330 Q350 410 300 440 Q280 450 290 430 Q330 390 340 320 Z" fill="{PELO_N}"/>',
      f'<path d="M600 345 Q620 410 580 450 Q570 462 562 448 Q590 410 570 345 Z" fill="{PELO_N}"/>')
    _cabeza_nutria(z, 200, 250, 100, mira=-1, ang=10)
    z(f'<path d="M330 186 Q600 168 900 202" stroke="#b8a080" stroke-width="6" fill="none" opacity="0.5"/>')
    for _ in range(22):
        x, y, s = r.uniform(300, 1250), r.uniform(20, 200), r.uniform(5, 16)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(s)}" fill="none" stroke="#dff6ff" stroke-width="2.5" opacity="0.7"/><circle cx="{F(x - s * 0.3)}" cy="{F(y - s * 0.3)}" r="{F(s * 0.25)}" fill="#ffffff" opacity="0.7"/>')
    z.guardar(textura=True)
    return _a(n)


def nutria_cabeza(n="nutria_cabeza"):
    """Cabeza de nutria marina asomando del agua, de frente (480×440)."""
    w, h = 480, 440
    z = Lz(n, w, h, **SOL)
    cx, cy = 240, 200
    z(f'<path d="M90 330 Q100 250 140 220 L340 220 Q380 250 390 330 Z" fill="{PELO_N}"/>')
    z(f'<path d="{_suave([(110, 200), (150, 100), (240, 72), (330, 100), (370, 200), (330, 290), (240, 315), (150, 290)])}" fill="{z.rad((220, 160), 200, [(0, "#f2eadc"), (0.6, CARA_N), (1, "#8a7a68")])}"/>',
      '<ellipse cx="128" cy="118" rx="22" ry="16" fill="#6a5a48"/><ellipse cx="352" cy="118" rx="22" ry="16" fill="#6a5a48"/>',
      '<ellipse cx="190" cy="176" rx="17" ry="19" fill="#120c08"/><circle cx="184" cy="169" r="6" fill="#ffffff"/>',
      '<ellipse cx="290" cy="176" rx="17" ry="19" fill="#120c08"/><circle cx="284" cy="169" r="6" fill="#ffffff"/>',
      f'<ellipse cx="240" cy="238" rx="70" ry="48" fill="{z.rad((240, 225), 70, [(0, "#fbf6ee"), (1, "#c9b9a4")])}"/>',
      '<path d="M218 214 Q240 204 262 214 Q258 232 240 236 Q222 232 218 214 Z" fill="#1a120c"/>',
      '<path d="M240 236 L240 252 Q226 262 214 256 M240 252 Q254 262 266 256" stroke="#3a2a1e" stroke-width="3" fill="none"/>')
    _bigotes(z, 200, 246, -1, 4, 110)
    _bigotes(z, 280, 246, 1, 4, 110)
    olas = "M0 330 " + " ".join(f"Q{x + 30} 316 {x + 60} 330" for x in range(0, 480, 60))
    z(f'<path d="{olas} L480 440 L0 440 Z" fill="{z.lin((0, 330), (0, 440), [(0, "#3a8ac0", 0.6), (0.5, "#1c5a90", 0.55), (1, "#0c3a6a", 0.0)])}"/>',
      f'<path d="{olas}" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.7"/>')
    z.guardar(textura=True)
    return _a(n)


def nutria_bolsillo(n="nutria_bolsillo", piedra=True):
    """Primer plano del «bolsillo» (900×900): el brazo levantado y, debajo, el pliegue de piel suelta abierto,
    con la piedra y dos almejas asomando (o vacío)."""
    w, h = 900, 900
    z = Lz(n, w, h, **SOL)
    r = random.Random(25)
    fondo = "M0 0 L900 0 L900 900 L0 900 Z"
    z(f'<path d="{fondo}" fill="{z.rad((380, 420), 700, [(0, "#7a5a40"), (0.6, PELO_N), (1, PELO_S)])}"/>')
    _pelaje(z, fondo, r, 650, 0, 900, 0, 900, "#8a6a4c", "#2a1c12")
    # brazo levantado arriba a la izquierda
    z(f'<path d="M-40 380 Q120 200 300 60 L420 -40 L560 -40 Q420 150 260 360 Q180 460 60 520 Z" fill="{z.lin((0, 0), (500, 500), [(0, "#6a4a34"), (1, "#3a281c")])}"/>',
      f'<path d="M40 440 Q200 280 400 40" stroke="#a88a6a" stroke-width="8" fill="none" opacity="0.5"/>')
    # el pliegue (bolsillo): labio de piel y hueco oscuro
    z(f'<path d="M230 560 Q470 470 740 560 Q700 700 480 730 Q290 720 230 560 Z" fill="{z.rad((480, 600), 300, [(0, "#0e0804"), (0.8, "#1e140c"), (1, "#3a281c")])}"/>')
    if piedra:
        z(f'<ellipse cx="470" cy="590" rx="120" ry="66" fill="{z.rad((440, 565), 140, [(0, "#c4c0b6"), (0.65, "#86827a"), (1, "#4a4740")])}"/>',
          '<ellipse cx="430" cy="566" rx="42" ry="13" fill="#ffffff" opacity="0.4"/>',
          f'<path d="M600 600 Q650 556 700 600 Q650 620 600 600 Z" fill="#e2d6bc"/><path d="M290 610 Q330 572 372 606 Q330 624 290 610 Z" fill="#d8c8a8"/>')
    z(f'<path d="M230 560 Q480 680 740 560 Q720 640 640 690 Q480 760 330 700 Q250 650 230 560 Z" fill="{z.lin((0, 600), (0, 760), [(0, "#6a4a34"), (1, "#3a281c")])}"/>',
      '<path d="M236 566 Q480 690 736 566" stroke="#b89a78" stroke-width="7" fill="none" opacity="0.8"/>')
    _pelaje(z, "M230 560 Q480 680 740 560 Q720 640 640 690 Q480 760 330 700 Q250 650 230 560 Z", r, 160, 230, 740, 560, 760, "#9a7a5a", "#2a1c12")
    z.guardar(textura=True)
    return _a(n)


def piedra_nutria(n="piedra_nutria"):
    """Piedra redondeada de playa (320×220)."""
    z = Lz(n, 320, 220, **SOL)
    sombra_suelo(z, 160, 196, 130, op=0.3)
    z(f'<path d="{_suave([(30, 120), (80, 50), (180, 36), (280, 70), (300, 140), (230, 190), (110, 194), (40, 170)])}" fill="{z.rad((130, 80), 200, [(0, "#d2cec4"), (0.6, "#8e8a80"), (1, "#4e4a44")])}"/>',
      '<ellipse cx="130" cy="78" rx="52" ry="14" fill="#ffffff" opacity="0.4"/>')
    r = random.Random(3)
    for _ in range(30):
        z(f'<circle cx="{F(r.uniform(60, 270))}" cy="{F(r.uniform(60, 180))}" r="{F(r.uniform(1.5, 4))}" fill="{r.choice(("#5a564e", "#eeeae0"))}" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def almeja(n="almeja", rota=False):
    """Almeja (400×320). `rota`: la concha partida en dos y trozos sueltos, con la carne a la vista."""
    z = Lz(n, 400, 320, **SOL)
    sombra_suelo(z, 200, 290, 150, op=0.3)
    concha = "M40 200 Q60 60 200 50 Q340 60 360 200 Q300 260 200 262 Q100 260 40 200 Z"
    if not rota:
        z(f'<path d="{concha}" fill="{z.lin((0, 50), (0, 262), [(0, "#f2e8d2"), (0.6, "#c8b48e"), (1, "#7a6648")])}"/>')
        for k in range(7):
            y = 90 + k * 24
            z(f'<path d="M{60 + k * 2} {y + 80 - k * 8} Q200 {y - 10} {340 - k * 2} {y + 80 - k * 8}" stroke="#8a7656" stroke-width="3" fill="none" opacity="0.5"/>')
        z('<path d="M44 204 Q200 280 356 204" stroke="#5a4a32" stroke-width="5" fill="none"/>', '<ellipse cx="150" cy="96" rx="40" ry="12" fill="#ffffff" opacity="0.45"/>')
    else:
        z(f'<path d="M30 220 Q40 120 130 90 L170 150 L140 200 L190 262 Q90 262 30 220 Z" fill="{z.lin((0, 90), (0, 262), [(0, "#f2e8d2"), (1, "#8a7656")])}"/>',
          f'<path d="M370 220 Q360 120 270 90 L240 140 L270 190 L220 262 Q320 262 370 220 Z" fill="{z.lin((0, 90), (0, 262), [(0, "#e8dcc0"), (1, "#7a6648")])}"/>',
          f'<ellipse cx="200" cy="200" rx="70" ry="44" fill="{z.rad((190, 186), 80, [(0, "#ffd8c0"), (1, "#e09070")])}"/>',
          '<path d="M180 70 l22 -30 l18 26 Z M140 40 l14 -22 l12 20 Z M250 52 l20 -18 l8 24 Z" fill="#d8ccb2"/>')
    z.guardar(textura=True)
    return _a(n)


def pelo_corte(n="pelo_corte"):
    """El pelo de la nutria al microscopio (900×900): piel abajo, un bosque de pelos finísimos y el aire atrapado; el agua no pasa."""
    w, h = 900, 900
    z = Lz(n, w, h, **FRIO)
    r = random.Random(31)
    z(f'<rect x="0" y="0" width="900" height="900" fill="{z.lin((0, 0), (0, 900), [(0, "#0c3a6a"), (0.5, "#145a8a"), (1, "#0c3a6a")])}"/>')
    z(f'<rect x="0" y="300" width="900" height="460" fill="{z.lin((0, 300), (0, 760), [(0, "#cfefff", 0.15), (1, "#ffffff", 0.35)])}"/>')
    for k in range(420):   # pelos finos (subpelo)
        x = r.uniform(0, 900)
        z(f'<path d="M{F(x)} 760 Q{F(x + r.uniform(-20, 20))} {F(r.uniform(500, 600))} {F(x + r.uniform(-30, 30))} {F(r.uniform(360, 430))}" stroke="{r.choice(("#6a4a34", "#8a6a4c", "#4a3324"))}" stroke-width="{F(r.uniform(1.2, 2.4))}" fill="none" opacity="0.85"/>')
    for k in range(34):   # pelos largos de cobertura
        x = r.uniform(0, 900)
        z(f'<path d="M{F(x)} 760 Q{F(x + 40)} 400 {F(x + 160)} {F(r.uniform(250, 300))}" stroke="#3a281c" stroke-width="6" fill="none"/>')
    for _ in range(40):   # burbujas de aire
        x, y, s = r.uniform(20, 880), r.uniform(450, 740), r.uniform(6, 16)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(s)}" fill="#ffffff" opacity="0.45"/><circle cx="{F(x - s * 0.3)}" cy="{F(y - s * 0.3)}" r="{F(s * 0.3)}" fill="#ffffff" opacity="0.9"/>')
    z(f'<rect x="0" y="760" width="900" height="140" fill="{z.lin((0, 760), (0, 900), [(0, "#e8b8a0"), (0.3, "#c88a72"), (1, "#8a5a48")])}"/>',
      '<path d="M0 760 L900 760" stroke="#f6d4c0" stroke-width="6"/>')
    for _ in range(14):   # gotas de agua que no pasan
        x, y = r.uniform(40, 860), r.uniform(60, 220)
        z(f'<path d="M{F(x)} {F(y - 30)} Q{F(x + 22)} {F(y)} {F(x)} {F(y + 14)} Q{F(x - 22)} {F(y)} {F(x)} {F(y - 30)} Z" fill="#7fd8ff" opacity="0.8"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_kelp(L, sem=1302):
    """Bosque de algas gigantes bajo el mar: rayos de sol, tallos que suben, fondo de rocas con almejas y erizos."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#2a8ab8"), (0.35, "#145a8a"), (1, "#062038"))))
    for k in range(6):
        x = r.uniform(100, 1000)
        L.add(f'<path d="M{x:.0f} -20 L{x + 120:.0f} -20 L{x + 360:.0f} 1700 L{x + 160:.0f} 1700 Z" fill="#cfefff" opacity="{r.uniform(0.06, 0.13):.2f}"/>')
    L.add(L.bruma(900, 500, "#3a9ac8", 0.25))
    for k in range(7):   # tallos de algas gigantes con hojas largas
        x = 80 + k * 155 + r.uniform(-40, 40)
        lej = k % 2 == 1
        col, colc = ("#2a5a3a", "#3a7a4a") if lej else ("#5a6a1e", "#8a9a3a")
        op = 0.5 if lej else 0.95
        pts = [(x + math.sin(t * 3.0 + k) * 35, 1700 - t * 1780) for t in [i / 16 for i in range(17)]]
        d = "M" + " L".join(f"{px:.0f} {py:.0f}" for px, py in pts)
        L.add(f'<path d="{d}" stroke="{col}" stroke-width="{7 if lej else 10}" fill="none" opacity="{op}"/>')
        for m, (px, py) in enumerate(pts[1:]):
            if (m + k) % 3 == 2:
                continue
            s = 1 if (m + k) % 2 else -1
            lg = r.uniform(110, 170)
            L.add(f'<path d="M{px:.0f} {py:.0f} Q{px + s * lg * 0.5:.0f} {py - 50:.0f} {px + s * lg:.0f} {py - 10:.0f} Q{px + s * lg * 0.5:.0f} {py - 15:.0f} {px:.0f} {py:.0f} Z" fill="{colc}" opacity="{op}"/>',
                  f'<path d="M{px:.0f} {py:.0f} Q{px + s * lg * 0.5:.0f} {py - 32:.0f} {px + s * lg:.0f} {py - 10:.0f}" stroke="{col}" stroke-width="2" fill="none" opacity="{op}"/>',
                  f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="9" ry="12" fill="#c8a83a" opacity="{op * 0.9:.2f}"/>')
    # fondo de rocas
    L.add(f'<path d="M-20 1620 Q200 1560 420 1600 Q640 1640 860 1580 Q980 1560 1100 1600 L1100 1940 L-20 1940 Z" fill="{L.lg((0, "#5a6a6a"), (1, "#1a2a30"))}"/>')
    for _ in range(26):
        x, y = r.uniform(0, w), r.uniform(1620, 1900)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(30, 90):.0f}" ry="{r.uniform(16, 40):.0f}" fill="{r.choice(("#3a4a4a", "#6a7a72", "#2a3a3a"))}"/>')
    for _ in range(9):   # erizos
        x, y = r.uniform(40, 1040), r.uniform(1640, 1880)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="22" fill="#4a1a5a"/>' + "".join(
            f'<path d="M{x:.0f} {y:.0f} l{34 * math.cos(math.radians(a)):.0f} {34 * math.sin(math.radians(a)):.0f}" stroke="#6a2a7a" stroke-width="3"/>' for a in range(0, 360, 20)))
    for _ in range(12):   # almejas
        x, y = r.uniform(40, 1040), r.uniform(1650, 1890)
        L.add(f'<path d="M{x - 26:.0f} {y:.0f} Q{x:.0f} {y - 30:.0f} {x + 26:.0f} {y:.0f} Q{x:.0f} {y + 10:.0f} {x - 26:.0f} {y:.0f} Z" fill="#d8c8a8"/>')
    L.add(L.polvo(80, 0, 200, w, 1600, "#dff6ff", 3, 0.5, sem + 2))
    L.add(L.oscuridad(540, 900, 900, 1300, "#020a14", 0.6, 0.0, 0.2))
    return {}


# =========================================================================== 03 · Machu Picchu sin mortero
# muro de piedras poligonales: polígonos que encajan entre sí (lienzo 1000×720, todas las piezas con el mismo lienzo)
_V = {   # vértices compartidos
    "a": (0, 0), "b": (300, 0), "c": (560, 0), "d": (780, 0), "e": (1000, 0),
    "f": (0, 250), "g": (230, 210), "h": (330, 300), "i": (520, 230), "j": (640, 280), "k": (800, 220), "l": (1000, 260),
    "m": (0, 480), "n": (180, 470), "o": (360, 520), "p": (480, 430), "q": (690, 500), "r": (860, 450), "s": (1000, 500),
    "t": (0, 720), "u": (250, 720), "v": (560, 720), "w": (800, 720), "x": (1000, 720)}
PIEDRAS = [list("abhgf"), list("bcih"), list("cdkji"), list("delk"),
           list("fghonm"), list("hijqpo"), list("jklsrq"),
           list("mnut"), list("nopvu"), list("pqrwv"), list("rsxw")]


def _piedras_validas():
    out = []
    for p in PIEDRAS:
        pts = [_V[c] for c in p if c in _V]
        out.append(pts)
    return out


def _piedra_svg(z, pts, k, r, junta=7, tono=None):
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    ins = [(x + (cx - x) * junta / max(40, math.hypot(cx - x, cy - y)), y + (cy - y) * junta / max(40, math.hypot(cx - x, cy - y))) for x, y in pts]
    d = _suave(ins, 0.18)
    base = tono or r.choice(("#a8a49a", "#9c9a92", "#b2aea2", "#a09a8c", "#aaa69c"))
    z(f'<path d="{d}" fill="{z.rad((cx - 60, cy - 60), 300, [(0, mix(base, "#ffffff", 0.35)), (0.6, base), (1, mix(base, "#000000", 0.45))])}"/>')
    cl = z.clip(d)
    s = f'<g clip-path="{cl}">'
    for _ in range(40):
        s += f'<circle cx="{F(cx + r.uniform(-180, 180))}" cy="{F(cy + r.uniform(-150, 150))}" r="{F(r.uniform(1.5, 5))}" fill="{r.choice(("#6a665e", "#e8e4da", "#7a8a6a"))}" opacity="0.45"/>'
    for _ in range(3):
        x = cx + r.uniform(-120, 120)
        s += f'<path d="M{F(x)} {F(cy - 150)} q{F(r.uniform(-30, 30))} 150 {F(r.uniform(-20, 20))} 300" stroke="#5a564e" stroke-width="1.5" fill="none" opacity="0.35"/>'
    s += "</g>"
    z(s, f'<path d="{d}" fill="none" stroke="#efeadf" stroke-width="4" opacity="0.5" transform="translate(-2 -2)"/>',
      f'<path d="{d}" fill="none" stroke="#3a3630" stroke-width="3" opacity="0.5" transform="translate(2 2)"/>')


def muro_inca(n="muro_inca", solo=None, junta=7):
    """Muro inca de piedras poligonales sin mortero (1000×720). `solo`: índice de una piedra (las demás no se dibujan),
    para animarlas sueltas con el mismo lienzo: superpuestas en el mismo sitio rehacen el muro."""
    z = Lz(n, 1000, 720, **ANDES)
    r = random.Random(41)
    if solo is None:
        z('<rect x="0" y="0" width="1000" height="720" fill="#2a2620"/>')
    for k, pts in enumerate(_piedras_validas()):
        rr = random.Random(100 + k)
        if solo is None or solo == k:
            _piedra_svg(z, pts, k, rr, junta)
    z.guardar(textura=True)
    return _a(n)


def hoja_papel(n="hoja_papel"):
    z = Lz(n, 300, 400, **SOL)
    z(f'<path d="M20 20 L260 10 L280 380 L30 390 Z" fill="{z.lin((0, 0), (300, 400), [(0, "#ffffff"), (1, "#dcdcd4")])}"/>',
      '<path d="M260 10 L280 380" stroke="#b8b8b0" stroke-width="3"/>')
    z.guardar(textura=True)
    return _a(n)


def martillo_piedra(n="martillo_piedra"):
    """Percutor: piedra dura redondeada, oscura (300×260)."""
    z = Lz(n, 300, 260, **SOL)
    z(f'<path d="{_suave([(30, 130), (80, 40), (190, 30), (270, 100), (260, 190), (160, 236), (60, 210)])}" fill="{z.rad((110, 80), 220, [(0, "#7a7a7c"), (0.6, "#3e3e42"), (1, "#1a1a1e")])}"/>',
      '<ellipse cx="110" cy="76" rx="40" ry="12" fill="#ffffff" opacity="0.35"/>')
    z.guardar(textura=True)
    return _a(n)


def cincel_bronce(n="cincel_bronce"):
    z = Lz(n, 460, 120, **SOL)
    z(f'<path d="M20 44 L360 34 L440 58 L360 84 L20 76 Z" fill="{z.lin((0, 34), (0, 84), [(0, "#f0c070"), (0.5, "#c8862a"), (1, "#6a4210")])}"/>',
      '<path d="M30 46 L360 38" stroke="#fff0c0" stroke-width="4" opacity="0.7"/>')
    z.guardar(textura=True)
    return _a(n)


def rueda(n="rueda"):
    """Rueda de madera con radios (520×520)."""
    z = Lz(n, 520, 520, **SOL)
    z(f'<circle cx="260" cy="260" r="230" fill="none" stroke="{z.lin((0, 30), (0, 490), [(0, "#c89a5a"), (1, "#6a4a22")])}" stroke-width="44"/>',
      '<circle cx="260" cy="260" r="252" fill="none" stroke="#4a4a4e" stroke-width="10"/>')
    for k in range(10):
        a = math.radians(k * 36)
        z(f'<path d="M260 260 L{F(260 + 212 * math.cos(a))} {F(260 + 212 * math.sin(a))}" stroke="#a87a42" stroke-width="18"/>')
    z(f'<circle cx="260" cy="260" r="46" fill="{z.rad((250, 250), 50, [(0, "#d8aa6a"), (1, "#6a4a22")])}"/>')
    z.guardar(textura=True)
    return _a(n)


def pico_hierro(n="pico_hierro"):
    """Pico de hierro (620×420)."""
    z = Lz(n, 620, 420, **SOL)
    z(f'<path d="M290 120 L330 120 L340 410 L280 410 Z" fill="{z.lin((280, 0), (340, 0), [(0, "#c89a5a"), (1, "#6a4a22")])}"/>',
      f'<path d="M20 150 Q300 40 600 150 Q300 100 20 150 Z" fill="{z.lin((0, 60), (0, 150), [(0, "#c8ccd2"), (0.5, "#7a8088"), (1, "#3a3e44")])}" stroke="#2a2e34" stroke-width="4"/>',
      '<rect x="276" y="96" width="68" height="64" rx="10" fill="#4a4e56"/>')
    z.guardar(textura=True)
    return _a(n)


def falla_corte(n="falla_corte"):
    """La montaña de Machu Picchu cortada (1000×900): ruinas arriba, capas de roca y dos fallas rojas que se cruzan debajo."""
    w, h = 1000, 900
    z = Lz(n, w, h, **ANDES)
    mont = "M0 330 Q140 300 260 250 Q380 200 470 205 Q560 210 680 240 Q820 280 1000 300 L1000 900 L0 900 Z"
    z(f'<path d="{mont}" fill="{z.lin((0, 200), (0, 900), [(0, "#8a7a62"), (0.5, "#6a5a48"), (1, "#3a3028")])}"/>')
    cl = z.clip(mont)
    r = random.Random(43)
    z(f'<g clip-path="{cl}">')
    for k in range(12):
        y = 300 + k * 52
        z(f'<path d="M0 {y} Q300 {y - 40 + r.uniform(-10, 10)} 600 {y - 10} T1000 {y + r.uniform(-10, 10)}" stroke="#3a3028" stroke-width="{F(r.uniform(3, 7))}" fill="none" opacity="0.45"/>')
    for _ in range(60):
        z(f'<ellipse cx="{F(r.uniform(0, 1000))}" cy="{F(r.uniform(300, 900))}" rx="{F(r.uniform(6, 22))}" ry="{F(r.uniform(4, 12))}" fill="{r.choice(("#9a8a70", "#4a3e32"))}" opacity="0.5"/>')
    z('</g>')
    z(f'<path d="M0 330 Q140 300 260 250 Q380 200 470 205 Q560 210 680 240 Q820 280 1000 300 L1000 330 Q820 310 680 270 Q560 240 470 236 Q380 232 260 280 Q140 330 0 360 Z" fill="#5a8a3a"/>')
    for k in range(7):   # ruinas en la cresta
        x = 330 + k * 46
        y = 216 - 6 * math.sin(k)
        z(f'<rect x="{x}" y="{F(y - 34)}" width="36" height="34" fill="#b8b2a4"/><path d="M{x} {F(y - 34)} L{x + 18} {F(y - 52)} L{x + 36} {F(y - 34)} Z" fill="#a8a294"/>')
    for d in ("M180 900 L420 520 L520 330", "M860 900 L600 560 L470 300"):
        z(f'<path d="{d}" stroke="#ff3d3d" stroke-width="10" fill="none" stroke-dasharray="26 12"/>')
    z.guardar(textura=True)
    return _a(n)


def muro_seccion(n="muro_seccion"):
    """Muro inca visto de lado en corte (800×900): más ancho abajo y las caras inclinadas hacia dentro."""
    w, h = 800, 900
    z = Lz(n, w, h, **ANDES)
    sombra_suelo(z, 400, 870, 320)
    pts = [(180, 860), (620, 860), (520, 100), (280, 100)]
    z(f'<path d="{_poli(pts)}" fill="#2a2620"/>')
    r = random.Random(47)
    filas = 8
    for i in range(filas):
        y0, y1 = 860 - i * 95, 860 - (i + 1) * 95
        xa0 = 180 + (280 - 180) * (860 - y0) / 760
        xa1 = 180 + (280 - 180) * (860 - y1) / 760
        xb0 = 620 - (620 - 520) * (860 - y0) / 760
        xb1 = 620 - (620 - 520) * (860 - y1) / 760
        cortes = sorted([0, 1] + [r.uniform(0.3, 0.7)])
        for a, b in zip(cortes, cortes[1:]):
            p = [(xa0 + (xb0 - xa0) * a, y0), (xa0 + (xb0 - xa0) * b, y0), (xa1 + (xb1 - xa1) * b, y1), (xa1 + (xb1 - xa1) * a, y1)]
            _piedra_svg(z, p, i, r, 5)
    z.guardar(textura=True)
    return _a(n)


def puerta_trapecio(n="puerta_trapecio"):
    """Fachada inca (1000×1000): hiladas de sillares sin mortero, una puerta y una ventana en forma de trapecio (más anchas abajo)."""
    w, h = 1000, 1000
    z = Lz(n, w, h, **ANDES)
    z('<rect x="0" y="0" width="1000" height="1000" fill="#2a2620"/>')
    r = random.Random(53)
    y = 1000
    while y > 0:
        alto = r.uniform(80, 120)
        x = -r.uniform(0, 80)
        while x < 1000:
            ancho = r.uniform(130, 240)
            _piedra_svg(z, [(x, y), (x + ancho, y), (x + ancho, y - alto), (x, y - alto)], 0, r, 4)
            x += ancho
        y -= alto
    for (x0, x1, y0, xt0, xt1, y1) in ((170, 470, 1000, 220, 420, 420), (620, 860, 640, 650, 830, 380)):
        z(f'<path d="M{x0} {y0} L{x1} {y0} L{xt1} {y1} L{xt0} {y1} Z" fill="{z.lin((0, y1), (0, y0), [(0, "#07060a"), (1, "#1a140e")])}"/>',
          f'<path d="M{x0} {y0} L{xt0} {y1} L{xt1} {y1}" stroke="#d8d0c0" stroke-width="6" fill="none" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def llama(n="llama"):
    """Llama de perfil mirando a la izquierda (640×760), lana crema y café."""
    w, h = 640, 760
    z = Lz(n, w, h, **ANDES)
    sombra_suelo(z, 330, 735, 210)
    lana = "#efe4d0"
    som = "#b8a888"
    for x, a in ((210, 0), (250, 4), (430, -4), (470, 2)):
        z(f'<path d="M{x} 480 L{x + 6} 730 L{x + 28} 730 L{x + 30} 480 Z" fill="{z.lin((x, 0), (x + 30, 0), [(0, lana), (1, som)])}"/>',
          f'<rect x="{x + 2}" y="718" width="30" height="14" rx="6" fill="#3a2a1e"/>')
    cuerpo = _suave([(160, 380), (260, 330), (420, 330), (540, 360), (560, 440), (500, 500), (300, 510), (180, 470)])
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 330), (0, 510), [(0, "#fbf4e6"), (1, som)])}"/>',
      f'<path d="M540 380 Q600 380 590 440" stroke="{lana}" stroke-width="30" fill="none" stroke-linecap="round"/>')
    cuello = "M150 400 Q130 260 150 120 L230 120 Q230 260 250 380 Z"
    z(f'<path d="{cuello}" fill="{z.lin((130, 0), (250, 0), [(0, "#fbf4e6"), (1, som)])}"/>')
    z(f'<path d="{_suave([(110, 120), (150, 70), (230, 70), (250, 120), (230, 160), (150, 160)])}" fill="#f6eee0"/>',
      f'<path d="M110 120 Q70 124 60 146 Q80 168 140 160 Z" fill="#d8c8b0"/>',
      '<ellipse cx="72" cy="142" rx="8" ry="6" fill="#3a2a1e"/>',
      '<path d="M170 76 L160 20 L186 66 Z M206 72 L206 14 L224 66 Z" fill="#c8b8a0"/>',
      '<ellipse cx="160" cy="108" rx="11" ry="12" fill="#120c08"/><circle cx="156" cy="103" r="4" fill="#ffffff"/>')
    r = random.Random(57)
    for _ in range(80):
        x, y = r.uniform(170, 540), r.uniform(340, 500)
        z(f'<path d="M{F(x)} {F(y)} q6 -8 12 0 q6 8 12 0" stroke="#c8b898" stroke-width="2" fill="none" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_machu(L, sem=1303, tarde=False):
    """Machu Picchu desde arriba: el pico verde al fondo, montañas azuladas, la ciudad de piedra en el collado,
    terrazas que bajan y niebla. Nada de personas."""
    w, h = L.w, L.h
    r = random.Random(sem)
    if tarde:
        L.add(L.rect(L.lg((0, "#3a2a5a"), (0.4, "#d87a4a"), (0.7, "#ffc890"))))
    else:
        L.add(L.rect(L.lg((0, "#5aa0d8"), (0.55, "#bfe0f2"), (1, "#e8f4fa"))))
    for _ in range(6):
        x, y = r.uniform(0, w), r.uniform(150, 600)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(90, 180):.0f}" ry="{r.uniform(20, 40):.0f}" fill="#ffffff" opacity="0.7"/>')
    lejos = "#7a9ab8" if not tarde else "#8a6a8a"
    L.add(f'<path d="M-20 900 L80 640 L200 760 L330 560 L470 780 L600 620 L760 820 L900 600 L1100 760 L1100 1100 L-20 1100 Z" fill="{lejos}" opacity="0.8"/>')
    L.add(L.bruma(880, 200, "#ffffff", 0.45))
    # el pico (como un pan de azúcar) a la derecha
    pico = "M420 1150 Q520 900 600 640 Q640 520 700 500 Q770 500 800 620 Q860 860 1000 1150 Z"
    L.add(f'<path d="{pico}" fill="{L.lg((0, "#3a6a3a"), (1, "#24442a"))}"/>')
    for _ in range(40):
        x, y = r.uniform(560, 900), r.uniform(560, 1100)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(10, 26):.0f}" fill="#2a5230" opacity="0.6"/>')
    L.add(f'<path d="M640 560 Q700 520 760 560 Q720 700 720 900" stroke="#8aa070" stroke-width="5" fill="none" opacity="0.5"/>')
    # montaña cercana izquierda
    L.add(f'<path d="M-20 1300 L-20 760 Q120 820 220 960 Q300 1060 380 1180 Z" fill="#2e5232"/>')
    L.add(L.bruma(1130, 160, "#ffffff", 0.35))
    # collado con la ciudad de piedra
    L.add(f'<path d="M-20 1180 Q300 1110 560 1140 Q800 1170 1100 1120 L1100 1940 L-20 1940 Z" fill="{L.lg((0, "#5a8a3a"), (1, "#2e5222"))}"/>')
    for fila in range(4):
        y = 1150 + fila * 34
        x = 200 + fila * 30
        while x < 900 - fila * 20:
            ancho = r.uniform(50, 80)
            L.add(f'<rect x="{x:.0f}" y="{y - 30:.0f}" width="{ancho:.0f}" height="30" fill="#bdb6a6"/>',
                  f'<path d="M{x:.0f} {y - 30:.0f} L{x + ancho / 2:.0f} {y - 52:.0f} L{x + ancho:.0f} {y - 30:.0f} Z" fill="#a9a292"/>',
                  f'<rect x="{x + ancho * 0.4:.0f}" y="{y - 22:.0f}" width="{ancho * 0.18:.0f}" height="16" fill="#3a3630"/>',
                  f'<rect x="{x + ancho - 6:.0f}" y="{y - 30:.0f}" width="6" height="30" fill="#7a7468"/>')
            x += ancho + r.uniform(8, 20)
    # terrazas en primer plano
    for k in range(6):
        y = 1330 + k * 100
        L.add(f'<path d="M-20 {y} Q540 {y - 40} 1100 {y} L1100 {y + 100} L-20 {y + 100} Z" fill="{L.lg((0, "#6a9a42"), (1, "#3e6a2a"))}"/>',
              f'<path d="M-20 {y + 72} Q540 {y + 32} 1100 {y + 72} L1100 {y + 100} L-20 {y + 100} Z" fill="#8a8274"/>',
              f'<path d="M-20 {y + 72} Q540 {y + 32} 1100 {y + 72}" stroke="#c8c0b0" stroke-width="3" fill="none" opacity="0.6"/>')
    if tarde:
        L.add(L.luz(200, 700, 700, 500, "#ffb070", 0.35))
    else:
        L.add(L.luz(250, 500, 700, 600, "#fff4d8", 0.35))
    L.add(L.oscuridad(540, 1000, 900, 1300, "#0a0a14", 0.45, 0.0, 0.15))
    return {}


INCA = _pj(nombre="inca", peinado="corto", pelo="#140e0a", top=mat("#a8402a", "#d8684a", "#5a1e12"), prenda="camiseta", manga="corta",
           pant=mat("#a8402a", "#d8684a", "#5a1e12"), edad=30, piel=PIEL3, iris="#1a100a", calzado="zapato", bota=mat("#8a6a4a"))
PACHA = _pj(nombre="pacha", peinado="corto", pelo="#140e0a", top=mat("#c89a2a", "#f0c860", "#6a4a10"), prenda="camiseta", manga="corta",
            pant=mat("#c89a2a"), edad=45, piel=PIEL3, iris="#1a100a")


def p_cantero(n, fot="a", luz=ANDES):
    """Cantero inca de frente con un percutor en las dos manos: a arriba (va a golpear), b abajo (golpe)."""
    w, h, u = 560, 980, 108
    z = IP._cuadro(n, w, h, luz)
    suelo = h - 25
    Pv = (w / 2, suelo - pie_suelo(u))
    sombra_suelo(z, w / 2, suelo - 6, 1.4 * u)
    oy = Pv[1] - (4.25 * u if fot == "a" else 1.35 * u)
    obj = (Pv[0] + 0.05 * u, oy)
    fl = 1 if fot == "a" else -1
    dx = 0.26 if fot == "a" else 0.24
    figura(z, Pv, u, INCA, "frente", cab=dict(ex="concentrada", ang=0),
           brazos=[dict(lado="L", obj=(obj[0] - dx * u, obj[1]), flex=fl, ah=60, mano=dict(t="lado", c=0.5, pal=1)),
                   dict(lado="R", obj=(obj[0] + dx * u, obj[1]), flex=-fl, ah=-60, mano=dict(t="lado", c=0.5, pal=-1), z=31)],
           piernas=[dict(lado="L", a1=-6, a2=-1, pie=dict(vista="frente")), dict(lado="R", a1=6, a2=1, pie=dict(vista="frente"))])
    x, y = obj
    z(f'<ellipse cx="{F(x)}" cy="{F(y - 0.05 * u)}" rx="{F(0.42 * u)}" ry="{F(0.32 * u)}" fill="{z.rad((x - 10, y - 20), 0.5 * u, [(0, "#7a7a7c"), (0.6, "#3e3e42"), (1, "#1a1a1e")])}"/>',
      f'<ellipse cx="{F(x - 0.12 * u)}" cy="{F(y - 0.18 * u)}" rx="{F(0.14 * u)}" ry="{F(0.05 * u)}" fill="#ffffff" opacity="0.35"/>')
    z.guardar()
    return _a(n)


def _mascapaicha():
    """Tocado real inca sobre el busto (coordenadas del busto 900×900): cinta trenzada de colores, borla roja sobre la frente,
    plumas arriba y orejeras doradas."""
    s = ('<path d="M318 262 Q450 214 582 262 L586 290 Q450 246 314 290 Z" fill="#c8302a"/>'
         '<path d="M318 270 Q450 226 582 270" stroke="#f0c040" stroke-width="7" fill="none" stroke-dasharray="14 8"/>'
         '<path d="M320 284 Q450 240 580 284" stroke="#2a6a8a" stroke-width="5" fill="none" stroke-dasharray="10 10"/>')
    for k in range(14):   # borla (flecos rojos)
        x = 392 + k * 8.5
        s += f'<path d="M{x:.1f} 252 L{x - 2:.1f} 318" stroke="{"#b8201a" if k % 2 else "#e04030"}" stroke-width="8" stroke-linecap="round"/>'
    s += '<rect x="388" y="244" width="124" height="14" rx="6" fill="#f0c040"/>'
    for k, a in enumerate((-18, 0, 18)):   # plumas
        s += (f'<g transform="rotate({a} 450 230)"><path d="M450 230 Q430 150 450 70 Q470 150 450 230 Z" fill="{("#2a2a2a", "#f2f0ea", "#2a2a2a")[k]}"/>'
              f'<path d="M450 226 L450 80" stroke="#888" stroke-width="2"/></g>')
    for x in (318, 582):   # orejeras
        s += (f'<circle cx="{x}" cy="420" r="34" fill="#e8b830"/><circle cx="{x}" cy="420" r="20" fill="#b8861a"/>'
              f'<circle cx="{x - 8}" cy="412" r="7" fill="#fff4c0" opacity="0.8"/>')
    for k, c in enumerate(("#c8302a", "#e8b830", "#2a6a8a", "#e8b830")):   # cuello del unku
        s += f'<path d="M{F(330 - k * 20)} {F(722 + k * 4)} Q450 {F(812 + k * 22)} {F(570 + k * 20)} {F(722 + k * 4)}" stroke="{c}" stroke-width="18" fill="none"/>'
    return s


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # piezas y fondos de los bancos del 2026-12-09 (cargados por ruta)
    if not os.path.exists(os.path.join(dirsvg, "bg_rocas_marea.svg")):
        H = _carga("ilus_1209h", "2026-12-09-banco-h")
        J = _carga("ilus_1209j", "2026-12-09-banco-j")
        Fm = _carga("ilus_1209f", "2026-12-09-banco-f")
        A = _carga("ilus_1209a", "2026-12-09-banco-a")
        ilus.OUT = dirsvg
        H.roca_lunar()
        for i, (f, nombre) in enumerate(((H.bg_luna_tierra, "bg_luna_tierra"), (J.bg_rocas_marea, "bg_rocas_marea"), (J.bg_abismo, "bg_abismo"),
                                         (Fm.bg_andes_noche, "bg_andes_noche"), (Fm.bg_mar_abierto, "bg_mar_abierto"),
                                         (A.bg_mar_superficie, "bg_mar_superficie"), (A.bg_oceano, "bg_oceano"))):
            L = IE.Lienzo(nombre, 1080, 1920, 9900 + i * 13)
            f(L)
            L.guardar(dirsvg, nombre)
    ilus.OUT = dirsvg
    # 01
    luna_polos(); crater_corte(); crater_corte("crater_corte_hielo", True); nube_impacto(); avion_telescopio(); surtidor()
    molecula2("mol_o2", "#d8302a", "#ff9a8a"); molecula2("mol_h2", "#c8ccd4", "#ffffff", 70)
    # 02
    for f in "abc":
        nutria_espalda(f"nutria_espalda_{f}", f)
    nutria_nada(); nutria_cabeza(); nutria_bolsillo(); nutria_bolsillo("nutria_bolsillo_vacio", False)
    piedra_nutria(); almeja(); almeja("almeja_rota", True); pelo_corte()
    # 03
    muro_inca()
    for k in range(len(PIEDRAS)):
        muro_inca(f"pi_{k}", solo=k)
    hoja_papel(); martillo_piedra(); cincel_bronce(); rueda(); pico_hierro(); falla_corte(); muro_seccion(); puerta_trapecio(); llama()
    p_cantero("cantero_a", "a"); p_cantero("cantero_b", "b")
    _a(busto("pacha0", PACHA, "neutra", luz=ANDES))
    _encima("pacha0", "pachacutec", _mascapaicha())
    fondos = ((bg_polo_luna, {}, "bg_polo_luna"), (bg_kelp, {}, "bg_kelp"), (bg_machu, {}, "bg_machu"), (bg_machu, {"tarde": True}, "bg_machu_tarde"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9950 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
