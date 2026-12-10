"""Ilustraciones del lote 2026-12-10-banco-n (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12),
algunas piezas de los bancos del 2026-12-09 y 2026-12-10 (cargadas por ruta) y añade solo las piezas nuevas:
01 los ojos rojos de las fotos · 02 el falso mapa de los sabores de la lengua · 03 «aquí hay dragones» y los monstruos de los mapas.
Todo es dibujo propio: ningún mapa, globo o foto real copiado; personas genéricas (ningún retrato); sin letras ni marcas.
Uso: python3 ilus_1210n.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
import ilus_personajes as IP  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL4, mix  # noqa: E402


def _carga(nombre, lote):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(RAIZ, "lotes", lote, "generadores", nombre + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


T03 = _carga("ilus_1203t", "2026-12-03-tarde")

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
NOCHE = dict(luz=(-0.4, -0.9), rim="#9fc4ff")
FLASH = dict(luz=(0.0, -1.0), rim="#ffffff")
VELA = dict(luz=(-0.6, -0.8), rim="#ffd8a0")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _encima(src, dst, svg):
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


def _suave(pts, k=0.5, cerrado=True):
    """Contorno suave (Catmull-Rom → Bézier) por los puntos."""
    n = len(pts)
    d = f"M{F(pts[0][0])} {F(pts[0][1])}"
    rng = range(n) if cerrado else range(n - 1)
    for i in rng:
        p0, p1, p2 = pts[i - 1] if (cerrado or i > 0) else pts[0], pts[i], pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (cerrado or i + 2 < n) else pts[n - 1]
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 3, p1[1] + (p2[1] - p0[1]) * k / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 3, p2[1] - (p3[1] - p1[1]) * k / 3)
        d += f" C{F(c1[0])} {F(c1[1])} {F(c2[0])} {F(c2[1])} {F(p2[0])} {F(p2[1])}"
    return d + (" Z" if cerrado else "")


# =========================================================================== 01 · ojos rojos
ALM = "M90 300 C230 90 770 70 910 300 C760 470 240 480 90 300 Z"   # abertura del ojo (1000×600)


def ojo_frente(n, pup=0.32, rojo=False):
    """Ojo de frente muy grande (1000×600): piel, párpados, pestañas, iris castaño. `pup`: radio de la pupila respecto al iris.
    `rojo`: la pupila brilla roja (el reflejo del flash en el fondo del ojo). Todas las versiones tienen la misma caja."""
    w, h = 1000, 600
    z = Lz(n, w, h, **FLASH)
    cx, cy, R = 500, 290, 150
    gid = f"piel{n.replace('_', '')}"
    z.defs.append(f'<radialGradient id="{gid}" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#e8b08c"/><stop offset="0.55" stop-color="#d89a76"/>'
                  f'<stop offset="0.82" stop-color="#c88a68" stop-opacity="0.85"/><stop offset="1" stop-color="#c88a68" stop-opacity="0"/></radialGradient>')
    z(f'<ellipse cx="500" cy="300" rx="500" ry="300" fill="url(#{gid})"/>',
      '<path d="M120 120 C300 -10 700 -20 880 110" stroke="#b07052" stroke-width="10" fill="none" opacity="0.45"/>',   # pliegue del párpado
      f'<path d="M80 300 C230 60 770 40 920 300" fill="{z.lin((0, 60), (0, 300), [(0, "#e0a482"), (1, "#b8785a")])}" opacity="0.8"/>')
    cl = z.clip(ALM)
    z(f'<g clip-path="{cl}">',
      f'<rect width="{w}" height="{h}" fill="{z.rad((500, 300), 420, [(0, "#ffffff"), (0.7, "#f1ece8"), (1, "#d8c4c0")])}"/>',
      '<path d="M150 300 Q240 280 300 300" stroke="#e08a8a" stroke-width="3" fill="none" opacity="0.5"/>'
      '<path d="M700 300 Q780 290 850 310" stroke="#e08a8a" stroke-width="3" fill="none" opacity="0.5"/>',
      f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((cx, cy), R, [(0, "#a8784a"), (0.45, "#7a4e2a"), (0.85, "#4e2e16"), (1, "#24140a")])}"/>')
    r = random.Random(7)
    for k in range(90):   # fibras del iris
        a = k / 90 * 2 * math.pi + r.uniform(-0.02, 0.02)
        r0, r1 = R * pup + 6, R * r.uniform(0.75, 0.97)
        z(f'<path d="M{F(cx + r0 * math.cos(a))} {F(cy + r0 * math.sin(a))} L{F(cx + r1 * math.cos(a))} {F(cy + r1 * math.sin(a))}" '
          f'stroke="{r.choice(("#c89a62", "#5a3418", "#d8aa70"))}" stroke-width="{F(r.uniform(1.5, 3.5))}" opacity="0.55"/>')
    z(f'<circle cx="{cx}" cy="{cy}" r="{R - 3}" fill="none" stroke="#1a0e06" stroke-width="8" opacity="0.7"/>')
    rp = R * pup
    if rojo:
        z(f'<circle cx="{cx}" cy="{cy}" r="{F(rp * 1.35)}" fill="{z.rad((cx, cy), rp * 1.35, [(0.6, "#ff2a1a", 0.6), (1, "#ff2a1a", 0)])}"/>',
          f'<circle cx="{cx}" cy="{cy}" r="{F(rp)}" fill="{z.rad((cx - rp * 0.15, cy - rp * 0.1), rp, [(0, "#ffd0a8"), (0.25, "#ff5a3a"), (0.7, "#d81c1c"), (1, "#7a0a10")])}"/>')
        for k in range(6):   # vasos que se transparentan en el reflejo
            a = r.uniform(0, 2 * math.pi)
            z(f'<path d="M{F(cx + rp * 0.1 * math.cos(a))} {F(cy + rp * 0.1 * math.sin(a))} Q{F(cx + rp * 0.5 * math.cos(a + 0.4))} {F(cy + rp * 0.5 * math.sin(a + 0.4))} '
              f'{F(cx + rp * 0.85 * math.cos(a))} {F(cy + rp * 0.85 * math.sin(a))}" stroke="#8a0a12" stroke-width="3" fill="none" opacity="0.6"/>')
    else:
        z(f'<circle cx="{cx}" cy="{cy}" r="{F(rp)}" fill="{z.rad((cx, cy), rp, [(0, "#08060a"), (1, "#000000")])}"/>')
    z(f'<ellipse cx="{cx - 55}" cy="{cy - 60}" rx="34" ry="24" fill="#ffffff" opacity="0.9"/>',
      f'<ellipse cx="{cx + 50}" cy="{cy + 55}" rx="12" ry="8" fill="#ffffff" opacity="0.5"/>',
      # sombra del párpado de arriba sobre el ojo
      f'<path d="M60 300 C230 80 770 60 940 300 L940 0 L60 0 Z" fill="{z.lin((0, 80), (0, 230), [(0, "#4a2418", 0.75), (1, "#4a2418", 0)])}"/>',
      '</g>')
    z('<path d="M90 300 C230 90 770 70 910 300" stroke="#4a261a" stroke-width="12" fill="none" stroke-linecap="round"/>',
      '<path d="M90 300 C240 480 760 470 910 300" stroke="#b87a62" stroke-width="7" fill="none" opacity="0.8"/>')
    for k in range(34):   # pestañas
        t = 0.06 + k / 33 * 0.88
        x = (1 - t) ** 3 * 90 + 3 * (1 - t) ** 2 * t * 230 + 3 * (1 - t) * t ** 2 * 770 + t ** 3 * 910
        y = (1 - t) ** 3 * 300 + 3 * (1 - t) ** 2 * t * 90 + 3 * (1 - t) * t ** 2 * 70 + t ** 3 * 300
        lado = (t - 0.5) * 2
        z(f'<path d="M{F(x)} {F(y)} q{F(lado * 26)} -30 {F(lado * 46 + r.uniform(-6, 6))} -{F(r.uniform(44, 62))}" stroke="#1a0e08" stroke-width="5" fill="none" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def ojo_seccion(n="ojo_seccion"):
    """Ojo cortado por la mitad, de perfil, con la córnea a la izquierda (1000×800; centro del globo en (540, 400), radio 290).
    Capas en la pared del fondo: esclerótica blanca, coroides roja llena de vasos y retina naranja. Pupila en x≈300, y 360–440."""
    w, h = 1000, 800
    z = Lz(n, w, h, **FLASH)
    cx, cy = 540, 400

    def arco(rr, a0, a1):
        p0 = (cx + rr * math.cos(math.radians(a0)), cy + rr * math.sin(math.radians(a0)))
        p1 = (cx + rr * math.cos(math.radians(a1)), cy + rr * math.sin(math.radians(a1)))
        return f"M{F(p0[0])} {F(p0[1])} A{rr} {rr} 0 1 1 {F(p1[0])} {F(p1[1])}"
    z(f'<rect x="800" y="360" width="200" height="80" rx="30" fill="{z.lin((0, 360), (0, 440), [(0, "#f6e2a8"), (0.5, "#e0b860"), (1, "#9a7228")])}"/>',   # nervio óptico
      f'<circle cx="{cx}" cy="{cy}" r="282" fill="{z.rad((480, 380), 300, [(0, "#20304a"), (0.8, "#141c30"), (1, "#0a0e1a")])}"/>',   # dentro: humor vítreo, oscuro
      f'<circle cx="{cx}" cy="{cy}" r="270" fill="{z.rad((420, 360), 300, [(0, "#bfe4ff", 0.22), (1, "#bfe4ff", 0.04)])}"/>',
      f'<path d="{arco(292, -148, 148)}" stroke="{z.lin((250, 0), (830, 0), [(0, "#e8e2da"), (1, "#ffffff")])}" stroke-width="26" fill="none"/>',   # esclerótica
      f'<path d="{arco(270, -140, 140)}" stroke="{z.lin((250, 0), (830, 0), [(0, "#8a1018"), (1, "#c8282a")])}" stroke-width="22" fill="none"/>',   # coroides
      f'<path d="{arco(254, -136, 136)}" stroke="#f08a5e" stroke-width="11" fill="none"/>')   # retina
    r = random.Random(12)
    for k in range(26):   # vasos de la coroides
        a = math.radians(r.uniform(-135, 135))
        rr = 270 + r.uniform(-6, 6)
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        da = math.radians(r.uniform(4, 9))
        x2, y2 = cx + rr * math.cos(a + da), cy + rr * math.sin(a + da)
        z(f'<path d="M{F(x)} {F(y)} Q{F((x + x2) / 2 + r.uniform(-6, 6))} {F((y + y2) / 2 + r.uniform(-6, 6))} {F(x2)} {F(y2)}" stroke="#4a0408" stroke-width="3" fill="none" opacity="0.8"/>')
    for k in range(10):   # vasos de la retina
        a = math.radians(r.uniform(-110, 110))
        x, y = cx + 252 * math.cos(a), cy + 252 * math.sin(a)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="3" fill="#c82a2a"/>')
    # cuerpo ciliar, iris (con la pupila entre y=360 y 440), cristalino y córnea
    z(f'<path d="M300 210 Q290 280 300 352 L318 352 Q306 280 322 214 Z" fill="{z.lin((0, 210), (0, 352), [(0, "#5a3a22"), (1, "#8a5a32")])}"/>',
      f'<path d="M300 590 Q290 520 300 448 L318 448 Q306 520 322 586 Z" fill="{z.lin((0, 448), (0, 590), [(0, "#8a5a32"), (1, "#5a3a22")])}"/>',
      f'<ellipse cx="352" cy="400" rx="38" ry="98" fill="{z.rad((340, 370), 110, [(0, "#ffffff", 0.75), (1, "#cfe8ff", 0.35)])}" stroke="#ffffff" stroke-width="3" opacity="0.9"/>',
      f'<path d="M296 196 Q170 400 296 604" stroke="#dff4ff" stroke-width="10" fill="none" opacity="0.85"/>',
      f'<path d="M296 196 Q170 400 296 604 Z" fill="#dff4ff" opacity="0.18"/>',
      '<path d="M250 260 Q220 330 222 380" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.7" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def capas_retina(n="capas_retina"):
    """Primer plano del fondo del ojo (1000×1000): arriba la retina (bastones y conos), una franja de pigmento
    y abajo la coroides: tejido rojo con vasos gordos llenos de glóbulos rojos."""
    w, h = 1000, 1000
    z = Lz(n, w, h, **FLASH)
    z(f'<rect width="{w}" height="420" fill="{z.lin((0, 0), (0, 420), [(0, "#2a1a3a"), (1, "#6a3a5a")])}"/>')
    r = random.Random(5)
    x = 10
    while x < w:
        cono = r.random() < 0.3
        alto = r.uniform(240, 300) if not cono else r.uniform(170, 210)
        an = 20 if not cono else 34
        col = ("#e88ab8", "#ffb8d8") if not cono else ("#f0b060", "#ffe0a0")
        y1 = 400 - alto
        z(f'<rect x="{F(x)}" y="{F(y1)}" width="{an}" height="{F(alto)}" rx="{an / 2}" fill="{z.lin((x, 0), (x + an, 0), [(0, col[0]), (0.4, col[1]), (1, col[0])])}" opacity="0.92"/>')
        x += an + r.uniform(5, 10)
    z(f'<rect y="400" width="{w}" height="60" fill="{z.lin((0, 400), (0, 460), [(0, "#4a2a16"), (1, "#2a140a")])}"/>')
    z(f'<rect y="460" width="{w}" height="540" fill="{z.lin((0, 460), (0, 1000), [(0, "#a8202a"), (0.5, "#7a1018"), (1, "#3a060a")])}"/>')
    for yv, grosor in ((560, 110), (760, 150), (930, 90)):   # vasos de la coroides
        d = f"M-20 {yv} C250 {yv - 50} 520 {yv + 60} 1020 {yv - 20}"
        z(f'<path d="{d}" stroke="#4a0408" stroke-width="{grosor + 14}" fill="none" opacity="0.7"/>',
          f'<path d="{d}" stroke="#c8242a" stroke-width="{grosor}" fill="none"/>',
          f'<path d="{d}" stroke="#ff6a5a" stroke-width="{grosor * 0.18}" fill="none" opacity="0.5" transform="translate(0 {-grosor * 0.25})"/>')
        for k in range(14):   # glóbulos rojos dentro
            t = r.uniform(0.02, 0.98)
            xx = -20 + 1040 * t
            yy = yv + (-50 * 3 * (1 - t) ** 2 * t + 60 * 3 * (1 - t) * t ** 2 - 20 * t ** 3) + r.uniform(-grosor * 0.25, grosor * 0.25)
            rr = grosor * 0.16
            z(f'<ellipse cx="{F(xx)}" cy="{F(yy)}" rx="{F(rr)}" ry="{F(rr * 0.6)}" fill="#e83a3a" stroke="#8a0a10" stroke-width="2"/>',
              f'<ellipse cx="{F(xx)}" cy="{F(yy)}" rx="{F(rr * 0.45)}" ry="{F(rr * 0.25)}" fill="#a8141a"/>')
    for k in range(40):   # capilares finos
        x0, y0 = r.uniform(0, w), r.uniform(470, 1000)
        z(f'<path d="M{F(x0)} {F(y0)} q{F(r.uniform(-60, 60))} {F(r.uniform(-40, 40))} {F(r.uniform(-90, 90))} {F(r.uniform(-30, 30))}" stroke="#e0404a" stroke-width="3" fill="none" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


AMIGA = _pj(nombre="amiga", fem=True, peinado="melena", pelo="#2a1a10", top=mat("#2a6a8a", "#4a9aba", "#143a4e"), prenda="jersey", edad=26, piel=PIEL2, iris="#3a2414")
AMIGO = _pj(nombre="amigo", peinado="corto", pelo="#141010", top=mat("#c8562a", "#e8865a", "#6a2a12"), prenda="jersey", edad=28, iris="#2a1a10")
OJOS_BUSTO = ((406, 353), (492, 353))   # centro de las pupilas en un busto de 900×900 (medido)


def _pupilas_rojas(rr=8.5):
    s = ""
    for x, y in OJOS_BUSTO:
        s += (f'<circle cx="{x}" cy="{y}" r="{rr * 2.2}" fill="#ff2a1a" opacity="0.28"/>'
              f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#e81c1c"/><circle cx="{x}" cy="{y}" r="{rr * 0.55}" fill="#ff8a5a"/>'
              f'<circle cx="{x - 3}" cy="{y - 3}" r="2.6" fill="#ffffff"/>')
    return s


def bg_fiesta(L, sem=1401):
    """Salón de noche en una fiesta: pared azul oscura, ventana con luces de ciudad, guirnalda de bombillas, sofá y mesa baja.
    Suelo en y≈1450. Sin personas."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#141a34"), (0.6, "#1e2244"), (1, "#141428"))))
    L.add(f'<rect x="620" y="420" width="360" height="520" fill="{L.lg((0, "#0a1230"), (1, "#2a2a5a"))}"/>')
    for _ in range(40):   # ventanas de la ciudad
        x, y = r.uniform(630, 970), r.uniform(700, 930)
        L.add(f'<rect x="{x:.0f}" y="{y:.0f}" width="8" height="10" fill="#ffd88a" opacity="{r.uniform(0.3, 0.9):.2f}"/>')
    L.add('<path d="M620 940 L620 860 L680 860 L680 780 L740 780 L740 880 L800 880 L800 740 L880 740 L880 840 L980 840 L980 940 Z" fill="#0a0c1c" opacity="0.8"/>',
          '<rect x="610" y="410" width="380" height="540" fill="none" stroke="#3a3048" stroke-width="20"/>',
          '<path d="M800 410 L800 950 M610 680 L990 680" stroke="#3a3048" stroke-width="12"/>')
    for arco, (y0, prof) in enumerate(((300, 120), (520, 90))):   # guirnaldas de bombillas
        L.add(f'<path d="M-20 {y0} Q540 {y0 + prof * 2} 1100 {y0}" stroke="#1a1a1a" stroke-width="4" fill="none"/>')
        for k in range(14):
            t = (k + 0.5) / 14
            x = -20 + 1120 * t
            y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * (y0 + prof * 2) + t ** 2 * y0 + 18
            c = ("#ffd27a", "#ff8ad8", "#8ae8ff", "#b8ff8a")[(k + arco) % 4]
            L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="44" fill="{c}" opacity="0.18"/>',
                  f'<circle cx="{x:.0f}" cy="{y:.0f}" r="12" fill="{c}"/>', f'<circle cx="{x - 3:.0f}" cy="{y - 4:.0f}" r="4" fill="#ffffff" opacity="0.8"/>')
    L.add(f'<rect y="1450" width="{w}" height="{h - 1450}" fill="{L.lg((0, "#3a2a22"), (1, "#140c0a"))}"/>',
          f'<path d="M40 1460 L40 1230 Q40 1180 100 1180 L560 1180 Q620 1180 620 1230 L620 1460 Z" fill="{L.lg((0, "#5a2a4a"), (1, "#2a1224"))}"/>',
          f'<rect x="20" y="1290" width="620" height="140" rx="40" fill="{L.lg((0, "#6a3458"), (1, "#3a1a30"))}"/>',
          f'<rect x="700" y="1360" width="320" height="40" rx="10" fill="#4a3428"/><rect x="720" y="1400" width="20" height="60" fill="#2a1c14"/><rect x="980" y="1400" width="20" height="60" fill="#2a1c14"/>')
    for _ in range(18):   # bokeh
        L.add(f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(100, 1300):.0f}" r="{r.uniform(20, 60):.0f}" fill="{r.choice(("#ffd27a", "#ff8ad8", "#8ae8ff"))}" opacity="{r.uniform(0.05, 0.14):.2f}"/>')
    L.add(L.oscuridad(540, 960, 900, 1200, "#05060e", 0.55, 0.0, 0.2))
    return {}


