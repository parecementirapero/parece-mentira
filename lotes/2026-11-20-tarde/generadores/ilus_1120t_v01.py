"""Ilustraciones del vídeo 01 («Dieciséis amaneceres al día», Estación Espacial) del lote 2026-11-20-tarde, redibujadas con el
ESTILO DEL VÍDEO LARGO (luz principal, degradados de volumen, luz de borde, grano, fondos por capas y personas de
`ilus_personajes`), para resubir el vídeo (2026-12-11).
Mismos nombres y lienzos que las piezas antiguas que usa `gen_01.py` (`iss`, `bg_orbita`, `bg_amanecer_orbital(2)`, `bg_noche`,
`casco`, `ventanilla`, `velocimetro`, `aguja_vel`, `campo_futbol`, `torre_reloj`, `manecillas`, `bg_londres_noche`, `tierra_hd`).
Nuevas: `sol_espacio`, `casco_sol`, `astro_a_saluda`, `astro_a_flota`, `astro_b_flota`, `cara_a_sorpresa`, `cara_a_sonrie`,
`cara_b_mareo`, `bg_modulo` (el módulo de `ilus_1124t_v02`). Astronautas genéricos: sin parecido con nadie real, sin
banderas, logotipos ni letras.
Notas para `gen_01_v2.py`:
- `aguja_vel` (600×60) apunta a la derecha con rot=0 y gira sobre el centro del lienzo; el pivote de `velocimetro` (800×520)
  es el centro del lienzo; la aguja mide 275 px del lienzo (escala con el ancho que se le dé).
- `torre_reloj`: esfera en (260, 335) del lienzo, como la antigua (manecillas encima); la base está en y=1400.
- `casco`/`casco_sol` (900×1000): la cara en (450, 387).
- Astronautas de cuerpo entero (420×760), flotando, de frente.
Uso: python3 -B ilus_1120t_v01.py DIR_SVG"""
import importlib.util, math, os, random, sys

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_escenarios import suave  # noqa: E402
import ilus_personajes as IP  # noqa: E402
from ilus_personajes import Lz, mat, F, mix, figura, _pj, PIEL2, PIEL3, PIEL4, forma  # noqa: E402

SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
LED = dict(luz=(-0.55, -0.85), rim="#cfefff")
ALBA = dict(luz=(0.75, -0.6), rim="#ffb468")
NOMBRES = []

# astronautas genéricos del vídeo
ASTRO_A = _pj(nombre="astroa", fem=True, peinado="mono", pelo="#4a2e1c", iris="#4a3a22", piel=PIEL4, labio="#b8655a", edad=36,
              top=mat("#2a7f9e", "#5fb3cf", "#174a5e"), prenda="camisa", pant=mat("#3a3f4a", "#5a606c", "#1e2128"),
              calzado="zapato", bota=mat("#8e949e", "#c4c9d0", "#555a62"), suela="#3a3e44")
ASTRO_B = _pj(nombre="astrob", peinado="corto", pelo="#1a120c", barba="#2a1d14", iris="#3a2616", piel=PIEL3, labio="#8a4a40", edad=45,
              top=mat("#24406e", "#4a6fa6", "#121f38"), prenda="camisa", pant=mat("#7a7458", "#a39c7a", "#45412e"),
              calzado="zapato", bota=mat("#8e949e", "#c4c9d0", "#555a62"), suela="#3a3e44")
EVA = dict(ASTRO_A, nombre="eva", top=mat("#e8eaee", "#ffffff", "#9aa0aa"), prenda="polar")


def _a(n):
    NOMBRES.append(n)
    return n


def _carga(rel, nombre):
    s = importlib.util.spec_from_file_location(nombre, os.path.join(RAIZ, rel))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def _guardar(z, textura=True):
    z.b.insert(0, f'<rect width="{z.w}" height="{z.h}" fill="#000000" opacity="0"/>')
    z.guardar(textura)
    return _a(z.n)


def _circ(cx, cy, r):
    return f"M{F(cx - r)} {F(cy)} A{F(r)} {F(r)} 0 1 0 {F(cx + r)} {F(cy)} A{F(r)} {F(r)} 0 1 0 {F(cx - r)} {F(cy)} Z"


def _estrellas(L, r, n, y0=0, y1=None, rmax=2.4):
    y1 = y1 or L.h
    out = []
    for _ in range(n):
        x, y, rr = r.uniform(0, L.w), r.uniform(y0, y1), r.uniform(0.5, rmax)
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.1f}" fill="#ffffff" opacity="{r.uniform(0.25, 0.95):.2f}"/>')
    for _ in range(n // 20):
        x, y = r.uniform(0, L.w), r.uniform(y0, y1)
        out.append(f'<path d="M{x - 10:.0f} {y:.0f} L{x + 10:.0f} {y:.0f} M{x:.0f} {y - 10:.0f} L{x:.0f} {y + 10:.0f}" stroke="#ffffff" stroke-width="1.4" opacity="0.7"/>'
                   f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.6" fill="#ffffff"/>')
    L.add("".join(out))


def _manchas(r, cx, cy, rx, ry, n=12, amp=0.35):
    pts = [(cx + rx * (1 + r.uniform(-amp, amp)) * math.cos(2 * math.pi * k / n),
            cy + ry * (1 + r.uniform(-amp, amp)) * math.sin(2 * math.pi * k / n)) for k in range(n)]
    return suave(pts)


# =========================================================================== FONDOS DE ÓRBITA
def bg_amanecer_orbital(n="bg_amanecer_orbital", fase=1.0, sem=1201):
    """El Sol asoma por el borde de la Tierra (1080×1920). Sol en (720, 700) sobre el limbo, como el fondo antiguo.
    Arriba, espacio con estrellas y nebulosa tenue; abajo, la Tierra de noche con nubes rozadas por la luz y ciudades."""
    L = IE.Lienzo(n, 1080, 1920, sem)
    r = random.Random(sem)
    sx, sy = 720, 700
    L.add(L.rect(L.lg((0, "#010208"), (0.25, "#040820"), (0.36, "#0a1438"), (0.37, "#0a1438"), (1, "#020410"))))
    L.add(L.brillo(260, 260, 520, 260, "#3a2a7a", 0.35, rot=-25), L.brillo(900, 180, 360, 200, "#1a3a7a", 0.3, rot=20))
    _estrellas(L, r, 240, 0, 690)
    R = 2600
    cx, cy = 540, 700 + R
    # halos de atmósfera (naranja cerca del Sol, azul lejos)
    L.add(f'<circle cx="{cx}" cy="{cy}" r="{R + 90}" fill="{L.rgu(cx, cy, R + 90, R + 90, (0.95, "#2a6aff", 0), (0.985, "#4a9aff", 0.35), (1, "#4a9aff", 0))}"/>')
    L.add(L.luz(sx, sy - 10, 820 * fase, 150 * fase, "#ff9a4a", 0.9))
    cl = L.clip(_circ(cx, cy, R))
    L.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#071636"/>', f'<g clip-path="{cl}">',
          L.rect(L.lg((0, "#1a3a78"), (0.06, "#0c2252"), (0.3, "#061636"), (1, "#020818")), y=690, h=1240))
    # nubes en perspectiva: finas cerca del limbo, grandes abajo; la luz rasante dora las de cerca del Sol
    o = ['<g filter="url(#blur8)">']
    for k in range(120):
        y = 712 + (r.random() ** 1.6) * 1200
        x = r.uniform(-120, 1180)
        s = 0.3 + (y - 700) / 500
        dist = math.hypot(x - sx, (y - sy) * 2.2)
        cal = max(0.0, 1 - dist / (700 * fase))
        col = mix("#3a5a8a", "#ffb878", cal)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(40, 150) * s:.0f}" ry="{r.uniform(4, 12) * s:.0f}" fill="{col}" '
                 f'opacity="{0.25 + 0.55 * cal + r.uniform(0, 0.15):.2f}"/>')
    o.append("</g>")
    L.add("".join(o))
    for _ in range(220):   # ciudades en el lado de noche (lejos del Sol)
        x, y = r.uniform(-20, 1100), 760 + (r.random() ** 1.3) * 1160
        if math.hypot(x - sx, (y - sy) * 2) < 600 * fase:
            continue
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(0.8, 2.6) * (0.5 + (y - 700) / 900):.1f}" fill="#ffcf7a" opacity="{r.uniform(0.3, 0.85):.2f}"/>')
    # crepúsculo: banda cálida a lo largo del limbo junto al Sol
    L.add(L.brillo(sx, sy + 40, 640 * fase, 90, "#ff8a3a", 0.55), L.brillo(sx, sy + 140, 420 * fase, 120, "#ff7a3a", 0.2), "</g>")
    # limbo: línea fina de atmósfera (azul y, junto al Sol, naranja)
    L.add(f'<circle cx="{cx}" cy="{cy}" r="{R + 6}" fill="none" stroke="#7ad0ff" stroke-width="7" opacity="0.8" filter="url(#blur8)"/>',
          f'<circle cx="{cx}" cy="{cy}" r="{R + 2}" fill="none" stroke="#d8f2ff" stroke-width="3" opacity="0.85"/>')
    L.add(L.brillo(sx, sy, 560 * fase, 26 * fase, "#ffc070", 0.95))
    # el Sol: núcleo, halo, destello horizontal, rayos y reflejos internos de la lente
    L.add(L.luz(sx, sy, 520 * fase, 520 * fase, "#ffb060", 0.55),
          L.brillo(sx, sy, 210 * fase, 210 * fase, "#fff4d8", 1.0, nucleo=0.18),
          f'<circle cx="{sx}" cy="{sy}" r="{46 * fase:.0f}" fill="#fffdf4"/>',
          L.brillo(sx, sy, 760 * fase, 9 * fase, "#fff8e8", 0.95),
          L.brillo(sx, sy, 7 * fase, 300 * fase, "#fff8e8", 0.7))
    for a in (35, -35):
        L.add(L.brillo(sx, sy, 240 * fase, 4, "#fff4e0", 0.55, rot=a))
    for k, (t, rr, c) in enumerate(((0.35, 40, "#7ad0ff"), (0.55, 70, "#ff9a4a"), (0.8, 26, "#b8ff8a"), (1.1, 110, "#6a8aff"))):
        x, y = sx + (540 - sx) * t * 2.2, sy + (1250 - sy) * t * 1.1
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr * fase:.0f}" fill="{c}" opacity="0.05"/>',
              f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr * fase:.0f}" fill="none" stroke="{c}" stroke-width="3" opacity="0.09"/>')
    L.add(L.oscuridad(sx - 60, 900, 900, 1300, "#01020a", 0.55, 0, 0.1))
    L.guardar(ilus.OUT, n)
    return _a(n)


