"""Ilustraciones del vídeo 02 («Desde esta montaña de España se ve ÁFRICA», el Mulhacén) del lote 2026-11-20-tarde,
redibujadas el 2026-12-11 con el ESTILO DEL VÍDEO LARGO (luz principal, degradados de volumen, luz de borde, grano, fondos
por capas y personas de `ilus_personajes`), para resubirlo. Mismos nombres y lienzos que las piezas antiguas que usa el 02
(`ilus_1120t.py` y las que trae de los lotes 18-11), para `gen_02_v2.py`; y unas pocas piezas nuevas con nombre propio
(`montanero_senala`, `montanero_cara`, `bg_cumbre_cerca`).
El montañero y la persona de la playa son genéricos (nadie real). Sin texto, logotipos ni banderas.
Uso: python3 -B ilus_1120t_v02.py DIR_SVG"""
import math, os, random, re, sys

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
from motor.biblioteca.ilus import guardar  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_escenarios import suave, linea_ruido, _nube, mezcla  # noqa: E402
import ilus_personajes as IP  # noqa: E402
from ilus_personajes import Lz, mat, F, P as PP, mix, figura, _pj, pliegue, sombra_suelo, pie_suelo, busto, oscuro  # noqa: E402

# Luz del vídeo: sol alto a la derecha (en la cumbre y en la vista al sur), luz de borde cálida y clara.
SOL = dict(luz=(0.55, -0.85), rim="#fff4dc")
SOLI = dict(luz=(-0.6, -0.8), rim="#fff4dc")      # sol a la izquierda (la playa)
NOMBRES = []
DEDO = {}   # punta del dedo de `montanero_senala` en px del lienzo 620×760 (la usa gen_02_v2 para la flecha del gancho)

# El montañero del vídeo (genérico): hombre de unos 38 años, barba corta castaña, gorro de lana azul, parka roja,
# pantalón gris de montaña, botas marrones y mochila verde oliva. Siempre el mismo diseño.
MONT = _pj(nombre="mont", peinado="corto", pelo="#3a2416", barba="#4a2e1a", iris="#4b3221", labio="#b46a5e", edad=38, fem=False,
           gorro="#2a6a9a", top=mat("#c8402a", "#f07a5a", "#7a1a10"), prenda="parka",
           pant=mat("#3a404c", "#5a6272", "#1e2229"), bota=mat("#6b4426", "#9a6a40", "#3a2212"), suela="#1e1a17",
           guante=mat("#2a2d33", "#4a4e56", "#15171b"))
MONT_CARA = dict(MONT, guante=None)
MOCHILA = mat("#55663a", "#7f925a", "#2c3720")
# La persona de la playa (genérica): mujer de unos 30 años, melena oscura, camiseta amarilla y pantalón corto vaquero.
PLAYA = _pj(nombre="playa", fem=True, peinado="coleta", pelo="#2a1a10", iris="#4a3020", labio="#b8655a", edad=30,
            piel=dict(b="#d9a37c", s="#a8724f", l="#f0c8a4"), top=mat("#f2c230", "#ffe07a", "#a67a10"), prenda="camiseta",
            manga="corta", pantalon="corto", pant=mat("#3a76b8", "#6aa2dc", "#1d4272"), calzado="zapato",
            bota=mat("#e8e4dc", "#ffffff", "#9a968e"), suela="#c0392b")
PLAYA_CLARA = dict(PLAYA, top=mat("#f4f0e8", "#ffffff", "#b8b2a6"), pant=mat("#d8dee8", "#ffffff", "#9aa2b0"))


def _a(n):
    NOMBRES.append(n)
    return n


_guardar_lz = Lz.guardar


def _guardar(z, textura=True):
    z.b.insert(0, f'<rect width="{z.w}" height="{z.h}" fill="#000000" opacity="0"/>')
    _guardar_lz(z, textura)


class Lienzo(IE.Lienzo):
    """Lienzo de escenario; con `recorte` (path), el grano solo cae dentro de la silueta (piezas con fondo transparente)."""

    def guardar(self, dirsvg, nombre, recorte=None):
        if recorte is None:
            return IE.Lienzo.guardar(self, dirsvg, nombre)
        ilus.OUT = dirsvg
        gid = self.p + "grano"
        cl = self.clip(recorte)
        self.defs.append(f'<filter id="{gid}" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">'
                         f'<feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="1" seed="3"/>'
                         f'<feColorMatrix type="matrix" values="0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0.24 -0.02"/></filter>')
        cuerpo = "".join(self.b) + f'<g clip-path="{cl}"><rect width="{self.w}" height="{self.h}" filter="url(#{gid})"/></g>'
        guardar(nombre, cuerpo, self.w, self.h, "".join(self.defs))


# =========================================================================== personas
def _mochila_espalda(z, J, u, m=MOCHILA):
    """Mochila de montaña vista de 3/4 por detrás (va delante del tronco): cuerpo, tapa, bolsillo, cinchas y esterilla."""
    T = J["T"]
    pts = [T(2.42, -0.55), T(2.46, 0.42), T(2.3, 0.78), T(1.2, 0.82), T(0.55, 0.7), T(0.42, 0.1), T(0.5, -0.62), T(1.3, -0.74), T(2.3, -0.7)]
    d = suave(pts)
    IP.forma(z, d, m, T(1.6, 0.9), T(1.6, -0.9))
    cl = z.clip(d)
    z(f'<g clip-path="{cl}">')
    tapa = suave([T(2.46, -0.56), T(2.52, 0.42), T(2.3, 0.8), T(1.9, 0.78), T(1.88, -0.68), T(2.2, -0.72)])
    IP.forma(z, tapa, mat(mix(m["b"], "#000", 0.12), m["l"], m["s"]), T(2.4, 0.9), T(2.4, -0.9))
    bol = suave([T(1.45, -0.42), T(1.48, 0.42), T(1.3, 0.56), T(0.75, 0.52), T(0.65, 0.0), T(0.75, -0.48)])
    IP.forma(z, bol, mat(mix(m["b"], "#000", 0.08), m["l"], m["s"]), T(1.1, 0.7), T(1.1, -0.7))
    for s in (-0.3, 0.32):
        z(f'<path d="M{PP(T(2.02, s))} L{PP(T(0.7, s + 0.04))}" stroke="#22262c" stroke-width="{F(0.07 * u)}" opacity="0.85"/>',
          f'<rect x="{F(T(1.7, s)[0] - 0.06 * u)}" y="{F(T(1.7, s)[1] - 0.04 * u)}" width="{F(0.12 * u)}" height="{F(0.08 * u)}" fill="#111316"/>')
    pliegue(z, f"M{PP(T(1.9, -0.55))} Q{PP(T(1.6, -0.6))} {PP(T(1.2, -0.62))}", m, 0.03 * u, 0.5)
    z(f'<path d="M{PP(T(2.46, -0.5))} Q{PP(T(2.54, 0.0))} {PP(T(2.48, 0.4))}" stroke="{m["l"]}" stroke-width="{F(0.03 * u)}" fill="none" opacity="0.7"/>', "</g>")
    # esterilla enrollada en lo alto (amarilla) y cinta reflectante
    a, b = T(2.56, -0.64), T(2.62, 0.62)
    IP.tubo(z, a, b, 0.12 * u, 0.12 * u, mat("#e0a92e", "#f7cf6a", "#9a6f17"))
    for s in (-0.3, 0.3):
        c = T(2.59, s)
        z(f'<ellipse cx="{F(c[0])}" cy="{F(c[1])}" rx="{F(0.03 * u)}" ry="{F(0.13 * u)}" fill="#22262c"/>')


def _baston(z, W, ang, u, largo=4.2):
    """Bastón de trekking desde la mano W hacia abajo (dirección ang)."""
    fin = IP.ad(W, IP.D(ang), largo * u)
    ini = IP.ad(W, IP.D(ang), -0.35 * u)
    z(f'<path d="M{PP(ini)} L{PP(fin)}" stroke="#5a616c" stroke-width="{F(0.07 * u)}" stroke-linecap="round"/>',
      f'<path d="M{PP(ini)} L{PP(fin)}" stroke="#c8d0da" stroke-width="{F(0.02 * u)}" stroke-linecap="round" opacity="0.8" transform="translate({F(0.015 * u)} 0)"/>')
    g = IP.ad(W, IP.D(ang), -0.05 * u)
    z(f'<ellipse cx="{F(g[0])}" cy="{F(g[1])}" rx="{F(0.07 * u)}" ry="{F(0.2 * u)}" transform="rotate({F(-ang)} {F(g[0])} {F(g[1])})" fill="#1c1f24"/>')
    r = IP.ad(W, IP.D(ang), (largo - 0.4) * u)
    z(f'<ellipse cx="{F(r[0])}" cy="{F(r[1])}" rx="{F(0.18 * u)}" ry="{F(0.05 * u)}" fill="#22262c"/>')


def _montanero_espalda(n, w, h, u, x, senala=False):
    z = Lz(n, w, h, **SOL)
    suelo = h - 22
    Pv = (x, suelo - pie_suelo(u))
    sombra_suelo(z, x + 10, suelo - 4, 1.5 * u)
    if senala:   # brazo cercano estirado hacia la derecha y arriba (señala el horizonte)
        bn = dict(lado="near", a1=118, a2=112, ah=110, mano=dict(t="plana", dorso=True, dedos=(1, 0, 0, 0), pulgar=1, abre=2, pul_ang=30, curva=0.6), z=30)
    else:
        bn = dict(lado="near", a1=8, a2=-6, mano=dict(t="lado", c=0.6, pal=1), z=30)
    br = [bn, dict(lado="far", a1=-16, a2=-12, mano=dict(t="lado", c=0.75, pal=-1))]
    J = figura(z, Pv, u, MONT, "espalda", tronco=181, cab=dict(vista="perfil", ex="sorpresa" if senala else "neutra", ang=-8 if senala else 0, z=22),
               brazos=br,
               piernas=[dict(lado="near", a1=4, a2=1, pie=dict(ang=0)), dict(lado="far", a1=-6, a2=-2, pie=dict(ang=0))],
               capas=[(15, lambda z_, J_: _mochila_espalda(z_, J_, u)), (-31, lambda z_, J_: _baston(z_, J_["mun_far"], -8, u))])
    if senala:
        DEDO["xy"] = IP.ad(J["mun_near"], IP.D(110), 0.62 * u)
    z.guardar()
    return _a(n), J


