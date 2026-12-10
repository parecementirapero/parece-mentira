"""Ilustraciones del lote 2026-12-10-banco-c (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
algunas piezas y fondos de los bancos del 2026-12-09 (cargados por ruta: Venus del banco f, `bg_andes_noche` del f,
`bg_campo_noche` del h, `bg_espacio_hondo` del e, `bg_sabana` y el elefante del l) y añade solo las piezas nuevas:
01 por qué parpadean las estrellas · 02 las siete vértebras de la jirafa · 03 Big Ben es la campana.
Uso: python3 ilus_1210c.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL4, mix, tubo  # noqa: E402


def _carga(nombre, ruta):
    s = importlib.util.spec_from_file_location(nombre, os.path.join(RAIZ, ruta))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


T03 = _carga("ilus_1203t", "lotes/2026-12-03-tarde/generadores/ilus_1203t.py")
T25 = T03.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
NOCHE = dict(luz=(-0.4, -0.9), rim="#9fc4ff")
ATARDECER = dict(luz=(-0.8, -0.5), rim="#ffcf8a")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


# =========================================================================== 01 · estrellas que parpadean
def estrella(n, color="#ffffff", k=1.0, dx=0, dy=0, rot=0, nucleo=1.0):
    """Estrella vista a simple vista: punto blanco con halo y cuatro destellos (600×600). `k` = largo de los destellos,
    `dx, dy` = el punto saltado (fotogramas del parpadeo), `color` = tinte del halo (destellos de colores)."""
    z = Lz(n, 600, 600, **NOCHE)
    cx, cy = 300 + dx, 300 + dy
    z(f'<circle cx="{cx}" cy="{cy}" r="{F(200 * (0.6 + 0.4 * k))}" fill="{z.rad((cx, cy), 200 * (0.6 + 0.4 * k), [(0, color, 0.55 * nucleo), (0.35, color, 0.18 * nucleo), (1, color, 0)])}"/>')
    g = f'<g transform="translate({cx} {cy}) rotate({rot})">'
    for a, L, w in ((0, 270, 16), (90, 270, 16), (45, 120, 9), (135, 120, 9)):
        L = L * k
        g += (f'<path d="M0 {-L} L{w / 2} 0 L0 {L} L{-w / 2} 0 Z" fill="{z.lin((0, -L), (0, L), [(0, "#ffffff", 0), (0.5, "#ffffff", 0.95), (1, "#ffffff", 0)])}" '
              f'transform="rotate({a})"/>')
    g += "</g>"
    z(g, f'<circle cx="{cx}" cy="{cy}" r="{F(26 * (0.7 + 0.3 * k))}" fill="{z.rad((cx, cy), 26, [(0, "#ffffff"), (0.6, mix(color, "#ffffff", 0.6)), (1, color, 0)])}"/>')
    z.guardar(textura=False)
    return _a(n)


def disco_puntos(n, sem=1, salto=0.0, planeta=True):
    """Disco de un planeta (Júpiter) visto como muchos puntos de luz (600×600): cada punto tiembla (`salto`) pero el disco no."""
    z = Lz(n, 600, 600, **NOCHE)
    R = 230
    r = random.Random(sem)
    if planeta:
        z(f'<circle cx="300" cy="300" r="{R + 30}" fill="{z.rad((300, 300), R + 30, [(0.8, "#ffd8a0", 0.35), (1, "#ffd8a0", 0)])}"/>',
          f'<circle cx="300" cy="300" r="{R}" fill="{z.rad((250, 240), R * 1.25, [(0, "#f6e2c0"), (0.6, "#d8a870"), (1, "#7a4a24")])}" opacity="0.55"/>')
        cl = z.clip(f"M{300 - R} 300 A{R} {R} 0 1 0 {300 + R} 300 A{R} {R} 0 1 0 {300 - R} 300 Z")
        bandas = "".join(f'<rect x="60" y="{y}" width="480" height="{hh}" fill="{c}" opacity="0.35"/>'
                         for y, hh, c in ((150, 30, "#b06a3c"), (230, 40, "#c98a56"), (330, 30, "#b06a3c"), (400, 26, "#c08a5a")))
        z(f'<g clip-path="url(#{cl[5:-1]})">{bandas}</g>')
    paso = 34
    for i in range(-7, 8):
        for j in range(-7, 8):
            x, y = 300 + i * paso + (j % 2) * paso / 2, 300 + j * paso * 0.87
            if math.hypot(x - 300, y - 300) > R - 8:
                continue
            x += r.uniform(-1, 1) * salto
            y += r.uniform(-1, 1) * salto
            b = r.uniform(0.55, 1.0)
            z(f'<circle cx="{F(x)}" cy="{F(y)}" r="9" fill="#fff6e0" opacity="{b * 0.35:.2f}"/>',
              f'<circle cx="{F(x)}" cy="{F(y)}" r="4.2" fill="#ffffff" opacity="{b:.2f}"/>')
    z.guardar(textura=False)
    return _a(n)


def aire_capas(n, fase=0.0, sem=3):
    """Capas de aire frío (azul) y caliente (naranja) que se mezclan (1080×900, translúcidas, para poner sobre el cielo)."""
    z = Lz(n, 1080, 900, **NOCHE)
    r = random.Random(sem)
    for k in range(9):
        y0 = 60 + k * 95
        col = "#ff8a4a" if k % 2 else "#4ab8ff"
        amp = 26 + r.uniform(0, 18)
        f = r.uniform(1.5, 2.6)
        pts_a = [(x, y0 + amp * math.sin(x / 1080 * f * 2 * math.pi + fase + k)) for x in range(-40, 1121, 40)]
        pts_b = [(x, y0 + 80 + amp * math.sin(x / 1080 * f * 2 * math.pi + fase * 1.3 + k + 1.2)) for x in range(1120, -41, -40)]
        d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts_a + pts_b) + " Z"
        z(f'<path d="{d}" fill="{col}" opacity="0.16"/>')
        d2 = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts_a)
        z(f'<path d="{d2}" stroke="{mix(col, "#ffffff", 0.4)}" stroke-width="4" fill="none" opacity="0.45"/>')
    z.guardar(textura=False)
    return _a(n)


OBSERVADORA = _pj(nombre="obs", fem=True, peinado="coleta", pelo="#2a1a12", top=mat("#7a3a8a", "#a86ab8", "#3e1a48"), prenda="polar",
                  pant=mat("#2e3440", "#525b6b", "#191d25"), calzado="zapato", bota=mat("#3a2a1e"), edad=28, piel=PIEL2)


# =========================================================================== 02 · la jirafa
J_BASE = (640, 930)     # base del cuello (pivote para inclinarlo)
J_CAB = (812, 250)      # punto del cráneo donde acaba el cuello


def _rot(p, c, a):
    a = math.radians(a)
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))


def _manchas(z, clipurl, sem, x0, y0, x1, y1, paso=78, col="#9a4e1e"):
    """Manchas reticuladas: polígonos redondeados en rejilla con líneas claras entre ellas."""
    r = random.Random(sem)
    out = f'<g clip-path="url(#{clipurl[5:-1]})">'
    y = y0
    fila = 0
    while y < y1:
        x = x0 + (fila % 2) * paso / 2
        while x < x1:
            cx, cy = x + r.uniform(-10, 10), y + r.uniform(-10, 10)
            pts = []
            nn = r.randint(5, 7)
            for k in range(nn):
                a = 2 * math.pi * k / nn + r.uniform(-0.2, 0.2)
                rr = paso * r.uniform(0.36, 0.46)
                pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.9))
            d = f"M{F(pts[0][0])} {F(pts[0][1])}"
            for k in range(nn):
                a, b = pts[k], pts[(k + 1) % nn]
                d += f" Q{F(a[0] + (b[0] - a[0]) * 0.5 + r.uniform(-4, 4))} {F(a[1] + (b[1] - a[1]) * 0.5 + r.uniform(-4, 4))} {F(b[0])} {F(b[1])}"
            out += f'<path d="{d} Z" fill="{mix(col, "#5a2a0e", r.uniform(0, 0.35))}"/>'
            x += paso
        y += paso * 0.86
        fila += 1
    return out + "</g>"


def jirafa(n, ang=0.0, rx=False, vertebra=None):
    """Jirafa de perfil mirando a la derecha (1150×1600, el cuerpo en x≈200–780; pezuñas a y≈1570). `ang` inclina cuello y cabeza (positivo = baja
    hacia delante). `rx=True`: versión rayos X (silueta azul translúcida y esqueleto; sin las vértebras del cuello).
    `vertebra=k`: solo la vértebra k (1..7) del cuello encendida, en el mismo lienzo (para encenderlas una a una)."""
    z = Lz(n, 1150, 1600, **SOL)
    suelo = 1570
    piel = mat("#e8c27a", "#f8e2b0", "#a8782e")
    pata = mat("#e2bc7c", "#f6deb0", "#9a7036")
    R = lambda p: _rot(p, J_BASE, ang)  # noqa: E731
    # cuello y cabeza (rotados)
    cuello = [R(p) for p in ((560, 905), (600, 700), (690, 470), (770, 290), (842, 300), (790, 520), (735, 760), (735, 1000))]
    d_cuello = (f"M{F(cuello[0][0])} {F(cuello[0][1])} Q{F(cuello[1][0])} {F(cuello[1][1])} {F(cuello[2][0])} {F(cuello[2][1])} "
                f"L{F(cuello[3][0])} {F(cuello[3][1])} L{F(cuello[4][0])} {F(cuello[4][1])} Q{F(cuello[5][0])} {F(cuello[5][1])} "
                f"{F(cuello[6][0])} {F(cuello[6][1])} L{F(cuello[7][0])} {F(cuello[7][1])} Z")
    cab = [R(p) for p in ((760, 300), (765, 230), (820, 200), (900, 225), (975, 290), (968, 330), (925, 335), (860, 330), (800, 330))]
    d_cab = f"M{F(cab[0][0])} {F(cab[0][1])} " + " ".join(f"Q{F((cab[i][0] + cab[i + 1][0]) / 2 + 4)} {F((cab[i][1] + cab[i + 1][1]) / 2 - 6)} {F(cab[i + 1][0])} {F(cab[i + 1][1])}" for i in range(len(cab) - 1)) + " Z"
    d_cuerpo = ("M230 930 Q300 860 470 855 Q600 845 700 900 Q770 950 760 1040 Q740 1110 640 1125 Q470 1140 330 1120 "
                "Q220 1100 205 1010 Q200 960 230 930 Z")
    patas = [((300, 1080), (290, 1330), (300, 1555)), ((360, 1090), (370, 1330), (372, 1555)),
             ((640, 1090), (650, 1330), (640, 1555)), ((700, 1080), (690, 1330), (712, 1555))]
    if not rx:
        sombra_suelo(z, 500, suelo - 6, 330)
        # patas del fondo un poco más oscuras
        for i, (A, B, C) in enumerate(patas):
            m = pata if i in (1, 3) else mat(mix(pata["b"], "#5a4020", 0.18), pata["b"], pata["s"])
            tubo(z, A, B, 30, 20, m)
            tubo(z, B, C, 19, 15, m)
            z(f'<circle cx="{B[0]}" cy="{B[1]}" r="21" fill="{m["b"]}"/>',
              f'<path d="M{C[0] - 18} {C[1] - 18} L{C[0] + 20} {C[1] - 18} L{C[0] + 24} {C[1] + 14} L{C[0] - 20} {C[1] + 14} Z" fill="#2a1c12"/>')
        # cola
        z('<path d="M220 960 Q170 1060 182 1210" stroke="#b08040" stroke-width="10" fill="none"/>',
          '<path d="M182 1200 Q160 1260 186 1300 Q206 1255 192 1200 Z" fill="#2a1c12"/>')
        # cuerpo, cuello y cabeza
        cl_c = z.clip(d_cuerpo)
        cl_n = z.clip(d_cuello)
        for d, cl, e1, e2 in ((d_cuerpo, cl_c, (300, 860), (600, 1140)), (d_cuello, cl_n, (600, 500), (820, 560))):
            z(f'<path d="{d}" fill="{z.lin(e1, e2, [(0, piel["l"]), (0.45, piel["b"]), (1, piel["s"])])}"/>')
        z(_manchas(z, cl_c, 11, 200, 850, 780, 1150))
        z(_manchas(z, cl_n, 12, 520, 230, 880, 1010, paso=62))
        # sombra bajo el cuerpo y luz de borde
        z(f'<path d="{d_cuerpo}" fill="{z.lin((0, 900), (0, 1140), [(0, "#000", 0), (0.6, "#000", 0), (1, "#3a1a06", 0.45)])}"/>',
          f'<path d="{d_cuello}" fill="{z.lin((560, 600), (820, 640), [(0, "#fff8e0", 0.25), (0.4, "#fff", 0), (1, "#3a1a06", 0.3)])}"/>')
        # crin
        crin = [R(p) for p in ((565, 900), (600, 700), (690, 470), (765, 300))]
        z(f'<path d="M{F(crin[0][0])} {F(crin[0][1])} Q{F(crin[1][0])} {F(crin[1][1])} {F(crin[2][0])} {F(crin[2][1])} L{F(crin[3][0])} {F(crin[3][1])}" '
          f'stroke="#6a3a16" stroke-width="16" fill="none" stroke-linecap="round" stroke-dasharray="6 5"/>')
        # cabeza
        z(f'<path d="{d_cab}" fill="{z.lin(R((800, 210)), R((930, 340)), [(0, piel["l"]), (0.5, piel["b"]), (1, piel["s"])])}"/>')
        cl_h = z.clip(d_cab)
        z(f'<g clip-path="url(#{cl_h[5:-1]})"><ellipse cx="{F(R((800, 270))[0])}" cy="{F(R((800, 270))[1])}" rx="36" ry="26" fill="#a85a22" opacity="0.8"/></g>')
        hoc = R((968, 310))
        z(f'<ellipse cx="{F(hoc[0])}" cy="{F(hoc[1])}" rx="16" ry="12" fill="#3a2414" opacity="0.8"/>',
          f'<circle cx="{F(hoc[0] - 6)}" cy="{F(hoc[1] - 6)}" r="4" fill="#1a0e06"/>')
        # osiconos
        for px in (790, 822):
            a, b = R((px, 215)), R((px - 10, 140))
            tubo(z, a, b, 11, 9, mat("#d8a860", "#f0d090", "#8a6030"))
            z(f'<circle cx="{F(b[0])}" cy="{F(b[1])}" r="14" fill="#2a1a10"/>')
        # oreja
        o1, o2, o3 = R((775, 238)), R((720, 210)), R((760, 258))
        z(f'<path d="M{F(o1[0])} {F(o1[1])} Q{F(o2[0])} {F(o2[1] - 30)} {F(o2[0] - 20)} {F(o2[1])} Q{F(o2[0])} {F(o2[1] + 30)} {F(o3[0])} {F(o3[1])} Z" fill="{piel["b"]}" stroke="{piel["s"]}" stroke-width="3"/>')
        # ojo
        e = R((842, 255))
        z(f'<ellipse cx="{F(e[0])}" cy="{F(e[1])}" rx="17" ry="14" fill="#1a0e08"/>',
          f'<circle cx="{F(e[0] + 5)}" cy="{F(e[1] - 5)}" r="5" fill="#ffffff"/>',
          f'<path d="M{F(e[0] - 22)} {F(e[1] - 12)} Q{F(e[0])} {F(e[1] - 26)} {F(e[0] + 22)} {F(e[1] - 12)}" stroke="#3a2010" stroke-width="5" fill="none"/>')
        # boca
        b1, b2 = R((930, 322)), R((966, 322))
        z(f'<path d="M{F(b1[0])} {F(b1[1])} Q{F((b1[0] + b2[0]) / 2)} {F(b1[1] + 8)} {F(b2[0])} {F(b2[1])}" stroke="#5a3016" stroke-width="4" fill="none"/>')
        z.guardar()
        return _a(n)
    # ---------------------------------------------------------------- rayos X
    azul = "#5ab8ff"
    hueso = "#e8f6ff"
    if vertebra is None:
        for d in (d_cuerpo, d_cuello, d_cab):
            z(f'<path d="{d}" fill="{azul}" opacity="0.18" stroke="{azul}" stroke-width="4" stroke-opacity="0.7"/>')
        for A, B, C in patas:
            z(f'<path d="M{A[0]} {A[1]} L{B[0]} {B[1]} L{C[0]} {C[1]}" stroke="{azul}" stroke-width="46" fill="none" opacity="0.16" stroke-linecap="round"/>',
              f'<path d="M{A[0]} {A[1] - 20} L{B[0]} {B[1]} L{C[0]} {C[1] - 10}" stroke="{hueso}" stroke-width="12" fill="none" opacity="0.8" stroke-linecap="round"/>',
              f'<circle cx="{B[0]}" cy="{B[1]}" r="12" fill="{hueso}" opacity="0.85"/>')
        # columna del lomo y costillas
        z(f'<path d="M230 960 Q450 900 690 930" stroke="{hueso}" stroke-width="14" fill="none" opacity="0.85" stroke-dasharray="26 8"/>')
        for k in range(9):
            x = 420 + k * 30
            z(f'<path d="M{x} {925 - k * 2} Q{x + 30} 1020 {x + 10} 1100" stroke="{hueso}" stroke-width="6" fill="none" opacity="0.55"/>')
        z(f'<path d="M230 930 Q290 900 330 950 Q300 1010 240 990 Z" fill="none" stroke="{hueso}" stroke-width="8" opacity="0.7"/>')
        # cráneo
        cr = [R(p) for p in ((775, 260), (830, 215), (930, 260), (970, 315), (880, 320), (790, 310))]
        z(f'<path d="M{F(cr[0][0])} {F(cr[0][1])} ' + " ".join(f"L{F(x)} {F(y)}" for x, y in cr[1:]) + f' Z" fill="{hueso}" opacity="0.35" stroke="{hueso}" stroke-width="6" stroke-linejoin="round"/>')
        e = R((842, 262))
        z(f'<circle cx="{F(e[0])}" cy="{F(e[1])}" r="18" fill="#0a1a30" stroke="{hueso}" stroke-width="4" opacity="0.8"/>')
        for px in (790, 822):
            a, b = R((px, 215)), R((px - 10, 145))
            z(f'<path d="M{F(a[0])} {F(a[1])} L{F(b[0])} {F(b[1])}" stroke="{hueso}" stroke-width="10" stroke-linecap="round" opacity="0.7"/>')
        # las 7 vértebras apagadas (siluetas)
        for k in range(7):
            z(_vert_cuello(k, R, "#8ad0ff", 0.6))
    else:
        z(_vert_cuello(vertebra - 1, R, hueso, 1.0, brillo=True))
    z.guardar(textura=False)
    return _a(n)


def _vert_cuello(k, R, col, op, brillo=False):
    """Vértebra k (0 = la de abajo) a lo largo del eje del cuello, de J_BASE hacia el cráneo."""
    A, B = (668, 900), (800, 300)
    t0, t1 = k / 7 + 0.012, (k + 1) / 7 - 0.012
    p0 = (A[0] + (B[0] - A[0]) * t0, A[1] + (B[1] - A[1]) * t0)
    p1 = (A[0] + (B[0] - A[0]) * t1, A[1] + (B[1] - A[1]) * t1)
    p0, p1 = R(p0), R(p1)
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    a = math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0]))
    cx, cy = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    w = 40
    g = (f'<g transform="translate({F(cx)} {F(cy)}) rotate({F(a)})" opacity="{op}">'
         + (f'<rect x="{F(-L / 2 - 16)}" y="-40" width="{F(L + 32)}" height="80" rx="40" fill="#5ab8ff" opacity="0.45"/>' if brillo else "")
         + f'<path d="M{F(-L / 2)} {-w / 2} Q0 {-w / 2 + 8} {F(L / 2)} {-w / 2} L{F(L / 2 + 6)} {-w / 2 - 6} L{F(L / 2 + 6)} {w / 2 + 6} '
           f'L{F(L / 2)} {w / 2} Q0 {w / 2 - 8} {F(-L / 2)} {w / 2} L{F(-L / 2 - 6)} {w / 2 + 6} L{F(-L / 2 - 6)} {-w / 2 - 6} Z" fill="{col}"/>'
         + f'<path d="M{F(-L * 0.25)} {-w / 2} L{F(-L * 0.05)} {-w / 2 - 18} L{F(L * 0.2)} {-w / 2}" fill="{col}"/>'
         + "</g>")
    return g


def vertebra(n, L=760, h=150, escala=1.0):
    """Vértebra suelta de lado (900×320; centrada): cuerpo alargado con extremos ensanchados, apófisis arriba.
    `escala` la encoge dentro del mismo lienzo (la humana, para compararlas a la misma escala)."""
    z = Lz(n, 900, 320, **SALA)
    L, h = L * escala, h * escala
    cx, cy = 450, 180
    hueso = mat("#efe2c4", "#fff8e8", "#b8a47e")
    x0, x1 = cx - L / 2, cx + L / 2
    d = (f"M{F(x0)} {F(cy - h / 2)} Q{F(x0 + L * 0.12)} {F(cy - h * 0.28)} {F(cx)} {F(cy - h * 0.3)} Q{F(x1 - L * 0.12)} {F(cy - h * 0.28)} {F(x1)} {F(cy - h / 2)} "
         f"L{F(x1 + h * 0.12)} {F(cy - h * 0.3)} L{F(x1 + h * 0.12)} {F(cy + h * 0.3)} L{F(x1)} {F(cy + h / 2)} "
         f"Q{F(x1 - L * 0.12)} {F(cy + h * 0.28)} {F(cx)} {F(cy + h * 0.3)} Q{F(x0 + L * 0.12)} {F(cy + h * 0.28)} {F(x0)} {F(cy + h / 2)} "
         f"L{F(x0 - h * 0.12)} {F(cy + h * 0.3)} L{F(x0 - h * 0.12)} {F(cy - h * 0.3)} Z")
    z(f'<ellipse cx="{cx}" cy="{F(cy + h * 0.62)}" rx="{F(L * 0.5)}" ry="{F(h * 0.12)}" fill="#000" opacity="0.25"/>')
    z(f'<path d="{d}" fill="{z.lin((0, cy - h / 2), (0, cy + h / 2), [(0, hueso["l"]), (0.45, hueso["b"]), (1, hueso["s"])])}" stroke="#9a8460" stroke-width="{F(max(1, 3 * escala))}"/>')
    # apófisis espinosa
    z(f'<path d="M{F(cx - L * 0.22)} {F(cy - h * 0.29)} Q{F(cx - L * 0.05)} {F(cy - h * 0.95)} {F(cx + L * 0.12)} {F(cy - h * 0.98)} '
      f'Q{F(cx + L * 0.16)} {F(cy - h * 0.6)} {F(cx + L * 0.24)} {F(cy - h * 0.29)} Z" fill="{z.lin((0, cy - h), (0, cy - h * 0.3), [(0, hueso["l"]), (1, hueso["b"])])}" stroke="#9a8460" stroke-width="{F(max(1, 3 * escala))}"/>')
    # poros y brillo
    r = random.Random(7)
    for _ in range(int(30 * escala) + 3):
        z(f'<circle cx="{F(r.uniform(x0 + 10 * escala, x1 - 10 * escala))}" cy="{F(cy + r.uniform(-h * 0.2, h * 0.25))}" r="{F(max(0.6, 2.4 * escala))}" fill="#a8946a" opacity="0.5"/>')
    z(f'<path d="M{F(x0 + L * 0.1)} {F(cy - h * 0.18)} Q{F(cx)} {F(cy - h * 0.22)} {F(x1 - L * 0.1)} {F(cy - h * 0.18)}" stroke="#ffffff" stroke-width="{F(max(1, 6 * escala))}" opacity="0.6" fill="none"/>')
    z.guardar()
    return _a(n)


def cuello_rx(n="cuello_rx", luz=False):
    """Cabeza y cuello de una persona de perfil a rayos X (700×900, mirando a la derecha) con sus 7 vértebras pequeñas.
    `luz=True`: las 7 vértebras encendidas."""
    z = Lz(n, 700, 900, **NOCHE)
    azul, hueso = "#5ab8ff", "#e8f6ff"
    sil = ("M250 860 Q260 700 280 620 Q230 600 215 520 Q180 470 190 380 Q200 210 340 170 Q470 140 540 230 Q590 300 575 370 "
           "Q600 420 610 450 Q590 460 575 470 Q585 500 570 520 Q575 545 555 560 Q545 600 500 600 Q460 600 445 610 "
           "Q440 700 470 860 Z")
    z(f'<path d="{sil}" fill="{azul}" opacity="0.18" stroke="{azul}" stroke-width="5" stroke-opacity="0.75"/>')
    z(f'<path d="M230 470 Q210 300 330 220 Q450 170 530 250 Q565 300 555 380 Q560 440 520 470 Q470 500 420 500 Q330 520 280 500 Z" fill="{hueso}" opacity="0.28" stroke="{hueso}" stroke-width="6" stroke-opacity="0.8"/>',
      f'<circle cx="475" cy="360" r="38" fill="#0a1a30" stroke="{hueso}" stroke-width="5" opacity="0.85"/>',
      f'<path d="M440 520 Q480 560 540 545" stroke="{hueso}" stroke-width="10" fill="none" opacity="0.7"/>')
    for k in range(7):
        y = 520 + k * 44
        x = 330 - k * 4
        col = hueso if luz else "#8ad0ff"
        if luz:
            z(f'<rect x="{x - 40}" y="{y - 4}" width="100" height="44" rx="20" fill="{azul}" opacity="0.4"/>')
        z(f'<rect x="{x - 26}" y="{y}" width="56" height="34" rx="9" fill="{col}" opacity="{1.0 if luz else 0.55}"/>',
          f'<path d="M{x - 26} {y + 17} L{x - 52} {y + 22}" stroke="{col}" stroke-width="10" stroke-linecap="round" opacity="{1.0 if luz else 0.55}"/>')
    z.guardar(textura=False)
    return _a(n)


def acacia(n="acacia", sem=21):
    """Acacia de la sabana (1000×1300; pie del tronco a y≈1280): tronco torcido y copa plana en dos pisos de hojas."""
    z = Lz(n, 1000, 1300, **ATARDECER)
    r = random.Random(sem)
    sombra_suelo(z, 500, 1275, 260)
    tr = mat("#5a3a22", "#8a6040", "#2a1a10")
    tubo(z, (500, 1280), (470, 900), 40, 30, tr)
    tubo(z, (470, 900), (380, 600), 30, 18, tr)
    tubo(z, (470, 900), (620, 560), 28, 16, tr)
    tubo(z, (380, 600), (260, 470), 16, 10, tr)
    tubo(z, (620, 560), (760, 470), 15, 10, tr)
    tubo(z, (440, 760), (560, 470), 14, 9, tr)
    for (cx, cy, rx, ry), cols in (((500, 470, 460, 110), ("#3e5a22", "#5e7a30", "#7a9a3a")), ((470, 360, 330, 80), ("#4a6a28", "#6e8e36", "#94b048"))):
        z(f'<ellipse cx="{cx}" cy="{cy + 30}" rx="{rx}" ry="{ry * 0.5}" fill="#1e2a10" opacity="0.45"/>',
          f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{z.lin((0, cy - ry), (0, cy + ry), [(0, cols[2]), (0.5, cols[1]), (1, cols[0])])}"/>')
        for _ in range(170):
            a = r.uniform(0, 2 * math.pi)
            rr = math.sqrt(r.uniform(0, 1))
            x, y = cx + rr * rx * math.cos(a), cy + rr * ry * math.sin(a) * 0.95
            c = r.choice(cols)
            z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(10, 20))}" ry="{F(r.uniform(5, 9))}" fill="{c}" opacity="0.9" transform="rotate({F(r.uniform(-30, 30))} {F(x)} {F(y)})"/>')
        z(f'<ellipse cx="{cx - rx * 0.3}" cy="{cy - ry * 0.45}" rx="{rx * 0.45}" ry="{ry * 0.3}" fill="#e8f0a0" opacity="0.18"/>')
    z.guardar()
    return _a(n)


def perezoso(n, cabeza=0.0):
    """Perezoso colgado de una rama (900×800; la rama cruza arriba a y≈120). `cabeza` gira la cara (grados)."""
    z = Lz(n, 900, 800, **SOL)
    tubo(z, (-20, 130), (920, 100), 34, 28, mat("#6a4a2a", "#9a7044", "#3a2614"))
    for k in range(6):
        z(f'<ellipse cx="{120 + k * 140}" cy="{100 + k * -4}" rx="30" ry="6" fill="#3a2614" opacity="0.5"/>')
    pelo = mat("#8a6a48", "#b8966c", "#4a3420")
    # cuerpo colgando
    d = "M300 200 Q260 330 330 470 Q420 560 560 520 Q660 470 650 330 Q640 220 600 180 Q450 230 300 200 Z"
    z(f'<path d="{d}" fill="{z.lin((300, 200), (650, 520), [(0, pelo["l"]), (0.5, pelo["b"]), (1, pelo["s"])])}"/>')
    r = random.Random(5)
    for _ in range(140):
        x, y = r.uniform(300, 640), r.uniform(200, 520)
        z(f'<path d="M{F(x)} {F(y)} q{F(r.uniform(-6, 6))} {F(r.uniform(10, 22))} {F(r.uniform(-4, 4))} {F(r.uniform(18, 30))}" stroke="{r.choice([pelo["s"], pelo["l"], "#6a4e32"])}" stroke-width="3" opacity="0.6" fill="none"/>')
    # brazos y patas hasta la rama, con garras
    for A, B in (((340, 240), (300, 125)), ((420, 230), (440, 118)), ((560, 220), (600, 112)), ((620, 260), (720, 110))):
        tubo(z, A, B, 32, 22, pelo)
        for g in (-12, 0, 12):
            z(f'<path d="M{B[0] + g} {B[1] + 8} Q{B[0] + g + 10} {B[1] - 30} {B[0] + g - 6} {B[1] - 34}" stroke="#2a1a10" stroke-width="6" fill="none" stroke-linecap="round"/>')
    # cabeza (abajo, mirando al frente)
    z(f'<g transform="rotate({cabeza} 470 520)">'
      f'<ellipse cx="470" cy="560" rx="120" ry="104" fill="{z.rad((440, 520), 150, [(0, pelo["l"]), (0.7, pelo["b"]), (1, pelo["s"])])}"/>'
      f'<ellipse cx="470" cy="572" rx="92" ry="72" fill="{z.rad((450, 550), 110, [(0, "#fff2dc"), (1, "#d8c098")])}"/>'
      f'<path d="M378 548 Q410 530 445 566 Q420 590 386 580 Z" fill="#3a2414"/>'
      f'<path d="M562 548 Q530 530 495 566 Q520 590 554 580 Z" fill="#3a2414"/>'
      f'<circle cx="420" cy="562" r="10" fill="#0e0804"/><circle cx="423" cy="558" r="3.5" fill="#fff"/>'
      f'<circle cx="520" cy="562" r="10" fill="#0e0804"/><circle cx="523" cy="558" r="3.5" fill="#fff"/>'
      f'<ellipse cx="470" cy="598" rx="20" ry="13" fill="#2a1a10"/><ellipse cx="465" cy="594" rx="6" ry="3" fill="#6a5a4a"/>'
      f'<path d="M440 620 Q470 640 500 620" stroke="#3a2414" stroke-width="5" fill="none" stroke-linecap="round"/></g>')
    z.guardar()
    return _a(n)


def bg_rayosx(L, sem=1410):
    """Negatoscopio: azul muy oscuro con rejilla tenue, viñeta y un resplandor frío; sin suelo."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#020818"), (0.5, "#06183a"), (1, "#020818"))))
    L.add(L.brillo(540, 960, 700, 900, "#2a6aff", 0.35))
    for x in range(0, w + 1, 90):
        L.add(f'<path d="M{x} 0 L{x} {h}" stroke="#4ab8ff" stroke-width="2" opacity="0.08"/>')
    for y in range(0, h + 1, 90):
        L.add(f'<path d="M0 {y} L{w} {y}" stroke="#4ab8ff" stroke-width="2" opacity="0.08"/>')
    r = random.Random(sem)
    for _ in range(40):
        L.add(f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, h):.0f}" r="{r.uniform(1, 3):.1f}" fill="#9fd8ff" opacity="{r.uniform(0.1, 0.4):.2f}"/>')
    L.add(L.oscuridad(540, 960, 900, 1300, "#01040c", 0.7, 0.0, 0.25))
    return {}


