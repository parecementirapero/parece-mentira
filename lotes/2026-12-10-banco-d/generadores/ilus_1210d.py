"""Ilustraciones del lote 2026-12-10-banco-d (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
piezas de los bancos del 2026-12-09 cargadas por ruta (banco-a: mar, soplido · banco-e: antena gigante, noche, espacio ·
banco-f: Mercurio, el Sol · banco-i: cometa · banco-j: mar hondo) y añade solo las piezas nuevas:
01 hielo en Mercurio · 02 los delfines duermen con medio cerebro · 03 Caño Cristales.
Uso: python3 ilus_1210d.py DIR_SVG"""
import importlib.util, math, os, random, sys

sys.dont_write_bytecode = True   # no dejar __pycache__ en las carpetas de los otros bancos
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, _pj, mat, F, sombra_suelo, PIEL2, PIEL4  # noqa: E402


def _carga(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _banco(l):
    return os.path.join(RAIZ, "lotes", f"2026-12-09-banco-{l}", "generadores", f"ilus_1209{l}.py")


T03 = _carga("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T25 = T03.T25
A09 = _carga("ilus_1209a", _banco("a"))
E09 = _carga("ilus_1209e", _banco("e"))
F09 = _carga("ilus_1209f", _banco("f"))
I09 = _carga("ilus_1209i", _banco("i"))
J09 = _carga("ilus_1209j", _banco("j"))

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
RASANTE = dict(luz=(-1.0, -0.15), rim="#fff2d0")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
AGUA = dict(luz=(-0.3, -0.9), rim="#d8f4ff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _encima(src, dst, svg):
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


# =========================================================================== 01 · hielo en Mercurio
def hielo_polo():
    """Mercurio (pieza `mercurio` del banco-f, 500×500, R=220) con manchas de hielo brillante en los cráteres del polo norte."""
    s = ""
    r = random.Random(41)
    for _ in range(9):
        a = math.radians(r.uniform(-60, 60) - 90)
        d = r.uniform(150, 205)
        x, y = 250 + d * math.cos(a) * 0.9, 250 + d * math.sin(a)
        rr = r.uniform(9, 20)
        s += (f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(rr * 1.6)}" ry="{F(rr * 1.6)}" fill="#9ff4ff" opacity="0.28"/>'
              f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(rr)}" ry="{F(rr * 0.55)}" fill="#effcff"/>'
              f'<ellipse cx="{F(x - rr * 0.3)}" cy="{F(y - rr * 0.15)}" rx="{F(rr * 0.4)}" ry="{F(rr * 0.18)}" fill="#ffffff"/>')
    return _encima("mercurio", "mercurio_hielo", s)


def crater_corte(n, hielo=True, capa=True, luz_sol=True):
    """Cráter del polo de Mercurio cortado (1000×720): el Sol entra rasante desde la izquierda y nunca llega al fondo.
    hielo: capa de hielo en el fondo; capa: manto oscuro que lo tapa."""
    w, h = 1000, 720
    z = Lz(n, w, h, **RASANTE)
    suelo = ("M0 300 L120 296 Q200 280 250 250 Q290 236 320 300 Q400 520 500 540 Q600 545 690 470 Q760 360 790 250 "
             "Q810 228 850 260 Q900 292 1000 300 L1000 720 L0 720 Z")
    z(f'<path d="{suelo}" fill="{z.lin((0, 250), (0, 720), [(0, "#8a847c"), (0.3, "#5e5850"), (1, "#24201c")])}"/>')
    cl = z.clip(suelo)
    r = random.Random(7)
    z(f'<g clip-path="{cl}">')
    for k in range(9):   # estratos del regolito
        y = 330 + k * 44
        z(f'<path d="M0 {y} Q250 {y + r.uniform(-14, 14)} 500 {y + 40} T1000 {y}" stroke="#2e2a26" stroke-width="{F(r.uniform(2, 5))}" fill="none" opacity="0.5"/>')
    for _ in range(90):
        x, y = r.uniform(0, w), r.uniform(320, h)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(2, 7))}" fill="{r.choice(("#9a948a", "#3a3630", "#6e685e"))}" opacity="0.6"/>')
    z('</g>')
    # sombra eterna dentro del cráter
    z(f'<path d="M320 300 Q400 520 500 540 Q600 545 690 470 Q760 360 790 250 L790 250 L330 250 Z" fill="{z.lin((320, 0), (790, 0), [(0, "#05070f", 0.95), (0.8, "#0a1020", 0.85), (1, "#141a28", 0.5)])}"/>')
    if hielo:
        z('<ellipse cx="530" cy="470" rx="190" ry="70" fill="#7ae8ff" opacity="0.18"/>',
          f'<path d="M348 410 Q420 500 500 508 Q610 510 712 410 L712 440 Q610 542 500 544 Q400 540 348 440 Z" fill="{z.lin((0, 410), (0, 545), [(0, "#f4feff"), (0.45, "#a8e8fa"), (1, "#3a8ab8")])}"/>',
          '<path d="M360 424 Q440 500 520 504 Q620 504 700 424" stroke="#ffffff" stroke-width="7" fill="none" opacity="0.95"/>')
        for _ in range(18):
            x = r.uniform(380, 680)
            z(f'<path d="M{F(x)} {F(480 + r.uniform(0, 40))} l{F(r.uniform(-10, 10))} {F(r.uniform(8, 20))}" stroke="#ffffff" stroke-width="2.5" opacity="0.75"/>')
        if capa:
            z('<path d="M336 392 Q420 482 500 490 Q610 492 724 392 Q732 404 716 418 Q610 516 500 518 Q410 512 346 410 Z" fill="#161210"/>',
              '<path d="M340 398 Q420 484 500 492 Q610 494 720 398" stroke="#4a3e34" stroke-width="3" fill="none"/>')
    if luz_sol:   # rayos rasantes que rozan el borde y no llegan al fondo
        for k, (y0, y1) in enumerate(((150, 236), (200, 262), (110, 214))):
            z(f'<path d="M0 {y0} L860 {y1}" stroke="#fff0b8" stroke-width="{10 - k * 2}" opacity="{0.55 - k * 0.12:.2f}" stroke-linecap="round"/>')
        z(f'<path d="M790 250 Q810 228 850 260 Q900 292 1000 300" stroke="#fff2c8" stroke-width="7" fill="none" opacity="0.8"/>',
          f'<path d="M120 296 Q200 280 250 250 Q290 236 320 300" stroke="#fff2c8" stroke-width="6" fill="none" opacity="0.7"/>')
    z.guardar(textura=True)
    return _a(n)