def excursionista(n="excursionista"):
    """Montañero de 3/4 por detrás mirando a la derecha, a lo lejos (420×760). Pies en y=738 (97 %)."""
    return _montanero_espalda(n, 420, 760, 86, 196)[0]


def montanero_senala(n="montanero_senala"):
    """El mismo montañero de 3/4 por detrás, señalando el horizonte con el brazo derecho estirado (620×760). Pies en y=738."""
    return _montanero_espalda(n, 620, 760, 86, 196, senala=True)[0]


def montanero_cara(n="montanero_cara"):
    """Busto del montañero de 3/4, sorprendido, mirando a la derecha (900×900)."""
    return _a(busto(n, MONT_CARA, "sorpresa", vista="tq", ang=-4, luz=SOL))


def _persona_playa(n, pj):
    """Persona de perfil mirando a la derecha (al mar), de pie, con los brazos relajados (160×420). Pies en y=405."""
    w, h, u = 160, 420, 45
    z = Lz(n, w, h, **SOLI)
    suelo = h - 14
    Pv = (70, suelo - pie_suelo(u) + 0.07 * u)
    sombra_suelo(z, 74, suelo - 3, 1.3 * u)
    figura(z, Pv, u, pj, "perfil", tronco=181, cab=dict(ex="neutra", ang=-2),
           brazos=[dict(lado="near", a1=3, a2=6, mano=dict(t="lado", c=0.6, pal=1)),
                   dict(lado="far", a1=-6, a2=-2, mano=dict(t="lado", c=0.6, pal=1))],
           piernas=[dict(lado="near", a1=4, a2=1, pie=dict(ang=0)), dict(lado="far", a1=-4, a2=-1, pie=dict(ang=0))])
    z.guardar()
    return _a(n)


def persona_pie(n="persona_pie"):
    return _persona_playa(n, PLAYA)


def persona_pie_clara(n="persona_pie_clara"):
    return _persona_playa(n, PLAYA_CLARA)


# =========================================================================== montañas (ladrillos)
def _cordal(L, r, x0, x1, ybase, alto, n, amp, cols, nieve=None, nieve_h=0.35, op=1.0, luz=1):
    """Cordal lejano: línea de cumbres con ruido, relleno con degradado vertical, cara iluminada en las crestas y, si se
    pide, nieve en las cumbres (franja bajo la cresta). cols = (arriba, abajo)."""
    pts = linea_ruido(r, x0, ybase - alto * 0.5, x1, ybase - alto * 0.5, n, amp, 0.9)
    pts = [(x, min(y, ybase - 4)) for x, y in pts]
    d = suave(pts, cerrado=False, t=0.2) + f" L{x1} {ybase + 400} L{x0} {ybase + 400} Z"
    out = [f'<path d="{d}" fill="{L.lg((0, cols[0]), (1, cols[1]), y1=0, y2=1)}" opacity="{op}"/>']
    cl = L.clip(d)
    out.append(f'<g clip-path="{cl}">')
    for i in range(1, len(pts) - 1):   # facetas: la ladera de cada cima que no mira a la luz, en sombra
        (xa, ya), (xb, yb), (xc, yc) = pts[i - 1], pts[i], pts[i + 1]
        if yb < ya and yb < yc:
            xv, yv = (xa, ya) if luz > 0 else (xc, yc)
            g = L.lg((0, "#0a1830", 0.2 * op), (1, "#0a1830", 0))
            out.append(f'<path d="M{xb:.0f} {yb:.0f} L{xv:.0f} {yv:.0f} L{xv + (xb - xv) * 0.3:.0f} {ybase:.0f} L{xb + (xb - xv) * 0.1:.0f} {ybase:.0f} Z" fill="{g}"/>')
    if nieve:
        for i in range(1, len(pts) - 1):
            (xa, ya), (xb, yb), (xc, yc) = pts[i - 1], pts[i], pts[i + 1]
            if yb < ya and yb < yc and yb < ybase - alto * 0.55:
                hh = (ybase - yb) * nieve_h
                out.append(f'<path d="M{xb:.0f} {yb - 2:.0f} Q{xb - (xb - xa) * 0.3:.0f} {yb + hh * 0.5:.0f} {xb - (xb - xa) * 0.45:.0f} {yb + hh:.0f} '
                           f'L{xb - (xb - xa) * 0.2:.0f} {yb + hh * 0.75:.0f} L{xb:.0f} {yb + hh * 1.1:.0f} L{xb + (xc - xb) * 0.22:.0f} {yb + hh * 0.7:.0f} '
                           f'L{xb + (xc - xb) * 0.45:.0f} {yb + hh * 0.95:.0f} Q{xb + (xc - xb) * 0.3:.0f} {yb + hh * 0.4:.0f} {xb:.0f} {yb - 2:.0f} Z" fill="{nieve}" opacity="{0.9 * op:.2f}"/>')
    out.append("</g>")
    out.append(f'<path d="{suave(pts, cerrado=False, t=0.2)}" stroke="#ffffff" stroke-width="1.6" opacity="{0.35 * op:.2f}" fill="none"/>')
    return "".join(out)


def _rocas_nieve(L, r, n, x0, x1, y0, y1, esc=1.0, cols=("#1e2430", "#4a5262", "#a8b4c4"), lado=1):
    """Rocas que asoman de la nieve con su capuchón blanco y sombra azul."""
    out = []
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        t = (y - y0) / max(1, y1 - y0)
        an = r.uniform(30, 90) * (0.5 + t * 1.3) * esc
        out.append(f'<ellipse cx="{x - lado * an * 0.3:.0f}" cy="{y + an * 0.05:.0f}" rx="{an * 0.75:.0f}" ry="{an * 0.12:.0f}" fill="#7f9ec4" opacity="0.45"/>')
        out.append(L.pedrusco(x, y, an, an * r.uniform(0.4, 0.7), lado, cols, r=r, sombra=False))
        out.append(f'<path d="M{x - an * 0.46:.0f} {y - an * 0.3:.0f} Q{x:.0f} {y - an * 0.68:.0f} {x + an * 0.44:.0f} {y - an * 0.28:.0f} Q{x + an * 0.1:.0f} {y - an * 0.4:.0f} {x - an * 0.46:.0f} {y - an * 0.3:.0f} Z" fill="#f6fbff"/>')
    return "".join(out)


def _cielo_alto(L, r, yh, sol=(860, 330)):
    """Cielo de alta montaña: azul profundo arriba, claro y algo cálido en el horizonte; sol con halo y cirros."""
    L.add(L.rect(L.lg((0, "#0b2f6e"), (0.35, "#1f5cb0"), (0.7, "#6aa6e0"), (0.9, "#bcdcf4"), (1, "#f2e6d4")), h=yh + 40))
    sx, sy = sol
    L.add(L.luz(sx, sy, 760, 760, "#fff1c4", 0.55), L.brillo(sx, sy, 240, 240, "#fffbe8", 0.85, nucleo=0.18),
          f'<circle cx="{sx}" cy="{sy}" r="62" fill="#fffef6"/>')
    for k in range(12):
        a_ = k * math.pi / 6 + 0.15
        L.add(f'<path d="M{sx + math.cos(a_) * 90:.0f} {sy + math.sin(a_) * 90:.0f} L{sx + math.cos(a_) * 460:.0f} {sy + math.sin(a_) * 460:.0f}" '
              f'stroke="#fffbe0" stroke-width="{r.uniform(12, 34):.0f}" opacity="0.07" stroke-linecap="round"/>')
    for k in range(5):   # cirros
        x, y = r.uniform(-100, 1000), r.uniform(160, yh - 420)
        ln = r.uniform(260, 520)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{ln * 0.5:.0f} {-r.uniform(10, 30):.0f} {ln:.0f} {r.uniform(-8, 8):.0f}" stroke="#ffffff" stroke-width="{r.uniform(10, 26):.0f}" '
              f'opacity="0.32" fill="none" stroke-linecap="round" filter="url(#blur8)"/>')


