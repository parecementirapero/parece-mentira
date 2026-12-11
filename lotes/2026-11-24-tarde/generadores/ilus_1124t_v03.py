"""Vídeo 03 del lote 2026-11-24-tarde («Los vikingos NO llevaban cuernos») redibujado con el ESTILO DEL VÍDEO LARGO
(luz principal arriba a la izquierda, degradados de volumen, luz de borde, sombra de contacto, grano y fondos por capas).
Mismos nombres y mismos lienzos que las piezas del vídeo 03 en `ilus_1124t.py` (para que `gen_03.py` siga encajando);
las personas son del sistema del vídeo largo (`figura` / `cabeza` de `ilus_personajes`): genéricas, de frente, sin parecido
con nadie real ni con personajes de series o películas. Sin texto, logotipos ni banderas. Nada sangriento.
Piezas nuevas (solo las usa `gen_03_v2.py`): bg_museo_vik, arqueologo_a/_b (cava), arqueologo_sorpresa.
Uso: python3 ilus_1124t_v03.py DIR_SVG"""
import math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_escenarios import linea_ruido, _nube, mezcla  # noqa: E402
from ilus_escenarios import suave as suave_e  # noqa: E402
from ilus_personajes import (Lz, _pj, mat, oscuro, mix, F, P, D, ad, figura, sombra_suelo, forma, tubo, pliegue,  # noqa: E402
                             pie_suelo, PIEL2, PIEL4)

SOL = dict(luz=(-0.6, -0.8), rim="#fff1d8")
FRIO = dict(luz=(-0.6, -0.8), rim="#d6ecff")
TEATRO = dict(luz=(-0.45, -0.9), rim="#ffd890")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _lz(n, w, h, luz=SOL):
    z = Lz(n, w, h, luz=luz["luz"], rim=luz["rim"])
    # rectángulo invisible del tamaño del lienzo: la región del filtro de textura cubre también los trazos que sobresalen
    z(f'<rect width="{w}" height="{h}" fill="#000000" opacity="0"/>')
    return z


def _bz(c, t):
    """Punto de una curva de Bézier cúbica c = [p0, p1, p2, p3] en t."""
    u = 1 - t
    return tuple(u ** 3 * c[0][i] + 3 * u * u * t * c[1][i] + 3 * u * t * t * c[2][i] + t ** 3 * c[3][i] for i in (0, 1))


def _filtro_manchas(z, color, sem, freq=0.03, corte=1.0, contraste=2.6, oct=3):
    """Filtro de ruido que pinta manchas de `color` (óxido, pátina, verdín)."""
    i = z.id()
    r, g, b = [int(color[k:k + 2], 16) / 255 for k in (1, 3, 5)]
    z.defs.append(f'<filter id="{i}" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">'
                  f'<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="{oct}" seed="{sem}"/>'
                  f'<feColorMatrix type="matrix" values="0 0 0 0 {r:.3f}  0 0 0 0 {g:.3f}  0 0 0 0 {b:.3f}  {contraste} 0 0 0 -{corte}"/></filter>')
    return f"url(#{i})"


def _remache(z, x, y, r, m):
    g = z.rad((x - r * 0.35, y - r * 0.35), r * 1.2, [(0, m["l"]), (0.5, m["b"]), (1, m["s"])])
    return (f'<circle cx="{F(x + r * 0.25)}" cy="{F(y + r * 0.3)}" r="{F(r)}" fill="#000" opacity="0.35"/>'
            f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r)}" fill="{g}"/>'
            f'<circle cx="{F(x - r * 0.35)}" cy="{F(y - r * 0.35)}" r="{F(r * 0.3)}" fill="#ffffff" opacity="0.8"/>')


ACERO = dict(b="#8e98a6", l="#eef3f8", s="#323a48")
LATON = dict(b="#b8862e", l="#f6d98a", s="#5a3e10")
HIERRO = dict(b="#5d5854", l="#a39b90", s="#1f1b19")
BRONCE = dict(b="#b07a32", l="#f6d088", s="#4e3010")


# =========================================================================== CASCO «DE DISFRAZ» (900×620) Y CUERNOS (300×360)
C_EXT = [(186, 338), (92, 318), (12, 212), (36, 22)]      # borde exterior: de la base a la punta
C_INT = [(36, 22), (80, 140), (152, 214), (238, 232)]     # borde interior: de la punta a la base


def _cuerno(z, ox=0.0, oy=0.0, esp=False):
    """Cuerno de marfil con anillos, volumen y collar de latón. Coordenadas del lienzo del cuerno (300×360) desplazadas (ox, oy);
    esp=True: el de la derecha (espejo), con la luz siempre desde arriba a la izquierda."""
    X = (lambda p: (ox + 300 - p[0], oy + p[1])) if esp else (lambda p: (ox + p[0], oy + p[1]))
    e, i = [X(p) for p in C_EXT], [X(p) for p in C_INT]
    d = f"M{P(e[0])} C{P(e[1])} {P(e[2])} {P(e[3])} C{P(i[1])} {P(i[2])} {P(i[3])} Z"
    g = z.lin(X((212, 290)), X((36, 22)), [(0, "#b89868"), (0.25, "#efdcb4"), (0.55, "#f6e8c8"), (0.8, "#d8b67c"), (0.93, "#8a5e30"), (1, "#4a2e14")])
    z(f'<path d="{d}" fill="{g}"/>')
    cl = z.clip(d)
    luz_borde = (f"M{P(e[0])} C{P(e[1])} {P(e[2])} {P(e[3])}") if not esp else (f"M{P(i[0])} C{P(i[1])} {P(i[2])} {P(i[3])}")
    som_borde = (f"M{P(i[0])} C{P(i[1])} {P(i[2])} {P(i[3])}") if not esp else (f"M{P(e[0])} C{P(e[1])} {P(e[2])} {P(e[3])}")
    z(f'<g clip-path="{cl}">'
      f'<path d="{som_borde}" fill="none" stroke="#6a4a24" stroke-width="58" opacity="0.5"/>'
      f'<path d="{som_borde}" fill="none" stroke="#5a3a1a" stroke-width="22" opacity="0.45"/>'
      f'<path d="{som_borde}" fill="none" stroke="{z.rim}" stroke-width="7" opacity="0.75"/>'
      f'<path d="{luz_borde}" fill="none" stroke="#fffaf0" stroke-width="26" opacity="0.55"/>')
    # anillos de crecimiento
    for k in range(13):
        t = 0.1 + k * 0.062
        A, B = _bz(e, t), _bz(i, 1 - t)
        M = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
        tip = e[3]
        v = (tip[0] - M[0], tip[1] - M[1])
        L = math.hypot(*v) or 1
        c = (M[0] + v[0] / L * 10, M[1] + v[1] / L * 10)
        wv = 3.2 - k * 0.15
        z(f'<path d="M{P(A)} Q{P(c)} {P(B)}" fill="none" stroke="#8a6a3e" stroke-width="{F(wv)}" opacity="0.55"/>'
          f'<path d="M{P((A[0], A[1] - 3))} Q{P((c[0], c[1] - 3))} {P((B[0], B[1] - 3))}" fill="none" stroke="#fff8e6" stroke-width="{F(wv * 0.6)}" opacity="0.5"/>')
    # brillo especular a lo largo (dentro del cuerno)
    pts = [_bz(e if not esp else list(reversed(i)), t) for t in (0.25, 0.45, 0.65)]
    hp = [(p[0] + (16 if not esp else 14), p[1] + (2 if not esp else 6)) for p in pts]
    z(f'<path d="M{P(hp[0])} Q{P(hp[1])} {P(hp[2])}" fill="none" stroke="#ffffff" stroke-width="7" opacity="0.6" stroke-linecap="round"/>')
    z('</g>')
    # collar de latón en la base
    A, B = _bz(e, 0.04), _bz(i, 0.96)
    gc = z.lin((A[0], min(A[1], B[1]) - 20), (B[0], max(A[1], B[1]) + 20), [(0, LATON["l"]), (0.45, LATON["b"]), (1, LATON["s"])])
    z(f'<path d="M{P(A)} L{P(B)}" stroke="#3a2808" stroke-width="40" stroke-linecap="round" opacity="0.5"/>'
      f'<path d="M{P(A)} L{P(B)}" stroke="{gc}" stroke-width="34" stroke-linecap="round"/>'
      f'<path d="M{P((A[0] - 6, A[1] - 8))} L{P((B[0] - 6, B[1] - 8))}" stroke="#fff4c8" stroke-width="5" stroke-linecap="round" opacity="0.65"/>')
    for t in (0.3, 0.7):
        q = (A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t)
        z(_remache(z, q[0], q[1], 6, LATON))
    return d


DOMO = "M210 450 C210 220 330 140 450 140 C570 140 690 220 690 450 Z"


def _domo_acero(z, alas_luz=False):
    g = z.rad((360, 240), 440, [(0, "#f6f9fc"), (0.18, "#c8d0da"), (0.45, "#8994a3"), (0.75, "#545d6c"), (1, "#2a303c")], foco=(330, 220))
    z(f'<path d="{DOMO}" fill="{g}"/>')
    cl = z.clip(DOMO)
    z(f'<g clip-path="{cl}">'
      # reflejo del cielo (arriba claro), horizonte oscuro y suelo cálido abajo
      f'<rect x="200" y="300" width="500" height="70" fill="{z.lin((0, 300), (0, 370), [(0, "#1e2632", 0), (0.5, "#1e2632", 0.42), (1, "#1e2632", 0)])}"/>'
      f'<rect x="200" y="370" width="500" height="90" fill="{z.lin((0, 370), (0, 460), [(0, "#c89a6a", 0), (1, "#c89a6a", 0.35)])}"/>'
      f'<path d="{DOMO}" fill="none" stroke="{z.lin((420, 0), (700, 0), [(0, z.rim, 0), (0.7, z.rim, 0), (1, z.rim, 0.9)])}" stroke-width="16"/>'
      # cresta central
      f'<path d="M438 140 L462 140 L468 432 L432 432 Z" fill="{z.lin((432, 0), (468, 0), [(0, "#f4f7fa"), (0.45, "#a2acba"), (1, "#3c4452")])}"/>'
      '</g>')
    for y in range(180, 420, 52):
        z(_remache(z, 450, y, 7, ACERO))
    z(f'<ellipse cx="350" cy="232" rx="78" ry="30" transform="rotate(-38 350 232)" fill="#ffffff" opacity="0.75" filter="url(#blur8)"/>'
      f'<ellipse cx="338" cy="226" rx="34" ry="11" transform="rotate(-38 338 226)" fill="#ffffff" opacity="0.95"/>'
      f'<path d="M262 380 C262 300 300 240 350 205" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.4" stroke-linecap="round"/>')
    # banda de latón con remaches
    banda = "M194 420 C300 402 600 402 706 420 L706 484 C600 466 300 466 194 484 Z"
    gb = z.lin((0, 404), (0, 484), [(0, LATON["l"]), (0.3, "#e2b860"), (0.62, LATON["b"]), (1, LATON["s"])])
    z(f'<path d="M194 484 C300 466 600 466 706 484 L706 492 C600 476 300 476 194 492 Z" fill="#000" opacity="0.3"/>'
      f'<path d="{banda}" fill="{gb}"/>'
      f'<path d="M196 424 C300 406 600 406 704 424" fill="none" stroke="#fff6d2" stroke-width="4" opacity="0.7"/>'
      f'<path d="{banda}" fill="none" stroke="{z.lin((450, 0), (706, 0), [(0, z.rim, 0), (1, z.rim, 0.8)])}" stroke-width="6"/>')
    for k in range(9):
        x = 232 + k * 54.5
        y = 446 - 14 * math.sin(math.pi * (x - 194) / 512)
        z(_remache(z, x, y, 8.5, LATON))


def _alas(z):
    """Alas blancas a los dos lados del casco (detrás de la cúpula)."""
    for s in (-1, 1):
        bx = 450 + s * 215
        for k in range(6):
            a = math.radians(-70 + k * 14)            # de casi horizontal a casi vertical
            L = 330 - k * 22
            tip = (bx + s * math.cos(a) * L * 0.2 + s * L * math.cos(math.radians(20 + k * 12)) * 0.8,
                   330 - L * math.sin(math.radians(20 + k * 12)) - 20)
            base = (bx, 330 - k * 8)
            mid = ((base[0] + tip[0]) / 2, (base[1] + tip[1]) / 2)
            n = (-(tip[1] - base[1]), tip[0] - base[0])
            ln = math.hypot(*n) or 1
            n = (n[0] / ln * s, n[1] / ln * s)
            w = 34 - k * 2
            c1 = ad(mid, n, w)
            c2 = ad(mid, n, -w * 0.5)
            d = f"M{P(base)} Q{P(c1)} {P(tip)} Q{P(c2)} {P(base)} Z"
            g = z.lin(base, tip, [(0, "#c8ccd8"), (0.4, "#ffffff"), (1, "#e6e8f0")])
            z(f'<path d="{d}" fill="{g}" stroke="#8a90a2" stroke-width="1.6" stroke-opacity="0.7"/>'
              f'<path d="M{P(base)} L{P(tip)}" stroke="#9aa0b2" stroke-width="2.4" opacity="0.7"/>')
            for j in range(1, 6):
                q = (base[0] + (tip[0] - base[0]) * j / 6, base[1] + (tip[1] - base[1]) * j / 6)
                z(f'<path d="M{P(q)} l{F(n[0] * 18 + (tip[0] - base[0]) * 0.05)} {F(n[1] * 18 + (tip[1] - base[1]) * 0.05)}" stroke="#b0b6c6" stroke-width="1.2" opacity="0.6"/>')


def casco_cuernos(n="casco_cuernos", alas=False, cuernos=True):
    """Casco «de vikingo de disfraz» (lienzo 900×620): cúpula de acero pulido con cresta y banda de latón remachada,
    y dos cuernos de marfil (o alas). Los cuernos encajan con `cuerno`/`cuerno_d` centrados en (190,190) y (710,190)."""
    w, h = 900, 620
    z = _lz(n, w, h)
    z(f'<ellipse cx="450" cy="560" rx="300" ry="26" fill="{z.rad((450, 560), 300, [(0, "#000", 0.35), (1, "#000", 0)])}"/>')
    if alas:
        _alas(z)
    if cuernos and not alas:
        _cuerno(z, 40, 10, False)
        _cuerno(z, 560, 10, True)
    _domo_acero(z)
    z.guardar()
    return _a(n)