def _suelo_mercurio(L, ys, sem, tono):
    w, h = L.w, L.h
    c1, c2, c3 = tono
    L.add(L.rect(L.lg((0, c1), (0.3, c2), (1, c3)), y=ys, h=h - ys))
    r = random.Random(sem)
    for _ in range(26):   # cráteres en perspectiva (más grandes cerca)
        y = r.uniform(ys + 30, h)
        k = (y - ys) / (h - ys)
        x = r.uniform(-50, w + 50)
        rx = 30 + 220 * k * r.uniform(0.5, 1.0)
        ry = rx * (0.12 + 0.18 * k)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="#000000" opacity="0.35"/>',
              f'<path d="M{x - rx:.0f} {y:.0f} A{rx:.0f} {ry:.0f} 0 0 0 {x + rx:.0f} {y:.0f}" stroke="#ffffff" stroke-width="{2 + 4 * k:.1f}" fill="none" opacity="0.25"/>')
    for _ in range(140):
        y = r.uniform(ys, h)
        L.add(f'<circle cx="{r.uniform(0, w):.0f}" cy="{y:.0f}" r="{1 + 4 * (y - ys) / (h - ys):.1f}" fill="#d8d0c4" opacity="{r.uniform(0.2, 0.5):.2f}"/>')


def bg_mercurio_dia(L, sem=1301):
    """Mercurio de día: cielo negro, el Sol enorme y blanco arriba, el suelo gris quemado y un brillo de calor; suelo a y≈1250."""
    w, h = L.w, L.h
    ys = 1250
    L.add(L.rect("#030308"))
    r = random.Random(sem)
    for _ in range(40):
        L.add(f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, ys):.0f}" r="{r.uniform(0.6, 1.6):.1f}" fill="#ffffff" opacity="{r.uniform(0.15, 0.4):.2f}"/>')
    L.add(L.luz(540, 520, 760, 760, "#ffd890", 0.75))
    L.add(L.luz(540, 520, 360, 360, "#fff4d8", 0.9))
    L.add('<circle cx="540" cy="520" r="190" fill="#fffdf2"/>')
    L.add(f'<path d="M-20 {ys} Q180 1180 400 1210 Q640 1150 860 1200 Q980 1180 1100 1210 L1100 {ys + 20} L-20 {ys + 20} Z" fill="#6a5a4c"/>')
    _suelo_mercurio(L, ys, sem, ("#b8a48c", "#8a7460", "#3a2e24"))
    L.add(L.rect(L.lg((0, "#ff7a2a", 0.0), (0.5, "#ff7a2a", 0.22), (1, "#ff3a0a", 0.35)), y=ys - 120, h=h - ys + 120))
    L.add(L.oscuridad(540, 1600, 900, 700, "#1a0a04", 0.5, 0.0, 0.3))
    return {}


def bg_mercurio_polo(L, sem=1302):
    """Polo de Mercurio: cielo negro, el Sol a ras del horizonte a la izquierda y sombras larguísimas; suelo a y≈1150."""
    w, h = L.w, L.h
    ys = 1150
    L.add(L.rect("#02030a"))
    r = random.Random(sem)
    for _ in range(160):
        L.add(f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, ys):.0f}" r="{r.uniform(0.6, 2.0):.1f}" fill="#ffffff" opacity="{r.uniform(0.25, 0.8):.2f}"/>')
    L.add(L.luz(60, ys - 10, 700, 260, "#ffd890", 0.85))
    L.add(f'<path d="M-60 {ys} A140 140 0 0 1 220 {ys} Z" fill="#fffdf2"/>')
    L.add(f'<path d="M-20 {ys} Q200 1120 420 1135 Q600 1100 800 1130 Q960 1110 1100 1125 L1100 {ys + 10} L-20 {ys + 10} Z" fill="#4a443c"/>')
    _suelo_mercurio(L, ys, sem, ("#8a8278", "#4a443c", "#101014"))
    for k in range(5):   # sombras alargadas de los bordes de cráter, hacia la derecha
        y = ys + 80 + k * 140
        L.add(f'<path d="M{100 + k * 60} {y} L1100 {y - 40} L1100 {y + 60 + k * 10} L{100 + k * 60} {y + 30} Z" fill="#000000" opacity="0.45"/>')
    L.add(L.oscuridad(700, 1500, 900, 700, "#000000", 0.6, 0.0, 0.3))
    return {}


