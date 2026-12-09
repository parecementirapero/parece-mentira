"""Ilustraciones del vídeo 01 («Los hipopótamos no nadan») del lote 2026-11-20-manana, redibujadas con el ESTILO DEL VÍDEO LARGO
(luz principal, degradados de volumen, luz de borde, sombra de contacto, grano y fondos por capas).
Mismos nombres, lienzos y composición que `ilus_1120m.py`, para que `gen_01.py` las coloque igual.
Uso: python3 ilus_1120m_v01.py DIR_SVG"""
import math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_escenarios import suave, linea_ruido, _nube  # noqa: E402
from ilus_personajes import Lz, mat, oscuro, F, sombra_suelo, tubo, forma, pliegue, mix  # noqa: E402

SOL = dict(luz=(-0.6, -0.8), rim="#ffe2bc")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


_guardar_lz = Lz.guardar


def _guardar(z, textura=True):
    """Lz.guardar con un rectángulo invisible del tamaño del lienzo: así la región del filtro de textura
    (objectBoundingBox) cubre también los trazos gruesos que sobresalen (si no, rsvg los recorta)."""
    z.b.insert(0, f'<rect width="{z.w}" height="{z.h}" fill="#000000" opacity="0"/>')
    _guardar_lz(z, textura)


Lz.guardar = _guardar


def borde_luz(z, d, color, p_osc, p_luz, w=14, op=0.85):
    """Luz de borde (rim) dentro de la forma `d`: trazo grueso recortado que solo se ve en el lado de `p_luz`."""
    cl = z.clip(d)
    g = z.lin(p_osc, p_luz, [(0, color, 0), (0.6, color, 0), (1, color, op)])
    z(f'<g clip-path="{cl}"><path d="{d}" fill="none" stroke="{g}" stroke-width="{w}"/></g>')


# =========================================================================== HIPOPÓTAMO (1100×620, mira a la derecha)
PIEL = mat("#7a6470", "#b89aa2", "#3a2834")
PANZA = "#c98e94"
ROSA = "#d99aa0"

CUERPO = ("M178 300 C176 200 300 150 462 148 C592 146 690 160 772 192 C806 262 808 362 782 432 "
          "C700 472 600 484 500 484 C380 486 262 472 206 442 C172 412 174 360 178 300 Z")
CABEZA = ("M722 206 C760 180 818 172 866 186 C902 194 934 214 966 220 C1008 222 1042 246 1046 292 "
          "C1050 336 1040 374 1010 396 C980 418 922 420 882 412 C850 440 800 452 762 446 C732 400 716 300 722 206 Z")
JOROBA_OJO = (874, 206)


def _patas(salto):
    """(arriba, pie, radio_arriba, radio_pie, lejos)"""
    if not salto:
        return [((268, 410), (276, 548), 44, 36, True), ((716, 410), (724, 548), 44, 36, True),
                ((360, 420), (356, 570), 50, 40, False), ((800, 420), (806, 570), 52, 42, False)]
    return [((270, 410), (206, 520), 44, 36, True), ((720, 410), (796, 520), 44, 36, True),
            ((362, 425), (280, 545), 50, 40, False), ((800, 420), (884, 522), 52, 42, False)]


def _pata(z, A, B, r1, r2, lejos):
    m = oscuro(PIEL, 0.32) if lejos else PIEL
    tubo(z, A, B, r1, r2, m, bul=0.12, tb=0.35)
    # pie: almohadilla ancha con uñas claras
    dx, dy = B[0] - A[0], B[1] - A[1]
    ang = math.degrees(math.atan2(dx, dy))
    pie = m["s"] if lejos else mix(PIEL["s"], PIEL["b"], 0.4)
    una = "#a89088" if lejos else "#e6d2c2"
    z(f'<g transform="rotate({F(-ang)} {F(B[0])} {F(B[1])})">'
      f'<ellipse cx="{F(B[0])}" cy="{F(B[1] + 4)}" rx="{F(r2 * 1.18)}" ry="{F(r2 * 0.42)}" fill="{pie}"/>')
    for k in (-0.62, 0, 0.62):
        z(f'<ellipse cx="{F(B[0] + k * r2 + r2 * 0.15)}" cy="{F(B[1] + 6)}" rx="{F(r2 * 0.26)}" ry="{F(r2 * 0.2)}" fill="{una}"/>'
          f'<ellipse cx="{F(B[0] + k * r2 + r2 * 0.1)}" cy="{F(B[1] + 3)}" rx="{F(r2 * 0.12)}" ry="{F(r2 * 0.07)}" fill="#ffffff" opacity="0.5"/>')
    z('</g>')


