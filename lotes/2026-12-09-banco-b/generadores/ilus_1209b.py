"""Ilustraciones del banco 2026-12-09-banco-b (Jorge con el agente), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el del vídeo largo y los lotes 25-11..03-12)
y añade solo las piezas nuevas: 01 las piedras que se mueven solas · 02 las naranjas verdes maduras · 03 el Sol que adelgaza.
Uso: python3 ilus_1209b.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_escenarios import linea_ruido, suave as suave_l, mezcla  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL4, mix  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T03 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T03)
T25 = T03.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
CALIDA = dict(luz=(-0.6, -0.8), rim="#ffcf8a")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _blob(cx, cy, rx, ry, r, n=11, irr=0.16, plano_abajo=0.0):
    """Contorno cerrado irregular y suave (piedras, placas de hielo)."""
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        f = 1 + r.uniform(-irr, irr)
        y = cy + math.sin(a) * ry * f
        if plano_abajo and math.sin(a) > 0.3:
            y = min(y, cy + ry * (1 - plano_abajo * 0.5))
        pts.append((cx + math.cos(a) * rx * f, y))
    return suave_l(pts, cerrado=True)


# =========================================================================== 01 · las piedras que se mueven solas
def piedra(n="piedra_a", sem=1, w=620, h=440, base="#5e5248", luz_c="#a39482", som="#2a221c"):
    """Piedra de dolomita oscura de la playa: volumen, facetas, vetas, luz de borde y sombra de contacto."""
    r = random.Random(sem)
    z = Lz(n, w, h, **SOL)
    cx, cy = w / 2, h * 0.52
    sombra_suelo(z, cx + 30, h - 38, w * 0.44, h * 0.09, op=0.5)
    d = _blob(cx, cy, w * 0.4, h * 0.36, r, 12, 0.14, plano_abajo=0.4)
    cl = z.clip(d)
    z(f'<path d="{d}" fill="{z.lin((cx - 200, cy - 180), (cx + 200, cy + 180), [(0, luz_c), (0.45, base), (1, som)])}"/>',
      f'<g clip-path="{cl}">')
    for k in range(5):   # facetas
        x0 = cx + r.uniform(-200, 120)
        y0 = cy + r.uniform(-150, 60)
        z(f'<path d="M{F(x0)} {F(y0)} l{F(r.uniform(60, 160))} {F(r.uniform(-40, 40))} l{F(r.uniform(-30, 40))} {F(r.uniform(60, 140))} l{F(r.uniform(-160, -60))} {F(r.uniform(-20, 30))} Z" '
          f'fill="{r.choice([luz_c, base, som])}" opacity="{r.uniform(0.12, 0.28):.2f}"/>')
    for k in range(7):   # vetas claras
        x0 = cx + r.uniform(-220, 200)
        y0 = cy + r.uniform(-140, 130)
        z(f'<path d="M{F(x0)} {F(y0)} q{F(r.uniform(20, 60))} {F(r.uniform(-20, 20))} {F(r.uniform(60, 140))} {F(r.uniform(-10, 30))}" stroke="#d8cbb8" '
          f'stroke-width="{r.uniform(1.5, 4):.1f}" fill="none" opacity="{r.uniform(0.25, 0.5):.2f}"/>')
    for k in range(60):  # picado
        z(f'<circle cx="{F(cx + r.uniform(-240, 240))}" cy="{F(cy + r.uniform(-160, 160))}" r="{r.uniform(1.5, 4):.1f}" fill="{r.choice(["#1a1410", "#c8b8a0"])}" opacity="0.35"/>')
    z(f'<ellipse cx="{F(cx - w * 0.12)}" cy="{F(cy - h * 0.18)}" rx="{F(w * 0.18)}" ry="{F(h * 0.09)}" fill="#ffffff" opacity="0.18"/>',
      f'<path d="{d}" fill="{z.lin((cx, cy - h * 0.4), (cx, cy + h * 0.4), [(0, "#000", 0), (0.7, "#000", 0.05), (1, "#000", 0.45)])}"/>', '</g>',
      f'<path d="{d}" fill="none" stroke="{z.rim}" stroke-width="5" opacity="0.35" stroke-dasharray="0 {F(w * 0.9)} {F(w * 0.8)} 4000"/>')
    z.guardar()
    return _a(n)


def gps_caja(n="gps_caja"):
    """Cajita GPS atornillada a la piedra: carcasa gris, antena corta y luz verde."""
    w, h = 300, 300
    z = Lz(n, w, h, **SOL)
    z(f'<rect x="60" y="120" width="180" height="140" rx="18" fill="{z.lin((60, 120), (240, 260), [(0, "#d8dde2"), (0.5, "#9aa3ab"), (1, "#4f565d")])}"/>',
      '<rect x="72" y="132" width="156" height="30" rx="8" fill="#ffffff" opacity="0.25"/>',
      '<rect x="90" y="185" width="80" height="44" rx="6" fill="#1d2228"/><circle cx="200" cy="205" r="13" fill="#5dff8a"/>',
      f'<circle cx="200" cy="205" r="30" fill="{z.rad((200, 205), 30, [(0, "#5dff8a", 0.7), (1, "#5dff8a", 0)])}"/>',
      '<path d="M150 120 L150 40" stroke="#2a2f35" stroke-width="12" stroke-linecap="round"/><circle cx="150" cy="36" r="13" fill="#e04a3a"/>',
      '<rect x="60" y="120" width="180" height="140" rx="18" fill="none" stroke="#ffffff" stroke-width="3" opacity="0.4"/>')
    z.guardar()
    return _a(n)


def placa_hielo(n="placa_hielo", sem=3, w=760, h=380):
    """Placa de hielo finísimo (vista en perspectiva, casi transparente) con brillos y grietas."""
    r = random.Random(sem)
    z = Lz(n, w, h, **FRIO)
    cx, cy = w / 2, h / 2
    d = _blob(cx, cy, w * 0.46, h * 0.4, r, 9, 0.18)
    cl = z.clip(d)
    z(f'<path d="{d}" fill="{z.lin((0, 0), (w, h), [(0, "#f4fdff", 0.75), (0.5, "#bfe8f8", 0.45), (1, "#7ac0e0", 0.6)])}"/>', f'<g clip-path="{cl}">')
    for k in range(5):
        x0, y0 = cx + r.uniform(-280, 200), cy + r.uniform(-120, 100)
        z(f'<path d="M{F(x0)} {F(y0)} l{F(r.uniform(60, 180))} {F(r.uniform(-50, 50))} l{F(r.uniform(30, 90))} {F(r.uniform(-30, 30))}" stroke="#ffffff" stroke-width="{r.uniform(1.5, 3):.1f}" fill="none" opacity="0.7"/>')
    z(f'<path d="M{F(cx - 260)} {F(cy - 60)} L{F(cx + 120)} {F(cy - 120)}" stroke="#ffffff" stroke-width="18" opacity="0.35" stroke-linecap="round"/>',
      f'<path d="M{F(cx - 160)} {F(cy + 10)} L{F(cx + 60)} {F(cy - 30)}" stroke="#ffffff" stroke-width="8" opacity="0.4" stroke-linecap="round"/>', '</g>',
      f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.9"/>',
      f'<path d="{d}" fill="none" stroke="#3a90c0" stroke-width="2" opacity="0.6" transform="translate(0 6)"/>')
    for k in range(4):
        x, y = cx + r.uniform(-250, 250), cy + r.uniform(-100, 80)
        z(f'<path d="M{F(x - 14)} {F(y)} L{F(x + 14)} {F(y)} M{F(x)} {F(y - 14)} L{F(x)} {F(y + 14)}" stroke="#ffffff" stroke-width="3" opacity="0.9"/>')
    z.guardar(textura=False)
    return _a(n)


def corte_hielo(n="corte_hielo"):
    """Corte del suelo de la playa: barro agrietado abajo, unos centímetros de agua y una lámina de hielo finísima arriba;
    una piedra apoyada en el barro y la placa de hielo empujándola por un lado."""
    w, h = 1000, 760
    z = Lz(n, w, h, **SOL)
    r = random.Random(9)
    yb, ya, yh = 520, 400, 380   # barro, agua, hielo (de abajo arriba)
    z(f'<rect x="0" y="{yb}" width="{w}" height="{h - yb}" fill="{z.lin((0, yb), (0, h), [(0, "#c9b28c"), (0.3, "#a88c64"), (1, "#5a4630")])}"/>')
    for k in range(9):
        x = r.uniform(30, w - 30)
        z(f'<path d="M{F(x)} {yb} l{F(r.uniform(-14, 14))} {F(r.uniform(40, 90))} l{F(r.uniform(-10, 10))} {F(r.uniform(20, 60))}" stroke="#4a3622" stroke-width="3" fill="none" opacity="0.6"/>')
    for k in range(40):
        z(f'<circle cx="{F(r.uniform(0, w))}" cy="{F(r.uniform(yb + 20, h))}" r="{r.uniform(2, 6):.1f}" fill="#3a2a18" opacity="0.25"/>')
    z(f'<rect x="0" y="{ya}" width="{w}" height="{yb - ya}" fill="{z.lin((0, ya), (0, yb), [(0, "#7cc4e8", 0.75), (1, "#3a86b8", 0.85)])}"/>',
      f'<path d="M0 {ya + 30} Q250 {ya + 22} 500 {ya + 32} T1000 {ya + 28}" stroke="#ffffff" stroke-width="3" opacity="0.35" fill="none"/>')
    # piedra (la mitad de abajo metida en el agua)
    d = "M560 520 C540 430 560 300 640 250 C720 205 830 220 880 290 C930 360 930 460 900 520 Z"
    z(f'<path d="{d}" fill="{z.lin((560, 240), (920, 520), [(0, "#a39482"), (0.45, "#5e5248"), (1, "#2a221c")])}"/>',
      f'<path d="M600 300 Q680 250 780 262" stroke="#ffffff" stroke-width="10" opacity="0.25" fill="none" stroke-linecap="round"/>',
      f'<rect x="555" y="{ya}" width="380" height="{yb - ya}" fill="#3a86b8" opacity="0.35"/>')
    # lámina de hielo: va hasta la piedra y la empuja
    z(f'<rect x="0" y="{yh}" width="562" height="{ya - yh}" fill="{z.lin((0, yh), (0, ya), [(0, "#ffffff", 0.95), (1, "#bfe8f8", 0.9)])}"/>',
      f'<path d="M0 {yh} L562 {yh}" stroke="#ffffff" stroke-width="4"/>',
      f'<path d="M935 {yh} L1000 {yh} L1000 {ya} L935 {ya} Z" fill="#e8f8ff" opacity="0.9"/>')
    for x in (120, 260, 410):
        z(f'<path d="M{x} {yh + 2} l8 {ya - yh - 4}" stroke="#7ac0e0" stroke-width="2" opacity="0.7"/>')
    z.guardar()
    return _a(n)


def remolino(n="remolino_polvo"):
    """Remolino de polvo (dust devil): embudo de arena translúcido, más ancho arriba."""
    w, h = 520, 1000
    z = Lz(n, w, h, **CALIDA)
    r = random.Random(4)
    z(f'<path d="M260 960 C230 800 120 500 40 80 L480 80 C400 500 290 800 260 960 Z" fill="{z.lin((0, 80), (0, 960), [(0, "#e8cfa0", 0.25), (0.6, "#c8a070", 0.55), (1, "#a07848", 0.8)])}"/>')
    for k in range(16):
        y = 120 + k * 52
        half = 220 * (1 - (y - 80) / 900) ** 0.9 + 14
        z(f'<path d="M{F(260 - half)} {F(y)} Q260 {F(y + 26)} {F(260 + half)} {F(y - 8)}" stroke="{r.choice(["#fff0d0", "#a07848"])}" stroke-width="{r.uniform(3, 8):.1f}" fill="none" opacity="{r.uniform(0.3, 0.6):.2f}"/>')
    for k in range(50):
        y = r.uniform(100, 940)
        half = 220 * (1 - (y - 80) / 900) ** 0.9 + 30
        z(f'<circle cx="{F(260 + r.uniform(-half, half))}" cy="{F(y)}" r="{r.uniform(2, 6):.1f}" fill="#8a6440" opacity="0.6"/>')
    z(f'<ellipse cx="260" cy="960" rx="120" ry="24" fill="#a07848" opacity="0.5"/>')
    z.guardar()
    return _a(n)


def mancha_algas(n="mancha_algas"):
    """Película verdosa y resbaladiza de algas sobre el barro, con brillos húmedos."""
    w, h = 700, 300
    z = Lz(n, w, h, **SOL)
    r = random.Random(6)
    d = _blob(350, 150, 320, 110, r, 10, 0.2)
    z(f'<path d="{d}" fill="{z.rad((300, 130), 340, [(0, "#9ad04a", 0.85), (0.6, "#5a9a30", 0.75), (1, "#2a5a20", 0.6)])}"/>')
    for k in range(10):
        x, y = r.uniform(120, 580), r.uniform(80, 220)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(20, 60))}" ry="{F(r.uniform(5, 12))}" fill="#ffffff" opacity="{r.uniform(0.25, 0.55):.2f}"/>')
    z(f'<path d="{d}" fill="none" stroke="#d8ff9a" stroke-width="4" opacity="0.6"/>')
    z.guardar(textura=False)
    return _a(n)


def huracan(n="huracan"):
    """Nube de huracán vista desde arriba: espiral de nubes con ojo."""
    w = h = 800
    z = Lz(n, w, h, **SOL)
    z(f'<circle cx="400" cy="400" r="380" fill="{z.rad((400, 400), 380, [(0, "#ffffff", 0.0), (0.12, "#ffffff", 0.9), (0.7, "#d8e4ee", 0.85), (1, "#9ab0c4", 0)])}"/>')
    for k in range(4):
        a0 = k * math.pi / 2
        pts = []
        for i in range(30):
            t = i / 29
            a = a0 + t * 3.2
            rr = 40 + t * 340
            pts.append(f"{F(400 + math.cos(a) * rr)} {F(400 + math.sin(a) * rr)}")
        z(f'<path d="M{" L".join(pts)}" stroke="#7a90a8" stroke-width="26" fill="none" opacity="0.45" stroke-linecap="round"/>',
          f'<path d="M{" L".join(pts)}" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.8" stroke-linecap="round" transform="translate(-6 -6)"/>')
    z(f'<circle cx="400" cy="400" r="34" fill="#3a5a7a"/>')
    z.guardar(textura=False)
    return _a(n)


def bg_racetrack(L, modo="dia", sem=1209):
    """La playa del Racetrack (Valle de la Muerte): montañas oscuras alrededor, el islote Grandstand y un lago seco
    llano como una mesa, cuarteado en polígonos que se ven en perspectiva. modo: dia | noche (agua helada) | alba."""
    w, h = L.w, L.h
    r = random.Random(sem)
    yhz = 900
    cielo = {"dia": [(0, "#2a78c8"), (0.6, "#7ab8e6"), (1, "#dcecf4")],
             "noche": [(0, "#03061a"), (0.6, "#0e1c44"), (1, "#24385e")],
             "alba": [(0, "#2a2a6a"), (0.45, "#8a5a8a"), (0.75, "#f0906a"), (1, "#ffd89a")]}[modo]
    L.add(L.rect(L.lg(*cielo), h=yhz + 20))
    if modo == "noche":
        for k in range(160):
            L.add(f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, yhz - 120):.0f}" r="{r.uniform(0.8, 2.6):.1f}" fill="#ffffff" opacity="{r.uniform(0.3, 1):.2f}"/>')
        L.add(L.brillo(820, 300, 120, 120, "#dfe8ff", 0.6), '<circle cx="820" cy="300" r="42" fill="#f4f6ff"/>')
    elif modo == "alba":
        L.add(L.luz(260, yhz - 120, 900, 600, "#ffd890", 0.7), L.brillo(260, yhz - 140, 200, 200, "#fff4d0", 0.95),
              '<circle cx="260" cy="760" r="70" fill="#fffbe8"/>')
    else:
        L.add(L.luz(800, 220, 800, 600, "#fff4c8", 0.5), L.brillo(800, 220, 140, 140, "#ffffff", 0.9), '<circle cx="800" cy="220" r="46" fill="#fffef4"/>')
        for k in range(3):
            L.add(IE._nube(L, r.uniform(0, w), r.uniform(300, 600), r.uniform(0.35, 0.6), r, "#ffffff", "#d8ecf8", 0.7))
    # montañas en capas (lejos claras y azuladas, cerca oscuras)
    capas = {"dia": ["#9aa8c0", "#7a7488", "#5a4c50", "#3e3234"], "noche": ["#1e2a48", "#18203a", "#121830", "#0c1022"],
             "alba": ["#a07a98", "#7a5878", "#58405a", "#3a2a3e"]}[modo]
    for i, c in enumerate(capas):
        y0 = yhz - 330 + i * 80
        pts = linea_ruido(r, -60, y0 + r.uniform(-30, 30), w + 60, y0 + r.uniform(-30, 30), 9, 90 - i * 10, 0.6)
        d = suave_l(pts, cerrado=False) + f" L{w + 60} {yhz + 10} L-60 {yhz + 10} Z"
        luzc = {"dia": "#ffe8c8", "noche": "#4a5a8a", "alba": "#ffb080"}[modo]
        L.add(f'<path d="{d}" fill="{L.lg((0, mezcla(c, luzc, 0.25)), (0.4, c), (1, mezcla(c, "#000000", 0.25)))}"/>')
        L.add(f'<path d="{suave_l(pts, cerrado=False)}" stroke="{luzc}" stroke-width="2" opacity="0.4" fill="none"/>')
        for _ in range(6):   # barrancos
            x = r.uniform(0, w)
            L.add(f'<path d="M{x:.0f} {y0 + 30:.0f} l{r.uniform(-30, 30):.0f} {r.uniform(60, 140):.0f}" stroke="{mezcla(c, "#000000", 0.3)}" stroke-width="3" opacity="0.5"/>')
        L.add(L.bruma(y0 + 90, 120, {"dia": "#e8eef4", "noche": "#2a3a60", "alba": "#ffc8a0"}[modo], 0.35))
    # islote oscuro (Grandstand) en medio de la playa
    gx = 760
    L.add(f'<path d="M{gx - 120} {yhz + 6} Q{gx - 90} {yhz - 70} {gx - 30} {yhz - 84} Q{gx + 40} {yhz - 96} {gx + 80} {yhz - 50} Q{gx + 120} {yhz - 20} {gx + 140} {yhz + 6} Z" '
          f'fill="{ {"dia": "#3a3030", "noche": "#0a0c18", "alba": "#2a1e28"}[modo] }"/>')
    # la playa: barro claro cuarteado en polígonos (en perspectiva)
    suelo = {"dia": [(0, "#e4d8c0"), (0.4, "#d6c6a6"), (1, "#bca886")], "noche": [(0, "#5a6680"), (1, "#2a3448")],
             "alba": [(0, "#f0d0a8"), (0.5, "#d6b490"), (1, "#a8886c")]}[modo]
    L.add(L.rect(L.lg(*suelo), y=yhz, h=h - yhz))
    grieta = {"dia": "#8a7658", "noche": "#1a2234", "alba": "#8a6a50"}[modo]
    luzg = {"dia": "#fff8e8", "noche": "#8a9ac0", "alba": "#ffe8c8"}[modo]

    def proy(u, v):   # u en [-1.6, 1.6] (a lo ancho), v en [0, 1] (de lejos a cerca)
        y = yhz + (h - yhz) * v ** 1.9
        x = 540 + u * (300 + 900 * v ** 1.9)
        return x, y
    nu, nv = 14, 13
    G = [[(u + r.uniform(-0.35, 0.35) / nu * 3.2, v + r.uniform(-0.3, 0.3) / nv) for u in [-1.6 + 3.2 * i / nu for i in range(nu + 1)]]
         for v in [j / nv for j in range(nv + 1)]]
    for j in range(nv + 1):
        G[j][0] = (-1.6, G[j][0][1]); G[j][-1] = (1.6, G[j][-1][1])
    for i in range(nu + 1):
        G[0][i] = (G[0][i][0], 0.0); G[-1][i] = (G[-1][i][0], 1.05)
    celdas = []
    for j in range(nv):
        for i in range(nu):
            q = [proy(*G[j][i]), proy(*G[j][i + 1]), proy(*G[j + 1][i + 1]), proy(*G[j + 1][i])]
            gros = 1 + 5 * ((G[j][i][1] + G[j + 1][i][1]) / 2) ** 1.5
            dq = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in q) + " Z"
            celdas.append(f'<path d="{dq}" fill="{r.choice([luzg, "#000000"])}" fill-opacity="{r.uniform(0.03, 0.09):.2f}" stroke="{grieta}" stroke-width="{gros:.1f}" stroke-opacity="0.55" stroke-linejoin="round"/>')
            celdas.append(f'<path d="M{q[0][0]:.0f} {q[0][1] + gros:.0f} L{q[1][0]:.0f} {q[1][1] + gros:.0f}" stroke="{luzg}" stroke-width="{gros * 0.6:.1f}" opacity="0.35"/>')
    L.add("".join(celdas))
    # surcos lejanos de otras piedras
    for k in range(5):
        x0, y0 = r.uniform(80, 1000), r.uniform(yhz + 40, yhz + 260)
        L.add(f'<path d="M{x0:.0f} {y0:.0f} q{r.uniform(-120, 120):.0f} {r.uniform(10, 40):.0f} {r.uniform(-260, 260):.0f} {r.uniform(30, 90):.0f}" stroke="{grieta}" stroke-width="4" opacity="0.45" fill="none"/>')
        L.add(f'<ellipse cx="{x0:.0f}" cy="{y0:.0f}" rx="9" ry="5" fill="#3a3030"/>')
    if modo == "noche":   # agua helada encima: brillo y reflejo de la luna
        L.add(L.rect(L.lg((0, "#7aa8d8", 0.35), (1, "#a8d8f8", 0.3)), y=yhz, h=h - yhz))
        L.add(f'<path d="M820 {yhz + 10} L760 {h} L880 {h} Z" fill="{L.lg((0, "#dfe8ff", 0.0), (0.3, "#dfe8ff", 0.25), (1, "#dfe8ff", 0.05))}"/>')
    if modo == "alba":    # placas de hielo brillando
        L.add(L.rect(L.lg((0, "#ffe8c8", 0.25), (1, "#c8e8f8", 0.2)), y=yhz, h=h - yhz))
        L.add(L.luz(260, yhz + 60, 700, 260, "#fff0c0", 0.6))
    L.add(L.bruma(yhz + 10, 60, {"dia": "#f4eee0", "noche": "#4a5a80", "alba": "#ffe0c0"}[modo], 0.5))
    return {"suelo": 1350}


# =========================================================================== 02 · las naranjas verdes maduras
NAR = dict(b="#f4931c", l="#ffc65a", s="#b0520a", poro="#c8680e")
VER = dict(b="#5c9a2a", l="#b4d65a", s="#2a5212", poro="#3a6a1a")


def naranja(n="naranja", c=NAR, w=600, hoja=True, rubor=False, sem=2):
    """Naranja entera: esfera con poros, ombligo del rabito, brillo y una hoja."""
    r = random.Random(sem)
    h = w
    z = Lz(n, w, h, **SOL)
    cx, cy, R = w / 2, h * 0.54, w * 0.4
    sombra_suelo(z, cx + 20, cy + R * 0.98, R * 0.9, R * 0.14, op=0.45)
    cl = z.clip(f"M{F(cx - R)} {F(cy)} A{F(R)} {F(R)} 0 1 0 {F(cx + R)} {F(cy)} A{F(R)} {F(R)} 0 1 0 {F(cx - R)} {F(cy)} Z")
    z(f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(R)}" fill="{z.rad((cx - R * 0.35, cy - R * 0.4), R * 1.5, [(0, c["l"]), (0.45, c["b"]), (1, c["s"])])}"/>',
      f'<g clip-path="{cl}">')
    if rubor:   # zonas amarillentas (la verde madura)
        z(f'<ellipse cx="{F(cx + R * 0.35)}" cy="{F(cy + R * 0.25)}" rx="{F(R * 0.55)}" ry="{F(R * 0.45)}" fill="{z.rad((cx + R * 0.35, cy + R * 0.25), R * 0.6, [(0, "#d8c040", 0.55), (1, "#d8c040", 0)])}"/>')
    for k in range(260):
        a, rr = r.uniform(0, 2 * math.pi), R * math.sqrt(r.random())
        x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{r.uniform(1.6, 3.4):.1f}" fill="{c["poro"]}" opacity="0.45"/>')
    z(f'<ellipse cx="{F(cx - R * 0.38)}" cy="{F(cy - R * 0.42)}" rx="{F(R * 0.22)}" ry="{F(R * 0.13)}" fill="#ffffff" opacity="0.5" transform="rotate(-30 {F(cx - R * 0.38)} {F(cy - R * 0.42)})"/>',
      f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(R)}" fill="{z.rad((cx - R * 0.3, cy - R * 0.3), R * 1.4, [(0, "#000", 0), (0.7, "#000", 0.05), (1, "#000", 0.35)])}"/>', '</g>',
      f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(R)}" fill="none" stroke="{z.rim}" stroke-width="5" opacity="0.4" stroke-dasharray="0 {F(R * 3.6)} {F(R * 1.8)} 4000"/>')
    # rabito y hoja
    z(f'<ellipse cx="{F(cx + 6)}" cy="{F(cy - R + 10)}" rx="16" ry="9" fill="#5a4a1a"/><path d="M{F(cx + 6)} {F(cy - R + 8)} q4 -26 16 -36" stroke="#4a5a1a" stroke-width="9" fill="none" stroke-linecap="round"/>')
    if hoja:
        hx, hy = cx + 30, cy - R - 26
        z(f'<path d="M{F(hx)} {F(hy)} C{F(hx + 60)} {F(hy - 90)} {F(hx + 170)} {F(hy - 90)} {F(hx + 210)} {F(hy - 40)} C{F(hx + 160)} {F(hy + 10)} {F(hx + 60)} {F(hy + 20)} {F(hx)} {F(hy)} Z" '
          f'fill="{z.lin((hx, hy - 90), (hx + 200, hy + 10), [(0, "#6ab040"), (0.5, "#2f7a24"), (1, "#16461a")])}"/>',
          f'<path d="M{F(hx)} {F(hy)} Q{F(hx + 110)} {F(hy - 50)} {F(hx + 205)} {F(hy - 40)}" stroke="#b8e080" stroke-width="4" fill="none" opacity="0.7"/>')
    z.guardar()
    return _a(n)


def naranja_corte(n="naranja_corte", c=NAR, w=640):
    """Media naranja vista de frente: cáscara (del color pedido), parte blanca y gajos jugosos naranjas."""
    r = random.Random(5)
    h = w
    z = Lz(n, w, h, **SOL)
    cx, cy, R = w / 2, h / 2, w * 0.44
    sombra_suelo(z, cx + 20, cy + R * 0.96, R * 0.9, R * 0.12, op=0.4)
    z(f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(R)}" fill="{z.rad((cx - R * 0.3, cy - R * 0.3), R * 1.4, [(0, c["l"]), (0.5, c["b"]), (1, c["s"])])}"/>',
      f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(R * 0.9)}" fill="#fbf1d8"/>')
    Ri = R * 0.84
    for k in range(10):
        a0, a1 = 2 * math.pi * k / 10 + 0.03, 2 * math.pi * (k + 1) / 10 - 0.03
        p0 = (cx + math.cos(a0) * Ri, cy + math.sin(a0) * Ri)
        p1 = (cx + math.cos(a1) * Ri, cy + math.sin(a1) * Ri)
        c0 = (cx + math.cos((a0 + a1) / 2) * 16, cy + math.sin((a0 + a1) / 2) * 16)
        g = z.rad((cx, cy), Ri, [(0, "#ffd27a"), (0.5, "#ffa424"), (1, "#f07a0a")])
        z(f'<path d="M{F(c0[0])} {F(c0[1])} L{F(p0[0])} {F(p0[1])} A{F(Ri)} {F(Ri)} 0 0 1 {F(p1[0])} {F(p1[1])} Z" fill="{g}"/>')
        for j in range(14):   # vesículas de jugo
            t = r.uniform(0.25, 0.92)
            a = r.uniform(a0 + 0.06, a1 - 0.06)
            x, y = cx + math.cos(a) * Ri * t, cy + math.sin(a) * Ri * t
            z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(5 + 8 * t)}" ry="{F(3 + 3 * t)}" fill="#fff0c0" opacity="0.55" transform="rotate({F(math.degrees(a))} {F(x)} {F(y)})"/>')
    z(f'<circle cx="{F(cx)}" cy="{F(cy)}" r="18" fill="#fbf1d8"/>',
      f'<ellipse cx="{F(cx - R * 0.35)}" cy="{F(cy - R * 0.35)}" rx="{F(R * 0.3)}" ry="{F(R * 0.12)}" fill="#ffffff" opacity="0.35" transform="rotate(-35 {F(cx - R * 0.35)} {F(cy - R * 0.35)})"/>')
    z.guardar()
    return _a(n)


def naranjo(n="naranjo", c=VER, w=900, h=1100, sem=7):
    """Naranjo: tronco corto, copa redonda de hojas brillantes y frutos (verdes o naranjas)."""
    r = random.Random(sem)
    z = Lz(n, w, h, **SOL)
    cx = w / 2
    sombra_suelo(z, cx, h - 30, w * 0.38, 40, op=0.4)
    z(f'<path d="M{F(cx - 40)} {h - 30} C{F(cx - 30)} {h - 200} {F(cx - 50)} {h - 330} {F(cx - 110)} {h - 430} L{F(cx - 60)} {h - 440} C{F(cx - 10)} {h - 380} {F(cx)} {h - 360} {F(cx + 10)} {h - 450} '
      f'L{F(cx + 60)} {h - 440} C{F(cx + 40)} {h - 330} {F(cx + 30)} {h - 200} {F(cx + 40)} {h - 30} Z" fill="{z.lin((cx - 60, 0), (cx + 60, 0), [(0, "#7a5a3a"), (0.5, "#5a3e26"), (1, "#2e1e12")])}"/>')
    ccy = h * 0.42
    z(f'<ellipse cx="{F(cx)}" cy="{F(ccy)}" rx="{F(w * 0.46)}" ry="{F(h * 0.36)}" fill="#1a3a16"/>')
    for k in range(110):   # racimos de hojas, de atrás (oscuro) a delante (claro)
        t = k / 110
        a, rr = r.uniform(0, 2 * math.pi), math.sqrt(r.random())
        x, y = cx + math.cos(a) * rr * w * 0.42, ccy + math.sin(a) * rr * h * 0.32
        lado = (-(x - cx) / w - (y - ccy) / h)
        col = mix("#1e4a1a", "#5aa040", max(0, min(1, 0.35 + lado + t * 0.3)))
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(34, 60))}" ry="{F(r.uniform(22, 36))}" fill="{col}" transform="rotate({F(r.uniform(-40, 40))} {F(x)} {F(y)})"/>',
          f'<ellipse cx="{F(x - 8)}" cy="{F(y - 8)}" rx="14" ry="6" fill="#d8f0a0" opacity="0.35" transform="rotate(-20 {F(x)} {F(y)})"/>')
    for k in range(16):   # frutos
        a, rr = r.uniform(0, 2 * math.pi), 0.3 + 0.65 * math.sqrt(r.random())
        x, y = cx + math.cos(a) * rr * w * 0.38, ccy + math.sin(a) * rr * h * 0.28 + 20
        R = r.uniform(30, 40)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(R)}" fill="{z.rad((x - R * 0.4, y - R * 0.4), R * 1.5, [(0, c["l"]), (0.5, c["b"]), (1, c["s"])])}"/>',
          f'<ellipse cx="{F(x - R * 0.35)}" cy="{F(y - R * 0.4)}" rx="{F(R * 0.25)}" ry="{F(R * 0.14)}" fill="#ffffff" opacity="0.5"/>')
    z(f'<ellipse cx="{F(cx)}" cy="{F(ccy)}" rx="{F(w * 0.46)}" ry="{F(h * 0.36)}" fill="{z.rad((cx - w * 0.2, ccy - h * 0.2), w * 0.7, [(0, "#000", 0), (0.6, "#000", 0.05), (1, "#000", 0.3)])}"/>')
    z.guardar()
    return _a(n)


def cascara_zoom(n="cascara_verde", verde=1.0):
    """Lupa sobre la cáscara: células con granitos verdes de clorofila (arriba) y, debajo, granitos naranjas y amarillos.
    verde=1: la clorofila domina; verde=0: se ha roto y se ven los naranjas."""
    w = h = 760
    r = random.Random(11)
    z = Lz(n, w, h, **SOL)
    cx = cy = 380
    R = 340
    cl = z.clip(f"M{cx - R} {cy} A{R} {R} 0 1 0 {cx + R} {cy} A{R} {R} 0 1 0 {cx - R} {cy} Z")
    fondo = mix("#ffb040", "#7ab040", verde * 0.85)
    z(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{fondo}"/>', f'<g clip-path="{cl}">')
    for j in range(7):
        for i in range(7):
            x = 40 + i * 115 + (57 if j % 2 else 0) + r.uniform(-8, 8)
            y = 40 + j * 110 + r.uniform(-8, 8)
            z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="54" ry="50" fill="{mix("#fff0c8", "#e0f0b0", verde)}" opacity="0.55" stroke="{mix("#c87a20", "#4a7a20", verde)}" stroke-width="5"/>')
            for k in range(7):   # pigmentos naranjas y amarillos (siempre están)
                z(f'<circle cx="{F(x + r.uniform(-34, 34))}" cy="{F(y + r.uniform(-30, 30))}" r="{r.uniform(6, 10):.1f}" fill="{r.choice(["#ff8a1a", "#ffb02a", "#ffd23f"])}"/>')
            for k in range(int(9 * verde + 0.5)):   # clorofila verde por encima
                gx, gy = x + r.uniform(-34, 34), y + r.uniform(-30, 30)
                z(f'<ellipse cx="{F(gx)}" cy="{F(gy)}" rx="13" ry="9" fill="#2f8a2a" transform="rotate({F(r.uniform(0, 180))} {F(gx)} {F(gy)})"/>'
                  f'<ellipse cx="{F(gx - 3)}" cy="{F(gy - 3)}" rx="5" ry="3" fill="#a8e07a"/>')
    z('</g>', f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((cx - 120, cy - 120), R * 1.3, [(0, "#ffffff", 0.18), (0.6, "#ffffff", 0), (1, "#000", 0.3)])}"/>',
      f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#2a2f35" stroke-width="22"/>',
      f'<circle cx="{cx}" cy="{cy}" r="{R - 10}" fill="none" stroke="#cfd6dd" stroke-width="5" opacity="0.8"/>')
    z.guardar(textura=False)
    return _a(n)


def gas_etileno(n="gas_etileno"):
    """Nube de gas suave y blanquecina (etileno) que sale en bocanadas."""
    w, h = 700, 420
    r = random.Random(12)
    z = Lz(n, w, h, **SOL)
    for k in range(14):
        x, y = r.uniform(100, 600), r.uniform(110, 310)
        R = r.uniform(60, 120)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(R)}" fill="{z.rad((x, y), R, [(0, "#e8ffd8", 0.85), (0.6, "#b8e8a0", 0.5), (1, "#b8e8a0", 0)])}"/>')
    for k in range(5):
        x, y = r.uniform(150, 550), r.uniform(150, 280)
        z(f'<path d="M{F(x)} {F(y)} q30 -30 60 0 t60 0" stroke="#6ab04a" stroke-width="7" fill="none" opacity="0.8" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def caja_naranjas(n="caja_verdes", c=VER, sem=13):
    """Caja de madera llena de naranjas (verdes o naranjas)."""
    w, h = 900, 640
    r = random.Random(sem)
    z = Lz(n, w, h, **SOL)
    sombra_suelo(z, 450, h - 30, 400, 40, op=0.45)
    for k in range(26):   # montón
        x = 140 + (k % 9) * 78 + r.uniform(-14, 14) + (30 if k >= 9 else 0)
        y = 300 - (k // 9) * 62 + r.uniform(-10, 10)
        R = r.uniform(52, 62)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(R)}" fill="{z.rad((x - R * 0.4, y - R * 0.45), R * 1.6, [(0, c["l"]), (0.5, c["b"]), (1, c["s"])])}"/>',
          f'<ellipse cx="{F(x - R * 0.35)}" cy="{F(y - R * 0.4)}" rx="{F(R * 0.25)}" ry="{F(R * 0.13)}" fill="#ffffff" opacity="0.45"/>')
    for k in range(3):   # tablas delanteras
        y = 330 + k * 90
        z(f'<rect x="80" y="{y}" width="740" height="78" rx="6" fill="{z.lin((0, y), (0, y + 78), [(0, "#d8a86a"), (0.5, "#b88448"), (1, "#7a5228")])}"/>')
        for j in range(5):
            x0 = r.uniform(100, 760)
            z(f'<path d="M{F(x0)} {y + r.uniform(15, 60):.0f} q40 -6 80 0" stroke="#6a4420" stroke-width="2" fill="none" opacity="0.5"/>')
    z('<rect x="60" y="320" width="40" height="290" rx="6" fill="#8a5a2e"/><rect x="800" y="320" width="40" height="290" rx="6" fill="#6a4420"/>')
    z.guardar()
    return _a(n)


def vaso_jugo(n="vaso_jugo"):
    """Vaso de jugo de naranja con rodaja en el borde."""
    w, h = 460, 700
    z = Lz(n, w, h, **SOL)
    sombra_suelo(z, 230, h - 30, 170, 26, op=0.4)
    z(f'<path d="M80 170 L380 170 L350 650 Q230 672 110 650 Z" fill="{z.lin((80, 0), (380, 0), [(0, "#ffffff", 0.35), (0.5, "#ffffff", 0.12), (1, "#ffffff", 0.3)])}"/>',
      f'<path d="M92 250 L368 250 L350 640 Q230 662 110 640 Z" fill="{z.lin((92, 250), (368, 650), [(0, "#ffd060"), (0.5, "#ffa424"), (1, "#e07010")])}"/>',
      '<ellipse cx="230" cy="250" rx="138" ry="18" fill="#ffd88a"/>',
      '<path d="M110 200 L130 620" stroke="#ffffff" stroke-width="12" opacity="0.5" stroke-linecap="round"/>',
      '<path d="M80 170 L380 170 L350 650 Q230 672 110 650 Z" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.7"/>',
      f'<path d="M290 170 A90 90 0 0 1 430 120 L360 175 Z" fill="#f4931c"/><path d="M300 168 A76 76 0 0 1 420 128 L360 172 Z" fill="#ffc65a"/>')
    z.guardar()
    return _a(n)


def puesto_mercado(n="puesto_mercado"):
    """Puesto de mercado tropical: toldo a rayas y mesa con montones de naranjas verdes."""
    w, h = 1000, 900
    r = random.Random(14)
    z = Lz(n, w, h, **SOL)
    sombra_suelo(z, 500, h - 30, 460, 40, op=0.45)
    z('<rect x="70" y="160" width="26" height="700" fill="#6a4a2a"/><rect x="904" y="160" width="26" height="700" fill="#5a3a20"/>')
    for k in range(8):
        x0 = 30 + k * 120
        z(f'<path d="M{x0} 100 L{x0 + 120} 100 L{x0 + 120} 250 Q{x0 + 60} 280 {x0} 250 Z" fill="{["#e04a3a", "#fff4e0"][k % 2]}"/>')
    z('<rect x="30" y="80" width="960" height="30" rx="8" fill="#b8322a"/>',
      f'<rect x="30" y="100" width="960" height="170" fill="{z.lin((0, 100), (0, 270), [(0, "#000", 0), (1, "#000", 0.15)])}"/>')
    z(f'<rect x="60" y="560" width="880" height="60" rx="8" fill="{z.lin((0, 560), (0, 620), [(0, "#c89458"), (1, "#7a5228")])}"/>',
      f'<rect x="80" y="620" width="840" height="230" fill="{z.lin((0, 620), (0, 850), [(0, "#8a5a2e"), (1, "#4a2e16")])}"/>')
    for m, mx in enumerate((250, 520, 780)):
        for k in range(16):
            fila = 0 if k < 7 else (1 if k < 12 else 2)
            idx = k - (0 if fila == 0 else (7 if fila == 1 else 12))
            n_f = (7, 5, 4)[fila]
            x = mx + (idx - (n_f - 1) / 2) * 56 + r.uniform(-5, 5)
            y = 540 - fila * 46
            c = VER if (m != 1 or k % 5) else dict(b="#9aa83a", l="#dcd870", s="#4a5a1a")
            R = 32
            z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{R}" fill="{z.rad((x - 12, y - 14), R * 1.6, [(0, c["l"]), (0.5, c["b"]), (1, c["s"])])}"/>',
              f'<ellipse cx="{F(x - 10)}" cy="{F(y - 12)}" rx="8" ry="4" fill="#ffffff" opacity="0.45"/>')
    z.guardar()
    return _a(n)


def bg_naranjal(L, modo="tropical", sem=1210):
    """Huerto de naranjos con montañas verdes. modo: tropical (día caluroso con palmeras) | noche_calida | noche_fria."""
    w, h = L.w, L.h
    r = random.Random(sem)
    yhz = 860
    cielo = {"tropical": [(0, "#3a8ad8"), (0.6, "#8ac8ee"), (1, "#f4f0d0")],
             "noche_calida": [(0, "#0a0a2a"), (0.55, "#2a1a4a"), (1, "#6a3a4a")],
             "noche_fria": [(0, "#020818"), (0.55, "#0e2448"), (1, "#3a6a98")]}[modo]
    L.add(L.rect(L.lg(*cielo), h=yhz + 40))
    if modo == "tropical":
        L.add(L.luz(780, 260, 900, 700, "#fff4c0", 0.7), L.brillo(780, 260, 190, 190, "#ffffff", 0.95), '<circle cx="780" cy="260" r="60" fill="#fffef0"/>')
        for k in range(2):
            L.add(IE._nube(L, r.uniform(0, w), r.uniform(450, 650), r.uniform(0.4, 0.6), r, "#ffffff", "#e0f0f8", 0.8))
    else:
        for k in range(140):
            L.add(f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, yhz - 150):.0f}" r="{r.uniform(0.8, 2.4):.1f}" fill="#ffffff" opacity="{r.uniform(0.3, 0.9):.2f}"/>')
        L.add(L.brillo(240, 330, 130, 130, "#e8eeff" if modo == "noche_fria" else "#ffe8c8", 0.6),
              f'<circle cx="240" cy="330" r="44" fill="{"#f4f6ff" if modo == "noche_fria" else "#fff2d8"}"/>')
    colin = {"tropical": ["#7aa86a", "#4a8a3a", "#2a6a24"], "noche_calida": ["#3a2a4a", "#2a1e38", "#1a1226"],
             "noche_fria": ["#2a3e5a", "#1c2e48", "#122036"]}[modo]
    for i, c in enumerate(colin):
        y0 = yhz - 200 + i * 90
        pts = linea_ruido(r, -60, y0 + r.uniform(-30, 30), w + 60, y0 + r.uniform(-30, 30), 8, 70 - i * 10, 0.5)
        d = suave_l(pts, cerrado=False) + f" L{w + 60} {h} L-60 {h} Z"
        L.add(f'<path d="{d}" fill="{L.lg((0, mezcla(c, "#ffffff", 0.12)), (1, mezcla(c, "#000000", 0.2)))}"/>')
        if modo == "tropical" and i == 1:   # palmeras en la cresta
            for _ in range(7):
                x = r.uniform(0, w)
                yy = y0 + 10
                s = r.uniform(0.6, 1.0)
                L.add(f'<path d="M{x:.0f} {yy:.0f} q{8 * s:.0f} {-80 * s:.0f} {-4 * s:.0f} {-160 * s:.0f}" stroke="#5a4a2a" stroke-width="{6 * s:.1f}" fill="none"/>')
                for a in range(6):
                    ang = -math.pi / 2 + (a - 2.5) * 0.55
                    L.add(f'<path d="M{x - 4 * s:.0f} {yy - 160 * s:.0f} q{math.cos(ang) * 50 * s:.0f} {math.sin(ang) * 40 * s - 10:.0f} {math.cos(ang) * 90 * s:.0f} {math.sin(ang) * 40 * s + 30 * s:.0f}" stroke="#2a6a2a" stroke-width="{9 * s:.1f}" fill="none" stroke-linecap="round"/>')
        L.add(L.bruma(y0 + 60, 100, {"tropical": "#f0f4e0", "noche_calida": "#6a3a5a", "noche_fria": "#7aa0c8"}[modo], 0.35))
    # hileras de naranjos que se acercan
    suelo_c = {"tropical": [(0, "#b8784a"), (1, "#7a4a2a")], "noche_calida": [(0, "#3a2430"), (1, "#1a1018")],
               "noche_fria": [(0, "#24324a"), (1, "#0e1626")]}[modo]
    L.add(L.rect(L.lg(*suelo_c), y=yhz + 60, h=h - yhz - 60))
    copa = {"tropical": ("#2a6a24", "#6aa84a"), "noche_calida": ("#1a1424", "#3a2a40"), "noche_fria": ("#0e1a2a", "#2a4460")}[modo]
    fruto = {"tropical": "#6aa83a", "noche_calida": "#4a6a2a", "noche_fria": "#3a5a3a"}[modo]
    for fila in range(4):
        y = yhz + 90 + fila * fila * 70 + fila * 60
        s = 0.35 + fila * 0.28
        for k in range(int(9 - fila * 1.5)):
            x = (k + 0.5 + (0.5 if fila % 2 else 0)) * (w / (9 - fila * 1.5)) + r.uniform(-20, 20)
            L.add(f'<ellipse cx="{x:.0f}" cy="{y + 6:.0f}" rx="{70 * s:.0f}" ry="{12 * s:.0f}" fill="#000000" opacity="0.25"/>',
                  f'<rect x="{x - 6 * s:.0f}" y="{y - 60 * s:.0f}" width="{12 * s:.0f}" height="{62 * s:.0f}" fill="#3a2a1a"/>',
                  f'<ellipse cx="{x:.0f}" cy="{y - 110 * s:.0f}" rx="{80 * s:.0f}" ry="{70 * s:.0f}" fill="{L.lg((0, copa[1]), (1, copa[0]))}"/>')
            for j in range(4):
                L.add(f'<circle cx="{x + r.uniform(-55, 55) * s:.0f}" cy="{y - r.uniform(70, 150) * s:.0f}" r="{8 * s:.1f}" fill="{fruto}"/>')
    if modo == "noche_fria":
        L.add(L.bruma(yhz + 200, 260, "#a8c8e8", 0.35))
    if modo == "noche_calida":
        L.add(L.rect(L.lg((0, "#ff8a4a", 0.0), (1, "#ff8a4a", 0.12))))
    if modo == "tropical":
        L.add(L.rect(L.lg((0, "#fff0c0", 0.1), (1, "#ffcf8a", 0.12))))
    return {"suelo": 1400}


# =========================================================================== 03 · el Sol que adelgaza
def bascula_sol(n="bascula_sol"):
    """Báscula de baño grande, vista un poco desde arriba: plataforma ancha y, en la cara de delante, una esfera redonda
    SIN aguja (la aguja va aparte: `aguja_bascula`, con su eje en (500, 400) de este lienzo de 1000×600)."""
    w, h = 1000, 600
    z = Lz(n, w, h, **SOL)
    sombra_suelo(z, 500, 560, 470, 40, op=0.55)
    z(f'<path d="M60 160 Q60 110 120 110 L880 110 Q940 110 940 160 L960 520 Q960 560 910 560 L90 560 Q40 560 40 520 Z" fill="{z.lin((0, 110), (0, 560), [(0, "#f4f6f8"), (0.3, "#c8ced4"), (1, "#6a7078")])}"/>',
      f'<path d="M60 160 Q60 110 120 110 L880 110 Q940 110 940 160 L944 230 L56 230 Z" fill="{z.lin((0, 110), (0, 230), [(0, "#ffffff"), (1, "#dfe4e8")])}"/>',
      '<path d="M120 130 L700 130" stroke="#ffffff" stroke-width="10" opacity="0.8" stroke-linecap="round"/>',
      '<path d="M56 232 L944 232" stroke="#8a9098" stroke-width="4" opacity="0.7"/>')
    cx, cy, R = 500, 400, 150
    z(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.lin((cx - R, cy - R), (cx + R, cy + R), [(0, "#e8ecf0"), (0.5, "#9aa2aa"), (1, "#3a4048")])}"/>',
      f'<circle cx="{cx}" cy="{cy}" r="{R - 18}" fill="#fbfaf4"/>')
    for k in range(41):
        a = math.radians(-225 + k * 270 / 40)
        l = 26 if k % 5 == 0 else 12
        z(f'<path d="M{F(cx + math.cos(a) * (R - 28))} {F(cy + math.sin(a) * (R - 28))} L{F(cx + math.cos(a) * (R - 28 - l))} {F(cy + math.sin(a) * (R - 28 - l))}" '
          f'stroke="{"#c0392b" if k > 34 else "#2a2f35"}" stroke-width="{5 if k % 5 == 0 else 2.5}"/>')
    z(f'<path d="M{cx - 100} {cy - 80} Q{cx - 20} {cy - 130} {cx + 50} {cy - 122}" stroke="#ffffff" stroke-width="12" opacity="0.6" fill="none" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def sol_grande(n="sol_grande"):
    """El Sol de cerca: esfera amarilla y naranja con granulado, bordes más oscuros, manchas suaves y halo."""
    w = h = 900
    r = random.Random(21)
    z = Lz(n, w, h, **SOL)
    cx = cy = 450
    R = 330
    z(f'<circle cx="{cx}" cy="{cy}" r="440" fill="{z.rad((cx, cy), 440, [(0.6, "#ffd060", 0.55), (0.8, "#ff9a30", 0.2), (1, "#ff7a20", 0)])}"/>')
    cl = z.clip(f"M{cx - R} {cy} A{R} {R} 0 1 0 {cx + R} {cy} A{R} {R} 0 1 0 {cx - R} {cy} Z")
    z(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((cx - 40, cy - 50), R * 1.05, [(0, "#fffbe0"), (0.45, "#ffe070"), (0.8, "#ffb030"), (1, "#e06010")])}"/>', f'<g clip-path="{cl}">')
    for k in range(420):
        a, rr = r.uniform(0, 2 * math.pi), R * math.sqrt(r.random())
        x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{r.uniform(6, 16):.1f}" fill="{r.choice(["#fff4b0", "#ff9a20"])}" opacity="{r.uniform(0.15, 0.35):.2f}"/>')
    for x, y, rr in ((cx + 110, cy - 60, 22), (cx + 140, cy - 40, 12), (cx - 150, cy + 120, 16)):
        z(f'<circle cx="{x}" cy="{y}" r="{rr * 1.8}" fill="#d07010" opacity="0.4"/><circle cx="{x}" cy="{y}" r="{rr}" fill="#8a3a08" opacity="0.6"/>')
    z('</g>', f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#fff4c0" stroke-width="6" opacity="0.6"/>')
    z.guardar(textura=False)
    return _a(n)


def aguja_bascula(n="aguja_bascula"):
    """Aguja roja de la báscula, con el eje en el centro del lienzo (para girarla con `rot`). Apunta hacia arriba."""
    w = h = 300
    z = Lz(n, w, h, **SOL)
    z('<path d="M143 150 L150 30 L157 150 Z" fill="#d62f22"/><path d="M143 150 L150 190 L157 150 Z" fill="#8a1a12"/>',
      '<circle cx="150" cy="150" r="16" fill="#2a2f35"/><circle cx="146" cy="146" r="5" fill="#8a9098"/>')
    z.guardar(textura=False)
    return _a(n)


def nucleo(n="nucleo_h", partes=(("p", 0, 0),), w=300):
    """Núcleo atómico brillante: protones rojos (p) y neutrones grises azulados (n) con luz y halo."""
    h = w
    z = Lz(n, w, h, **SOL)
    cx, cy = w / 2, h / 2
    z(f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(w * 0.48)}" fill="{z.rad((cx, cy), w * 0.48, [(0, "#fff0c0", 0.6), (0.6, "#ffb060", 0.25), (1, "#ff8a30", 0)])}"/>')
    R = w * 0.2 if len(partes) > 1 else w * 0.27
    for t, dx, dy in partes:
        x, y = cx + dx * R, cy + dy * R
        c = ("#ff6a5a", "#d62f22", "#6a0e08") if t == "p" else ("#d8e4f0", "#7a8ea8", "#2a3a50")
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(R)}" fill="{z.rad((x - R * 0.4, y - R * 0.45), R * 1.6, [(0, c[0]), (0.5, c[1]), (1, c[2])])}"/>',
          f'<ellipse cx="{F(x - R * 0.35)}" cy="{F(y - R * 0.4)}" rx="{F(R * 0.3)}" ry="{F(R * 0.17)}" fill="#ffffff" opacity="0.6"/>')
    z.guardar(textura=False)
    return _a(n)


def saturno(n="saturno"):
    """Saturno con sus anillos inclinados (la parte trasera del anillo pasa por detrás del planeta)."""
    w, h = 1000, 640
    z = Lz(n, w, h, **SOL)
    cx, cy, R = 500, 320, 200
    rot = -14

    def anillo(op_mitad):
        out = []
        for rx, ry, c, g, op in ((470, 120, "#d8c49a", 34, 0.85), (420, 106, "#a89068", 18, 0.8), (380, 96, "#e8d8b0", 22, 0.9)):
            out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{c}" stroke-width="{g}" opacity="{op}"/>')
        return f'<g transform="rotate({rot} {cx} {cy})" clip-path="{op_mitad}">' + "".join(out) + "</g>"
    arriba = z.clip(f"M0 0 L{w} 0 L{w} {cy} L0 {cy} Z")
    abajo = z.clip(f"M0 {cy} L{w} {cy} L{w} {h} L0 {h} Z")
    z(anillo(arriba))
    cl = z.clip(f"M{cx - R} {cy} A{R} {R} 0 1 0 {cx + R} {cy} A{R} {R} 0 1 0 {cx - R} {cy} Z")
    z(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((cx - 70, cy - 80), R * 1.4, [(0, "#fbecc4"), (0.55, "#d8b070"), (1, "#7a5a2e")])}"/>', f'<g clip-path="{cl}">')
    rr = random.Random(3)
    for k in range(8):
        y = cy - R + 30 + k * 48
        z(f'<path d="M{cx - R} {y} Q{cx} {y + rr.uniform(-12, 12):.0f} {cx + R} {y}" stroke="{rr.choice(["#c89a5a", "#f4e0b0"])}" stroke-width="{rr.uniform(10, 24):.0f}" fill="none" opacity="0.4" transform="rotate({rot} {cx} {cy})"/>')
    z(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.lin((cx - R, cy - R), (cx + R, cy + R), [(0, "#000", 0), (0.6, "#000", 0.05), (1, "#000010", 0.6)])}"/>', '</g>')
    z(anillo(abajo))
    z.guardar(textura=False)
    return _a(n)


def plato_vacio(n="plato_vacio"):
    """Plato de balanza vacío, dorado, colgado de tres cadenas (argolla arriba en el centro, como los platos de la biblioteca)."""
    w, h = 320, 420
    z = Lz(n, w, h, **CALIDA)
    z('<circle cx="160" cy="16" r="11" fill="none" stroke="#a8803a" stroke-width="6"/>',
      '<path d="M160 27 L30 372 M160 27 L290 372 M160 27 L160 372" stroke="#8a6a2a" stroke-width="4"/>',
      f'<path d="M10 370 L310 370 Q290 412 160 414 Q30 412 10 370 Z" fill="{z.lin((0, 370), (0, 414), [(0, "#ffe9a0"), (0.4, "#e0b04a"), (1, "#8a6420")])}"/>',
      '<ellipse cx="160" cy="370" rx="150" ry="9" fill="#fff4c8"/>')
    z.guardar(textura=False)
    return _a(n)


def bg_nucleo_sol(L, sem=1211):
    """Dentro del Sol: plasma naranja y rojo en celdas que hierven, más brillante en el centro."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#3a0a04"), (0.5, "#8a2a08"), (1, "#3a0a04"))))
    L.add(L.luz(540, 1000, 900, 900, "#ffb040", 0.9), L.luz(540, 1000, 420, 420, "#fff0b0", 0.9))
    for k in range(260):   # celdas de convección
        x, y = r.uniform(-40, w + 40), r.uniform(-40, h + 40)
        R = r.uniform(30, 80)
        dc = math.hypot(x - 540, y - 1000) / 1100
        c = mezcla("#ffe08a", "#c8400a", min(1, dc))
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R:.0f}" fill="{c}" opacity="{0.18 + 0.2 * (1 - min(1, dc)):.2f}"/>')
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R:.0f}" fill="none" stroke="#5a1404" stroke-width="3" opacity="0.25"/>')
    for k in range(40):
        x, y = r.uniform(0, w), r.uniform(0, h)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{r.uniform(-60, 60):.0f} {r.uniform(-80, -20):.0f} {r.uniform(-30, 30):.0f} {r.uniform(-160, -80):.0f}" stroke="#ffd27a" stroke-width="{r.uniform(2, 6):.1f}" fill="none" opacity="0.3" stroke-linecap="round"/>')
    L.add(L.polvo(120, 0, 0, w, h, "#fff0c0", 3, 0.8, sem=sem + 1))
    return {"suelo": 1400}