def horno(n="horno"):
    """Horno de cocina encendido: puerta con cristal y resplandor naranja dentro (600×560)."""
    z = Lz(n, 600, 560, **SALA)
    sombra_suelo(z, 300, 540, 260, 18, op=0.35)
    z(f'<rect x="30" y="20" width="540" height="520" rx="26" fill="{z.lin((0, 20), (0, 540), [(0, "#e8eaee"), (1, "#9aa0a8")])}"/>',
      '<rect x="60" y="44" width="480" height="60" rx="10" fill="#2a2e34"/>')
    for k, x in enumerate((120, 200, 400, 480)):
        z(f'<circle cx="{x}" cy="74" r="20" fill="#d8dce2"/><path d="M{x} 74 L{x + 12} {62 + k * 3}" stroke="#2a2e34" stroke-width="5"/>')
    z(f'<rect x="70" y="140" width="460" height="360" rx="20" fill="#2a2e34"/>',
      f'<rect x="100" y="180" width="400" height="280" rx="14" fill="{z.rad((300, 330), 260, [(0, "#ffe08a"), (0.45, "#ff8a2a"), (1, "#7a1e06")])}"/>',
      '<path d="M120 300 L480 300 M120 380 L480 380" stroke="#3a1a0a" stroke-width="6" opacity="0.6"/>',
      '<path d="M110 196 L250 196 L130 290 Z" fill="#ffffff" opacity="0.18"/>',
      '<rect x="160" y="150" width="280" height="18" rx="9" fill="#c8ccd2"/>')
    z.guardar(textura=True)
    return _a(n)


def messenger(n="messenger"):
    """Sonda genérica tipo MESSENGER: parasol blanco curvo delante, cuerpo dorado, dos paneles solares y una antena (1000×640)."""
    z = Lz(n, 1000, 640, **SOL)
    for sx in (-1, 1):   # paneles: mitad espejo, mitad células
        x0 = 500 + sx * 150
        x1 = 500 + sx * 470
        xa, xb = min(x0, x1), max(x0, x1)
        z(f'<path d="M{x0} 320 L{500 + sx * 120} 320" stroke="#8a8a92" stroke-width="10"/>',
          f'<rect x="{xa}" y="270" width="{xb - xa}" height="100" fill="{z.lin((0, 270), (0, 370), [(0, "#3a5aa8"), (1, "#14244a")])}"/>')
        for k in range(1, 8):
            xx = xa + (xb - xa) * k / 8
            z(f'<path d="M{F(xx)} 270 L{F(xx)} 370" stroke="#8ab0ff" stroke-width="2" opacity="0.5"/>')
        z(f'<path d="M{xa} 320 L{xb} 320" stroke="#8ab0ff" stroke-width="2" opacity="0.5"/>',
          f'<rect x="{xa}" y="270" width="{(xb - xa) * 0.35}" height="100" fill="#dfe8f0" opacity="0.6"/>')
    z(f'<rect x="380" y="210" width="240" height="230" rx="8" fill="{z.lin((380, 0), (620, 0), [(0, "#f2d070"), (0.5, "#c8962e"), (1, "#8a5e16")])}"/>')
    r = random.Random(3)
    for _ in range(18):   # arrugas del aislante dorado
        x, y = r.uniform(390, 610), r.uniform(220, 430)
        z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(-20, 20))} {F(r.uniform(10, 30))}" stroke="#fff2b0" stroke-width="2" opacity="0.5"/>')
    z('<path d="M500 210 L500 140" stroke="#bfc4cc" stroke-width="8"/><ellipse cx="500" cy="130" rx="60" ry="18" fill="#e8ecf0"/>',
      f'<path d="M330 480 Q500 560 670 480 L690 430 Q500 520 310 430 Z" fill="{z.lin((0, 430), (0, 560), [(0, "#ffffff"), (1, "#b8c0c8")])}"/>',
      '<path d="M320 438 Q500 526 680 438" stroke="#ffffff" stroke-width="5" fill="none" opacity="0.9"/>')
    z.guardar(textura=True)
    return _a(n)


def hielo_bloque(n="hielo_bloque"):
    """Bloque de hielo con brillos y burbujas (520×440)."""
    z = Lz(n, 520, 440, **FRIO)
    sombra_suelo(z, 260, 420, 220, 16, op=0.3)
    z(f'<path d="M60 150 L260 90 L470 140 L470 360 L270 420 L60 370 Z" fill="{z.lin((60, 90), (470, 420), [(0, "#f4feff"), (0.5, "#a8e4f8"), (1, "#4a9ac8")])}"/>',
      '<path d="M60 150 L260 90 L470 140 L270 200 Z" fill="#ffffff" opacity="0.65"/>',
      '<path d="M270 200 L270 420" stroke="#ffffff" stroke-width="4" opacity="0.7"/>',
      '<path d="M100 200 L180 330 M320 260 L420 220 L400 330" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.6"/>')
    r = random.Random(2)
    for _ in range(16):
        z(f'<circle cx="{F(r.uniform(90, 440))}" cy="{F(r.uniform(200, 380))}" r="{F(r.uniform(3, 9))}" fill="#ffffff" opacity="0.55"/>')
    z.guardar(textura=False)
    return _a(n)


def losa_hielo(n="losa_hielo"):
    """Capa de hielo translúcida enorme (1100×1000) para enterrar una ciudad: grietas, burbujas y brillo arriba."""
    z = Lz(n, 1100, 1000, **FRIO)
    z(f'<rect x="0" y="0" width="1100" height="1000" fill="{z.lin((0, 0), (0, 1000), [(0, "#e8fbff", 0.85), (0.15, "#a8e0f4", 0.62), (1, "#3a86b8", 0.72)])}"/>',
      '<rect x="0" y="0" width="1100" height="26" fill="#ffffff" opacity="0.9"/>')
    r = random.Random(5)
    for _ in range(14):
        x, y = r.uniform(0, 1100), r.uniform(60, 950)
        z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(-90, 90))} {F(r.uniform(40, 120))} l{F(r.uniform(-60, 60))} {F(r.uniform(30, 90))}" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.45"/>')
    for _ in range(60):
        z(f'<circle cx="{F(r.uniform(0, 1100))}" cy="{F(r.uniform(40, 980))}" r="{F(r.uniform(2, 7))}" fill="#ffffff" opacity="0.5"/>')
    z(f'<path d="M0 40 L1100 40 L1100 260 L0 120 Z" fill="#ffffff" opacity="0.12"/>')
    z.guardar(textura=False)
    return _a(n)