# =========================================================================== 03 · Big Ben
PIEDRA = mat("#d8c294", "#f4e4bc", "#8a7450")


def _ventana_gotica(x, y, w, h, fill):
    return (f'<path d="M{F(x - w / 2)} {F(y + h)} L{F(x - w / 2)} {F(y + w * 0.5)} Q{F(x - w / 2)} {F(y)} {F(x)} {F(y - w * 0.1)} '
            f'Q{F(x + w / 2)} {F(y)} {F(x + w / 2)} {F(y + w * 0.5)} L{F(x + w / 2)} {F(y + h)} Z" fill="{fill}"/>')


def torre(n, corte=False, noche=False):
    """Torre del reloj neogótica genérica (520×1800; base a y≈1785): fuste con paneles y ventanas apuntadas, cuerpo del reloj
    con esfera sin números (rayas), campanario con arcos y aguja de pizarra con remates dorados.
    `corte=True`: el campanario abierto, con la gran campana dentro. `noche=True`: esferas iluminadas."""
    z = Lz(n, 520, 1800, **ATARDECER)
    cx = 260
    lado = lambda x0, x1: z.lin((x0, 0), (x1, 0), [(0, PIEDRA["l"]), (0.45, PIEDRA["b"]), (1, PIEDRA["s"])])  # noqa: E731
    sombra_suelo(z, cx, 1780, 200)
    # fuste
    z(f'<rect x="{cx - 120}" y="760" width="240" height="1025" fill="{lado(cx - 120, cx + 120)}"/>')
    for k in range(5):
        x = cx - 96 + k * 48
        z(f'<rect x="{x - 3}" y="770" width="6" height="1005" fill="#8a7450" opacity="0.5"/>')
    for yy in range(840, 1760, 120):
        for k in range(4):
            x = cx - 72 + k * 48
            z(_ventana_gotica(x, yy, 26, 70, "#3a2e22" if not noche else "#ffcf7a"),
              f'<rect x="{cx - 120}" y="{yy + 92}" width="240" height="8" fill="#b8a070"/>')
    z(f'<rect x="{cx - 132}" y="1740" width="264" height="45" fill="{lado(cx - 132, cx + 132)}"/>')
    # cuerpo del reloj
    z(f'<rect x="{cx - 150}" y="470" width="300" height="300" fill="{lado(cx - 150, cx + 150)}"/>',
      f'<rect x="{cx - 160}" y="760" width="320" height="22" fill="#c8b07a"/>',
      f'<rect x="{cx - 160}" y="462" width="320" height="18" fill="#c8b07a"/>')
    esfera = "#fff4d0" if noche else "#f2ead2"
    z(f'<rect x="{cx - 132}" y="490" width="264" height="264" fill="#c89a3a"/>',
      f'<circle cx="{cx}" cy="622" r="122" fill="#2a2018"/>',
      f'<circle cx="{cx}" cy="622" r="112" fill="{z.rad((cx - 30, 590), 140, [(0, "#ffffff" if noche else esfera), (1, "#ffd27a" if noche else "#d8ccb0")])}"/>')
    if noche:
        z(f'<circle cx="{cx}" cy="622" r="170" fill="{z.rad((cx, 622), 170, [(0.6, "#ffd27a", 0.4), (1, "#ffd27a", 0)])}"/>')
    for k in range(60):
        a = math.radians(k * 6)
        r0 = 96 if k % 5 == 0 else 104
        z(f'<path d="M{F(cx + r0 * math.sin(a))} {F(622 - r0 * math.cos(a))} L{F(cx + 110 * math.sin(a))} {F(622 - 110 * math.cos(a))}" '
          f'stroke="#2a2018" stroke-width="{7 if k % 5 == 0 else 2}"/>')
    z(f'<path d="M{cx} 622 L{cx + 48} 580" stroke="#1a140e" stroke-width="10" stroke-linecap="round"/>',
      f'<path d="M{cx} 622 L{cx - 10} 528" stroke="#1a140e" stroke-width="7" stroke-linecap="round"/>',
      f'<circle cx="{cx}" cy="622" r="10" fill="#c89a3a"/>')
    for x in (cx - 150, cx + 150):
        z(f'<path d="M{x - 14} 470 L{x} 420 L{x + 14} 470 Z" fill="#c89a3a"/>')
    # campanario
    z(f'<rect x="{cx - 138}" y="290" width="276" height="175" fill="{lado(cx - 138, cx + 138)}"/>')
    if corte:
        z(f'<rect x="{cx - 120}" y="300" width="240" height="160" fill="#140e0a"/>',
          f'<rect x="{cx - 120}" y="300" width="240" height="160" fill="{z.rad((cx, 380), 160, [(0, "#ffcf8a", 0.45), (1, "#ffcf8a", 0)])}"/>')
        z(_campana_svg(z, cx, 312, 0.16))
    else:
        for k in range(3):
            x = cx - 80 + k * 80
            z(_ventana_gotica(x, 312, 52, 135, "#1a140e"))
            z(f'<path d="M{x} 322 L{x} 447" stroke="#c8b07a" stroke-width="5"/>')
    z(f'<rect x="{cx - 148}" y="282" width="296" height="16" fill="#c8b07a"/>')
    # tejado y aguja
    pz = z.lin((cx - 130, 0), (cx + 130, 0), [(0, "#6a7a8a"), (0.45, "#3a4a5a"), (1, "#1a222c")])
    z(f'<path d="M{cx - 135} 285 L{cx - 70} 120 L{cx + 70} 120 L{cx + 135} 285 Z" fill="{pz}"/>',
      f'<path d="M{cx - 70} 125 L{cx} 20 L{cx + 70} 125 Z" fill="{pz}"/>')
    for k in range(5):
        y = 150 + k * 28
        z(f'<path d="M{cx - 70 - k * 12} {y} L{cx + 70 + k * 12} {y}" stroke="#c89a3a" stroke-width="3" opacity="0.7"/>')
    for x in (cx - 100, cx, cx + 100):
        z(f'<path d="M{x - 8} 230 L{x} 180 L{x + 8} 230 Z" fill="#e0b84a"/>')
    z(f'<path d="M{cx} 30 L{cx} -10" stroke="#e0b84a" stroke-width="6"/>', f'<circle cx="{cx}" cy="30" r="9" fill="#e0b84a"/>')
    z.guardar()
    return _a(n)