# =========================================================================== 02 · el mapa de la lengua
LENGUA = "M130 120 C300 40 500 40 670 120 C770 380 730 640 660 790 C590 930 470 975 400 975 C330 975 210 930 140 790 C70 640 30 380 130 120 Z"


def lengua(n="lengua"):
    """Lengua vista desde arriba (800×1000): la raíz arriba, la punta abajo; surco central, papilas y las papilas grandes en V al fondo."""
    w, h = 800, 1000
    z = Lz(n, w, h, **SALA)
    z(f'<path d="{LENGUA}" fill="#000" opacity="0.3" transform="translate(12 18)" filter="url(#blur8)"/>',
      f'<path d="{LENGUA}" fill="{z.rad((360, 520), 560, [(0, "#f6a0a8"), (0.55, "#e0707e"), (0.85, "#b84a5c"), (1, "#7a2a3a")])}"/>')
    cl = z.clip(LENGUA)
    z(f'<g clip-path="{cl}">')
    r = random.Random(9)
    for _ in range(900):   # papilas pequeñas
        x, y = r.uniform(40, 760), r.uniform(60, 980)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(2.5, 6))}" fill="{r.choice(("#ffc0c4", "#f08a94", "#ffd8d8"))}" opacity="{F(r.uniform(0.35, 0.8))}"/>')
    for k in range(9):   # papilas grandes en V
        t = (k - 4) / 4
        x, y = 400 + t * 230, 210 + (1 - abs(t)) * 70
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="22" fill="{z.rad((x - 6, y - 6), 26, [(0, "#ffd0d0"), (1, "#c05a66")])}" stroke="#a04050" stroke-width="3"/>')
    z(f'<path d="M400 150 C392 360 408 560 400 800" stroke="#9a3a4c" stroke-width="22" fill="none" opacity="0.55" filter="url(#blur8)"/>',
      '<path d="M400 160 C394 360 406 560 400 790" stroke="#7a2236" stroke-width="5" fill="none" opacity="0.6"/>',
      '<ellipse cx="300" cy="520" rx="90" ry="200" fill="#ffffff" opacity="0.12"/>',
      '<ellipse cx="330" cy="820" rx="60" ry="50" fill="#ffffff" opacity="0.16"/>',
      f'<rect width="{w}" height="180" fill="{z.lin((0, 0), (0, 180), [(0, "#3a0a18", 0.55), (1, "#3a0a18", 0)])}"/>',
      '</g>')
    z.guardar(textura=True)
    return _a(n)