def asteroide(n="asteroide"):
    """Asteroide rocoso con cráteres y una costra de hielo brillante (560×420)."""
    z = Lz(n, 560, 420, **SOL)
    d = "M60 220 Q70 120 170 80 Q280 40 380 70 Q500 100 510 200 Q520 300 420 350 Q300 400 180 370 Q70 330 60 220 Z"
    z(f'<path d="{d}" fill="{z.rad((220, 150), 380, [(0, "#a89a88"), (0.5, "#6a5e52"), (1, "#231e1a")])}"/>')
    cl = z.clip(d)
    r = random.Random(11)
    z(f'<g clip-path="{cl}">')
    for _ in range(16):
        x, y, rr = r.uniform(90, 480), r.uniform(90, 350), r.uniform(10, 34)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="#2a241e" opacity="0.4"/><path d="M{F(x - rr)} {F(y)} A{F(rr)} {F(rr)} 0 0 1 {F(x + rr)} {F(y)}" stroke="#c8baa6" stroke-width="3" fill="none" opacity="0.5"/>')
    z('<path d="M150 110 Q220 80 300 90 Q260 120 200 130 Z" fill="#dff8ff" opacity="0.8"/></g>',
      '<path d="M110 160 Q160 90 260 74" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.35" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


# =========================================================================== 02 · los delfines duermen con medio cerebro
def delfin(n, cola, ojo=True, gris=("#7d8a98", "#aab6c2", "#3e4a58")):
    """Delfín mular de perfil nadando a la izquierda (1400×560): lomo gris, vientre claro, aleta dorsal, pectoral y cola.
    `cola` = ángulo de la aleta caudal (fotogramas); `ojo` abierto o cerrado (el ojo que se ve es el derecho)."""
    c1, c2, c3 = gris
    z = Lz(n, 1400, 560, **AGUA)
    cuerpo = ("M30 330 Q40 318 120 312 Q150 296 180 268 Q230 182 380 166 Q600 146 820 186 Q1020 226 1150 284 Q1210 300 1232 312 "
              "Q1210 326 1150 338 Q980 392 780 412 Q560 434 360 414 Q240 398 182 362 Q110 352 30 342 Z")
    z(f'<g transform="rotate({cola} 1222 312)"><path d="M1200 312 Q1260 262 1320 196 Q1360 176 1392 192 Q1350 246 1322 312 '
      f'Q1350 378 1392 432 Q1360 448 1320 428 Q1260 362 1200 312 Z" fill="{z.lin((1200, 0), (1392, 0), [(0, c1), (1, c3)])}"/></g>')
    z(f'<path d="M640 172 Q700 70 800 20 Q812 70 800 120 Q792 170 840 196 Z" fill="{z.lin((640, 20), (840, 196), [(0, c3), (1, c1)])}"/>')
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 150), (0, 430), [(0, c3), (0.35, c1), (0.6, c2), (0.74, "#e4e8ec"), (1, "#f4f6f8")])}"/>')
    cl = z.clip(cuerpo)
    z(f'<g clip-path="{cl}">',
      f'<path d="M160 330 Q420 310 720 330 Q960 332 1210 312" stroke="{c2}" stroke-width="18" fill="none" opacity="0.35"/>',
      f'<path d="{cuerpo}" fill="{z.lin((0, 150), (0, 300), [(0, "#ffffff", 0.3), (0.35, "#ffffff", 0)])}"/>',
      f'<path d="{cuerpo}" fill="{z.lin((0, 0), (1232, 0), [(0, "#000000", 0), (0.8, "#000000", 0), (1, "#000000", 0.25)])}"/>',
      '</g>')
    z('<path d="M30 334 Q100 336 172 346" stroke="#2a323c" stroke-width="5" fill="none" opacity="0.85"/>',   # boca con sonrisa
      '<path d="M172 346 Q186 350 192 340" stroke="#2a323c" stroke-width="4" fill="none"/>',
      '<path d="M122 312 Q150 300 180 270" stroke="#4a5664" stroke-width="5" fill="none" opacity="0.6"/>',   # el melón sobre el pico
      f'<path d="M430 400 Q490 446 530 520 Q540 544 512 538 Q462 498 408 420 Z" fill="{z.lin((408, 400), (540, 540), [(0, c1), (1, c3)])}"/>',
      '<path d="M436 406 Q488 450 522 520" stroke="#dfe6ec" stroke-width="4" fill="none" opacity="0.6"/>',
      '<path d="M404 168 Q418 158 432 168" stroke="#2a323c" stroke-width="7" fill="none" stroke-linecap="round"/>')   # espiráculo
    if ojo:
        z('<ellipse cx="262" cy="312" rx="15" ry="13" fill="#14181e"/><circle cx="257" cy="307" r="5" fill="#ffffff"/>',
          '<path d="M244 300 Q262 290 280 300" stroke="#3a4450" stroke-width="3.5" fill="none"/>')
    else:
        z('<path d="M246 313 Q262 323 280 313" stroke="#14181e" stroke-width="6" fill="none" stroke-linecap="round"/>',
          '<path d="M246 310 Q262 302 280 310" stroke="#5a6674" stroke-width="3" fill="none" opacity="0.7"/>')
    z(f'<path d="M180 268 Q300 176 560 160 Q800 160 1100 262" stroke="#ffffff" stroke-width="5" fill="none" opacity="0.35"/>')
    z.guardar(textura=True)
    return _a(n)