def _campana_svg(z, cx, top, s, grieta=0, uid="c"):
    """Perfil de la gran campana (cabeza a y=top, ancho ≈ 1600·s): bronce con anillos; grieta 1 = grieta con el cuadrado
    recortado, 2 = raja grande (la primera campana)."""
    S = lambda v: F(v * s)  # noqa: E731
    W2, H = 800, 1150
    perfil = [(120, 300), (260, 335), (460, 345), (640, 375), (790, 450), (900, 545), (990, 640), (1060, 720), (1100, 770)]
    hw = lambda y: next(w0 + (w1 - w0) * (y - y0) / (y1 - y0) for (y0, w0), (y1, w1) in zip(perfil, perfil[1:]) if y0 <= y <= y1)  # noqa: E731
    der = [(cx + w * s, top + y * s) for y, w in perfil]
    izq = [(cx - w * s, top + y * s) for y, w in reversed(perfil)]

    def suave(pts):
        o = ""
        for a, b in zip(pts, pts[1:]):
            o += f" Q{F(a[0])} {F(a[1])} {F((a[0] + b[0]) / 2)} {F((a[1] + b[1]) / 2)}"
        return o + f" L{F(pts[-1][0])} {F(pts[-1][1])}"
    d = (f"M{F(cx - 300 * s)} {F(top + 120 * s)} C{F(cx - 300 * s)} {F(top - 40 * s)} {F(cx + 300 * s)} {F(top - 40 * s)} {F(cx + 300 * s)} {F(top + 120 * s)}"
         + suave(der) + f" Q{F(cx)} {F(top + (H - 20) * s)} {F(izq[0][0])} {F(izq[0][1])}" + suave(izq) + " Z")
    W2 = 770
    g = z.lin((cx - W2 * s, 0), (cx + W2 * s, 0), [(0, "#4a2e12"), (0.2, "#a8742e"), (0.32, "#f6d690"), (0.42, "#c8923e"), (0.75, "#6a4418"), (1, "#2a1a08")])
    out = (f'<ellipse cx="{F(cx)}" cy="{F(top + 1120 * s)}" rx="{S(780)}" ry="{S(60)}" fill="#1a1006"/>'
           f'<path d="{d}" fill="{g}"/>')
    for yy in (200, 300, 760, 960, 1050):
        ww = hw(yy) - 4
        out += f'<path d="M{F(cx - ww * s)} {F(top + yy * s)} Q{F(cx)} {F(top + (yy + 50) * s)} {F(cx + ww * s)} {F(top + yy * s)}" stroke="#2a1a08" stroke-width="{S(14)}" fill="none" opacity="0.55"/>'
        out += f'<path d="M{F(cx - ww * s)} {F(top + (yy + 12) * s)} Q{F(cx)} {F(top + (yy + 62) * s)} {F(cx + ww * s)} {F(top + (yy + 12) * s)}" stroke="#ffe8a8" stroke-width="{S(6)}" fill="none" opacity="0.35"/>'
    # boca: interior oscuro
    out += (f'<path d="M{F(cx - 760 * s)} {F(top + 1110 * s)} Q{F(cx)} {F(top + 1050 * s)} {F(cx + 760 * s)} {F(top + 1110 * s)} Q{F(cx)} {F(top + 1160 * s)} {F(cx - 760 * s)} {F(top + 1110 * s)} Z" fill="#140a02"/>'
            )   # sin badajo: Big Ben no lo tiene, la golpea un martillo por fuera
    if grieta:
        x0, y0 = cx + 300 * s, top + 1135 * s
        pts = [(x0, y0)]
        r = random.Random(3)
        alto = 520 if grieta == 1 else 900
        for k in range(1, 9):
            pts.append((x0 - k * (30 if grieta == 1 else 45) * s + r.uniform(-18, 18) * s, y0 - k * alto / 8 * s))
        dd = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts)
        out += (f'<path d="{dd}" stroke="#ffe8a8" stroke-width="{S(16 if grieta == 2 else 10)}" fill="none" opacity="0.45" transform="translate({S(5)} 0)"/>'
                f'<path d="{dd}" stroke="#0a0602" stroke-width="{S(12 if grieta == 2 else 8)}" fill="none" stroke-linejoin="round"/>')
        if grieta == 1:
            qx, qy = pts[4]
            out += (f'<rect x="{F(qx - 45 * s)}" y="{F(qy - 45 * s)}" width="{S(90)}" height="{S(90)}" fill="#2a1a08" stroke="#ffe0a0" stroke-width="{S(5)}" opacity="0.9"/>')
        else:
            out += f'<path d="M{F(pts[3][0])} {F(pts[3][1])} l{S(-120)} {S(-60)} M{F(pts[6][0])} {F(pts[6][1])} l{S(110)} {S(-40)}" stroke="#0a0602" stroke-width="{S(8)}" fill="none"/>'
    return out