# =========================================================================== fondos de montaña
def bg_cumbre(n="bg_cumbre"):
    """La cima del Mulhacén (1080×1920): cielo profundo con el sol arriba a la derecha (860, 330), cordales lejanos
    azulados con bruma a los dos lados y la cumbre ancha y nevada; en lo alto, el vértice geodésico (pilar encalado,
    centro x=560, de y=760 a 880) sobre un montón de piedras. Ladera sur (izquierda) suave y al sol; a la derecha la
    cumbre se corta en la cara norte, en sombra. Viento que levanta nieve en la arista."""
    L = Lienzo(n, 1080, 1920, 1121)
    r = random.Random(1121)
    _cielo_alto(L, r, 1060)
    L.add(_cordal(L, r, -60, 1140, 1040, 220, 12, 40, ("#b9cde4", "#dfe9f4"), nieve="#f4f8ff", op=0.9))
    L.add(L.bruma(1020, 140, "#eef6ff", 0.55))
    L.add(_cordal(L, r, -60, 1140, 1160, 230, 9, 50, ("#8fa8c8", "#c9d8ea"), nieve="#eef4fb", op=1.0))
    L.add(L.bruma(1150, 120, "#e6f0fa", 0.45))
    cima = (560, 872)
    izq = [(-80, 1330), (90, 1230), (230, 1110), (350, 1000), (450, 920), (515, 884)]
    der = [(610, 880), (690, 896), (770, 930), (830, 980), (880, 1060), (950, 1150), (1040, 1230), (1160, 1300)]
    izq = [(x + r.uniform(-6, 6), y + r.uniform(-8, 8)) for x, y in izq]
    d = suave([(-80, 1990)] + izq + [cima] + der + [(1160, 1990)], t=0.22) + " Z"
    L.add(f'<path d="{d}" fill="{L.lg((0, "#fdfbf6"), (0.45, "#e9f0f8"), (1, "#bccfe6"))}"/>')
    cl = L.clip(d)
    L.add(f'<g clip-path="{cl}">')
    # la caída de la cara norte (a la derecha), en sombra azulada con roca a la vista
    dn = suave([(830, 980), (880, 1060), (950, 1150), (1040, 1230), (1160, 1300), (1160, 1990), (980, 1990), (880, 1500), (820, 1200), (800, 1040)], t=0.25)
    L.add(f'<path d="{dn}" fill="{L.lg((0, "#8aa4cc", 0), (0.35, "#8aa4cc", 0.75), (1, "#5e7ca6", 0.95), x1=790, y1=0, x2=1080, y2=200, units=1)}"/>')
    for _ in range(10):
        x0 = r.uniform(860, 1100)
        y0 = 1000 + (x0 - 830) * 1.1 + r.uniform(0, 40)
        ln = r.uniform(150, 420)
        pts = [(x0, y0)] + [(x0 + r.uniform(-12, 12) + k * 10, y0 + ln * k / 4) for k in range(1, 5)]
        L.add(f'<path d="{suave(pts, cerrado=False)}" stroke="#34405a" stroke-width="{r.uniform(4, 9):.0f}" opacity="{r.uniform(0.25, 0.45):.2f}" fill="none" stroke-linecap="round"/>')
    L.add(f'<rect x="-60" y="1300" width="700" height="700" fill="{L.rgu(-60, 1900, 700, 600, (0, "#7a96c0", 0.35), (1, "#7a96c0", 0))}"/>')
    for _ in range(40):   # surcos de viento en la ladera al sol
        x, y = r.uniform(-60, 900), r.uniform(940, 1900)
        if y < 884 + abs(x - 540) * 0.75:
            continue
        ln = r.uniform(60, 240) * (0.6 + (y - 900) / 1000)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{ln / 2:.0f} -8 {ln:.0f} {r.uniform(-4, 6):.0f}" stroke="#a9c0dc" stroke-width="{r.uniform(2, 5):.1f}" opacity="0.45" fill="none"/>'
              f'<path d="M{x:.0f} {y - 3:.0f} q{ln / 2:.0f} -8 {ln:.0f} {r.uniform(-4, 6):.0f}" stroke="#ffffff" stroke-width="2" opacity="0.7" fill="none"/>')
    # sendero que sube a la cima (marcas de pisadas)
    for k in range(26):
        t = k / 26
        x = 120 + (cima[0] - 150) * t + 40 * math.sin(t * 7)
        y = 1880 - (1880 - cima[1] - 40) * t
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{9 - t * 5:.1f}" ry="{4 - t * 2:.1f}" fill="#8aa4c8" opacity="0.6"/>')
    L.add(_rocas_nieve(L, r, 22, -40, 1120, 1150, 1900, 1.0))
    L.add(L.relieve(1123, freq="0.008 0.02", escala=3, az=300, elev=55, op=0.3, oct=3, modo="soft-light", caja=(0, 850, 1080, 1070)))
    L.add(L.oscuridad(cima[0], cima[1], 900, 1200, "#3a5a8a", 0.3, 0, 0.05))
    L.add("</g>")
    # montón de piedras de la cima y el vértice geodésico (pilar encalado con su placa)
    for k in range(16):
        x = cima[0] + r.uniform(-110, 110) * (1 - k / 22)
        y = cima[1] + 28 - k * 2.5 + r.uniform(-5, 6)
        an = r.uniform(30, 58)
        L.add(L.pedrusco(x, y, an, an * 0.5, 1, ("#2a2a32", "#5a5a64", "#aca69c"), r=r, sombra=False))
        L.add(f'<path d="M{x - an * 0.4:.0f} {y - an * 0.36:.0f} Q{x:.0f} {y - an * 0.6:.0f} {x + an * 0.36:.0f} {y - an * 0.34:.0f} Z" fill="#ffffff" opacity="0.9"/>')
    vx, vy0, vy1 = 560, 762, 880
    L.add(f'<ellipse cx="{vx - 26}" cy="{vy1 + 2}" rx="70" ry="10" fill="#3a4a66" opacity="0.45"/>',
          f'<path d="M{vx - 26} {vy1} L{vx - 21} {vy0 + 16} L{vx + 21} {vy0 + 16} L{vx + 26} {vy1} Z" fill="{L.lg((0, "#8a867e"), (0.5, "#d8d2c6"), (1, "#f6f2ea"), x2=1, y2=0)}"/>',
          f'<path d="M{vx - 25} {vy0 + 16} L{vx + 25} {vy0 + 16} L{vx + 22} {vy0 + 4} L{vx - 22} {vy0 + 4} Z" fill="{L.lg((0, "#7a766e"), (1, "#eae4d8"), x2=1, y2=0)}"/>',
          f'<rect x="{vx - 9}" y="{vy0 - 6}" width="18" height="11" rx="3" fill="#6a665e"/>',
          f'<path d="M{vx - 22} {vy0 + 5} Q{vx} {vy0 - 3} {vx + 22} {vy0 + 5}" fill="#ffffff" opacity="0.95"/>',
          f'<rect x="{vx - 8}" y="{vy0 + 52}" width="16" height="12" rx="2" fill="#a89a6a" opacity="0.85"/>',
          f'<path d="M{vx + 16} {vy0 + 18} L{vx + 22} {vy1 - 2}" stroke="#ffffff" stroke-width="3" opacity="0.7"/>')
    # nieve que levanta el viento desde la arista (hacia la izquierda) y copos en el aire
    for k in range(5):
        L.add(f'<path d="M{cima[0] + 60} {cima[1] + 6 + k * 14} q{-160 - k * 30} {-30 - k * 6} {-380 - k * 60} {-14 + k * 4}" stroke="#ffffff" '
              f'stroke-width="{18 + k * 8}" opacity="{0.2 - k * 0.03:.2f}" fill="none" stroke-linecap="round" filter="url(#blur20)"/>')
    L.add(L.polvo(90, 0, 600, 1080, 1600, "#ffffff", 3.2, 0.9, sem=1124))
    L.add(L.luz(860, 330, 1100, 900, "#fff1c4", 0.15))
    L.guardar(ilus.OUT, n)
    return _a(n)