def cerebro_delfin(n, duerme=None):
    """Cerebro de delfín visto desde arriba (820×700): dos hemisferios anchos y redondos con circunvoluciones.
    duerme = 'izq' o 'der': ese hemisferio en azul oscuro y apagado; el otro, cálido y encendido."""
    z = Lz(n, 820, 700, **SALA)
    desp = ("#f6b8b0", "#e07a78", "#8a2e36")
    dorm = ("#6a7ac8", "#33408a", "#141a44")
    for lado in ("izq", "der"):
        s = -1 if lado == "izq" else 1
        c = dorm if duerme == lado else desp
        cx = 410 + s * 175
        d = (f"M410 70 Q{410 + s * 120} 40 {410 + s * 280} 110 Q{410 + s * 400} 220 {410 + s * 380} 400 "
             f"Q{410 + s * 340} 600 {410 + s * 150} 640 Q{410 + s * 40} 650 {410 + s * 14} 600 L{410 + s * 14} 90 Z")
        z(f'<path d="{d}" fill="{z.rad((cx - s * 40, 260), 380, [(0, c[0]), (0.55, c[1]), (1, c[2])])}"/>')
        cl = z.clip(d)
        r = random.Random(5 if lado == "izq" else 6)
        z(f'<g clip-path="{cl}">')
        for k in range(15):   # circunvoluciones
            x0 = 410 + s * r.uniform(30, 340)
            y0 = r.uniform(90, 600)
            pts = f"M{F(x0)} {F(y0)}"
            for _ in range(4):
                x0 += s * r.uniform(-40, 50)
                y0 += r.uniform(-50, 50)
                pts += f" q{F(r.uniform(-30, 30))} {F(r.uniform(-30, 30))} {F(s * r.uniform(20, 50))} {F(r.uniform(-20, 20))}"
            z(f'<path d="{pts}" stroke="{c[2]}" stroke-width="7" fill="none" opacity="0.55" stroke-linecap="round"/>',
              f'<path d="{pts}" stroke="{c[0]}" stroke-width="3" fill="none" opacity="0.5" stroke-linecap="round" transform="translate(-3 -4)"/>')
        z('</g>')
    z('<path d="M410 80 L410 620" stroke="#3a1420" stroke-width="10" opacity="0.8"/>',
      '<path d="M250 120 Q330 80 400 90" stroke="#ffffff" stroke-width="8" fill="none" opacity="0.35" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def tiburon(n="tiburon"):
    """Tiburón de perfil nadando a la izquierda (1300×520), gris azulado con vientre blanco y boca cerrada."""
    z = Lz(n, 1300, 520, **AGUA)
    cuerpo = ("M30 280 Q80 230 220 210 Q420 186 700 196 Q920 210 1080 250 Q1140 266 1160 280 Q1140 296 1080 310 "
              "Q900 350 700 360 Q440 366 240 340 Q100 320 30 280 Z")
    z('<path d="M1140 280 Q1200 200 1270 110 Q1285 120 1260 200 Q1240 260 1250 300 Q1260 360 1290 430 Q1270 440 1200 370 Q1160 320 1140 280 Z" fill="#4a5a6c"/>',
      '<path d="M520 200 Q560 90 660 40 Q650 120 690 200 Z" fill="#4a5a6c"/>')
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 190), (0, 360), [(0, "#3a4a5c"), (0.45, "#6a7a8c"), (0.62, "#dfe4ea"), (1, "#f4f6f8")])}"/>',
      '<path d="M380 330 Q440 380 470 460 Q430 450 360 350 Z" fill="#4a5a6c"/>',
      '<path d="M50 292 Q120 312 220 300" stroke="#2a323c" stroke-width="5" fill="none"/>',
      '<circle cx="170" cy="258" r="9" fill="#0a0c10"/><circle cx="167" cy="255" r="3" fill="#ffffff"/>')
    for k in range(5):
        x = 300 + k * 22
        z(f'<path d="M{x} 236 Q{x - 10} 270 {x} 300" stroke="#2a3644" stroke-width="4" fill="none" opacity="0.6"/>')
    z(f'<path d="M80 250 Q300 196 700 198 Q920 210 1080 252" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.3"/>')
    z.guardar(textura=True)
    return _a(n)


def electrodos(n="electrodos"):
    """Ventosa con electrodo y cable rizado (360×300), para pegar en la cabeza del delfín."""
    z = Lz(n, 360, 300, **SALA)
    z('<path d="M180 120 Q220 60 260 90 Q300 120 330 40" stroke="#2a2a2a" stroke-width="7" fill="none"/>',
      '<path d="M110 150 L250 150 L270 210 L90 210 Z" fill="#2a2e34"/>',
      '<ellipse cx="180" cy="210" rx="96" ry="22" fill="#3a3e46"/><circle cx="180" cy="150" r="30" fill="#d8b040"/>',
      '<circle cx="172" cy="142" r="8" fill="#fff2a8"/>')
    z.guardar(textura=False)
    return _a(n)


# =========================================================================== 03 · Caño Cristales
ROJOS = ("#ff5a5a", "#d81e3a", "#7a0a1e")
VERDES = ("#8ae06a", "#3a9a3a", "#14501e")