def campana_bb(n, grieta=0):
    """La gran campana colgada de su yugo de hierro (900×900; boca a y≈850). grieta: 0 entera, 1 grieta con el cuadrado
    recortado (la de hoy), 2 rajada (la primera)."""
    z = Lz(n, 900, 900, **ATARDECER)
    cx = 450
    z(f'<rect x="150" y="20" width="600" height="70" rx="10" fill="{z.lin((0, 20), (0, 90), [(0, "#6a6a72"), (0.4, "#3a3a42"), (1, "#16161c")])}"/>',
      f'<rect x="400" y="80" width="100" height="70" fill="#2a2a30"/>')
    for x in (190, 710):
        z(f'<circle cx="{x}" cy="55" r="14" fill="#8a8a92"/>')
    z(_campana_svg(z, cx, 140, 0.44, grieta))
    z.guardar()
    return _a(n)


def martillo(n="martillo", izq=False):
    """Martillo de la campana (520×300): mazo de hierro en un brazo con pivote a la izquierda (x≈60, y≈80).
    `izq=True`: el mismo en espejo (pivote a la derecha, mazo a la izquierda)."""
    z = Lz(n, 520, 300, **ATARDECER)
    if izq:
        z('<g transform="translate(520 0) scale(-1 1)">')
    hierro = mat("#4a4a52", "#8a8a96", "#1a1a20")
    tubo(z, (60, 80), (380, 150), 16, 14, hierro)
    z(f'<circle cx="60" cy="80" r="34" fill="{z.rad((50, 70), 40, [(0, "#9a9aa4"), (1, "#2a2a30")])}"/>',
      f'<circle cx="60" cy="80" r="10" fill="#111"/>')
    z(f'<rect x="360" y="70" width="140" height="180" rx="24" fill="{z.lin((360, 0), (500, 0), [(0, hierro["l"]), (0.5, hierro["b"]), (1, hierro["s"])])}" transform="rotate(12 430 160)"/>')
    if izq:
        z('</g>')
    z.guardar()
    return _a(n)