def _tierra_dia(L, r, cx, cy, R, ylim):
    """Superficie de día vista desde la órbita, dentro del disco: océano, tierras en perspectiva y campos de nubes."""
    cl = L.clip(_circ(cx, cy, R))
    L.add(f'<circle cx="{cx}" cy="{cy}" r="{R + 70}" fill="{L.rgu(cx, cy, R + 70, R + 70, (0.95, "#5ab0ff", 0), (0.975, "#8ad4ff", 0.7), (1, "#8ad4ff", 0))}"/>')
    L.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#0e4a96"/>', f'<g clip-path="{cl}">',
          L.rect(L.lg((0, "#5ab4f0"), (0.05, "#2a7ac8"), (0.3, "#155aa8"), (1, "#0a3a7a")), y=ylim - 10, h=1940 - ylim))
    # tierras (pardas y verdes), aplastadas por la perspectiva
    for x, y, rr, c in ((180, ylim + 160, 260, "#a8905a"), (820, ylim + 90, 300, "#8a9a52"), (640, ylim + 620, 380, "#6a8a42"),
                        (120, ylim + 1000, 330, "#b89a62"), (980, ylim + 1150, 280, "#7a9a4a")):
        k = 0.18 + (y - ylim) / 2200
        g = L.rgu(x - rr * 0.2, y - rr * k * 0.2, rr * 1.1, rr * k * 1.2, (0, mix(c, "#ffffff", 0.2), 1), (0.6, c, 1), (1, mix(c, "#2a3a1a", 0.4), 1))
        L.add(f'<path d="{_manchas(r, x, y, rr, rr * k, 16, 0.3)}" fill="{g}"/>')
        for _ in range(6):   # sierras y ríos
            xx, yy = x + r.uniform(-0.6, 0.6) * rr, y + r.uniform(-0.5, 0.5) * rr * k
            L.add(f'<path d="M{xx:.0f} {yy:.0f} q{r.uniform(20, 60):.0f} {r.uniform(-6, 6):.0f} {r.uniform(60, 120):.0f} {r.uniform(-4, 4):.0f}" stroke="#5a4a2a" '
                  f'stroke-width="{2 + 6 * k:.1f}" fill="none" opacity="0.35"/>')
    # nubes: bandas finas lejos, cúmulos grandes cerca, con sombra propia
    o = ['<g filter="url(#blur8)">']
    for _ in range(150):
        y = ylim + 10 + (r.random() ** 1.5) * (1920 - ylim)
        x = r.uniform(-120, 1200)
        s = 0.25 + (y - ylim) / 600
        rx, ry = r.uniform(40, 120) * s, r.uniform(6, 18) * s
        o.append(f'<ellipse cx="{x + rx * 0.08:.0f}" cy="{y + ry * 0.6:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="#0a2a5a" opacity="0.25"/>'
                 f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="#ffffff" opacity="{r.uniform(0.5, 0.92):.2f}"/>')
    o.append("</g>")
    L.add("".join(o))
    # bruma azul cerca del limbo y sombra hacia abajo
    L.add(L.rect(L.lg((0, "#cfeaff", 0.75), (0.07, "#8ac8ff", 0.35), (0.3, "#000000", 0), (1, "#00081a", 0.35)), y=ylim - 6, h=1940 - ylim), "</g>")
    L.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#e8f8ff" stroke-width="4" opacity="0.9"/>')


def bg_orbita(n="bg_orbita", sem=1202):
    """La Tierra de día desde la órbita (1080×1920): limbo curvo en y≈580, atmósfera azul, tierras, nubes y espacio negro."""
    L = IE.Lienzo(n, 1080, 1920, sem)
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#010208"), (0.2, "#040a24"), (0.3, "#0a1a44"), (1, "#0a1a44"))))
    L.add(L.brillo(820, 200, 420, 220, "#2a2a6a", 0.3, rot=-15))
    _estrellas(L, r, 120, 0, 560, rmax=2.0)
    R = 2400
    _tierra_dia(L, r, 540, 580 + R, R, 580)
    L.add(L.luz(160, 300, 600, 500, "#fff4d8", 0.25))
    L.add(L.oscuridad(540, 1000, 900, 1300, "#01030c", 0.45, 0, 0.08))
    L.guardar(ilus.OUT, n)
    return _a(n)


def bg_noche(n="bg_noche", sem=1203):
    """La Tierra de noche desde la órbita (1080×1920): luces de ciudades en racimos y costas, relámpagos en las nubes,
    línea verde del brillo del aire sobre el limbo y estrellas."""
    L = IE.Lienzo(n, 1080, 1920, sem)
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#010206"), (0.3, "#030616"), (1, "#020410"))))
    L.add(L.brillo(300, 260, 420, 220, "#2a1a5a", 0.3, rot=20))
    _estrellas(L, r, 300, 0, 590)
    R = 2400
    cx, cy = 540, 600 + R
    cl = L.clip(_circ(cx, cy, R))
    L.add(f'<circle cx="{cx}" cy="{cy}" r="{R + 40}" fill="{L.rgu(cx, cy, R + 40, R + 40, (0.97, "#3aff9a", 0), (0.988, "#5aff9a", 0.4), (1, "#5aff9a", 0))}"/>',
          f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#03081a"/>', f'<g clip-path="{cl}">',
          L.rect(L.lg((0, "#0e1e44"), (0.1, "#060f2a"), (1, "#01040e")), y=590, h=1340))
    for x, y, rr in ((200, 760, 260), (800, 700, 300), (600, 1250, 420), (150, 1650, 360), (950, 1600, 300)):
        k = 0.18 + (y - 600) / 2200
        L.add(f'<path d="{_manchas(r, x, y, rr, rr * k, 16, 0.3)}" fill="#0a1424"/>')
        o = []
        for _ in range(int(rr * 0.6)):   # luces: racimos en la tierra
            a = r.uniform(0, 2 * math.pi)
            d = r.random() ** 0.7
            xx, yy = x + math.cos(a) * rr * d * 0.9, y + math.sin(a) * rr * k * d * 0.9
            s = 0.5 + (y - 600) / 900
            o.append(f'<circle cx="{xx:.0f}" cy="{yy:.0f}" r="{r.uniform(0.6, 2.2) * s:.1f}" fill="{r.choice(["#ffcf7a", "#ffb04a", "#fff0c0"])}" opacity="{r.uniform(0.35, 0.95):.2f}"/>')
        for _ in range(5):   # ciudades grandes con halo
            xx, yy = x + r.uniform(-0.6, 0.6) * rr, y + r.uniform(-0.5, 0.5) * rr * k
            o.append(L.brillo(xx, yy, 40 * (0.5 + (y - 600) / 900), 14 * (0.5 + (y - 600) / 900), "#ffc060", 0.6))
        L.add("".join(o))
    o = ['<g filter="url(#blur8)">']
    for _ in range(70):
        y = 610 + (r.random() ** 1.5) * 1300
        x = r.uniform(-100, 1180)
        s = 0.25 + (y - 600) / 600
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(50, 130) * s:.0f}" ry="{r.uniform(6, 16) * s:.0f}" fill="#4a5a8a" opacity="{r.uniform(0.12, 0.3):.2f}"/>')
    o.append("</g>")
    L.add("".join(o))
    for x, y in ((380, 1000), (860, 1420)):   # relámpagos dentro de las nubes
        L.add(L.brillo(x, y, 110, 40, "#cfe4ff", 0.6), L.brillo(x, y, 30, 12, "#ffffff", 0.9))
    L.add(L.rect(L.lg((0, "#3a7aff", 0.35), (0.04, "#1a3aaa", 0.1), (0.2, "#000000", 0)), y=590, h=1340), "</g>")
    L.add(f'<circle cx="{cx}" cy="{cy}" r="{R + 1}" fill="none" stroke="#5aa0ff" stroke-width="4" opacity="0.6"/>',
          f'<circle cx="{cx}" cy="{cy}" r="{R + 22}" fill="none" stroke="#6aff9a" stroke-width="4" opacity="0.35" filter="url(#blur8)"/>')
    L.add(L.oscuridad(540, 1000, 900, 1300, "#010208", 0.5, 0, 0.08))
    L.guardar(ilus.OUT, n)
    return _a(n)