def hipo(n="hipo", salto=False, ojo_cerrado=False):
    """Hipopótamo de perfil, mira a la derecha. Patas abajo (pies en y≈575 de 620), o en el aire si `salto`."""
    w, h = 1100, 620
    z = Lz(n, w, h, **SOL)
    if not salto:
        sombra_suelo(z, 560, 586, 440, 30, op=0.5)
    patas = _patas(salto)
    for A, B, r1, r2, lj in sorted(patas, key=lambda p: not p[4]):  # todas por detrás del cuerpo: el muslo las tapa
        _pata(z, A, B, r1, r2, lj)
    # cola
    z(f'<path d="M184 300 C150 304 132 330 138 366" stroke="{PIEL["s"]}" stroke-width="12" fill="none" stroke-linecap="round"/>'
      f'<path d="M136 362 l-8 18 M140 364 l2 20 M134 360 l-14 12" stroke="{PIEL["s"]}" stroke-width="4" stroke-linecap="round"/>')
    # cuerpo y cabeza con el MISMO degradado (sin costura entre ellos)
    g = z.lin((0, 150), (0, 490), [(0, PIEL["l"]), (0.3, PIEL["b"]), (0.72, mix(PIEL["b"], PIEL["s"], 0.6)), (0.9, PIEL["s"]), (1, z.rimc(PIEL))])
    z(f'<path d="{CUERPO}" fill="{g}"/><path d="{CABEZA}" fill="{g}"/>')
    cl = z.clip(CUERPO)
    z(f'<g clip-path="{cl}">',
      f'<ellipse cx="480" cy="478" rx="330" ry="70" fill="{z.rad((480, 478), 330, [(0, PANZA, 0.8), (0.6, PANZA, 0.4), (1, PANZA, 0)])}"/>',
      f'<ellipse cx="400" cy="220" rx="300" ry="100" fill="{z.rad((380, 210), 300, [(0, "#f4dcd4", 0.45), (1, "#f4dcd4", 0)])}"/>',
      f'<rect x="150" y="140" width="140" height="360" fill="{z.lin((170, 0), (290, 0), [(0, "#1a0c14", 0.3), (1, "#1a0c14", 0)])}"/>')
    r = random.Random(5)
    for _ in range(22):
        x, y = r.uniform(200, 760), r.uniform(190, 440)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(14, 40))}" ry="{F(r.uniform(6, 16))}" fill="#2a1a24" opacity="{r.uniform(0.05, 0.12):.2f}"/>')
    for _ in range(70):
        x, y = r.uniform(200, 780), r.uniform(170, 470)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(1.2, 2.6))}" fill="#2a1a24" opacity="0.25"/>')
    # contorno de muslo y hombro (las patas cercanas nacen de ahí)
    pliegue(z, "M392 318 C420 340 428 392 410 444", PIEL, 5, 0.3)
    # sombra que la cabeza proyecta sobre el cuello
    z(f'<ellipse cx="730" cy="320" rx="60" ry="150" fill="{z.rad((730, 320), 150, [(0, "#1a0c14", 0.35), (1, "#1a0c14", 0)])}" transform="translate(730 320) scale(0.4 1) translate(-730 -320)"/>')
    z(f'<ellipse cx="370" cy="380" rx="70" ry="60" fill="{z.rad((360, 360), 80, [(0, "#f4dcd4", 0.18), (1, "#f4dcd4", 0)])}"/>')
    z('</g>')
    borde_luz(z, CUERPO, "#ffe2bc", (380, 200), (560, 500), 16, 0.7)
    # brillo húmedo en el lomo
    z('<path d="M260 205 C330 168 430 156 540 160" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.28" stroke-linecap="round"/>'
      '<path d="M300 196 C360 176 420 170 470 170" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.45" stroke-linecap="round"/>')
    # cabeza: se repinta encima para tapar el borde del pecho y los detalles del cuerpo
    z(f'<path d="{CABEZA}" fill="{g}"/>')
    clc = z.clip(CABEZA)
    z(f'<g clip-path="{clc}">',
      f'<ellipse cx="990" cy="400" rx="110" ry="40" fill="{z.rad((990, 400), 110, [(0, ROSA, 0.7), (1, ROSA, 0)])}"/>',
      f'<ellipse cx="850" cy="425" rx="100" ry="30" fill="{z.rad((850, 425), 100, [(0, PANZA, 0.6), (1, PANZA, 0)])}"/>',
      f'<ellipse cx="970" cy="250" rx="90" ry="40" fill="{z.rad((970, 250), 90, [(0, "#f4dcd4", 0.45), (1, "#f4dcd4", 0)])}"/>',
      f'<ellipse cx="1000" cy="320" rx="70" ry="90" fill="{z.rad((1000, 320), 90, [(0, "#000000", 0), (0.6, "#000000", 0), (1, "#1a0c14", 0.0)])}"/>')
    z(f'<rect x="700" y="150" width="90" height="320" fill="{z.lin((720, 0), (790, 0), [(0, "#2a1a24", 0.18), (1, "#2a1a24", 0)])}"/>')
    pliegue(z, "M790 236 C772 300 774 370 796 440", PIEL, 4, 0.25)
    for _ in range(26):  # poros de los bigotes del hocico
        x, y = r.uniform(960, 1036), r.uniform(270, 340)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="2.2" fill="#2a1a24" opacity="0.45"/>')
    z('</g>')
    z(f'<g clip-path="{z.clip("M850 0 L1100 0 L1100 620 L850 620 Z")}">')
    borde_luz(z, CABEZA, "#ffe2bc", (860, 200), (1000, 420), 14, 0.75)
    z('</g>')
    # boca: comisura larga con labio rosado
    z('<path d="M1040 342 C1006 368 950 378 888 372 C876 370 868 362 866 352" stroke="#2a1620" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.85"/>'
      '<path d="M1036 350 C1000 378 948 386 892 380" stroke="#e8a8ae" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.6"/>')
    # orificios nasales sobre el hocico (con abultamiento)
    for x, y, s in ((988, 228, 1.0), (1016, 242, 0.85)):
        z(f'<ellipse cx="{F(x)}" cy="{F(y + 4)}" rx="{F(26 * s)}" ry="{F(14 * s)}" fill="{z.rad((x - 6, y - 4), 30 * s, [(0, PIEL["l"]), (1, PIEL["b"])])}"/>'
          f'<path d="M{F(x - 13 * s)} {F(y + 2)} Q{F(x)} {F(y - 7 * s)} {F(x + 13 * s)} {F(y + 3)}" stroke="#1a0c14" stroke-width="{F(6 * s)}" fill="none" stroke-linecap="round"/>')
    # orejas (pequeñas y redondeadas, interior rosado)
    for x, y, s, lejos in ((790, 186, 0.85, True), (812, 180, 1.0, False)):
        m = oscuro(PIEL, 0.3) if lejos else PIEL
        d = f"M{F(x - 16 * s)} {F(y + 10)} C{F(x - 22 * s)} {F(y - 30 * s)} {F(x + 2 * s)} {F(y - 48 * s)} {F(x + 16 * s)} {F(y - 30 * s)} C{F(x + 22 * s)} {F(y - 14 * s)} {F(x + 14 * s)} {F(y + 4)} {F(x + 8 * s)} {F(y + 12)} Z"
        forma(z, d, m, (x - 20, y - 40), (x + 20, y + 10))
        if not lejos:
            z(f'<path d="M{F(x - 8)} {F(y + 2)} C{F(x - 12)} {F(y - 22)} {F(x)} {F(y - 36)} {F(x + 8)} {F(y - 24)} C{F(x + 10)} {F(y - 12)} {F(x + 6)} {F(y)} {F(x + 2)} {F(y + 4)} Z" fill="{ROSA}" opacity="0.85"/>')
    # joroba del ojo
    ox, oy = JOROBA_OJO
    dj = f"M{ox - 40} {oy + 18} C{ox - 36} {oy - 18} {ox - 10} {oy - 30} {ox + 12} {oy - 26} C{ox + 34} {oy - 20} {ox + 44} {oy} {ox + 40} {oy + 20} Z"
    z(f'<path d="{dj}" fill="{g}"/><ellipse cx="{ox - 8}" cy="{oy - 16}" rx="30" ry="12" fill="{z.rad((ox - 8, oy - 16), 30, [(0, "#f4dcd4", 0.45), (1, "#f4dcd4", 0)])}"/>')
    if ojo_cerrado:
        z(f'<path d="M{ox - 20} {oy - 2} Q{ox} {oy - 14} {ox + 20} {oy - 2} Q{ox} {oy + 8} {ox - 20} {oy - 2} Z" fill="{PIEL["l"]}"/>'
          f'<path d="M{ox - 20} {oy - 1} Q{ox} {oy + 10} {ox + 20} {oy - 1}" stroke="#1a0c14" stroke-width="5" fill="none" stroke-linecap="round"/>'
          f'<path d="M{ox - 16} {oy + 6} Q{ox} {oy + 14} {ox + 16} {oy + 6}" stroke="{ROSA}" stroke-width="3" fill="none" opacity="0.7"/>')
    else:
        z(f'<ellipse cx="{ox}" cy="{oy}" rx="19" ry="14" fill="{ROSA}"/>'
          f'<ellipse cx="{ox + 1}" cy="{oy + 1}" rx="15" ry="11" fill="{z.rad((ox - 3, oy - 3), 16, [(0, "#6a3a1e"), (0.6, "#3a1e10"), (1, "#140806")])}"/>'
          f'<ellipse cx="{ox + 2}" cy="{oy + 1}" rx="6" ry="8" fill="#0a0404"/>'
          f'<circle cx="{ox - 4}" cy="{oy - 4}" r="4" fill="#ffffff" opacity="0.95"/><circle cx="{ox + 6}" cy="{oy + 5}" r="1.8" fill="#ffffff" opacity="0.6"/>'
          f'<path d="M{ox - 21} {oy - 4} Q{ox} {oy - 20} {ox + 21} {oy - 4}" stroke="{PIEL["s"]}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


# =========================================================================== CABEZA ASOMANDO (1000×700, agua en y≈432)
AGUA_DIA = ("#5fb0c0", "#2f7f96", "#134a5e", "#082a38")


def hipo_cabeza(n="hipo_cabeza", cerrado=False):
    w, h = 1000, 700
    z = Lz(n, w, h, **SOL)
    yA = 432
    CAB = "M120 470 C118 330 240 238 400 230 C540 224 640 248 724 268 C830 284 906 336 904 430 L904 470 Z"
    # parte sumergida, vista a través del agua (se pinta luego tapada por el agua translúcida)
    gc = z.lin((0, 226), (0, 470), [(0, PIEL["l"]), (0.35, PIEL["b"]), (0.85, mix(PIEL["b"], PIEL["s"], 0.6)), (1, PIEL["s"])])
    z(f'<path d="{CAB}" fill="{gc}"/>')
    cl = z.clip(CAB)
    r = random.Random(31)
    z(f'<g clip-path="{cl}">',
      f'<ellipse cx="420" cy="270" rx="300" ry="80" fill="{z.rad((420, 260), 300, [(0, "#f4dcd4", 0.4), (1, "#f4dcd4", 0)])}"/>',
      f'<ellipse cx="840" cy="420" rx="120" ry="40" fill="{z.rad((840, 420), 120, [(0, ROSA, 0.5), (1, ROSA, 0)])}"/>',
      f'<rect x="110" y="220" width="160" height="260" fill="{z.lin((116, 0), (270, 0), [(0, "#1a0c14", 0.3), (1, "#1a0c14", 0)])}"/>')
    for _ in range(18):
        x, y = r.uniform(150, 880), r.uniform(250, 430)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(12, 36))}" ry="{F(r.uniform(5, 12))}" fill="#2a1a24" opacity="{r.uniform(0.05, 0.12):.2f}"/>')
    for _ in range(60):
        z(f'<circle cx="{F(r.uniform(140, 900))}" cy="{F(r.uniform(240, 440))}" r="{F(r.uniform(1.2, 2.6))}" fill="#2a1a24" opacity="0.25"/>')
    for k in range(3):  # arrugas entre ojos y hocico
        x = 600 + k * 26
        pliegue(z, f"M{x} {256 + k * 3} C{x + 10} {300} {x + 6} {360} {x - 6} {430}", PIEL, 4, 0.4)
    z('</g>')
    borde_luz(z, CAB, "#ffe2bc", (420, 240), (880, 430), 16, 0.75)
    z('<path d="M180 330 C240 270 330 246 440 240" stroke="#ffffff" stroke-width="9" fill="none" opacity="0.3" stroke-linecap="round"/>'
      '<path d="M640 262 C700 268 760 280 810 300" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.3" stroke-linecap="round"/>')
    # orejas
    if cerrado:
        for x, y, s, lj in ((248, 262, 0.85, True), (318, 246, 1.0, False)):
            m = oscuro(PIEL, 0.3) if lj else PIEL
            d = f"M{F(x - 30 * s)} {F(y + 10)} C{F(x - 34 * s)} {F(y - 8 * s)} {F(x - 8 * s)} {F(y - 18 * s)} {F(x + 26 * s)} {F(y - 6 * s)} C{F(x + 30 * s)} {F(y)} {F(x + 22 * s)} {F(y + 10)} {F(x + 10 * s)} {F(y + 12)} Z"
            forma(z, d, m, (x - 20, y - 20), (x + 20, y + 12))
            z(f'<path d="M{F(x - 24 * s)} {F(y + 4)} C{F(x - 10 * s)} {F(y - 6 * s)} {F(x + 10 * s)} {F(y - 6 * s)} {F(x + 22 * s)} {F(y + 2)}" stroke="#2a1620" stroke-width="3" fill="none" opacity="0.6"/>')
    else:
        for x, y, s, lj in ((250, 262, 0.85, True), (322, 246, 1.0, False)):
            m = oscuro(PIEL, 0.3) if lj else PIEL
            d = (f"M{F(x - 24 * s)} {F(y + 14)} C{F(x - 34 * s)} {F(y - 50 * s)} {F(x - 4 * s)} {F(y - 92 * s)} {F(x + 18 * s)} {F(y - 70 * s)} "
                 f"C{F(x + 34 * s)} {F(y - 46 * s)} {F(x + 22 * s)} {F(y - 6 * s)} {F(x + 12 * s)} {F(y + 16)} Z")
            forma(z, d, m, (x - 30, y - 80), (x + 24, y + 10))
            z(f'<path d="M{F(x - 12 * s)} {F(y + 4)} C{F(x - 20 * s)} {F(y - 40 * s)} {F(x - 2 * s)} {F(y - 74 * s)} {F(x + 10 * s)} {F(y - 58 * s)} '
              f'C{F(x + 18 * s)} {F(y - 40 * s)} {F(x + 10 * s)} {F(y - 8 * s)} {F(x + 4 * s)} {F(y + 6)} Z" fill="{ROSA if not lj else mix(ROSA, "#3a2834", 0.3)}" opacity="0.9"/>')
    # ojos sobre jorobas
    for x, s in ((416, 1.0), (520, 0.92)):
        y = 258
        dj = f"M{F(x - 52 * s)} {F(y + 30)} C{F(x - 50 * s)} {F(y - 30 * s)} {F(x - 14 * s)} {F(y - 44 * s)} {F(x + 10 * s)} {F(y - 40 * s)} C{F(x + 44 * s)} {F(y - 32 * s)} {F(x + 56 * s)} {F(y)} {F(x + 52 * s)} {F(y + 30)} Z"
        z(f'<path d="{dj}" fill="{gc}"/><ellipse cx="{F(x - 8 * s)}" cy="{F(y - 26 * s)}" rx="{F(34 * s)}" ry="{F(12 * s)}" fill="{z.rad((x - 8 * s, y - 26 * s), 34 * s, [(0, "#f4dcd4", 0.5), (1, "#f4dcd4", 0)])}"/>')
        if cerrado:
            z(f'<path d="M{F(x - 24 * s)} {y - 2} Q{x} {F(y - 16 * s)} {F(x + 24 * s)} {y - 2} Q{x} {F(y + 10 * s)} {F(x - 24 * s)} {y - 2} Z" fill="{PIEL["l"]}"/>'
              f'<path d="M{F(x - 24 * s)} {y - 1} Q{x} {F(y + 12 * s)} {F(x + 24 * s)} {y - 1}" stroke="#1a0c14" stroke-width="6" fill="none" stroke-linecap="round"/>'
              f'<path d="M{F(x - 18 * s)} {y + 8} Q{x} {F(y + 18 * s)} {F(x + 18 * s)} {y + 8}" stroke="{ROSA}" stroke-width="3" fill="none" opacity="0.7"/>')
        else:
            z(f'<ellipse cx="{x}" cy="{y}" rx="{F(24 * s)}" ry="{F(18 * s)}" fill="{ROSA}"/>'
              f'<ellipse cx="{x + 2}" cy="{y + 1}" rx="{F(19 * s)}" ry="{F(15 * s)}" fill="{z.rad((x - 4, y - 4), 20, [(0, "#6a3a1e"), (0.6, "#3a1e10"), (1, "#140806")])}"/>'
              f'<ellipse cx="{x + 3}" cy="{y + 1}" rx="{F(8 * s)}" ry="{F(11 * s)}" fill="#0a0404"/>'
              f'<circle cx="{x - 5}" cy="{y - 6}" r="{F(5.5 * s)}" fill="#ffffff"/><circle cx="{x + 8}" cy="{y + 6}" r="2.2" fill="#ffffff" opacity="0.6"/>'
              f'<path d="M{F(x - 27 * s)} {y - 5} Q{x} {F(y - 26 * s)} {F(x + 27 * s)} {y - 5}" stroke="{PIEL["s"]}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    # orificios nasales sobre el hocico
    for x in (780, 850):
        y = 298
        z(f'<path d="M{x - 42} {y + 26} C{x - 40} {y - 10} {x - 20} {y - 22} {x} {y - 22} C{x + 20} {y - 22} {x + 40} {y - 10} {x + 42} {y + 26} Z" fill="{gc}"/>'
          f'<ellipse cx="{x - 6}" cy="{y - 12}" rx="26" ry="8" fill="{z.rad((x - 6, y - 12), 26, [(0, "#f4dcd4", 0.5), (1, "#f4dcd4", 0)])}"/>')
        if cerrado:
            z(f'<path d="M{x - 20} {y - 1} Q{x} {y - 6} {x + 20} {y - 1}" stroke="#1a0c14" stroke-width="6" fill="none" stroke-linecap="round"/>'
              f'<path d="M{x - 18} {y + 5} Q{x} {y + 1} {x + 18} {y + 5}" stroke="{PIEL["l"]}" stroke-width="3" fill="none" opacity="0.7"/>')
        else:
            z(f'<path d="M{x - 16} {y + 2} Q{x - 4} {y - 12} {x + 16} {y - 4} Q{x + 6} {y + 10} {x - 16} {y + 2} Z" fill="#1a0c14"/>'
              f'<path d="M{x - 18} {y + 6} Q{x} {y + 14} {x + 18} {y + 2}" stroke="{PIEL["l"]}" stroke-width="3" fill="none" opacity="0.6"/>')
    # gotas que escurren por la cabeza
    for x, y in ((300, 330), (470, 360), (660, 320), (720, 390), (200, 380), (560, 400)):
        z(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="7" fill="#e8fbff" opacity="0.55"/><circle cx="{x - 1.5}" cy="{y - 2.5}" r="1.8" fill="#ffffff"/>')
    # agua por delante: superficie con reflejo, parte sumergida intuida, ondas alrededor
    ag = z.lin((0, yA), (0, h), [(0, AGUA_DIA[0], 0.96), (0.15, AGUA_DIA[1], 0.97), (0.6, AGUA_DIA[2], 0.99), (1, AGUA_DIA[3])])
    z(f'<rect x="0" y="{yA}" width="{w}" height="{h - yA}" fill="{ag}"/>')
    # reflejo oscuro y ondulado de la cabeza
    for k in range(9):
        y = yA + 8 + k * 16
        ancho = 780 - k * 60
        z(f'<path d="M{F(510 - ancho / 2 + (k % 2) * 14)} {y} l{F(ancho)} 0" stroke="#2a1a2a" stroke-width="{F(10 - k * 0.8)}" opacity="{0.38 - k * 0.035:.2f}" stroke-linecap="round"/>')
    # sombra del cuerpo bajo el agua
    z(f'<ellipse cx="520" cy="{yA + 120}" rx="430" ry="110" fill="{z.rad((520, yA + 120), 430, [(0, "#06202a", 0.55), (1, "#06202a", 0)])}"/>')
    # línea de contacto: espuma y anillo de ondas
    z(f'<path d="M110 {yA} Q130 {yA - 10} 160 {yA - 2} L870 {yA - 2} Q900 {yA - 10} 914 {yA}" stroke="#f4fdff" stroke-width="7" fill="none" opacity="0.85" stroke-linecap="round"/>')
    for k, (rx, ry, op) in enumerate(((470, 22, 0.55), (530, 34, 0.38), (600, 48, 0.24))):
        z(f'<path d="M{510 - rx} {yA + 6 + k * 4} A{rx} {ry} 0 0 0 {510 + rx} {yA + 6 + k * 4}" stroke="#e8fbff" stroke-width="{4 - k}" fill="none" opacity="{op}"/>')
    rr = random.Random(32)
    for _ in range(26):
        y = rr.uniform(yA + 40, h - 20)
        x = rr.uniform(0, w)
        z(f'<path d="M{F(x)} {F(y)} l{F(rr.uniform(40, 130) * (0.5 + (y - yA) / 300))} 0" stroke="#bfeef8" stroke-width="{F(2 + (y - yA) / 120)}" opacity="{rr.uniform(0.15, 0.4):.2f}" stroke-linecap="round"/>')
    # cielo reflejado (brillo cálido a la derecha)
    z(f'<ellipse cx="850" cy="{yA + 60}" rx="200" ry="40" fill="{z.rad((850, yA + 60), 200, [(0, "#fff4c0", 0.35), (1, "#fff4c0", 0)])}"/>')
    z.guardar()
    return _a(n)


# =========================================================================== GOTAS (300×400)
GOTA = "M150 20 C230 150 270 230 270 280 C270 350 215 390 150 390 C85 390 30 350 30 280 C30 230 70 150 150 20 Z"


def gota(n, cl, cm, cs, op=1.0, rim="#ffffff"):
    z = Lz(n, 300, 400, luz=(-0.6, -0.8), rim=rim)
    z(f'<path d="{GOTA}" fill="{z.rad((118, 250), 190, [(0, cl, op), (0.45, cm, op), (0.85, cs, op), (1, cs, op)], foco=(110, 230))}"/>')
    cp = z.clip(GOTA)
    z(f'<g clip-path="{cp}">',
      f'<ellipse cx="172" cy="350" rx="90" ry="40" fill="{z.rad((172, 352), 90, [(0, cl, 0.85), (1, cl, 0)])}"/>',
      f'<path d="{GOTA}" fill="none" stroke="{cs}" stroke-width="14" opacity="0.6"/>', '</g>')
    borde_luz(z, GOTA, rim, (100, 160), (240, 360), 10, 0.75)
    z('<path d="M98 222 C78 260 74 300 86 334" stroke="#ffffff" stroke-width="22" fill="none" opacity="0.55" stroke-linecap="round"/>'
      '<ellipse cx="104" cy="200" rx="13" ry="22" fill="#ffffff" opacity="0.9" transform="rotate(24 104 200)"/>'
      '<circle cx="200" cy="330" r="7" fill="#ffffff" opacity="0.7"/>'
      f'<path d="{GOTA}" fill="none" stroke="{mix(cs, "#000000", 0.4)}" stroke-width="2" opacity="0.6"/>')
    z.guardar(textura=False)
    return _a(n)


# =========================================================================== CREMA SOLAR (400×820, tapón abajo)
def crema_solar(n="crema_solar"):
    z = Lz(n, 400, 820, **SOL)
    sombra_suelo(z, 205, 798, 120, 14, op=0.5)
    cuerpo = "M80 124 L320 124 C318 300 310 520 300 702 L100 702 C90 520 82 300 80 124 Z"
    bl = mat("#f6efe0", "#ffffff", "#bfae92")
    tap = mat("#e2603a", "#ff9a6a", "#8a2a14")
    # tapón
    tp = "M134 696 L266 696 L270 784 Q270 800 254 800 L146 800 Q130 800 130 784 Z"
    forma(z, tp, tap, (140, 700), (270, 800))
    for k in range(9):
        x = 146 + k * 14
        z(f'<path d="M{x} 712 L{x} 790" stroke="{tap["s"]}" stroke-width="3" opacity="0.45"/>')
    z('<path d="M150 704 L150 790" stroke="#ffffff" stroke-width="7" opacity="0.4" stroke-linecap="round"/>')
    # tubo
    forma(z, cuerpo, bl, (110, 0), (320, 0))
    cp = z.clip(cuerpo)
    nar = z.lin((0, 470), (0, 702), [(0, "#ffb347"), (1, "#e8642c")])
    z(f'<g clip-path="{cp}">',
      f'<path d="M60 520 C150 480 250 560 340 500 L340 720 L60 720 Z" fill="{nar}"/>',
      f'<path d="M60 560 C150 520 250 600 340 540" stroke="#fff4d8" stroke-width="10" fill="none" opacity="0.7"/>',
      f'<rect x="60" y="100" width="280" height="640" fill="{z.lin((80, 0), (320, 0), [(0, "#ffffff", 0.0), (0.12, "#ffffff", 0.35), (0.25, "#ffffff", 0), (0.7, "#000000", 0), (1, "#2a1a10", 0.35)])}"/>',
      '</g>')
    borde_luz(z, cuerpo, "#ffe2bc", (120, 300), (320, 600), 12, 0.6)
    # sol dibujado
    cx, cy = 200, 330
    z(f'<circle cx="{cx}" cy="{cy}" r="96" fill="{z.rad((cx, cy), 96, [(0, "#ffd24a", 0.5), (1, "#ffd24a", 0)])}"/>')
    for k in range(12):
        a = k * math.pi / 6
        z(f'<path d="M{F(cx + 64 * math.cos(a))} {F(cy + 64 * math.sin(a))} L{F(cx + 88 * math.cos(a))} {F(cy + 88 * math.sin(a))}" stroke="#ffa81e" stroke-width="10" stroke-linecap="round"/>')
    z(f'<circle cx="{cx}" cy="{cy}" r="50" fill="{z.rad((cx - 15, cy - 15), 60, [(0, "#fff2a0"), (0.6, "#ffc21e"), (1, "#f08a10")])}"/>',
      f'<circle cx="{cx - 16}" cy="{cy - 16}" r="12" fill="#ffffff" opacity="0.6"/>')
    # cierre engarzado arriba
    cr = "M62 96 L338 96 L334 148 L66 148 Z"
    forma(z, cr, bl, (90, 96), (330, 148))
    for k in range(18):
        x = 74 + k * 15
        z(f'<path d="M{x} 102 L{x} 142" stroke="{bl["s"]}" stroke-width="3" opacity="0.55"/>')
    z('<path d="M66 146 L334 146" stroke="#8a7a60" stroke-width="3" opacity="0.6"/>'
      '<path d="M112 170 C108 330 112 520 122 680" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.55" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


# =========================================================================== BACTERIA (500×260)
def bacteria(n="bacteria", col="#7dff3a", base="#4fc22a", osc="#164a0c"):
    z = Lz(n, 500, 260, luz=(-0.6, -0.8), rim=mix(col, "#ffffff", 0.5))
    r = random.Random(41 if "2" not in n else 42)
    caps = "M110 62 L390 62 A68 68 0 0 1 390 198 L110 198 A68 68 0 0 1 110 62 Z"
    # halo
    z(f'<ellipse cx="250" cy="130" rx="250" ry="128" fill="{z.rad((250, 130), 250, [(0, col, 0.35), (0.6, col, 0.12), (1, col, 0)])}"/>')
    # pelillos (pili) y flagelos, por detrás
    for k in range(26):
        t = k / 26
        if t < 0.5:
            x = 80 + t * 2 * 340
            y0, sgn = 64 if k % 2 else 196, -1 if k % 2 else 1
        else:
            continue
        L_ = r.uniform(26, 46)
        z(f'<path d="M{F(x)} {y0} q{F(r.uniform(-10, 10))} {F(sgn * L_ * 0.5)} {F(r.uniform(-8, 8))} {F(sgn * L_)}" stroke="{mix(col, osc, 0.3)}" stroke-width="3" fill="none" stroke-linecap="round" opacity="0.8"/>')
    z(f'<path d="M448 130 C470 110 478 150 492 128" stroke="{mix(col, osc, 0.2)}" stroke-width="5" fill="none" stroke-linecap="round"/>'
      f'<path d="M444 150 C466 168 480 140 496 166" stroke="{mix(col, osc, 0.2)}" stroke-width="4" fill="none" stroke-linecap="round"/>'
      f'<path d="M50 130 C30 112 20 150 6 130" stroke="{mix(col, osc, 0.2)}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    # pared y citoplasma
    z(f'<path d="{caps}" fill="{z.lin((0, 62), (0, 198), [(0, mix(col, "#ffffff", 0.35)), (0.4, col), (1, osc)])}" opacity="0.95"/>')
    inn = "M118 80 L382 80 A50 50 0 0 1 382 180 L118 180 A50 50 0 0 1 118 80 Z"
    z(f'<path d="{inn}" fill="{z.rad((220, 110), 260, [(0, mix(base, "#ffffff", 0.3)), (0.6, base), (1, mix(base, osc, 0.6))])}"/>')
    cp = z.clip(inn)
    z(f'<g clip-path="{cp}">')
    pts = [(170, 130), (210, 110), (260, 140), (300, 112), (340, 140), (310, 160), (250, 150), (200, 158)]
    z(f'<path d="{suave(pts)}" fill="none" stroke="{osc}" stroke-width="7" opacity="0.5"/>')
    for _ in range(40):
        z(f'<circle cx="{F(r.uniform(90, 420))}" cy="{F(r.uniform(85, 178))}" r="{F(r.uniform(2, 5))}" fill="{osc}" opacity="{r.uniform(0.25, 0.55):.2f}"/>')
    for x, y, rr in ((150, 150, 16), (360, 110, 12)):
        z(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{mix(col, "#ffffff", 0.5)}" opacity="0.55"/><circle cx="{x - rr * 0.3:.0f}" cy="{y - rr * 0.3:.0f}" r="{rr * 0.35:.0f}" fill="#ffffff" opacity="0.7"/>')
    z('</g>')
    borde_luz(z, caps, mix(col, "#ffffff", 0.6), (200, 70), (330, 200), 10, 0.9)
    z('<path d="M110 80 L360 80" stroke="#ffffff" stroke-width="14" opacity="0.45" stroke-linecap="round"/>'
      '<path d="M120 76 L240 76" stroke="#ffffff" stroke-width="5" opacity="0.7" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


# =========================================================================== PANTALLA (1000×760)
def _mini_hipo(x, y, s, fase, col="#c8b4cc"):
    """Silueta del hipopótamo (el de esta biblioteca) en miniatura; fase 0/3 apoyado, 1/2 en el aire. (x,y)=centro de los pies."""
    patas = {0: [((268, 410), (276, 560)), ((716, 410), (724, 560)), ((360, 420), (356, 570)), ((800, 420), (806, 570))],
             1: [((270, 410), (206, 520)), ((720, 410), (796, 520)), ((362, 425), (280, 545)), ((800, 420), (884, 522))],
             2: [((270, 410), (300, 520)), ((720, 410), (690, 520)), ((362, 425), (390, 535)), ((800, 420), (760, 530))],
             3: [((268, 410), (230, 560)), ((716, 410), (760, 560)), ((360, 420), (330, 570)), ((800, 420), (850, 570))]}[fase]
    sube = 120 if fase in (1, 2) else 0
    g = [f'<g transform="translate({F(x)} {F(y)}) scale({s}) translate(-560 {-575 - sube})">']
    for k, (A, B) in enumerate(patas):
        g.append(f'<path d="M{A[0]} {A[1]} L{B[0]} {B[1]}" stroke="{mix(col, "#000000", 0.35) if k < 2 else col}" stroke-width="80" stroke-linecap="round"/>')
    g.append(f'<path d="{CUERPO}" fill="{col}"/><path d="{CABEZA}" fill="{col}"/>'
             f'<path d="M260 200 C360 160 480 152 600 165" stroke="#ffffff" stroke-width="22" fill="none" opacity="0.35" stroke-linecap="round"/></g>')
    return "".join(g)


def pantalla_video(n="pantalla_video"):
    w, h = 1000, 760
    z = Lz(n, w, h, luz=(-0.6, -0.8), rim="#9ff6ff")
    sombra_suelo(z, 500, 734, 230, 16, op=0.5)
    met = mat("#3a4050", "#7a8498", "#14171f")
    # pie
    forma(z, "M440 630 L560 630 L572 706 L428 706 Z", met, (440, 0), (570, 0))
    forma(z, "M330 712 Q330 700 344 700 L656 700 Q670 700 670 712 L670 722 Q670 732 656 732 L344 732 Q330 732 330 722 Z", met, (330, 700), (670, 732))
    z('<path d="M350 704 L640 704" stroke="#ffffff" stroke-width="3" opacity="0.35"/>')
    # marco
    marco = "M50 20 L950 20 Q980 20 980 50 L980 610 Q980 640 950 640 L50 640 Q20 640 20 610 L20 50 Q20 20 50 20 Z"
    forma(z, marco, mat("#2a2f3c", "#5a6274", "#0c0e14"), (200, 20), (800, 640), rim=False)
    z('<path d="M48 26 L952 26" stroke="#ffffff" stroke-width="3" opacity="0.3"/>')
    # pantalla
    pan = "M50 50 L950 50 L950 610 L50 610 Z"
    z(f'<path d="{pan}" fill="{z.lin((0, 50), (0, 610), [(0, "#122236"), (1, "#060a12")])}"/>')
    cp = z.clip(pan)
    z(f'<g clip-path="{cp}">', f'<ellipse cx="500" cy="250" rx="520" ry="260" fill="{z.rad((500, 250), 520, [(0, "#1f4a6a", 0.6), (1, "#1f4a6a", 0)])}"/>')
    # cuatro fotogramas: el hipopótamo corriendo (2.º y 3.º con las cuatro patas en el aire)
    for i in range(4):
        x = 80 + i * 215
        fr = f"M{x} 104 L{x + 195} 104 L{x + 195} 364 L{x} 364 Z"
        z(f'<path d="{fr}" fill="{z.lin((0, 104), (0, 364), [(0, "#7ab8c8"), (0.62, "#cfe6d8"), (0.63, "#a8946a"), (1, "#6a5a3a")])}"/>')
        z(f'<path d="M{x} 268 L{x + 195} 268" stroke="#6a5a3a" stroke-width="2" opacity="0.6"/>')
        z(f'<ellipse cx="{x + 97}" cy="{300}" rx="70" ry="7" fill="#2a2018" opacity="{0.45 if i in (0, 3) else 0.25}"/>')
        z(_mini_hipo(x + 97, 300, 0.155, i, "#7a6470"))
        z(f'<path d="{fr}" fill="none" stroke="{"#ff3df2" if i in (1, 2) else "#2ff3ff"}" stroke-width="{5 if i in (1, 2) else 3}"/>')
        z(f'<rect x="{x}" y="104" width="195" height="16" fill="#000000" opacity="0.35"/>')
    # línea de tiempo
    z('<rect x="80" y="404" width="840" height="12" rx="6" fill="#2a3a50"/>',
      f'<rect x="80" y="404" width="500" height="12" rx="6" fill="{z.lin((80, 0), (580, 0), [(0, "#b02aa8"), (1, "#ff3df2")])}"/>',
      '<circle cx="580" cy="410" r="20" fill="#ff3df2" opacity="0.35"/><circle cx="580" cy="410" r="13" fill="#ffffff"/>')
    for k in range(29):
        z(f'<path d="M{80 + k * 30} 430 L{80 + k * 30} {440 if k % 5 else 448}" stroke="#5a7a98" stroke-width="2"/>')
    # diagrama de apoyos (cuatro patas): banda magenta donde ninguna pisa
    z('<rect x="337" y="466" width="330" height="118" rx="8" fill="#ff3df2" opacity="0.16"/>')
    for k, segs in enumerate(((90, 330), (90, 300), (110, 340), (100, 320))):
        y = 474 + k * 28
        z(f'<rect x="90" y="{y}" width="{segs[1] - 90}" height="16" rx="8" fill="#2ff3ff" opacity="0.8"/>'
          f'<rect x="{segs[0] + 600 - k * 10}" y="{y}" width="{230 - (segs[0] - 90)}" height="16" rx="8" fill="#2ff3ff" opacity="0.8"/>')
    z('</g>')
    # brillo de cristal
    z(f'<path d="M50 50 L420 50 L180 610 L50 610 Z" fill="{z.lin((50, 50), (300, 400), [(0, "#ffffff", 0.12), (1, "#ffffff", 0)])}"/>')
    z.guardar()
    return _a(n)


# =========================================================================== PESA (700×640)
def pesa_tonelada(n="pesa_tonelada"):
    z = Lz(n, 700, 640, **SOL)
    sombra_suelo(z, 350, 604, 360, 26, op=0.55)
    hi = mat("#3a404c", "#7a8290", "#10131a")
    # asa (anillo grueso)
    z(f'<path d="M262 150 C254 40 446 40 438 150" stroke="{hi["s"]}" stroke-width="50" fill="none"/>'
      f'<path d="M262 150 C254 40 446 40 438 150" stroke="{z.lin((250, 40), (450, 150), [(0, hi["l"]), (0.5, hi["b"]), (1, hi["s"])])}" stroke-width="40" fill="none"/>'
      f'<path d="M276 120 C276 70 330 56 360 58" stroke="#ffffff" stroke-width="8" fill="none" opacity="0.4" stroke-linecap="round"/>')
    cuerpo = "M160 150 Q150 150 148 160 L42 584 Q40 600 56 600 L644 600 Q660 600 658 584 L552 160 Q550 150 540 150 Z"
    forma(z, cuerpo, hi, (90, 0), (680, 0))
    cp = z.clip(cuerpo)
    r = random.Random(51)
    z(f'<g clip-path="{cp}">',
      f'<rect x="0" y="420" width="700" height="200" fill="{z.lin((0, 420), (0, 600), [(0, "#000000", 0), (1, "#000000", 0.4)])}"/>')
    for _ in range(90):  # poros de fundición
        x, y = r.uniform(60, 640), r.uniform(170, 590)
        rr = r.uniform(1.5, 4.5)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="#05070a" opacity="0.5"/><circle cx="{F(x - rr * 0.4)}" cy="{F(y - rr * 0.4)}" r="{F(rr * 0.5)}" fill="#9aa2b0" opacity="0.25"/>')
    z('</g>')
    # bisel superior
    z(f'<path d="M160 150 L540 150 L556 196 L144 196 Z" fill="{z.lin((0, 150), (0, 196), [(0, "#a8b0c0"), (1, "#5a6272")])}"/>'
      '<path d="M164 152 L536 152" stroke="#ffffff" stroke-width="3" opacity="0.5"/>')
    # placa central en relieve (lisa)
    pl = "M250 300 L450 300 L470 470 L230 470 Z"
    forma(z, pl, mat("#4a505c", "#8a92a0", "#181b22"), (250, 300), (470, 470))
    z('<path d="M252 302 L448 302" stroke="#ffffff" stroke-width="3" opacity="0.4"/>'
      '<path d="M232 468 L468 468" stroke="#000000" stroke-width="4" opacity="0.5"/>')
    # zócalo
    z(f'<path d="M50 568 L650 568 L658 584 Q660 600 644 600 L56 600 Q40 600 42 584 Z" fill="{z.lin((0, 568), (0, 600), [(0, "#4a505c"), (1, "#14171c")])}"/>')
    borde_luz(z, cuerpo, "#ffe2bc", (200, 200), (640, 560), 10, 0.4)
    z('<path d="M176 210 L108 520" stroke="#ffffff" stroke-width="14" opacity="0.18" stroke-linecap="round"/>'
      '<path d="M182 214 L150 360" stroke="#ffffff" stroke-width="5" opacity="0.35" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


# =========================================================================== FONDOS (1080×1920)
def bg_rio_fondo(L, sem=1121):
    """Río africano visto bajo el agua: superficie luminosa arriba, columnas de luz, orilla lejana en la bruma,
    plantas, y lecho de arena con piedras y cáusticas (suelo en y≈1540)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    ys = 1540
    L.add(L.rect(L.lg((0, "#5aa890"), (0.1, "#2f7a6a"), (0.35, "#1a564c"), (0.7, "#0e3530"), (1, "#06181a"))))
    # ventana de la superficie, vista desde abajo
    sup = suave(linea_ruido(r, -40, 175, w + 40, 175, 18, 12, 0.8), cerrado=False) + f" L{w + 40} -20 L-40 -20 Z"
    L.add(f'<path d="{sup}" fill="{L.lg((0, "#e8fff0"), (0.6, "#a8e8d0"), (1, "#6ac8b0"))}" opacity="0.85"/>')
    for k in range(40):  # red de cáusticas en la superficie
        x, y = r.uniform(-20, w), r.uniform(10, 160)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{r.uniform(20, 50):.0f} {r.uniform(-14, 14):.0f} {r.uniform(50, 110):.0f} {r.uniform(-8, 8):.0f}" stroke="#ffffff" stroke-width="{r.uniform(2, 5):.1f}" fill="none" opacity="{r.uniform(0.3, 0.7):.2f}"/>')
    L.add(L.luz(620, 90, 700, 260, "#ffffff", 0.55))
    L.add(L.bruma(190, 70, "#bff0dc", 0.5))
    # columnas de luz (desenfocadas en una sola capa)
    rayos = []
    for i in range(6):
        x = -20 + i * 190 + r.uniform(-40, 40)
        a, b = r.uniform(50, 120), r.uniform(140, 260)
        g = L.lg((0, "#eafff4", r.uniform(0.3, 0.45)), (0.55, "#eafff4", 0.1), (1, "#eafff4", 0))
        rayos.append(f'<path d="M{x:.0f} 170 L{x + a:.0f} 170 L{x + a + b + 140:.0f} {ys} L{x + 140:.0f} {ys} Z" fill="{g}"/>')
    L.add('<g filter="url(#blur20)" style="mix-blend-mode:screen">' + "".join(rayos) + "</g>")
    # orilla lejana: talud sumergido azulado en la bruma
    for k, (y0, col, op) in enumerate(((1180, "#1f5a58", 0.55), (1320, "#173f3c", 0.75))):
        pts = linea_ruido(r, -40, y0, w + 40, y0 - 30, 12, 50, 0.7)
        L.add(f'<path d="{suave(pts, cerrado=False)} L{w + 40} {h} L-40 {h} Z" fill="{col}" opacity="{op}"/>')
        for _ in range(14):  # matas de plantas lejanas
            x = r.uniform(0, w)
            hh = r.uniform(80, 220) * (0.6 + k * 0.4)
            L.add(f'<path d="M{x:.0f} {y0 + 30:.0f} q{r.uniform(-30, 30):.0f} {-hh * 0.5:.0f} {r.uniform(-20, 20):.0f} {-hh:.0f}" stroke="{col}" stroke-width="{r.uniform(6, 12):.0f}" fill="none" opacity="0.9" stroke-linecap="round"/>')
        L.add(L.bruma(y0 + 40, 220, "#2a6a62", 0.45))
    # lecho de arena
    pts = linea_ruido(r, -40, ys, w + 40, ys - 10, 14, 22, 0.7)
    dl = suave(pts, cerrado=False) + f" L{w + 40} {h + 40} L-40 {h + 40} Z"
    L.add(f'<path d="{dl}" fill="{L.lg((0, "#8a7a52"), (0.25, "#6a5a3a"), (1, "#2a2216"), units=True, x1=0, y1=ys, x2=0, y2=h)}"/>')
    L.add(f'<path d="{suave(pts, cerrado=False)}" stroke="#c8b888" stroke-width="5" fill="none" opacity="0.5"/>')
    L.add(L.relieve(sem + 3, [dl], freq="0.012 0.05", escala=5, az=250, elev=50, op=0.45, oct=3, modo="soft-light", caja=(0, ys - 40, w, h - ys + 40)))
    for k in range(18):  # ondulaciones de la arena
        y = ys + 30 + (h - ys) * (k / 18) ** 1.2
        x = r.uniform(-100, w)
        ln = r.uniform(120, 320)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{ln / 2:.0f} -10 {ln:.0f} 0" stroke="#d8c89a" stroke-width="3" fill="none" opacity="0.35"/>'
              f'<path d="M{x:.0f} {y + 4:.0f} q{ln / 2:.0f} -10 {ln:.0f} 0" stroke="#1a140c" stroke-width="3" fill="none" opacity="0.3"/>')
    for k in range(30):  # cáusticas sobre la arena
        x, y = r.uniform(0, w), r.uniform(ys + 10, ys + 260)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{r.uniform(15, 40):.0f} {r.uniform(-8, 8):.0f} {r.uniform(40, 90):.0f} {r.uniform(-4, 4):.0f}" stroke="#f4ffe0" stroke-width="{r.uniform(2, 4):.1f}" fill="none" opacity="{r.uniform(0.15, 0.35):.2f}"/>')
    # piedras con volumen
    for k in range(34):
        t = r.random()
        y = ys + 20 + (h - ys - 20) * t ** 0.9
        x = r.uniform(-20, w + 20)
        if 260 < x < 820 and y < ys + 140:
            continue
        s = (10 + 40 * t) * r.uniform(0.7, 1.3)
        L.add(f'<ellipse cx="{x + s * 0.2:.0f}" cy="{y + s * 0.35:.0f}" rx="{s * 1.1:.0f}" ry="{s * 0.3:.0f}" fill="#0a0806" opacity="0.45"/>'
              f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{s:.0f}" ry="{s * 0.55:.0f}" fill="{L.rgu(x - s * 0.3, y - s * 0.3, s * 1.3, s * 0.9, (0, "#9a8a6a", 1), (0.6, "#4a4030", 1), (1, "#201a12", 1))}"/>'
              f'<path d="M{x - s * 0.6:.0f} {y - s * 0.3:.0f} q{s * 0.5:.0f} {-s * 0.3:.0f} {s:.0f} {-s * 0.1:.0f}" stroke="#c8e8c8" stroke-width="{max(1.5, s * 0.08):.1f}" fill="none" opacity="0.4"/>')
    # plantas cercanas en los laterales (oscuras y nítidas)
    for lado in (0, 1):
        for k in range(7):
            x = (r.uniform(-20, 170) if lado == 0 else r.uniform(w - 170, w + 20))
            hh = r.uniform(300, 640)
            y0 = ys + r.uniform(40, 200)
            cx1 = x + r.uniform(-70, 70)
            L.add(f'<path d="M{x:.0f} {y0:.0f} C{cx1:.0f} {y0 - hh * 0.4:.0f} {x + r.uniform(-60, 60):.0f} {y0 - hh * 0.7:.0f} {x + r.uniform(-40, 40):.0f} {y0 - hh:.0f}" '
                  f'stroke="{r.choice(["#173f22", "#1f4f2a", "#0f2e18"])}" stroke-width="{r.uniform(10, 20):.0f}" fill="none" stroke-linecap="round"/>'
                  f'<path d="M{x + 3:.0f} {y0:.0f} C{cx1 + 3:.0f} {y0 - hh * 0.4:.0f} {x:.0f} {y0 - hh * 0.7:.0f} {x:.0f} {y0 - hh:.0f}" stroke="#6ab07a" stroke-width="3" fill="none" opacity="0.35"/>')
    # partículas en suspensión y burbujitas
    L.add(L.polvo(110, 0, 200, w, ys, "#d8f0d0", 3.0, 0.45, sem + 5))
    for _ in range(14):
        x, y, rr = r.uniform(0, w), r.uniform(240, 1300), r.uniform(4, 10)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.1f}" fill="none" stroke="#e8fff6" stroke-width="2" opacity="0.5"/>'
              f'<circle cx="{x - rr * 0.3:.0f}" cy="{y - rr * 0.3:.0f}" r="{rr * 0.3:.1f}" fill="#ffffff" opacity="0.7"/>')
    L.add(L.oscuridad(540, 900, 900, 1300, "#020c0c", 0.75, 0.0, 0.25))
    return {"suelo": ys}


def _acacia(x, y, s, col, luz, r, sombra=None):
    """Acacia de copa plana: tronco que se abre en ramas y copa en capas (oscura abajo, luz arriba)."""
    out = []
    if sombra:
        out.append(f'<ellipse cx="{x + sombra[0] * s:.0f}" cy="{y + 4 * s:.0f}" rx="{130 * s:.0f}" ry="{12 * s:.0f}" fill="#1a1008" opacity="{sombra[1]}"/>')
    tr = mix(col, "#000000", 0.25)
    out.append(f'<path d="M{x - 6 * s:.0f} {y:.0f} C{x - 4 * s:.0f} {y - 60 * s:.0f} {x - 10 * s:.0f} {y - 90 * s:.0f} {x - 50 * s:.0f} {y - 140 * s:.0f}" stroke="{tr}" stroke-width="{9 * s:.1f}" fill="none" stroke-linecap="round"/>'
               f'<path d="M{x:.0f} {y:.0f} C{x + 2 * s:.0f} {y - 60 * s:.0f} {x + 10 * s:.0f} {y - 100 * s:.0f} {x + 60 * s:.0f} {y - 146 * s:.0f}" stroke="{tr}" stroke-width="{10 * s:.1f}" fill="none" stroke-linecap="round"/>'
               f'<path d="M{x:.0f} {y - 80 * s:.0f} L{x + 6 * s:.0f} {y - 150 * s:.0f}" stroke="{tr}" stroke-width="{6 * s:.1f}" stroke-linecap="round"/>')
    for capa, (dy, c) in enumerate(((-140, mix(col, "#000000", 0.2)), (-152, col), (-162, luz))):
        n = 7 - capa * 2
        for k in range(n):
            t = (k + 0.5) / n - 0.5
            bx = x + t * 230 * s * (1 - capa * 0.2) + r.uniform(-10, 10) * s
            out.append(f'<ellipse cx="{bx:.0f}" cy="{y + dy * s + abs(t) * 18 * s:.0f}" rx="{r.uniform(34, 50) * s:.0f}" ry="{r.uniform(12, 18) * s:.0f}" fill="{c}" opacity="{1 if capa < 2 else 0.7}"/>')
    return "".join(out)


def _hierba(x, y, s, col, luz, r, n=7):
    out = []
    for k in range(n):
        a = r.uniform(-0.5, 0.5)
        hh = r.uniform(40, 90) * s
        out.append(f'<path d="M{x + k * 3 * s - n * 1.5 * s:.0f} {y:.0f} q{a * hh * 0.3:.0f} {-hh * 0.5:.0f} {a * hh:.0f} {-hh:.0f}" stroke="{col}" stroke-width="{3.2 * s:.1f}" fill="none" stroke-linecap="round"/>')
    out.append(f'<path d="M{x:.0f} {y:.0f} q{-4 * s:.0f} {-30 * s:.0f} {6 * s:.0f} {-60 * s:.0f}" stroke="{luz}" stroke-width="{2 * s:.1f}" fill="none" opacity="0.8" stroke-linecap="round"/>')
    return "".join(out)


SAB_PAL = {
    "tarde": dict(cielo=[(0, "#22214e"), (0.3, "#5a3266"), (0.55, "#c4583e"), (0.78, "#f2a050"), (1, "#ffdc96")],
                  sol=(700, 1000, "#fff2c8", "#ffb050"), monte=["#7a5470", "#5e3e58"], suelo=["#b8783a", "#8a5428", "#4a2c16"],
                  acacia=("#2a1a18", "#5a3424"), hierba=("#5a3a1a", "#f0b060"), agua=["#f4b070", "#c0705a", "#5a3a4a", "#2a1e2e"],
                  nube=("#ffb27a", "#7a4466"), rimc="#ffb060", tinte="#ff9a50"),
    "dia": dict(cielo=[(0, "#2f7fd0"), (0.45, "#6cb4e8"), (0.85, "#cfe8f4"), (1, "#f2ecd8")],
                sol=(820, 380, "#fffef4", "#fff4c0"), monte=["#9ab4c8", "#7a96a8"], suelo=["#d4b07a", "#b08a50", "#6a5028"],
                acacia=("#3e4a22", "#8a9a4a"), hierba=("#7a6a2a", "#e8d48a"), agua=["#cfeaf4", "#6ab0c8", "#2f7f96", "#134a5e"],
                nube=("#ffffff", "#c4d8e8"), rimc="#fff4dc", tinte="#fff0c8"),
}


def bg_sabana(L, hora="tarde", rio=True, sem=1122):
    """Sabana africana: cielo por capas, sol, montes lejanos en la bruma, acacias, llanura y (si rio) el río con reflejos.
    Horizonte en y≈1150; río entre y≈1370 y 1720; sin río, tierra de barro seco agrietado."""
    w, h = L.w, L.h
    p = SAB_PAL[hora]
    r = random.Random(sem + (0 if rio else 7) + (0 if hora == "tarde" else 3))
    yhz = 1150
    sx, sy, c_sol, c_halo = p["sol"]
    L.add(L.rect(L.lg(*p["cielo"]), h=yhz + 40))
    L.add(L.luz(sx, sy, 900, 700 if hora == "tarde" else 600, c_halo, 0.7))
    L.add(L.brillo(sx, sy, 230, 230, c_sol, 0.8), f'<circle cx="{sx}" cy="{sy}" r="{100 if hora == "tarde" else 70}" fill="{c_sol}"/>')
    # nubes
    if hora == "tarde":
        for k in range(6):
            y = 360 + k * 110 + r.uniform(-30, 30)
            x = r.uniform(-200, 600)
            ln = r.uniform(400, 800)
            L.add(f'<path d="M{x:.0f} {y:.0f} q{ln * 0.3:.0f} -26 {ln * 0.6:.0f} -8 q{ln * 0.25:.0f} -16 {ln * 0.4:.0f} 4 q{-ln * 0.5:.0f} 30 {-ln:.0f} 10 Z" fill="{p["nube"][1]}" opacity="0.75"/>'
                  f'<path d="M{x + 20:.0f} {y + 6:.0f} q{ln * 0.45:.0f} 22 {ln * 0.95:.0f} 2" stroke="{p["nube"][0]}" stroke-width="5" fill="none" opacity="0.8" stroke-linecap="round"/>')
    else:
        for k in range(4):
            L.add(_nube(L, r.uniform(60, w - 60), r.uniform(420, 900), r.uniform(0.5, 0.9), r, p["nube"][0], p["nube"][1], 0.9))
    # montes lejanos (dos capas con bruma)
    for k, col in enumerate(p["monte"]):
        y0 = yhz - 70 + k * 40
        pts = linea_ruido(r, -40, y0, w + 40, y0 + 10, 10, 40 - k * 10, 0.6)
        L.add(f'<path d="{suave(pts, cerrado=False)} L{w + 40} {yhz + 60} L-40 {yhz + 60} Z" fill="{col}" opacity="{0.7 + k * 0.15:.2f}"/>')
        L.add(L.bruma(y0 + 30, 90, p["cielo"][-1][1], 0.45))
    # llanura
    dsu = f"M-40 {yhz} L{w + 40} {yhz} L{w + 40} {h + 40} L-40 {h + 40} Z"
    L.add(f'<path d="{dsu}" fill="{L.lg((0, p["suelo"][0]), (0.3, p["suelo"][1]), (1, p["suelo"][2]), units=True, x1=0, y1=yhz, x2=0, y2=h)}"/>')
    L.add(L.bruma(yhz + 10, 60, p["cielo"][-1][1], 0.6))
    # acacias lejanas y medias
    for k in range(9):
        x = r.uniform(-20, w + 20)
        L.add(_acacia(x, yhz + r.uniform(4, 14), r.uniform(0.18, 0.32), mix(p["acacia"][0], p["monte"][0], 0.55), mix(p["acacia"][1], p["monte"][0], 0.5), r))
    for x, s in ((150, 0.75), (430, 0.55), (930, 0.95)):
        sh = (120, 0.35) if hora == "tarde" else (60, 0.3)
        L.add(_acacia(x + r.uniform(-30, 30), yhz + 40 + s * 30, s, p["acacia"][0], p["acacia"][1], r, sombra=sh))
    # textura de hierba seca en la llanura
    for k in range(260):
        t = r.random() ** 1.6
        y = yhz + 20 + (h - yhz) * t
        if rio and 1350 < y < 1730:
            continue
        x = r.uniform(-20, w + 20)
        ln = 6 + 40 * t
        L.add(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(-4, 4) * (1 + t * 3):.0f} {-ln:.0f}" stroke="{r.choice(p["hierba"])}" stroke-width="{1 + t * 2.5:.1f}" opacity="{0.25 + 0.4 * t:.2f}" stroke-linecap="round"/>')
    if rio:
        top = linea_ruido(r, -40, 1376, w + 40, 1362, 12, 14, 0.6)
        bot = linea_ruido(r, w + 40, 1718, -40, 1704, 12, 18, 0.6)
        dagua = suave(top, cerrado=False) + " L" + suave(bot, cerrado=False)[1:] + " Z"
        # orilla de barro mojado
        L.add(f'<path d="{dagua}" fill="none" stroke="#3a2414" stroke-width="40" opacity="0.6" stroke-linejoin="round"/>')
        L.add(f'<path d="{dagua}" fill="{L.lg((0, p["agua"][0]), (0.15, p["agua"][1]), (0.6, p["agua"][2]), (1, p["agua"][3]), units=True, x1=0, y1=1360, x2=0, y2=1720)}"/>')
        cp = L.clip(dagua)
        o = [f'<g clip-path="{cp}">']
        o.append(L.brillo(sx, 1420, 220, 60, c_sol, 0.6))
        for k in range(90):  # camino de destellos del sol y ondas
            t = r.random()
            y = 1372 + 340 * t
            x = sx + r.gauss(0, 40 + 160 * t)
            o.append(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(10, 40) * (0.5 + t):.0f} 0" stroke="{c_sol}" stroke-width="{1.5 + 3 * t:.1f}" opacity="{r.uniform(0.3, 0.8):.2f}" stroke-linecap="round"/>')
        for k in range(40):
            y = r.uniform(1380, 1710)
            x = r.uniform(-40, w)
            o.append(f'<path d="M{x:.0f} {y:.0f} q30 -6 {60 + (y - 1370) / 3:.0f} 0" stroke="#ffffff" stroke-width="2" fill="none" opacity="0.25"/>')
        # reflejo de las acacias de la otra orilla
        o.append(f'<rect x="0" y="1360" width="{w}" height="60" fill="{p["acacia"][0]}" opacity="0.25"/>')
        o.append("</g>")
        L.add(*o)
        L.add(f'<path d="{suave(top, cerrado=False)}" stroke="{p["rimc"]}" stroke-width="3" fill="none" opacity="0.6"/>')
        for k in range(16):  # juncos en las orillas
            x = r.uniform(0, w)
            y = 1380 if k % 2 else 1712
            L.add(_hierba(x, y + r.uniform(-6, 6), 0.9 + (y > 1500) * 0.4, p["hierba"][0], p["hierba"][1], r, 6))
    else:
        # barro seco agrietado con huellas de hipopótamo
        for k in range(150):
            t = r.random() ** 1.3
            y = 1260 + (h - 1260) * t
            x = r.uniform(-20, w + 20)
            s = 14 + 70 * t
            pts = [(x + math.cos(a) * s * r.uniform(0.6, 1.1), y + math.sin(a) * s * 0.35 * r.uniform(0.6, 1.1)) for a in [i * math.pi / 3 + r.uniform(-0.3, 0.3) for i in range(6)]]
            L.add(f'<path d="M' + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts) + f' Z" fill="none" stroke="#2a180c" stroke-width="{1 + 2.5 * t:.1f}" opacity="{0.25 + 0.3 * t:.2f}"/>')
        for k in range(10):
            x, y = 120 + k * 95 + r.uniform(-15, 15), 1480 + (k % 2) * 60 + k * 18
            s = 0.8 + k * 0.05
            L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{30 * s:.0f}" ry="{11 * s:.0f}" fill="#2a180c" opacity="0.35"/>'
                  + "".join(f'<ellipse cx="{x + d * 16 * s:.0f}" cy="{y - 10 * s:.0f}" rx="{7 * s:.0f}" ry="{4 * s:.0f}" fill="#2a180c" opacity="0.35"/>' for d in (-1, -0.33, 0.33, 1)))
        L.add(f'<path d="M-40 1500 Q300 1470 600 1500 T1120 1490" stroke="{p["hierba"][1]}" stroke-width="6" fill="none" opacity="0.2"/>')
    L.add(L.relieve(sem + 4, [dsu], freq="0.01 0.04", escala=4, az=220, elev=50, op=0.35, oct=3, modo="soft-light", caja=(0, yhz, w, h - yhz)))
    # primer término: matas de hierba alta, oscuras y nítidas
    for k in range(26):
        x = r.uniform(-20, w + 20)
        y = r.uniform(1800, 1950)
        L.add(_hierba(x, y, r.uniform(1.4, 2.2), mix(p["hierba"][0], "#000000", 0.35), p["hierba"][1], r, 9))
    # luz del sol rasante sobre el suelo y tinte general
    L.add(L.luz(sx, yhz + 60, 900, 380, p["tinte"], 0.35))
    L.add(L.oscuridad(540, 1000, 1000, 1300, "#0a0610", 0.55, 0.0, 0.12))
    return {"suelo": 1600}


def bg_estudio(L, sem=1125):
    """Estudio oscuro azul marino: luz suave de contra en el centro, cono de luz desde arriba, suelo con reflejo y bokeh."""
    w, h = L.w, L.h
    r = random.Random(sem)
    yf = 1380
    L.add(L.rect(L.lg((0, "#06101e"), (0.5, "#0c1e34"), (1, "#081424")), h=yf))
    L.add(L.luz(540, 860, 620, 700, "#2a5a8a", 0.85))
    L.add(L.luz(540, 820, 260, 320, "#4a86b8", 0.4))
    # paneles lejanos (profundidad)
    for k in range(6):
        x = 40 + k * 180
        L.add(f'<rect x="{x}" y="420" width="140" height="{yf - 420}" fill="#0a1a2e" opacity="0.35"/>'
              f'<rect x="{x}" y="420" width="3" height="{yf - 420}" fill="#4a86b8" opacity="0.18"/>')
    L.add(L.bruma(900, 700, "#1a3a5a", 0.35))
    for _ in range(26):  # bokeh lejano
        x, y, rr = r.uniform(0, w), r.uniform(300, 1300), r.uniform(14, 46)
        c = r.choice(["#4a9ad8", "#2ff3ff", "#8ab8e8", "#6a7ad8"])
        L.add(L.brillo(x, y, rr, rr, c, r.uniform(0.12, 0.3), nucleo=0.6))
    # cono de luz desde arriba
    g = L.lg((0, "#bcdcff", 0.22), (1, "#bcdcff", 0))
    L.add(f'<path d="M440 -20 L640 -20 L900 {yf} L180 {yf} Z" fill="{g}" style="mix-blend-mode:screen"/>')
    # suelo reflectante
    L.add(L.rect(L.lg((0, "#14263a"), (0.2, "#0a1626"), (1, "#03060c")), y=yf, h=h - yf))
    L.add(L.brillo(540, yf + 30, 460, 70, "#4a86b8", 0.5))
    L.add(f'<path d="M-20 {yf} L{w + 20} {yf}" stroke="#7ac8f0" stroke-width="3" opacity="0.35"/>')
    for k in range(7):
        y = yf + 40 + k * k * 9
        L.add(f'<path d="M0 {y} L{w} {y}" stroke="#4a86b8" stroke-width="1.5" opacity="{0.12 - k * 0.012:.3f}"/>')
    for k in range(-6, 7):
        L.add(f'<path d="M{540 + k * 40} {yf} L{540 + k * 260} {h}" stroke="#4a86b8" stroke-width="1.5" opacity="0.08"/>')
    L.add(L.polvo(60, 200, 100, 880, yf, "#cfe6ff", 2.2, 0.35, sem))
    L.add(L.oscuridad(540, 960, 800, 1250, "#01030a", 0.9, 0.0, 0.3))
    return {"suelo": yf}


def piel_gotas(L, sem=1124):
    """Primer plano de la piel del hipopótamo: pliegues con relieve, poros y gotas del «sudor rojo» con sombra y brillo."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#9a7a86"), (0.5, "#7a5e6c"), (1, "#4e3846"))))
    L.add(L.luz(260, 300, 900, 900, "#ffd8c8", 0.35))
    # manchas rosadas
    for _ in range(8):
        x, y = r.uniform(0, w), r.uniform(0, h)
        L.add(L.brillo(x, y, r.uniform(150, 320), r.uniform(100, 200), "#d89aa2", 0.35, rot=r.uniform(-20, 20)))
    L.add(L.relieve(sem + 1, None, freq="0.018 0.04", escala=6, az=230, elev=45, op=0.55, oct=4, modo="overlay"))
    # pliegues: surcos de longitud y grosor variados (oscuro) con labio iluminado encima
    pl = []
    ys_ = [90 + k * 140 + r.uniform(-40, 40) for k in range(13)]
    for k, y0 in enumerate(ys_):
        x0 = r.choice((-60, -60, r.uniform(-60, 500)))
        x1 = r.choice((w + 60, w + 60, r.uniform(500, w + 60)))
        if x1 - x0 < 400:
            x1 = x0 + 600
        pts = linea_ruido(r, x0, y0, x1, y0 + r.uniform(-80, 80), 10, 30, 0.7)
        d = suave(pts, cerrado=False)
        pl.append(pts)
        g_ = r.uniform(0.8, 1.4)
        L.add(f'<path d="{d}" stroke="#2a1420" stroke-width="{60 * g_:.0f}" fill="none" opacity="0.14" stroke-linecap="round" transform="translate(0 {20 * g_:.0f})"/>'
              f'<path d="{d}" stroke="#2a1420" stroke-width="{26 * g_:.0f}" fill="none" opacity="0.28" stroke-linecap="round" transform="translate(0 {6 * g_:.0f})"/>'
              f'<path d="{d}" stroke="#14080e" stroke-width="{7 * g_:.1f}" fill="none" opacity="0.6" stroke-linecap="round"/>'
              f'<path d="{d}" stroke="#f0d6da" stroke-width="{14 * g_:.0f}" fill="none" opacity="0.22" stroke-linecap="round" transform="translate(-2 {-14 * g_:.0f})"/>'
              f'<path d="{d}" stroke="#f8e4e6" stroke-width="{4 * g_:.1f}" fill="none" opacity="0.35" stroke-linecap="round" transform="translate(-2 {-9 * g_:.0f})"/>')
    for _ in range(90):  # arrugas finas cruzadas
        x, y = r.uniform(0, w), r.uniform(0, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{r.uniform(10, 30):.0f} {r.uniform(-20, 20):.0f} {r.uniform(30, 70):.0f} {r.uniform(-30, 30):.0f}" stroke="#2a1822" stroke-width="2.5" fill="none" opacity="0.3"/>')
    for _ in range(380):  # poros
        x, y = r.uniform(0, w), r.uniform(0, h)
        rr = r.uniform(1.5, 4)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.1f}" fill="#2a1822" opacity="0.45"/><circle cx="{x - rr * 0.5:.0f}" cy="{y - rr * 0.6:.0f}" r="{rr * 0.6:.1f}" fill="#f0d8dc" opacity="0.25"/>')
    # gotas de «sudor rojo»
    for k in range(40):
        pts = r.choice(pl)
        i = r.randrange(1, len(pts) - 1)
        x = pts[i][0] + r.uniform(-50, 50)
        y = pts[i][1] - r.uniform(30, 120)
        if k % 3 == 0:
            x, y = r.uniform(40, w - 40), r.uniform(120, h - 120)
        s = r.uniform(16, 58) * (1.25 if k % 5 == 0 else 1)
        dg = f"M{x:.0f} {y - s * 1.3:.0f} C{x + s * 0.9:.0f} {y - s * 0.2:.0f} {x + s:.0f} {y + s * 0.9:.0f} {x:.0f} {y + s:.0f} C{x - s:.0f} {y + s * 0.9:.0f} {x - s * 0.9:.0f} {y - s * 0.2:.0f} {x:.0f} {y - s * 1.3:.0f} Z"
        if r.random() < 0.35:  # reguero que deja al escurrir
            ln = r.uniform(0.8, 2.0) * s
            L.add(f'<path d="M{x - s * 0.1:.0f} {y - s * 1.2 - ln:.0f} Q{x - s * 0.25:.0f} {y - s * 0.5 - ln * 0.5:.0f} {x - s * 0.45:.0f} {y - s * 0.4:.0f} L{x + s * 0.45:.0f} {y - s * 0.4:.0f} Q{x + s * 0.2:.0f} {y - s * 0.5 - ln * 0.5:.0f} {x + s * 0.1:.0f} {y - s * 1.2 - ln:.0f} Z" fill="#c8401a" opacity="0.28"/>')
        L.add(f'<ellipse cx="{x + s * 0.35:.0f}" cy="{y + s * 0.7:.0f}" rx="{s * 0.9:.0f}" ry="{s * 0.45:.0f}" fill="#1a0610" opacity="0.4"/>'
              f'<path d="{dg}" fill="{L.rgu(x - s * 0.3, y - s * 0.2, s * 1.4, s * 1.6, (0, "#ffc890", 1), (0.35, "#f06a2a", 1), (0.8, "#a8200e", 1), (1, "#6a0e08", 1))}"/>'
              f'<ellipse cx="{x + s * 0.2:.0f}" cy="{y + s * 0.6:.0f}" rx="{s * 0.5:.0f}" ry="{s * 0.25:.0f}" fill="#ffb070" opacity="0.6"/>'
              f'<ellipse cx="{x - s * 0.35:.0f}" cy="{y - s * 0.25:.0f}" rx="{s * 0.16:.1f}" ry="{s * 0.34:.1f}" fill="#ffffff" opacity="0.85" transform="rotate(20 {x - s * 0.35:.0f} {y - s * 0.25:.0f})"/>'
              f'<circle cx="{x + s * 0.4:.0f}" cy="{y + s * 0.35:.0f}" r="{s * 0.08:.1f}" fill="#ffffff" opacity="0.7"/>')
    L.add(L.oscuridad(400, 800, 900, 1300, "#140810", 0.7, 0.0, 0.2))
    return {}


# =========================================================================== GENERAR
def generar(dirsvg):
    NOMBRES.clear()
    ilus.OUT = dirsvg
    os.makedirs(dirsvg, exist_ok=True)
    fondos = ((bg_rio_fondo, {}, "bg_rio_fondo"), (bg_sabana, {"hora": "tarde"}, "bg_sabana"),
              (bg_sabana, {"hora": "tarde", "rio": False}, "bg_sabana_tierra"), (bg_sabana, {"hora": "dia"}, "bg_sabana_dia"),
              (piel_gotas, {}, "piel_gotas"), (bg_estudio, {}, "bg_estudio"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 1120 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
        _a(nombre)
    ilus.OUT = dirsvg
    hipo("hipo"); hipo("hipo_salto", salto=True); hipo("hipo_dormido", ojo_cerrado=True)
    hipo_cabeza("hipo_cabeza"); hipo_cabeza("hipo_cabeza_cerrada", cerrado=True)
    gota("gota_roja", "#ffc890", "#ee5a26", "#8a1a0a", rim="#ffe0b0")
    gota("gota_sudor", "#f4fdff", "#8fd3f4", "#2a78b8", op=0.9, rim="#ffffff")
    gota("gota_sangre", "#ff7a7a", "#a80e14", "#3a0206", rim="#ffb0a0")
    crema_solar()
    bacteria("bacteria"); bacteria("bacteria2", "#ff3df2", "#c42ab8", "#4a0a48")
    pantalla_video(); pesa_tonelada()
    return list(NOMBRES)


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