def corona(n="corona"):
    """Corona dorada genérica (500×420): aro con piedras de colores y cinco puntas con perlas. No reproduce ninguna corona real."""
    z = Lz(n, 500, 420, **SALA)
    oro = z.lin((60, 0), (440, 0), [(0, "#8a5a10"), (0.3, "#ffe08a"), (0.55, "#e0a830"), (1, "#6a4008")])
    d = "M60 360 L60 160 L130 250 L190 90 L250 230 L310 90 L370 250 L440 160 L440 360 Z"
    z(f'<ellipse cx="250" cy="380" rx="200" ry="26" fill="#000" opacity="0.3"/>', f'<path d="{d}" fill="{oro}" stroke="#6a4008" stroke-width="4"/>',
      f'<rect x="55" y="300" width="390" height="70" rx="14" fill="{oro}" stroke="#6a4008" stroke-width="4"/>')
    for x, c in ((120, "#c0182a"), (190, "#1a6ad8"), (250, "#1a9a4a"), (310, "#1a6ad8"), (380, "#c0182a")):
        z(f'<ellipse cx="{x}" cy="335" rx="20" ry="16" fill="{c}"/>', f'<circle cx="{x - 6}" cy="329" r="5" fill="#ffffff" opacity="0.7"/>')
    for x, y in ((60, 160), (190, 90), (310, 90), (440, 160)):
        z(f'<circle cx="{x}" cy="{y - 12}" r="16" fill="{z.rad((x - 5, y - 18), 18, [(0, "#ffffff"), (1, "#d8d0c0")])}"/>')
    z(f'<path d="M80 200 L120 260" stroke="#fff6c8" stroke-width="6" opacity="0.5"/>')
    z.guardar()
    return _a(n)