# =========================================================================== personas (de frente, sin abrigo largo)
CIENT = _pj(nombre="cient", peinado="corto", pelo="#3a2a1a", barba="#3a2a1a", top=mat("#e8ecef", "#ffffff", "#a8b0b8"), prenda="camiseta",
            manga="larga", pant=mat("#4a5a6a"), edad=45, piel=PIEL2, calzado="zapato", bota=mat("#5a3a22"))
CIENT2 = _pj(nombre="cient2", fem=True, peinado="coleta", pelo="#2a1a10", top=mat("#c8642a", "#e8904a", "#7a3410"), prenda="polar",
             pant=mat("#3a4a5a"), edad=38, piel=PIEL4, calzado="zapato", bota=mat("#4a3020"))
CHICO = _pj(nombre="chicona", peinado="rizado", pelo="#1e140c", top=mat("#2a9a8a", "#5acabb", "#145a50"), prenda="camiseta", manga="corta",
            pant=mat("#3a3f4a"), edad=26, piel=PIEL2, iris="#3a2414")
CHICA = _pj(nombre="chicasol", fem=True, peinado="melena", pelo="#4a2a14", top=mat("#e8c040", "#fbe07a", "#a07a10"), prenda="camiseta", manga="corta",
            pant=mat("#3a3f4a"), edad=30, piel=PIEL4, iris="#4a3020")