def cuerno(n="cuerno", espejo=False):
    """Cuerno suelto (lienzo 300×360): base con collar de latón abajo a la derecha (izquierda si es el espejo), punta arriba."""
    z = _lz(n, 300, 360)
    _cuerno(z, 0, 0, espejo)
    z.guardar()
    return _a(n)


# =========================================================================== CASCO DE GJERMUNDBU (800×720)
def casco_gjermundbu(n="casco_gjermundbu"):
    """Casco vikingo real (inspirado en el de Gjermundbu): cúpula redonda de hierro forjado con banda de la frente, bandas en cruz
    remachadas, un pincho corto arriba y la «gafa» que protege ojos y nariz. Óxido y picaduras. Lienzo 800×720."""
    w, h = 800, 720
    z = _lz(n, w, h)
    dom = "M150 470 C150 200 270 100 400 100 C530 100 650 200 650 470 Z"
    g = z.rad((320, 220), 470, [(0, "#b4ada2"), (0.22, "#7d7770"), (0.55, "#4a4542"), (0.85, "#2a2624"), (1, "#181514")], foco=(300, 200))
    z(f'<path d="{dom}" fill="{g}"/>')
    cl = z.clip(dom)
    oxido = _filtro_manchas(z, "#8a4a22", 7, 0.022, 1.05, 2.8, 3)
    oxido2 = _filtro_manchas(z, "#c06a2a", 19, 0.05, 1.45, 3.2, 2)
    picado = _filtro_manchas(z, "#0e0b0a", 31, 0.18, 1.3, 3.0, 2)
    z(f'<g clip-path="{cl}">'
      f'<rect width="{w}" height="{h}" filter="{oxido}" opacity="0.5"/>'
      f'<rect width="{w}" height="{h}" filter="{oxido2}" opacity="0.28"/>'
      f'<rect width="{w}" height="{h}" filter="{picado}" opacity="0.5"/>'
      f'<path d="{dom}" fill="none" stroke="{z.lin((380, 0), (660, 0), [(0, z.rim, 0), (0.75, z.rim, 0), (1, z.rim, 0.75)])}" stroke-width="14"/>'
      '</g>')
    banda_m = dict(b="#6a645e", l="#b8b0a4", s="#26221f")
    # bandas en cruz: lateral (curva) y central (vertical)
    lat = "M154 300 C260 266 540 266 646 300 L650 342 C540 308 260 308 150 342 Z"
    forma(z, lat, banda_m, (300, 270), (300, 340))
    cen = "M380 102 L420 102 L428 420 L372 420 Z"
    forma(z, cen, banda_m, (372, 0), (428, 0))
    z(f'<path d="M382 106 L376 416" stroke="#e8e0d0" stroke-width="3" opacity="0.5"/>'
      f'<path d="M160 302 C262 270 538 270 640 302" fill="none" stroke="#e8e0d0" stroke-width="3" opacity="0.45"/>')
    for y in (150, 210, 380):
        z(_remache(z, 400, y, 9, banda_m))
    for x in (190, 260, 330, 470, 540, 610):
        yy = 318 - 34 * math.sin(math.pi * (x - 150) / 500)
        z(_remache(z, x, yy + 6, 8, banda_m))
    # pincho corto arriba
    z(f'<path d="M378 110 L400 58 L422 110 Z" fill="{z.lin((378, 0), (422, 0), [(0, "#b8b0a4"), (0.5, "#6a645e"), (1, "#26221f")])}"/>'
      f'<ellipse cx="400" cy="108" rx="34" ry="12" fill="{z.lin((366, 0), (434, 0), [(0, "#b8b0a4"), (0.5, "#5a544e"), (1, "#1e1a18")])}"/>')
    # banda de la frente
    fr = "M140 420 C260 400 540 400 660 420 L664 478 C540 460 260 460 136 478 Z"
    forma(z, fr, banda_m, (300, 404), (300, 478))
    z('<path d="M142 424 C262 404 538 404 658 424" fill="none" stroke="#e8e0d0" stroke-width="3.5" opacity="0.5"/>')
    for k in range(10):
        x = 170 + k * 51
        yy = 450 - 18 * math.sin(math.pi * (x - 140) / 520)
        z(_remache(z, x, yy, 8, banda_m))
    # la «gafa»: ojos y nariz
    gafa = ("M188 466 L612 466 L606 520 C594 604 498 618 460 566 L434 532 L430 664 L370 664 L366 532 L340 566 "
            "C302 618 206 604 194 520 Z")
    gm = dict(b="#4c4744", l="#98908a", s="#1a1716")
    forma(z, gafa, gm, (200, 470), (600, 640))
    cg = z.clip(gafa)
    z(f'<g clip-path="{cg}"><rect width="{w}" height="{h}" filter="{oxido}" opacity="0.45"/><rect width="{w}" height="{h}" filter="{picado}" opacity="0.4"/></g>')
    for cx in (276, 524):
        gh = z.rad((cx, 520), 70, [(0, "#000000"), (0.7, "#0a0807"), (1, "#2a2420")])
        z(f'<ellipse cx="{cx}" cy="528" rx="66" ry="42" fill="{gh}"/>'
          f'<path d="M{cx - 64} 522 C{cx - 50} 490 {cx + 50} 490 {cx + 64} 522" fill="none" stroke="#c8bfb2" stroke-width="3" opacity="0.55"/>'
          f'<path d="M{cx - 60} 540 C{cx - 40} 572 {cx + 40} 572 {cx + 60} 540" fill="none" stroke="#000" stroke-width="5" opacity="0.5"/>')
    z('<path d="M374 536 L372 656" stroke="#d0c8ba" stroke-width="3" opacity="0.45"/>'
      '<path d="M196 470 L604 470" stroke="#d0c8ba" stroke-width="3" opacity="0.4"/>')
    for x in (230, 400, 570):
        z(_remache(z, x, 482, 7, gm))
    # brillo de metal viejo
    z('<ellipse cx="290" cy="215" rx="70" ry="24" transform="rotate(-36 290 215)" fill="#f4ece0" opacity="0.35" filter="url(#blur8)"/>'
      '<path d="M220 300 C240 230 280 175 330 145" fill="none" stroke="#f4ece0" stroke-width="5" opacity="0.35" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


# =========================================================================== CASCO DE VEKSØ (900×700)
def casco_vekso(n="casco_vekso"):
    """Casco de bronce de la Edad del Bronce, inspirado en los de Veksø: cúpula con cresta, dos cuernos largos y curvos,
    ojos en relieve y un pico de ave. Bronce pulido con pátina verde. Lienzo 900×700."""
    w, h = 900, 700
    z = _lz(n, w, h)
    patina = _filtro_manchas(z, "#3f9a7a", 11, 0.028, 1.15, 2.8, 3)
    patina2 = _filtro_manchas(z, "#7ac8a8", 23, 0.07, 1.5, 3.2, 2)
    oscuro_f = _filtro_manchas(z, "#2a1a08", 41, 0.16, 1.35, 3.0, 2)

    def cuerno_b(esp):
        X = (lambda p: (900 - p[0], p[1])) if esp else (lambda p: p)
        ext = [X(p) for p in [(262, 372), (130, 392), (58, 300), (84, 176)]]
        ext2 = [X(p) for p in [(84, 176), (100, 100), (138, 62), (176, 40)]]
        inn = [X(p) for p in [(176, 40), (148, 80), (130, 150), (150, 220)]]
        inn2 = [X(p) for p in [(150, 220), (172, 290), (220, 312), (292, 300)]]
        d = (f"M{P(ext[0])} C{P(ext[1])} {P(ext[2])} {P(ext[3])} C{P(ext2[1])} {P(ext2[2])} {P(ext2[3])} "
             f"C{P(inn[1])} {P(inn[2])} {P(inn[3])} C{P(inn2[1])} {P(inn2[2])} {P(inn2[3])} Z")
        g = z.lin(X((90, 120)), X((240, 360)), [(0, "#f8dc98"), (0.35, "#cf9a48"), (0.75, "#8a5a20"), (1, "#4e3010")])
        z(f'<path d="{d}" fill="{g}"/>')
        cl = z.clip(d)
        lado_luz = f"M{P(ext[0])} C{P(ext[1])} {P(ext[2])} {P(ext[3])} C{P(ext2[1])} {P(ext2[2])} {P(ext2[3])}"
        lado_som = f"M{P(inn[0])} C{P(inn[1])} {P(inn[2])} {P(inn[3])} C{P(inn2[1])} {P(inn2[2])} {P(inn2[3])}"
        if esp:
            lado_luz, lado_som = lado_som, lado_luz
        z(f'<g clip-path="{cl}"><rect width="{w}" height="{h}" filter="{patina}" opacity="0.5"/><rect width="{w}" height="{h}" filter="{patina2}" opacity="0.25"/>'
          f'<path d="{lado_som}" fill="none" stroke="#3a2008" stroke-width="40" opacity="0.5"/>'
          f'<path d="{lado_som}" fill="none" stroke="{z.rim}" stroke-width="6" opacity="0.6"/>'
          f'<path d="{lado_luz}" fill="none" stroke="#fff2c8" stroke-width="14" opacity="0.55"/></g>')
        # pequeños nudos decorativos a lo largo del cuerno
        for t in (0.35, 0.6, 0.85):
            p = _bz(ext, t)
            q = _bz(list(reversed(inn2)), t)
            m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            z(_remache(z, m[0], m[1], 7, BRONCE))
        tip = ext2[3]
        z(f'<circle cx="{F(tip[0])}" cy="{F(tip[1])}" r="15" fill="{z.rad((tip[0] - 5, tip[1] - 5), 18, [(0, "#fff0c0"), (0.5, "#c08a3a"), (1, "#5a3a10")])}"/>')
    cuerno_b(False)
    cuerno_b(True)
    dom = "M230 540 C230 300 330 220 450 220 C570 220 670 300 670 540 Z"
    g = z.rad((370, 300), 400, [(0, "#fff0c0"), (0.2, "#e2b060"), (0.55, "#a8702c"), (0.85, "#5e3a12"), (1, "#3a220a")], foco=(350, 290))
    z(f'<path d="{dom}" fill="{g}"/>')
    cl = z.clip(dom)
    z(f'<g clip-path="{cl}"><rect width="{w}" height="{h}" filter="{patina}" opacity="0.45"/><rect width="{w}" height="{h}" filter="{patina2}" opacity="0.22"/>'
      f'<rect width="{w}" height="{h}" filter="{oscuro_f}" opacity="0.35"/>'
      f'<path d="{dom}" fill="none" stroke="{z.lin((440, 0), (680, 0), [(0, z.rim, 0), (0.7, z.rim, 0), (1, z.rim, 0.8)])}" stroke-width="14"/></g>')
    # cresta
    z(f'<path d="M436 222 L464 222 L470 520 L430 520 Z" fill="{z.lin((430, 0), (470, 0), [(0, "#fff0c0"), (0.45, "#b8802e"), (1, "#4e3010")])}"/>'
      f'<path d="M420 230 C420 196 480 196 480 230 Z" fill="{z.lin((420, 0), (480, 0), [(0, "#f6d088"), (1, "#5a3a12")])}"/>')
    # ojos en relieve
    for cx in (360, 540):
        z(f'<circle cx="{cx + 4}" cy="{404}" r="46" fill="#2a1806" opacity="0.4"/>'
          f'<circle cx="{cx}" cy="400" r="44" fill="{z.rad((cx - 14, 386), 54, [(0, "#fff2c8"), (0.4, "#d8a450"), (1, "#5a3a10")])}"/>'
          f'<circle cx="{cx}" cy="400" r="30" fill="none" stroke="#5a3a10" stroke-width="4" opacity="0.7"/>'
          f'<circle cx="{cx}" cy="400" r="15" fill="{z.rad((cx - 4, 396), 18, [(0, "#8a5a20"), (1, "#2a1806")])}"/>'
          f'<circle cx="{cx - 15}" cy="384" r="7" fill="#ffffff" opacity="0.75"/>')
    # pico de ave
    pico = "M450 372 C484 392 496 448 468 508 C462 480 456 470 450 470 C444 470 438 480 432 508 C404 448 416 392 450 372 Z"
    forma(z, pico, BRONCE, (420, 380), (480, 500))
    z('<path d="M444 382 C430 410 428 450 436 492" fill="none" stroke="#fff2c8" stroke-width="4" opacity="0.6" stroke-linecap="round"/>')
    # borde inferior con puntos repujados
    banda = "M214 512 C320 496 580 496 686 512 L686 560 C580 546 320 546 214 560 Z"
    forma(z, banda, BRONCE, (300, 498), (300, 560))
    z('<path d="M216 516 C320 500 580 500 684 516" fill="none" stroke="#fff2c8" stroke-width="3.5" opacity="0.6"/>')
    for k in range(12):
        x = 240 + k * 38
        yy = 532 - 12 * math.sin(math.pi * (x - 214) / 472)
        z(_remache(z, x, yy, 6, BRONCE))
    z('<ellipse cx="330" cy="300" rx="60" ry="22" transform="rotate(-34 330 300)" fill="#fffbe8" opacity="0.6" filter="url(#blur8)"/>'
      '<ellipse cx="322" cy="296" rx="26" ry="8" transform="rotate(-34 322 296)" fill="#ffffff" opacity="0.85"/>')
    z.guardar()
    return _a(n)


# =========================================================================== PERSONAS (560×1000, pies en y≈975)
VIK1 = _pj(nombre="vik1", pelo="#b0582a", barba="#b8622c", peinado="melena", iris="#3d6a8a", edad=34,
           top=mat("#4a6a3e", "#7e9a62", "#22341c"), pant=mat("#5e4a36", "#8a7458", "#2e2318"), prenda="jersey",
           bota=mat("#5a3a22", "#8a6040", "#2a180c"), piel=dict(b="#e6b28e", s="#b27a58", l="#f6d0b0"))
VIK2 = _pj(nombre="vik2", pelo="#d8b46a", barba="#d0a85e", peinado="melena", iris="#4a6a7a", edad=40,
           top=mat("#2e5a8a", "#5e8ab8", "#16304e"), pant=mat("#4e4a44", "#7a746c", "#26231f"), prenda="jersey",
           bota=mat("#4a3020", "#7a5236", "#22140a"), piel=dict(b="#ecbc98", s="#b8805e", l="#fad8bc"))
CANTANTE = _pj(nombre="cant", fem=True, pelo="#e2bc68", peinado="melena", iris="#4a6a8a", labio="#b8505a", edad=36,
               top=mat("#c8ccd6", "#f2f4f8", "#6a7080"), pant=mat("#8a1e22", "#c44a44", "#4a0c10"), prenda="jersey",
               bota=mat("#6a3a1e", "#9a6438", "#341a0a"), piel=PIEL4)
ARQ = _pj(nombre="arq", pelo="#4a3020", peinado="corto", iris="#4b3221", edad=42, barba=None,
          top=mat("#d6cdb4", "#f2ecdc", "#8a8068"), pant=mat("#6a5a3e", "#94805c", "#3a301e"), prenda="camisa",
          bota=mat("#4a3020", "#7a5236", "#22140a"), piel=PIEL2)
U = 104


def _barba_larga(c):
    """Barba vikinga hasta el pecho, con dos trenzas (coordenadas locales de la cabeza: 100 de alto, centro 0,0)."""
    cl, cs = mix(c, "#ffe0b0", 0.3), mix(c, "#000", 0.4)
    d = ("M-33 14 C-34 34 -28 52 -18 64 C-12 74 -6 84 0 88 C6 84 12 74 18 64 C28 52 34 34 33 14 "
         "C28 30 20 38 10 38 C6 40 -6 40 -10 38 C-20 38 -28 30 -33 14 Z")
    out = [f'<path d="{d}" fill="{c}"/>',
           f'<path d="M-20 44 C-18 58 -12 72 -4 84 M20 44 C18 58 12 72 4 84 M-8 42 C-8 60 -4 74 0 86 M8 42 C8 60 4 74 0 86" fill="none" stroke="{cs}" stroke-width="1.6" opacity="0.6"/>',
           f'<path d="M-26 30 C-24 44 -18 54 -12 62 M24 30 C22 44 16 54 10 62" fill="none" stroke="{cl}" stroke-width="1.4" opacity="0.6"/>']
    for sx in (-1, 1):   # trenzas
        x0 = sx * 9
        for k in range(4):
            y = 82 + k * 7
            out.append(f'<ellipse cx="{F(x0 * (1 - k * 0.04))}" cy="{F(y)}" rx="4.2" ry="4.6" fill="{c}" stroke="{cs}" stroke-width="0.8"/>'
                       f'<ellipse cx="{F(x0 * (1 - k * 0.04) - 1.2)}" cy="{F(y - 1.4)}" rx="1.6" ry="1.2" fill="{cl}" opacity="0.7"/>')
        out.append(f'<rect x="{F(x0 - 4)}" y="108" width="8" height="4" rx="1.5" fill="#c8a050"/>')
    return "".join(out)


def _casco_cabeza(z, tipo):
    """Casco sobre la cabeza (coordenadas locales): redondo (gafa) | cuernos | alas."""
    out = []
    dom = "M-45 -8 C-47 -46 -25 -69 0 -69 C25 -69 47 -46 45 -8 Z"
    if tipo == "cuernos":
        for s in (-1, 1):
            X = lambda p, s=s: (p[0] * s, p[1])
            d = (f"M{P(X((-43, -14)))} C{P(X((-70, -20)))} {P(X((-90, -56)))} {P(X((-82, -104)))} "
                 f"C{P(X((-76, -78)))} {P(X((-62, -52)))} {P(X((-40, -44)))} Z")
            g = z.lin(X((-46, -30)), X((-82, -104)), [(0, "#bfa070"), (0.3, "#f4e6c6"), (0.75, "#dcbc84"), (1, "#5a3a1a")])
            out.append(f'<path d="{d}" fill="{g}" stroke="#7a5a30" stroke-width="0.8" stroke-opacity="0.6"/>')
            for k in range(5):
                t = 0.18 + k * 0.15
                a = _bz([X((-43, -14)), X((-70, -20)), X((-90, -56)), X((-82, -104))], t)
                b = _bz([X((-82, -104)), X((-76, -78)), X((-62, -52)), X((-40, -44))], 1 - t)
                out.append(f'<path d="M{P(a)} L{P(b)}" stroke="#9a7a4a" stroke-width="1.4" opacity="0.55"/>')
            hl = [X(p) for p in ((-60, -22), (-80, -50), (-80, -86))] if s < 0 else [X(p) for p in ((-48, -42), (-64, -56), (-76, -86))]
            out.append(f'<path d="M{P(hl[0])} Q{P(hl[1])} {P(hl[2])}" fill="none" stroke="#fffaf0" stroke-width="2.5" opacity="0.6" stroke-linecap="round"/>')
            out.append(f'<path d="M{P(X((-42, -14)))} L{P(X((-40, -44)))}" stroke="{LATON["b"]}" stroke-width="7" stroke-linecap="round"/>')
    if tipo == "alas":
        for s in (-1, 1):
            for k in range(5):
                ang = math.radians(15 + k * 15)
                L = 62 - k * 4
                base = (s * 40, -36 + k * 2)
                tip = (base[0] + s * L * math.cos(ang), base[1] - L * math.sin(ang))
                mid = ((base[0] + tip[0]) / 2, (base[1] + tip[1]) / 2)
                nrm = (-(tip[1] - base[1]), tip[0] - base[0])
                ln = math.hypot(*nrm) or 1
                nrm = (nrm[0] / ln * s, nrm[1] / ln * s)
                d = f"M{P(base)} Q{P(ad(mid, nrm, 9))} {P(tip)} Q{P(ad(mid, nrm, -4))} {P(base)} Z"
                g = z.lin(base, tip, [(0, "#c4c8d4"), (0.45, "#ffffff"), (1, "#e6e8f0")])
                out.append(f'<path d="{d}" fill="{g}" stroke="#8a90a2" stroke-width="0.7" stroke-opacity="0.8"/>'
                           f'<path d="M{P(base)} L{P(tip)}" stroke="#9aa0b2" stroke-width="0.8" opacity="0.7"/>')
    if tipo == "redondo":
        g = z.rad((-16, -50), 70, [(0, "#b4ada2"), (0.3, "#7a746e"), (0.7, "#44403c"), (1, "#1c1918")])
    else:
        g = z.rad((-16, -50), 70, [(0, "#f6f9fc"), (0.25, "#bcc5d0"), (0.65, "#727d8c"), (1, "#2e3440")])
    out.append(f'<path d="{dom}" fill="{g}"/>')
    cl = z.clip(dom)
    out.append(f'<g clip-path="{cl}"><path d="{dom}" fill="none" stroke="{z.lin((10, 0), (46, 0), [(0, z.rim, 0), (1, z.rim, 0.8)])}" stroke-width="4"/>'
               f'<path d="M-4 -70 L4 -70 L5 -10 L-5 -10 Z" fill="{z.lin((-5, 0), (5, 0), [(0, "#e8e4dc"), (0.5, "#8a8680"), (1, "#3a3634")])}"/>')
    if tipo == "redondo":
        out.append('<path d="M-46 -40 C-20 -50 20 -50 46 -40 L46 -34 C20 -44 -20 -44 -46 -34 Z" fill="#8a847c"/>')
    out.append('</g>')
    out.append('<ellipse cx="-18" cy="-52" rx="11" ry="4.5" transform="rotate(-35 -18 -52)" fill="#ffffff" opacity="0.6"/>')
    banda_c = ("#8a847c", "#cfc8bc", "#3a3634") if tipo == "redondo" else (LATON["b"], LATON["l"], LATON["s"])
    gb = z.lin((0, -20), (0, -6), [(0, banda_c[1]), (0.5, banda_c[0]), (1, banda_c[2])])
    out.append(f'<path d="M-47 -15 C-22 -21 22 -21 47 -15 L47 -5 C22 -11 -22 -11 -47 -5 Z" fill="{gb}"/>')
    for k in range(7):
        x = -39 + k * 13
        out.append(f'<circle cx="{x}" cy="{F(-10 - 3 * math.sin(math.pi * (x + 47) / 94))}" r="1.8" fill="{banda_c[1]}"/>')
    if tipo == "redondo":
        gm = "#3e3a36"
        for sx in (-1, 1):
            out.append(f'<ellipse cx="{sx * 14.5}" cy="4" rx="13.5" ry="10.5" fill="none" stroke="#1a1716" stroke-width="5.4"/>'
                       f'<ellipse cx="{sx * 14.5}" cy="4" rx="13.5" ry="10.5" fill="none" stroke="{gm}" stroke-width="4"/>'
                       f'<path d="M{sx * 14.5 - 12} 0 C{sx * 14.5 - 8} -6 {sx * 14.5 + 8} -6 {sx * 14.5 + 12} 0" fill="none" stroke="#a8a096" stroke-width="1.2" opacity="0.7"/>')
        out.append(f'<path d="M-3.4 -6 L3.4 -6 L3 22 L-3 22 Z" fill="{gm}" stroke="#1a1716" stroke-width="0.8"/>'
                   '<path d="M-1.6 -4 L-1.6 20" stroke="#a8a096" stroke-width="0.9" opacity="0.6"/>')
    return "".join(out)


def _escudo(z, c, r, col1, col2, sem=1):
    """Escudo redondo de tablas pintadas, con umbo de hierro y borde de cuero."""
    x, y = c
    rr = random.Random(sem)
    cid = z.clip(f"M{F(x - r)} {F(y)} A{F(r)} {F(r)} 0 1 0 {F(x + r)} {F(y)} A{F(r)} {F(r)} 0 1 0 {F(x - r)} {F(y)} Z")
    z(f'<circle cx="{F(x + 8)}" cy="{F(y + 10)}" r="{F(r)}" fill="#000" opacity="0.3"/>')
    z(f'<g clip-path="{cid}">'
      f'<rect x="{F(x - r)}" y="{F(y - r)}" width="{F(2 * r)}" height="{F(2 * r)}" fill="{col1}"/>'
      f'<path d="M{F(x)} {F(y)} L{F(x)} {F(y - r - 5)} A{F(r + 5)} {F(r + 5)} 0 0 1 {F(x + r + 5)} {F(y)} Z" fill="{col2}"/>'
      f'<path d="M{F(x)} {F(y)} L{F(x)} {F(y + r + 5)} A{F(r + 5)} {F(r + 5)} 0 0 1 {F(x - r - 5)} {F(y)} Z" fill="{col2}"/>')
    for k in range(-4, 5):   # tablas
        xx = x + k * r / 4.5
        z(f'<path d="M{F(xx)} {F(y - r)} L{F(xx)} {F(y + r)}" stroke="#2a1a0c" stroke-width="2" opacity="0.35"/>'
          f'<path d="M{F(xx + 2)} {F(y - r)} L{F(xx + 2)} {F(y + r)}" stroke="#ffffff" stroke-width="1" opacity="0.15"/>')
        for _ in range(3):
            yy = y + rr.uniform(-r, r)
            z(f'<path d="M{F(xx + 4)} {F(yy)} q{F(r * 0.08)} {F(rr.uniform(10, 30))} {F(r * 0.16)} {F(rr.uniform(20, 50))}" fill="none" stroke="#2a1a0c" stroke-width="1" opacity="0.2"/>')
    for _ in range(10):   # desgaste
        a, d0 = rr.uniform(0, 6.28), rr.uniform(0.3, 0.95) * r
        z(f'<ellipse cx="{F(x + math.cos(a) * d0)}" cy="{F(y + math.sin(a) * d0)}" rx="{F(rr.uniform(4, 12))}" ry="{F(rr.uniform(2, 5))}" fill="#c8a070" opacity="0.35"/>')
    z(f'<rect x="{F(x - r)}" y="{F(y - r)}" width="{F(2 * r)}" height="{F(2 * r)}" fill="{z.rad((x - r * 0.4, y - r * 0.5), r * 1.6, [(0, "#fff4dc", 0.35), (0.5, "#000", 0), (1, "#000", 0.45)])}"/>'
      '</g>')
    z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r - 5)}" fill="none" stroke="#4a2e18" stroke-width="11"/>'
      f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r - 5)}" fill="none" stroke="{z.lin((x - r, y - r), (x + r, y + r), [(0, "#a8784a"), (1, "#2a180c")])}" stroke-width="7"/>')
    for k in range(16):
        a = k * math.pi / 8
        z(f'<circle cx="{F(x + math.cos(a) * (r - 5))}" cy="{F(y + math.sin(a) * (r - 5))}" r="2.2" fill="#d8c8a0" opacity="0.8"/>')
    ru = r * 0.27
    z(f'<circle cx="{F(x + 4)}" cy="{F(y + 6)}" r="{F(ru)}" fill="#000" opacity="0.4"/>'
      f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(ru)}" fill="{z.rad((x - ru * 0.4, y - ru * 0.45), ru * 1.3, [(0, "#f0ece6"), (0.35, "#9a948c"), (0.8, "#3e3a36"), (1, "#1e1b19")])}"/>'
      f'<ellipse cx="{F(x - ru * 0.35)}" cy="{F(y - ru * 0.4)}" rx="{F(ru * 0.3)}" ry="{F(ru * 0.15)}" transform="rotate(-35 {F(x - ru * 0.35)} {F(y - ru * 0.4)})" fill="#ffffff" opacity="0.8"/>')
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4
        z(_remache(z, x + math.cos(a) * ru * 1.2, y + math.sin(a) * ru * 1.2, 3.5, HIERRO))