def molde(n="molde"):
    """Fundición (900×900; suelo a y≈870): un cazo inclinado vierte bronce al rojo en el molde de la campana, enterrado en un foso."""
    z = Lz(n, 900, 900, **dict(luz=(0.3, -0.9), rim="#ffb15e"))
    z(f'<ellipse cx="520" cy="830" rx="360" ry="60" fill="#1a1008"/>',
      f'<path d="M260 840 Q300 520 520 470 Q740 520 780 840 Z" fill="{z.lin((260, 0), (780, 0), [(0, "#2a1a10"), (0.4, "#5a3a22"), (1, "#1a1008")])}"/>',
      f'<ellipse cx="520" cy="478" rx="56" ry="18" fill="#ff8a1a"/>',
      f'<ellipse cx="520" cy="478" rx="120" ry="60" fill="{z.rad((520, 478), 130, [(0, "#ffb050", 0.8), (1, "#ff6a00", 0)])}"/>')
    # chorro
    z(f'<path d="M330 250 Q470 270 505 470 L535 470 Q500 250 340 225 Z" fill="{z.lin((0, 230), (0, 470), [(0, "#fff0a0"), (0.4, "#ffb030"), (1, "#ff6a00")])}"/>')
    # cazo
    hierro = mat("#3a3a40", "#6a6a74", "#16161a")
    z(f'<g transform="rotate(28 230 200)"><path d="M90 130 L370 130 L340 300 Q230 330 120 300 Z" fill="{z.lin((90, 0), (370, 0), [(0, hierro["l"]), (0.5, hierro["b"]), (1, hierro["s"])])}"/>'
      f'<ellipse cx="230" cy="130" rx="140" ry="26" fill="#ff9a2a"/><ellipse cx="230" cy="130" rx="100" ry="16" fill="#ffe08a"/></g>',
      f'<path d="M20 120 L120 180" stroke="#3a3a40" stroke-width="18" stroke-linecap="round"/>')
    r = random.Random(4)
    for _ in range(30):
        x, y = r.uniform(380, 680), r.uniform(330, 470)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(2, 5))}" fill="#ffd060" opacity="{r.uniform(0.5, 1):.2f}"/>')
    z.guardar()
    return _a(n)