def bg_vista_africa(n="bg_vista_africa", rif=1.0):
    """Vista al sur desde la cima (1080×1920): cielo con bruma cálida en el horizonte; las montañas del Rif (centro
    x=540, y≈850–1012) al otro lado del Mediterráneo (y=1018–1238) con el brillo del sol en el agua; la costa granadina,
    las sierras de la Alpujarra por capas (más cálidas y nítidas cuanto más cerca) y rocas nevadas de la cumbre delante
    (desde y≈1640). rif=0: el mismo paisaje sin el Rif (para que «aparezca»)."""
    L = Lienzo(n, 1080, 1920, 1131)
    r = random.Random(1131)
    L.add(L.rect(L.lg((0, "#0f3a80"), (0.3, "#2a66b8"), (0.6, "#7fb0e0"), (0.85, "#d8e4ee"), (1, "#f4e2c8")), h=1040))
    L.add(L.luz(540, 120, 900, 500, "#fff4d0", 0.4))
    for k in range(4):
        x, y = r.uniform(-50, 900), r.uniform(200, 620)
        ln = r.uniform(300, 560)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{ln * 0.5:.0f} {-r.uniform(10, 24):.0f} {ln:.0f} {r.uniform(-6, 6):.0f}" stroke="#ffffff" stroke-width="{r.uniform(10, 22):.0f}" '
              f'opacity="0.3" fill="none" stroke-linecap="round" filter="url(#blur8)"/>')
    rr = random.Random(1132)   # el Rif siempre con la misma semilla (con y sin él, el resto del dibujo no cambia)
    if rif > 0:
        L.add(_cordal(L, rr, -40, 1120, 1016, 200, 14, 36, ("#8a8cb8", "#b4b4cc"), nieve="#f6f4fc", nieve_h=0.3, op=0.85 * rif))
        L.add(_cordal(L, rr, 80, 1000, 1016, 130, 11, 26, ("#6c70a0", "#9c9cbc"), nieve="#f0f0fa", nieve_h=0.25, op=0.95 * rif))
    L.add(L.bruma(1008, 60, "#f6ead8", 0.75))
    # el mar
    L.add(f'<rect y="1012" width="1080" height="240" fill="{L.lg((0, "#7aa0c8"), (0.25, "#3f74ae"), (1, "#1c4a86"))}"/>')
    L.add(L.brillo(540, 1080, 420, 60, "#fff6dc", 0.55))
    for _ in range(260):
        t = r.random() ** 1.4
        y = 1016 + 220 * t
        x = 540 + r.gauss(0, 60 + 220 * t)
        L.add(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(4, 16) * (0.4 + t):.1f} 0" stroke="#ffffff" stroke-width="{1 + t * 1.5:.1f}" opacity="{r.uniform(0.25, 0.8):.2f}"/>')
    # barco lejano con su estela
    L.add('<path d="M786 1086 L812 1086 L808 1092 L790 1092 Z" fill="#f4f4f0"/><path d="M796 1086 L796 1078 L804 1078 L804 1086 Z" fill="#e8e8e4"/>',
          '<path d="M786 1090 Q740 1094 660 1100" stroke="#ffffff" stroke-width="2.5" opacity="0.55" fill="none"/>')
    # costa granadina (lejos, azulada) con pueblos blancos
    L.add(_cordal(L, r, -40, 1120, 1250, 90, 10, 22, ("#7a8aa0", "#8a8a8a"), op=1.0))
    for _ in range(26):
        x, y = r.uniform(0, 1080), r.uniform(1222, 1246)
        L.add(f'<rect x="{x:.0f}" y="{y:.0f}" width="{r.uniform(3, 7):.0f}" height="{r.uniform(2, 4):.0f}" fill="#f6f2ea" opacity="0.8"/>')
    L.add(L.bruma(1252, 70, "#e8e6e0", 0.55))
    # Alpujarra: capas de sierra, cada vez más cálidas, oscuras y nítidas
    capas = [(1340, 150, ("#a2927e", "#a49482"), 11, 55), (1440, 170, ("#94765a", "#80644c"), 9, 70), (1560, 190, ("#725842", "#5c4636"), 8, 80)]
    for y, alto, cols, nn, amp in capas:
        L.add(_cordal(L, r, -60, 1140, y, alto, nn, amp, cols, luz=1))
        for _ in range(int(14 + (y - 1300) / 12)):   # matorral y pinos sueltos
            x = r.uniform(0, 1080)
            yy = y - alto * 0.2 + r.uniform(0, 120)
            s_ = 0.15 + (y - 1300) / 900
            L.add(f'<ellipse cx="{x:.0f}" cy="{yy:.0f}" rx="{14 * s_ * 3:.0f}" ry="{8 * s_ * 3:.0f}" fill="#3e4a2a" opacity="0.55"/>')
        L.add(L.bruma(y - alto * 0.3, 60, "#ece4d8", 0.18))
    # primer plano: la cumbre nevada con rocas (desde y≈1640)
    pts = linea_ruido(r, -60, 1690, 1140, 1650, 12, 34, 0.9)
    dd = suave(pts, cerrado=False) + " L1140 1990 L-60 1990 Z"
    L.add(f'<path d="{dd}" fill="{L.lg((0, "#ffffff"), (0.4, "#e8f0fa"), (1, "#a8c0dc"))}"/>')
    L.add(f'<path d="{suave(pts, cerrado=False)}" stroke="#ffffff" stroke-width="4" opacity="0.9" fill="none"/>')
    L.add(_rocas_nieve(L, r, 16, -40, 1120, 1690, 1900, 1.3))
    L.add(L.polvo(50, 0, 1300, 1080, 1900, "#ffffff", 3.0, 0.8, sem=1133))
    L.add(L.oscuridad(540, 1000, 1000, 1400, "#0a1a3a", 0.4, 0, 0.06))
    L.guardar(ilus.OUT, n)
    return _a(n)


def bg_vista_africa_sin(n="bg_vista_africa_sin"):
    return bg_vista_africa(n, 0.0)


def bg_montanas_dia(n="bg_montanas_dia"):
    """Sierra Nevada de día vista desde el valle (1080×1920): cielo con nubes y sol (840, 560), cordales nevados lejanos
    (y 1000–1300) con bruma, lomas pardas y un olivar en primer término (desde y≈1640). El centro queda libre para la
    pieza `montana`."""
    L = Lienzo(n, 1080, 1920, 1141)
    r = random.Random(1141)
    L.add(L.rect(L.lg((0, "#2f78c8"), (0.5, "#6fb0e6"), (0.8, "#bfe0f6"), (1, "#eaf4fa")), h=1400))
    L.add(L.luz(840, 560, 800, 700, "#fff2cc", 0.5), L.brillo(840, 560, 200, 200, "#fffbe8", 0.8, nucleo=0.2), '<circle cx="840" cy="560" r="54" fill="#fffef6"/>')
    for k in range(3):
        L.add(_nube(L, [180, 520, 420][k], [380, 820, 260][k], r.uniform(0.6, 1.0), r, "#ffffff", "#c9dcef", 0.85))
    L.add(_cordal(L, r, -60, 1140, 1200, 300, 10, 70, ("#c4d4e8", "#dce6f2"), nieve="#f8fbff", nieve_h=0.4, op=0.85))
    L.add(L.bruma(1180, 220, "#eaf3fb", 0.6))
    L.add(_cordal(L, r, -60, 1140, 1320, 240, 9, 60, ("#9ab0c8", "#b8c6d4"), nieve="#eef4fa", nieve_h=0.3))
    L.add(L.bruma(1320, 160, "#e6eef4", 0.5))
    for y, alto, cols in ((1460, 200, ("#a89272", "#94805e")), (1580, 180, ("#8e7650", "#7a6444"))):
        L.add(_cordal(L, r, -60, 1140, y, alto, 8, 50, cols))
        L.add(L.bruma(y + 10, 80, "#efe6d4", 0.3))
    pts = linea_ruido(r, -60, 1680, 1140, 1660, 10, 20, 0.6)
    L.add(f'<path d="{suave(pts, cerrado=False)} L1140 1990 L-60 1990 Z" fill="{L.lg((0, "#b89a68"), (1, "#8a6a40"))}"/>')
    for k in range(5):   # filas del olivar
        y = 1700 + k * 50
        for j in range(7 + k):
            x = -40 + j * (1160 / (6 + k)) + r.uniform(-20, 20) + (k % 2) * 40
            L.add(IE._olivo(L, x, y, 0.45 + k * 0.18, r, sombra=(-30, 0.35)))
    L.add(L.oscuridad(540, 1100, 1000, 1400, "#0a1a3a", 0.3, 0, 0.05))
    L.guardar(ilus.OUT, n)
    return _a(n)


def montana(n="montana"):
    """El Mulhacén como pieza (1080×900, fondo transparente): gran montaña nevada con la cima en (540, 96), cara iluminada
    a la derecha, canales de roca, base de roca parda y pinos; la base ocupa todo el ancho en y=900."""
    L = Lienzo(n, 1080, 900, 1151)
    r = random.Random(1151)
    xp, yp = 540, 96
    izq = linea_ruido(r, -10, 900, xp, yp, 9, 26, 1.0)
    der = linea_ruido(r, xp, yp, 1090, 900, 9, 26, 1.0)
    d = suave(izq + der[1:], t=0.15) + " Z"
    L.add(f'<path d="{d}" fill="{L.lg((0, "#6e86a8"), (0.6, "#56688a"), (1, "#4a4a52"))}"/>')
    cl = L.clip(d)
    L.add(f'<g clip-path="{cl}">')
    arista = [(xp, yp)] + [(xp + 40 * t + r.uniform(-12, 12), yp + 800 * t) for t in (0.15, 0.3, 0.45, 0.6, 0.8, 1.0)]
    cara = arista + [(1090, 900)] + der[::-1][1:-1]
    L.add(f'<path d="{suave(cara, t=0.15)}" fill="{L.lg((0, "#fbf8f2"), (0.5, "#d8e4f2"), (1, "#a8b8cc"))}"/>')
    # nieve en la cara en sombra (azulada) hasta media altura
    sn = [(xp, yp)] + [(xp - (xp + 10) * t + r.uniform(-20, 20), yp + 804 * t + r.uniform(-30, 30)) for t in (0.2, 0.4, 0.55)] + [(xp - 300, 640), (xp - 120, 560), (xp - 40, 480)]
    L.add(f'<path d="{suave(sn, t=0.2)}" fill="{L.lg((0, "#c8d8ee"), (1, "#8ea6c8"))}" opacity="0.92"/>')
    for _ in range(46):   # canales de roca radiales desde la cima
        t = r.uniform(0.12, 0.85)
        yy = yp + (900 - yp) * t
        x0 = xp + r.uniform(-1, 1) * 540 * t * 0.9
        ang = math.atan2(yy - yp, x0 - xp)
        ln = r.uniform(40, 150)
        pts = [(x0, yy)]
        for k in range(4):
            pts.append((pts[-1][0] + math.cos(ang) * ln / 4 + r.uniform(-4, 4), pts[-1][1] + math.sin(ang) * ln / 4))
        luzl = x0 > xp
        L.add(f'<path d="{suave(pts, cerrado=False)}" stroke="{"#5a6478" if luzl else "#2e3648"}" stroke-width="{r.uniform(3, 10):.1f}" opacity="{r.uniform(0.45, 0.8):.2f}" fill="none" stroke-linecap="round"/>')
    # base de roca y pinar
    base = linea_ruido(r, -20, 700, 1100, 690, 12, 40, 0.8)
    L.add(f'<path d="{suave(base, cerrado=False)} L1100 920 L-20 920 Z" fill="{L.lg((0, "#7a6450"), (1, "#4a3a2c"))}"/>')
    for _ in range(90):
        x, y = r.uniform(0, 1080), r.uniform(720, 900)
        s_ = 0.5 + (y - 700) / 300
        L.add(f'<path d="M{x:.0f} {y - 34 * s_:.0f} L{x + 11 * s_:.0f} {y:.0f} L{x - 11 * s_:.0f} {y:.0f} Z" fill="{r.choice(["#2f4a2a", "#3e5a32", "#274024"])}"/>'
              f'<path d="M{x:.0f} {y - 34 * s_:.0f} L{x + 11 * s_:.0f} {y:.0f} L{x + 3 * s_:.0f} {y:.0f} Z" fill="#6a8a4a" opacity="0.6"/>')
    L.add(L.bruma(700, 60, "#eef4fa", 0.35))
    L.add("</g>")
    L.add(f'<path d="{suave(izq, cerrado=False, t=0.15)}" stroke="#ffffff" stroke-width="2" opacity="0.3" fill="none"/>',
          f'<path d="{suave(der, cerrado=False, t=0.15)}" stroke="#fffbe8" stroke-width="3" opacity="0.7" fill="none"/>')
    L.guardar(ilus.OUT, n, recorte=d)
    return _a(n)