def _hacha(z, W, u):
    """Hacha de mano colgando de la mano (mango hacia abajo, hoja abajo y hacia fuera)."""
    top = (W[0] - 0.02 * u, W[1] - 0.35 * u)
    bot = (W[0] + 0.12 * u, W[1] + 1.55 * u)
    tubo(z, top, bot, 0.06 * u, 0.055 * u, mat("#8a5e34", "#c08a56", "#40260e"))
    bx, by = bot[0] - 0.02 * u, bot[1] - 0.05 * u
    hoja = (f"M{F(bx)} {F(by - 0.28 * u)} C{F(bx - 0.25 * u)} {F(by - 0.3 * u)} {F(bx - 0.5 * u)} {F(by - 0.5 * u)} {F(bx - 0.6 * u)} {F(by - 0.62 * u)} "
            f"C{F(bx - 0.66 * u)} {F(by - 0.3 * u)} {F(bx - 0.62 * u)} {F(by + 0.08 * u)} {F(bx - 0.56 * u)} {F(by + 0.26 * u)} "
            f"C{F(bx - 0.4 * u)} {F(by + 0.06 * u)} {F(bx - 0.2 * u)} {F(by + 0.04 * u)} {F(bx)} {F(by + 0.04 * u)} Z")
    forma(z, hoja, dict(b="#7c8290", l="#e4e8ee", s="#2e323a"), (bx - 0.6 * u, by - 0.6 * u), (bx, by + 0.2 * u))
    z(f'<path d="M{F(bx - 0.6 * u)} {F(by - 0.6 * u)} C{F(bx - 0.65 * u)} {F(by - 0.3 * u)} {F(bx - 0.62 * u)} {F(by + 0.06 * u)} {F(bx - 0.56 * u)} {F(by + 0.24 * u)}" '
      f'fill="none" stroke="#ffffff" stroke-width="{F(0.025 * u)}" opacity="0.75"/>')


