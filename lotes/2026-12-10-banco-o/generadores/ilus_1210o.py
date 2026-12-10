"""Ilustraciones del lote 2026-12-10-banco-o (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
algunas piezas de los bancos del 2026-12-09 y 2026-12-10 (cargadas por ruta) y añade solo las piezas nuevas:
01 tiritar para calentarse · 02 por qué salen canas · 03 el chocolate se bebía (y el cacao era dinero).
Todo es dibujo propio: sin logos, marcas, personas reales ni copias de códices o vasos reales (los dibujos son genéricos).
Uso: python3 ilus_1210o.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
import ilus_personajes as IP  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL3, PIEL4, mix, figura, pie_suelo, CONTORNO  # noqa: E402


def _carga(nombre, lote):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(RAIZ, "lotes", lote, "generadores", nombre + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


T03 = _carga("ilus_1203t", "2026-12-03-tarde")

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
CALIDA = dict(luz=(-0.6, -0.8), rim="#ffd9a0")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _encima(src, dst, svg):
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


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


def _elipse_pts(cx, cy, rx, ry, n=14, r=None, j=0.0, rot=0.0):
    out = []
    for k in range(n):
        a = 2 * math.pi * k / n
        f = 1 + (r.uniform(-j, j) if r else 0)
        x, y = rx * f * math.cos(a), ry * f * math.sin(a)
        c, s = math.cos(rot), math.sin(rot)
        out.append((cx + x * c - y * s, cy + x * s + y * c))
    return out


# =========================================================================== 01 · tiritar
TIRITA = _pj(nombre="tirita", fem=True, peinado="melena", pelo="#2a1a12", top=mat("#2f6fb0", "#5f9fd8", "#1a3c66"), prenda="jersey",
             pant=mat("#2e3440"), edad=30, piel=PIEL2, iris="#3a2414", gorro="#c0392b")
FIEBRE = _pj(nombre="fiebre", peinado="corto", pelo="#1e1612", top=mat("#6a7a8a", "#93a3b3", "#3a4652"), prenda="camiseta",
             pant=mat("#2e3440"), edad=34, piel=PIEL3, iris="#1a100a")


def tirita(n, fot="a"):
    """Mujer de frente tiritando, envuelta en una manta de cuadros hasta los hombros, con gorro de lana y dientes apretados.
    a/b: dos posturas del temblor (misma caja, 900×900) para alternarlas en seco; b con vaho del aliento."""
    busto(n, TIRITA, "agobio", ang=-3 if fot == "a" else 3, luz=FRIO)
    dx = 0 if fot == "a" else 6
    s = (f'<path d="M{40 + dx} 900 L{70 + dx} 700 Q{170 + dx} 600 {330 + dx} 650 Q450 700 {570 + dx} 650 Q{730 + dx} 600 {830 + dx} 700 L{860 + dx} 900 Z" fill="#2a5a8a"/>'
         f'<path d="M{70 + dx} 700 Q{170 + dx} 600 {330 + dx} 650 Q450 700 {570 + dx} 650 Q{730 + dx} 600 {830 + dx} 700" stroke="#8ab8e0" stroke-width="16" fill="none"/>')
    for k in range(7):   # cuadros de la manta
        x = 110 + k * 115 + dx
        s += f'<path d="M{x} 690 L{x + 18} 900" stroke="#c8402a" stroke-width="12" opacity="0.7"/>'
    for y in (760, 840):
        s += f'<path d="M{60 + dx} {y} Q450 {y + 30} {850 + dx} {y}" stroke="#c8402a" stroke-width="10" fill="none" opacity="0.6"/>'
    s += f'<path d="M{430 + dx} 690 Q{450 + dx} 800 {440 + dx} 900" stroke="#1a3a5a" stroke-width="8" fill="none" opacity="0.7"/>'   # pliegue donde se cierra
    # manos que sujetan la manta por delante
    s += (f'<ellipse cx="{420 + dx}" cy="760" rx="34" ry="26" fill="#c98d66"/><ellipse cx="{470 + dx}" cy="790" rx="34" ry="26" fill="#b77d58"/>'
          f'<path d="M{400 + dx} 752 Q{420 + dx} 744 {446 + dx} 752 M{452 + dx} 782 Q{470 + dx} 774 {496 + dx} 782" stroke="#94603f" stroke-width="3" fill="none"/>')
    if fot == "b":
        s += ('<g opacity="0.55"><ellipse cx="560" cy="430" rx="46" ry="26" fill="#eaf6ff"/><ellipse cx="620" cy="402" rx="38" ry="22" fill="#eaf6ff" opacity="0.8"/>'
              '<ellipse cx="668" cy="376" rx="26" ry="16" fill="#eaf6ff" opacity="0.6"/></g>')
    return _encima(n, n, s)


def almendra(n="almendra"):
    """Una almendra con su piel (600×400): para el tamaño del hipotálamo."""
    w, h = 600, 400
    z = Lz(n, w, h, **CALIDA)
    sombra_suelo(z, 300, 350, 190, 22)
    d = "M70 230 Q120 90 330 80 Q500 76 545 200 Q500 300 330 320 Q150 330 70 230 Z"
    z(f'<path d="{d}" fill="{z.rad((260, 160), 320, [(0, "#d8955a"), (0.6, "#a8622e"), (1, "#5e3214")])}"/>')
    r = random.Random(3)
    for k in range(16):
        y = 120 + k * 12
        z(f'<path d="M{F(110 + r.uniform(0, 30))} {F(y + 30)} Q300 {F(y - 10)} {F(500 - r.uniform(0, 30))} {F(y + 10)}" stroke="#6a3a18" stroke-width="{F(r.uniform(1.5, 3))}" fill="none" opacity="0.35"/>')
    z(f'<path d="M150 140 Q260 96 380 104" stroke="#ffd9a8" stroke-width="10" fill="none" opacity="0.5" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def termostato(n="termostato"):
    """Termostato de pared redondo (800×800, centro 400,400): esfera con escala de azul a rojo y marcas, sin cifras ni marcas comerciales."""
    w = h = 800
    z = Lz(n, w, h, **SALA)
    z(f'<circle cx="408" cy="414" r="330" fill="#000" opacity="0.35"/>',
      f'<circle cx="400" cy="400" r="330" fill="{z.lin((0, 70), (0, 730), [(0, "#f4f4f2"), (1, "#a9aeb4")])}"/>',
      f'<circle cx="400" cy="400" r="290" fill="{z.rad((340, 330), 340, [(0, "#2a3442"), (1, "#0e131b")])}"/>')
    # escala: arco de 240° de azul a rojo
    for k in range(49):
        a = math.radians(150 + k * 5)
        t = k / 48
        col = mix("#2ff3ff", "#ff3d3d", t)
        r1, r2 = (230, 270) if k % 6 == 0 else (245, 268)
        z(f'<path d="M{F(400 + r1 * math.cos(a))} {F(400 + r1 * math.sin(a))} L{F(400 + r2 * math.cos(a))} {F(400 + r2 * math.sin(a))}" stroke="{col}" stroke-width="{7 if k % 6 == 0 else 4}" stroke-linecap="round"/>')
    z(f'<circle cx="400" cy="400" r="150" fill="{z.rad((370, 360), 170, [(0, "#3a4658"), (1, "#141a24")])}" stroke="#56647a" stroke-width="4"/>',
      f'<path d="M260 210 Q400 120 540 210" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.18" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def termostato_aguja(n="termostato_aguja"):
    """Aguja del termostato (mismo lienzo y centro que `termostato`): apunta hacia arriba; se gira con `rot`."""
    w = h = 800
    z = Lz(n, w, h, **SALA)
    z('<path d="M400 140 L418 400 L382 400 Z" fill="#ffd23f"/>',
      '<path d="M400 140 L400 400 L382 400 Z" fill="#e0a820"/>',
      f'<circle cx="400" cy="400" r="34" fill="{z.rad((392, 390), 40, [(0, "#fff4c0"), (1, "#c89020")])}"/>')
    z.guardar(textura=False)
    return _a(n)


def dientes(n, fot="a"):
    """Boca de cerca (1000×700) con los dientes que castañetean: a abierta, b cerrada (misma caja)."""
    w, h = 1000, 700
    z = Lz(n, w, h, **FRIO)
    piel = PIEL2
    z(f'<rect width="{w}" height="{h}" fill="{z.rad((420, 260), 700, [(0, piel["l"]), (0.55, piel["b"]), (1, piel["s"])])}"/>')
    ab = 70 if fot == "a" else 6
    cy = 350
    z('<g transform="translate(500 350) scale(1.45) translate(-500 -350)">')
    # interior de la boca
    z(f'<path d="M190 {cy} Q500 {cy - 120 - ab * 0.2} 810 {cy} Q500 {cy + 120 + ab} 190 {cy} Z" fill="#3a0e10"/>')
    # dientes de arriba y de abajo
    for fila, (y0, sg) in enumerate(((cy - 40 - ab * 0.15, 1), (cy + 40 + ab * 0.75, -1))):
        for k in range(8):
            x = 270 + k * 66
            curv = abs(k - 3.5) * 7
            yy = y0 + curv * (1 if sg > 0 else -1)
            hh = 62 - abs(k - 3.5) * 5
            d = f"M{F(x - 28)} {F(yy - sg * 30)} L{F(x + 28)} {F(yy - sg * 30)} L{F(x + 26)} {F(yy + sg * hh * 0.6)} Q{F(x)} {F(yy + sg * hh * 0.8)} {F(x - 26)} {F(yy + sg * hh * 0.6)} Z"
            z(f'<path d="{d}" fill="{z.lin((x - 28, 0), (x + 28, 0), [(0, "#d8d2c4"), (0.45, "#fbf8f0"), (1, "#c8c0b0")])}" stroke="#9a9080" stroke-width="2"/>')
    # labios
    lab = "#b0544a"
    z(f'<path d="M150 {cy} Q330 {cy - 150 - ab * 0.2} 500 {cy - 120 - ab * 0.2} Q670 {cy - 150 - ab * 0.2} 850 {cy} Q670 {cy - 95 - ab * 0.2} 500 {cy - 80 - ab * 0.2} Q330 {cy - 95 - ab * 0.2} 150 {cy} Z" fill="{lab}"/>',
      f'<path d="M150 {cy} Q500 {cy + 210 + ab} 850 {cy} Q500 {cy + 120 + ab} 150 {cy} Z" fill="{mix(lab, "#f0a090", 0.25)}"/>',
      f'<path d="M380 {cy + 150 + ab * 0.8} Q500 {cy + 172 + ab * 0.9} 620 {cy + 150 + ab * 0.8}" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.3" stroke-linecap="round"/>', '</g>')
    # escarcha en la piel (frío)
    r = random.Random(7)
    for _ in range(26):
        x, y = r.choice((r.uniform(20, 160), r.uniform(840, 980))), r.uniform(40, 660)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(2, 5))}" fill="#e8f6ff" opacity="0.6"/>')
    z.guardar()
    return _a(n)


def fiebre(n, fot="a"):
    """Hombre con fiebre de frente, tapado con una manta hasta los hombros y el termómetro en la boca; a/b para el temblor."""
    busto(n, FIEBRE, "cansado" if fot == "a" else "agobio", ang=-2 if fot == "a" else 2, luz=CALIDA)
    dx = 0 if fot == "a" else 5
    s = (f'<path d="M{60 + dx} 900 L{90 + dx} 720 Q{200 + dx} 640 {330 + dx} 700 Q450 760 {570 + dx} 700 Q{700 + dx} 640 {810 + dx} 720 L{840 + dx} 900 Z" fill="#7a3a8a"/>'
         f'<path d="M{90 + dx} 720 Q{200 + dx} 640 {330 + dx} 700 Q450 760 {570 + dx} 700 Q{700 + dx} 640 {810 + dx} 720" stroke="#b070c0" stroke-width="14" fill="none"/>')
    for k in range(6):
        x = 140 + k * 125 + dx
        s += f'<path d="M{x} 760 L{x + 20} 900" stroke="#5a2468" stroke-width="10" opacity="0.6"/>'
    # termómetro en la boca
    s += ('<g transform="rotate(-18 520 506)"><rect x="500" y="496" width="170" height="20" rx="10" fill="#f4f8fb" stroke="#9ab0c0" stroke-width="3"/>'
          '<rect x="560" y="502" width="100" height="8" rx="4" fill="#e03030"/><circle cx="660" cy="506" r="12" fill="#e03030"/></g>')
    # gotas de sudor
    s += '<path d="M330 330 q10 20 0 30 q-10 -10 0 -30 Z M590 320 q10 20 0 30 q-10 -10 0 -30 Z" fill="#cfefff" opacity="0.85"/>'
    return _encima(n, n, s)


def grasa_parda(n="grasa_parda"):
    """Células de grasa parda (800×800): marrones, con muchas gotitas de grasa y puntos (mitocondrias) que dan calor."""
    w = h = 800
    z = Lz(n, w, h, **CALIDA)
    r = random.Random(21)
    cel = [(260, 260, 150), (520, 230, 140), (400, 460, 160), (200, 560, 130), (610, 530, 140)]
    for (x, y, rr) in cel:
        z(f'<circle cx="{x}" cy="{y}" r="{rr * 1.25}" fill="#ff9a3d" opacity="0.12"/>')
    for (x, y, rr) in cel:
        z(f'<path d="{_suave(_elipse_pts(x, y, rr, rr * 0.92, 12, r, 0.06))}" fill="{z.rad((x - rr * 0.3, y - rr * 0.3), rr * 1.3, [(0, "#c8844a"), (0.6, "#8a4a22"), (1, "#4a2410")])}" stroke="#e8b07a" stroke-width="4"/>')
        for _ in range(9):   # gotitas de grasa
            a, d = r.uniform(0, 6.28), r.uniform(0, rr * 0.62)
            gx, gy, gr = x + d * math.cos(a), y + d * math.sin(a), r.uniform(12, 26)
            z(f'<circle cx="{F(gx)}" cy="{F(gy)}" r="{F(gr)}" fill="{z.rad((gx - gr * 0.3, gy - gr * 0.3), gr, [(0, "#fff2c8"), (1, "#e8c070")])}" opacity="0.9"/>')
        for _ in range(16):   # mitocondrias
            a, d = r.uniform(0, 6.28), r.uniform(0, rr * 0.8)
            mx, my = x + d * math.cos(a), y + d * math.sin(a)
            z(f'<ellipse cx="{F(mx)}" cy="{F(my)}" rx="9" ry="4" transform="rotate({F(r.uniform(0, 180))} {F(mx)} {F(my)})" fill="#ff7a2a"/>')
        z(f'<circle cx="{x + 14}" cy="{y + 10}" r="{F(rr * 0.16)}" fill="#3a1a0a"/>')
    z.guardar()
    return _a(n)


def cabeza_hipo(n="cabeza_hipo"):
    """Cabeza de perfil (mira a la derecha) en corte transparente con el cerebro y, debajo, el hipotálamo (almendra que brilla).
    900×1000; el hipotálamo queda en (440, 430)."""
    w, h = 900, 1000
    z = Lz(n, w, h, **SALA)
    s = 7.0
    cab = f'<path d="{CONTORNO["perfil"]}" transform="translate(430 430) scale({s})"/>'
    z(f'<g fill="{z.lin((0, 80), (0, 800), [(0, "#3a4a8a", 0.55), (1, "#1a2050", 0.55)])}" stroke="#9ab4ff" stroke-width="0.6">{cab}</g>',
      f'<path d="M330 700 L300 1000 L620 1000 L560 760" fill="#2a3470" opacity="0.55"/>')
    z(f'<path d="M150 330 Q140 160 330 110 Q520 80 600 200 Q640 290 600 360 Q520 420 400 410 Q260 420 190 400 Q150 380 150 330 Z" '
      f'fill="{z.rad((380, 260), 300, [(0, "#f2a0c0"), (1, "#b05a80")])}" opacity="0.9"/>')
    for k in range(9):
        x = 200 + k * 45
        z(f'<path d="M{x} 150 q20 40 0 80 q-20 40 0 80 q20 30 0 60" stroke="#8a3a5a" stroke-width="4" fill="none" opacity="0.45"/>')
    z('<path d="M360 400 Q350 470 330 560" stroke="#d07a9a" stroke-width="26" fill="none" stroke-linecap="round" opacity="0.8"/>')   # tronco
    z(f'<ellipse cx="440" cy="430" rx="70" ry="44" fill="#ffd23f" opacity="0.25"/>',
      f'<ellipse cx="440" cy="430" rx="34" ry="20" fill="{z.rad((432, 422), 34, [(0, "#fff6c8"), (1, "#ff9a2a")])}"/>')
    z(f'<circle cx="610" cy="420" r="40" fill="{z.rad((600, 410), 40, [(0, "#ffffff"), (1, "#d8dce8")])}"/>',
      '<circle cx="636" cy="420" r="16" fill="#4a7a5a"/><circle cx="641" cy="420" r="7" fill="#0a0a0a"/><circle cx="644" cy="415" r="3" fill="#ffffff"/>')
    z.guardar(textura=True)
    return _a(n)


# =========================================================================== 02 · canas
JOVEN = _pj(nombre="joven", fem=True, peinado="melena", pelo="#3a2418", top=mat("#2a8a7a", "#5fbfae", "#14524a"), prenda="jersey",
            pant=mat("#2e3440"), edad=28, piel=PIEL4, iris="#4a6a3a")
CANOSA = _pj(nombre="canosa", fem=True, peinado="melena", pelo="#c9c6c0", top=mat("#2a8a7a", "#5fbfae", "#14524a"), prenda="jersey",
             pant=mat("#2e3440"), edad=48, piel=PIEL4, iris="#4a6a3a")


def foliculo(n, color=True, w=1080, h=1700):
    """Corte de la piel con un folículo (1080×1700): epidermis arriba (y≈420), dermis rosa, el saco del folículo con el abultamiento
    (≈ y 760) y el bulbo abajo (≈ y 1340) con la papila. `color`: melanocitos con melanina y pelo castaño; si no, sin pigmento y pelo blanco."""
    z = Lz(n, w, h, **SALA)
    r = random.Random(31 if color else 32)
    z(f'<rect width="{w}" height="{h}" fill="{z.lin((0, 0), (0, h), [(0, "#f2c6b0"), (0.3, "#e89a90"), (0.75, "#d47a7a"), (1, "#f6e2a8")])}"/>')
    z(f'<rect y="0" width="{w}" height="420" fill="#0c1430"/>')   # aire
    z(f'<path d="M0 420 Q270 400 540 420 T1080 416 L1080 520 Q540 540 0 520 Z" fill="{z.lin((0, 400), (0, 540), [(0, "#f6d2bc"), (1, "#e0a28c")])}"/>')
    for k in range(14):   # células de la epidermis
        x = k * 80 + r.uniform(0, 30)
        z(f'<ellipse cx="{F(x)}" cy="{F(470 + r.uniform(-10, 10))}" rx="30" ry="14" fill="#f8dccc" opacity="0.55"/>')
    for _ in range(10):   # vasos y fibras de la dermis
        y = r.uniform(600, 1500)
        z(f'<path d="M0 {F(y)} Q300 {F(y + r.uniform(-80, 80))} 600 {F(y + r.uniform(-60, 60))} T1080 {F(y + r.uniform(-60, 60))}" stroke="#c0505a" stroke-width="{F(r.uniform(3, 7))}" fill="none" opacity="0.35"/>')
    for _ in range(14):   # grasa abajo
        x, y = r.uniform(0, 1080), r.uniform(1540, 1700)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(30, 55))}" fill="#fff0b8" stroke="#e8c880" stroke-width="3" opacity="0.8"/>')
    # saco del folículo
    saco = "M470 430 L470 1240 Q430 1300 440 1360 Q470 1440 540 1440 Q610 1440 640 1360 Q650 1300 610 1240 L610 430 Z"
    z(f'<path d="{saco}" fill="{z.lin((440, 0), (640, 0), [(0, "#b8606a"), (0.5, "#e8a0a0"), (1, "#a8505a")])}" stroke="#8a3a44" stroke-width="5"/>')
    z(f'<path d="M610 700 Q680 720 690 770 Q680 820 610 830 Z" fill="#e8a0a0" stroke="#8a3a44" stroke-width="5"/>')   # abultamiento
    z('<path d="M500 1440 Q540 1350 580 1440 Z" fill="#c84a5a"/>')   # papila
    pelo = ("#4a2c1a", "#7a4a2a", "#2a160c") if color else ("#e8e6e0", "#ffffff", "#b8b4ac")
    z(f'<path d="M520 1350 Q512 900 518 430 L524 0 L556 0 L562 430 Q568 900 560 1350 Z" fill="{z.lin((518, 0), (562, 0), [(0, pelo[2]), (0.45, pelo[1]), (1, pelo[0])])}"/>')
    for k in range(30):   # escamas de la cutícula
        y = 20 + k * 46
        if y > 1320:
            break
        z(f'<path d="M520 {y} L560 {y - 10}" stroke="{pelo[2]}" stroke-width="2" opacity="0.6"/>')
    # bulbo con melanocitos
    for k, (x, y) in enumerate(((490, 1340), (590, 1335), (505, 1390), (575, 1395), (540, 1310))):
        if color:
            z(f'<g transform="translate({x} {y})"><circle r="18" fill="#6a3a1a"/>'
              f'<path d="M0 0 L-34 -20 M0 0 L30 -26 M0 0 L-28 26 M0 0 L34 18" stroke="#6a3a1a" stroke-width="7" stroke-linecap="round"/>'
              f'<circle r="5" cx="-6" cy="-5" fill="#c8844a"/></g>')
            for _ in range(5):
                z(f'<circle cx="{F(x + r.uniform(-30, 30))}" cy="{F(y + r.uniform(-30, 20))}" r="4" fill="#3a1a08"/>')
        else:
            z(f'<g transform="translate({x} {y})" opacity="0.45"><circle r="16" fill="#e8d8d0" stroke="#b0a098" stroke-width="3"/></g>')
    z.guardar()
    return _a(n)


def melanocito(n="melanocito"):
    """Melanocito (700×700): célula con brazos (dendritas) llenos de granos de melanina marrón."""
    w = h = 700
    z = Lz(n, w, h, **CALIDA)
    r = random.Random(8)
    brazos = []
    for k in range(6):
        a = k * 1.05 + r.uniform(-0.2, 0.2)
        L = r.uniform(220, 300)
        ex, ey = 350 + L * math.cos(a), 350 + L * math.sin(a)
        mx, my = 350 + L * 0.5 * math.cos(a + 0.25), 350 + L * 0.5 * math.sin(a + 0.25)
        brazos.append((ex, ey))
        z(f'<path d="M350 350 Q{F(mx)} {F(my)} {F(ex)} {F(ey)}" stroke="#a8622e" stroke-width="34" fill="none" stroke-linecap="round"/>',
          f'<path d="M350 350 Q{F(mx)} {F(my)} {F(ex)} {F(ey)}" stroke="#d8955a" stroke-width="12" fill="none" stroke-linecap="round" opacity="0.6"/>')
    z(f'<circle cx="350" cy="350" r="110" fill="{z.rad((320, 320), 130, [(0, "#e8b07a"), (0.7, "#a8622e"), (1, "#5e3214")])}"/>',
      f'<circle cx="370" cy="360" r="42" fill="#4a2410"/><circle cx="360" cy="350" r="12" fill="#8a5a3a"/>')
    for (ex, ey) in brazos:
        for t in (0.55, 0.75, 0.95):
            z(f'<circle cx="{F(350 + (ex - 350) * t)}" cy="{F(350 + (ey - 350) * t)}" r="{F(r.uniform(7, 12))}" fill="#3a1a08"/>')
    for _ in range(24):
        a, d = r.uniform(0, 6.28), r.uniform(50, 100)
        z(f'<circle cx="{F(350 + d * math.cos(a))}" cy="{F(350 + d * math.sin(a))}" r="{F(r.uniform(5, 9))}" fill="#3a1a08" opacity="0.85"/>')
    z.guardar()
    return _a(n)


def cuero_cabelludo(n="cuero_cabelludo"):
    """Primer plano del cuero cabelludo (1080×1920): piel abajo (y≈1500) y pelos oscuros que suben; el centro (x 540) queda libre
    para la cana que crece (pieza `cana`)."""
    w, h = 1080, 1920
    z = Lz(n, w, h, **SALA)
    r = random.Random(12)
    z(f'<rect width="{w}" height="{h}" fill="{z.lin((0, 0), (0, h), [(0, "#1a1022"), (0.6, "#3a2230"), (1, "#5a3a3a")])}"/>')
    for capa, (op, wmin) in enumerate(((0.45, 12), (0.8, 18), (1.0, 26))):
        for _ in range(26 - capa * 5):
            x = r.uniform(-40, 1120)
            if abs(x - 540) < 120 and capa == 2:
                continue
            top = r.uniform(-100, 500)
            cx = x + r.uniform(-160, 160)
            col = ("#3a2216", "#5a3420", "#6a3e22")[capa]
            z(f'<path d="M{F(x)} {1560 + capa * 20} Q{F(cx)} {F((1560 + top) / 2)} {F(cx + r.uniform(-120, 120))} {F(top)}" stroke="{col}" stroke-width="{F(wmin + r.uniform(0, 4))}" fill="none" opacity="{op}" stroke-linecap="round"/>',
              f'<path d="M{F(x + 3)} {1560 + capa * 20} Q{F(cx + 3)} {F((1560 + top) / 2)} {F(cx + 3)} {F(top + 200)}" stroke="#8a5a3a" stroke-width="2" fill="none" opacity="{op * 0.5}"/>')
    z(f'<path d="M0 1520 Q270 1490 540 1530 T1080 1510 L1080 1920 L0 1920 Z" fill="{z.lin((0, 1490), (0, 1920), [(0, "#f2c6b0"), (1, "#c8846a")])}"/>')
    for _ in range(40):
        x = r.uniform(0, 1080)
        z(f'<ellipse cx="{F(x)}" cy="{F(r.uniform(1540, 1900))}" rx="{F(r.uniform(4, 10))}" ry="3" fill="#a8604a" opacity="0.4"/>')
    z(f'<ellipse cx="540" cy="1532" rx="34" ry="12" fill="#8a4a3a"/>')   # poro de la cana
    z.guardar()
    return _a(n)


def cana(n="cana", color=False):
    """Un pelo (200×1400) que sale de la raíz (abajo): blanco brillante (cana) o castaño."""
    w, h = 200, 1400
    z = Lz(n, w, h, **SALA)
    c = ("#d8d6d0", "#ffffff", "#a8a49c") if not color else ("#4a2c1a", "#8a5a3a", "#2a160c")
    z(f'<path d="M70 1400 Q52 900 80 420 Q96 160 120 0 L156 0 Q136 160 132 420 Q116 900 132 1400 Z" fill="{z.lin((64, 0), (134, 0), [(0, c[2]), (0.5, c[1]), (1, c[0])])}"/>',
      f'<path d="M94 1380 Q80 900 102 420 Q114 160 134 10" stroke="#ffffff" stroke-width="5" fill="none" opacity="{0.7 if not color else 0.25}"/>',
      f'<ellipse cx="101" cy="1390" rx="36" ry="14" fill="{c[2]}"/>')
    z.guardar(textura=False)
    return _a(n)


def raton_negro(n="raton_negro", canas=False):
    """Ratón de laboratorio negro de perfil (800×460, mira a la derecha), con pelaje; `canas`: lleno de pelos blancos."""
    w, h = 800, 460
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 380, 430, 260, 26)
    pel = mat("#2a2a30", "#5a5a66", "#0e0e12")
    cuerpo = "M120 380 Q100 230 330 200 Q520 180 590 300 Q620 380 560 400 L160 410 Z"
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 190), (0, 410), [(0, pel["l"]), (0.5, pel["b"]), (1, pel["s"])])}"/>',
      f'<path d="M570 300 Q700 300 740 360 Q700 400 580 392 Z" fill="{z.lin((570, 0), (740, 0), [(0, pel["b"]), (1, pel["l"])])}"/>',
      f'<circle cx="560" cy="230" r="54" fill="#d89aa0" stroke="{pel["b"]}" stroke-width="10"/>',
      f'<circle cx="560" cy="234" r="34" fill="#b86a74"/>',
      f'<circle cx="650" cy="335" r="11" fill="#0a0a0a"/><circle cx="646" cy="331" r="4" fill="#fff"/>',
      f'<circle cx="742" cy="360" r="9" fill="#d88a96"/>',
      f'<path d="M120 370 Q30 340 20 260 Q10 200 60 160" stroke="#c88a90" stroke-width="10" fill="none" stroke-linecap="round"/>')
    for (y1, y2) in ((350, 340), (362, 368)):
        z(f'<path d="M730 358 L800 {y2}" stroke="#d8d8d8" stroke-width="2" opacity="0.7"/>')
    r = random.Random(5 if canas else 6)
    cl = z.clip(cuerpo)
    z(f'<g clip-path="{cl}">')
    for _ in range(240):
        x, y = r.uniform(110, 610), r.uniform(190, 410)
        blanco = canas and r.random() < 0.55
        col = "#f4f4f0" if blanco else ("#6a6a76" if r.random() < 0.5 else "#1a1a1e")
        z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(-18, -8))} {F(r.uniform(-6, 6))}" stroke="{col}" stroke-width="{3 if blanco else 2}" opacity="{0.9 if blanco else 0.6}" stroke-linecap="round"/>')
    z('</g>')
    for x in (220, 300, 470, 530):
        z(f'<ellipse cx="{x}" cy="414" rx="22" ry="10" fill="#d88a96"/>')
    z.guardar()
    return _a(n)


# =========================================================================== 03 · chocolate
def semilla_cacao(n="semilla_cacao", hueca=False):
    """Semilla de cacao seca (400×300). `hueca`: abierta por la mitad, vacía y rellena de arena (falsificación) → 500×360."""
    if not hueca:
        w, h = 400, 300
        z = Lz(n, w, h, **CALIDA)
        sombra_suelo(z, 200, 262, 150, 18)
        d = _suave([(40, 150), (90, 70), (200, 44), (320, 66), (365, 150), (320, 230), (200, 254), (90, 232)])
        z(f'<path d="{d}" fill="{z.rad((160, 110), 230, [(0, "#a8623a"), (0.6, "#6a3218"), (1, "#3a1808")])}"/>',
          '<path d="M70 150 Q200 120 340 150" stroke="#3a1808" stroke-width="5" fill="none" opacity="0.6"/>',
          '<path d="M110 92 Q200 66 280 80" stroke="#e8a878" stroke-width="10" fill="none" opacity="0.45" stroke-linecap="round"/>')
        r = random.Random(9)
        for _ in range(18):
            x, y = r.uniform(80, 320), r.uniform(80, 220)
            z(f'<path d="M{F(x)} {F(y)} q{F(r.uniform(-14, 14))} {F(r.uniform(-6, 6))} {F(r.uniform(-20, 20))} 0" stroke="#3a1808" stroke-width="2" fill="none" opacity="0.35"/>')
        z.guardar()
        return _a(n)
    w, h = 500, 360
    z = Lz(n, w, h, **CALIDA)
    sombra_suelo(z, 250, 330, 200, 20)
    z('<path d="M40 330 Q120 240 250 250 Q380 240 460 330 Z" fill="#d8b878"/>')   # montoncito de arena
    r = random.Random(4)
    for _ in range(120):
        z(f'<circle cx="{F(r.uniform(70, 430))}" cy="{F(r.uniform(270, 328))}" r="{F(r.uniform(1.5, 3.5))}" fill="{r.choice(("#b8985a", "#f0d8a0", "#a88848"))}"/>')
    for k, (cx, rot) in enumerate(((150, -25), (340, 25))):   # las dos mitades de la cáscara
        z(f'<g transform="rotate({rot} {cx} 170)"><path d="M{cx - 90} 170 Q{cx - 80} 80 {cx} 70 Q{cx + 80} 80 {cx + 90} 170 Q{cx} 150 {cx - 90} 170 Z" '
          f'fill="{z.lin((cx - 90, 70), (cx + 90, 170), [(0, "#a8623a"), (1, "#4a2010")])}"/>'
          f'<path d="M{cx - 76} 166 Q{cx} 140 {cx + 76} 166 Q{cx} 120 {cx - 76} 166 Z" fill="#2a0e04"/></g>')
    for k in range(30):   # arena que cae de la cáscara
        z(f'<circle cx="{F(r.uniform(220, 280))}" cy="{F(r.uniform(150, 260))}" r="{F(r.uniform(2, 4))}" fill="#e0c080"/>')
    z.guardar()
    return _a(n)


def mazorca_cacao(n="mazorca_cacao", abierta=False):
    """Fruto del cacao (mazorca, 500×800, vertical) amarillo anaranjado con surcos; `abierta`: partido (800×600) con la pulpa
    blanca y las semillas dentro."""
    if not abierta:
        w, h = 500, 800
        z = Lz(n, w, h, **CALIDA)
        d = _suave([(250, 40), (370, 150), (420, 380), (380, 620), (250, 770), (120, 620), (80, 380), (130, 150)])
        z(f'<path d="{d}" fill="{z.rad((200, 300), 450, [(0, "#ffd04a"), (0.5, "#e88a1a"), (1, "#8a3a0a")])}"/>')
        for k in range(-3, 4):   # surcos
            x = 250 + k * 50
            z(f'<path d="M250 60 Q{F(x + k * 18)} 400 250 750" stroke="#a84a0a" stroke-width="7" fill="none" opacity="0.5"/>')
        z(f'<path d="M170 180 Q130 380 180 560" stroke="#fff0a0" stroke-width="18" fill="none" opacity="0.4" stroke-linecap="round"/>',
          '<path d="M250 40 L250 0" stroke="#5a3a1a" stroke-width="22" stroke-linecap="round"/>')
        z.guardar()
        return _a(n)
    w, h = 800, 600
    z = Lz(n, w, h, **CALIDA)
    sombra_suelo(z, 400, 560, 330, 26)
    z(f'<path d="M40 300 Q60 120 400 100 Q740 120 760 300 Q740 480 400 500 Q60 480 40 300 Z" fill="{z.lin((0, 100), (0, 500), [(0, "#ffb03a"), (1, "#8a3a0a")])}"/>',
      f'<path d="M80 300 Q100 160 400 146 Q700 160 720 300 Q700 440 400 456 Q100 440 80 300 Z" fill="#f6f0e4"/>')
    r = random.Random(14)
    for i in range(5):
        for j in range(2):
            x, y = 190 + i * 105, 250 + j * 105
            z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="48" ry="34" fill="{z.rad((x - 14, y - 10), 50, [(0, "#d8a0b8"), (1, "#7a3a5a")])}" transform="rotate({F(r.uniform(-15, 15))} {F(x)} {F(y)})"/>',
              f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="52" ry="38" fill="#ffffff" opacity="0.35"/>')
    z.guardar()
    return _a(n)


def arbol_cacao(n="arbol_cacao"):
    """Árbol de cacao (900×1300): tronco con los frutos pegados al tronco y hojas grandes arriba. Base en y=1270."""
    w, h = 900, 1300
    z = Lz(n, w, h, **CALIDA)
    sombra_suelo(z, 450, 1270, 260, 30)
    z(f'<path d="M400 1280 Q380 900 410 600 Q420 450 380 300 L440 290 Q470 450 470 600 Q480 900 520 1280 Z" fill="{z.lin((380, 0), (520, 0), [(0, "#3a2414"), (0.5, "#7a5234"), (1, "#2a180c")])}"/>',
      '<path d="M430 600 Q560 470 700 420 M420 700 Q300 560 170 520" stroke="#4a2e18" stroke-width="30" fill="none" stroke-linecap="round"/>')
    r = random.Random(17)
    for _ in range(46):   # hojas
        x, y = r.uniform(80, 820), r.uniform(60, 560)
        a = r.uniform(-60, 60)
        col = r.choice(("#2e6a2a", "#3e8a34", "#1e4a1e", "#5aa040"))
        z(f'<g transform="rotate({F(a)} {F(x)} {F(y)})"><path d="M{F(x - 90)} {F(y)} Q{F(x)} {F(y - 46)} {F(x + 90)} {F(y)} Q{F(x)} {F(y + 46)} {F(x - 90)} {F(y)} Z" fill="{col}"/>'
          f'<path d="M{F(x - 84)} {F(y)} L{F(x + 84)} {F(y)}" stroke="#a8d080" stroke-width="3" opacity="0.5"/></g>')
    for (x, y, a, c) in ((360, 760, -20, "#e88a1a"), (520, 690, 18, "#ffc040"), (350, 950, -8, "#c84a1a"), (540, 1000, 12, "#e8a020"), (470, 860, 4, "#ffb030")):
        z(f'<g transform="rotate({a} {x} {y})"><path d="{_suave([(x, y - 90), (x + 50, y - 40), (x + 56, y + 40), (x, y + 100), (x - 56, y + 40), (x - 50, y - 40)])}" '
          f'fill="{z.rad((x - 20, y - 20), 120, [(0, "#fff0a0"), (0.4, c), (1, "#6a2a08")])}"/>'
          f'<path d="M{x} {y - 86} Q{x + 14} {y} {x} {y + 96} M{x} {y - 86} Q{x - 14} {y} {x} {y + 96}" stroke="#8a3a0a" stroke-width="4" fill="none" opacity="0.5"/></g>')
    z.guardar()
    return _a(n)


def vaso_cacao(n="vaso_cacao", espuma=True):
    """Vaso alto cilíndrico de barro pintado (500×800, base y=770) con bandas geométricas genéricas (no copia ningún vaso real)
    y espuma de chocolate que asoma arriba."""
    w, h = 500, 800
    z = Lz(n, w, h, **CALIDA)
    sombra_suelo(z, 250, 772, 200, 24)
    cuerpo = "M80 200 L95 740 Q250 790 405 740 L420 200 Z"
    z(f'<path d="{cuerpo}" fill="{z.lin((80, 0), (420, 0), [(0, "#6a2a10"), (0.35, "#d8783a"), (0.55, "#e89050"), (1, "#5a200a")])}"/>')
    cl = z.clip(cuerpo)
    z(f'<g clip-path="{cl}">')
    for y in (250, 680):
        z(f'<rect x="60" y="{y}" width="380" height="26" fill="#2a120a"/>')
    for k in range(9):   # greca en zigzag
        x = 80 + k * 40
        z(f'<path d="M{x} 300 L{x + 20} 330 L{x + 40} 300" stroke="#f4e0b0" stroke-width="7" fill="none"/>')
    for k in range(4):   # rombos y puntos
        x = 120 + k * 88
        z(f'<path d="M{x} 420 L{x + 34} 480 L{x} 540 L{x - 34} 480 Z" fill="#2a120a" opacity="0.85"/><circle cx="{x}" cy="480" r="10" fill="#f4e0b0"/>')
    z(f'<rect x="60" y="590" width="380" height="14" fill="#f4e0b0" opacity="0.8"/>',
      f'<rect x="150" y="200" width="40" height="560" fill="#ffffff" opacity="0.12"/>')
    z('</g>')
    z(f'<ellipse cx="250" cy="200" rx="170" ry="34" fill="#3a1608"/>')
    if espuma:
        r = random.Random(2)
        pts = [(90, 200)] + [(100 + k * 30, 150 - r.uniform(0, 70)) for k in range(11)] + [(410, 200)]
        d = "M90 205 " + " ".join(f"Q{F(x - 15)} {F(y - 30)} {F(x)} {F(y)}" for x, y in pts[1:]) + " Q250 240 90 205 Z"
        z(f'<path d="{d}" fill="{z.lin((0, 60), (0, 230), [(0, "#f6e0c0"), (0.6, "#c88a5a"), (1, "#8a4a22")])}"/>')
        for _ in range(26):
            x, y = r.uniform(110, 390), r.uniform(110, 200)
            z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(4, 12))}" fill="#fff4e0" opacity="0.55"/>')
    z.guardar()
    return _a(n)


def jarra(n="jarra"):
    """Vasija de barro de boca ancha (520×560) inclinada para verter hacia la derecha (la boca arriba a la derecha, en ≈ (470, 120))."""
    w, h = 520, 560
    z = Lz(n, w, h, **CALIDA)
    d = "M120 160 Q40 300 110 450 Q200 540 330 500 Q460 440 470 300 Q480 210 430 130 Q470 110 480 90 L400 60 Q380 100 340 110 Q200 100 120 160 Z"
    z(f'<path d="{d}" fill="{z.rad((220, 260), 320, [(0, "#e8945a"), (0.6, "#a8521e"), (1, "#5a240a")])}"/>',
      '<path d="M90 330 Q250 380 455 300" stroke="#2a120a" stroke-width="18" fill="none"/>',
      '<path d="M100 360 Q250 410 452 330" stroke="#f4e0b0" stroke-width="6" fill="none" stroke-dasharray="20 12"/>',
      '<path d="M150 200 Q120 300 160 400" stroke="#ffd0a0" stroke-width="16" fill="none" opacity="0.35" stroke-linecap="round"/>',
      '<ellipse cx="440" cy="76" rx="48" ry="18" fill="#3a1608" transform="rotate(25 440 76)"/>')
    z.guardar()
    return _a(n)


def chorro(n="chorro"):
    """Chorro de chocolate que cae (160×700), de arriba abajo, con burbujas."""
    w, h = 160, 700
    z = Lz(n, w, h, **CALIDA)
    z(f'<path d="M60 0 Q90 200 66 400 Q56 560 80 700 L96 700 Q76 560 92 400 Q112 200 100 0 Z" fill="{z.lin((60, 0), (100, 0), [(0, "#5a240a"), (0.5, "#a85a2a"), (1, "#3a1406")])}"/>',
      '<path d="M78 10 Q96 200 76 400" stroke="#f0b080" stroke-width="4" fill="none" opacity="0.6"/>')
    z.guardar(textura=False)
    return _a(n)


def copa_noble(n="copa_noble"):
    """Copa con pie, de barro pulido rojo y negro con dibujos geométricos genéricos (600×700, base y=680), llena de espuma."""
    w, h = 600, 700
    z = Lz(n, w, h, **CALIDA)
    sombra_suelo(z, 300, 682, 200, 22)
    z(f'<path d="M190 680 L220 560 L380 560 L410 680 Z" fill="{z.lin((190, 0), (410, 0), [(0, "#4a120a"), (0.5, "#b8402a"), (1, "#3a0e06")])}"/>')
    taza = "M80 200 Q90 470 260 560 L340 560 Q510 470 520 200 Z"
    z(f'<path d="{taza}" fill="{z.lin((80, 0), (520, 0), [(0, "#5a160a"), (0.4, "#d0502e"), (0.6, "#e06a40"), (1, "#4a1206")])}"/>')
    cl = z.clip(taza)
    z(f'<g clip-path="{cl}"><rect x="60" y="240" width="480" height="30" fill="#1a0806"/>')
    for k in range(7):
        x = 120 + k * 60
        z(f'<circle cx="{x}" cy="330" r="18" fill="none" stroke="#f4e0b0" stroke-width="6"/><circle cx="{x}" cy="330" r="6" fill="#1a0806"/>')
    for k in range(10):
        x = 90 + k * 46
        z(f'<path d="M{x} 400 L{x + 23} 440 L{x + 46} 400" stroke="#1a0806" stroke-width="10" fill="none"/>')
    z('<path d="M150 220 Q150 400 230 500" stroke="#ffd0b0" stroke-width="18" fill="none" opacity="0.3" stroke-linecap="round"/></g>')
    z(f'<ellipse cx="300" cy="200" rx="220" ry="40" fill="#3a1608"/>')
    r = random.Random(5)
    d = "M86 205 " + " ".join(f"Q{F(100 + k * 36 - 18)} {F(150 - r.uniform(10, 70))} {F(100 + k * 36)} {F(170 - r.uniform(0, 40))}" for k in range(12)) + " L516 205 Q300 245 86 205 Z"
    z(f'<path d="{d}" fill="{z.lin((0, 90), (0, 240), [(0, "#f6e0c0"), (0.6, "#c88a5a"), (1, "#8a4a22")])}"/>')
    for _ in range(20):
        z(f'<circle cx="{F(r.uniform(120, 480))}" cy="{F(r.uniform(130, 200))}" r="{F(r.uniform(4, 11))}" fill="#fff4e0" opacity="0.55"/>')
    z.guardar()
    return _a(n)


def conejo(n="conejo"):
    """Conejo pardo sentado de perfil (700×600, mira a la derecha), base y=570."""
    w, h = 700, 600
    z = Lz(n, w, h, **CALIDA)
    sombra_suelo(z, 330, 572, 230, 22)
    pel = mat("#9a7a5a", "#d0b08a", "#5a4028")
    z(f'<path d="M110 560 Q60 400 180 300 Q300 230 420 300 Q480 360 470 470 Q460 560 380 568 Z" fill="{z.lin((0, 240), (0, 570), [(0, pel["l"]), (0.6, pel["b"]), (1, pel["s"])])}"/>',
      f'<circle cx="100" cy="470" r="46" fill="#f4ece0"/>',
      f'<path d="M400 320 Q420 200 520 190 Q620 200 620 290 Q600 360 500 370 Q430 370 400 320 Z" fill="{z.lin((400, 0), (620, 0), [(0, pel["b"]), (1, pel["l"])])}"/>',
      f'<path d="M470 210 Q420 60 460 20 Q510 50 512 200 Z" fill="{pel["b"]}"/><path d="M474 196 Q440 80 464 46 Q496 80 500 196 Z" fill="#e8b0a8"/>',
      f'<path d="M520 200 Q520 60 570 40 Q600 90 548 210 Z" fill="{pel["s"]}"/>',
      '<circle cx="560" cy="262" r="13" fill="#1a0e06"/><circle cx="556" cy="257" r="4" fill="#fff"/>',
      '<ellipse cx="616" cy="300" rx="9" ry="7" fill="#b86a6a"/>',
      '<path d="M612 310 L680 300 M612 314 L676 326" stroke="#f4f0e8" stroke-width="2" opacity="0.7"/>',
      f'<ellipse cx="420" cy="560" rx="60" ry="14" fill="{pel["s"]}"/>')
    r = random.Random(22)
    for _ in range(90):
        x, y = r.uniform(130, 460), r.uniform(300, 550)
        z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(-12, -5))} {F(r.uniform(4, 10))}" stroke="{r.choice((pel["s"], pel["l"]))}" stroke-width="2" opacity="0.5"/>')
    z.guardar()
    return _a(n)


def chile(n="chile"):
    """Chile rojo seco (500×220) con su rabito verde."""
    w, h = 500, 220
    z = Lz(n, w, h, **CALIDA)
    z(f'<path d="M80 100 Q200 40 380 80 Q460 110 480 170 Q400 130 300 140 Q160 150 80 140 Z" fill="{z.lin((0, 40), (0, 170), [(0, "#ff5a3a"), (0.5, "#c81a10"), (1, "#5a0804")])}"/>',
      '<path d="M120 92 Q240 60 380 90" stroke="#ffb0a0" stroke-width="8" fill="none" opacity="0.5" stroke-linecap="round"/>',
      '<path d="M84 110 Q40 100 20 60 Q50 70 70 90" fill="#3a7a2a"/><ellipse cx="86" cy="118" rx="16" ry="26" fill="#2e6a22"/>')
    z.guardar()
    return _a(n)


def mazorca_maiz(n="mazorca_maiz"):
    """Mazorca de maíz (300×700, vertical) con granos y hojas abiertas."""
    w, h = 300, 700
    z = Lz(n, w, h, **CALIDA)
    z('<path d="M150 690 Q30 560 60 300 Q80 380 120 640 Z M150 690 Q270 560 240 300 Q220 380 180 640 Z" fill="#8ab04a"/>')
    z(f'<path d="M150 60 Q230 120 220 400 Q210 600 150 650 Q90 600 80 400 Q70 120 150 60 Z" fill="#c8901a"/>')
    for i in range(20):
        y = 100 + i * 27
        hw = 62 * math.sin(math.pi * (i + 1) / 22) + 8
        for j in range(-3, 4):
            x = 150 + j * hw / 3.4
            z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(hw / 8.5)}" ry="12" fill="{z.rad((x - 3, y - 4), 14, [(0, "#fff2a0"), (1, "#e8a820")])}"/>')
    z('<path d="M150 690 Q60 600 40 420 Q100 520 150 640 Z" fill="#a8c860"/>')
    z.guardar()
    return _a(n)


def miel(n="miel"):
    """Cuenco de barro con miel dorada que gotea (500×420, base y=400)."""
    w, h = 500, 420
    z = Lz(n, w, h, **CALIDA)
    sombra_suelo(z, 250, 402, 190, 20)
    z(f'<path d="M50 170 Q60 380 250 400 Q440 380 450 170 Z" fill="{z.lin((50, 0), (450, 0), [(0, "#6a2a10"), (0.4, "#c8703a"), (1, "#5a200a")])}"/>',
      f'<ellipse cx="250" cy="170" rx="200" ry="44" fill="{z.rad((220, 160), 200, [(0, "#ffe080"), (1, "#d88a10")])}"/>',
      '<path d="M380 180 Q392 250 384 290 Q378 310 388 320 Q400 310 394 290 Q404 240 400 184 Z" fill="#e8a020"/>',
      '<path d="M90 230 Q250 270 410 230" stroke="#2a120a" stroke-width="10" fill="none"/>',
      '<ellipse cx="200" cy="160" rx="70" ry="12" fill="#fff4c0" opacity="0.6"/>')
    z.guardar()
    return _a(n)


def canela(n="canela"):
    """Tres ramas de canela (500×300)."""
    w, h = 500, 300
    z = Lz(n, w, h, **CALIDA)
    sombra_suelo(z, 250, 270, 200, 18)
    for k, (y, a) in enumerate(((120, -6), (170, 3), (215, -2))):
        z(f'<g transform="rotate({a} 250 {y})"><rect x="60" y="{y - 22}" width="380" height="44" rx="20" fill="{z.lin((0, y - 22), (0, y + 22), [(0, "#c8784a"), (0.5, "#8a4a22"), (1, "#5a2a10")])}"/>'
          f'<ellipse cx="440" cy="{y}" rx="16" ry="22" fill="#6a3418"/><path d="M432 {y - 10} Q448 {y} 432 {y + 10}" stroke="#c8784a" stroke-width="4" fill="none"/>'
          f'<path d="M80 {y - 12} L420 {y - 12}" stroke="#e8a878" stroke-width="4" opacity="0.6"/></g>')
    z.guardar()
    return _a(n)


def tableta(n="tableta"):
    """Tableta de chocolate genérica (700×500) en relieve, sin letras ni marca, con una esquina mordida."""
    w, h = 700, 500
    z = Lz(n, w, h, **CALIDA)
    sombra_suelo(z, 350, 470, 300, 24)
    d = "M60 60 L640 60 L640 360 Q600 380 610 420 L560 440 L60 440 Z"
    z(f'<path d="{d}" fill="#3a1a0a"/>')
    for i in range(5):
        for j in range(3):
            x, y = 80 + i * 112, 80 + j * 120
            if i == 4 and j == 2:
                continue
            z(f'<rect x="{x}" y="{y}" width="98" height="104" rx="8" fill="{z.lin((x, y), (x + 98, y + 104), [(0, "#8a4a2a"), (0.5, "#5a2a12"), (1, "#2a1006")])}"/>',
              f'<rect x="{x + 14}" y="{y + 14}" width="70" height="76" rx="6" fill="#6a3418"/>',
              f'<path d="M{x + 8} {y + 8} L{x + 90} {y + 8}" stroke="#c8844a" stroke-width="3" opacity="0.6"/>')
    z.guardar()
    return _a(n)


def metate(n="metate"):
    """Metate de piedra volcánica con tres patas (900×520, base y=500), con la mano de moler y pasta de cacao."""
    w, h = 900, 520
    z = Lz(n, w, h, **CALIDA)
    sombra_suelo(z, 450, 500, 380, 26)
    pie = mat("#4a4a4e", "#7a7a80", "#1e1e22")
    for x in (180, 700, 450):
        z(f'<path d="M{x - 40} 500 L{x - 30} 360 L{x + 30} 360 L{x + 40} 500 Z" fill="{z.lin((x - 40, 0), (x + 40, 0), [(0, pie["s"]), (0.5, pie["l"]), (1, pie["s"])])}"/>')
    z(f'<path d="M80 300 Q450 220 820 220 L840 300 Q450 330 70 380 Z" fill="{z.lin((0, 220), (0, 380), [(0, "#8a8a90"), (1, "#2e2e32")])}"/>',
      f'<path d="M200 290 Q450 250 700 248 Q600 280 260 310 Z" fill="#4a1e0a"/>')
    r = random.Random(3)
    for _ in range(80):
        z(f'<circle cx="{F(r.uniform(90, 820))}" cy="{F(r.uniform(240, 360))}" r="{F(r.uniform(1.5, 4))}" fill="#1a1a1e" opacity="0.5"/>')
    z(f'<g transform="rotate(-8 450 220)"><rect x="250" y="190" width="420" height="62" rx="31" fill="{z.lin((0, 190), (0, 252), [(0, "#a8a8ae"), (0.5, "#6a6a70"), (1, "#2a2a2e")])}"/>'
      f'<path d="M270 202 L650 202" stroke="#e0e0e4" stroke-width="6" opacity="0.4"/></g>')
    z.guardar()
    return _a(n)


MAYA = _pj(nombre="maya", fem=True, peinado="coleta", pelo="#140e0a", top=mat("#f2ece0", "#ffffff", "#b8aa94"), prenda="camiseta", manga="corta",
           pant=mat("#3a5a8a", "#5a7ab0", "#1e3050"), edad=30, piel=PIEL3, iris="#1a100a", calzado="zapato", bota=mat("#6a4a2a"))
NOBLE = _pj(nombre="noble", peinado="corto", pelo="#140e0a", top=mat("#1e7a6a", "#3fa894", "#0e3e36"), prenda="camiseta", manga="corta",
            pant=mat("#1e7a6a"), edad=40, piel=PIEL3, iris="#1a100a")


def maya_vierte(n="maya_vierte", fot="a"):
    """Mujer de frente que pasa el chocolate de una vasija (mano izquierda en alto) a un vaso (mano derecha abajo) para hacer espuma.
    Lleva huipil blanco con bordado y falda azul. 600×1000, pies en y=975. La vasija queda en ≈ (175, 300) y el vaso en ≈ (430, 640)."""
    w, h, u = 600, 1000, 108
    z = IP._cuadro(n, w, h, CALIDA)
    suelo = h - 25
    Pv = (w / 2, suelo - pie_suelo(u))
    sombra_suelo(z, w / 2, suelo - 6, 1.4 * u)
    alta, baja = (140, 330), (400, 600)
    figura(z, Pv, u, MAYA, "frente", cab=dict(ex="concentrada", ang=-4),
           brazos=[dict(lado="L", obj=alta, flex=1, ah=140, mano=dict(t="lado", c=0.55, pal=1), z=40),
                   dict(lado="R", obj=baja, flex=-1, ah=60, mano=dict(t="lado", c=0.55, pal=-1), z=41)],
           piernas=[dict(lado="L", a1=-5, a2=-1, pie=dict(vista="frente")), dict(lado="R", a1=5, a2=1, pie=dict(vista="frente"))])
    # falda larga azul por encima de las piernas y bordado del huipil
    z(f'<path d="M{F(Pv[0] - 1.05 * u)} {F(Pv[1] - 0.25 * u)} L{F(Pv[0] + 1.05 * u)} {F(Pv[1] - 0.25 * u)} L{F(Pv[0] + 1.3 * u)} {F(suelo - 0.35 * u)} L{F(Pv[0] - 1.3 * u)} {F(suelo - 0.35 * u)} Z" '
      f'fill="{z.lin((Pv[0] - 1.3 * u, 0), (Pv[0] + 1.3 * u, 0), [(0, "#1e3050"), (0.4, "#3a5a8a"), (1, "#162640")])}"/>',
      f'<path d="M{F(Pv[0] - 1.25 * u)} {F(suelo - 0.55 * u)} L{F(Pv[0] + 1.25 * u)} {F(suelo - 0.55 * u)}" stroke="#e8c040" stroke-width="10" stroke-dasharray="18 10"/>',
      f'<path d="M{F(Pv[0] - 1.0 * u)} {F(Pv[1] - 0.45 * u)} L{F(Pv[0] + 1.0 * u)} {F(Pv[1] - 0.45 * u)}" stroke="#c8302a" stroke-width="14"/>',
      f'<path d="M{F(Pv[0] - 1.0 * u)} {F(Pv[1] - 0.45 * u)} L{F(Pv[0] + 1.0 * u)} {F(Pv[1] - 0.45 * u)}" stroke="#2a8a5a" stroke-width="5" stroke-dasharray="10 8"/>')
    # vasija arriba (inclinada) y vaso abajo, en las manos
    x, y = alta
    z(f'<g transform="rotate(35 {x} {y})"><path d="M{x - 60} {y - 50} Q{x - 80} {y + 30} {x - 30} {y + 70} Q{x} {y + 84} {x + 30} {y + 70} Q{x + 80} {y + 30} {x + 60} {y - 50} Z" '
      f'fill="{z.rad((x - 20, y), 100, [(0, "#e8945a"), (1, "#7a3010")])}"/>'
      f'<ellipse cx="{x}" cy="{y - 50}" rx="60" ry="14" fill="#3a1608"/><path d="M{x - 66} {y} Q{x} {y + 18} {x + 66} {y}" stroke="#2a120a" stroke-width="8" fill="none"/></g>')
    x, y = baja
    z(f'<path d="M{x - 48} {y - 70} L{x - 42} {y + 70} Q{x} {y + 84} {x + 42} {y + 70} L{x + 48} {y - 70} Z" fill="{z.lin((x - 48, 0), (x + 48, 0), [(0, "#6a2a10"), (0.4, "#d8783a"), (1, "#5a200a")])}"/>',
      f'<path d="M{x - 46} {y - 40} L{x + 46} {y - 40}" stroke="#2a120a" stroke-width="10"/><path d="M{x - 44} {y + 20} L{x + 44} {y + 20}" stroke="#f4e0b0" stroke-width="5" stroke-dasharray="10 6"/>',
      f'<ellipse cx="{x}" cy="{y - 70}" rx="48" ry="12" fill="#3a1608"/>',
      f'<path d="M{x - 46} {y - 72} Q{x - 30} {y - 100} {x - 10} {y - 84} Q{x + 10} {y - 110} {x + 30} {y - 86} Q{x + 50} {y - 96} {x + 46} {y - 72} Z" fill="#e8c8a0"/>')
    # chorro de chocolate de la vasija al vaso (a/b: ondula distinto)
    ax, ay = alta[0] + 78, alta[1] - 7
    q = 40 if fot == "a" else 70
    z(f'<path d="M{ax - 8} {ay} Q{ax + q} {ay + 40} {x - 14} {y - 80} L{x + 16} {y - 80} Q{ax + q + 34} {ay + 50} {ax + 22} {ay + 6} Z" fill="{z.lin((0, ay), (0, y), [(0, "#c87a40"), (1, "#6a2e10")])}"/>',
      f'<path d="M{ax + 6} {ay + 6} Q{ax + q + 6} {ay + 64} {x} {y - 84}" stroke="#f0b080" stroke-width="3" fill="none" opacity="0.6"/>')
    for k in range(5):
        z(f'<circle cx="{x - 30 + k * 15 + (6 if fot == "b" else 0)}" cy="{y - 92 - (k % 2) * 10}" r="{5 + k % 3}" fill="#fff4e0" opacity="0.7"/>')
    z.guardar()
    return _a(n)


def _tocado():
    """Tocado genérico de plumas verdes y banda dorada sobre el busto (coordenadas del busto 900×900). No copia ningún penacho real."""
    s = '<path d="M300 280 Q450 220 600 280 L604 318 Q450 262 296 318 Z" fill="#e8b830"/>'
    for k in range(9):
        a = -60 + k * 15
        col = ("#1e8a5a", "#2aa86a", "#0e6a4a")[k % 3]
        s += (f'<g transform="rotate({a} 450 290)"><path d="M450 290 Q420 170 450 40 Q480 170 450 290 Z" fill="{col}"/>'
              f'<path d="M450 280 L450 60" stroke="#c8f0d0" stroke-width="3" opacity="0.6"/><ellipse cx="450" cy="80" rx="12" ry="18" fill="#2a6ac8"/></g>')
    for x in (330, 390, 450, 510, 570):
        s += f'<circle cx="{x}" cy="{300 - abs(x - 450) * 0.15}" r="11" fill="#c8302a"/>'
    for x in (300, 600):
        s += f'<circle cx="{x}" cy="430" r="26" fill="#2aa88a"/><circle cx="{x}" cy="430" r="12" fill="#e8b830"/>'
    return s


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # piezas y fondos de los bancos del 2026-12-09 y 2026-12-10 (cargados por ruta)
    if not os.path.exists(os.path.join(dirsvg, "bg_tianguis.svg")):
        E = _carga("ilus_1209e", "2026-12-09-banco-e")
        Lm = _carga("ilus_1209l", "2026-12-09-banco-l")
        M = _carga("ilus_1209m", "2026-12-09-banco-m")
        K = _carga("ilus_1210k", "2026-12-10-banco-k")
        D = _carga("ilus_1209d", "2026-12-09-banco-d")
        Bb = _carga("ilus_1210b", "2026-12-10-banco-b")
        Jb = _carga("ilus_1209j", "2026-12-09-banco-j")
        Fm = _carga("ilus_1209f", "2026-12-09-banco-f")
        ilus.OUT = dirsvg
        M.azucar()
        E.musculo("musculo"); E.fibras("fibras")
        K.neurona("neurona"); K.neurona("neurona_chispa", True)
        D.candado()
        Jb.microscopio()
        Lm.bergantin()
        for i, (f, nombre) in enumerate(((E.bg_musculo, "bg_musculo"), (M.bg_cuerpo, "bg_cuerpo"), (Lm.bg_laboratorio, "bg_laboratorio"),
                                         (Lm.bg_fogon, "bg_fogon"), (Bb.bg_selva, "bg_selva"), (Fm.bg_mar_abierto, "bg_mar_abierto"), (D.bg_xochimilco, "bg_xochimilco"))):
            L = IE.Lienzo(nombre, 1080, 1920, 9900 + i * 13)
            f(L)
            L.guardar(dirsvg, nombre)
    ilus.OUT = dirsvg
    # 01
    tirita("tirita_a", "a"); tirita("tirita_b", "b"); almendra(); termostato(); termostato_aguja()
    dientes("dientes_a", "a"); dientes("dientes_b", "b"); fiebre("fiebre_a", "a"); fiebre("fiebre_b", "b"); grasa_parda(); cabeza_hipo()
    # 02
    _a(busto("joven", JOVEN, "neutra", luz=SALA)); _a(busto("canosa", CANOSA, "sorpresa", luz=SALA, ang=-3))
    foliculo("foliculo_color", True); foliculo("foliculo_blanco", False); melanocito(); cuero_cabelludo(); cana(); cana("pelo_castano", True)
    raton_negro(); raton_negro("raton_canas", True)
    # 03
    semilla_cacao(); semilla_cacao("semilla_hueca", True); mazorca_cacao(); mazorca_cacao("mazorca_abierta", True); arbol_cacao()
    vaso_cacao(); jarra(); chorro(); copa_noble(); conejo(); chile(); mazorca_maiz(); miel(); canela(); tableta(); metate(); maya_vierte("maya_vierte_a", "a"); maya_vierte("maya_vierte_b", "b")
    _a(busto("noble0", NOBLE, "neutra", luz=CALIDA)); _encima("noble0", "noble", _tocado())
    fondos = ((bg_tianguis, {}, "bg_tianguis"), (bg_tianguis, {"noche": True}, "bg_tianguis_tarde"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9970 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


def bg_tianguis(L, sem=1310, noche=False):
    """Mercado al aire libre junto a un lago, con volcanes nevados al fondo y un templo escalonado genérico; puestos con toldos y
    montones de mercancía en esteras. Sin personas. Suelo (y) ≈ 1420."""
    w, h = L.w, L.h
    r = random.Random(sem)
    if noche:
        L.add(L.rect(L.lg((0, "#2a1a4a"), (0.45, "#c8603a"), (0.75, "#ffb070"))))
    else:
        L.add(L.rect(L.lg((0, "#5aa0d8"), (0.5, "#a8d4ee"), (0.75, "#e8f4fa"))))
    for _ in range(5):
        x, y = r.uniform(0, w), r.uniform(150, 520)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(90, 180):.0f}" ry="{r.uniform(18, 36):.0f}" fill="#ffffff" opacity="0.6"/>')
    lej = "#8aa0c0" if not noche else "#7a5a7a"
    for (x0, x1, xt, yt) in ((-100, 520, 220, 640), (380, 1180, 800, 700)):   # volcanes con nieve
        L.add(f'<path d="M{x0} 980 L{xt - 50} {yt} Q{xt} {yt - 20} {xt + 50} {yt} L{x1} 980 Z" fill="{lej}"/>',
              f'<path d="M{xt - 50} {yt} Q{xt} {yt - 20} {xt + 50} {yt} L{xt + 90} {yt + 70} L{xt + 40} {yt + 50} L{xt} {yt + 80} L{xt - 40} {yt + 50} L{xt - 90} {yt + 70} Z" fill="#f4f6fa" opacity="0.9"/>')
    L.add(L.bruma(950, 140, "#ffffff", 0.45))
    L.add(f'<rect x="0" y="980" width="{w}" height="120" fill="{L.lg((0, "#5a8ab0" if not noche else "#6a4a6a"), (1, "#3a6a8a" if not noche else "#4a3050"))}"/>')
    for k in range(8):
        L.add(f'<path d="M{r.uniform(0, w):.0f} {1000 + k * 12} l{r.uniform(60, 140):.0f} 0" stroke="#ffffff" stroke-width="3" opacity="0.35"/>')
    # templo escalonado genérico (lejos, a la derecha)
    for k in range(5):
        y = 1080 - k * 44
        L.add(f'<rect x="{660 + k * 24}" y="{y - 44}" width="{300 - k * 48}" height="44" fill="{"#c8b8a0" if k % 2 else "#b8a890"}"/>')
    L.add('<rect x="770" y="820" width="80" height="60" fill="#a83a2a"/><path d="M760 820 L810 790 L860 820 Z" fill="#7a2a1a"/>',
          '<rect x="790" y="860" width="40" height="220" fill="#8a7a64" opacity="0.6"/>')
    # plaza
    L.add(f'<path d="M0 1080 L{w} 1080 L{w} {h} L0 {h} Z" fill="{L.lg((0, "#c8a878"), (1, "#8a6a42"))}"/>')
    for k in range(10):
        y = 1100 + k * 85
        L.add(f'<path d="M0 {y} L{w} {y}" stroke="#7a5a36" stroke-width="2" opacity="0.25"/>')
    # puestos con toldo y esteras con montones
    for (x, y, s) in ((170, 1180, 0.8), (900, 1200, 0.85), (540, 1300, 1.0), (120, 1500, 1.2), (960, 1520, 1.2)):
        col = r.choice(("#c8402a", "#e8a030", "#2a8a7a", "#f2ece0"))
        L.add(f'<path d="M{x - 150 * s:.0f} {y - 170 * s:.0f} L{x + 150 * s:.0f} {y - 170 * s:.0f} L{x + 170 * s:.0f} {y - 120 * s:.0f} L{x - 170 * s:.0f} {y - 120 * s:.0f} Z" fill="{col}"/>',
              f'<path d="M{x - 140 * s:.0f} {y - 120 * s:.0f} L{x - 140 * s:.0f} {y:.0f} M{x + 140 * s:.0f} {y - 120 * s:.0f} L{x + 140 * s:.0f} {y:.0f}" stroke="#5a3a1a" stroke-width="{8 * s:.0f}"/>',
              f'<ellipse cx="{x}" cy="{y:.0f}" rx="{160 * s:.0f}" ry="{34 * s:.0f}" fill="#d8b870"/>')
        for k in range(3):
            mx = x + (k - 1) * 90 * s
            c = r.choice(("#6a3218", "#c81a10", "#e8b020", "#3e8a34", "#8a5a2a"))
            L.add(f'<path d="M{mx - 36 * s:.0f} {y - 4:.0f} Q{mx:.0f} {y - 70 * s:.0f} {mx + 36 * s:.0f} {y - 4:.0f} Z" fill="{c}"/>')
    if noche:
        L.add(L.luz(300, 700, 700, 500, "#ffb070", 0.35))
    else:
        L.add(L.luz(250, 400, 700, 600, "#fff4d8", 0.35))
    L.add(L.oscuridad(540, 1000, 900, 1300, "#0a0a14", 0.4, 0.0, 0.15))
    return {}


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