FUNDIDOR = _pj(nombre="fund", peinado="corto", pelo="#2a1a10", barba="#2a1a10", top=mat("#6a4a2a", "#9a7048", "#3a2614"), prenda="chaqueta",
               pant=mat("#3a3a40"), edad=40, piel=PIEL4)


def bg_campanario(L, sem=1420):
    """Campanario por dentro de noche: muros de piedra cálidos a la luz de un farol, dos arcos apuntados con la ciudad
    lejana y el cielo, vigas de madera y suelo de tablas a y≈1450."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#2a2018"), (0.6, "#4a3a2a"), (1, "#1a120c"))))
    for yy in range(0, 1460, 70):
        off = (yy // 70 % 2) * 60
        for xx in range(-60 + off, w + 60, 120):
            c = r.choice(["#6a5440", "#7a6248", "#5a4634", "#86704e"])
            L.add(f'<rect x="{xx + 3}" y="{yy + 3}" width="114" height="64" rx="6" fill="{c}" opacity="0.85"/>')
    for x in (300, 780):
        L.add(f'<path d="M{x - 150} 1150 L{x - 150} 600 Q{x - 150} 400 {x} 360 Q{x + 150} 400 {x + 150} 600 L{x + 150} 1150 Z" fill="{L.lg((0, "#06081a"), (0.6, "#1a2a5a"), (1, "#3a3a6a"))}"/>')
        for _ in range(25):
            L.add(f'<circle cx="{x + r.uniform(-140, 140):.0f}" cy="{r.uniform(420, 900):.0f}" r="{r.uniform(0.8, 2.4):.1f}" fill="#ffffff" opacity="{r.uniform(0.3, 0.9):.2f}"/>')
        for k in range(9):
            bx = x - 150 + k * 34
            bh = r.uniform(60, 180)
            L.add(f'<rect x="{bx}" y="{1150 - bh:.0f}" width="30" height="{bh:.0f}" fill="#101428"/>')
            for _ in range(3):
                L.add(f'<rect x="{bx + r.uniform(4, 22):.0f}" y="{1150 - r.uniform(10, bh - 10):.0f}" width="4" height="5" fill="#ffcf7a" opacity="0.8"/>')
        L.add(f'<path d="M{x - 150} 1150 L{x - 150} 600 Q{x - 150} 400 {x} 360 Q{x + 150} 400 {x + 150} 600 L{x + 150} 1150" stroke="#b89a6a" stroke-width="18" fill="none"/>')
        L.add(f'<path d="M{x} 380 L{x} 1150" stroke="#b89a6a" stroke-width="12"/>')
    # vigas
    for y in (300, 1220):
        L.add(f'<rect x="-20" y="{y}" width="1120" height="60" fill="{L.lg((0, "#7a5230"), (1, "#3a2414"))}"/>')
    for x in (60, 540, 1020):
        L.add(f'<rect x="{x - 30}" y="300" width="60" height="1160" fill="{L.lg((0, "#6a4628"), (1, "#2a1a0c"), x2=1, y2=0)}"/>')
    L.add(L.rect(L.lg((0, "#5a3e24"), (1, "#1a1008")), y=1450, h=h - 1450))
    for y in range(1460, h, 46):
        L.add(f'<path d="M0 {y} L{w} {y}" stroke="#2a1a0c" stroke-width="4" opacity="0.6"/>')
    L.add(L.brillo(540, 700, 520, 560, "#ffcf8a", 0.35))
    L.add(L.oscuridad(540, 900, 900, 1300, "#07090f", 0.6, 0.0, 0.3))
    return {}


# =========================================================================== generar
def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # piezas y fondos de los bancos del 2026-12-09 (cargados por ruta)
    B_F = _carga("ilus_1209f", "lotes/2026-12-09-banco-f/generadores/ilus_1209f.py")
    B_H = _carga("ilus_1209h", "lotes/2026-12-09-banco-h/generadores/ilus_1209h.py")
    B_E = _carga("ilus_1209e", "lotes/2026-12-09-banco-e/generadores/ilus_1209e.py")
    B_L = _carga("ilus_1209l", "lotes/2026-12-09-banco-l/generadores/ilus_1209l.py")
    ilus.OUT = dirsvg
    B_F.planeta("venus", "#fff0c8", "#e8c888", "#8a6a30", 32, bandas=True)
    B_L.elefante("elefante_a", 0)
    # 01
    estrella("estrella_a", k=1.0)
    estrella("estrella_b", k=0.55, dx=14, dy=-10, rot=8, nucleo=0.7)
    estrella("estrella_c", k=0.8, dx=-12, dy=8, rot=-6, nucleo=0.9)
    estrella("estrella_roja", "#ff4a3a", k=0.9, dx=8, dy=4, rot=4)
    estrella("estrella_verde", "#3aff8a", k=0.7, dx=-8, dy=-6, rot=-4)
    estrella("estrella_azul", "#4a8aff", k=1.0, dx=4, dy=-8)
    disco_puntos("disco_puntos_a", 1, 0.0)
    disco_puntos("disco_puntos_b", 2, 7.0)
    disco_puntos("disco_puntos_c", 3, 7.0)
    for i, f in enumerate((0.0, 1.1, 2.2)):
        aire_capas(f"aire_capas_{'abc'[i]}", f)
    T25.p_mira_arriba("observadora", OBSERVADORA, ang=28, luz=NOCHE)
    _a(busto("cara_observadora", OBSERVADORA, "sorpresa", ang=-10, luz=NOCHE))
    # 02
    jirafa("jirafa"); jirafa("jirafa_come", ang=14); jirafa("jirafa_rx", rx=True)
    for k in range(1, 8):
        jirafa(f"jirafa_v{k}", rx=True, vertebra=k)
    vertebra("vertebra_jirafa"); vertebra("vertebra_humana", escala=0.075)
    cuello_rx("cuello_rx"); cuello_rx("cuello_rx_luz", luz=True)
    acacia(); perezoso("perezoso_a", 0); perezoso("perezoso_b", 10)
    # 03
    torre("torre_isabel"); torre("torre_isabel_noche", noche=True); torre("torre_corte", corte=True)
    campana_bb("campana_bb"); campana_bb("campana_bb_grieta", 1); campana_bb("campana_rota", 2)
    martillo(); martillo("martillo_izq", izq=True); corona(); molde()
    T25.p_de_pie("fundidor", FUNDIDOR, 1, "concentrada", 0, luz=dict(luz=(0.3, -0.9), rim="#ffb15e"))
    fondos = ((bg_rayosx, "bg_rayosx"), (bg_campanario, "bg_campanario"),
              (B_F.bg_andes_noche, "bg_andes_noche"), (B_H.bg_campo_noche, "bg_campo_noche"),
              (B_E.bg_espacio_hondo, "bg_espacio_hondo"), (B_L.bg_sabana, "bg_sabana"))
    for i, (f, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 10100 + i * 13)
        f(L)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