def _ropa_vikinga(capa_col, sem=1, broche=True):
    """Capas de ropa vikinga para `figura`: capa (manto) detrás, faldón de la túnica, cinturón, vendas de las piernas y broche."""
    cm = mat(capa_col)

    def manto(z, J):
        T, u = J["T"], J["u"]
        d = (f"M{P(T(2.35, -0.95))} C{P(T(1.6, -1.25))} {P(T(0.0, -1.3))} {P(T(-1.75, -1.32))} "
             f"Q{P(T(-1.9, -0.6))} {P(T(-1.8, 0.0))} Q{P(T(-1.92, 0.6))} {P(T(-1.75, 1.32))} "
             f"C{P(T(0.0, 1.3))} {P(T(1.6, 1.25))} {P(T(2.35, 0.95))} Z")
        forma(z, d, oscuro(cm, 0.15), T(1, -1.3), T(1, 1.3))
        for s in (-1, 1):
            pliegue(z, f"M{P(T(1.2, s * 1.12))} Q{P(T(0, s * 1.2))} {P(T(-1.7, s * 1.22))}", oscuro(cm, 0.15), 0.03 * u, 0.6)

    def falda(z, J):
        T, u = J["T"], J["u"]
        tm = J["top"]
        d = (f"M{P(T(0.42, -0.78))} L{P(T(0.42, 0.78))} C{P(T(0.0, 0.86))} {P(T(-0.6, 0.94))} {P(T(-0.98, 1.0))} "
             f"Q{P(T(-1.06, 0.5))} {P(T(-0.98, 0.0))} Q{P(T(-1.06, -0.5))} {P(T(-0.98, -1.0))} C{P(T(-0.6, -0.94))} {P(T(0.0, -0.86))} {P(T(0.42, -0.78))} Z")
        forma(z, d, tm, T(0, -0.9), T(0, 0.9))
        for s in (-0.5, 0.0, 0.45):
            pliegue(z, f"M{P(T(0.2, s))} Q{P(T(-0.4, s * 1.1 + 0.05))} {P(T(-0.95, s * 1.2))}", tm, 0.025 * u, 0.5)
        # ribete bordado en el bajo
        z(f'<path d="M{P(T(-0.9, -0.98))} Q{P(T(-0.98, -0.5))} {P(T(-0.9, 0.0))} Q{P(T(-0.98, 0.5))} {P(T(-0.9, 0.98))}" fill="none" stroke="#c89a3a" stroke-width="{F(0.07 * u)}"/>'
          f'<path d="M{P(T(-0.9, -0.98))} Q{P(T(-0.98, -0.5))} {P(T(-0.9, 0.0))} Q{P(T(-0.98, 0.5))} {P(T(-0.9, 0.98))}" fill="none" stroke="#7a1e1a" stroke-width="{F(0.025 * u)}" stroke-dasharray="{F(0.05 * u)} {F(0.04 * u)}"/>')

    def cinturon(z, J):
        T, u = J["T"], J["u"]
        d = f"M{P(T(0.62, -0.8))} L{P(T(0.62, 0.8))} L{P(T(0.42, 0.8))} L{P(T(0.42, -0.8))} Z"
        forma(z, d, mat("#4a2e18", "#7a5232", "#20120a"), T(0.62, -0.8), T(0.42, 0.8))
        b = T(0.52, 0.0)
        z(f'<rect x="{F(b[0] - 0.13 * u)}" y="{F(b[1] - 0.12 * u)}" width="{F(0.26 * u)}" height="{F(0.24 * u)}" rx="{F(0.03 * u)}" fill="none" '
          f'stroke="{z.lin((b[0] - 0.13 * u, 0), (b[0] + 0.13 * u, 0), [(0, LATON["l"]), (1, LATON["s"])])}" stroke-width="{F(0.05 * u)}"/>')

    def vendas(z, J):
        u = J["u"]
        for lado in ("L", "R"):
            K, A = J["rodilla_" + lado], J["pie_" + lado]
            for k in range(6):
                t0, t1 = 0.12 + k * 0.13, 0.19 + k * 0.13
                p0 = (K[0] + (A[0] - K[0]) * t0 - 0.2 * u, K[1] + (A[1] - K[1]) * t0)
                p1 = (K[0] + (A[0] - K[0]) * t1 + 0.2 * u, K[1] + (A[1] - K[1]) * t1)
                z(f'<path d="M{P(p0)} L{P(p1)}" stroke="#c8b48a" stroke-width="{F(0.07 * u)}" stroke-linecap="round" opacity="0.9"/>'
                  f'<path d="M{P(p0)} L{P(p1)}" stroke="#6a5a3a" stroke-width="{F(0.015 * u)}" transform="translate(0 {F(0.03 * u)})" opacity="0.6"/>')

    def broche_f(z, J):
        T, u = J["T"], J["u"]
        b = T(2.22, -0.58)
        z(f'<circle cx="{F(b[0])}" cy="{F(b[1])}" r="{F(0.14 * u)}" fill="{z.rad((b[0] - 4, b[1] - 4), 0.16 * u, [(0, "#fff2c0"), (0.5, LATON["b"]), (1, LATON["s"])])}"/>'
          f'<circle cx="{F(b[0])}" cy="{F(b[1])}" r="{F(0.06 * u)}" fill="#8a2a1e"/>')
    capas = [(-50, manto), (9, falda), (12, cinturon), (-9, vendas)]
    if broche:
        capas.append((15, broche_f))
    return capas


def _figura_top(z, J, pj):
    J["top"] = pj["top"]


def vikingo(n="vikingo", casco="redondo"):
    """Guerrero vikingo de frente (lienzo 560×1000, pies en y≈975): túnica, manto, vendas en las piernas, hacha en la mano
    izquierda (la de la derecha de la imagen sujeta el escudo redondo). casco: redondo (el real, con gafa) | cuernos (el mito)."""
    w, h = 560, 1000
    z = _lz(n, w, h)
    pj = VIK1 if casco == "redondo" else VIK2
    suelo = 975
    Pv = (w / 2, suelo - pie_suelo(U))
    sombra_suelo(z, w / 2, suelo - 4, 1.7 * U, op=0.45)
    extra = _barba_larga(pj["barba"]) + _casco_cabeza(z, casco)
    capas = _ropa_vikinga("#7a3a22" if casco == "redondo" else "#5a4a3a", 1)
    capas = [(-99, lambda z, J: _figura_top(z, J, pj))] + capas
    escudo = dict(redondo=("#b8322a", "#ead8b0", 3), cuernos=("#2a5a9a", "#e0b040", 5))[casco]
    capas.append((40, lambda z, J: _escudo(z, (J["mun_R"][0] + 0.08 * U, J["mun_R"][1] - 0.05 * U), 1.2 * U, escudo[0], escudo[1], escudo[2])))
    capas.append((29, lambda z, J: _hacha(z, J["mun_L"], U)))
    figura(z, Pv, U, pj, "frente", cab=dict(ex="neutra" if casco == "redondo" else "habla", ang=0, extra_del=extra),
           brazos=[dict(lado="L", a1=-10, a2=-4, mano=dict(t="lado", c=0.85, pal=1)),
                   dict(lado="R", a1=22, a2=-30, mano=dict(t="lado", c=0.8, pal=-1))],
           piernas=[dict(lado="L", a1=-5, a2=-1, pie=dict(vista="frente")), dict(lado="R", a1=5, a2=1, pie=dict(vista="frente"))],
           capas=capas)
    z.guardar()
    return _a(n)


def cantante_alas(n="cantante_alas"):
    """Cantante de ópera de 1876, genérica: casco de alas, coraza plateada, falda larga roja, manto blanco y lanza de atrezo;
    canta con la boca abierta y el brazo levantado. De frente, lienzo 560×1000, pies en y≈975."""
    w, h = 560, 1000
    z = _lz(n, w, h, TEATRO)
    pj = CANTANTE
    suelo = 975
    Pv = (w / 2, suelo - pie_suelo(U))
    sombra_suelo(z, w / 2, suelo - 4, 1.8 * U, op=0.45)
    canta = dict(ojo=0.72, mira=(0, -0.4), ceja=(-4, 0), boca="o", mejilla=0.6)

    def manto(z, J):
        T, u = J["T"], J["u"]
        d = (f"M{P(T(2.35, -0.9))} C{P(T(1.4, -1.3))} {P(T(-0.5, -1.45))} {P(T(-3.4, -1.55))} Q{P(T(-3.5, 0))} {P(T(-3.4, 1.55))} "
             f"C{P(T(-0.5, 1.45))} {P(T(1.4, 1.3))} {P(T(2.35, 0.9))} Z")
        forma(z, d, mat("#e8e4dc", "#ffffff", "#8a8478"), T(1, -1.4), T(1, 1.4))
        for s in (-1.1, 1.1):
            pliegue(z, f"M{P(T(1.0, s))} Q{P(T(-1.2, s * 1.15))} {P(T(-3.3, s * 1.3))}", mat("#e8e4dc", "#ffffff", "#8a8478"), 0.03 * u, 0.5)

    def falda(z, J):
        T, u = J["T"], J["u"]
        m = pj["pant"]
        d = (f"M{P(T(0.5, -0.7))} L{P(T(0.5, 0.7))} C{P(T(-0.6, 0.95))} {P(T(-2.2, 1.2))} {P(T(-3.38, 1.3))} "
             f"Q{P(T(-3.46, 0.6))} {P(T(-3.38, 0))} Q{P(T(-3.46, -0.6))} {P(T(-3.38, -1.3))} C{P(T(-2.2, -1.2))} {P(T(-0.6, -0.95))} {P(T(0.5, -0.7))} Z")
        forma(z, d, m, T(-1, -1.1), T(-1, 1.1))
        for s in (-0.8, -0.35, 0.1, 0.55, 0.95):
            pliegue(z, f"M{P(T(0.2, s * 0.6))} Q{P(T(-1.6, s * 0.95))} {P(T(-3.3, s * 1.2))}", m, 0.03 * u, 0.55)
        z(f'<path d="M{P(T(-3.3, -1.3))} Q{P(T(-3.4, 0))} {P(T(-3.3, 1.3))}" fill="none" stroke="#e0b040" stroke-width="{F(0.08 * u)}"/>')

    def coraza(z, J):
        T, u = J["T"], J["u"]
        d = (f"M{P(T(2.3, -0.62))} C{P(T(2.0, -0.7))} {P(T(1.3, -0.66))} {P(T(0.55, -0.6))} L{P(T(0.55, 0.6))} "
             f"C{P(T(1.3, 0.66))} {P(T(2.0, 0.7))} {P(T(2.3, 0.62))} Q{P(T(2.18, 0))} {P(T(2.3, -0.62))} Z")
        forma(z, d, ACERO, T(1.6, -0.6), T(1.0, 0.6))
        z(f'<path d="M{P(T(2.2, 0))} L{P(T(0.6, 0))}" stroke="#4a5262" stroke-width="{F(0.02 * u)}" opacity="0.6"/>'
          f'<ellipse cx="{F(T(1.75, -0.3)[0])}" cy="{F(T(1.75, -0.3)[1])}" rx="{F(0.12 * u)}" ry="{F(0.3 * u)}" fill="#ffffff" opacity="0.45" filter="url(#blur8)"/>')
        for hh in (2.0, 1.45, 0.95):   # ribetes dorados horizontales
            z(f'<path d="M{P(T(hh, -0.6))} Q{P(T(hh - 0.08, 0))} {P(T(hh, 0.6))}" fill="none" stroke="{LATON["b"]}" stroke-width="{F(0.035 * u)}" opacity="0.85"/>')
        z(f'<path d="M{P(T(0.62, -0.62))} L{P(T(0.62, 0.62))}" stroke="{LATON["b"]}" stroke-width="{F(0.09 * u)}"/>')

    def lanza(z, J):
        W = J["mun_R"]
        x0 = W[0] + 0.02 * U
        tubo(z, (x0 + 0.04 * U, 40 + 0.9 * U), (x0 - 0.02 * U, suelo - 6), 0.05 * U, 0.05 * U, mat("#8a5e34", "#c08a56", "#40260e"))
        tip = (x0 + 0.04 * U, 30)
        d = (f"M{F(tip[0])} {F(tip[1])} C{F(tip[0] + 0.2 * U)} {F(tip[1] + 0.4 * U)} {F(tip[0] + 0.16 * U)} {F(tip[1] + 0.7 * U)} {F(tip[0])} {F(tip[1] + 0.95 * U)} "
             f"C{F(tip[0] - 0.16 * U)} {F(tip[1] + 0.7 * U)} {F(tip[0] - 0.2 * U)} {F(tip[1] + 0.4 * U)} {F(tip[0])} {F(tip[1])} Z")
        forma(z, d, dict(b="#c0c6d0", l="#ffffff", s="#5a6270"), (tip[0] - 0.2 * U, tip[1]), (tip[0] + 0.2 * U, tip[1] + 0.9 * U))
        z(f'<path d="M{F(tip[0])} {F(tip[1] + 0.06 * U)} L{F(tip[0])} {F(tip[1] + 0.9 * U)}" stroke="#7a8290" stroke-width="2"/>')

    def trenzas(z, J):
        C, u = J["C"], J["u"] * 1.07
        for s in (-1, 1):
            x0, y0 = C[0] + s * 0.36 * u, C[1] + 0.2 * u
            for k in range(7):
                yy = y0 + k * 0.17 * u
                xx = x0 + s * 0.04 * u * math.sin(k * 0.6)
                z(f'<ellipse cx="{F(xx)}" cy="{F(yy)}" rx="{F(0.1 * u)}" ry="{F(0.11 * u)}" fill="{z.rad((xx - 4, yy - 4), 0.13 * u, [(0, "#f8dc98"), (0.6, pj["pelo"]), (1, "#8a6420")])}"/>')
            z(f'<rect x="{F(x0 - 0.06 * u)}" y="{F(y0 + 1.16 * u)}" width="{F(0.12 * u)}" height="{F(0.06 * u)}" fill="#c0392b"/>')
    figura(z, Pv, U, pj, "frente", cab=dict(ex=canta, ang=-4, extra_del=_casco_cabeza(z, "alas")),
           brazos=[dict(lado="L", a1=-150, a2=-170, ah=-172, mano=dict(t="plana", dorso=False, pulgar=1, abre=10, pul_ang=40)),
                   dict(lado="R", a1=38, a2=8, mano=dict(t="lado", c=0.85, pal=-1))],
           piernas=[dict(lado="L", a1=-4, a2=-1, pie=dict(vista="frente")), dict(lado="R", a1=4, a2=1, pie=dict(vista="frente"))],
           capas=[(-50, manto), (9, falda), (11, coraza), (21, trenzas), (19, lanza)])
    z.guardar()
    return _a(n)