def personas():
    T25.p_de_pie("cientifico_gps", CIENT, 1, "concentrada", 0, luz=SALA)
    T25.p_de_pie("cientifica_mira", CIENT2, 0, "sorpresa", 0, luz=SALA)
    _a("cientifico_gps"); _a("cientifica_mira")
    _a(busto("cara_cient_sorpresa", CIENT2, "sorpresa", ang=-3, luz=SALA))
    _a(busto("cara_naranja_duda", CHICO, "pensativo", ang=4, luz=SOL))
    _a(busto("cara_naranja_rie", CHICO, "feliz_ojos", ang=-2, luz=SOL))
    _a(busto("cara_sol_calor", CHICA, "cerrados", ang=-8, luz=CALIDA))
    _a(busto("cara_sol_sorpresa", CHICA, "sorpresa", ang=3, luz=CALIDA))


def generar(dirsvg):
    T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # 01
    piedra("piedra_a", 1); piedra("piedra_b", 2, 560, 420, "#6a5a4c", "#b0a08a", "#2e241c"); piedra("piedra_c", 3, 640, 380, "#4e4640", "#948a7e", "#201a16")
    gps_caja(); placa_hielo("placa_hielo", 3); placa_hielo("placa_hielo_b", 8, 640, 340); corte_hielo(); remolino(); mancha_algas(); huracan()
    # 02
    naranja("naranja", NAR); naranja("naranja_verde", VER, rubor=True); naranja("naranja_verde_sola", VER, hoja=False, rubor=True, sem=4)
    naranja_corte("naranja_corte", NAR); naranja_corte("naranja_verde_corte", VER)
    naranjo("naranjo_verde", VER); naranjo("naranjo_naranja", NAR, sem=8)
    cascara_zoom("cascara_verde", 1.0); cascara_zoom("cascara_naranja", 0.0)
    gas_etileno(); caja_naranjas("caja_verdes", VER); caja_naranjas("caja_naranjas", NAR); vaso_jugo(); puesto_mercado()
    # 03
    bascula_sol(); aguja_bascula(); sol_grande(); nucleo("nucleo_h", (("p", 0, 0),))
    nucleo("nucleo_he", (("p", -0.55, -0.5), ("n", 0.55, -0.5), ("n", -0.55, 0.55), ("p", 0.55, 0.55)), 360); saturno(); plato_vacio()
    nucleo("cuatro_h", (("p", -1.05, -1.05), ("p", 1.05, -1.05), ("p", -1.05, 1.05), ("p", 1.05, 1.05)), 360)
    personas()
    fondos = ((bg_racetrack, {}, "bg_racetrack"), (bg_racetrack, {"modo": "noche"}, "bg_racetrack_noche"), (bg_racetrack, {"modo": "alba"}, "bg_racetrack_alba"),
              (bg_naranjal, {}, "bg_naranjal"), (bg_naranjal, {"modo": "noche_calida"}, "bg_naranjal_calida"), (bg_naranjal, {"modo": "noche_fria"}, "bg_naranjal_fria"),
              (bg_nucleo_sol, {}, "bg_nucleo_sol"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9400 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