# =========================================================================== la Tierra y el mapa
ARC_C, ARC_R = (540, 1283), 833     # el arco pasa por (540, 450) del lienzo: la cima que el generador coloca en ARCO_Y


def tierra_arco(n="tierra_arco"):
    """Diagrama de la curvatura (1080×900): casquete de la Tierra visto de lado, con su cima en (540, 450); mar azul con
    luz del sol, nubes, un poco de tierra a los lados y la atmósfera como un halo fino. Fondo transparente."""
    L = Lienzo(n, 1080, 900, 1161)
    r = random.Random(1161)
    cx, cy = ARC_C
    R = ARC_R
    circ = f"M{cx - R} {cy} A{R} {R} 0 1 0 {cx + R} {cy} A{R} {R} 0 1 0 {cx - R} {cy} Z"
    L.add(f'<circle cx="{cx}" cy="{cy}" r="{R + 46}" fill="{L.rgu(cx, cy, R + 46, R + 46, (0.93, "#5ab0ff", 0), (0.975, "#8ad4ff", 0.6), (1, "#8ad4ff", 0))}"/>')
    cl = L.clip(circ)
    L.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{L.rgu(cx - 180, cy - R + 120, R * 1.3, R * 1.1, (0, "#5ab8f4", 1), (0.35, "#2a7ac8", 1), (0.75, "#124a8e", 1), (1, "#062a5a", 1))}"/>',
          f'<g clip-path="{cl}">')
    for x, y, rx, ry, rot in ((150, 600, 150, 50, -30), (960, 620, 170, 60, 30), (110, 780, 220, 90, -40)):   # tierras de los lados
        pts = [(x + rx * (1 + r.uniform(-0.3, 0.3)) * math.cos(2 * math.pi * k / 12), y + ry * (1 + r.uniform(-0.3, 0.3)) * math.sin(2 * math.pi * k / 12)) for k in range(12)]
        L.add(f'<path d="{suave(pts)}" transform="rotate({rot} {x} {y})" fill="{L.lg((0, "#b8b070"), (0.5, "#6a8a44"), (1, "#8a6a40"))}" opacity="0.9"/>')
    L.add('<g filter="url(#blur8)">')
    for _ in range(36):
        x, y = r.uniform(-50, 1080), r.uniform(470, 900)
        ln = r.uniform(80, 260)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{ln * 0.5:.0f} {r.uniform(-6, 6):.0f} {ln:.0f} {r.uniform(-3, 3):.0f}" stroke="#ffffff" stroke-width="{r.uniform(5, 16):.0f}" '
              f'fill="none" opacity="{r.uniform(0.35, 0.75):.2f}" stroke-linecap="round"/>')
    L.add("</g>", L.brillo(420, 520, 260, 70, "#ffffff", 0.45))
    L.add(L.rect(L.lg((0, "#cfeeff", 0.5), (0.05, "#7ac8ff", 0.15), (0.3, "#000000", 0), (1, "#000814", 0.45)), y=440, h=470), "</g>")
    L.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#d8f2ff" stroke-width="5" opacity="0.85"/>')
    L.guardar(ilus.OUT, n, recorte=circ)
    return _a(n)