def _pala_dib(z, top, bot, u, tierra=False):
    """Pala de 1940: mango de madera con empuñadura en D y hoja de acero. top = empuñadura, bot = punta de la hoja."""
    dx, dy = bot[0] - top[0], bot[1] - top[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    cuello = (bot[0] - ux * 0.95 * u, bot[1] - uy * 0.95 * u)
    tubo(z, top, cuello, 0.055 * u, 0.06 * u, mat("#9a6a3a", "#d0a070", "#4a2c10"))
    # empuñadura en D
    z(f'<path d="M{P(ad(top, (nx, ny), -0.18 * u))} L{P(ad(top, (nx, ny), 0.18 * u))}" stroke="#6a4420" stroke-width="{F(0.09 * u)}" stroke-linecap="round"/>'
      f'<path d="M{P(ad(top, (nx, ny), -0.18 * u))} L{P(ad(top, (nx, ny), 0.18 * u))}" stroke="#b88050" stroke-width="{F(0.04 * u)}" stroke-linecap="round" opacity="0.7"/>')
    hw = 0.3 * u
    b0 = ad(cuello, (ux, uy), 0.25 * u)
    pts = [ad(b0, (nx, ny), hw), ad(ad(b0, (ux, uy), 0.5 * u), (nx, ny), hw * 0.95), ad(bot, (nx, ny), hw * 0.3),
           bot, ad(bot, (nx, ny), -hw * 0.3), ad(ad(b0, (ux, uy), 0.5 * u), (nx, ny), -hw * 0.95), ad(b0, (nx, ny), -hw)]
    d = "M" + " L".join(P(p) for p in pts) + " Z"
    forma(z, d, dict(b="#6a707a", l="#d8dce2", s="#262a30"), ad(b0, (nx, ny), hw), ad(b0, (nx, ny), -hw))
    z(f'<path d="M{P(cuello)} L{P(b0)}" stroke="#4a4e56" stroke-width="{F(0.11 * u)}" stroke-linecap="round"/>'
      f'<path d="M{P(pts[0])} L{P(pts[1])}" stroke="#ffffff" stroke-width="{F(0.02 * u)}" opacity="0.6"/>')
    if tierra:
        c = ad(ad(b0, (ux, uy), 0.35 * u), (nx, ny), 0)
        z(f'<ellipse cx="{F(c[0])}" cy="{F(c[1] - 0.08 * u)}" rx="{F(0.3 * u)}" ry="{F(0.17 * u)}" fill="{z.rad((c[0] - 6, c[1] - 14), 0.35 * u, [(0, "#9a6a3e"), (0.6, "#6a4422"), (1, "#3a220e")])}"/>')
        rr = random.Random(4)
        for _ in range(12):
            z(f'<circle cx="{F(c[0] + rr.uniform(-0.25, 0.25) * u)}" cy="{F(c[1] - 0.1 * u + rr.uniform(-0.1, 0.08) * u)}" r="{F(rr.uniform(2, 5))}" fill="#4a2e14" opacity="0.7"/>')


def _gorra_plana(z):
    """Gorra plana de los años 40 (coordenadas locales de la cabeza, de frente)."""
    g = z.lin((-40, -70), (40, -20), [(0, "#9a8a6e"), (0.5, "#6a5c46"), (1, "#3a3022")])
    return (f'<path d="M-44 -18 C-48 -48 -30 -66 0 -66 C32 -66 50 -50 46 -20 C30 -26 -28 -26 -44 -18 Z" fill="{g}"/>'
            f'<path d="M-40 -40 C-20 -52 20 -52 42 -40" fill="none" stroke="#2e261a" stroke-width="1.2" opacity="0.6"/>'
            f'<path d="M-46 -20 C-30 -10 30 -10 48 -20 C34 -30 -32 -30 -46 -20 Z" fill="{z.lin((0, -30), (0, -10), [(0, "#7a6a50"), (1, "#2a2216")])}"/>'
            f'<path d="M-30 -56 C-20 -62 -6 -64 6 -63" fill="none" stroke="#e8dcc0" stroke-width="2.5" opacity="0.4" stroke-linecap="round"/>')


def arqueologo(n="arqueologo_a", fot="a", ex="concentrada"):
    """Arqueólogo de 1943, genérico, de frente con camisa remangada, tirantes y gorra plana, cavando con una pala:
    a = pala levantada con tierra; b = pala clavada en el suelo. Lienzo 640×1000, pies en y≈975."""
    w, h = 640, 1000
    z = _lz(n, w, h)
    u = U
    suelo = 975
    Pv = (w / 2 - 20, suelo - pie_suelo(u))
    sombra_suelo(z, w / 2, suelo - 4, 1.9 * u, op=0.45)
    if fot == "a":
        top, bot = (Pv[0] - 0.55 * u, Pv[1] - 1.6 * u), (Pv[0] + 2.3 * u, Pv[1] + 0.15 * u)
    else:
        top, bot = (Pv[0] - 0.25 * u, Pv[1] - 1.9 * u), (Pv[0] + 1.25 * u, suelo - 0.05 * u)
    L = math.hypot(bot[0] - top[0], bot[1] - top[1])
    ux, uy = (bot[0] - top[0]) / L, (bot[1] - top[1]) / L
    m1 = (top[0] + ux * 0.05 * u, top[1] + uy * 0.05 * u)
    m2 = (top[0] + ux * 1.35 * u, top[1] + uy * 1.35 * u)

    def tirantes(z, J):
        T, u_ = J["T"], J["u"]
        for s in (-0.38, 0.38):
            z(f'<path d="M{P(T(2.3, s * 1.1))} L{P(T(0.4, s))}" stroke="#3a2a1a" stroke-width="{F(0.09 * u_)}"/>'
              f'<path d="M{P(T(2.3, s * 1.1 - 0.02))} L{P(T(0.4, s - 0.02))}" stroke="#7a5a3a" stroke-width="{F(0.025 * u_)}" opacity="0.7"/>')

    def pala(z, J):
        _pala_dib(z, top, bot, u, tierra=(fot == "a"))
    figura(z, Pv, u, ARQ, "frente", cab=dict(ex=ex, ang=4 if fot == "a" else 8, extra_del=_gorra_plana(z)),
           brazos=[dict(lado="L", obj=m1, flex=-1, ah=60, mano=dict(t="lado", c=0.85, pal=1)),
                   dict(lado="R", obj=m2, flex=1, ah=120, mano=dict(t="lado", c=0.85, pal=-1))],
           piernas=[dict(lado="L", a1=-8, a2=-2, pie=dict(vista="frente")), dict(lado="R", a1=8, a2=2, pie=dict(vista="frente"))],
           capas=[(12, tirantes), (25, pala)])
    z.guardar()
    return _a(n)


def pala(n="pala"):
    """Pala de 1940 suelta (lienzo 240×700): empuñadura arriba, hoja abajo."""
    z = _lz(n, 240, 700)
    _pala_dib(z, (120, 40), (120, 680), 210)
    z.guardar()
    return _a(n)


# =========================================================================== DRAKKAR (1000×700)
def drakkar_c(n="drakkar_c"):
    """Barco vikingo de perfil, proa a la derecha con cabeza de dragón tallada, casco de tablas solapadas, escudos en la borda,
    remos, vela a rayas con volumen y la línea de flotación con espuma (la parte baja ya va dentro del agua). Lienzo 1000×700."""
    w, h = 1000, 700
    z = _lz(n, w, h)
    # mástil y verga
    tubo(z, (500, 470), (500, 60), 10, 8, mat("#7a5230", "#b8885a", "#3a2412"))
    tubo(z, (270, 92), (730, 92), 7, 7, mat("#7a5230", "#b8885a", "#3a2412"))
    z('<path d="M500 64 L120 420 M500 64 L900 420" stroke="#4a3a2a" stroke-width="2.5" opacity="0.8"/>')
    # vela hinchada a rayas
    vela = "M285 96 L715 96 C740 200 736 320 700 420 L300 420 C264 320 260 200 285 96 Z"
    z(f'<path d="{vela}" fill="#f0e4c8"/>')
    cv = z.clip(vela)
    z(f'<g clip-path="{cv}">')
    for k in range(5):
        x = 300 + k * 90
        z(f'<rect x="{x}" y="80" width="46" height="360" fill="#b8302a"/>')
    z(f'<rect x="250" y="80" width="500" height="360" fill="{z.lin((260, 0), (740, 0), [(0, "#ffffff", 0.35), (0.35, "#ffffff", 0.0), (0.7, "#000", 0.12), (1, "#000", 0.45)])}"/>'
      f'<rect x="250" y="80" width="500" height="360" fill="{z.lin((0, 96), (0, 420), [(0, "#000", 0.25), (0.25, "#000", 0), (1, "#000", 0.2)])}"/>'
      f'<path d="M300 140 C420 170 580 170 700 140 M300 260 C420 300 580 300 700 260" fill="none" stroke="#6a4a2a" stroke-width="2" opacity="0.4"/>'
      f'<path d="{vela}" fill="none" stroke="{z.lin((500, 0), (740, 0), [(0, z.rim, 0), (1, z.rim, 0.9)])}" stroke-width="10"/></g>')
    # casco: tablas solapadas (tingladillo)
    casco = ("M58 404 C110 420 300 432 500 432 C700 432 890 420 942 404 C930 480 880 560 760 588 C640 610 360 610 240 588 "
             "C120 560 70 480 58 404 Z")
    madera = mat("#8a5a30", "#c89060", "#3a2210")
    forma(z, casco, madera, (500, 404), (500, 610))
    cc = z.clip(casco)
    z(f'<g clip-path="{cc}">')
    for k in range(6):
        y = 440 + k * 28
        z(f'<path d="M40 {y - 30 + k * 4} C200 {y + 6} 800 {y + 6} 960 {y - 30 + k * 4}" fill="none" stroke="#2a160a" stroke-width="5" opacity="0.55"/>'
          f'<path d="M40 {y - 34 + k * 4} C200 {y + 2} 800 {y + 2} 960 {y - 34 + k * 4}" fill="none" stroke="#e8b882" stroke-width="2" opacity="0.45"/>')
    rr = random.Random(5)
    for _ in range(50):
        x, y = rr.uniform(80, 920), rr.uniform(430, 600)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="2.2" fill="#2a1a0c" opacity="0.5"/>')
    z(f'<path d="{casco}" fill="none" stroke="{z.lin((0, 420), (0, 610), [(0, z.rim, 0), (1, z.rim, 0.7)])}" stroke-width="10"/></g>')
    # popa (espiral) y proa (cuello de dragón)
    popa = "M70 410 C40 360 30 290 64 236 C90 196 140 196 150 236 C158 266 132 286 110 272 C96 262 104 244 116 248 C100 280 84 340 104 412 Z"
    forma(z, popa, madera, (40, 230), (150, 420))
    proa = ("M930 412 C960 360 968 300 952 250 C942 214 928 190 940 160 C950 136 980 128 1000 140 L998 170 C990 162 974 164 970 176 "
            "C966 196 984 236 986 280 C990 340 972 386 946 420 Z")
    forma(z, proa, madera, (930, 140), (1000, 420))
    # cabeza de dragón estilizada
    cab = "M940 160 C944 122 970 100 996 104 L1000 116 C988 116 984 124 996 132 L1000 140 C984 150 964 150 940 160 Z"
    forma(z, cab, mat("#9a6638", "#d8a070", "#3a2210"), (940, 100), (1000, 160))
    z('<circle cx="975" cy="122" r="4" fill="#1a0e06"/><circle cx="974" cy="121" r="1.4" fill="#ffd890"/>'
      '<path d="M948 140 C960 136 976 138 990 134" stroke="#3a2210" stroke-width="2" fill="none"/>')
    # escudos en la borda
    cols = [("#e0b040", "#8a2a1e"), ("#2a5a9a", "#e8d8b0"), ("#b8302a", "#e8d8b0")]
    for k in range(8):
        x = 170 + k * 94
        c1, c2 = cols[k % 3]
        y = 418
        g = z.rad((x - 10, y - 12), 46, [(0, mix(c1, "#ffffff", 0.35)), (0.6, c1), (1, mix(c1, "#000", 0.45))])
        z(f'<circle cx="{x + 3}" cy="{y + 5}" r="40" fill="#000" opacity="0.3"/><circle cx="{x}" cy="{y}" r="40" fill="{g}"/>'
          f'<path d="M{x} {y - 38} L{x} {y + 38}" stroke="{c2}" stroke-width="10" opacity="0.85"/>'
          f'<circle cx="{x}" cy="{y}" r="38" fill="none" stroke="#3a2210" stroke-width="5"/>'
          f'<circle cx="{x}" cy="{y}" r="11" fill="{z.rad((x - 3, y - 3), 13, [(0, "#f0ece6"), (0.5, "#8a847c"), (1, "#2a2624")])}"/>')
    # borda
    z(f'<path d="M58 404 C110 420 300 432 500 432 C700 432 890 420 942 404" fill="none" stroke="#5a3418" stroke-width="12"/>'
      f'<path d="M58 400 C110 416 300 428 500 428 C700 428 890 416 942 400" fill="none" stroke="#d8a068" stroke-width="3" opacity="0.7"/>')
    # remos
    for k in range(7):
        x = 215 + k * 94
        z(f'<path d="M{x} 470 L{x - 60} 690" stroke="#5a3a1e" stroke-width="9" stroke-linecap="round"/>'
          f'<path d="M{x - 2} 470 L{x - 62} 690" stroke="#c09060" stroke-width="3" opacity="0.6"/>')
    # agua: línea de flotación con espuma (la parte baja del casco queda «dentro»)
    agua = z.lin((0, 560), (0, 700), [(0, "#3a6a8a", 0.0), (0.18, "#3a6a8a", 0.75), (1, "#163a58", 0.95)])
    lados = z.lin((0, 0), (1000, 0), [(0, "#fff", 0), (0.08, "#fff", 1), (0.92, "#fff", 1), (1, "#fff", 0)])
    mid = z.id()
    z.defs.append(f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="0" y="0" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{lados}"/></mask>')
    z(f'<g mask="url(#{mid})"><rect x="0" y="560" width="{w}" height="140" fill="{agua}"/>')
    for k in range(9):
        x0 = 40 + k * 105
        z(f'<path d="M{x0} 586 q26 -12 52 0 q26 12 52 0" fill="none" stroke="#e8f6ff" stroke-width="5" opacity="0.75" stroke-linecap="round"/>')
    for k in range(14):
        x0 = 30 + k * 70 + (k % 2) * 20
        z(f'<path d="M{x0} {620 + (k % 3) * 22} q18 -6 36 0" fill="none" stroke="#bfe0f4" stroke-width="3" opacity="0.45" stroke-linecap="round"/>')
    z('<ellipse cx="960" cy="560" rx="60" ry="14" fill="#ffffff" opacity="0.6" filter="url(#blur8)"/></g>')
    z.guardar()
    return _a(n)


# =========================================================================== BOCETO, LÁPIZ
def boceto(n="boceto"):
    """Hoja de papel con el boceto a lápiz de un guerrero con casco de cuernos (sin letras). Lienzo 640×820."""
    w, h = 640, 820
    z = _lz(n, w, h, SOL)
    hoja = "M40 40 L604 30 L612 784 L30 792 Z"
    z(f'<path d="M48 52 L614 42 L624 798 L40 806 Z" fill="#000" opacity="0.28" filter="url(#blur8)"/>')
    z(f'<path d="{hoja}" fill="{z.lin((40, 40), (612, 792), [(0, "#fffaf0"), (0.6, "#f6ecd6"), (1, "#e2d0ae")])}"/>')
    ch = z.clip(hoja)
    fib = _filtro_manchas(z, "#b89a6a", 3, 0.6, 1.3, 2.4, 2)
    man = _filtro_manchas(z, "#c8a878", 8, 0.012, 1.1, 2.4, 3)
    z(f'<g clip-path="{ch}"><rect width="{w}" height="{h}" filter="{man}" opacity="0.5"/><rect width="{w}" height="{h}" filter="{fib}" opacity="0.35"/></g>')
    rr = random.Random(9)

    def trazo(d, wv=3.0, op=0.8, rep=2):
        out = ""
        for k in range(rep):
            dx, dy = rr.uniform(-2.5, 2.5), rr.uniform(-2.5, 2.5)
            out += f'<path d="{d}" transform="translate({dx:.1f} {dy:.1f})" fill="none" stroke="#3e3e48" stroke-width="{wv * (1 - k * 0.3):.1f}" opacity="{op * (1 - k * 0.35):.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
        return out
    s = []
    # líneas de construcción
    s.append('<path d="M320 120 L320 760 M180 300 L460 300" stroke="#8a8a9a" stroke-width="1.2" opacity="0.4"/>')
    s.append('<ellipse cx="320" cy="300" rx="70" ry="80" fill="none" stroke="#8a8a9a" stroke-width="1.2" opacity="0.4"/>')
    # casco con cuernos
    s.append(trazo("M232 280 C232 200 276 168 320 168 C364 168 408 200 408 280 Z", 3.4))
    s.append(trazo("M226 280 C270 268 370 268 414 280 L414 300 C370 290 270 290 226 300 Z", 2.6))
    s.append(trazo("M236 250 C180 244 140 200 146 120 C170 180 206 206 244 214", 3.2))
    s.append(trazo("M404 250 C460 244 500 200 494 120 C470 180 434 206 396 214", 3.2))
    for t in range(4):
        s.append(trazo(f"M{186 - t * 10} {200 - t * 20} L{204 - t * 6} {222 - t * 16}", 1.6, 0.6, 1))
        s.append(trazo(f"M{454 + t * 10} {200 - t * 20} L{436 + t * 6} {222 - t * 16}", 1.6, 0.6, 1))
    # cara y barba
    s.append(trazo("M256 300 C256 352 280 384 320 386 C360 384 384 352 384 300", 2.6))
    s.append(trazo("M282 326 l16 0 M342 326 l16 0 M314 336 l-4 18 l8 0 M300 364 q20 8 40 0", 2.0, 0.7, 1))
    s.append(trazo("M262 352 C270 420 296 460 320 474 C344 460 370 420 378 352", 2.6))
    for k in range(7):
        x = 280 + k * 13
        s.append(trazo(f"M{x} 392 q2 30 {6 - k * 2} 64", 1.2, 0.5, 1))
    # cuerpo, escudo, capa
    s.append(trazo("M250 470 C200 490 180 560 176 740 M390 470 C440 490 460 560 464 740", 2.8))
    s.append(trazo("M236 520 L404 520 M232 620 L408 620", 2.0, 0.6))
    s.append(trazo("M470 600 m-96 0 a96 96 0 1 0 192 0 a96 96 0 1 0 -192 0", 2.8))
    s.append(trazo("M470 520 L470 680 M390 600 L550 600", 1.8, 0.6, 1))
    s.append(trazo("M150 520 C120 600 118 680 130 760 M500 500 C540 560 560 660 552 760", 1.8, 0.5, 1))
    # sombreado (trama)
    for k in range(16):
        x = 380 + k * 6
        s.append(f'<path d="M{x} 200 L{x - 16} 280" stroke="#4a4a56" stroke-width="1.4" opacity="0.35"/>')
    for k in range(12):
        y = 420 + k * 7
        s.append(f'<path d="M346 {y} L376 {y - 10}" stroke="#4a4a56" stroke-width="1.2" opacity="0.3"/>')
    z(f'<g clip-path="{ch}">' + "".join(s) + "</g>")
    z(f'<path d="M60 70 Q120 50 200 62" stroke="#a89a80" stroke-width="2" opacity="0.4" fill="none"/>'
      f'<path d="{hoja}" fill="none" stroke="#b8a888" stroke-width="2" opacity="0.6"/>'
      f'<path d="M604 30 L612 784 L520 790 Q600 700 604 30 Z" fill="#000" opacity="0.06"/>')
    z.guardar()
    return _a(n)


def lapiz(n="lapiz"):
    """Lápiz amarillo hexagonal con punta afilada a la izquierda y goma rosa a la derecha. Lienzo 600×120."""
    z = _lz(n, 600, 120)
    z('<ellipse cx="300" cy="104" rx="250" ry="10" fill="#000" opacity="0.22" filter="url(#blur8)"/>')
    caras = [(25, 48, "#ffe07a"), (48, 72, "#f2b62a"), (72, 95, "#b8801a")]
    for y0, y1, c in caras:
        z(f'<path d="M122 {y0} L520 {y0} L520 {y1} L122 {y1} Z" fill="{c}"/>')
    z('<path d="M124 30 L518 30" stroke="#fff6c8" stroke-width="3" opacity="0.8"/>')
    madera = "M40 60 L122 25 L122 95 Z"
    z(f'<path d="{madera}" fill="{z.lin((40, 0), (122, 0), [(0, "#c8986a"), (1, "#f4d8b0")])}"/>'
      '<path d="M122 25 Q112 40 122 48 Q112 60 122 72 Q112 84 122 95" fill="none" stroke="#b8801a" stroke-width="3"/>'
      f'<path d="M40 60 L72 46 L72 74 Z" fill="{z.lin((40, 0), (72, 0), [(0, "#1a1a20"), (1, "#5a5a66")])}"/>'
      '<path d="M44 59 L70 49" stroke="#c8c8d8" stroke-width="1.6" opacity="0.7"/>')
    z(f'<rect x="520" y="25" width="34" height="70" fill="{z.lin((0, 25), (0, 95), [(0, "#f0f2f6"), (0.4, "#a8aeba"), (1, "#4a4e58")])}"/>')
    for k in range(4):
        z(f'<path d="M{526 + k * 8} 25 L{526 + k * 8} 95" stroke="#5a5e68" stroke-width="1.6" opacity="0.6"/>')
    z(f'<path d="M554 25 L572 25 Q584 25 584 40 L584 80 Q584 95 572 95 L554 95 Z" fill="{z.lin((0, 25), (0, 95), [(0, "#ffb8c8"), (0.5, "#f07a96"), (1, "#a83a58")])}"/>')
    z.guardar()
    return _a(n)


# =========================================================================== FONDOS (1080×1920)
def _abeto(L, x, yb, hh, c_osc, c_med, c_luz):
    pisos = 5
    out = [f'<path d="M{x:.0f} {yb:.0f} L{x:.0f} {yb - hh * 0.15:.0f}" stroke="#2a1e14" stroke-width="{max(1.5, hh * 0.05):.1f}"/>']
    for k in range(pisos):
        t = k / pisos
        y0 = yb - hh * (0.1 + t * 0.85)
        ww = hh * 0.36 * (1 - t * 0.75)
        top = y0 - hh * 0.3
        out.append(f'<path d="M{x - ww:.1f} {y0:.1f} Q{x:.1f} {y0 + hh * 0.05:.1f} {x + ww:.1f} {y0:.1f} L{x:.1f} {top:.1f} Z" fill="{c_med}"/>'
                   f'<path d="M{x - ww:.1f} {y0:.1f} Q{x - ww * 0.3:.1f} {y0 + hh * 0.03:.1f} {x:.1f} {y0 + hh * 0.02:.1f} L{x:.1f} {top:.1f} Z" fill="{c_luz}" opacity="0.6"/>'
                   f'<path d="M{x + ww:.1f} {y0:.1f} L{x:.1f} {top:.1f} L{x + ww * 0.2:.1f} {y0:.1f} Z" fill="{c_osc}" opacity="0.6"/>')
    return "".join(out)


def bg_fiordo(L, noche=False, sem=2431):
    """Fiordo noruego por capas: cielo con nubes, picos nevados lejanos en la bruma, dos paredes de roca con bosque de abetos,
    el agua del fiordo con reflejos y, delante, una orilla de guijarros y hierba (suelo ≈ 1500) despejada en el centro."""
    w, h = L.w, L.h
    r = random.Random(sem)
    yh = 1080   # agua
    yo = 1430   # orilla
    if noche:
        L.add(L.rect(L.lg((0, "#060a1e"), (0.5, "#142048"), (1, "#3a4a78")), h=yh + 40))
        for _ in range(160):
            L.add(f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, 800):.0f}" r="{r.uniform(0.8, 2.6):.1f}" fill="#ffffff" opacity="{r.uniform(0.4, 1):.2f}"/>')
        L.add(L.brillo(820, 300, 70, 70, "#fff8e0", 0.9, nucleo=0.6), L.luz(820, 300, 500, 400, "#a8c0ff", 0.35))
        cols_lejos, cols_cerca = ("#a8b8d8", "#4a5a80", "#2a3658", "#8a9ac0"), ("#3e5068", "#1a2638", "#0e1622", "#5a6a88")
        bosque = ("#0a1210", "#142018", "#24342a")
    else:
        L.add(L.rect(L.lg((0, "#4f86c0"), (0.4, "#86b8e0"), (0.75, "#cfe4f2"), (1, "#f6e8d2")), h=yh + 40))
        L.add(L.luz(120, 160, 800, 600, "#fff2d0", 0.55))
        for k in range(4):
            L.add(_nube(L, r.uniform(80, 1000), r.uniform(200, 560), r.uniform(0.9, 1.5), r, op=0.9))
        cols_lejos, cols_cerca = ("#f4f6fa", "#a8c0d8", "#7a94b0", "#d8e6f2"), ("#8ea290", "#4a6050", "#2c3c32", "#e8f0f2")
        bosque = ("#17261c", "#26402c", "#4e6e44")
    # picos lejanos
    for k in range(6):
        xp = -60 + k * 230 + r.uniform(-40, 40)
        L.add(IE._pico(L, xp, 640 + r.uniform(-80, 60), xp - 280, xp + 280, yh, r, cols_lejos, luz=-1, nieve_hasta=0.7, amp=14, rocas=6))
    L.add(L.bruma(yh - 80, 260, "#e6f0f8" if not noche else "#3a4a78", 0.6))
    # paredes del fiordo (izquierda y derecha), con bosque abajo
    L.add(IE._pico(L, 120, 460, -520, 560, yh + 30, r, cols_cerca, luz=-1, nieve_hasta=0.18, amp=36, rocas=40))
    L.add(IE._pico(L, 1000, 520, 560, 1600, yh + 30, r, cols_cerca, luz=-1, nieve_hasta=0.16, amp=36, rocas=40))
    for _ in range(140):
        x = r.uniform(-20, w + 20)
        if 420 < x < 680:
            continue
        lado = 1 - abs(x - 540) / 600
        yb = yh + 30 - r.uniform(0, 260) * (1 - lado) - 20
        L.add(_abeto(L, x, yb, r.uniform(40, 90) * (1.2 - lado * 0.4), *bosque))
    L.add(L.bruma(yh + 10, 90, "#dce8f0" if not noche else "#2a3a68", 0.45))
    # agua del fiordo
    L.add(L.rect(L.lg((0, "#7aa6c4" if not noche else "#24345a"), (0.5, "#3e6e90" if not noche else "#121c38"), (1, "#1e4462" if not noche else "#080e20")), y=yh, h=yo - yh + 80))
    for side, x0, x1 in (("i", -40, 520), ("d", 560, 1120)):   # reflejos oscuros de las paredes
        L.add(f'<path d="M{x0} {yh} L{x1} {yh} L{(x0 + x1) / 2 + (80 if side == "i" else -80):.0f} {yh + 260} L{x0} {yh + 260} Z" fill="#14281e" opacity="0.4" filter="url(#blur20)"/>'
              if side == "i" else
              f'<path d="M{x0} {yh} L{x1} {yh} L{x1} {yh + 260} L{(x0 + x1) / 2 - 80:.0f} {yh + 260} Z" fill="#14281e" opacity="0.4" filter="url(#blur20)"/>')
    for k in range(26):
        y = yh + 20 + (yo - yh) * (k / 26) ** 1.2
        x = r.uniform(0, w)
        ll = r.uniform(60, 220) * (0.5 + k / 26)
        L.add(f'<path d="M{x - ll:.0f} {y:.0f} Q{x:.0f} {y - 4:.0f} {x + ll:.0f} {y:.0f}" stroke="#e8f4ff" stroke-width="{1.5 + k * 0.12:.1f}" opacity="{0.15 + k * 0.012:.2f}" fill="none"/>')
    if not noche:
        L.add(L.brillo(300, yh + 120, 260, 30, "#fff6dc", 0.4))
    else:
        L.add(L.brillo(820, yh + 140, 40, 160, "#dfe8ff", 0.35))
    # orilla: guijarros y hierba
    borde = linea_ruido(r, -40, yo, w + 40, yo + 20, 12, 18, 0.6)
    d = suave_e(borde, cerrado=False) + f" L{w + 40} {h + 40} L-40 {h + 40} Z"
    L.add(f'<path d="{d}" fill="{L.lg((0, "#8a8270" if not noche else "#2a2a30"), (0.08, "#6a7a46" if not noche else "#1a2418"), (0.5, "#4a5a30" if not noche else "#101810"), (1, "#26301a" if not noche else "#060a06"))}"/>')
    for _ in range(140):   # guijarros de la orilla
        x = r.uniform(-20, w + 20)
        y = yo + r.uniform(-4, 50)
        rx = r.uniform(6, 20)
        c = r.choice(["#9a948a", "#7a766e", "#b0aaa0", "#6a665e"]) if not noche else r.choice(["#3a3a44", "#2a2a32"])
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.1f}" ry="{rx * 0.55:.1f}" fill="{c}"/>'
              f'<ellipse cx="{x - rx * 0.25:.0f}" cy="{y - rx * 0.2:.0f}" rx="{rx * 0.4:.1f}" ry="{rx * 0.18:.1f}" fill="#ffffff" opacity="0.35"/>')
    for _ in range(260):   # hierba
        x = r.uniform(-20, w + 20)
        y = yo + 40 + (h - yo - 40) * r.random() ** 1.4
        if 330 < x < 750 and y < 1560:
            continue
        hh = r.uniform(12, 40) * (1 + (y - yo) / 600)
        c = r.choice(["#7a9a4a", "#5a7a36", "#9ab05a", "#4a6230"]) if not noche else "#1e2c1a"
        L.add(f'<path d="M{x:.0f} {y:.0f} q{r.uniform(-8, 8):.0f} {-hh * 0.6:.0f} {r.uniform(-14, 14):.0f} {-hh:.0f}" stroke="{c}" stroke-width="{r.uniform(2, 4.5):.1f}" fill="none" stroke-linecap="round"/>')
    for x, y, an in ((60, 1640, 260), (1010, 1700, 300), (180, 1880, 220), (900, 1900, 260)):
        L.add(L.pedrusco(x, y, an, an * 0.55, -1, ("#2a2e2a", "#5a5e56", "#a8aa9e") if not noche else ("#0e1014", "#1e2228", "#3a3e48"), r=r))
    L.add(L.relieve(sem + 1, freq="0.01 0.03", escala=3, az=220, elev=55, op=0.3, oct=3, modo="soft-light", caja=(0, yo, w, h - yo)))
    if noche:
        L.add(L.oscuridad(540, 1000, 900, 1300, "#02040c", 0.6, 0.0, 0.2))
    else:
        L.add(L.oscuridad(540, 1050, 900, 1300, "#0e1a24", 0.5, 0.0, 0.12))
    return {"suelo": 1500}