def _fronda(x, y, ang, largo, cols, r, nivel=0):
    """Rama de Macarenia: tallo que se ramifica en hojitas finas (dibujo recursivo)."""
    a = math.radians(ang)
    x2, y2 = x + largo * math.sin(a), y - largo * math.cos(a)
    c = cols[min(nivel, 2)]
    s = f'<path d="M{F(x)} {F(y)} Q{F((x + x2) / 2 + r.uniform(-8, 8))} {F((y + y2) / 2)} {F(x2)} {F(y2)}" stroke="{c}" stroke-width="{F(max(2, 9 - nivel * 3))}" fill="none" stroke-linecap="round"/>'
    if nivel < 2:
        for k in range(3 + nivel):
            t = 0.35 + 0.6 * k / (2 + nivel)
            xx, yy = x + (x2 - x) * t, y + (y2 - y) * t
            s += _fronda(xx, yy, ang + r.choice((-1, 1)) * r.uniform(25, 50), largo * 0.45, cols, r, nivel + 1)
    else:
        s += f'<ellipse cx="{F(x2)}" cy="{F(y2)}" rx="5" ry="9" fill="{cols[0]}" transform="rotate({F(ang)} {F(x2)} {F(y2)})"/>'
    return s


def macarenia(n, cols=ROJOS, fase=0, w=800, h=560, sem=3, roca=True):
    """Mata de Macarenia clavigera pegada a una roca oscura, con las frondas peinadas por la corriente hacia la derecha.
    `fase` cambia lo inclinadas que están (fotogramas que se alternan)."""
    z = Lz(n, w, h, **SOL)
    if roca:
        z(f'<path d="M20 {h - 20} Q60 {h - 150} 220 {h - 170} Q420 {h - 200} 600 {h - 160} Q760 {h - 130} {w - 20} {h - 20} Z" '
          f'fill="{z.lin((0, h - 200), (0, h), [(0, "#3a3430"), (1, "#0e0c0a")])}"/>',
          f'<path d="M60 {h - 140} Q220 {h - 172} 420 {h - 190}" stroke="#7a6a5c" stroke-width="5" fill="none" opacity="0.6"/>')
    r = random.Random(sem)
    for k in range(13):
        x = 90 + (w - 180) * k / 12 + r.uniform(-20, 20)
        y = h - 150 - 40 * math.sin(math.pi * k / 12) + r.uniform(-10, 10)
        ang = 38 + fase + r.uniform(-14, 14)
        z(_fronda(x, y, ang, r.uniform(190, 280), cols, random.Random(sem * 100 + k)))
    z(f'<ellipse cx="{w * 0.4}" cy="{h * 0.35}" rx="{w * 0.35}" ry="{h * 0.25}" fill="#ffffff" opacity="0.06"/>')
    z.guardar(textura=True)
    return _a(n)


def bote_pintura(n="bote_pintura"):
    """Bote de pintura roja abierto con un chorreón (480×520)."""
    z = Lz(n, 480, 520, **SALA)
    sombra_suelo(z, 240, 500, 190, 16, op=0.35)
    z(f'<path d="M80 150 L400 150 L380 480 Q240 505 100 480 Z" fill="{z.lin((80, 0), (400, 0), [(0, "#9aa0a8"), (0.4, "#e8ecf0"), (1, "#6a7078")])}"/>',
      '<ellipse cx="240" cy="150" rx="160" ry="36" fill="#c8ccd2"/><ellipse cx="240" cy="152" rx="142" ry="28" fill="#c81e2a"/>',
      '<ellipse cx="220" cy="146" rx="60" ry="10" fill="#ff6a6a" opacity="0.6"/>',
      '<path d="M120 160 Q118 230 112 270 Q108 290 124 290 Q138 290 134 260 Q132 220 150 170 Z" fill="#c81e2a"/>',
      '<path d="M100 100 Q240 20 380 100" stroke="#7a7e86" stroke-width="8" fill="none"/>')
    z.guardar(textura=True)
    return _a(n)