def bg_londres_noche(n="bg_londres_noche", sem=1204):
    """Ciudad junto a un río al anochecer (1080×1920), genérica: cielo azul a malva, edificios lejanos en la bruma, edificios
    medios con ventanas encendidas, puente con farolas y el río con reflejos. Muelle en y≈1600 (base de la torre)."""
    L = IE.Lienzo(n, 1080, 1920, sem)
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#060a26"), (0.35, "#1a1e4e"), (0.62, "#4a3a6e"), (0.78, "#c07a6a"), (0.84, "#e8a070"), (1, "#3a2a40"))))
    _estrellas(L, r, 90, 0, 700, rmax=1.8)
    L.add(f'<circle cx="230" cy="360" r="46" fill="#fff6e0"/>', L.brillo(230, 360, 160, 160, "#fff0c8", 0.35))
    # capa lejana: siluetas azuladas en la bruma
    for capa, (yb, col, op, hmin, hmax) in enumerate(((1520, "#5a5a8a", 0.7, 120, 360), (1560, "#2e2a52", 0.95, 160, 520))):
        x = -30
        while x < 1110:
            wd, hg = r.uniform(50, 130), r.uniform(hmin, hmax)
            L.add(f'<rect x="{x:.0f}" y="{yb - hg:.0f}" width="{wd:.0f}" height="{hg + 40:.0f}" fill="{col}" opacity="{op}"/>')
            if r.random() < 0.25:   # cúpula o tejado a dos aguas
                L.add(f'<path d="M{x:.0f} {yb - hg:.0f} L{x + wd / 2:.0f} {yb - hg - wd * 0.45:.0f} L{x + wd:.0f} {yb - hg:.0f} Z" fill="{col}" opacity="{op}"/>')
            if capa == 1:
                for _ in range(int(hg / 26)):
                    L.add(f'<rect x="{x + r.uniform(6, wd - 14):.0f}" y="{yb - r.uniform(14, hg - 10):.0f}" width="7" height="10" fill="#ffd88a" opacity="{r.uniform(0.35, 0.95):.2f}"/>')
            x += wd + r.uniform(-6, 14)
        L.add(L.bruma(yb - 30, 140, "#c89a9a", 0.35 - capa * 0.15))
    # muelle y puente
    L.add(f'<rect x="0" y="1560" width="1080" height="60" fill="{L.lg((0, "#5a4a4a"), (1, "#241c24"))}"/>')
    for x in range(30, 1080, 120):
        L.add(f'<rect x="{x}" y="1500" width="6" height="62" fill="#1a1420"/>', f'<circle cx="{x + 3}" cy="1498" r="9" fill="#ffe2a0"/>',
              L.brillo(x + 3, 1498, 46, 46, "#ffcf7a", 0.55))
    # río con reflejos verticales de las luces
    L.add(f'<rect x="0" y="1620" width="1080" height="300" fill="{L.lg((0, "#3a2a4a"), (0.4, "#1a1630"), (1, "#0a0a18"))}"/>')
    for _ in range(140):
        x = r.uniform(0, 1080)
        y = r.uniform(1630, 1910)
        L.add(f'<rect x="{x:.0f}" y="{y:.0f}" width="{r.uniform(14, 70):.0f}" height="3" fill="{r.choice(["#ffd88a", "#e8a070", "#8a7ab8"])}" opacity="{r.uniform(0.15, 0.5):.2f}"/>')
    for x in range(33, 1080, 120):
        L.add(f'<rect x="{x - 4}" y="1630" width="8" height="160" fill="{L.lg((0, "#ffcf7a", 0.5), (1, "#ffcf7a", 0))}"/>')
    L.add(L.luz(540, 1100, 700, 800, "#ffc890", 0.18))
    L.add(L.oscuridad(540, 1050, 900, 1200, "#05040c", 0.6, 0, 0.1))
    L.guardar(ilus.OUT, n)
    return _a(n)