ZONAS = {   # el mapa falso: zonas sobre la lengua (mismo lienzo que `lengua`)
    "dulce": ("#ff3df2", [(400, 860, 210, 115)]),
    "salado": ("#2ff3ff", [(185, 650, 95, 130), (615, 650, 95, 130)]),
    "acido": ("#5dff8a", [(165, 410, 95, 130), (635, 410, 95, 130)]),
    "amargo": ("#ffb02f", [(400, 190, 270, 95)]),
}


def zona(sabor):
    n = "zona_" + sabor
    z = Lz(n, 800, 1000, **SALA)
    col, elips = ZONAS[sabor]
    cl = z.clip(LENGUA)
    z(f'<g clip-path="{cl}">')
    for (x, y, rx, ry) in elips:
        z(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{col}" opacity="0.58"/>',
          f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="#ffffff" stroke-width="6" stroke-dasharray="18 12" opacity="0.9"/>')
    z('</g>')
    z.guardar(textura=False)
    return _a(n)


def lengua_todo(n="lengua_todo"):
    """Encima de la lengua: puntos de los cinco sabores repartidos por todas partes (mismo lienzo)."""
    z = Lz(n, 800, 1000, **SALA)
    cl = z.clip(LENGUA)
    z(f'<g clip-path="{cl}">')
    r = random.Random(14)
    for _ in range(260):
        x, y = r.uniform(40, 760), r.uniform(80, 980)
        c = r.choice(("#ff3df2", "#2ff3ff", "#5dff8a", "#ffb02f", "#ffffff"))
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(7, 12))}" fill="{c}" opacity="0.9" stroke="#3a0a18" stroke-width="2"/>')
    z('</g>')
    z.guardar(textura=False)
    return _a(n)