def alga(n="alga"):
    """Mata de algas verdes en hilos, flotando (520×560)."""
    z = Lz(n, 520, 560, **AGUA)
    r = random.Random(8)
    for k in range(22):
        x = 120 + r.uniform(0, 280)
        d = f"M{F(x)} 540"
        y = 540
        while y > 80:
            y -= 60
            d += f" Q{F(x + r.uniform(-40, 40))} {F(y + 30)} {F(x + r.uniform(-20, 20))} {F(y)}"
        z(f'<path d="{d}" stroke="{r.choice(("#5aa83a", "#3a8a2a", "#8ad05a"))}" stroke-width="{F(r.uniform(4, 9))}" fill="none" opacity="0.85" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def protector(n="protector"):
    """Tubo de protector solar genérico (sin marca): blanco y naranja, con un sol dibujado (300×620)."""
    z = Lz(n, 300, 620, **SALA)
    sombra_suelo(z, 150, 600, 110, 12, op=0.3)
    z(f'<path d="M60 40 L240 40 L220 520 L80 520 Z" fill="{z.lin((60, 0), (240, 0), [(0, "#d8d8d8"), (0.4, "#ffffff"), (1, "#b8b8b8")])}"/>',
      '<path d="M60 40 L240 40 L236 120 L64 120 Z" fill="#f08a1a"/>',
      '<rect x="95" y="520" width="110" height="70" rx="10" fill="#f08a1a"/>',
      '<circle cx="150" cy="300" r="46" fill="#ffc83a"/>')
    for k in range(10):
        a = math.radians(k * 36)
        z(f'<path d="M{F(150 + 58 * math.cos(a))} {F(300 + 58 * math.sin(a))} L{F(150 + 78 * math.cos(a))} {F(300 + 78 * math.sin(a))}" stroke="#ffc83a" stroke-width="8" stroke-linecap="round"/>')
    z('<path d="M90 60 L100 500" stroke="#ffffff" stroke-width="10" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def nube_lluvia(n="nube_lluvia"):
    """Nube gris de tormenta (760×400)."""
    z = Lz(n, 760, 400, **SALA)
    r = random.Random(4)
    for _ in range(26):
        x, y, rr = r.uniform(120, 640), r.uniform(120, 260), r.uniform(60, 120)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="{z.rad((x - 20, y - 30), rr, [(0, "#9aa4b0"), (1, "#4a5260")])}" opacity="0.9"/>')
    z('<path d="M80 300 Q380 340 700 300 L700 340 Q380 370 80 340 Z" fill="#3a4250" opacity="0.8"/>')
    z.guardar(textura=False)
    return _a(n)


def _sierra(L, y, sem, col, alto=220):
    """Mesetas de la sierra al fondo (techos planos y paredes verticales)."""
    w = L.w
    r = random.Random(sem)
    d = f"M-20 {y}"
    x = -20
    while x < w + 40:
        top = y - r.uniform(alto * 0.5, alto)
        x1 = x + r.uniform(30, 60)
        x2 = x1 + r.uniform(120, 260)
        d += f" L{x1:.0f} {top:.0f} L{x2:.0f} {top + r.uniform(-10, 10):.0f} L{x2 + r.uniform(30, 60):.0f} {y}"
        x = x2 + 60
    d += f" L{w + 40} {y + 40} L-20 {y + 40} Z"
    L.add(f'<path d="{d}" fill="{col}"/>')


def bg_cano(L, modo="rojo", sem=1311):
    """Caño Cristales en perspectiva: sierra de mesetas, el río que viene hacia nosotros sobre roca oscura con franjas rojas,
    amarillas y verdes y el agua azul clara. modo: rojo (temporada), lluvia (agua alta y turbia), seco (casi sin río)."""
    w, h = L.w, L.h
    ys = 980
    cielo = {"rojo": ((0, "#3a8ad8"), (0.7, "#a8d8f4"), (1, "#e8f6ff")), "lluvia": ((0, "#4a5260"), (1, "#9aa4ae")),
             "seco": ((0, "#6aa8d8"), (1, "#f0e0c0"))}[modo]
    L.add(L.rect(L.lg(*cielo), h=ys + 20))
    if modo == "rojo":
        L.add(L.luz(820, 260, 380, 380, "#fff4d0", 0.8))
        L.add('<circle cx="820" cy="260" r="60" fill="#fffbe8"/>')
    _sierra(L, ys - 90, sem, "#8aa8a0" if modo != "lluvia" else "#6a7478", 200)
    L.add(L.bruma(ys - 140, 120, "#e8f4ff" if modo != "lluvia" else "#8a929c", 0.45))
    _sierra(L, ys, sem + 1, "#3a6a3a" if modo != "seco" else "#7a7a4a", 140)
    # roca del cauce
    L.add(L.rect(L.lg((0, "#4a403a"), (1, "#141010")), y=ys, h=h - ys))
    r = random.Random(sem)
    for _ in range(40):
        y = r.uniform(ys + 10, h)
        k = (y - ys) / (h - ys)
        L.add(f'<ellipse cx="{r.uniform(0, w):.0f}" cy="{y:.0f}" rx="{40 + 200 * k:.0f}" ry="{8 + 40 * k:.0f}" fill="{r.choice(("#2a2420", "#5a4e44", "#1a1614"))}" opacity="0.6"/>')
    # el río: un canal que se ensancha hacia abajo
    rio = f"M470 {ys} Q520 1150 380 1350 Q240 1560 120 {h + 20} L960 {h + 20} Q860 1560 760 1350 Q640 1150 600 {ys} Z"
    if modo == "seco":
        rio = f"M520 {ys} Q540 1150 480 1350 Q420 1560 380 {h + 20} L640 {h + 20} Q600 1560 600 1350 Q580 1150 560 {ys} Z"
    if modo == "rojo":   # franjas de colores en las orillas
        for k, (c, off) in enumerate((("#e8c040", 120), ("#3aa83a", 70), ("#d81e3a", 30))):
            L.add(f'<path d="M{470 - off * 0.3:.0f} {ys} Q{520 - off:.0f} 1150 {380 - off * 1.5:.0f} 1350 Q{240 - off * 2:.0f} 1560 {120 - off * 2.5:.0f} {h + 20} '
                  f'L{960 + off * 2.5:.0f} {h + 20} Q{860 + off * 2:.0f} 1560 {760 + off * 1.5:.0f} 1350 Q{640 + off:.0f} 1150 {600 + off * 0.3:.0f} {ys} Z" fill="{c}" opacity="0.85"/>')
    agua = {"rojo": ((0, "#c8f4ff", 0.28), (1, "#7ad8f0", 0.18)), "lluvia": ((0, "#8a6a4a"), (1, "#5a4028")),
            "seco": ((0, "#6a8a8a", 0.8), (1, "#3a5050", 0.8))}[modo]
    if modo == "rojo":   # bajo el agua clara, el fondo rojo
        L.add(f'<path d="{rio}" fill="#c8142e"/>')
        for _ in range(50):
            y = r.uniform(ys + 20, h)
            k = (y - ys) / (h - ys)
            L.add(f'<ellipse cx="{540 + r.uniform(-1, 1) * (80 + 380 * k):.0f}" cy="{y:.0f}" rx="{10 + 60 * k:.0f}" ry="{4 + 16 * k:.0f}" fill="{r.choice(("#ff4a5a", "#8a0a1e", "#e8c040", "#3aa83a"))}" opacity="0.7"/>')
    L.add(f'<path d="{rio}" fill="{L.lg(*agua)}"/>')
    for _ in range(45):   # reflejos de la corriente
        y = r.uniform(ys + 20, h)
        k = (y - ys) / (h - ys)
        x = 540 + r.uniform(-1, 1) * (40 + 300 * k)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{20 + 50 * k:.0f} -{2 + 6 * k:.0f} {40 + 100 * k:.0f} 0" stroke="#ffffff" stroke-width="{2 + 4 * k:.1f}" fill="none" opacity="{r.uniform(0.3, 0.7):.2f}"/>')
    if modo == "lluvia":
        L.add(L.rect("#2a3038", op=0.25))
    L.add(L.oscuridad(540, 1700, 900, 500, "#000000", 0.45, 0.0, 0.3))
    return {}


def bg_cano_arriba(L, sem=1312):
    """Caño Cristales visto desde arriba: el río serpentea sobre roca negra; fondo rojo bajo el agua clara, orillas amarillas
    y verdes, y pozas redondas en la roca."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#2a2420"), (1, "#0e0c0a"))))
    r = random.Random(sem)
    for _ in range(60):
        L.add(f'<ellipse cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, h):.0f}" rx="{r.uniform(30, 120):.0f}" ry="{r.uniform(20, 70):.0f}" fill="{r.choice(("#3a322c", "#1a1614", "#4a4038"))}" opacity="0.6"/>')
    eje = [(540 + 260 * math.sin(y / 330.0), y) for y in range(-60, h + 80, 40)]

    def banda(ancho):
        izq = [(x - ancho, y) for x, y in eje]
        der = [(x + ancho, y) for x, y in reversed(eje)]
        return "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in izq + der) + " Z"
    L.add(f'<path d="{banda(330)}" fill="#e8c040" opacity="0.9"/>', f'<path d="{banda(280)}" fill="#3aa83a"/>', f'<path d="{banda(240)}" fill="#c8142e"/>')
    for _ in range(110):   # matas rojas
        x, y = r.choice(eje)
        x += r.uniform(-230, 230)
        rr = r.uniform(14, 40)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y + r.uniform(-20, 20):.0f}" rx="{rr:.0f}" ry="{rr * 0.55:.0f}" fill="{r.choice(("#ff4a5a", "#8a0a1e", "#e0203a", "#ff7a6a"))}" opacity="0.85"/>')
    L.add(f'<path d="{banda(170)}" fill="#bff0ff" opacity="0.18"/>')
    for x, y in eje[::2]:
        L.add(f'<path d="M{x - 80:.0f} {y:.0f} q40 -8 80 0 t80 0" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.55"/>')
    for _ in range(10):   # pozas redondas (marmitas)
        x, y = r.choice(eje)
        x += r.choice((-1, 1)) * r.uniform(360, 460)
        rr = r.uniform(30, 60)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.0f}" fill="#0a0806"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{rr * 0.75:.0f}" fill="#3a8ab0" opacity="0.7"/>')
    L.add(L.oscuridad(540, 960, 900, 1300, "#000000", 0.35, 0.0, 0.3))
    return {}


TURISTA = _pj(nombre="turista", peinado="coleta", pelo="#2a1a10", top=mat("#e8a030", "#ffd080", "#a86a10"), prenda="camiseta", manga="corta",
              pant=mat("#4a5a3a"), edad=30, piel=PIEL4, calzado="bota", bota=mat("#6a4a2a"))
CIENTIFICO = _pj(nombre="cient_delfin", peinado="corto", pelo="#1a120c", top=mat("#e8eef2", "#ffffff", "#b8c4cc"), prenda="camiseta", manga="corta",
                 pant=mat("#2a3a5a"), edad=40, piel=PIEL2)


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # piezas de los bancos del 2026-12-09
    F09.planeta("mercurio", "#c8c0b8", "#8a827a", "#3a3632", 31)
    F09.sol_disco()
    E09.antena_dsn()
    I09.cometa()
    A09.soplo()
    ilus.OUT = dirsvg
    # 01
    hielo_polo()
    crater_corte("crater_corte", True, True)
    crater_corte("crater_sombra", False, False)
    crater_corte("crater_hielo", True, False)
    horno(); messenger(); hielo_bloque(); losa_hielo(); asteroide()
    # 02
    delfin("delfin_a", 10); delfin("delfin_b", -10)
    delfin("delfin_cierra_a", 10, False); delfin("delfin_cierra_b", -10, False)
    cerebro_delfin("cerebro_delfin"); cerebro_delfin("cerebro_delfin_izq", "izq"); cerebro_delfin("cerebro_delfin_der", "der")
    tiburon(); electrodos()
    T25.p_de_pie("cient_delfin", CIENTIFICO, 0, "concentrada", 0, luz=SALA)
    # 03
    for i, f in enumerate((0, 14)):
        macarenia(f"macarenia_{'ab'[i]}", ROJOS, f)
        macarenia(f"macarenia_verde_{'ab'[i]}", VERDES, f, sem=5)
    macarenia("macarenia_sola", ROJOS, 6, 600, 520, sem=9, roca=False)
    bote_pintura(); alga(); protector(); nube_lluvia()
    T25.p_de_pie("turista", TURISTA, 3, "sorpresa", 0, luz=SOL)
    fondos = ((E09.bg_antena_noche, {}, "bg_antena_noche"), (E09.bg_espacio_hondo, {}, "bg_espacio_hondo"),
              (A09.bg_oceano, {}, "bg_oceano"), (A09.bg_mar_superficie, {}, "bg_mar_superficie"), (J09.bg_abismo, {}, "bg_abismo"),
              (bg_mercurio_dia, {}, "bg_mercurio_dia"), (bg_mercurio_polo, {}, "bg_mercurio_polo"),
              (bg_cano, {"modo": "rojo"}, "bg_cano"), (bg_cano, {"modo": "lluvia"}, "bg_cano_lluvia"), (bg_cano, {"modo": "seco"}, "bg_cano_seco"),
              (bg_cano_arriba, {}, "bg_cano_arriba"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 10100 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