# =========================================================================== LA ESTACIÓN
def _panel(z, x, y0, y1, w, sem):
    """Ala de paneles solares (vertical, de y0 a y1): células doradas con rejilla, reflejo del Sol y borde."""
    ya, yb = min(y0, y1), max(y0, y1)
    g = z.lin((x - w / 2, ya), (x + w / 2, yb), [(0, "#f2c06a"), (0.35, "#c8862e"), (0.7, "#8a4e18"), (1, "#5a2e0c")])
    z(f'<rect x="{F(x - w / 2)}" y="{F(ya)}" width="{F(w)}" height="{F(yb - ya)}" fill="{g}"/>')
    n = int((yb - ya) / 14)
    for k in range(1, n):
        yy = ya + (yb - ya) * k / n
        z(f'<path d="M{F(x - w / 2)} {F(yy)} L{F(x + w / 2)} {F(yy)}" stroke="#4a2608" stroke-width="1.6" opacity="0.6"/>')
    for t in (0.25, 0.5, 0.75):
        z(f'<path d="M{F(x - w / 2 + w * t)} {F(ya)} L{F(x - w / 2 + w * t)} {F(yb)}" stroke="#4a2608" stroke-width="1.2" opacity="0.5"/>')
    z(f'<rect x="{F(x - w / 2)}" y="{F(ya)}" width="{F(w)}" height="{F(yb - ya)}" fill="{z.lin((x - w / 2, ya), (x + w / 2, yb), [(0, "#ffffff", 0.0), (0.42, "#fff2d0", 0.0), (0.5, "#fff2d0", 0.45), (0.58, "#fff2d0", 0.0), (1, "#ffffff", 0)])}"/>',
      f'<rect x="{F(x - w / 2)}" y="{F(ya)}" width="{F(w)}" height="{F(yb - ya)}" fill="none" stroke="#3a1e08" stroke-width="3"/>',
      f'<path d="M{F(x)} {F(ya)} L{F(x)} {F(yb)}" stroke="#e8e8ea" stroke-width="5"/><path d="M{F(x - 1.5)} {F(ya)} L{F(x - 1.5)} {F(yb)}" stroke="#ffffff" stroke-width="1.5"/>')