def bg_excavacion(L, sem=2432):
    """Excavación de 1943 en una granja de Noruega: cielo, colinas con bosque y una granja lejana, y delante el hoyo de la
    excavación visto a la altura de los ojos: pared de tierra por estratos, cuerdas de cuadrícula, estacas, cubos, criba
    y el fondo del hoyo de tierra suelta (suelo ≈ 1500)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#5c8ec0"), (0.5, "#9cc4e2"), (1, "#eae6d8")), h=900))
    L.add(L.luz(150, 200, 700, 500, "#fff2d8", 0.5))
    for k in range(3):
        L.add(_nube(L, r.uniform(100, 980), r.uniform(220, 480), r.uniform(1.0, 1.6), r, op=0.85))
    # colinas lejanas con bosque
    for k, (y0, c) in enumerate(((720, "#8aa0a8"), (790, "#5e7a62"))):
        pts = linea_ruido(r, -40, y0, w + 40, y0 + 20, 10, 50 - k * 15, 0.7)
        L.add(f'<path d="{suave_e(pts, cerrado=False)} L{w + 40} 1000 L-40 1000 Z" fill="{c}"/>')
        if k == 1:
            for _ in range(60):
                x = r.uniform(0, w)
                L.add(_abeto(L, x, y0 + r.uniform(10, 50), r.uniform(26, 50), "#1e3424", "#2e4a32", "#5a7a4a"))
    L.add(L.bruma(800, 120, "#e8eee8", 0.35))
    # granja lejana (sin letras)
    gx, gy = 780, 846
    L.add(f'<path d="M{gx - 70} {gy} L{gx - 70} {gy - 44} L{gx} {gy - 80} L{gx + 70} {gy - 44} L{gx + 70} {gy} Z" fill="#9a3a2a"/>'
          f'<path d="M{gx - 80} {gy - 40} L{gx} {gy - 86} L{gx + 80} {gy - 40} L{gx + 74} {gy - 36} L{gx} {gy - 76} L{gx - 74} {gy - 36} Z" fill="#3a2a22"/>'
          f'<rect x="{gx - 12}" y="{gy - 30}" width="24" height="30" fill="#2a1a14"/><rect x="{gx - 52}" y="{gy - 34}" width="14" height="12" fill="#f0e6c8"/>')
    # campo y borde del hoyo
    L.add(L.rect(L.lg((0, "#7a9a4a"), (1, "#5a7a36")), y=850, h=130))
    for _ in range(160):
        x, y = r.uniform(0, w), r.uniform(860, 975)
        L.add(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(-5, 5):.0f} -{r.uniform(8, 20):.0f}" stroke="{r.choice(["#8aaa52", "#4a6a2c", "#a8c070"])}" stroke-width="2.5"/>')
    # pared de tierra por estratos (y 960 → 1420)
    capas = ["#5a3a1e", "#7a5230", "#946a3e", "#6a4424", "#a8804e", "#7e5632", "#5e3c20"]
    y = 960
    for k, c in enumerate(capas):
        y1 = 960 + (k + 1) * 66
        top = linea_ruido(r, -40, y, w + 40, y + r.uniform(-12, 12), 10, 10, 0.6)
        L.add(f'<path d="{suave_e(top, cerrado=False)} L{w + 40} 1440 L-40 1440 Z" fill="{c}"/>')
        y = y1
    L.add(L.textura(["M0 960 L1080 960 L1080 1430 L0 1430 Z"], sem + 3, "#1a0e06", "#e0b080", 0.03, 1.0))
    for _ in range(70):   # piedras en la pared
        x, y = r.uniform(0, w), r.uniform(980, 1400)
        rx = r.uniform(5, 16)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.1f}" ry="{rx * 0.6:.1f}" fill="#8a8478"/><ellipse cx="{x - 2:.0f}" cy="{y - 2:.0f}" rx="{rx * 0.4:.1f}" ry="{rx * 0.2:.1f}" fill="#d8d2c4" opacity="0.6"/>')
    for _ in range(18):   # raíces
        x = r.uniform(0, w)
        L.add(f'<path d="M{x:.0f} 965 q{r.uniform(-20, 20):.0f} 40 {r.uniform(-30, 30):.0f} {r.uniform(60, 140):.0f}" stroke="#3a2412" stroke-width="{r.uniform(1.5, 3.5):.1f}" fill="none" opacity="0.7"/>')
    L.add(f'<path d="M-20 962 Q540 950 1100 962" stroke="#3a5a22" stroke-width="16" fill="none"/>')
    L.add(L.rect(L.lg((0, "#000", 0.0), (1, "#000", 0.45)), y=1200, h=240))
    # fondo del hoyo
    L.add(L.rect(L.lg((0, "#6a4626"), (0.3, "#7e5632"), (1, "#3a2210")), y=1420, h=h - 1420))
    L.add(f'<path d="M-20 1422 Q540 1408 1100 1422" stroke="#2a1608" stroke-width="10" fill="none" opacity="0.6"/>')
    for _ in range(200):   # terrones
        x, y = r.uniform(0, w), 1430 + (h - 1430) * r.random() ** 1.3
        rx = r.uniform(3, 12) * (1 + (y - 1430) / 500)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.1f}" ry="{rx * 0.5:.1f}" fill="{r.choice(["#4a2e14", "#8a6038", "#5a3a1c"])}" opacity="0.8"/>')
    # cuadrícula de cuerdas en el suelo (perspectiva) y estacas
    for k in range(-3, 4):
        L.add(f'<path d="M{540 + k * 170} 1440 L{540 + k * 360} {h}" stroke="#f2ead6" stroke-width="3" opacity="0.75"/>')
    for yy in (1500, 1620, 1790):
        L.add(f'<path d="M-20 {yy} L1100 {yy}" stroke="#f2ead6" stroke-width="3" opacity="0.7"/>')
    for x, y in ((30, 1500), (1050, 1500), (200, 1440), (880, 1440)):
        L.add(f'<rect x="{x - 7}" y="{y - 60}" width="14" height="66" fill="#b8905a"/><rect x="{x - 7}" y="{y - 60}" width="5" height="66" fill="#e8c890" opacity="0.6"/>')
    # cubo y criba
    L.add(f'<path d="M90 1700 L170 1700 L160 1800 L100 1800 Z" fill="#7a8490"/><path d="M90 1700 L170 1700" stroke="#c8d0d8" stroke-width="6"/>'
          f'<ellipse cx="130" cy="1702" rx="40" ry="10" fill="#4a3018"/>'
          f'<path d="M96 1704 Q130 1640 166 1704" fill="none" stroke="#4a5058" stroke-width="4"/>')
    L.add(f'<ellipse cx="960" cy="1760" rx="100" ry="30" fill="#8a6038"/><ellipse cx="960" cy="1752" rx="92" ry="24" fill="none" stroke="#d8c8a0" stroke-width="2" stroke-dasharray="3 5"/>'
          f'<ellipse cx="960" cy="1752" rx="100" ry="28" fill="none" stroke="#6a4a2a" stroke-width="10"/>')
    L.add(L.relieve(sem + 2, freq="0.012 0.03", escala=4, az=230, elev=50, op=0.35, oct=3, modo="soft-light", caja=(0, 1420, w, h - 1420)))
    L.add(L.oscuridad(540, 1150, 900, 1300, "#1a0e06", 0.5, 0.0, 0.12))
    return {"suelo": 1500}


def bg_teatro(L, sem=2433):
    """Teatro de ópera de 1876: embocadura dorada tallada, telón de terciopelo rojo recogido a los lados con flecos, decorado
    pintado de rocas y cielo de tormenta, suelo de tablas con candilejas y foco central (suelo ≈ 1460)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    ys = 1440
    # decorado pintado: cielo de tormenta y rocas
    L.add(L.rect(L.lg((0, "#2a1e3a"), (0.45, "#6a3a4a"), (0.8, "#c87a4a"), (1, "#e8b070")), h=ys))
    L.add(L.luz(540, 900, 600, 400, "#ffc890", 0.45))
    for k in range(5):
        L.add(_nube(L, r.uniform(150, 930), r.uniform(420, 760), r.uniform(1.0, 1.7), r, c_luz="#b87a7a", c_sombra="#4a2a3a", op=0.6))
    for xp, yp, x0, x1 in ((300, 860, 60, 620), (760, 800, 420, 1020), (540, 980, 300, 800)):
        L.add(IE._pico(L, xp, yp, x0, x1, ys, r, ("#8a6a7a", "#3a2a3a", "#221624", "#c8a0a0"), luz=-1, nieve_hasta=0.0, amp=30, rocas=18))
    L.add(L.bruma(ys - 60, 160, "#e8a070", 0.4))
    # suelo de tablas
    L.add(L.rect(L.lg((0, "#7a4a22"), (0.4, "#5a3418"), (1, "#2a160a")), y=ys, h=h - ys))
    for k in range(-10, 11):
        L.add(f'<path d="M{540 + k * 60} {ys} L{540 + k * 170} {h}" stroke="#2a1608" stroke-width="3" opacity="0.6"/>'
              f'<path d="M{542 + k * 60} {ys} L{544 + k * 170} {h}" stroke="#c08850" stroke-width="1.2" opacity="0.35"/>')
    for k in range(6):
        y = ys + 30 + k * k * 18
        L.add(f'<path d="M0 {y} L{w} {y}" stroke="#2a1608" stroke-width="2" opacity="0.35"/>')
    L.add(L.brillo(540, ys + 80, 380, 90, "#fff0c8", 0.55))
    # haz del foco
    g = L.lg((0, "#fff4d8", 0.28), (1, "#fff4d8", 0))
    L.add(f'<path d="M470 -20 L610 -20 L840 {ys + 60} L240 {ys + 60} Z" fill="{g}" style="mix-blend-mode:screen"/>')
    L.add(L.polvo(80, 260, 200, 820, ys, "#fff0d0", 2.2, 0.45, sem))
    # candilejas (lámparas con pantalla) al borde del escenario
    L.add(L.rect(L.lg((0, "#1a0e06"), (1, "#000000")), y=1780, h=h - 1780))
    L.add(f'<path d="M0 1780 L{w} 1780" stroke="#c8a040" stroke-width="10"/><path d="M0 1776 L{w} 1776" stroke="#fff0b0" stroke-width="2" opacity="0.6"/>')
    for k in range(9):
        x = 60 + k * 120
        L.add(L.brillo(x, 1750, 90, 60, "#ffd890", 0.7, nucleo=0.2))
        L.add(f'<path d="M{x - 34} 1790 L{x + 34} 1790 L{x + 26} 1752 L{x - 26} 1752 Z" fill="#2a1a0c"/><path d="M{x - 26} 1752 L{x + 26} 1752" stroke="#ffe8a0" stroke-width="4"/>')
    # telón: laterales recogidos con pliegues
    def telon(x0, x1, lado):
        g = L.lg((0, "#5a0a10"), (0.3, "#b81e26"), (0.5, "#e0404a"), (0.7, "#a8141e"), (1, "#3a0408"), x1=0, y1=0, x2=1, y2=0)
        ancho = x1 - x0
        if lado < 0:
            d = f"M{x0} 0 L{x1} 0 C{x1 - 30} 500 {x1 - 120} 900 {x0 + ancho * 0.55:.0f} 1060 C{x1 - 100} 1200 {x1 - 60} 1500 {x1 - 20} 1790 L{x0} 1790 Z"
        else:
            d = f"M{x1} 0 L{x0} 0 C{x0 + 30} 500 {x0 + 120} 900 {x1 - ancho * 0.55:.0f} 1060 C{x0 + 100} 1200 {x0 + 60} 1500 {x0 + 20} 1790 L{x1} 1790 Z"
        out = [f'<path d="{d}" fill="#7a0a12"/>']
        cl = L.clip(d)
        out.append(f'<g clip-path="{cl}">')
        n = 7
        for k in range(n):
            xx = x0 + ancho * k / n
            out.append(f'<rect x="{xx:.0f}" y="0" width="{ancho / n + 1:.0f}" height="1800" fill="{g}"/>')
        out.append(f'<rect x="{x0}" y="0" width="{ancho}" height="1800" fill="{L.lg((0, "#000", 0.0), (0.6, "#000", 0.0), (1, "#000", 0.55))}"/>')
        out.append("</g>")
        cy = 1060
        cx = x0 + ancho * (0.55 if lado < 0 else 0.45)
        out.append(f'<path d="M{x0 if lado < 0 else x1} {cy - 20} Q{cx:.0f} {cy - 50} {cx + lado * -10:.0f} {cy}" stroke="#d8a838" stroke-width="12" fill="none"/>'
                   f'<circle cx="{cx:.0f}" cy="{cy + 10}" r="18" fill="#e8b840"/><path d="M{cx - 12:.0f} {cy + 20} L{cx - 18:.0f} {cy + 90} L{cx + 18:.0f} {cy + 90} L{cx + 12:.0f} {cy + 20} Z" fill="#c89428"/>')
        return "".join(out)
    L.add(telon(-20, 300, -1), telon(780, 1100, 1))
    # bambalina superior con festones y flecos
    for k in range(5):
        x0 = -40 + k * 240
        L.add(f'<path d="M{x0} 0 L{x0 + 240} 0 L{x0 + 240} 210 Q{x0 + 120} 330 {x0} 210 Z" fill="{L.lg((0, "#e0404a"), (0.6, "#a8141e"), (1, "#5a0a10"))}"/>'
              f'<path d="M{x0} 210 Q{x0 + 120} 330 {x0 + 240} 210" stroke="#d8a838" stroke-width="10" fill="none"/>')
        for j in range(16):
            t = j / 15
            xx = x0 + 240 * t
            yy = 210 + 120 * 4 * t * (1 - t) * 0.98
            L.add(f'<path d="M{xx:.0f} {yy:.0f} l0 22" stroke="#e8b840" stroke-width="5"/>')
    # embocadura dorada
    L.add(f'<path d="M0 0 L{w} 0 L{w} 90 L0 90 Z" fill="{L.lg((0, "#f6d878"), (0.5, "#c8942a"), (1, "#6a4a10"))}"/>')
    for k in range(13):
        L.add(f'<circle cx="{40 + k * 84}" cy="46" r="18" fill="{L.rgu(34 + k * 84, 40, 22, 22, (0, "#fff4c0", 1), (0.6, "#d8a030", 1), (1, "#6a4a10", 1))}"/>')
    L.add(L.oscuridad(540, 1100, 900, 1300, "#0a0408", 0.65, 0.0, 0.18))
    return {"suelo": 1460}


