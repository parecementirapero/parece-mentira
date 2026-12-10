"""Ilustraciones del lote 2026-12-10-banco-m (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
algunas piezas de lotes anteriores cargadas por ruta (`estomago`, `cuerpo_tubo`, `bg_cuerpo` del 2026-12-09-banco-m;
`piramide_hoy`, `bloque_arena`, `bg_giza` y `bg_nilo` del 2026-12-09-banco-a; `bg_laboratorio` del 2026-12-09-banco-l; `pico_hierro` del
2026-12-10-banco-a) y añade solo las piezas nuevas:
01 la capa que protege el estómago · 02 por qué ruge la barriga · 03 las pirámides de Sudán.
Uso: python3 ilus_1210m.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
import ilus_personajes as IP  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL3, PIEL4, mix, figura, pie_suelo  # noqa: E402


def _carga(nombre, lote):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(RAIZ, "lotes", lote, "generadores", nombre + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


T03 = _carga("ilus_1203t", "2026-12-03-tarde")
T25 = T03.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
CUERPO = dict(luz=(-0.5, -0.8), rim="#ffd0d8")
LAB = dict(luz=(-0.6, -0.8), rim="#9fd8ff")
DESIERTO = dict(luz=(-0.7, -0.6), rim="#ffe0a8")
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


def _burbujas(r, n, x0, x1, y0, y1, rmin, rmax, color="#f4ffb0", op=(0.4, 0.85)):
    out = []
    for _ in range(n):
        x, y, rr = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(rmin, rmax)
        out.append(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="none" stroke="{color}" stroke-width="{F(max(1.5, rr * 0.18))}" opacity="{r.uniform(*op):.2f}"/>'
                   f'<circle cx="{F(x - rr * 0.35)}" cy="{F(y - rr * 0.35)}" r="{F(rr * 0.22)}" fill="#ffffff" opacity="0.7"/>')
    return "".join(out)


# =========================================================================== 01 · la capa que protege el estómago
# hueco del `estomago` del 2026-12-09-banco-m (lienzo 800×760)
DENTRO = "M290 150 Q300 220 280 270 Q190 360 200 500 Q250 640 390 650 Q590 660 660 520 Q720 380 610 270 Q500 190 330 210 Q320 170 315 150 Z"
ACIDO = "#c8f03a"


def _clip(id_, d):
    return f'<defs><clipPath id="{id_}"><path d="{d}"/></clipPath></defs>'


def estomago_variantes():
    """Sobre el `estomago` (800×760): `estomago_acido` (charco de ácido amarillo verdoso con burbujas dentro),
    `estomago_moco` (además, una capa gruesa de moco brillante tapizando la pared por dentro) y
    `estomago_ulcera` (con una llaga roja en la pared, a la izquierda, hacia (232, 430))."""
    r = random.Random(71)
    charco = (_clip("emc1", DENTRO) +
              '<g clip-path="url(#emc1)">'
              '<path d="M150 430 Q300 400 420 432 Q560 462 720 420 L720 700 L150 700 Z" fill="#b8e030" opacity="0.78"/>'
              '<path d="M150 430 Q300 400 420 432 Q560 462 720 420" stroke="#f4ffb0" stroke-width="8" fill="none" opacity="0.8"/>'
              '<path d="M150 470 Q300 448 420 470 Q560 492 720 460 L720 700 L150 700 Z" fill="#7aa81a" opacity="0.35"/>'
              + _burbujas(r, 22, 230, 640, 450, 630, 7, 22) + '</g>'
              '<ellipse cx="420" cy="560" rx="200" ry="80" fill="#e8ff60" opacity="0.18"/>')
    _encima("estomago", "estomago_acido", charco)
    moco = (_clip("emc2", DENTRO) +
            '<g clip-path="url(#emc2)">'
            f'<path d="{DENTRO}" fill="none" stroke="#e8f8c8" stroke-width="70" opacity="0.55"/>'
            f'<path d="{DENTRO}" fill="none" stroke="#ffffff" stroke-width="18" opacity="0.5"/>'
            + "".join(f'<circle cx="{F(x)}" cy="{F(y)}" r="7" fill="#2ff3ff" opacity="0.85"/>'
                      for x, y in ((236, 330), (214, 430), (226, 540), (300, 612), (410, 624), (530, 618), (620, 540), (650, 430), (610, 320), (500, 232), (380, 226)))
            + '</g>')
    _encima("estomago_acido", "estomago_moco", moco)
    ulcera = ('<ellipse cx="232" cy="430" rx="46" ry="62" fill="#5a0a12"/>'
              '<ellipse cx="236" cy="432" rx="34" ry="48" fill="#c81e2a"/>'
              '<ellipse cx="240" cy="436" rx="18" ry="28" fill="#ff5a4a"/>'
              '<path d="M200 380 Q190 430 204 480" stroke="#ffb0a0" stroke-width="5" fill="none" opacity="0.7"/>')
    _encima("estomago_acido", "estomago_ulcera", ulcera)


def pared_corte(n="pared_corte"):
    """La pared del estómago vista al microscopio, en corte (1080×1300): arriba el hueco con gotas de ácido; luego la capa de moco
    (gel claro con puntos cian de bicarbonato); debajo una fila de 9 células altas (cada una de 120 de ancho, de x=0 a 1080,
    entre y=760 y y=1010) y el tejido profundo rojo con vasos. La célula k está centrada en x = 60 + 120·k."""
    w, h = 1080, 1300
    z = Lz(n, w, h, **CUERPO)
    r = random.Random(73)
    z(f'<rect x="0" y="0" width="{w}" height="560" fill="{z.lin((0, 0), (0, 560), [(0, "#1a0610"), (1, "#3a0e1c")])}"/>')
    for _ in range(16):   # gotas de ácido en el hueco
        x, y, s = r.uniform(40, 1040), r.uniform(60, 500), r.uniform(14, 30)
        z(f'<path d="M{F(x)} {F(y - s * 1.5)} Q{F(x + s)} {F(y)} {F(x)} {F(y + s)} Q{F(x - s)} {F(y)} {F(x)} {F(y - s * 1.5)} Z" fill="{ACIDO}" opacity="{r.uniform(0.7, 0.95):.2f}"/>'
          f'<circle cx="{F(x - s * 0.3)}" cy="{F(y - s * 0.2)}" r="{F(s * 0.25)}" fill="#ffffff" opacity="0.7"/>')
    # moco
    z(f'<path d="M0 560 Q270 520 540 560 Q810 600 1080 556 L1080 770 L0 770 Z" fill="{z.lin((0, 540), (0, 770), [(0, "#eaf8d0", 0.75), (1, "#c8e8a8", 0.9)])}"/>',
      '<path d="M0 560 Q270 520 540 560 Q810 600 1080 556" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.7"/>')
    for _ in range(40):
        x, y = r.uniform(20, 1060), r.uniform(600, 750)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(6, 11))}" fill="#2ff3ff" opacity="0.85"/>'
          f'<circle cx="{F(x - 2)}" cy="{F(y - 2)}" r="3" fill="#ffffff" opacity="0.8"/>')
    for k in range(6):
        y = 610 + k * 26
        z(f'<path d="M0 {y} Q300 {y + r.uniform(-12, 12):.0f} 540 {y} T1080 {y}" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.25"/>')
    # tejido profundo
    z(f'<rect x="0" y="1000" width="{w}" height="300" fill="{z.lin((0, 1000), (0, 1300), [(0, "#a8304a"), (1, "#4a0a1a")])}"/>')
    for _ in range(7):
        x0 = r.uniform(0, w)
        z(f'<path d="M{F(x0)} 1300 Q{F(x0 + r.uniform(-120, 120))} 1150 {F(x0 + r.uniform(-200, 200))} 1030" stroke="#d84a5a" stroke-width="{F(r.uniform(8, 16))}" fill="none" opacity="0.7" stroke-linecap="round"/>')
    for k in range(9):
        _celula_svg(z, 60 + k * 120, 760, 1010, r, nueva=False)
    z.guardar(textura=True)
    return _a(n)


def _celula_svg(z, cx, y0, y1, r, nueva=False, gastada=False, x_off=0):
    a = 56
    if gastada:
        cuerpo = [("#b8a0a8"), ("#8a7078"), ("#5a4048")]
    elif nueva:
        cuerpo = [("#ffd0dc"), ("#ff8aa8"), ("#c84a6a")]
    else:
        cuerpo = [("#ffc0cc"), ("#e8708e"), ("#a83a58")]
    d = f"M{F(cx - a)} {F(y0 + 14)} Q{F(cx - a)} {F(y0)} {F(cx - a + 14)} {F(y0)} L{F(cx + a - 14)} {F(y0)} Q{F(cx + a)} {F(y0)} {F(cx + a)} {F(y0 + 14)} L{F(cx + a)} {F(y1)} L{F(cx - a)} {F(y1)} Z"
    if gastada:
        d = f"M{F(cx - a + 6)} {F(y0 + 30)} Q{F(cx - 20)} {F(y0 + 6)} {F(cx + 4)} {F(y0 + 20)} Q{F(cx + 30)} {F(y0 + 4)} {F(cx + a - 8)} {F(y0 + 34)} L{F(cx + a - 4)} {F(y1)} L{F(cx - a + 2)} {F(y1)} Z"
    z(f'<path d="{d}" fill="{z.lin((cx - a, 0), (cx + a, 0), [(0, cuerpo[0]), (0.5, cuerpo[1]), (1, cuerpo[2])])}" stroke="#7a2038" stroke-width="3"/>',
      f'<path d="M{F(cx - a + 10)} {F(y0 + 10)} L{F(cx + a - 10)} {F(y0 + 10)} L{F(cx + a - 10)} {F(y0 + 70)} Q{F(cx)} {F(y0 + 90)} {F(cx - a + 10)} {F(y0 + 70)} Z" fill="#f4f8e8" opacity="{0.0 if gastada else 0.75}"/>',
      f'<ellipse cx="{F(cx)}" cy="{F(y1 - 70)}" rx="22" ry="30" fill="{"#5a3a48" if gastada else "#6a1a4a"}"/>',
      f'<ellipse cx="{F(cx - 6)}" cy="{F(y1 - 78)}" rx="7" ry="9" fill="#ffffff" opacity="0.35"/>',
      f'<path d="M{F(cx - a + 8)} {F(y0 + 20)} L{F(cx - a + 8)} {F(y1 - 10)}" stroke="#ffffff" stroke-width="5" opacity="0.35"/>')
    if nueva:
        z(f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.5"/>')


def celula(n="celula", nueva=True, gastada=False):
    """Una célula de la pared, sola (140×290; la base a y=270). `nueva`: rosa intensa con borde brillante; `gastada`: gris y arrugada."""
    z = Lz(n, 140, 290, **CUERPO)
    _celula_svg(z, 70, 20, 270, random.Random(1), nueva=nueva, gastada=gastada)
    z.guardar(textura=True)
    return _a(n)


def gota_acido(n="gota_acido"):
    """Gota de ácido amarillo verdoso (300×400), brillante."""
    z = Lz(n, 300, 400, **SOL)
    d = "M150 20 Q230 170 250 250 Q262 360 150 380 Q38 360 50 250 Q70 170 150 20 Z"
    z(f'<path d="{d}" fill="{z.rad((120, 230), 200, [(0, "#f8ffb0"), (0.5, ACIDO), (1, "#6a9a10")])}"/>',
      '<ellipse cx="112" cy="250" rx="26" ry="50" fill="#ffffff" opacity="0.55" transform="rotate(14 112 250)"/>',
      '<circle cx="190" cy="320" r="10" fill="#ffffff" opacity="0.5"/>',
      f'<path d="{d}" fill="none" stroke="#f8ffc0" stroke-width="5" opacity="0.6"/>')
    z.guardar(textura=False)
    return _a(n)


def limon(n="limon"):
    """Medio limón cortado, visto de frente un poco inclinado (520×420): corteza amarilla, gajos y pepitas."""
    z = Lz(n, 520, 420, **SOL)
    sombra_suelo(z, 260, 395, 200)
    z(f'<ellipse cx="260" cy="230" rx="230" ry="170" fill="{z.lin((0, 60), (0, 400), [(0, "#fff060"), (0.6, "#f0c820"), (1, "#b88a10")])}"/>',
      f'<ellipse cx="260" cy="210" rx="210" ry="150" fill="#fffbe0"/>',
      f'<ellipse cx="260" cy="210" rx="192" ry="134" fill="{z.rad((240, 190), 200, [(0, "#fff8a0"), (1, "#f8e050")])}"/>')
    for k in range(10):
        a0, a1 = math.radians(k * 36 + 3), math.radians(k * 36 + 33)
        x0, y0 = 260 + 180 * math.cos(a0), 210 + 124 * math.sin(a0)
        x1, y1 = 260 + 180 * math.cos(a1), 210 + 124 * math.sin(a1)
        z(f'<path d="M262 212 L{F(x0)} {F(y0)} A180 124 0 0 1 {F(x1)} {F(y1)} Z" fill="#ffe860" stroke="#fffbe0" stroke-width="5" opacity="0.95"/>')
    z('<ellipse cx="262" cy="212" rx="18" ry="14" fill="#fffbe0"/>',
      '<ellipse cx="320" cy="180" rx="8" ry="14" fill="#f4f0d0" transform="rotate(40 320 180)"/>',
      '<ellipse cx="200" cy="250" rx="8" ry="14" fill="#f4f0d0" transform="rotate(-30 200 250)"/>',
      '<ellipse cx="200" cy="150" rx="60" ry="22" fill="#ffffff" opacity="0.35"/>')
    z.guardar(textura=True)
    return _a(n)


def tuerca(n="tuerca", corroida=False):
    """Tuerca de acero (420×400). `corroida`: comida por el ácido, con mordiscos, manchas y burbujas verdes."""
    z = Lz(n, 420, 400, **SOL)
    R = 170
    pts = [(210 + R * math.cos(math.radians(30 + 60 * k)), 200 + R * 0.92 * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
    if corroida:
        r = random.Random(5)
        pts2 = []
        for i, p in enumerate(pts):
            q = pts[(i + 1) % 6]
            pts2.append(p)
            for t in (0.3, 0.5, 0.7):
                m = (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
                k = r.uniform(0.82, 0.96)
                pts2.append((210 + (m[0] - 210) * k, 200 + (m[1] - 200) * k))
        pts = pts2
    d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts) + " Z"
    z(f'<path d="{d}" fill="{z.lin((40, 30), (380, 370), [(0, "#f0f4f8"), (0.5, "#a8b0bc"), (1, "#4a5260")])}"/>',
      f'<circle cx="210" cy="200" r="74" fill="{z.lin((140, 130), (280, 270), [(0, "#2a2e36"), (1, "#8a929e")])}"/>',
      '<circle cx="210" cy="200" r="62" fill="none" stroke="#5a626e" stroke-width="6" stroke-dasharray="10 8"/>',
      f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.5"/>')
    if corroida:
        r = random.Random(9)
        for _ in range(14):
            x, y = r.uniform(80, 340), r.uniform(70, 330)
            if math.hypot(x - 210, y - 200) < 85:
                continue
            z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(10, 26))}" ry="{F(r.uniform(8, 18))}" fill="{r.choice(("#6a4a20", "#8a5a2a", "#3a3a2a"))}" opacity="0.75"/>')
        z(_burbujas(r, 14, 60, 360, 40, 360, 6, 16, ACIDO, (0.6, 0.95)))
    z.guardar(textura=True)
    return _a(n)


def filete(n="filete"):
    """Trozo de carne cruda (620×420) con vetas de grasa."""
    z = Lz(n, 620, 420, **SOL)
    sombra_suelo(z, 310, 395, 250)
    d = _suave([(80, 200), (160, 90), (340, 70), (520, 120), (580, 230), (520, 340), (330, 370), (140, 330)])
    z(f'<path d="{d}" fill="{z.rad((280, 180), 320, [(0, "#e8606a"), (0.6, "#c0303e"), (1, "#7a1420")])}"/>',
      f'<path d="{d}" fill="none" stroke="#f4e0d0" stroke-width="14" opacity="0.85"/>')
    r = random.Random(13)
    for _ in range(9):
        x, y = r.uniform(160, 480), r.uniform(130, 320)
        z(f'<path d="M{F(x)} {F(y)} q{F(r.uniform(20, 60))} {F(r.uniform(-20, 20))} {F(r.uniform(40, 110))} {F(r.uniform(-10, 30))}" stroke="#fbe8e0" stroke-width="{F(r.uniform(3, 8))}" fill="none" opacity="0.7" stroke-linecap="round"/>')
    z('<ellipse cx="250" cy="140" rx="110" ry="30" fill="#ffffff" opacity="0.25"/>')
    z.guardar(textura=True)
    return _a(n)


def bacteria(n="bacteria", tono=("#7ad88a", "#3a9a5a", "#1a5a32")):
    """Bacteria en espiral con flagelos (620×260), verde. Sin cara."""
    z = Lz(n, 620, 260, **SOL)
    pts = [(60 + k * 14, 130 + 34 * math.sin(k * 0.55)) for k in range(22)]
    d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts)
    z(f'<path d="{d}" stroke="{tono[2]}" stroke-width="50" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<path d="{d}" stroke="{tono[1]}" stroke-width="40" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<path d="{d}" stroke="{tono[0]}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round" transform="translate(-4 -9)"/>')
    for k in range(4):   # flagelos
        y = 90 + k * 14
        z(f'<path d="M{F(pts[-1][0])} {F(pts[-1][1])} q30 {F(-30 + k * 16)} 60 {F(-6 + k * 4)} t60 {F(4 - k * 4)}" stroke="{tono[2]}" stroke-width="4" fill="none" opacity="0.8"/>')
    z.guardar(textura=True)
    return _a(n)


def vaso_caldo(n="vaso_caldo"):
    """Vaso de cristal (420×580) con un caldo turbio marrón verdoso lleno de bacterias diminutas."""
    z = Lz(n, 420, 580, **LAB)
    sombra_suelo(z, 210, 560, 150)
    vidrio = "M60 40 L360 40 L330 540 Q330 556 314 556 L106 556 Q90 556 90 540 Z"
    caldo = "M74 190 Q210 170 346 190 L330 540 Q330 552 316 552 L104 552 Q92 552 90 540 Z"
    z(f'<path d="{vidrio}" fill="#dfefff" opacity="0.18"/>',
      f'<path d="{caldo}" fill="{z.lin((0, 180), (0, 556), [(0, "#a8a050"), (0.5, "#7a7a30"), (1, "#4a4a1a")])}" opacity="0.92"/>',
      '<ellipse cx="210" cy="188" rx="136" ry="16" fill="#c8c070" opacity="0.9"/>')
    r = random.Random(17)
    for _ in range(26):
        x, y = r.uniform(120, 300), r.uniform(220, 520)
        a = r.uniform(0, 180)
        z(f'<path d="M{F(x - 12)} {F(y)} q6 -8 12 0 t12 0" stroke="#2a6a3a" stroke-width="5" fill="none" stroke-linecap="round" transform="rotate({a:.0f} {F(x)} {F(y)})" opacity="0.85"/>')
    z(f'<path d="{vidrio}" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.7"/>',
      '<path d="M96 70 L120 520" stroke="#ffffff" stroke-width="12" opacity="0.45" stroke-linecap="round"/>',
      '<ellipse cx="210" cy="40" rx="150" ry="14" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.7"/>')
    z.guardar(textura=True)
    return _a(n)


MEDICO = _pj(nombre="med84", peinado="corto", pelo="#6a4a2a", top=mat("#f2f2ee", "#ffffff", "#a8aab0"), prenda="chaqueta",
             pant=mat("#3a4458", "#5a6680", "#1e2432"), calzado="zapato", bota=mat("#2a1d14"), edad=32, piel=PIEL4, iris="#4a6a8a")
ESTRES = _pj(nombre="estres", peinado="peinado60", pelo="#2a1a10", top=mat("#4a5a7a", "#6a7aa0", "#262e40"), prenda="chaqueta",
             pant=mat("#2e3440"), calzado="zapato", bota=mat("#141414"), edad=45, piel=PIEL2)
RUGE = _pj(nombre="ruge", fem=True, peinado="melena", pelo="#3a2416", top=mat("#e07a2a", "#f8a85a", "#8a4210"), prenda="polar",
           pant=mat("#3b5274", "#5f7aa0", "#1f2c42"), vaquero=True, calzado="zapato", bota=mat("#e8e4dc", "#ffffff", "#9a968e"), edad=28,
           piel=PIEL2, iris="#3a2414")


def medico_bebe(n="medico_bebe"):
    """Médico joven genérico (busto de frente, 900×900, bata blanca) bebiendo de un vaso de caldo turbio: el vaso en la boca."""
    C = (450, 570 - 0.76 * 300)
    busto(n + "0", MEDICO, "beber", luz=LAB, ang=6,
          brazos=[dict(lado="L", a1=-10, a2=-4, mano=dict(t="nada")),
                  dict(lado="R", obj=(C[0] + 0.3 * 300, C[1] + 0.75 * 300), flex=1, ah=-70, mano=dict(t="nada"), z=40)])
    vaso = ('<g transform="rotate(-24 470 470)">'
            '<path d="M400 360 L560 360 L545 600 L415 600 Z" fill="#dfefff" opacity="0.25"/>'
            '<path d="M404 400 L556 400 L545 600 L415 600 Z" fill="#7a7a30" opacity="0.92"/>'
            '<path d="M400 360 L560 360 L545 600 L415 600 Z" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.75"/>'
            '<path d="M420 380 L430 580" stroke="#ffffff" stroke-width="9" opacity="0.4"/></g>'
            f'<ellipse cx="560" cy="560" rx="58" ry="46" fill="{"#f0c6a4"}"/>'
            '<path d="M512 540 Q560 520 606 544" stroke="#c58f6c" stroke-width="5" fill="none"/>'
            '<path d="M514 566 Q560 548 604 572" stroke="#c58f6c" stroke-width="5" fill="none"/>')
    return _encima(n + "0", n, vaso)


def p_mano_barriga(n, pj, ex="agobio", luz=SALA, w=560, h=960, u=108):
    """Persona de pie de frente con las dos manos sobre la barriga (le ruge o le duele)."""
    z = IP._cuadro(n, w, h, luz)
    suelo = h - 25
    Pv = (w / 2, suelo - pie_suelo(u))
    sombra_suelo(z, w / 2, suelo - 6, 1.3 * u)
    figura(z, Pv, u, pj, "frente", cab=dict(ex=ex, ang=-4),
           brazos=[dict(lado="L", obj=(Pv[0] + 0.2 * u, Pv[1] - 0.65 * u), flex=-1, ah=80, mano=dict(t="plana", dorso=True, pulgar=1, abre=4, pul_ang=30), z=31),
                   dict(lado="R", obj=(Pv[0] - 0.2 * u, Pv[1] - 0.85 * u), flex=1, ah=-80, mano=dict(t="plana", dorso=True, pulgar=1, abre=4, pul_ang=30), z=31)],
           piernas=[dict(lado="L", a1=-3, a2=-1, pie=dict(vista="frente")), dict(lado="R", a1=4, a2=1, pie=dict(vista="frente"))])
    z.guardar()
    return _a(n)


# =========================================================================== 02 · por qué ruge la barriga
def tubo_intestino(n="tubo_intestino"):
    """Tramo de intestino en corte, horizontal (1400×460): pared rosa gruesa con pliegues y el hueco oscuro por dentro
    (entre y≈150 y y≈310). Se le pasa encima `apriete` (el anillo de músculo) y `burbuja_gas`."""
    w, h = 1400, 460
    z = Lz(n, w, h, **CUERPO)
    z(f'<rect x="0" y="40" width="{w}" height="380" rx="60" fill="{z.lin((0, 40), (0, 420), [(0, "#ffb8c8"), (0.25, "#e8708e"), (0.75, "#c04a6a"), (1, "#7a1a3a")])}"/>',
      f'<rect x="0" y="140" width="{w}" height="180" fill="{z.lin((0, 140), (0, 320), [(0, "#3a0816"), (0.5, "#5a1026"), (1, "#2a040e")])}"/>')
    r = random.Random(21)
    for k in range(28):   # vellosidades / pliegues
        x = 20 + k * 50
        z(f'<path d="M{x} 140 q12 {F(r.uniform(18, 30))} 25 0" fill="#e87a96" opacity="0.9"/>'
          f'<path d="M{x} 320 q12 {F(-r.uniform(18, 30))} 25 0" fill="#c85a7a" opacity="0.9"/>')
    for k in range(5):
        y = 60 + k * 16
        z(f'<path d="M0 {y} L{w} {y}" stroke="#ffd8e0" stroke-width="2" opacity="0.35"/>')
        z(f'<path d="M0 {400 - k * 16} L{w} {400 - k * 16}" stroke="#5a0a20" stroke-width="2" opacity="0.35"/>')
    z(f'<path d="M30 60 L{w - 30} 60" stroke="#ffffff" stroke-width="10" opacity="0.4" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def apriete(n="apriete"):
    """Anillo de músculo que aprieta el intestino (220×520): la pared se estrecha hacia el centro; se coloca sobre `tubo_intestino`."""
    z = Lz(n, 220, 520, **CUERPO)
    for sg, y0 in ((1, 30), (-1, 490)):
        d = f"M0 {y0} Q110 {y0 + sg * 40} 220 {y0} L220 {230 if sg > 0 else 290} Q110 {250 if sg > 0 else 270} 0 {230 if sg > 0 else 290} Z"
        d = f"M10 {y0} L210 {y0} Q190 {y0 + sg * 150} 110 {y0 + sg * 205} Q30 {y0 + sg * 150} 10 {y0} Z"
        z(f'<path d="{d}" fill="{z.lin((0, 0), (220, 0), [(0, "#e8708e"), (0.5, "#d0506e"), (1, "#a03050")])}"/>')
        for k in range(5):
            x = 40 + k * 35
            z(f'<path d="M{x} {y0} Q{x + (110 - x) * 0.4} {y0 + sg * 110} 110 {y0 + sg * 195}" stroke="#ffc0d0" stroke-width="4" fill="none" opacity="0.55"/>')
    z('<path d="M10 30 L210 30" stroke="#ffffff" stroke-width="6" opacity="0.4"/>')
    z.guardar(textura=True)
    return _a(n)


def burbuja_gas(n="burbuja_gas"):
    """Burbuja de gas (240×240): esfera transparente con reflejos."""
    z = Lz(n, 240, 240, **SOL)
    z(f'<circle cx="120" cy="120" r="104" fill="{z.rad((120, 120), 104, [(0, "#ffffff", 0.05), (0.75, "#c8f0ff", 0.18), (1, "#ffffff", 0.75)])}"/>',
      '<circle cx="120" cy="120" r="104" fill="none" stroke="#e8fbff" stroke-width="5" opacity="0.9"/>',
      '<ellipse cx="84" cy="76" rx="30" ry="18" fill="#ffffff" opacity="0.8" transform="rotate(-35 84 76)"/>',
      '<circle cx="160" cy="166" r="9" fill="#ffffff" opacity="0.6"/>')
    z.guardar(textura=False)
    return _a(n)


def escoba(n="escoba"):
    """Escoba (300×900) inclinada, de mango de madera y cerdas de paja."""
    z = Lz(n, 300, 900, **SALA)
    z(f'<rect x="138" y="20" width="26" height="600" rx="12" fill="{z.lin((138, 0), (164, 0), [(0, "#d8a868"), (1, "#7a4a1a")])}"/>',
      '<rect x="118" y="600" width="66" height="40" rx="8" fill="#b83a2a"/>',
      f'<path d="M120 640 L182 640 L270 880 L30 880 Z" fill="{z.lin((0, 640), (0, 880), [(0, "#f0d070"), (1, "#c89a30")])}"/>')
    r = random.Random(3)
    for _ in range(36):
        x = r.uniform(130, 172)
        z(f'<path d="M{F(x)} 650 L{F(150 + (x - 150) * 5.5 + r.uniform(-10, 10))} 878" stroke="#a87a20" stroke-width="2" opacity="0.6"/>')
    z('<path d="M126 660 L176 660" stroke="#8a5a1a" stroke-width="6"/>')
    z.guardar(textura=True)
    return _a(n)


def restos(n="restos"):
    """Restos de comida y bacterias sueltas (520×260): migas marrones, trocitos verdes y bichitos."""
    z = Lz(n, 520, 260, **SOL)
    r = random.Random(29)
    for _ in range(18):
        x, y, s = r.uniform(30, 490), r.uniform(40, 220), r.uniform(10, 26)
        z(f'<path d="{_suave([(x - s, y), (x - s * 0.3, y - s * 0.8), (x + s, y - s * 0.4), (x + s * 0.7, y + s * 0.6), (x - s * 0.4, y + s * 0.7)])}" fill="{r.choice(("#a8743a", "#8a5a2a", "#6a8a2a", "#c89a5a"))}"/>')
    for _ in range(7):
        x, y = r.uniform(40, 480), r.uniform(40, 220)
        z(f'<path d="M{F(x - 14)} {F(y)} q7 -9 14 0 t14 0" stroke="#3a9a5a" stroke-width="9" fill="none" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def vaso_refresco(n="vaso_refresco"):
    """Vaso de refresco oscuro con gas (380×600), hielo, pajita y burbujas que suben. Sin marcas."""
    z = Lz(n, 380, 600, **SALA)
    sombra_suelo(z, 190, 580, 140)
    vidrio = "M50 80 L330 80 L305 560 Q305 576 289 576 L91 576 Q75 576 75 560 Z"
    z('<path d="M230 20 L262 20 L200 420 L180 420 Z" fill="#ff4a5a"/>',
      f'<path d="{vidrio}" fill="#dfefff" opacity="0.18"/>',
      f'<path d="M60 150 L320 150 L305 560 Q305 572 290 572 L90 572 Q78 572 76 560 Z" fill="{z.lin((0, 150), (0, 572), [(0, "#7a3a1a"), (1, "#2a0e06")])}"/>',
      '<ellipse cx="190" cy="150" rx="130" ry="14" fill="#e8c8a8" opacity="0.9"/>',
      '<rect x="110" y="170" width="70" height="60" rx="10" fill="#dff4ff" opacity="0.5" transform="rotate(14 145 200)"/>',
      '<rect x="190" y="200" width="60" height="56" rx="10" fill="#dff4ff" opacity="0.45" transform="rotate(-10 220 228)"/>')
    r = random.Random(31)
    z(_burbujas(r, 30, 90, 290, 170, 550, 3, 9, "#ffe8d0", (0.5, 0.9)))
    z(f'<path d="{vidrio}" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.7"/>',
      '<path d="M84 110 L104 540" stroke="#ffffff" stroke-width="12" opacity="0.4" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def plato_comida(n="plato_comida"):
    """Plato de comida casera (640×360): arroz, un huevo frito y verduras, en un plato blanco."""
    z = Lz(n, 640, 360, **SALA)
    sombra_suelo(z, 320, 330, 280)
    z(f'<ellipse cx="320" cy="200" rx="300" ry="130" fill="{z.lin((0, 70), (0, 330), [(0, "#ffffff"), (1, "#b8bcc4")])}"/>',
      '<ellipse cx="320" cy="190" rx="220" ry="90" fill="#eef0f4"/>')
    r = random.Random(37)
    for _ in range(90):
        x, y = r.uniform(170, 330), r.uniform(140, 240)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="7" ry="3.5" fill="#fffdf4" stroke="#d8d0c0" stroke-width="1" transform="rotate({r.uniform(0, 180):.0f} {F(x)} {F(y)})"/>')
    z(f'<path d="{_suave([(340, 150), (420, 120), (480, 160), (470, 220), (390, 240), (330, 210)])}" fill="#ffffff"/>',
      '<circle cx="405" cy="180" r="30" fill="#ffb81a"/><ellipse cx="396" cy="170" rx="10" ry="6" fill="#fff4c0"/>')
    for x, y, c in ((250, 250, "#3a9a3a"), (290, 258, "#e0402a"), (440, 250, "#3a9a3a"), (480, 236, "#f0a020")):
        z(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="14" fill="{c}"/>')
    z.guardar(textura=True)
    return _a(n)


def cuerpo_ola(n="cuerpo_ola"):
    """`cuerpo_tubo` con el intestino iluminado en cian (la ola de limpieza que lo recorre)."""
    M = _carga("ilus_1209m", "2026-12-09-banco-m")
    delg = M.TUBO[9:22]
    s = (f'<path d="{M._camino(delg)}" stroke="#2ff3ff" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="0.55"/>'
         f'<path d="{M._camino(M.TUBO_GRUESO)}" stroke="#2ff3ff" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="0.35"/>')
    return _encima("cuerpo_tubo", n, s)


# =========================================================================== 03 · las pirámides de Sudán
ARENISCA = ("#e8b07a", "#c07a4a", "#7a4428")


def _pira_nubia(z, cx, base_y, ancho, alto, cols=ARENISCA, rota=False, capilla=True, r=None):
    r = r or random.Random(3)
    hw = ancho / 2
    top = (cx, base_y - alto)
    if rota:
        cut = 0.22
        tl = (cx - hw * cut, base_y - alto * (1 - cut))
        tr = (cx + hw * cut, base_y - alto * (1 - cut))
        izq = f"M{F(cx - hw)} {F(base_y)} L{F(tl[0])} {F(tl[1])} L{F(cx + hw * 0.02)} {F(tl[1] + 6)} L{F(cx + hw * 0.02)} {F(base_y)} Z"
        der = f"M{F(cx + hw * 0.02)} {F(base_y)} L{F(cx + hw * 0.02)} {F(tl[1] + 6)} L{F(tr[0])} {F(tr[1])} L{F(cx + hw)} {F(base_y)} Z"
    else:
        izq = f"M{F(cx - hw)} {F(base_y)} L{F(top[0])} {F(top[1])} L{F(cx + hw * 0.02)} {F(base_y)} Z"
        der = f"M{F(cx + hw * 0.02)} {F(base_y)} L{F(top[0])} {F(top[1])} L{F(cx + hw)} {F(base_y)} Z"
    z(f'<path d="{izq}" fill="{z.lin((cx - hw, 0), (cx, 0), [(0, cols[0]), (1, cols[1])])}"/>',
      f'<path d="{der}" fill="{z.lin((cx, 0), (cx + hw, 0), [(0, cols[2]), (1, mix(cols[2], "#000000", 0.25))])}"/>')
    # hiladas
    n = int(alto / 22)
    for k in range(1, n):
        y = base_y - k * alto / n
        f = (base_y - y) / alto
        if rota and f > 1 - 0.22:
            break
        x0, x1 = cx - hw * (1 - f), cx + hw * (1 - f)
        z(f'<path d="M{F(x0)} {F(y)} L{F(x1)} {F(y)}" stroke="{mix(cols[1], "#000000", 0.3)}" stroke-width="2" opacity="0.45"/>')
        for _ in range(2):
            xx = r.uniform(x0 + 4, x1 - 4)
            z(f'<path d="M{F(xx)} {F(y)} L{F(xx)} {F(y + alto / n)}" stroke="{mix(cols[1], "#000000", 0.3)}" stroke-width="1.5" opacity="0.35"/>')
    if rota:
        z(f'<path d="M{F(tl[0])} {F(tl[1])} L{F(tr[0])} {F(tr[1])}" stroke="#ffe8c0" stroke-width="4" opacity="0.7"/>')
        for _ in range(6):
            x = r.uniform(tl[0], tr[0])
            z(f'<rect x="{F(x - 8)}" y="{F(tl[1] - 10)}" width="{F(r.uniform(10, 20))}" height="{F(r.uniform(8, 14))}" fill="{cols[1]}"/>')
    else:
        z(f'<path d="M{F(cx - hw)} {F(base_y)} L{F(top[0])} {F(top[1])}" stroke="#fff0d0" stroke-width="3" opacity="0.6"/>')
    if capilla:   # pequeño templo de ofrendas pegado a la base, delante
        cw, ch = ancho * 0.34, alto * 0.16
        x0 = cx - cw / 2
        y0 = base_y - ch
        z(f'<path d="M{F(x0)} {F(base_y)} L{F(x0 + cw * 0.08)} {F(y0)} L{F(x0 + cw * 0.92)} {F(y0)} L{F(x0 + cw)} {F(base_y)} Z" fill="{z.lin((x0, 0), (x0 + cw, 0), [(0, cols[0]), (1, cols[1])])}"/>',
          f'<rect x="{F(x0 + cw * 0.06)}" y="{F(y0 - 8)}" width="{F(cw * 0.88)}" height="10" fill="{cols[0]}"/>',
          f'<rect x="{F(cx - cw * 0.12)}" y="{F(base_y - ch * 0.7)}" width="{F(cw * 0.24)}" height="{F(ch * 0.7)}" fill="#2a1408"/>')
    sombra = f"M{F(cx + hw)} {F(base_y)} L{F(cx + hw + ancho * 0.6)} {F(base_y + 10)} L{F(cx)} {F(base_y + 14)} Z"
    return sombra


def piramide_nubia(n="piramide_nubia", rota=False, cols=ARENISCA):
    """Pirámide de Sudán (Meroe) sola (560×1000): estrecha y muy empinada (≈70°), arenisca rojiza con hiladas y el pequeño
    templo de ofrendas delante; base a y=960. `rota`: sin punta (descabezada por los saqueadores)."""
    w, h = 560, 1000
    z = Lz(n, w, h, **DESIERTO)
    sombra_suelo(z, 300, 962, 250, 22)
    _pira_nubia(z, 280, 960, 520, 520 / 2 * math.tan(math.radians(70)), cols=cols, rota=rota, r=random.Random(5))
    z.guardar(textura=True)
    return _a(n)


def mapa_nilo(n="mapa_nilo"):
    """Mapa dibujado del noreste de África (1000×1500): mar arriba, mar Rojo a la derecha, el Nilo de abajo arriba y una raya
    recta que separa Egipto (arriba, y<700) de Sudán (abajo). Sin letras. Zona de Sudán hacia (480, 1050); Egipto hacia (420, 420)."""
    w, h = 1000, 1500
    z = Lz(n, w, h, **SOL)
    z(f'<rect width="{w}" height="{h}" fill="{z.lin((0, 0), (0, h), [(0, "#1e5a8a"), (1, "#16486e")])}"/>')
    tierra = ("M0 150 Q120 130 240 160 Q360 190 470 150 Q560 120 640 170 L700 200 Q740 320 780 420 Q840 560 900 700 "
              "Q950 820 1000 900 L1000 1500 L0 1500 Z")
    z(f'<path d="{tierra}" fill="{z.lin((0, 150), (0, 1500), [(0, "#e8cc90"), (0.5, "#d8b070"), (1, "#c09050")])}"/>',
      f'<path d="{tierra}" fill="none" stroke="#fff4d8" stroke-width="6" opacity="0.7"/>')
    r = random.Random(41)
    for _ in range(60):
        x, y = r.uniform(0, 1000), r.uniform(200, 1500)
        z(f'<path d="M{F(x)} {F(y)} q20 -8 40 0" stroke="#b88a50" stroke-width="3" fill="none" opacity="0.4"/>')
    # Egipto y Sudán, tintes suaves; la raya de la frontera
    z('<rect x="0" y="160" width="1000" height="540" fill="#ffd23f" opacity="0.10"/>',
      '<rect x="0" y="700" width="1000" height="800" fill="#ff7a3a" opacity="0.10"/>',
      '<path d="M0 700 L1000 700" stroke="#7a4a2a" stroke-width="6" stroke-dasharray="26 16" opacity="0.8"/>')
    nilo = "M420 1500 Q470 1360 440 1240 Q400 1120 520 1040 Q640 960 560 880 Q480 800 500 700 Q520 560 450 430 Q400 320 430 210 L440 160"
    z(f'<path d="{nilo}" stroke="#2a7ac8" stroke-width="22" fill="none" stroke-linecap="round"/>',
      f'<path d="{nilo}" stroke="#8ad0ff" stroke-width="7" fill="none" stroke-linecap="round" opacity="0.8"/>',
      '<path d="M440 170 L380 130 M440 170 L440 120 M440 170 L500 130" stroke="#2a7ac8" stroke-width="10" stroke-linecap="round"/>',
      '<path d="M420 1500 Q300 1380 260 1300" stroke="#2a7ac8" stroke-width="14" fill="none" opacity="0.8"/>')
    z.guardar(textura=True)
    return _a(n)


def pira_corte(n="pira_corte"):
    """Pirámide de Sudán en corte (1000×1400): la pirámide maciza arriba (base a y=700), la roca en capas debajo, una escalera
    excavada que baja desde la derecha y las cámaras del entierro bajo la pirámide (hacia (430, 1050)), con un ataúd dorado."""
    w, h = 1000, 1400
    z = Lz(n, w, h, **DESIERTO)
    z(f'<rect width="{w}" height="700" fill="{z.lin((0, 0), (0, 700), [(0, "#5aa0d8"), (1, "#f4d8a8")])}"/>')
    z(f'<rect y="700" width="{w}" height="700" fill="{z.lin((0, 700), (0, 1400), [(0, "#c8905a"), (0.4, "#9a6034"), (1, "#5a341a")])}"/>')
    r = random.Random(43)
    for k in range(8):
        y = 760 + k * 80
        z(f'<path d="M0 {y} Q250 {y + r.uniform(-20, 20):.0f} 500 {y + 10} T1000 {y + r.uniform(-14, 14):.0f}" stroke="#6a3a1a" stroke-width="{F(r.uniform(3, 7))}" fill="none" opacity="0.45"/>')
    z(f'<path d="M0 700 Q500 690 1000 700" stroke="#f4d8a8" stroke-width="10" fill="none"/>')
    _pira_nubia(z, 430, 700, 420, 210 * math.tan(math.radians(70)), capilla=True, r=random.Random(7))
    # escalera y cámaras
    for k in range(9):
        x, y = 860 - k * 40, 700 + k * 36
        z(f'<rect x="{x - 40}" y="{y}" width="80" height="38" fill="#2a1408"/><rect x="{x - 40}" y="{y}" width="80" height="6" fill="#7a4a2a"/>')
    z(f'<rect x="300" y="990" width="560" height="160" rx="18" fill="{z.lin((0, 990), (0, 1150), [(0, "#1a0c04"), (1, "#3a2010")])}"/>',
      '<path d="M300 1010 Q580 960 860 1010" stroke="#6a3a1a" stroke-width="10" fill="none"/>',
      '<rect x="540" y="1000" width="16" height="150" fill="#5a341a"/>')
    z(f'<path d="M360 1120 Q360 1080 400 1076 L500 1076 Q520 1086 520 1100 L520 1130 L360 1130 Z" fill="{z.lin((0, 1076), (0, 1130), [(0, "#ffe070"), (1, "#b8861a")])}"/>',
      '<ellipse cx="400" cy="1090" rx="20" ry="12" fill="#2a5aa0"/>',
      '<path d="M420 1080 L500 1080" stroke="#2a5aa0" stroke-width="5"/>')
    for x in (620, 680, 740, 800):
        z(f'<path d="M{x} 1140 L{x + 14} 1100 L{x + 28} 1140 Z" fill="#c89a5a"/><ellipse cx="{x + 14}" cy="1098" rx="10" ry="6" fill="#d8aa6a"/>')
    z.guardar(textura=True)
    return _a(n)


FARAON = _pj(nombre="kush", peinado="calvo", pelo="#120c08", top=mat("#f2ead8", "#ffffff", "#b8ae98"), prenda="camiseta", manga="corta",
             pant=mat("#f2ead8"), edad=38, piel=PIEL3, iris="#1a100a")
CAZA = _pj(nombre="caza1830", peinado="peinado60", pelo="#3a2416", barba="#3a2416", top=mat("#6a5a3a", "#9a8458", "#3a2e1a"), prenda="chaqueta",
           pant=mat("#d8ccb0", "#f0e8d4", "#9a8e74"), calzado="zapato", bota=mat("#2a1d14"), edad=40, piel=PIEL4)


def _corona_kush():
    """Gorro ceñido de los reyes de Kush sobre el busto (900×900): casquete oscuro, diadema dorada y dos cobras delante;
    collar ancho de oro y cuentas."""
    s = ('<path d="M300 320 Q300 150 450 140 Q600 150 600 320 Q560 260 450 254 Q340 260 300 320 Z" fill="#1a1a2a"/>'
         '<path d="M300 320 Q450 250 600 320 L604 342 Q450 272 296 342 Z" fill="#e8b830"/>'
         '<path d="M300 330 Q450 262 600 330" stroke="#fff0a0" stroke-width="4" fill="none" opacity="0.7"/>')
    for dx in (-30, 30):   # dos cobras (ureos): capucha dorada levantada sobre la frente
        x = 450 + dx
        s += (f'<path d="M{x - 6} 300 L{x - 6} 250 Q{x - 24} 236 {x - 20} 206 Q{x - 12} 180 {x} 178 Q{x + 12} 180 {x + 20} 206 Q{x + 24} 236 {x + 6} 250 L{x + 6} 300 Z" '
              f'fill="#f0c840" stroke="#8a6010" stroke-width="3"/>'
              f'<path d="M{x} 196 L{x} 240" stroke="#c8302a" stroke-width="6" stroke-linecap="round"/>'
              f'<circle cx="{x}" cy="190" r="5" fill="#8a6010"/>')
    for k, c in enumerate(("#e8b830", "#2a6a8a", "#e8b830", "#c8302a", "#e8b830")):
        s += f'<path d="M{F(330 - k * 22)} {F(722 + k * 6)} Q450 {F(800 + k * 26)} {F(570 + k * 22)} {F(722 + k * 6)}" stroke="{c}" stroke-width="18" fill="none"/>'
    s += '<circle cx="300" cy="420" r="16" fill="#e8b830"/><circle cx="600" cy="420" r="16" fill="#e8b830"/>'
    return s


def bg_meroe(L, sem=1321, tarde=False):
    """Desierto de Meroe: cielo limpio (o de atardecer), dunas naranjas y, sobre una loma, una fila de pirámides estrechas y
    empinadas, varias sin punta. Suelo de arena delante a y≈1450. Nada de personas."""
    w, h = L.w, L.h
    r = random.Random(sem)
    if tarde:
        L.add(L.rect(L.lg((0, "#2a2050"), (0.35, "#c8603a"), (0.55, "#ffb060"), (1, "#ffd8a0"))))
        L.add(L.brillo(780, 900, 300, 220, "#ffe0a0", 0.7), L.brillo(780, 900, 60, 60, "#fff8e0", 1.0, nucleo=0.5))
    else:
        L.add(L.rect(L.lg((0, "#3a88d0"), (0.5, "#a8d4f0"), (0.62, "#f4e0c0"), (1, "#f4e0c0"))))
        L.add(L.brillo(200, 300, 300, 260, "#fff8e0", 0.6), L.brillo(200, 300, 60, 60, "#ffffff", 1.0, nucleo=0.5))
    lejos = "#d8a878" if not tarde else "#b8705a"
    L.add(f'<path d="M-20 1060 Q200 1000 420 1040 Q700 1090 1100 1010 L1100 1940 L-20 1940 Z" fill="{lejos}" opacity="0.8"/>')
    L.add(L.bruma(1050, 120, "#fff0d8", 0.35))
    # loma con pirámides
    L.add(f'<path d="M-20 1180 Q260 1080 540 1100 Q820 1120 1100 1160 L1100 1940 L-20 1940 Z" fill="{L.lg((0, "#e09858"), (1, "#a8602a"))}"/>')
    z = None
    piras = [(90, 210, False), (230, 300, True), (390, 360, False), (560, 250, True), (700, 330, False), (850, 230, True), (990, 280, False)]
    for x, alto, rota in piras:
        base = 1110 + abs(x - 540) * 0.06
        ancho = 2 * alto / math.tan(math.radians(70))
        hw = ancho / 2
        cut = 0.25 if rota else 0
        yt = base - alto * (1 - cut)
        xl, xr = x - hw * cut, x + hw * cut
        cols = ("#f0b880", "#c88050", "#8a4a28") if not tarde else ("#ffb070", "#c86a40", "#6a3020")
        L.add(f'<path d="M{x + hw:.0f} {base:.0f} L{x + hw + 150:.0f} {base + 8:.0f} L{x:.0f} {base + 10:.0f} Z" fill="#6a3a1a" opacity="0.35"/>')
        L.add(f'<path d="M{x - hw:.0f} {base:.0f} L{xl:.0f} {yt:.0f} L{x:.0f} {yt:.0f} L{x:.0f} {base:.0f} Z" fill="{cols[0]}"/>',
              f'<path d="M{x:.0f} {base:.0f} L{x:.0f} {yt:.0f} L{xr:.0f} {yt:.0f} L{x + hw:.0f} {base:.0f} Z" fill="{cols[2]}"/>')
        for k in range(1, 9):
            y = base - k * alto / 9
            if y < yt:
                break
            f = (base - y) / alto
            L.add(f'<path d="M{x - hw * (1 - f):.0f} {y:.0f} L{x + hw * (1 - f):.0f} {y:.0f}" stroke="{cols[1]}" stroke-width="2" opacity="0.6"/>')
        L.add(f'<rect x="{x - hw * 0.2:.0f}" y="{base - alto * 0.12:.0f}" width="{hw * 0.4:.0f}" height="{alto * 0.12:.0f}" fill="{cols[1]}"/>',
              f'<rect x="{x - hw * 0.06:.0f}" y="{base - alto * 0.08:.0f}" width="{hw * 0.12:.0f}" height="{alto * 0.08:.0f}" fill="#2a1408"/>')
    # dunas delante
    L.add(f'<path d="M-20 1380 Q300 1300 600 1360 Q850 1410 1100 1340 L1100 1940 L-20 1940 Z" fill="{L.lg((0, "#f0b070" if not tarde else "#e09060"), (1, "#a85a28"))}"/>')
    L.add(f'<path d="M-20 1380 Q300 1300 600 1360 Q850 1410 1100 1340" stroke="#ffe0b0" stroke-width="5" fill="none" opacity="0.7"/>')
    for _ in range(30):
        x, y = r.uniform(0, w), r.uniform(1420, 1900)
        L.add(f'<path d="M{x:.0f} {y:.0f} q30 -10 60 0" stroke="#8a4a1a" stroke-width="3" fill="none" opacity="0.35"/>')
    L.add(L.polvo(50, 0, 1400, w, 1920, "#fff0d0", 3, 0.5, sem))
    L.add(L.oscuridad(540, 1000, 900, 1300, "#1a0a04", 0.45, 0.0, 0.15))
    return {}


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # piezas de lotes anteriores (cargadas por ruta)
    if not os.path.exists(os.path.join(dirsvg, "bloque_arena.svg")):
        M = _carga("ilus_1209m", "2026-12-09-banco-m")
        A = _carga("ilus_1209a", "2026-12-09-banco-a")
        Lm = _carga("ilus_1209l", "2026-12-09-banco-l")
        A10 = _carga("ilus_1210a", "2026-12-10-banco-a")
        ilus.OUT = dirsvg
        M.estomago(); M.cuerpo_tubo()
        A.piramide("piramide_hoy", False); A.bloque("bloque_arena", False)
        A10.pico_hierro()
        for i, (f, k, nombre) in enumerate(((M.bg_cuerpo, {}, "bg_cuerpo"), (A.bg_giza, {}, "bg_giza"), (A.bg_nilo, {}, "bg_nilo"),
                                            (Lm.bg_laboratorio, {}, "bg_laboratorio"))):
            L = IE.Lienzo(nombre, 1080, 1920, 9800 + i * 13)
            f(L, **k)
            L.guardar(dirsvg, nombre)
    ilus.OUT = dirsvg
    # 01
    estomago_variantes(); pared_corte(); celula("celula", True); celula("celula_gastada", False, True)
    gota_acido(); limon(); tuerca(); tuerca("tuerca_corroida", True); filete(); bacteria(); vaso_caldo(); medico_bebe()
    _a(busto("medico_mal", MEDICO, "agobio", luz=LAB, ang=-4))
    _a(busto("medico_rie", MEDICO, "rie", luz=SALA, ang=3))
    p_mano_barriga("persona_estres", ESTRES, "agobio", luz=SALA)
    # 02
    tubo_intestino(); apriete(); burbuja_gas(); escoba(); restos(); vaso_refresco(); plato_comida(); cuerpo_ola()
    p_mano_barriga("persona_ruge", RUGE, "sorpresa", luz=SALA)
    _a(busto("cara_habla", RUGE, "habla", luz=SALA, ang=-3))
    _a(busto("cara_ruge", RUGE, "agobio", luz=SALA, ang=4))
    # 03
    piramide_nubia(); piramide_nubia("piramide_nubia_rota", rota=True)
    piramide_nubia("piramide_nubia_osc", cols=("#d8986a", "#a8603a", "#5a2a18"))
    mapa_nilo(); pira_corte()
    _a(busto("faraon0", FARAON, "neutra", luz=DESIERTO))
    _encima("faraon0", "faraon_kush", _corona_kush())
    T25.p_de_pie("cazatesoros", CAZA, 1, "neutra", 0, luz=DESIERTO)
    fondos = ((bg_meroe, {}, "bg_meroe"), (bg_meroe, {"tarde": True}, "bg_meroe_tarde"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9950 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