def mapa_estrecho(n="mapa_estrecho"):
    """Mapa en relieve (1080×1920, sin textos): arriba el sur de la península con Sierra Nevada nevada en (560, 470) y la
    costa hacia y≈700–960; el Mediterráneo en medio; abajo el norte de África con las montañas del Rif (≈180–450,
    1370–1430) y la costa en y≈1230–1330. Luz rasante desde arriba a la izquierda."""
    L = Lienzo(n, 1080, 1920, 1171)
    r = random.Random(1171)
    # mar con profundidad: más claro (turquesa) cerca de las costas
    L.add(L.rect(L.lg((0, "#1f5f9e"), (0.5, "#13457e"), (1, "#1f5f9e"))))
    norte = [(-20, -20), (1100, -20), (1100, 700), (980, 690), (860, 760), (760, 740), (640, 800), (520, 790), (420, 830), (300, 840), (200, 900), (120, 960), (60, 940), (-20, 900)]
    sur = [(-20, 1300), (60, 1250), (140, 1230), (260, 1260), (380, 1240), (520, 1290), (640, 1270), (780, 1310), (900, 1290), (1100, 1330), (1100, 1940), (-20, 1940)]

    def ruidosa(pts, sem):
        rr = random.Random(sem)
        out = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            out.append((x0, y0))
            if y0 > 0 and y1 > 0 and y0 < 1900 and y1 < 1900 and abs(x1 - x0) > 40:
                for t in (0.33, 0.66):
                    out.append((x0 + (x1 - x0) * t + rr.uniform(-8, 8), y0 + (y1 - y0) * t + rr.uniform(-14, 14)))
        out.append(pts[-1])
        return out
    dn, ds = suave(ruidosa(norte, 1), t=0.25), suave(ruidosa(sur, 2), t=0.25)
    for d in (dn, ds):   # plataforma: aguas someras alrededor de la costa
        L.add(f'<path d="{d}" fill="none" stroke="#3aa0c8" stroke-width="90" opacity="0.35" filter="url(#blur20)"/>',
              f'<path d="{d}" fill="none" stroke="#6ad0e0" stroke-width="30" opacity="0.35" filter="url(#blur8)"/>')
    for _ in range(70):
        x, y = r.uniform(0, 1080), r.uniform(880, 1300)
        L.add(f'<path d="M{x:.0f} {y:.0f} q15 -4 {r.uniform(30, 80):.0f} 0" stroke="#ffffff" stroke-width="2" opacity="{r.uniform(0.08, 0.2):.2f}" fill="none"/>')
    # tierras
    L.add(f'<path d="{dn}" fill="{L.lg((0, "#a8a066"), (0.55, "#c2a46a"), (1, "#b8945a"))}"/>',
          f'<path d="{ds}" fill="{L.lg((0, "#c09c62"), (0.5, "#b08a56"), (1, "#a8844e"))}"/>')
    # manchas de vegetación y de cultivo
    for d, y0, y1 in ((dn, 0, 900), (ds, 1250, 1920)):
        cl = L.clip(d)
        L.add(f'<g clip-path="{cl}">')
        for _ in range(40):
            x, y = r.uniform(0, 1080), r.uniform(y0, y1)
            L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(40, 140):.0f}" ry="{r.uniform(20, 70):.0f}" fill="{r.choice(["#7a8a4a", "#8a9a5a", "#c8aa70", "#6a7a40"])}" opacity="0.35" filter="url(#blur20)"/>')
        L.add("</g>")
    # cordilleras: Sierra Nevada (con nieve) arriba, el Rif abajo; sierras menores
    def sierra(x, y, ancho, alto, nieve, sem):
        rr = random.Random(sem)
        out = []
        for k in range(9):
            px = x - ancho / 2 + ancho * (k + 0.5) / 9 + rr.uniform(-15, 15)
            ph = alto * (1 - abs(k - 4) / 6) * rr.uniform(0.7, 1.1)
            bw = ancho / 9 * 1.8
            out.append(f'<path d="M{px - bw:.0f} {y:.0f} L{px:.0f} {y - ph:.0f} L{px + bw:.0f} {y:.0f} Z" fill="{L.lg((0, "#6a5034"), (1, "#8a6a48"), x2=1, y2=0)}"/>'
                       f'<path d="M{px:.0f} {y - ph:.0f} L{px + bw:.0f} {y:.0f} L{px + bw * 0.3:.0f} {y:.0f} Z" fill="#3a2a1a" opacity="0.45"/>'
                       f'<path d="M{px - bw:.0f} {y:.0f} L{px:.0f} {y - ph:.0f}" stroke="#e8d8b0" stroke-width="2" opacity="0.6"/>')
            if nieve and ph > alto * 0.55:
                out.append(f'<path d="M{px:.0f} {y - ph:.0f} L{px - bw * 0.35:.0f} {y - ph * 0.62:.0f} L{px - bw * 0.1:.0f} {y - ph * 0.7:.0f} L{px + bw * 0.08:.0f} {y - ph * 0.6:.0f} L{px + bw * 0.3:.0f} {y - ph * 0.68:.0f} Z" fill="#ffffff"/>')
        return f'<g filter="url(#sombra)">' + "".join(out) + "</g>"
    L.add(sierra(330, 330, 260, 70, False, 3), sierra(840, 420, 300, 80, False, 4), sierra(170, 640, 200, 60, False, 5))
    L.add(L.brillo(560, 450, 260, 90, "#ffffff", 0.35), sierra(560, 500, 380, 150, True, 6))
    L.add(sierra(310, 1460, 420, 140, False, 7), sierra(760, 1560, 300, 90, False, 8), sierra(500, 1760, 360, 100, False, 9))
    L.add(L.relieve(1172, paths=[dn, ds], freq="0.01 0.012", escala=4, az=225, elev=40, op=0.5, oct=4, modo="soft-light"))
    # costa: espuma blanca y línea oscura
    for d in (dn, ds):
        L.add(f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.75"/>', f'<path d="{d}" fill="none" stroke="#5a4428" stroke-width="2" opacity="0.6"/>')
    # nubecillas con su sombra
    for _ in range(5):
        x, y = r.uniform(80, 1000), r.uniform(150, 1800)
        L.add(f'<ellipse cx="{x + 30:.0f}" cy="{y + 40:.0f}" rx="90" ry="30" fill="#000" opacity="0.12" filter="url(#blur20)"/>',
              f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="90" ry="30" fill="#ffffff" opacity="0.55" filter="url(#blur20)"/>')
    L.add(L.oscuridad(540, 960, 900, 1300, "#04101e", 0.55, 0, 0.1))
    L.guardar(ilus.OUT, n)
    return _a(n)


def bg_espacio_arco(n="bg_espacio_arco"):
    """Escenario de los diagramas de la curvatura (1080×1920): el espacio sobre la Tierra, negro azulado con estrellas y
    nebulosa muy tenue arriba, y el resplandor azul de la atmósfera abajo (detrás del arco, cuya cima va en y=1450)."""
    L = Lienzo(n, 1080, 1920, 1175)
    r = random.Random(1175)
    L.add(L.rect(L.lg((0, "#02030a"), (0.5, "#050b1e"), (0.75, "#0a1838"), (1, "#0c2450"))))
    L.add(L.brillo(820, 420, 520, 280, "#3a2a6a", 0.35, rot=-20), L.brillo(220, 760, 420, 240, "#1a3a6a", 0.35, rot=15),
          L.brillo(600, 240, 300, 160, "#5a2a5a", 0.2, rot=10))
    est = []
    for _ in range(320):
        x, y, rr = r.uniform(0, 1080), r.uniform(0, 1500), r.uniform(0.5, 2.2)
        est.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.1f}" fill="#ffffff" opacity="{r.uniform(0.2, 0.9):.2f}"/>')
    for _ in range(14):
        x, y = r.uniform(0, 1080), r.uniform(0, 1300)
        est.append(f'<path d="M{x - 9:.0f} {y:.0f} L{x + 9:.0f} {y:.0f} M{x:.0f} {y - 9:.0f} L{x:.0f} {y + 9:.0f}" stroke="#ffffff" stroke-width="1.4" opacity="0.7"/><circle cx="{x:.0f}" cy="{y:.0f}" r="2.6" fill="#ffffff"/>')
    L.add("".join(est))
    L.add(L.brillo(540, 1500, 900, 420, "#2a7ad8", 0.5), L.brillo(540, 1460, 700, 160, "#8ad4ff", 0.35))
    L.add(L.rect(L.lg((0, "#04102a", 0), (1, "#041030", 1)), y=1860, h=60))
    L.guardar(ilus.OUT, n)
    return _a(n)


def bg_palacio(n="bg_palacio"):
    """Salón de un palacio nazarí genérico al atardecer (1080×1920): arcada de tres arcos sobre columnas finas, yesería con
    celosía en lo alto, zócalo de alicatado geométrico y suelo de mármol; por los arcos se ve Sierra Nevada nevada con el
    cielo rosado. Luz cálida que entra por la derecha. El centro (540, 1100) queda despejado para la corona."""
    L = Lienzo(n, 1080, 1920, 1185)
    r = random.Random(1185)
    L.add(L.rect(L.lg((0, "#7a5030"), (0.4, "#c89a64"), (0.7, "#e2c08a"), (1, "#a8784a"))))
    # yesería: celosía de rombos (sebka) en la parte alta
    for j in range(16):
        for i in range(14):
            x, y = i * 80 + (j % 2) * 40, 120 + j * 44
            L.add(f'<path d="M{x} {y} L{x + 40} {y - 22} L{x + 80} {y} L{x + 40} {y + 22} Z" fill="none" stroke="#8a5a30" stroke-width="3" opacity="0.4"/>'
                  f'<path d="M{x + 2} {y + 2} L{x + 40} {y - 19} L{x + 78} {y + 2}" fill="none" stroke="#fff0d0" stroke-width="1.5" opacity="0.35"/>')
    L.add(f'<rect y="820" width="1080" height="34" fill="{L.lg((0, "#f0d8a8"), (1, "#8a5a30"))}"/>')
    # tres arcos: huecos al exterior (cielo rosado y la sierra nevada)
    arcos = [(190, 260), (540, 300), (890, 260)]
    huecos = []
    for cx, wd in arcos:
        y0, y1 = 920, 1560
        d = f"M{cx - wd / 2} {y1} L{cx - wd / 2} {y0 + wd * 0.55} A{wd / 2} {wd * 0.62} 0 0 1 {cx + wd / 2} {y0 + wd * 0.55} L{cx + wd / 2} {y1} Z"
        huecos.append(d)
    cl = L.clip(*huecos)
    L.add(f'<g clip-path="{cl}">', L.rect(L.lg((0, "#3a3a7a"), (0.45, "#c87a8a"), (0.75, "#ffb07a"), (1, "#ffd8a0")), y=900, h=700))
    L.add(_cordal(L, r, -40, 1120, 1460, 300, 12, 60, ("#8a7aa8", "#b08aa0"), nieve="#ffe8e8", nieve_h=0.35, op=1.0, luz=-1))
    L.add(L.bruma(1440, 80, "#ffd0b0", 0.5))
    L.add(f'<rect y="1470" width="1080" height="120" fill="{L.lg((0, "#5a4a5a"), (1, "#3a2a3a"))}"/>')
    for _ in range(40):   # tejados y luces de la ciudad abajo
        x, y = r.uniform(0, 1080), r.uniform(1480, 1560)
        L.add(f'<rect x="{x:.0f}" y="{y:.0f}" width="{r.uniform(14, 40):.0f}" height="{r.uniform(8, 18):.0f}" fill="#e8d8c8" opacity="0.5"/>'
              f'<rect x="{x + 4:.0f}" y="{y + 4:.0f}" width="3" height="4" fill="#ffd27a" opacity="0.9"/>')
    L.add("</g>")
    for cx, wd in arcos:   # orla de los arcos con arquillos (lóbulos) y dovelas
        y0 = 920
        for k in range(9):
            a0 = math.pi + math.pi * k / 9
            a1 = math.pi + math.pi * (k + 1) / 9
            am = (a0 + a1) / 2
            rx, ry = wd / 2, wd * 0.62
            cy = y0 + wd * 0.55
            L.add(f'<circle cx="{cx + rx * math.cos(am):.0f}" cy="{cy + ry * math.sin(am):.0f}" r="{wd * 0.09:.0f}" fill="none" stroke="#f4e2c0" stroke-width="6" opacity="0.7"/>')
        L.add(f'<path d="M{cx - wd / 2 - 26} 1560 L{cx - wd / 2 - 26} {y0 + wd * 0.55} A{wd / 2 + 26} {wd * 0.62 + 26} 0 0 1 {cx + wd / 2 + 26} {y0 + wd * 0.55} L{cx + wd / 2 + 26} 1560" '
              f'fill="none" stroke="#6a4024" stroke-width="10" opacity="0.6"/>')
    for x in (40, 345, 735, 1040):   # columnas finas de mármol con capitel
        L.add(f'<rect x="{x - 16}" y="1120" width="32" height="440" fill="{L.lg((0, "#a89a88"), (0.4, "#f6efe4"), (1, "#8a7c6a"), x2=1, y2=0)}"/>',
              f'<rect x="{x - 30}" y="1090" width="60" height="40" rx="6" fill="{L.lg((0, "#c8a874"), (1, "#7a5a34"))}"/>',
              f'<rect x="{x - 26}" y="1552" width="52" height="20" rx="4" fill="#8a7a66"/>')
    # zócalo de alicatado: estrellas de ocho puntas en verde, azul, negro y ocre
    L.add(f'<rect y="1570" width="1080" height="150" fill="#f2ead8"/>')
    cols = ["#1f6a4a", "#1f4a8a", "#1a1a1a", "#c88a2a"]
    for i in range(14):
        for j in range(2):
            x, y = 40 + i * 80, 1610 + j * 74
            c = cols[(i + j) % 4]
            pts = []
            for k in range(16):
                rr = 34 if k % 2 == 0 else 18
                a_ = k * math.pi / 8
                pts.append(f"{x + rr * math.cos(a_):.0f} {y + rr * math.sin(a_):.0f}")
            L.add(f'<path d="M{" L".join(pts)} Z" fill="{c}" opacity="0.9"/><circle cx="{x}" cy="{y}" r="8" fill="#f2ead8"/>')
    L.add(f'<rect y="1716" width="1080" height="12" fill="#6a4024"/>')
    L.add(f'<rect y="1728" width="1080" height="200" fill="{L.lg((0, "#d8ccb8"), (1, "#a89a84"))}"/>')
    for k in range(6):
        L.add(f'<path d="M{-200 + k * 300} 1728 L{-600 + k * 420} 1920" stroke="#8a7c68" stroke-width="2" opacity="0.5"/>')
    L.add(L.luz(980, 800, 900, 900, "#ffc070", 0.35))
    L.add(L.oscuridad(540, 1100, 800, 1100, "#2a1208", 0.6, 0, 0.12))
    L.guardar(ilus.OUT, n)
    return _a(n)


# =========================================================================== la playa
def bg_playa(n="bg_playa"):
    """Playa mirando al mar abierto (1080×1920): sol a la izquierda (250, 420), horizonte recto en y=1000, el mar hasta
    y≈1560 con camino de destellos, espuma de la orilla y arena desde y≈1570 (llana delante, para la persona)."""
    L = Lienzo(n, 1080, 1920, 1181)
    r = random.Random(1181)
    yhz, yor, sx, sy = 1000, 1550, 250, 420
    L.add(L.rect(L.lg((0, "#2a76c8"), (0.55, "#6cb8ec"), (0.9, "#d8eef8"), (1, "#f2f6f2")), h=yhz + 10))
    L.add(L.luz(sx, sy, 900, 800, "#fff4c8", 0.6), L.brillo(sx, sy, 220, 220, "#ffffff", 0.9), f'<circle cx="{sx}" cy="{sy}" r="64" fill="#fffef4"/>')
    for k in range(12):
        a_ = k * math.pi / 6 + 0.2
        L.add(f'<path d="M{sx + math.cos(a_) * 90:.0f} {sy + math.sin(a_) * 90:.0f} L{sx + math.cos(a_) * 460:.0f} {sy + math.sin(a_) * 460:.0f}" stroke="#fffbe0" stroke-width="{r.uniform(10, 30):.0f}" opacity="0.08" stroke-linecap="round"/>')
    for k in range(3):
        L.add(_nube(L, r.uniform(450, 1050), r.uniform(560, 880), r.uniform(0.45, 0.8), r, "#ffffff", "#d8ecf8", 0.8))
    L.add(f'<rect y="{yhz}" width="1080" height="{yor - yhz + 40}" fill="{L.lg((0, "#1a5a9a"), (0.4, "#2a86c0"), (0.85, "#36b8c8"), (1, "#7ae0d0"))}"/>')
    L.add(f'<path d="M0 {yhz} L1080 {yhz}" stroke="#eef8ff" stroke-width="3" opacity="0.7"/>')
    for _ in range(420):
        t = r.random() ** 1.5
        y = yhz + 4 + (yor - yhz) * t
        x = sx + r.gauss(0, 30 + 200 * t)
        L.add(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(4, 20) * (0.3 + t):.1f} 0" stroke="#ffffff" stroke-width="{1 + t * 2:.1f}" opacity="{r.uniform(0.4, 1):.2f}"/>')
    for _ in range(200):
        y = yhz + 6 + (yor - yhz) * r.random() ** 1.2
        x = r.uniform(0, 1080)
        L.add(f'<path d="M{x:.0f} {y:.0f} q6 -3 {12 + (y - yhz) / 16:.0f} 0" stroke="#bfe8f0" stroke-width="{1 + (y - yhz) / 300:.1f}" opacity="0.45" fill="none"/>')
    # velero lejano en el horizonte
    L.add('<path d="M748 996 L778 996 L774 1000 L752 1000 Z" fill="#f4f4f0"/><path d="M762 994 L762 962 L776 994 Z" fill="#ffffff"/><path d="M760 994 L760 968 L750 994 Z" fill="#e8eef4"/>')
    for k in range(3):
        y = yor - 46 + k * 26
        pts = linea_ruido(r, -40, y, 1120, y + 10, 14, 10, 0.8)
        L.add(f'<path d="{suave(pts, cerrado=False)}" stroke="#ffffff" stroke-width="{5 + k * 2}" opacity="{0.5 + k * 0.15:.2f}" fill="none"/>')
    pts = linea_ruido(r, -40, yor + 18, 1120, yor + 26, 14, 8, 0.8)
    L.add(f'<path d="{suave(pts, cerrado=False)} L1120 1960 L-40 1960 Z" fill="{L.lg((0, "#c8a46a"), (0.1, "#ecd29a"), (0.5, "#f2dca8"), (1, "#d8b47a"))}"/>',
          f'<path d="{suave(pts, cerrado=False)}" stroke="#a8844a" stroke-width="6" opacity="0.35" fill="none"/>')
    for _ in range(36):
        y = yor + 60 + (1920 - yor) * r.random() ** 0.8
        x = r.uniform(-50, 1080)
        ln = r.uniform(60, 220)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{ln / 2:.0f} -6 {ln:.0f} 0" stroke="#b89058" stroke-width="2" opacity="0.3" fill="none"/>'
              f'<path d="M{x:.0f} {y - 2:.0f} q{ln / 2:.0f} -6 {ln:.0f} 0" stroke="#fff4d8" stroke-width="1.5" opacity="0.4" fill="none"/>')
    for _ in range(30):
        x, y = r.uniform(0, 1080), r.uniform(yor + 80, 1900)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(2, 5):.1f}" ry="{r.uniform(1.5, 3):.1f}" fill="{r.choice(["#fff8ec", "#f0c8b0", "#e8d8c8"])}" opacity="0.85"/>')
    L.add(L.relieve(1182, freq="0.02 0.06", escala=2, az=200, elev=55, op=0.25, oct=3, modo="soft-light", caja=(0, yor, 1080, 1920 - yor)))
    L.add(L.luz(sx, yor, 1200, 500, "#ffd890", 0.2))
    L.guardar(ilus.OUT, n)
    return _a(n)