def bg_turbera(L, sem=2434):
    """Turbera de Dinamarca: cielo nublado claro, horizonte llano con arboleda y una casa de campo, brezo y hierba, bloques de
    turba secándose en pilas y, en el centro, la zanja de turba con agua oscura que refleja el cielo (casco en y≈1150–1420)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    yh = 900
    L.add(L.rect(L.lg((0, "#8a9cac"), (0.55, "#c8d2d6"), (1, "#eceee6")), h=yh + 20))
    L.add(L.luz(300, 400, 800, 500, "#fff8e8", 0.45))
    for k in range(5):
        L.add(_nube(L, r.uniform(0, 1080), r.uniform(240, 700), r.uniform(1.4, 2.4), r, c_luz="#f4f4f0", c_sombra="#9aa6b0", op=0.85))
    # arboleda y casa lejanas
    for _ in range(40):
        x = r.uniform(0, w)
        if 620 < x < 820:
            continue
        rr = r.uniform(18, 40)
        L.add(f'<circle cx="{x:.0f}" cy="{yh - rr * 0.8:.0f}" r="{rr:.0f}" fill="{r.choice(["#5a6a5a", "#6a7a64", "#4e5e50"])}"/>')
    L.add(f'<path d="M660 {yh} L660 {yh - 36} L720 {yh - 66} L780 {yh - 36} L780 {yh} Z" fill="#e8e0d0"/><path d="M650 {yh - 34} L720 {yh - 72} L790 {yh - 34} Z" fill="#7a5a3a"/>'
          f'<rect x="700" y="{yh - 24}" width="14" height="24" fill="#3a2a1a"/>')
    L.add(L.bruma(yh, 120, "#e8ece6", 0.6))
    # páramo
    L.add(L.rect(L.lg((0, "#8a8a5a"), (0.2, "#7a6a4a"), (1, "#3a2e1e")), y=yh, h=h - yh))
    for _ in range(420):   # brezo y hierba
        x = r.uniform(-10, w + 10)
        y = yh + 10 + (h - yh) * r.random() ** 1.6
        if 160 < x < 920 and 1240 < y < 1480:
            continue
        s = 1 + (y - yh) / 500
        c = r.choice(["#8a5a7a", "#a87a90", "#6a7a3a", "#9aa05a", "#5a4a3a"])
        L.add(f'<path d="M{x:.0f} {y:.0f} q{r.uniform(-4, 4) * s:.0f} {-8 * s:.0f} {r.uniform(-6, 6) * s:.0f} {-r.uniform(8, 18) * s:.0f}" stroke="{c}" stroke-width="{2 * s:.1f}" fill="none" stroke-linecap="round"/>')
    # pilas de turba
    for x, y, s in ((140, 1080, 0.7), (920, 1060, 0.6), (80, 1620, 1.3), (990, 1680, 1.2)):
        for k in range(3):
            for j in range(3 - k):
                bx, by = x + (j - (2 - k) / 2) * 44 * s, y - k * 22 * s
                L.add(f'<rect x="{bx - 21 * s:.0f}" y="{by - 20 * s:.0f}" width="{42 * s:.0f}" height="{20 * s:.0f}" rx="3" fill="#3a2414"/>'
                      f'<rect x="{bx - 21 * s:.0f}" y="{by - 20 * s:.0f}" width="{42 * s:.0f}" height="{5 * s:.0f}" fill="#6a4a2a"/>')
    # zanja de turba con agua
    zanja = "M150 1260 C300 1230 780 1230 930 1260 L960 1470 C780 1500 300 1500 120 1470 Z"
    L.add(f'<path d="{zanja}" fill="#2a1a0e"/>')
    agua = "M190 1300 C340 1276 740 1276 890 1300 L910 1450 C760 1474 320 1474 170 1450 Z"
    L.add(f'<path d="{agua}" fill="{L.lg((0, "#5a6a70"), (0.5, "#2a3438"), (1, "#141a1c"))}"/>')
    L.add(f'<g clip-path="{L.clip(agua)}">' + "".join(
        f'<path d="M{r.uniform(180, 700):.0f} {1310 + k * 14} l{r.uniform(80, 220):.0f} 0" stroke="#c8d2d6" stroke-width="2" opacity="{0.15 + r.random() * 0.25:.2f}"/>' for k in range(10)) + "</g>")
    L.add(f'<path d="M150 1260 C300 1230 780 1230 930 1260" stroke="#5a3a20" stroke-width="10" fill="none"/>'
          f'<path d="M150 1258 C300 1228 780 1228 930 1258" stroke="#8a9a4a" stroke-width="6" fill="none"/>')
    L.add(L.relieve(sem + 2, freq="0.01 0.03", escala=3, az=230, elev=55, op=0.3, oct=3, modo="soft-light", caja=(0, yh, w, h - yh)))
    L.add(L.oscuridad(540, 1150, 900, 1300, "#141008", 0.5, 0.0, 0.12))
    return {"suelo": 1480}


def bg_papel(L, sem=2435):
    """Papel antiguo: tono crema con fibras, manchas de humedad, bordes más oscuros y un leve doblez."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#f6ead0"), (0.5, "#f0e0c0"), (1, "#e2cca2"))))
    L.add(f'<rect width="{w}" height="{h}" filter="{L.ruido("#b08a5a", sem, 0.008, 2.0, 1.05, 3)}" opacity="0.35"/>')
    L.add(f'<rect width="{w}" height="{h}" filter="{L.ruido("#8a6a3a", sem + 1, 0.5, 2.4, 1.4, 2)}" opacity="0.25"/>')
    L.add(f'<path d="M0 980 Q540 960 1080 990" stroke="#c8ae82" stroke-width="16" opacity="0.25" fill="none" filter="url(#blur8)"/>'
          f'<path d="M0 976 Q540 956 1080 986" stroke="#fffaf0" stroke-width="3" opacity="0.5" fill="none"/>')
    L.add(L.oscuridad(540, 960, 760, 1200, "#6a4a22", 0.55, 0.0, 0.08))
    return {}