def grafica(n, exagerada=False):
    """Gráfica en papel antiguo (900×640), sin letras: cuatro curvas de sensibilidad a lo largo del borde de la lengua.
    Normal: casi planas (diferencias mínimas). Exagerada: picos enormes en sitios distintos."""
    w, h = 900, 640
    z = Lz(n, w, h, **SALA)
    z(f'<rect x="10" y="10" width="880" height="620" rx="8" fill="{z.rad((450, 320), 600, [(0, "#fbf3dc"), (0.8, "#efe0b8"), (1, "#d8c08a")])}"/>')
    for k in range(1, 18):
        z(f'<path d="M{60 + k * 46} 60 L{60 + k * 46} 560" stroke="#c8b488" stroke-width="1.5" opacity="0.6"/>')
    for k in range(1, 11):
        z(f'<path d="M60 {60 + k * 50} L860 {60 + k * 50}" stroke="#c8b488" stroke-width="1.5" opacity="0.6"/>')
    z('<path d="M60 50 L60 560 L870 560" stroke="#4a3a2a" stroke-width="5" fill="none"/>')
    cols = ("#d82a9a", "#1a8ac8", "#3a9a3a", "#d8861a")
    for i, c in enumerate(cols):
        pts = []
        for k in range(17):
            x = 70 + k * 49
            t = k / 16
            if exagerada:
                centro = (0.08, 0.35, 0.62, 0.92)[i]
                y = 520 - 400 * math.exp(-((t - centro) / 0.1) ** 2) - 10
            else:
                y = 300 + i * 22 + 18 * math.sin(t * 6 + i * 1.7)
            pts.append((x, y))
        z(f'<path d="{_suave(pts, 0.6, cerrado=False)}" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def boton_gustativo(n="boton_gustativo"):
    """Botón gustativo en corte (700×900): bulbo de células receptoras de cinco colores en abanico, poro arriba con pelillos,
    dentro del tejido rosado de la lengua."""
    w, h = 700, 900
    z = Lz(n, w, h, **SALA)
    z(f'<rect x="20" y="120" width="660" height="760" rx="50" fill="{z.lin((0, 120), (0, 880), [(0, "#f4a8b0"), (1, "#a84a5a")])}"/>')
    r = random.Random(3)
    for _ in range(60):
        z(f'<circle cx="{F(r.uniform(40, 660))}" cy="{F(r.uniform(160, 860))}" r="{F(r.uniform(10, 22))}" fill="#ffc8cc" opacity="0.25"/>')
    bulbo = "M350 170 C470 200 560 380 540 560 C520 720 440 800 350 800 C260 800 180 720 160 560 C140 380 230 200 350 170 Z"
    z(f'<path d="{bulbo}" fill="{z.rad((330, 420), 360, [(0, "#fff0e8"), (1, "#e8b0a8")])}" stroke="#c07080" stroke-width="5"/>')
    cl = z.clip(bulbo)
    z(f'<g clip-path="{cl}">')
    cols = ("#ff3df2", "#2ff3ff", "#5dff8a", "#ffb02f", "#ffffff", "#ff3df2", "#2ff3ff", "#5dff8a", "#ffb02f")
    for k, c in enumerate(cols):
        a = -55 + k * (110 / (len(cols) - 1))
        z(f'<g transform="rotate({F(a)} 350 820)"><path d="M350 190 C385 300 385 600 350 800 C315 600 315 300 350 190 Z" fill="{c}" opacity="0.8" stroke="#6a2a3a" stroke-width="3"/>'
          f'<ellipse cx="350" cy="560" rx="14" ry="20" fill="#6a2a5a" opacity="0.6"/></g>')
    z('</g>')
    z('<ellipse cx="350" cy="168" rx="40" ry="14" fill="#7a2a3a"/>')
    for k in range(7):
        x = 330 + k * 7
        z(f'<path d="M{x} 178 Q{x + r.uniform(-8, 8)} 140 {x + r.uniform(-12, 12)} 112" stroke="#ffe8f0" stroke-width="4" fill="none" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def gotero(n="gotero"):
    """Cuentagotas de cristal con perilla de goma (240×700), boca abajo; la gota sale por y≈690."""
    z = Lz(n, 240, 700, **SALA)
    z(f'<path d="M70 40 Q120 -10 170 40 L180 220 L60 220 Z" fill="{z.lin((60, 0), (180, 0), [(0, "#4a1a1a"), (0.4, "#c8403a"), (1, "#5a1a1a")])}"/>',
      '<rect x="56" y="214" width="128" height="26" rx="8" fill="#2a2a2e"/>',
      f'<path d="M84 240 L156 240 L150 600 L124 680 L116 680 L90 600 Z" fill="{z.lin((84, 0), (156, 0), [(0, "#dfeeff", 0.5), (0.35, "#ffffff", 0.9), (1, "#bcd4ea", 0.5)])}" stroke="#ffffff" stroke-width="3"/>',
      '<path d="M92 420 L148 420 L146 600 L122 670 L118 670 L94 600 Z" fill="#ffd0e8" opacity="0.7"/>',
      '<path d="M100 260 L98 580" stroke="#ffffff" stroke-width="6" opacity="0.8" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def caldo(n="caldo"):
    """Cuenco de caldo humeante (800×620) con una tira de alga y cebollino; vapor en espiral."""
    w, h = 800, 620
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 400, 590, 300)
    z(f'<path d="M110 300 Q130 560 400 580 Q670 560 690 300 Z" fill="{z.lin((110, 0), (690, 0), [(0, "#7a2a1a"), (0.35, "#c8503a"), (1, "#4a160e")])}"/>',
      '<path d="M140 380 Q400 430 660 380" stroke="#e8c070" stroke-width="10" fill="none" opacity="0.8"/>',
      f'<ellipse cx="400" cy="300" rx="290" ry="70" fill="{z.rad((380, 290), 300, [(0, "#f0c070"), (0.7, "#c88a3a"), (1, "#8a5420")])}"/>',
      '<ellipse cx="400" cy="300" rx="290" ry="70" fill="none" stroke="#f6d8c8" stroke-width="10"/>',
      '<path d="M220 300 Q300 270 380 310 Q440 330 520 290" stroke="#2a4a2a" stroke-width="26" fill="none" stroke-linecap="round"/>',
      '<path d="M230 296 Q300 268 380 304" stroke="#5a8a4a" stroke-width="5" fill="none" opacity="0.7"/>')
    r = random.Random(4)
    for _ in range(14):
        x, y = r.uniform(180, 620), r.uniform(270, 330)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="7" fill="#7ac85a"/>', f'<ellipse cx="{F(x + 40)}" cy="{F(y + 6)}" rx="12" ry="5" fill="#fff4c8" opacity="0.6"/>')
    for k, x in enumerate((300, 420, 520)):
        z(f'<path d="M{x} 250 C{x - 50} 200 {x + 50} 150 {x} 100 C{x - 40} 60 {x + 30} 30 {x} 0" stroke="#ffffff" stroke-width="16" fill="none" opacity="0.35" stroke-linecap="round" filter="url(#blur8)"/>')
    z.guardar(textura=True)
    return _a(n)


def limon(n="limon"):
    """Limón entero y una rodaja (640×420)."""
    z = Lz(n, 640, 420, **SOL)
    sombra_suelo(z, 320, 400, 260)
    z(f'<path d="{_suave([(40, 230), (90, 120), (230, 70), (360, 110), (410, 220), (360, 330), (220, 370), (90, 330)])}" fill="{z.rad((180, 160), 280, [(0, "#fff7a0"), (0.6, "#f0d020"), (1, "#a88a08")])}"/>',
      '<path d="M30 230 L50 222 L50 238 Z" fill="#c8a808"/>', '<ellipse cx="170" cy="150" rx="60" ry="22" fill="#ffffff" opacity="0.45"/>',
      f'<circle cx="500" cy="260" r="120" fill="#f0d020"/><circle cx="500" cy="260" r="104" fill="#fff6c8"/><circle cx="500" cy="260" r="96" fill="#ffe860"/>')
    for k in range(10):
        a = k / 10 * 2 * math.pi
        z(f'<path d="M500 260 L{F(500 + 90 * math.cos(a))} {F(260 + 90 * math.sin(a))}" stroke="#fff6c8" stroke-width="6"/>')
    z('<circle cx="500" cy="260" r="12" fill="#fff6c8"/>')
    z.guardar(textura=True)
    return _a(n)


def lamina(n="lamina"):
    """Lámina de clase (800×1000): papel claro sujeto con dos chinchetas, sin letras."""
    z = Lz(n, 800, 1000, **SALA)
    z('<rect x="40" y="46" width="730" height="930" fill="#000" opacity="0.35" filter="url(#blur8)"/>',
      f'<rect x="30" y="30" width="730" height="930" fill="{z.lin((0, 30), (0, 960), [(0, "#fbf7ec"), (1, "#e8dcc0")])}"/>',
      '<rect x="60" y="60" width="670" height="870" fill="none" stroke="#c8b890" stroke-width="5"/>')
    for x in (120, 670):
        z(f'<circle cx="{x}" cy="70" r="22" fill="#d8302a"/><circle cx="{x - 6}" cy="64" r="7" fill="#ff9a8a"/>')
    z.guardar(textura=True)
    return _a(n)


HANIG = _pj(nombre="hanig", peinado="corto", pelo="#4a3220", barba="#4a3220", top=mat("#2a2a34", "#4a4a5a", "#14141a"), prenda="chaqueta", edad=40, iris="#3a4a5a")
QUIMICO = _pj(nombre="quimico", peinado="corto", pelo="#0e0c0a", top=mat("#22242a", "#44464e", "#0e0f12"), prenda="chaqueta", edad=45,
              piel=dict(b="#e2b48a", s="#b0805c", l="#f4d2b0"), iris="#1a120a")
ALUMNO = _pj(nombre="alumno", fem=True, peinado="mono", pelo="#3a2414", top=mat("#e8e8ec", "#ffffff", "#a8a8b4"), prenda="jersey", edad=12, piel=PIEL2, iris="#2a1a10")


def _corbata():
    """Cuello alto blanco y corbata de lazo oscura (coordenadas del busto 900×900)."""
    return ('<path d="M396 640 L450 690 L504 640 L500 610 L450 650 L400 610 Z" fill="#f6f4ee"/>'
            '<path d="M420 676 L450 690 L480 676 L486 706 L450 696 L414 706 Z" fill="#14141a"/><circle cx="450" cy="692" r="9" fill="#2a2a34"/>')


def bg_aula(L, sem=1402):
    """Aula: pared verde pálida, pizarra verde con garabatos de tiza (sin letras), ventana con luz, pupitres de madera. Suelo y≈1460."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#cfe0c8"), (1, "#9ab49a"))))
    L.add(f'<rect x="60" y="420" width="960" height="560" rx="10" fill="#6a4a2a"/>',
          f'<rect x="84" y="444" width="912" height="512" fill="{L.lg((0, "#2a5a44"), (1, "#163a2a"))}"/>')
    for _ in range(16):   # garabatos de tiza
        x, y = r.uniform(130, 900), r.uniform(480, 900)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{r.uniform(20, 60):.0f} {r.uniform(-30, 30):.0f} {r.uniform(60, 140):.0f} {r.uniform(-10, 10):.0f}" stroke="#e8f0e8" stroke-width="5" fill="none" opacity="0.5"/>')
    L.add('<circle cx="760" cy="620" r="70" fill="none" stroke="#e8f0e8" stroke-width="5" opacity="0.5"/>',
          '<path d="M140 950 L940 950" stroke="#8a6a4a" stroke-width="16"/>')
    L.add(f'<rect y="1460" width="{w}" height="{h - 1460}" fill="{L.lg((0, "#a8784a"), (1, "#5a3a1e"))}"/>')
    for k in range(10):
        L.add(f'<path d="M{k * 120} 1460 L{k * 160 - 200} {h}" stroke="#7a522e" stroke-width="3" opacity="0.5"/>')
    for x, y, s in ((200, 1500, 1.0), (760, 1500, 1.0), (480, 1700, 1.25)):   # pupitres
        L.add(f'<rect x="{x - 150 * s:.0f}" y="{y - 30 * s:.0f}" width="{300 * s:.0f}" height="{36 * s:.0f}" rx="6" fill="#b8844a"/>',
              f'<rect x="{x - 140 * s:.0f}" y="{y:.0f}" width="{14 * s:.0f}" height="{120 * s:.0f}" fill="#5a5a60"/><rect x="{x + 126 * s:.0f}" y="{y:.0f}" width="{14 * s:.0f}" height="{120 * s:.0f}" fill="#5a5a60"/>')
    L.add(L.luz(950, 300, 500, 700, "#fff8d8", 0.35))
    return {}


# =========================================================================== 03 · los mapas antiguos y sus monstruos
PERG = [(0, "#f4e4b8"), (0.6, "#e2c88e"), (0.9, "#c8a464"), (1, "#8a6a34")]


def _rosa(z, x, y, R, col="#7a4a22"):
    """Rosa de los vientos dibujada a tinta (sin letras)."""
    s = f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(R)}" fill="none" stroke="{col}" stroke-width="3"/>'
    for k in range(16):
        a = k / 16 * 2 * math.pi
        L = R * (1.0 if k % 4 == 0 else (0.7 if k % 2 == 0 else 0.45))
        p = (x + L * math.cos(a), y + L * math.sin(a))
        b1 = (x + R * 0.12 * math.cos(a + 1.2), y + R * 0.12 * math.sin(a + 1.2))
        b2 = (x + R * 0.12 * math.cos(a - 1.2), y + R * 0.12 * math.sin(a - 1.2))
        s += (f'<path d="M{F(x)} {F(y)} L{F(b1[0])} {F(b1[1])} L{F(p[0])} {F(p[1])} Z" fill="{col}"/>'
              f'<path d="M{F(x)} {F(y)} L{F(b2[0])} {F(b2[1])} L{F(p[0])} {F(p[1])} Z" fill="{"#c8302a" if k % 4 == 0 else "#f4e4b8"}" stroke="{col}" stroke-width="1.5"/>')
    return s


def mapa_viejo(n="mapa_viejo"):
    """Mapa antiguo inventado (1000×1400) en pergamino: dos costas con montañas y árboles a tinta, islas, rumbos que salen
    de dos rosas de los vientos, olas dibujadas y una cartela vacía. Mares grandes y libres para poner monstruos encima.
    Mar izquierdo-alto ≈(300, 420); mar central ≈(560, 760); mar abajo ≈(420, 1150)."""
    w, h = 1000, 1400
    z = Lz(n, w, h, **VELA)
    borde = "M14 30 Q260 6 500 22 Q760 8 986 26 Q998 400 984 700 Q996 1050 982 1376 Q740 1394 500 1380 Q240 1396 18 1374 Q4 1050 16 700 Q2 380 14 30 Z"
    z(f'<path d="{borde}" fill="#000" opacity="0.4" transform="translate(10 16)" filter="url(#blur8)"/>',
      f'<path d="{borde}" fill="{z.rad((480, 640), 900, PERG)}"/>')
    cl = z.clip(borde)
    z(f'<g clip-path="{cl}">',
      f'<rect width="{w}" height="{h}" fill="#7ab0b0" opacity="0.18"/>')
    r = random.Random(31)
    tierra1 = _suave([(-40, -20), (330, -20), (360, 120), (300, 200), (220, 260), (180, 380), (120, 520), (150, 650), (90, 800), (-40, 860)])
    tierra2 = _suave([(1040, 300), (880, 360), (800, 480), (840, 600), (760, 720), (790, 880), (900, 980), (860, 1120), (930, 1300), (1040, 1340)])
    for d in (tierra1, tierra2):
        z(f'<path d="{d}" fill="#d8c08a"/>', f'<path d="{d}" fill="#9ab070" opacity="0.35"/>',
          f'<path d="{d}" fill="none" stroke="#5a3a1a" stroke-width="5"/>',
          f'<path d="{d}" fill="none" stroke="#5a3a1a" stroke-width="22" opacity="0.12"/>')
    for (x, y) in ((80, 120), (200, 80), (70, 330), (950, 500), (920, 760), (960, 1100)):   # montañas a tinta
        z(f'<path d="M{x - 40} {y + 30} L{x} {y - 30} L{x + 40} {y + 30}" fill="#c8a870" stroke="#5a3a1a" stroke-width="4"/>',
          f'<path d="M{x} {y - 30} L{x + 10} {y + 28}" stroke="#5a3a1a" stroke-width="2"/>')
    for (x, y) in ((140, 220), (60, 450), (880, 640), (940, 900)):   # arbolitos
        z(f'<circle cx="{x}" cy="{y}" r="16" fill="#7a9a4a" stroke="#4a3a1a" stroke-width="3"/><path d="M{x} {y + 16} L{x} {y + 34}" stroke="#4a3a1a" stroke-width="4"/>')
    for (x, y, s) in ((640, 260, 1.0), (520, 980, 0.8), (240, 1000, 0.6)):   # islas
        d = _suave([(x - 60 * s, y), (x - 20 * s, y - 34 * s), (x + 50 * s, y - 24 * s), (x + 70 * s, y + 10 * s), (x + 10 * s, y + 34 * s), (x - 50 * s, y + 24 * s)])
        z(f'<path d="{d}" fill="#d8c08a" stroke="#5a3a1a" stroke-width="4"/>')
    for (rx, ry) in ((560, 560), (360, 1250)):   # rumbos
        for k in range(16):
            a = k / 16 * 2 * math.pi
            z(f'<path d="M{rx} {ry} L{F(rx + 1600 * math.cos(a))} {F(ry + 1600 * math.sin(a))}" stroke="{("#5a3a1a", "#2a6a4a", "#a8302a")[k % 3]}" stroke-width="1.6" opacity="0.4"/>')
    for _ in range(46):   # olas
        x, y = r.uniform(180, 820), r.uniform(150, 1320)
        z(f'<path d="M{F(x)} {F(y)} q10 -10 20 0 q10 10 20 0 q10 -10 20 0" stroke="#4a6a6a" stroke-width="3" fill="none" opacity="0.55"/>')
    z(_rosa(z, 560, 560, 90), _rosa(z, 360, 1250, 60))
    z('<path d="M620 1180 Q620 1130 670 1130 L900 1130 Q950 1130 950 1180 L950 1290 Q950 1340 900 1340 L670 1340 Q620 1340 620 1290 Z" fill="#f4e4b8" stroke="#5a3a1a" stroke-width="5"/>',
      '<path d="M640 1160 Q600 1130 630 1110 M930 1160 Q970 1130 940 1110" stroke="#5a3a1a" stroke-width="5" fill="none"/>')
    for _ in range(12):   # manchas del pergamino
        z(f'<circle cx="{F(r.uniform(0, w))}" cy="{F(r.uniform(0, h))}" r="{F(r.uniform(30, 110))}" fill="#8a5a2a" opacity="{F(r.uniform(0.04, 0.1))}"/>')
    z('</g>', f'<path d="M40 56 Q500 44 960 52 L958 1348 Q500 1360 42 1350 Z" fill="none" stroke="#5a3a1a" stroke-width="6"/>',
      f'<path d="M56 72 Q500 60 944 68 L942 1332 Q500 1344 58 1334 Z" fill="none" stroke="#5a3a1a" stroke-width="2"/>',
      f'<path d="{borde}" fill="{z.rad((500, 700), 900, [(0.7, "#000", 0), (1, "#3a1a08", 0.45)])}"/>')
    z.guardar(textura=True)
    return _a(n)


def _tubo(z, pts, r0, r1, cols, esc=True):
    """Cuerpo de serpiente: círculos solapados a lo largo de una curva, con escamas."""
    s = ""
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        rr = r0 + (r1 - r0) * i / max(1, n - 1)
        s += f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="{z.rad((x - rr * 0.3, y - rr * 0.4), rr * 1.3, [(0, cols[0]), (0.6, cols[1]), (1, cols[2])])}"/>'
        if esc and i % 2 == 0:
            s += f'<path d="M{F(x - rr * 0.5)} {F(y - rr * 0.2)} q{F(rr * 0.25)} {F(-rr * 0.3)} {F(rr * 0.5)} 0" stroke="{cols[2]}" stroke-width="3" fill="none" opacity="0.6"/>'
    return s


def _curva(p0, p1, p2, p3, n):
    out = []
    for k in range(n):
        t = k / (n - 1)
        out.append(((1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t ** 2 * p2[0] + t ** 3 * p3[0],
                    (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t ** 2 * p2[1] + t ** 3 * p3[1]))
    return out


def _barco(z, x, y, s=1.0):
    """Carabela pequeña de perfil, proa a la derecha; (x, y) = centro de la línea de flotación."""
    return (f'<path d="M{F(x - 150 * s)} {F(y - 60 * s)} L{F(x + 170 * s)} {F(y - 60 * s)} Q{F(x + 150 * s)} {F(y + 10 * s)} {F(x + 90 * s)} {F(y + 20 * s)} L{F(x - 120 * s)} {F(y + 20 * s)} Q{F(x - 150 * s)} {F(y - 10 * s)} {F(x - 150 * s)} {F(y - 60 * s)} Z" '
            f'fill="{z.lin((0, y - 60 * s), (0, y + 20 * s), [(0, "#a8683a"), (1, "#4a2a14")])}" stroke="#2a160a" stroke-width="3"/>'
            f'<path d="M{F(x - 140 * s)} {F(y - 40 * s)} L{F(x + 160 * s)} {F(y - 40 * s)}" stroke="#e8c890" stroke-width="{F(5 * s)}"/>'
            f'<path d="M{F(x)} {F(y - 60 * s)} L{F(x)} {F(y - 300 * s)} M{F(x - 90 * s)} {F(y - 60 * s)} L{F(x - 90 * s)} {F(y - 220 * s)}" stroke="#3a220e" stroke-width="{F(8 * s)}"/>'
            f'<path d="M{F(x - 70 * s)} {F(y - 280 * s)} Q{F(x + 10 * s)} {F(y - 230 * s)} {F(x + 70 * s)} {F(y - 280 * s)} L{F(x + 60 * s)} {F(y - 130 * s)} Q{F(x)} {F(y - 100 * s)} {F(x - 60 * s)} {F(y - 130 * s)} Z" '
            f'fill="{z.lin((x - 70 * s, 0), (x + 70 * s, 0), [(0, "#fff8e8"), (1, "#d8c8a8")])}" stroke="#8a7a5a" stroke-width="2"/>'
            f'<path d="M{F(x - 140 * s)} {F(y - 210 * s)} Q{F(x - 90 * s)} {F(y - 180 * s)} {F(x - 40 * s)} {F(y - 210 * s)} L{F(x - 46 * s)} {F(y - 100 * s)} L{F(x - 134 * s)} {F(y - 100 * s)} Z" fill="#f4ead4" stroke="#8a7a5a" stroke-width="2"/>')


def serpiente_barco(n="serpiente_barco"):
    """Serpiente marina enroscada en un barco (1000×900): cuerpo verde azulado con escamas y aletas, cabeza de dragón con la boca
    abierta arriba a la derecha; una vuelta pasa por detrás del barco y otra por delante. Olas abajo (y≈760)."""
    w, h = 1000, 900
    z = Lz(n, w, h, **SOL)
    cols = ("#7ad0b0", "#2a8a7a", "#0e3a3a")
    atras = _curva((60, 760), (100, 420), (560, 330), (760, 520), 26)
    delante = _curva((760, 520), (900, 700), (420, 800), (300, 640), 22)
    cuello = _curva((300, 640), (230, 470), (520, 200), (720, 170), 22)
    z(_tubo(z, atras, 40, 52, cols))
    z(_barco(z, 470, 700, 1.25))
    z(_tubo(z, delante, 52, 48, cols), _tubo(z, cuello, 48, 40, cols))
    for (x, y) in atras[4:22:4] + cuello[3:18:4]:   # aletas dorsales
        z(f'<path d="M{F(x - 14)} {F(y - 34)} L{F(x)} {F(y - 80)} L{F(x + 18)} {F(y - 36)} Z" fill="#c83a2a" stroke="#6a160e" stroke-width="2"/>')
    hx, hy = 760, 160   # cabeza
    z(f'<path d="M{hx - 60} {hy + 10} Q{hx - 40} {hy - 70} {hx + 40} {hy - 70} Q{hx + 150} {hy - 60} {hx + 190} {hy - 10} L{hx + 80} {hy + 10} Z" fill="{z.lin((0, hy - 70), (0, hy + 10), [(0, cols[0]), (1, cols[1])])}" stroke="{cols[2]}" stroke-width="4"/>',
      f'<path d="M{hx - 50} {hy + 20} L{hx + 70} {hy + 24} Q{hx + 150} {hy + 50} {hx + 170} {hy + 90} Q{hx + 60} {hy + 100} {hx - 40} {hy + 70} Z" fill="{cols[1]}" stroke="{cols[2]}" stroke-width="4"/>',
      f'<path d="M{hx - 40} {hy + 14} L{hx + 180} {hy - 4} L{hx + 160} {hy + 80} Z" fill="#6a0e14"/>')
    for k in range(7):   # dientes
        x = hx + k * 24
        z(f'<path d="M{x} {hy + 6 - k * 2} l8 22 l8 -22 Z" fill="#ffffff"/>', f'<path d="M{x + 4} {hy + 70 - k * 2} l8 -20 l8 20 Z" fill="#ffffff"/>')
    z(f'<ellipse cx="{hx + 30}" cy="{hy - 36}" rx="20" ry="14" fill="#ffd23f"/><ellipse cx="{hx + 34}" cy="{hy - 36}" rx="5" ry="12" fill="#1a0a04"/>',
      f'<path d="M{hx - 30} {hy - 50} L{hx - 90} {hy - 110} L{hx - 10} {hy - 66} Z M{hx + 10} {hy - 66} L{hx - 30} {hy - 140} L{hx + 40} {hy - 70} Z" fill="#c83a2a"/>',
      f'<path d="M{hx + 175} {hy + 30} Q{hx + 230} {hy + 60} {hx + 215} {hy + 110}" stroke="#ff5a5a" stroke-width="10" fill="none" stroke-linecap="round"/>')
    for k in range(9):   # olas y espuma
        x = 40 + k * 110
        z(f'<path d="M{x - 60} 800 Q{x} 750 {x + 60} 800 Z" fill="#3a7a9a"/>', f'<path d="M{x - 50} 790 Q{x} 756 {x + 50} 790" stroke="#e8f8ff" stroke-width="6" fill="none"/>')
    z(f'<rect y="800" width="{w}" height="100" fill="{z.lin((0, 800), (0, 900), [(0, "#3a7a9a"), (1, "#3a7a9a", 0)])}"/>')
    z.guardar(textura=True)
    return _a(n)


def ballena_monstruo(n="ballena_monstruo"):
    """Ballena de mapa antiguo, con colmillos y dos chorros (1000×620), nadando hacia la izquierda; agua en y≈470."""
    w, h = 1000, 620
    z = Lz(n, w, h, **SOL)
    cuerpo = "M120 380 Q140 250 330 230 Q560 210 760 300 Q860 340 900 300 Q960 240 990 290 Q960 360 900 380 Q960 420 990 480 Q930 470 880 430 Q760 500 540 500 Q260 510 150 450 Q110 420 120 380 Z"
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 220), (0, 510), [(0, "#5a7a9a"), (0.6, "#2a4058"), (1, "#141e2a")])}" stroke="#0a1018" stroke-width="5"/>',
      '<path d="M150 440 Q300 490 560 486 Q720 480 840 420" stroke="#c8d8e0" stroke-width="18" fill="none" opacity="0.5"/>')
    for k in range(8):
        z(f'<path d="M{200 + k * 70} 470 Q{210 + k * 70} 430 {200 + k * 70} 400" stroke="#c8d8e0" stroke-width="4" fill="none" opacity="0.5"/>')
    z('<path d="M120 390 Q60 400 40 430 Q90 440 130 420 Z" fill="#6a0e14"/>',
      '<path d="M140 372 L90 330 L120 392 Z M150 420 L96 470 L130 410 Z" fill="#fff8e0" stroke="#8a7a5a" stroke-width="2"/>',   # colmillos
      '<circle cx="230" cy="330" r="22" fill="#ffd23f"/><circle cx="226" cy="330" r="10" fill="#140a04"/><circle cx="222" cy="324" r="4" fill="#fff"/>',
      '<path d="M200 300 L260 290" stroke="#0a1018" stroke-width="6" stroke-linecap="round"/>',
      '<path d="M430 470 Q420 540 360 580 Q460 560 500 480 Z" fill="#2a4058" stroke="#0a1018" stroke-width="4"/>')
    for k, (x, a) in enumerate(((330, -20), (370, 20))):   # chorros
        z(f'<g transform="rotate({a} {x} 230)"><path d="M{x - 10} 230 Q{x - 30} 120 {x} 40 Q{x + 30} 120 {x + 10} 230 Z" fill="#dff4ff" opacity="0.85"/>'
          f'<circle cx="{x}" cy="40" r="26" fill="#dff4ff" opacity="0.7"/></g>')
    for k in range(9):
        x = 40 + k * 120
        z(f'<path d="M{x - 60} 520 Q{x} 470 {x + 60} 520 Z" fill="#3a7a9a" opacity="0.9"/>', f'<path d="M{x - 50} 510 Q{x} 476 {x + 50} 510" stroke="#e8f8ff" stroke-width="5" fill="none"/>')
    z.guardar(textura=True)
    return _a(n)


def langosta(n="langosta"):
    """Langosta gigante de mapa antiguo, vista desde arriba con la cabeza a la izquierda (1000×700)."""
    w, h = 1000, 700
    z = Lz(n, w, h, **SOL)
    rojo = ("#ff8a5a", "#d8402a", "#6a140a")
    for k in range(6):   # cola segmentada
        x = 560 + k * 62
        rr = 92 - k * 9
        z(f'<ellipse cx="{x}" cy="350" rx="{rr * 0.55}" ry="{rr}" fill="{z.rad((x - 10, 320), rr * 1.2, [(0, rojo[0]), (0.6, rojo[1]), (1, rojo[2])])}" stroke="{rojo[2]}" stroke-width="3"/>')
    z(f'<path d="M920 350 L990 270 L980 350 L990 430 Z" fill="{rojo[1]}" stroke="{rojo[2]}" stroke-width="3"/>',
      f'<ellipse cx="420" cy="350" rx="190" ry="110" fill="{z.rad((380, 310), 220, [(0, rojo[0]), (0.6, rojo[1]), (1, rojo[2])])}" stroke="{rojo[2]}" stroke-width="4"/>')
    for s in (-1, 1):   # patas y pinzas
        for k in range(4):
            x = 360 + k * 60
            z(f'<path d="M{x} {350 + s * 90} L{x + 20} {350 + s * 170} L{x + 50} {350 + s * 200}" stroke="{rojo[1]}" stroke-width="12" fill="none" stroke-linecap="round"/>')
        z(f'<path d="M260 {350 + s * 60} L160 {350 + s * 140} L80 {350 + s * 150}" stroke="{rojo[1]}" stroke-width="26" fill="none" stroke-linecap="round"/>',
          f'<path d="M80 {350 + s * 150} Q-10 {350 + s * 120} 20 {350 + s * 210} Q70 {350 + s * 230} 110 {350 + s * 190} Z" fill="{rojo[1]}" stroke="{rojo[2]}" stroke-width="4"/>',
          f'<path d="M40 {350 + s * 150} Q80 {350 + s * 190} 60 {350 + s * 250}" stroke="{rojo[1]}" stroke-width="18" fill="none" stroke-linecap="round"/>',
          f'<path d="M240 {350 + s * 20} Q120 {350 + s * 40} 10 {350 + s * 330}" stroke="{rojo[2]}" stroke-width="5" fill="none"/>',
          f'<circle cx="250" cy="{350 + s * 40}" r="14" fill="#140a04"/><circle cx="246" cy="{346 + s * 40}" r="4" fill="#fff"/>')
    z('<ellipse cx="400" cy="310" rx="110" ry="30" fill="#ffffff" opacity="0.3"/>')
    z.guardar(textura=True)
    return _a(n)


def globo_cobre(n, fase=0.0):
    """Globo terráqueo de cobre grabado (800×800, radio 340), sin soporte. `fase` (0–1) gira las tierras grabadas:
    los fotogramas a, b y c, alternados, hacen que gire. En la fase 0 la costa de Asia queda en ≈(470, 420)."""
    w, h = 800, 800
    z = Lz(n, w, h, luz=(-0.6, -0.7), rim="#ffd0a0")
    cx, cy, R = 400, 400, 340
    z(f'<ellipse cx="410" cy="770" rx="250" ry="24" fill="#000" opacity="0.3" filter="url(#blur20)"/>',
      f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((290, 270), R * 1.3, [(0, "#ffc890"), (0.35, "#d8824a"), (0.75, "#9a4a22"), (1, "#4a1e0a")])}"/>')
    cl = z.clip(f"M{cx - R} {cy} A{R} {R} 0 1 0 {cx + R} {cy} A{R} {R} 0 1 0 {cx - R} {cy} Z")
    z(f'<g clip-path="{cl}">')
    grab = "#5a2208"
    for k in range(-3, 4):   # paralelos
        y = cy + k * R / 3.6
        rx = math.sqrt(max(0, R * R - (y - cy) ** 2))
        z(f'<ellipse cx="{cx}" cy="{F(y)}" rx="{F(rx)}" ry="{F(rx * 0.06)}" fill="none" stroke="{grab}" stroke-width="{3 if k else 5}" opacity="0.55"/>')
    for k in range(12):   # meridianos que giran
        lon = (k / 12 + fase / 12) * 2 * math.pi
        sx = math.sin(lon)
        if math.cos(lon) < 0:
            continue
        z(f'<ellipse cx="{cx}" cy="{cy}" rx="{F(abs(sx) * R + 0.5)}" ry="{R}" fill="none" stroke="{grab}" stroke-width="3" opacity="0.5"/>')
    tierras = [   # (longitud del centro en vueltas, latitud, ancho, alto, semilla)
        (0.00, -0.15, 0.20, 0.55, 1), (0.13, -0.30, 0.16, 0.40, 2), (0.30, 0.25, 0.12, 0.45, 3),
        (0.55, -0.20, 0.18, 0.50, 4), (0.75, 0.10, 0.12, 0.35, 5), (0.90, -0.40, 0.10, 0.20, 6),
        (0.05, 0.35, 0.14, 0.30, 7), (0.20, 0.05, 0.10, 0.25, 8), (0.42, -0.45, 0.16, 0.22, 9), (0.65, 0.40, 0.18, 0.30, 10)]
    for (lon0, lat, an, al, sem) in tierras:
        lon = (lon0 + fase) % 1.0
        a = (lon - 0.08) * 2 * math.pi
        if math.cos(a) < 0.15:
            continue
        x = cx + R * math.sin(a)
        y = cy + lat * R
        esc = math.cos(a)
        rr = random.Random(sem)
        pts = [(x + math.cos(t) * an * R * esc * rr.uniform(0.6, 1.1), y + math.sin(t) * al * R * 0.5 * rr.uniform(0.7, 1.1))
               for t in [k / 9 * 2 * math.pi for k in range(9)]]
        d = _suave(pts)
        z(f'<path d="{d}" fill="#e8a060" opacity="0.35"/>', f'<path d="{d}" fill="none" stroke="{grab}" stroke-width="5"/>')
        for _ in range(int(10 * esc)):   # rayado del grabado
            px, py = rr.choice(pts)
            z(f'<path d="M{F((px + x) / 2)} {F((py + y) / 2)} l{F(rr.uniform(10, 24))} {F(rr.uniform(-8, 8))}" stroke="{grab}" stroke-width="2" opacity="0.6"/>')
    z(f'<path d="M{cx - R} {cy} A{R} {R} 0 0 0 {cx + R} {cy}" stroke="#2a0e04" stroke-width="6" fill="none" opacity="0.6"/>',   # junta de las dos mitades
      f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{z.rad((300, 260), R * 1.4, [(0.55, "#000", 0), (1, "#1a0800", 0.6)])}"/>',
      '</g>',
      f'<ellipse cx="290" cy="230" rx="90" ry="54" fill="#fff4e0" opacity="0.5" transform="rotate(-35 290 230)"/>',
      f'<ellipse cx="270" cy="210" rx="30" ry="16" fill="#ffffff" opacity="0.8" transform="rotate(-35 270 210)"/>',
      f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#ffd8b0" stroke-width="4" opacity="0.4"/>')
    z.guardar(textura=True)
    return _a(n)


def leon_mapa(n="leon_mapa"):
    """León de mapa antiguo, de perfil mirando a la izquierda, sentado (800×700), color ocre con melena de rizos."""
    w, h = 800, 700
    z = Lz(n, w, h, **VELA)
    sombra_suelo(z, 420, 670, 280)
    cuerpo = "M260 420 Q300 300 470 300 Q640 300 680 420 Q700 560 660 660 L600 660 Q610 560 560 520 Q480 520 420 560 L400 660 L330 660 Q320 560 300 520 Z"
    z(f'<path d="M660 420 Q780 400 760 280 Q750 230 790 220" stroke="#b8803a" stroke-width="18" fill="none" stroke-linecap="round"/>',
      '<circle cx="790" cy="215" r="22" fill="#7a4a1a"/>',
      f'<path d="{cuerpo}" fill="{z.lin((0, 300), (0, 660), [(0, "#f0c070"), (0.6, "#c88a3a"), (1, "#7a4e1e")])}" stroke="#5a3a14" stroke-width="4"/>')
    r = random.Random(8)
    for k in range(30):   # melena
        a = k / 30 * 2 * math.pi
        x, y = 250 + 120 * math.cos(a), 300 + 130 * math.sin(a)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(34, 46))}" fill="{z.rad((x - 10, y - 10), 50, [(0, "#d8902a"), (1, "#6a3a10")])}" stroke="#4a2a0a" stroke-width="3"/>')
    z(f'<ellipse cx="240" cy="300" rx="95" ry="105" fill="{z.rad((220, 270), 120, [(0, "#ffd890"), (1, "#c88a3a")])}" stroke="#5a3a14" stroke-width="4"/>',
      '<path d="M160 320 Q140 340 150 360 Q180 370 200 350" fill="#e8b060" stroke="#5a3a14" stroke-width="3"/>',
      '<ellipse cx="158" cy="322" rx="14" ry="10" fill="#3a1a0a"/>',
      '<ellipse cx="210" cy="270" rx="16" ry="12" fill="#fff8e0"/><circle cx="204" cy="270" r="7" fill="#2a1a0a"/>',
      '<path d="M185 250 L232 256" stroke="#5a3a14" stroke-width="6" stroke-linecap="round"/>',
      '<path d="M160 370 Q190 390 225 372" stroke="#5a3a14" stroke-width="5" fill="none"/>')
    for x in (300, 420, 580):
        z(f'<path d="M{x - 20} 660 Q{x} 640 {x + 30} 660" stroke="#5a3a14" stroke-width="4" fill="none"/>')
    z.guardar(textura=True)
    return _a(n)


CARTO = _pj(nombre="carto", peinado="corto", pelo="#4a2e18", barba="#4a2e18", top=mat("#5a2a2a", "#8a4a42", "#2a1010"), prenda="jersey", edad=45, iris="#3a2a1a")


def _gorro_carto():
    """Gorra plana de terciopelo del 1500 (coordenadas del busto 900×900)."""
    return ('<path d="M300 250 Q300 150 450 140 Q600 150 610 250 Q610 280 450 276 Q300 280 300 250 Z" fill="#1e1a24"/>'
            '<path d="M310 246 Q450 262 600 246" stroke="#3a3448" stroke-width="10" fill="none"/>'
            '<path d="M380 170 Q450 150 520 170" stroke="#4a4458" stroke-width="6" fill="none" opacity="0.7"/>')


def bg_mesa_mapas(L, sem=1403):
    """Taller de un cartógrafo antiguo de noche: pared de madera, estantería con rollos, ventana con luna y mesa con velas. Suelo y≈1450."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#2a1c14"), (1, "#140c08"))))
    for k in range(9):
        L.add(f'<rect x="{k * 120}" y="0" width="118" height="1450" fill="#3a2618" opacity="{r.uniform(0.3, 0.7):.2f}"/>')
    L.add('<rect x="640" y="300" width="320" height="420" rx="160" fill="#0e1430"/>',
          '<circle cx="840" cy="420" r="50" fill="#f4ecd0"/><circle cx="840" cy="420" r="110" fill="#f4ecd0" opacity="0.12"/>',
          '<rect x="630" y="290" width="340" height="440" rx="170" fill="none" stroke="#5a3a22" stroke-width="22"/>',
          '<path d="M800 300 L800 730 M640 520 L960 520" stroke="#5a3a22" stroke-width="10"/>')
    for fila in range(3):   # estantería con rollos de mapas
        y = 420 + fila * 200
        L.add(f'<rect x="60" y="{y}" width="460" height="18" fill="#6a4426"/>')
        for k in range(9):
            x = 80 + k * 48
            L.add(f'<ellipse cx="{x + 20}" cy="{y - 30}" rx="20" ry="30" fill="{r.choice(("#e8d8a8", "#d8c08a", "#f0e4c0"))}"/>',
                  f'<ellipse cx="{x + 20}" cy="{y - 30}" rx="8" ry="12" fill="#a8885a"/>')
    L.add(f'<rect y="1450" width="{w}" height="{h - 1450}" fill="{L.lg((0, "#3a2414"), (1, "#120a06"))}"/>',
          f'<rect x="0" y="1300" width="{w}" height="60" fill="#6a4426"/>',
          f'<rect x="0" y="1360" width="{w}" height="90" fill="#3a2414"/>')
    for x in (160, 930):   # velas
        L.add(f'<rect x="{x - 14}" y="1180" width="28" height="120" fill="#f4ecd8"/>',
              f'<path d="M{x} 1140 Q{x + 14} 1166 {x} 1180 Q{x - 14} 1166 {x} 1140 Z" fill="#ffd27a"/>')
        L.add(L.luz(x, 1160, 300, 300, "#ffb860", 0.5))
    L.add(L.oscuridad(540, 900, 900, 1200, "#05030a", 0.55, 0.0, 0.2))
    return {}