# =========================================================================== objetos
def prismaticos(n="prismaticos"):
    """Prismáticos vistos de frente (760×440): dos cuerpos de goma negra con textura, objetivos grandes con tratamiento
    azul-violeta que reflejan el cielo y una sierra, puente central con rueda de enfoque."""
    z = Lz(n, 760, 440, **SOL)
    goma = mat("#2a2d33", "#4a4e57", "#121418")
    z(f'<ellipse cx="380" cy="420" rx="320" ry="16" fill="{z.rad((380, 420), 320, [(0, "#000", 0.35), (1, "#000", 0)])}"/>')
    IP.forma(z, "M300 120 Q380 96 460 120 L470 250 Q380 270 290 250 Z", goma, (380, 100), (380, 270))
    z(f'<rect x="340" y="70" width="80" height="60" rx="18" fill="{z.lin((340, 0), (420, 0), [(0, "#15171b"), (0.4, "#5a5e66"), (1, "#15171b")])}"/>')
    for k in range(9):
        z(f'<path d="M{346 + k * 8} 74 L{346 + k * 8} 126" stroke="#0a0b0d" stroke-width="3" opacity="0.7"/>')
    for cx in (200, 560):
        IP.forma(z, f"M{cx - 168} 230 A168 168 0 1 0 {cx + 168} 230 A168 168 0 1 0 {cx - 168} 230 Z", goma, (cx + 120, 80), (cx - 120, 380))
        rr = random.Random(cx)
        for _ in range(120):   # textura de goma
            a, d_ = rr.uniform(0, 6.28), rr.uniform(130, 165)
            z(f'<circle cx="{cx + d_ * math.cos(a):.1f}" cy="{230 + d_ * math.sin(a):.1f}" r="1.6" fill="#000" opacity="0.35"/>')
        z(f'<circle cx="{cx}" cy="230" r="128" fill="{z.lin((cx - 128, 100), (cx + 128, 360), [(0, "#9aa0aa"), (0.5, "#3a3e46"), (1, "#c8ccd4")])}"/>',
          f'<circle cx="{cx}" cy="230" r="114" fill="#06080e"/>')
        cl = z.clip(f"M{cx - 104} 230 A104 104 0 1 0 {cx + 104} 230 A104 104 0 1 0 {cx - 104} 230 Z")
        z(f'<g clip-path="{cl}"><rect x="{cx - 110}" y="120" width="220" height="220" fill="{z.rad((cx, 200), 140, [(0, "#3a5aa8"), (0.6, "#1a2a6a"), (1, "#0a0a20")])}"/>',
          f'<path d="M{cx - 110} 250 L{cx - 70} 220 L{cx - 40} 236 L{cx} 200 L{cx + 30} 226 L{cx + 70} 210 L{cx + 110} 240 L{cx + 110} 340 L{cx - 110} 340 Z" fill="#5a3a8a" opacity="0.6"/>',
          f'<path d="M{cx} 200 L{cx - 12} 212 L{cx + 10} 214 Z" fill="#e8eaff" opacity="0.7"/>',
          f'<ellipse cx="{cx - 40}" cy="180" rx="44" ry="26" fill="#ffffff" opacity="0.55" transform="rotate(-30 {cx - 40} 180)"/>',
          f'<circle cx="{cx + 46}" cy="268" r="10" fill="#ffffff" opacity="0.5"/>',
          f'<path d="M{cx - 104} 230 A104 104 0 0 1 {cx + 104} 230" stroke="#8a6aff" stroke-width="8" fill="none" opacity="0.35"/></g>')
        z(f'<path d="M{cx - 150} 160 A160 160 0 0 1 {cx + 40} 74" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.18" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def corona(n="corona"):
    """Corona real de oro (640×440) de aspecto andalusí: aro con arquillos y filigrana, almenas con perlas, piedras rojas y
    verdes; oro con degradado, sombra propia y luz de borde."""
    z = Lz(n, 640, 440, **SOL)
    oro = mat("#d8a838", "#ffe58a", "#7a5410")
    z(f'<ellipse cx="320" cy="414" rx="270" ry="18" fill="{z.rad((320, 414), 270, [(0, "#000", 0.4), (1, "#000", 0)])}"/>')
    # interior (terciopelo rojo) visto por detrás
    z(f'<path d="M80 200 Q320 150 560 200 L560 320 Q320 290 80 320 Z" fill="{z.lin((0, 180), (0, 320), [(0, "#4a0c14"), (1, "#8a1a24")])}"/>')
    puntas = "M70 330 L60 150 L120 210 L170 110 L230 200 L320 60 L410 200 L470 110 L520 210 L580 150 L570 330 Z"
    IP.forma(z, puntas, oro, (520, 80), (120, 360))
    cl = z.clip(puntas)
    z(f'<g clip-path="{cl}">')
    for x in (170, 320, 470):   # filigrana
        z(f'<path d="M{x} {150 if x != 320 else 110} Q{x - 40} 230 {x} 290 Q{x + 40} 230 {x} {150 if x != 320 else 110}" fill="none" stroke="#8a5a10" stroke-width="5" opacity="0.6"/>')
    z("</g>")
    aro = "M60 300 Q320 270 580 300 L584 380 Q320 352 56 380 Z"
    IP.forma(z, aro, oro, (560, 290), (80, 380))
    for k in range(11):   # arquillos del aro
        x = 80 + k * 48
        z(f'<path d="M{x} 368 L{x} 330 Q{x + 24} 306 {x + 48} 330 L{x + 48} 366" fill="none" stroke="#7a5410" stroke-width="3" opacity="0.6"/>')
    for x, c in ((140, "#1f8a5a"), (230, "#c0182a"), (320, "#1f4ac8"), (410, "#c0182a"), (500, "#1f8a5a")):
        z(f'<ellipse cx="{x}" cy="336" rx="22" ry="17" fill="#5a3a08"/>',
          f'<ellipse cx="{x}" cy="335" rx="17" ry="13" fill="{z.rad((x - 5, 330), 20, [(0, mix(c, "#ffffff", 0.6)), (0.5, c), (1, mix(c, "#000000", 0.5))])}"/>',
          f'<ellipse cx="{x - 5}" cy="330" rx="5" ry="3.5" fill="#ffffff" opacity="0.85"/>')
    for x, y in ((60, 150), (170, 110), (320, 60), (470, 110), (580, 150)):
        z(f'<circle cx="{x}" cy="{y - 14}" r="17" fill="{z.rad((x - 6, y - 20), 20, [(0, "#ffffff"), (0.5, "#f0ead8"), (1, "#a89a78")])}"/>',
          f'<circle cx="{x - 5}" cy="{y - 19}" r="4" fill="#ffffff"/>')
    z('<path d="M90 300 Q320 274 560 300" stroke="#fff6c8" stroke-width="5" fill="none" opacity="0.8"/>',
      '<path d="M330 80 L400 200" stroke="#fff6c8" stroke-width="5" opacity="0.5" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def lapida_nieve(n="lapida_nieve"):
    """Montón de piedras de cumbre cubierto de nieve (760×520), sin cruces ni símbolos: piedras facetadas apiladas en cono,
    luz por la derecha, nieve en lo alto y sobre cada piedra, y sombra azulada en la nieve. Base en y≈490."""
    L = Lienzo(n, 760, 520, 1191)
    r = random.Random(1191)
    L.add(f'<ellipse cx="380" cy="488" rx="350" ry="30" fill="{L.rgu(380, 488, 350, 30, (0, "#3a5a8a", 0.55), (1, "#3a5a8a", 0))}"/>')
    filas = [(470, 300, 6), (410, 250, 5), (350, 200, 5), (292, 150, 4), (238, 100, 3), (190, 56, 2)]
    for y, semi, k in filas:
        for j in range(k):
            x = 380 - semi + (2 * semi) * (j + 0.5) / k + r.uniform(-14, 14)
            an = (2 * semi / k) * r.uniform(1.05, 1.3)
            al = min(an * 0.62, 70)
            cols = r.choice([("#2a2830", "#5a5660", "#b0aa9e"), ("#302a26", "#6a6056", "#bcb09e"), ("#26282e", "#4e525c", "#a0a6ae")])
            L.add(L.pedrusco(x, y + r.uniform(-6, 6), an, al, 1, cols, r=r, sombra=True, borde="#fff4dc"))
            L.add(f'<path d="M{x - an * 0.42:.0f} {y - al * 0.72:.0f} Q{x - an * 0.05:.0f} {y - al * 1.05:.0f} {x + an * 0.4:.0f} {y - al * 0.7:.0f} '
                  f'Q{x + an * 0.1:.0f} {y - al * 0.82:.0f} {x - an * 0.42:.0f} {y - al * 0.72:.0f} Z" fill="#f8fbff"/>')
    L.add(f'<path d="M318 196 Q340 140 386 132 Q436 140 456 196 Q420 180 386 184 Q350 180 318 196 Z" fill="{L.lg((0, "#ffffff"), (1, "#dce8f6"))}"/>',
          f'<path d="M30 488 Q200 458 380 466 Q560 458 730 488 L730 520 L30 520 Z" fill="{L.lg((0, "#ffffff"), (1, "#c8d8ec"))}"/>')
    L.guardar(ilus.OUT, n, recorte="M20 520 L20 60 L740 60 L740 520 Z")
    return _a(n)


def ojo_simple(n="ojo_simple"):
    """Primerísimo plano de un ojo castaño (900×500) con párpados, pestañas, ceja, piel con luz y el horizonte del mar
    reflejado en la córnea; bordes que se funden (sin recorte duro)."""
    z = Lz(n, 900, 500, **SOLI)
    piel = dict(b="#d9a37c", s="#a8724f", l="#f0c8a4")
    z.defs.append('<radialGradient id="ojsfade" cx="0.5" cy="0.5" r="0.5"><stop offset="0.6" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>'
                  '<mask id="ojsm" maskUnits="userSpaceOnUse" x="0" y="0" width="900" height="500"><ellipse cx="450" cy="250" rx="450" ry="250" fill="url(#ojsfade)"/></mask>')
    z('<g mask="url(#ojsm)">')
    z(f'<rect width="900" height="500" fill="{z.lin((0, 0), (900, 500), [(0, piel["l"]), (0.5, piel["b"]), (1, piel["s"])])}"/>')
    z(f'<path d="M150 120 Q450 20 780 110" stroke="{piel["s"]}" stroke-width="40" fill="none" opacity="0.35" filter="url(#blur20)"/>')
    rr = random.Random(5)
    for k in range(90):   # ceja
        t = k / 90
        x = 180 + 560 * t
        y = 96 - 60 * math.sin(math.pi * t) + rr.uniform(-8, 8)
        z(f'<path d="M{x:.0f} {y + 20:.0f} q{18 + rr.uniform(0, 8):.0f} {-14 - rr.uniform(0, 8):.0f} {34 + rr.uniform(0, 10):.0f} {-12:.0f}" stroke="#2a1a10" stroke-width="{rr.uniform(3, 5):.1f}" fill="none" opacity="0.85" stroke-linecap="round"/>')
    z(f'<path d="M150 290 Q450 120 760 270" stroke="{piel["s"]}" stroke-width="14" fill="none" opacity="0.6"/>')   # pliegue del párpado
    ojo = "M170 300 Q440 150 740 290 Q450 430 170 300 Z"
    z(f'<path d="{ojo}" fill="{z.lin((0, 170), (0, 420), [(0, "#e6dcd4"), (0.5, "#fbf6f2"), (1, "#dccfc6")])}"/>')
    cl = z.clip(ojo)
    z(f'<g clip-path="{cl}">',
      f'<circle cx="450" cy="285" r="118" fill="{z.rad((450, 285), 118, [(0, "#2a1608"), (0.35, "#6a3a18"), (0.7, "#8a5a28"), (0.92, "#4a2a10"), (1, "#1a0c04")])}"/>')
    for k in range(60):   # fibras del iris
        a = k * 6.283 / 60
        z(f'<path d="M{450 + 42 * math.cos(a):.1f} {285 + 42 * math.sin(a):.1f} L{450 + 112 * math.cos(a + 0.05):.1f} {285 + 112 * math.sin(a + 0.05):.1f}" stroke="{rr.choice(["#c89048", "#3a1e08", "#a87030"])}" stroke-width="2" opacity="0.45"/>')
    z('<circle cx="450" cy="285" r="44" fill="#050302"/>',
      # el mar y el horizonte reflejados en la córnea
      '<path d="M372 262 Q450 248 528 262 L528 300 Q450 312 372 300 Z" fill="#7ab8e8" opacity="0.28"/>',
      '<path d="M372 262 Q450 250 528 262" stroke="#ffffff" stroke-width="3" opacity="0.6" fill="none"/>',
      '<ellipse cx="410" cy="238" rx="26" ry="16" fill="#ffffff" opacity="0.92" transform="rotate(-20 410 238)"/>',
      '<circle cx="492" cy="320" r="7" fill="#ffffff" opacity="0.6"/>',
      f'<path d="M170 300 Q440 150 740 290 L740 230 L170 230 Z" fill="{piel["s"]}" opacity="0.35"/>',   # sombra del párpado de arriba
      "</g>")
    z(f'<path d="M170 300 Q440 150 740 290" stroke="#2a1a14" stroke-width="7" fill="none"/>',
      f'<path d="M180 304 Q450 420 730 292" stroke="{piel["s"]}" stroke-width="5" fill="none" opacity="0.8"/>',
      '<ellipse cx="190" cy="300" rx="22" ry="12" fill="#d88a80" opacity="0.8"/>')
    for k in range(34):   # pestañas
        t = (k + 0.5) / 34
        x = (1 - t) ** 2 * 170 + 2 * t * (1 - t) * 440 + t * t * 740
        y = (1 - t) ** 2 * 300 + 2 * t * (1 - t) * 150 + t * t * 290
        ln = 20 + 26 * math.sin(math.pi * t)
        z(f'<path d="M{x:.0f} {y:.0f} q{-4 + 14 * t:.0f} {-ln * 0.6:.0f} {6 + 18 * t:.0f} {-ln:.0f}" stroke="#1a0e08" stroke-width="3.2" fill="none" stroke-linecap="round"/>')
    z("</g>")
    z.guardar()
    return _a(n)


# =========================================================================== generar
def generar(dirsvg):
    os.makedirs(dirsvg, exist_ok=True)
    ilus.OUT = dirsvg
    Lz.guardar = _guardar
    try:
        excursionista(); montanero_senala(); montanero_cara(); persona_pie(); persona_pie_clara()
        prismaticos(); corona(); ojo_simple()
        ilus.OUT = dirsvg
        bg_cumbre(); bg_vista_africa(); bg_vista_africa_sin(); bg_montanas_dia(); montana(); tierra_arco(); mapa_estrecho(); bg_playa(); lapida_nieve(); bg_espacio_arco(); bg_palacio()
    finally:
        Lz.guardar = _guardar_lz
    return NOMBRES


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