def bg_museo_vik(L, sem=2436):
    """Sala de museo en penumbra: paredes azul pizarra con paneles, vitrinas lejanas con luz cálida, un foco cenital y una
    peana de piedra oscura con su vitrina de cristal en el centro (la pieza queda sobre la peana: base en y≈1410)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    yp = 1410
    L.add(L.rect(L.lg((0, "#0c121c"), (0.5, "#18222e"), (1, "#0e141c"))))
    # paneles de la pared
    for k in range(5):
        x = -60 + k * 260
        L.add(f'<rect x="{x}" y="300" width="220" height="1100" rx="6" fill="#1c2836" opacity="0.8"/>'
              f'<rect x="{x}" y="300" width="220" height="4" fill="#4a5c70" opacity="0.5"/><rect x="{x}" y="1396" width="220" height="4" fill="#000" opacity="0.5"/>')
    L.add(f'<path d="M0 1240 L{w} 1240" stroke="#3a2a1c" stroke-width="30"/><path d="M0 1226 L{w} 1226" stroke="#8a6a4a" stroke-width="3" opacity="0.6"/>')
    # vitrinas lejanas (desenfocadas)
    for x, y in ((120, 1000), (960, 980)):
        L.add(f'<rect x="{x - 90}" y="{y - 260}" width="180" height="300" fill="#2a3442" opacity="0.6" filter="url(#blur8)"/>'
              f'<rect x="{x - 110}" y="{y + 40}" width="220" height="330" fill="#121820" filter="url(#blur8)"/>')
        L.add(L.brillo(x, y - 110, 110, 150, "#ffd8a0", 0.35, nucleo=0.2))
    for _ in range(18):
        x, y, rr = r.uniform(0, w), r.uniform(300, 1200), r.uniform(10, 34)
        L.add(L.brillo(x, y, rr, rr, r.choice(["#ffcf8a", "#8ab8e8", "#ffe2b0"]), r.uniform(0.08, 0.2), nucleo=0.6))
    # suelo
    L.add(L.rect(L.lg((0, "#1a1410"), (1, "#060504")), y=1600, h=h - 1600))
    L.add(L.brillo(540, 1620, 520, 60, "#ffd8a0", 0.25))
    # cono de luz del foco
    g = L.lg((0, "#fff0d0", 0.3), (1, "#fff0d0", 0.02))
    L.add(f'<path d="M470 -20 L610 -20 L900 {yp} L180 {yp} Z" fill="{g}" style="mix-blend-mode:screen"/>')
    L.add(L.polvo(70, 220, 120, 860, yp, "#fff0d0", 2.0, 0.5, sem))
    # peana
    L.add(f'<path d="M210 {yp} L870 {yp} L870 1700 L210 1700 Z" fill="{L.lg((0, "#3a3430"), (0.1, "#2a2420"), (1, "#100c0a"), x1=0, y1=0, x2=0, y2=1)}"/>'
          f'<path d="M190 {yp - 26} L890 {yp - 26} L890 {yp} L190 {yp} Z" fill="{L.lg((0, "#6a5e54"), (1, "#2a2420"))}"/>'
          f'<path d="M190 {yp - 26} L890 {yp - 26}" stroke="#c8b8a0" stroke-width="3" opacity="0.6"/>')
    L.add(L.textura([f"M210 {yp} L870 {yp} L870 1700 L210 1700 Z"], sem + 2, "#000000", "#8a7a6a", 0.02, 0.8))
    L.add(f'<rect x="460" y="1500" width="160" height="60" rx="4" fill="#c8b48a" opacity="0.85"/><rect x="470" y="1510" width="140" height="40" rx="2" fill="none" stroke="#6a5a3a" stroke-width="2" opacity="0.5"/>')
    L.add(L.brillo(540, yp - 20, 360, 40, "#ffe8c0", 0.55))
    # vitrina de cristal
    L.add(f'<path d="M190 520 L890 520 L890 {yp - 26} L190 {yp - 26} Z" fill="#a8c8e8" opacity="0.05"/>'
          f'<path d="M190 520 L890 520 L890 {yp - 26} L190 {yp - 26} Z" fill="none" stroke="#cfe6ff" stroke-width="3" opacity="0.4"/>'
          f'<path d="M240 560 L330 560 L230 900 L190 900 Z" fill="#ffffff" opacity="0.06"/>'
          f'<path d="M830 640 L870 640 L870 1100 L740 1300 Z" fill="#ffffff" opacity="0.04"/>'
          f'<path d="M196 530 L196 {yp - 30}" stroke="#ffffff" stroke-width="2" opacity="0.35"/>')
    L.add(L.oscuridad(540, 1000, 760, 1150, "#020306", 0.75, 0.0, 0.2))
    return {"suelo": yp}


def _fondo(fn, nombre, sem, dirsvg, **k):
    L = IE.Lienzo(nombre, 1080, 1920, sem)
    fn(L, **k)
    L.guardar(dirsvg, nombre)
    return _a(nombre)


# =========================================================================== generar
def generar(dirsvg):
    os.makedirs(dirsvg, exist_ok=True)
    ilus.OUT = dirsvg
    NOMBRES.clear()
    casco_cuernos(); casco_cuernos("casco_alas", alas=True); casco_cuernos("casco_sin", cuernos=False)
    cuerno(); cuerno("cuerno_d", espejo=True)
    casco_gjermundbu(); casco_vekso()
    vikingo(); vikingo("vikingo_cuernos", "cuernos"); cantante_alas()
    arqueologo("arqueologo_a", "a"); arqueologo("arqueologo_b", "b"); arqueologo("arqueologo_sorpresa", "b", "sorpresa")
    pala(); drakkar_c(); boceto(); lapiz()
    _fondo(bg_fiordo, "bg_fiordo", 2431, dirsvg)
    _fondo(bg_fiordo, "bg_fiordo_noche", 2437, dirsvg, noche=True)
    _fondo(bg_excavacion, "bg_excavacion", 2432, dirsvg)
    _fondo(bg_teatro, "bg_teatro", 2433, dirsvg)
    _fondo(bg_turbera, "bg_turbera", 2434, dirsvg)
    _fondo(bg_papel, "bg_papel", 2435, dirsvg)
    _fondo(bg_museo_vik, "bg_museo_vik", 2436, dirsvg)
    ilus.OUT = dirsvg
    return list(NOMBRES)


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