# =========================================================================== generar
def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # piezas y fondos de los bancos del 2026-12-09 y 2026-12-10 (cargados por ruta)
    if not os.path.exists(os.path.join(dirsvg, "pluma_tintero.svg")):
        Hh = _carga("ilus_1209h", "2026-12-09-banco-h")
        Dd = _carga("ilus_1209d", "2026-12-09-banco-d")
        Ll = _carga("ilus_1209l", "2026-12-09-banco-l")
        Ff = _carga("ilus_1209f", "2026-12-09-banco-f")
        Mm = _carga("ilus_1209m", "2026-12-09-banco-m")
        Gg = _carga("ilus_1210g", "2026-12-10-banco-g")
        Jj = _carga("ilus_1209j", "2026-12-09-banco-j")
        Ee = _carga("ilus_1210e", "2026-12-10-banco-e")
        ilus.OUT = dirsvg
        Jj.calamar(); Ee.pluma_tintero()
        Hh.papilas(); Dd.lupa(); Dd.interruptor("interruptor_off", False); Dd.interruptor("interruptor_on", True)
        Ll.bergantin(); Mm.azucar(); Gg.sal()
        for i, (f, nombre) in enumerate(((Dd.bg_biblioteca, "bg_biblioteca"), (Ll.bg_mar_abierto, "bg_mar_abierto"), (Ll.bg_cubierta, "bg_cubierta"),
                                         (Ff.bg_atlantico, "bg_atlantico"))):
            L = IE.Lienzo(nombre, 1080, 1920, 9900 + i * 13)
            f(L)
            L.guardar(dirsvg, nombre)
    ilus.OUT = dirsvg
    # 01
    ojo_frente("ojo_peque", 0.24); ojo_frente("ojo_grande", 0.6); ojo_frente("ojo_rojo", 0.6, True); ojo_frente("ojo_rojo_peque", 0.24, True)
    ojo_seccion(); capas_retina()
    for pj, nom in ((AMIGA, "amiga"), (AMIGO, "amigo")):
        _a(busto(nom + "_foto", pj, "sonrisa", luz=FLASH))
        _encima(nom + "_foto", nom + "_rojos", _pupilas_rojas())
    # 02
    lengua(); lengua_todo()
    for s in ZONAS:
        zona(s)
    grafica("grafica_hanig"); grafica("grafica_boring", True); boton_gustativo(); gotero(); caldo(); limon(); lamina()
    _a(busto("hanig0", HANIG, "concentrada", luz=SALA))
    _encima("hanig0", "hanig", _corbata())
    _a(busto("quimico0", QUIMICO, "neutra", luz=SALA))
    _encima("quimico0", "quimico", _corbata())
    _a(busto("alumna", ALUMNO, "sorpresa", luz=SALA))
    # 03
    mapa_viejo(); serpiente_barco(); ballena_monstruo(); langosta(); leon_mapa()
    for k, f in enumerate("abc"):
        globo_cobre(f"globo_cobre_{f}", k / 3 * 0.25)
    _a(busto("carto0", CARTO, "concentrada", luz=VELA))
    _encima("carto0", "cartografo", _gorro_carto())
    fondos = ((bg_fiesta, "bg_fiesta"), (bg_aula, "bg_aula"), (bg_mesa_mapas, "bg_mesa_mapas"))
    for i, (f, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9960 + i * 13)
        f(L)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