def _cil(z, x0, y0, x1, y1, r, col="#eceef0"):
    """Módulo cilíndrico con volumen (luz arriba-izquierda), anillos y tapas."""
    a = math.atan2(y1 - y0, x1 - x0)
    nx, ny = -math.sin(a) * r, math.cos(a) * r
    if nx + ny > 0:
        nx, ny = -nx, -ny
    pts = [(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)]
    g = z.lin((x0 + nx, y0 + ny), (x0 - nx, y0 - ny), [(0, "#ffffff"), (0.25, col), (0.7, "#9aa0a8"), (0.92, "#5a6068"), (1, "#cfefff")])
    z(f'<path d="M{F(pts[0][0])} {F(pts[0][1])} L{F(pts[1][0])} {F(pts[1][1])} L{F(pts[2][0])} {F(pts[2][1])} L{F(pts[3][0])} {F(pts[3][1])} Z" fill="{g}"/>')
    Lg = math.hypot(x1 - x0, y1 - y0)
    for k in range(1, int(Lg // 34)):
        t = k * 34 / Lg
        cx, cy = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        z(f'<path d="M{F(cx + nx)} {F(cy + ny)} L{F(cx - nx)} {F(cy - ny)}" stroke="#7a8088" stroke-width="1.6" opacity="0.45"/>')
    for (cx, cy) in ((x0, y0), (x1, y1)):
        z(f'<ellipse cx="{F(cx)}" cy="{F(cy)}" rx="{F(r * 0.3)}" ry="{F(r)}" transform="rotate({F(math.degrees(a))} {F(cx)} {F(cy)})" fill="#c8ccd2" stroke="#6a7078" stroke-width="2"/>')


def iss(n="iss"):
    """La Estación Espacial (genérica, sin banderas ni logotipos) vista desde arriba, 1200×700: viga con celosía, ocho alas
    de paneles solares dorados, radiadores blancos, módulos con volumen y brazo robótico. Luz del Sol desde arriba a la
    izquierda; luces de posición roja y verde."""
    z = Lz(n, 1200, 700, **SOL)
    r = random.Random(7)
    for x in (130, 290, 910, 1070):     # sombra suave de las alas sobre nada: halo para despegar del fondo
        z(f'<rect x="{x - 80}" y="40" width="160" height="620" fill="{z.rad((x, 350), 340, [(0, "#000000", 0.25), (1, "#000000", 0)])}"/>')
    for x in (130, 290, 910, 1070):
        _panel(z, x, 335, 40, 118, x)
        _panel(z, x, 365, 660, 118, x + 1)
        z(f'<rect x="{x - 24}" y="328" width="48" height="44" rx="6" fill="{z.lin((0, 328), (0, 372), [(0, "#c8ccd2"), (1, "#4a5058")])}"/>')
    # viga con celosía
    z(f'<rect x="40" y="336" width="1120" height="28" fill="{z.lin((0, 336), (0, 364), [(0, "#f4f6f8"), (0.4, "#b8bec6"), (1, "#5a6068")])}"/>')
    for x in range(44, 1156, 24):
        z(f'<path d="M{x} 338 L{x + 24} 362 M{x + 24} 338 L{x} 362" stroke="#4a5058" stroke-width="1.8" opacity="0.8"/>')
    # radiadores
    for x, s in ((470, -1), (730, 1)):
        d = f"M{x} 364 L{x + s * 40} 560 L{x + s * 110} 560 L{x + s * 70} 364 Z"
        z(f'<path d="{d}" fill="{z.lin((x, 364), (x + s * 110, 560), [(0, "#ffffff"), (1, "#b8c0ca")])}" stroke="#8a929e" stroke-width="2"/>')
        for k in range(1, 7):
            yy = 364 + k * 28
            z(f'<path d="M{F(x + s * (k * 6))} {yy} L{F(x + s * (70 + k * 6))} {yy}" stroke="#9aa2ae" stroke-width="1.6"/>')
    # módulos
    _cil(z, 600, 90, 600, 336, 42)
    _cil(z, 600, 364, 600, 620, 42)
    _cil(z, 500, 190, 700, 190, 34)
    _cil(z, 520, 500, 680, 500, 32, "#e8e2d4")
    _cil(z, 640, 600, 560, 670, 26)
    z(f'<circle cx="600" cy="350" r="52" fill="{z.rad((585, 335), 60, [(0, "#ffffff"), (0.6, "#c8ccd2"), (1, "#5a6068")])}" stroke="#5a6068" stroke-width="2"/>',
      '<circle cx="600" cy="350" r="24" fill="#2a3a52"/>', f'<circle cx="600" cy="350" r="22" fill="{z.rad((592, 342), 26, [(0, "#9ad8ff"), (1, "#1a3a6a")])}"/>',
      '<circle cx="593" cy="343" r="6" fill="#ffffff" opacity="0.8"/>')
    # brazo robótico
    z('<path d="M650 300 L780 210 L850 270" stroke="#e8eaee" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      '<path d="M650 300 L780 210 L850 270" stroke="#7a8088" stroke-width="3" fill="none"/>',
      '<circle cx="780" cy="210" r="11" fill="#5a6068"/><circle cx="852" cy="272" r="9" fill="#3a3e46"/>')
    for _ in range(10):   # mantas térmicas doradas y detalles
        x, y = r.uniform(560, 640), r.uniform(120, 600)
        z(f'<rect x="{x:.0f}" y="{y:.0f}" width="{r.uniform(8, 16):.0f}" height="{r.uniform(8, 20):.0f}" fill="{r.choice(["#d8a84a", "#8a929e", "#e8e2d4"])}" opacity="0.8"/>')
    z(f'<circle cx="42" cy="350" r="8" fill="#ff4a3a"/>', f'<circle cx="42" cy="350" r="22" fill="{z.rad((42, 350), 22, [(0, "#ff4a3a", 0.6), (1, "#ff4a3a", 0)])}"/>',
      f'<circle cx="1158" cy="350" r="8" fill="#4aff7a"/>', f'<circle cx="1158" cy="350" r="22" fill="{z.rad((1158, 350), 22, [(0, "#4aff7a", 0.6), (1, "#4aff7a", 0)])}"/>')
    return _guardar(z)


# =========================================================================== OBJETOS
def _tierra_lz(z, cx, cy, R, sem, simetrica=True):
    r = random.Random(sem)
    cl = z.clip(_circ(cx, cy, R))
    z(f'<circle cx="{cx}" cy="{cy}" r="{F(R * 1.08)}" fill="{z.rad((cx, cy), R * 1.08, [(0.88, "#6ab8ff", 0), (0.93, "#8ad0ff", 0.75), (1, "#8ad0ff", 0)])}"/>',
      f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((cx, cy), R, [(0, "#3a9ae8"), (0.6, "#1a62b8"), (1, "#0a2a6a")])}"/>', f'<g clip-path="{cl}">')
    for _ in range(7):
        x, y = cx + r.uniform(-0.75, 0.75) * R, cy + r.uniform(-0.75, 0.75) * R
        rr = r.uniform(0.14, 0.32) * R
        z(f'<path d="{_manchas(r, x, y, rr, rr * r.uniform(0.6, 1.0), 12, 0.38)}" fill="{z.rad((x - rr * 0.3, y - rr * 0.3), rr * 1.3, [(0, "#b8c070"), (0.5, "#5a9a3e"), (1, "#a8804a")])}"/>')
    z('<g filter="url(#blur8)">')
    for _ in range(26):
        x, y = cx + r.uniform(-1, 1) * R, cy + r.uniform(-1, 1) * R
        ln = r.uniform(0.15, 0.45) * R
        z(f'<path d="M{F(x)} {F(y)} q{F(ln * 0.5)} {F(r.uniform(-14, 14))} {F(ln)} {F(r.uniform(-8, 8))}" stroke="#ffffff" stroke-width="{F(r.uniform(6, 16))}" '
          f'fill="none" opacity="{r.uniform(0.5, 0.9):.2f}" stroke-linecap="round"/>')
    z("</g>")
    if simetrica:   # oscurecimiento del borde igual por todos lados (gira sin que la luz gire)
        z(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((cx, cy), R, [(0, "#000000", 0), (0.7, "#000000", 0.05), (0.92, "#001030", 0.4), (1, "#001030", 0.7)])}"/>')
    z("</g>", f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#bfe8ff" stroke-width="3" opacity="0.8"/>')


def tierra_hd(n="tierra_hd"):
    """La Tierra entera (600×600), para girar con el motor: oscurecida igual por todo el borde (la luz no gira)."""
    z = Lz(n, 600, 600, **SOL)
    _tierra_lz(z, 300, 300, 270, 31)
    return _guardar(z, textura=False)


def sol_espacio(n="sol_espacio"):
    """El Sol visto desde el espacio (700×700): disco blanco-amarillo con granulado, corona y rayos de difracción."""
    z = Lz(n, 700, 700, **SOL)
    r = random.Random(5)
    z(f'<circle cx="350" cy="350" r="340" fill="{z.rad((350, 350), 340, [(0, "#fff4c8", 0.9), (0.35, "#ffc860", 0.45), (0.7, "#ff8a3a", 0.12), (1, "#ff8a3a", 0)])}"/>')
    for a in range(0, 180, 30):
        z(f'<ellipse cx="350" cy="350" rx="330" ry="5" fill="{z.rad((350, 350), 330, [(0, "#ffffff", 0.8), (1, "#ffffff", 0)])}" transform="rotate({a} 350 350)"/>')
    z(f'<circle cx="350" cy="350" r="150" fill="{z.rad((330, 330), 160, [(0, "#ffffff"), (0.55, "#fff2b0"), (0.85, "#ffc84a"), (1, "#ff9a2a")])}"/>')
    cl = z.clip(_circ(350, 350, 150))
    z(f'<g clip-path="{cl}">')
    for _ in range(140):
        x, y = r.uniform(200, 500), r.uniform(200, 500)
        z(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(4, 10):.0f}" fill="#ffffff" opacity="{r.uniform(0.08, 0.25):.2f}"/>')
    z("</g>", f'<circle cx="350" cy="350" r="150" fill="none" stroke="#fff8e0" stroke-width="4" opacity="0.8"/>')
    return _guardar(z, textura=False)


def ventanilla(n="ventanilla"):
    """Ojo de buey de la estación (900×900): marco metálico con volumen y tornillos, cristal con la Tierra y el amanecer en el
    limbo, reflejos del cristal."""
    z = Lz(n, 900, 900, **LED)
    r = random.Random(11)
    z(f'<circle cx="450" cy="450" r="440" fill="{z.rad((450, 450), 440, [(0.85, "#000000", 0.4), (1, "#000000", 0)])}"/>',
      f'<circle cx="450" cy="450" r="420" fill="{z.lin((140, 120), (760, 780), [(0, "#f4f6f8"), (0.4, "#b8bec6"), (0.85, "#5a606a"), (1, "#3a3e46")])}"/>',
      f'<circle cx="450" cy="450" r="372" fill="{z.lin((760, 780), (140, 120), [(0, "#e8ecf0"), (0.5, "#8a929e"), (1, "#3a3e46")])}"/>')
    for k in range(16):
        a = k * math.pi / 8
        x, y = 450 + 396 * math.cos(a), 450 + 396 * math.sin(a)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="12" fill="{z.rad((x - 4, y - 4), 14, [(0, "#ffffff"), (0.5, "#9aa2ae"), (1, "#3a3e46")])}"/>')
    cl = z.clip(_circ(450, 450, 340))
    z(f'<g clip-path="{cl}"><rect width="900" height="900" fill="#02030c"/>')
    for _ in range(50):
        z(f'<circle cx="{r.uniform(110, 790):.0f}" cy="{r.uniform(110, 470):.0f}" r="{r.uniform(0.8, 2.4):.1f}" fill="#ffffff" opacity="{r.uniform(0.3, 0.9):.2f}"/>')
    R = 1100
    cx, cy = 450, 560 + R
    z(f'<circle cx="{cx}" cy="{cy}" r="{R + 40}" fill="{z.rad((cx, cy), R + 40, [(0.96, "#4aa0ff", 0), (0.985, "#8ad4ff", 0.8), (1, "#8ad4ff", 0)])}"/>',
      f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.lin((0, 560), (0, 900), [(0, "#6ab8f0"), (0.15, "#2a7ac8"), (1, "#0a3070")])}"/>')
    z('<g filter="url(#blur8)">')
    for _ in range(40):
        y = 580 + r.random() ** 1.4 * 330
        s = 0.4 + (y - 560) / 200
        z(f'<ellipse cx="{r.uniform(80, 820):.0f}" cy="{y:.0f}" rx="{r.uniform(30, 80) * s:.0f}" ry="{r.uniform(5, 10) * s:.0f}" fill="#ffffff" opacity="{r.uniform(0.5, 0.9):.2f}"/>')
    z("</g>")
    z(f'<path d="M{cx - R} {cy} A{R} {R} 0 0 1 {cx + R} {cy}" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.8"/>')
    z(f'<ellipse cx="640" cy="565" rx="240" ry="40" fill="{z.rad((640, 565), 240, [(0, "#fff4d8", 0.95), (0.3, "#ffb060", 0.6), (1, "#ff8a3a", 0)])}"/>',
      '<circle cx="640" cy="562" r="20" fill="#fffdf0"/>', "</g>")
    # cristal: reflejos y sombra interior del marco
    z(f'<circle cx="450" cy="450" r="340" fill="{z.rad((450, 450), 340, [(0.85, "#000000", 0), (1, "#000000", 0.55)])}"/>',
      '<path d="M210 330 Q280 200 420 160" stroke="#ffffff" stroke-width="22" stroke-linecap="round" opacity="0.28" fill="none"/>',
      '<path d="M220 400 Q230 370 250 345" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity="0.25" fill="none"/>',
      '<circle cx="450" cy="450" r="340" fill="none" stroke="#2a2e36" stroke-width="10"/>')
    return _guardar(z)


def velocimetro(n="velocimetro"):
    """Indicador de velocidad de la consola (800×520): placa metálica con tornillos y esfera redonda con escala de izquierda
    a derecha por arriba (zona roja al final). Pivote en el centro del lienzo (400, 260). Sin letras ni números."""
    z = Lz(n, 800, 520, **LED)
    z(f'<rect x="20" y="10" width="760" height="500" rx="40" fill="{z.lin((20, 10), (780, 510), [(0, "#d8dde4"), (0.5, "#9aa2ae"), (1, "#5a606a")])}"/>',
      '<rect x="20" y="10" width="760" height="500" rx="40" fill="none" stroke="#3a3e46" stroke-width="3"/>')
    for x, y in ((60, 50), (740, 50), (60, 470), (740, 470)):
        z(f'<circle cx="{x}" cy="{y}" r="11" fill="{z.rad((x - 3, y - 3), 12, [(0, "#ffffff"), (1, "#4a5058")])}"/>',
          f'<path d="M{x - 6} {y} L{x + 6} {y}" stroke="#3a3e46" stroke-width="2.5"/>')
    z(f'<circle cx="400" cy="260" r="250" fill="{z.lin((200, 40), (600, 480), [(0, "#f4f6f8"), (1, "#4a5058")])}"/>',
      f'<circle cx="400" cy="260" r="232" fill="{z.rad((400, 230), 250, [(0, "#1a2a44"), (0.8, "#0a1222"), (1, "#05080f")])}"/>')
    # escala: de 180° (izquierda) a 360° (derecha) pasando por arriba
    for k in range(41):
        a = math.radians(180 + k * 4.5)
        r0 = 200 if k % 5 == 0 else 212
        col = "#ff4a3a" if k >= 33 else "#e8f4ff"
        z(f'<path d="M{F(400 + r0 * math.cos(a))} {F(260 + r0 * math.sin(a))} L{F(400 + 226 * math.cos(a))} {F(260 + 226 * math.sin(a))}" '
          f'stroke="{col}" stroke-width="{6 if k % 5 == 0 else 3}" stroke-linecap="round"/>')
    a0, a1 = math.radians(180 + 33 * 4.5), math.radians(360)
    z(f'<path d="M{F(400 + 186 * math.cos(a0))} {F(260 + 186 * math.sin(a0))} A186 186 0 0 1 {F(400 + 186 * math.cos(a1))} {F(260 + 186 * math.sin(a1))}" stroke="#ff3a2a" stroke-width="14" fill="none" opacity="0.85"/>')
    a2 = math.radians(180)
    z(f'<path d="M{F(400 + 186 * math.cos(a2))} {F(260 + 186 * math.sin(a2))} A186 186 0 0 1 {F(400 + 186 * math.cos(a0))} {F(260 + 186 * math.sin(a0))}" stroke="#2ff3ff" stroke-width="6" fill="none" opacity="0.6"/>')
    z(f'<rect x="300" y="330" width="200" height="70" rx="12" fill="#02060c" stroke="#3a4a5a" stroke-width="3"/>',
      f'<rect x="306" y="336" width="188" height="58" rx="9" fill="{z.lin((0, 336), (0, 394), [(0, "#0a3a2a"), (1, "#052016")])}"/>')
    for k in range(5):
        z(f'<circle cx="{330 + k * 35}" cy="430" r="7" fill="{["#4aff7a", "#4aff7a", "#ffd23f", "#ff9a3a", "#ff3a2a"][k]}" opacity="0.9"/>')
    z('<path d="M220 120 Q300 60 420 52" stroke="#ffffff" stroke-width="14" stroke-linecap="round" opacity="0.15" fill="none"/>',
      f'<circle cx="400" cy="260" r="232" fill="none" stroke="{z.lin((200, 40), (600, 480), [(0, "#000000", 0.6), (1, "#cfefff", 0.5)])}" stroke-width="8"/>')
    return _guardar(z)


def aguja_vel(n="aguja_vel"):
    """Aguja del indicador (600×60): pivote en el centro, apunta a la derecha con rot=0 (punta en x=575)."""
    z = Lz(n, 600, 60, **LED)
    z('<path d="M230 30 L300 20 L575 28 L578 30 L575 32 L300 40 Z" fill="#000000" opacity="0.35" transform="translate(4 5)"/>',
      f'<path d="M230 30 L300 19 L575 28 L578 30 L575 32 L300 41 Z" fill="{z.lin((0, 19), (0, 41), [(0, "#ff8a7a"), (0.45, "#e8291e"), (1, "#7a0e08")])}"/>',
      '<path d="M300 22 L575 29" stroke="#ffd0c8" stroke-width="2" opacity="0.8"/>',
      f'<circle cx="300" cy="30" r="24" fill="{z.rad((292, 22), 28, [(0, "#ffffff"), (0.5, "#9aa2ae"), (1, "#2a2e36")])}"/>',
      '<circle cx="300" cy="30" r="8" fill="#1a1e26"/>')
    return _guardar(z, textura=False)


def campo_futbol(n="campo_futbol"):
    """Campo de fútbol americano visto desde arriba, en vertical (560×1160): césped a franjas con textura, líneas de yardas,
    marcas, zonas de anotación de color y postes amarillos. Sin números ni logotipos."""
    z = Lz(n, 560, 1160, **SOL)
    r = random.Random(3)
    z(f'<rect x="0" y="0" width="560" height="1160" rx="10" fill="#1e5a2a"/>')
    for k in range(20):
        z(f'<rect x="20" y="{20 + k * 56:.0f}" width="520" height="56" fill="{"#3a9a48" if k % 2 else "#2e8a3e"}"/>')
    z(f'<rect x="20" y="20" width="520" height="96" fill="{z.lin((0, 20), (0, 116), [(0, "#2a5a9a"), (1, "#1e4a86")])}"/>',
      f'<rect x="20" y="1044" width="520" height="96" fill="{z.lin((0, 1044), (0, 1140), [(0, "#9a2a3a"), (1, "#7a1e2c")])}"/>')
    for _ in range(900):
        x, y = r.uniform(22, 538), r.uniform(22, 1138)
        z(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(-1.5, 1.5):.1f} 4" stroke="{r.choice(["#5ac06a", "#1e6a2a"])}" stroke-width="1.2" opacity="0.35"/>')
    for k in range(11):
        y = 116 + k * 92.8
        z(f'<path d="M20 {y:.1f} H540" stroke="#ffffff" stroke-width="{6 if k % 5 == 0 else 3.5}" opacity="0.92"/>')
    for k in range(10):
        for j in range(1, 5):
            y = 116 + k * 92.8 + j * 18.56
            for x in (22, 175, 385, 538):
                z(f'<path d="M{x - 7} {y:.1f} H{x + 7}" stroke="#ffffff" stroke-width="2.4" opacity="0.85"/>')
    z('<rect x="20" y="20" width="520" height="1120" fill="none" stroke="#ffffff" stroke-width="8"/>')
    for y, s in ((12, -1), (1148, 1)):
        z(f'<path d="M250 {y} H310 M280 {y} V{y - s * 0}" stroke="#ffd23f" stroke-width="7" stroke-linecap="round"/>',
          f'<circle cx="280" cy="{y}" r="7" fill="#e8b020"/>')
    z(f'<rect width="560" height="1160" fill="{z.rad((180, 300), 900, [(0, "#ffffff", 0.12), (0.6, "#000000", 0), (1, "#000000", 0.35)])}"/>')
    return _guardar(z)


def torre_reloj(n="torre_reloj"):
    """Torre de reloj genérica de piedra (520×1400), al anochecer: fuste con pilastras y ventanas encendidas, cuerpo del reloj
    con esfera iluminada en (260, 335), chapitel de pizarra y luz de borde fría a la derecha. Sin copiar ningún edificio.
    Base en y=1400."""
    z = Lz(n, 520, 1400, luz=(-0.7, -0.5), rim="#a8c8ff")
    piedra = mat("#d8bc88", "#f2dcaa", "#7a5e3a")
    # fuste
    d = "M140 1400 L150 440 L370 440 L380 1400 Z"
    forma(z, d, piedra, (150, 800), (380, 800))
    for x in (175, 260, 345):    # pilastras
        z(f'<rect x="{x - 9}" y="450" width="18" height="950" fill="{z.lin((x - 9, 0), (x + 9, 0), [(0, "#fff0c8"), (0.5, "#c8a670"), (1, "#6a5030")])}" opacity="0.85"/>')
    r = random.Random(4)
    for fila in range(7):
        y = 520 + fila * 120
        for x in (217, 303):
            on = r.random() < 0.6
            z(f'<path d="M{x - 22} {y + 70} L{x - 22} {y + 18} Q{x} {y - 6} {x + 22} {y + 18} L{x + 22} {y + 70} Z" fill="{"#ffd27a" if on else "#2a2e4a"}"/>',
              f'<path d="M{x} {y + 6} L{x} {y + 70} M{x - 22} {y + 40} L{x + 22} {y + 40}" stroke="#4a3a24" stroke-width="3"/>')
            if on:
                z(f'<ellipse cx="{x}" cy="{y + 40}" rx="40" ry="50" fill="{z.rad((x, y + 40), 50, [(0, "#ffcf7a", 0.35), (1, "#ffcf7a", 0)])}"/>')
    for y in range(470, 1400, 36):   # hiladas de piedra
        z(f'<path d="M146 {y} L374 {y}" stroke="#6a5030" stroke-width="1.2" opacity="0.3"/>')
    # cuerpo del reloj
    d2 = "M120 445 L120 228 L400 228 L400 445 Z"
    forma(z, d2, piedra, (120, 300), (400, 300))
    z('<rect x="110" y="215" width="300" height="20" fill="#b89a68"/><rect x="110" y="440" width="300" height="16" fill="#9a7e52"/>')
    z(f'<circle cx="260" cy="335" r="150" fill="{z.rad((260, 335), 150, [(0, "#ffe8a8", 0.35), (1, "#ffe8a8", 0)])}"/>',
      f'<circle cx="260" cy="335" r="110" fill="{z.lin((160, 230), (360, 440), [(0, "#e8c070"), (1, "#6a4a1a")])}"/>',
      f'<circle cx="260" cy="335" r="98" fill="{z.rad((245, 315), 110, [(0, "#fffbe8"), (0.75, "#ffe8a8"), (1, "#c8a050")])}"/>')
    for k in range(12):
        a = k * math.pi / 6
        z(f'<path d="M{F(260 + 78 * math.cos(a))} {F(335 + 78 * math.sin(a))} L{F(260 + 92 * math.cos(a))} {F(335 + 92 * math.sin(a))}" stroke="#3a2a10" stroke-width="{6 if k % 3 == 0 else 3.5}"/>')
    # chapitel
    z(f'<path d="M100 230 L260 30 L420 230 Z" fill="{z.lin((100, 100), (420, 230), [(0, "#7a8aa0"), (0.5, "#3e4a5e"), (1, "#1e2430")])}"/>',
      '<path d="M260 30 L420 230" stroke="#a8c8ff" stroke-width="4" opacity="0.6"/>')
    for k in range(1, 6):
        y = 30 + k * 36
        w = (y - 30) / 200 * 160
        z(f'<path d="M{F(260 - w)} {y} L{F(260 + w)} {y}" stroke="#1a2030" stroke-width="2" opacity="0.5"/>')
    z('<path d="M260 30 L260 0" stroke="#d8b060" stroke-width="7"/><circle cx="260" cy="6" r="6" fill="#ffe08a"/>')
    # luz de borde fría a la derecha del fuste
    z(f'<path d="M370 440 L380 1400 L366 1400 L358 440 Z" fill="#a8c8ff" opacity="0.35"/>')
    return _guardar(z)


def manecillas(n="manecillas"):
    """Dos manecillas (220×220) que giran sobre el centro (110, 110), de metal oscuro con filo dorado."""
    z = Lz(n, 220, 220, **SOL)
    z('<path d="M106 112 L108 30 L110 22 L112 30 L114 112 Z" fill="#1a1408"/><path d="M110 24 L110 108" stroke="#c8a050" stroke-width="1.5"/>',
      '<path d="M108 106 L160 136 L163 140 L158 141 L106 114 Z" fill="#1a1408"/><path d="M110 110 L158 138" stroke="#c8a050" stroke-width="1.5"/>',
      f'<circle cx="110" cy="110" r="10" fill="{z.rad((106, 106), 12, [(0, "#e8c070"), (1, "#3a2a10")])}"/>')
    return _guardar(z, textura=False)


# =========================================================================== PERSONAS
def casco(n="casco", luz=LED, ex="neutra", sol=False):
    """Astronauta con traje de paseo espacial y casco de burbuja (900×1000), busto de frente: la cara se ve a través del
    cristal; en el cristal se refleja la Tierra (y el Sol, si `sol`). Cara en (450, 387)."""
    z = Lz(n, 900, 1000, luz=luz["luz"], rim=luz["rim"])
    u = 280
    N = (450, 620)
    C = (450, N[1] - 0.76 * u)
    Pv = (450, N[1] + 2.38 * u)
    z.defs.append('<linearGradient id="cfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0.82" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
                  '<mask id="cmask" maskUnits="userSpaceOnUse" x="0" y="0" width="900" height="1000"><rect width="900" height="1000" fill="url(#cfade)"/></mask>')
    z('<g mask="url(#cmask)">')
    traje = mat("#eceef2", "#ffffff", "#8a909c")
    # hombros del traje (anchos, con mochila detrás)
    z(f'<path d="M60 1000 Q50 700 220 640 L680 640 Q850 700 840 1000 Z" fill="{z.lin((60, 650), (840, 1000), [(0, "#ffffff"), (0.45, "#d8dce2"), (1, "#7a808c")])}"/>')
    for x in (180, 720):
        z(f'<path d="M{x - 90} 760 Q{x} 690 {x + 90} 760" stroke="#9aa0aa" stroke-width="6" fill="none" opacity="0.6"/>')
    # interior oscuro del casco detrás de la cabeza
    hc = (C[0], C[1] + 10)
    Rh = 0.82 * u
    z(f'<circle cx="{F(hc[0])}" cy="{F(hc[1])}" r="{F(Rh)}" fill="{z.rad((hc[0], hc[1] - 40), Rh, [(0, "#3a4a62"), (0.8, "#1a2232"), (1, "#0a0e16")])}"/>')
    figura(z, Pv, u, EVA, "frente", cab=dict(ex=ex, ang=0, esc=1.0),
           brazos=[dict(lado="L", a1=-10, a2=-4, mano=dict(t="nada")), dict(lado="R", a1=10, a2=4, mano=dict(t="nada"))])
    # pecho del traje por encima (tapa la ropa de la figura) con panel de control
    z(f'<path d="M150 1000 Q160 720 300 660 L600 660 Q740 720 750 1000 Z" fill="{z.lin((150, 660), (750, 1000), [(0, "#ffffff"), (0.5, "#dfe2e8"), (1, "#8a909c")])}"/>',
      f'<rect x="350" y="800" width="200" height="120" rx="16" fill="{z.lin((0, 800), (0, 920), [(0, "#c8ccd4"), (1, "#6a707a")])}" stroke="#4a5058" stroke-width="3"/>')
    for k, c in enumerate(("#ff5a4a", "#2a8aff", "#5dff8a", "#ffd23f")):
        z(f'<circle cx="{385 + k * 44}" cy="845" r="11" fill="{c}"/><circle cx="{382 + k * 44}" cy="842" r="4" fill="#ffffff" opacity="0.6"/>')
    z('<rect x="370" y="878" width="160" height="22" rx="6" fill="#2a2e36"/>')
    # anillo del cuello (metal)
    yr = C[1] + 0.82 * u
    z(f'<ellipse cx="450" cy="{F(yr)}" rx="{F(Rh * 0.95)}" ry="46" fill="{z.lin((450 - Rh, yr), (450 + Rh, yr), [(0, "#f4f6f8"), (0.3, "#b8bec6"), (0.7, "#6a707a"), (1, "#cfd4dc")])}" stroke="#3a3e46" stroke-width="3"/>',
      f'<ellipse cx="450" cy="{F(yr - 8)}" rx="{F(Rh * 0.86)}" ry="30" fill="none" stroke="#ffffff" stroke-width="3" opacity="0.6"/>')
    # cristal de la burbuja
    cl = z.clip(_circ(hc[0], hc[1], Rh))
    z(f'<circle cx="{F(hc[0])}" cy="{F(hc[1])}" r="{F(Rh)}" fill="{z.rad((hc[0] - 60, hc[1] - 80), Rh * 1.2, [(0, "#cfefff", 0.04), (0.7, "#9ad0ff", 0.1), (0.95, "#3a6a9a", 0.4), (1, "#1a2a4a", 0.7)])}"/>',
      f'<g clip-path="{cl}">')
    # reflejo de la Tierra (abajo a la derecha, curvado)
    z(f'<circle cx="{F(hc[0] + 260)}" cy="{F(hc[1] + 330)}" r="230" fill="{z.rad((hc[0] + 220, hc[1] + 290), 240, [(0, "#6ac0ff", 0.55), (0.8, "#1a5aa8", 0.45), (1, "#8ad4ff", 0.6)])}"/>')
    if sol:
        z(f'<circle cx="{F(hc[0] - 120)}" cy="{F(hc[1] - 110)}" r="120" fill="{z.rad((hc[0] - 120, hc[1] - 110), 120, [(0, "#ffffff", 0.95), (0.15, "#fff0c0", 0.7), (0.5, "#ffb060", 0.25), (1, "#ff8a3a", 0)])}"/>',
          f'<rect x="0" y="0" width="900" height="1000" fill="{z.lin((hc[0] - Rh, 0), (hc[0] + Rh, 0), [(0, "#ff9a4a", 0.25), (0.5, "#ff9a4a", 0.0), (1, "#000000", 0.1)])}"/>')
    z("</g>")
    z(f'<path d="M{F(hc[0] - Rh * 0.78)} {F(hc[1] - Rh * 0.2)} A{F(Rh * 0.85)} {F(Rh * 0.85)} 0 0 1 {F(hc[0] - Rh * 0.1)} {F(hc[1] - Rh * 0.84)}" stroke="#ffffff" '
      f'stroke-width="22" stroke-linecap="round" fill="none" opacity="0.55"/>',
      f'<path d="M{F(hc[0] - Rh * 0.86)} {F(hc[1] + Rh * 0.05)} Q{F(hc[0] - Rh * 0.88)} {F(hc[1] - Rh * 0.05)} {F(hc[0] - Rh * 0.84)} {F(hc[1] - Rh * 0.12)}" stroke="#ffffff" '
      f'stroke-width="12" stroke-linecap="round" fill="none" opacity="0.5"/>',
      f'<circle cx="{F(hc[0] + Rh * 0.5)}" cy="{F(hc[1] - Rh * 0.55)}" r="9" fill="#ffffff" opacity="0.8"/>',
      f'<circle cx="{F(hc[0])}" cy="{F(hc[1])}" r="{F(Rh)}" fill="none" stroke="{z.lin((hc[0] - Rh, hc[1] - Rh), (hc[0] + Rh, hc[1] + Rh), [(0, "#ffffff", 0.9), (0.5, "#9ab8d8", 0.5), (1, z.rim, 0.9)])}" stroke-width="7"/>')
    z("</g>")
    return _guardar(z)


def caras():
    out = [IP.busto("cara_a_sorpresa", ASTRO_A, "sorpresa", luz=ALBA, ang=-3),
           IP.busto("cara_a_sonrie", ASTRO_A, "sonrisa_d", luz=ALBA, ang=3),
           IP.busto("cara_b_mareo", ASTRO_B, "agobio", luz=LED, ang=-7)]
    for n in out:
        _a(n)


def astronautas(V2):
    """Astronautas de cuerpo entero flotando (420×760, de frente) con `_cuerpo` de ilus_1124t_v02 (mismo dibujo de persona)."""
    u = 88
    Pv = (210, 760 - 30 - IP.pie_suelo(u))
    plana = dict(t="plana", dorso=True, pulgar=1, abre=10, pul_ang=40)
    # A saluda (brazo derecho arriba), piernas algo dobladas por la ingravidez
    V2._cuerpo("astro_a_saluda", 420, 760, u, Pv,
               [dict(lado="L", a1=-30, a2=-48, ah=-20, mano=dict(plana)), dict(lado="R", a1=150, a2=168, ah=170, mano=dict(t="plana", dorso=False, pulgar=1, abre=10, pul_ang=40))],
               [dict(lado="L", a1=-8, a2=12, pie=dict(vista="frente")), dict(lado="R", a1=10, a2=-6, pie=dict(vista="frente"))], ASTRO_A, ex="sonrisa_d", esc=1.08, ang=-5)
    V2._cuerpo("astro_a_flota", 420, 760, u, Pv,
               [dict(lado="L", a1=-55, a2=-75, ah=-30, mano=dict(plana)), dict(lado="R", a1=55, a2=75, ah=30, mano=dict(plana))],
               [dict(lado="L", a1=-14, a2=8, pie=dict(vista="frente")), dict(lado="R", a1=12, a2=-10, pie=dict(vista="frente"))], ASTRO_A, ex="rie", esc=1.08, ang=4)
    V2._cuerpo("astro_b_flota", 420, 760, u, Pv,
               [dict(lado="L", a1=-40, a2=-60, ah=-20, mano=dict(plana)), dict(lado="R", a1=40, a2=60, ah=20, mano=dict(plana))],
               [dict(lado="L", a1=-6, a2=4, pie=dict(vista="frente")), dict(lado="R", a1=8, a2=-2, pie=dict(vista="frente"))], ASTRO_B, ex="sorpresa", esc=1.08, ang=-3)
    for n in ("astro_a_saluda", "astro_a_flota", "astro_b_flota"):
        _a(n)


# =========================================================================== GENERAR
def generar(dirsvg):
    NOMBRES.clear()
    os.makedirs(dirsvg, exist_ok=True)
    ilus.OUT = dirsvg
    V2 = _carga("lotes/2026-11-24-tarde/generadores/ilus_1124t_v02.py", "_ilus_1124t_v02_para_1120t01")
    ilus.OUT = dirsvg
    bg_amanecer_orbital(); bg_amanecer_orbital("bg_amanecer_orbital2", 1.4, 1205); bg_orbita(); bg_noche(); bg_londres_noche()
    V2.bg_modulo("bg_modulo"); _a("bg_modulo")
    ilus.OUT = dirsvg
    iss(); tierra_hd(); sol_espacio(); ventanilla(); velocimetro(); aguja_vel(); campo_futbol(); torre_reloj(); manecillas()
    casco(); casco("casco_sol", ALBA, "sonrisa", sol=True)
    caras()
    ilus.OUT = dirsvg
    astronautas(V2)
    ilus.OUT = dirsvg
    return list(NOMBRES)


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
