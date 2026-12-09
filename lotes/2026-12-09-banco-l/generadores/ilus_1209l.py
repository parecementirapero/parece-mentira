"""Ilustraciones del lote 2026-12-09-banco-l (banco de vídeos), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, cargado por ruta: trae el vídeo largo y los lotes 25-11..03-12)
y añade solo las piezas nuevas: 01 por qué explotan las palomitas · 02 los elefantes no pueden saltar · 03 el Mary Celeste.
Uso: python3 ilus_1209l.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL4, mix  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T03 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T03)
T25 = T03.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
CALIDA = dict(luz=(-0.5, -0.85), rim="#ffcf8a")
MAR = dict(luz=(-0.6, -0.8), rim="#dbeeff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _encima(src, dst, svg):
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


def _blob(cx, cy, r, n, rnd, amp=0.18):
    """Contorno redondeado irregular (nube, palomita)."""
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        rr = r * (1 + rnd.uniform(-amp, amp))
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d = f"M{F(pts[0][0])} {F(pts[0][1])}"
    for k in range(n):
        a, b = pts[k], pts[(k + 1) % n]
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        out = (m[0] - cx, m[1] - cy)
        L = math.hypot(*out) or 1
        c = (m[0] + out[0] / L * r * 0.28, m[1] + out[1] / L * r * 0.28)
        d += f" Q{F(c[0])} {F(c[1])} {F(b[0])} {F(b[1])}"
    return d + " Z"


# =========================================================================== 01 · palomitas
GRANO = "M250 28 Q410 28 438 190 Q455 330 385 460 Q325 575 250 600 Q175 575 115 460 Q45 330 62 190 Q90 28 250 28 Z"
GRANO_IN = "M250 72 Q386 72 410 210 Q424 328 365 439 Q314 537 250 558 Q186 537 135 439 Q76 328 90 210 Q114 72 250 72 Z"


def grano(n="grano", caliente=0.0):
    """Grano de maíz de frente (500×640): cáscara dorada brillante, germen claro abajo. `caliente` 0..1 lo enrojece."""
    z = Lz(n, 500, 640, **CALIDA)
    c0, c1, c2 = mix("#ffd25a", "#ff8a3a", caliente), mix("#f0a020", "#e0501e", caliente), mix("#9a5a0a", "#7a1e08", caliente)
    if caliente > 0:
        z(f'<ellipse cx="250" cy="330" rx="250" ry="310" fill="{z.rad((250, 330), 300, [(0.6, "#ff7a2a", 0.5 * caliente), (1, "#ff7a2a", 0)])}"/>')
    z(f'<path d="{GRANO}" fill="{z.rad((200, 220), 420, [(0, c0), (0.55, c1), (1, c2)])}"/>')
    cl = z.clip(GRANO)
    z(f'<g clip-path="{cl}">',
      f'<path d="M250 605 Q195 530 200 440 Q210 360 250 330 Q290 360 300 440 Q305 530 250 605 Z" fill="{z.rad((250, 450), 170, [(0, "#fff4d0"), (0.7, "#f6dc90"), (1, "#e8b84a", 0.6)])}"/>',
      '<path d="M250 590 Q205 520 212 430" stroke="#c89a3a" stroke-width="5" fill="none" opacity="0.5"/>',
      f'<path d="{GRANO}" fill="{z.lin((80, 0), (440, 0), [(0, "#ffffff", 0.0), (0.7, "#000000", 0.0), (1, "#3a1400", 0.45)])}"/>',
      '</g>',
      '<path d="M150 150 Q190 70 270 62" stroke="#ffffff" stroke-width="22" fill="none" opacity="0.6" stroke-linecap="round"/>',
      '<ellipse cx="160" cy="240" rx="16" ry="40" fill="#ffffff" opacity="0.45" transform="rotate(12 160 240)"/>',
      f'<path d="M395 180 Q430 330 388 470" stroke="{z.rim}" stroke-width="7" fill="none" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def grano_corte(n="grano_corte", vapor=False):
    """El grano abierto por la mitad (500×640): cáscara gruesa, almidón por dentro y una gota de agua en el centro.
    vapor=True: la gota es vapor (burbujas) y flechas cortas que empujan la cáscara desde dentro."""
    z = Lz(n, 500, 640, **CALIDA)
    z(f'<path d="{GRANO}" fill="{z.rad((200, 220), 420, [(0, "#ffcf50"), (0.6, "#e8961a"), (1, "#8a4a08")])}"/>')
    dentro = GRANO_IN
    z(f'<path d="{dentro}" fill="{z.rad((240, 300), 300, [(0, "#fffaf0"), (0.7, "#f6e8c6"), (1, "#e8cf98")])}"/>')
    r = random.Random(3)
    cl = z.clip(dentro)
    z(f'<g clip-path="{cl}">')
    for _ in range(60):   # gránulos de almidón
        z(f'<circle cx="{F(r.uniform(110, 390))}" cy="{F(r.uniform(80, 560))}" r="{F(r.uniform(6, 16))}" fill="#e8d6a8" opacity="{r.uniform(0.35, 0.7):.2f}"/>')
    z('</g>')
    if not vapor:
        z(f'<path d="M250 230 Q300 300 300 340 Q300 392 250 392 Q200 392 200 340 Q200 300 250 230 Z" fill="{z.rad((235, 320), 100, [(0, "#c8f0ff"), (0.6, "#4aa8e8"), (1, "#1a5aa8")])}"/>',
          '<ellipse cx="230" cy="330" rx="12" ry="22" fill="#ffffff" opacity="0.75"/>')
    else:
        z(f'<ellipse cx="250" cy="320" rx="120" ry="160" fill="{z.rad((250, 320), 160, [(0, "#ffffff", 0.95), (0.7, "#d8f0ff", 0.75), (1, "#d8f0ff", 0.0)])}"/>')
        for _ in range(18):
            x, y, rr = r.uniform(170, 330), r.uniform(200, 450), r.uniform(10, 24)
            z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="none" stroke="#7ac8f0" stroke-width="4" opacity="0.8"/>')
        for a in range(0, 360, 45):
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            x0, y0, x1, y1 = 250 + 120 * ca, 320 + 150 * sa, 250 + 175 * ca, 320 + 220 * sa
            z(f'<path d="M{F(x0)} {F(y0)} L{F(x1)} {F(y1)}" stroke="#e8402a" stroke-width="12" stroke-linecap="round"/>',
              f'<circle cx="{F(x1)}" cy="{F(y1)}" r="12" fill="#e8402a"/>')
    z('<path d="M150 150 Q190 70 270 62" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.45" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def palomita(n="palomita", sem=1, pata=False):
    """Palomita reventada (700×640): espuma blanca en lóbulos con trozos de cáscara dorada.
    pata=True: recién reventada, con la «pata» de almidón que sale hacia abajo a la izquierda y empuja."""
    z = Lz(n, 700, 640, **CALIDA)
    r = random.Random(sem)
    if pata:
        z(f'<path d="M300 380 Q250 470 170 560 Q150 590 190 600 Q240 600 300 520 Q350 450 370 390 Z" fill="{z.lin((150, 600), (370, 380), [(0, "#f4ead0"), (1, "#ffffff")])}"/>',
          '<path d="M190 580 Q250 520 300 430" stroke="#d8c8a0" stroke-width="6" fill="none" opacity="0.6"/>')
    lob = [(350, 300, 170), (230, 260, 120), (470, 250, 125), (300, 160, 110), (440, 380, 110), (250, 390, 100)]
    for cx, cy, rr in lob:
        d = _blob(cx, cy, rr, 9, r, 0.12)
        z(f'<path d="{d}" fill="{z.rad((cx - rr * 0.35, cy - rr * 0.4), rr * 1.4, [(0, "#ffffff"), (0.55, "#fbf4e2"), (1, "#d8c49a")])}"/>',
          f'<path d="{d}" fill="none" stroke="#c8b080" stroke-width="3" opacity="0.4"/>')
    for _ in range(7):   # trozos de cáscara
        x, y, a = r.uniform(240, 470), r.uniform(200, 420), r.uniform(0, 180)
        z(f'<path d="M{F(x)} {F(y)} q22 -18 46 -4 q-10 20 -40 18 z" fill="#e8961a" transform="rotate({F(a)} {F(x)} {F(y)})"/>')
    z('<path d="M220 180 Q260 120 330 110" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.8" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def grano_revienta(n="grano_revienta"):
    """La cáscara se abre en una grieta y asoma la espuma blanca (500×640)."""
    z = Lz(n, 500, 640, **CALIDA)
    z(f'<path d="{GRANO}" fill="{z.rad((200, 220), 420, [(0, "#ffb04a"), (0.55, "#e8601e"), (1, "#7a2008")])}"/>')
    r = random.Random(7)
    z(f'<path d="{_blob(250, 200, 180, 10, r, 0.15)}" fill="{z.rad((210, 180), 220, [(0, "#ffffff"), (0.6, "#fbf2dc"), (1, "#d8c49a")])}"/>',
      '<path d="M95 330 L150 300 L185 345 L235 310 L280 350 L330 305 L370 345 L425 310" stroke="#5a1a04" stroke-width="9" fill="none" stroke-linejoin="round"/>',
      '<path d="M170 140 Q220 90 290 88" stroke="#ffffff" stroke-width="12" fill="none" opacity="0.8" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def olla(n="olla"):
    """Olla de metal con tapa entreabierta, de lado (900×640), sin marcas."""
    z = Lz(n, 900, 640, **CALIDA)
    cuerpo = "M150 220 L750 220 L720 560 Q710 600 660 600 L240 600 Q190 600 180 560 Z"
    z(f'<path d="{cuerpo}" fill="{z.lin((150, 0), (750, 0), [(0, "#5a6068"), (0.25, "#c8d0d8"), (0.45, "#8a929c"), (1, "#2a2e34")])}"/>',
      '<rect x="60" y="250" width="110" height="34" rx="16" fill="#2a2a2e"/><rect x="730" y="250" width="110" height="34" rx="16" fill="#2a2a2e"/>',
      f'<ellipse cx="450" cy="220" rx="300" ry="44" fill="{z.lin((0, 180), (0, 260), [(0, "#e8eef4"), (1, "#7a828c")])}"/>',
      '<ellipse cx="450" cy="222" rx="270" ry="32" fill="#1a1c20"/>',
      '<path d="M240 300 Q260 460 250 560" stroke="#ffffff" stroke-width="18" fill="none" opacity="0.35" stroke-linecap="round"/>')
    z(f'<g transform="rotate(-14 160 170)"><ellipse cx="450" cy="170" rx="310" ry="40" fill="{z.lin((0, 130), (0, 210), [(0, "#f0f4f8"), (1, "#6a727c")])}"/>',
      '<ellipse cx="450" cy="120" rx="50" ry="22" fill="#2a2a2e"/><rect x="430" y="120" width="40" height="40" fill="#2a2a2e"/></g>')
    z.guardar(textura=True)
    return _a(n)


def placa(n="placa"):
    """Fondo de sartén/placa al rojo visto de lado (1200×300): metal oscuro con brillo naranja."""
    z = Lz(n, 1200, 300, **CALIDA)
    z(f'<rect x="0" y="90" width="1200" height="210" rx="20" fill="{z.lin((0, 90), (0, 300), [(0, "#3a3a40"), (1, "#141418")])}"/>',
      f'<rect x="0" y="80" width="1200" height="40" rx="12" fill="{z.lin((0, 80), (0, 120), [(0, "#ffb070"), (0.5, "#ff5a1e"), (1, "#8a1a08")])}"/>',
      f'<ellipse cx="600" cy="90" rx="600" ry="90" fill="{z.rad((600, 90), 600, [(0, "#ff8a3a", 0.55), (1, "#ff8a3a", 0)])}"/>')
    z.guardar(textura=True)
    return _a(n)


def manometro(n="manometro"):
    """Manómetro (reloj de presión) sin aguja (600×600): esfera clara, zona roja a la derecha. La aguja la pone el montaje."""
    z = Lz(n, 600, 600, **SALA)
    z(f'<circle cx="300" cy="300" r="280" fill="{z.lin((0, 20), (0, 580), [(0, "#e8ecf0"), (0.5, "#9aa2ac"), (1, "#3a3e44")])}"/>',
      '<circle cx="300" cy="300" r="236" fill="#fbf8f0"/>',
      '<path d="M300 300 L{0} {1} A230 230 0 0 1 {2} {3} Z" fill="#e8402a" opacity="0.85"/>'.format(F(300 + 230 * math.cos(math.radians(-20))), F(300 + 230 * math.sin(math.radians(-20))),
                                                                                                F(300 + 230 * math.cos(math.radians(45))), F(300 + 230 * math.sin(math.radians(45)))),
      '<circle cx="300" cy="300" r="190" fill="#fbf8f0"/>')
    for k in range(11):
        a = math.radians(135 + k * 27)
        z(f'<path d="M{F(300 + 200 * math.cos(a))} {F(300 + 200 * math.sin(a))} L{F(300 + 228 * math.cos(a))} {F(300 + 228 * math.sin(a))}" stroke="#2a2a2e" stroke-width="8"/>')
    z(f'<circle cx="300" cy="300" r="236" fill="{z.rad((220, 200), 300, [(0, "#ffffff", 0.35), (0.6, "#ffffff", 0), (1, "#000000", 0.2)])}"/>',
      '<path d="M140 180 Q200 100 300 90" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.7" stroke-linecap="round"/>')
    z.guardar(textura=True)
    return _a(n)


def cuenco(n="cuenco"):
    """Cuenco lleno de palomitas (800×620), sin marcas."""
    z = Lz(n, 800, 620, **CALIDA)
    r = random.Random(11)
    for k in range(26):
        cx, cy, rr = r.uniform(170, 630), r.uniform(150, 330) - (abs(400 - 0) * 0), r.uniform(50, 80)
        cy = 330 - (1 - abs(cx - 400) / 260) * 140 + r.uniform(-30, 30)
        d = _blob(cx, cy, rr, 8, r, 0.16)
        z(f'<path d="{d}" fill="{z.rad((cx - 20, cy - 25), rr * 1.4, [(0, "#ffffff"), (0.6, "#fbf2dc"), (1, "#d8c090")])}"/>')
        if k % 3 == 0:
            z(f'<path d="M{F(cx)} {F(cy)} q16 -12 30 -2 q-8 14 -28 12 z" fill="#e8961a"/>')
    z(f'<path d="M80 320 L720 320 Q700 560 400 590 Q100 560 80 320 Z" fill="{z.lin((80, 0), (720, 0), [(0, "#a8281e"), (0.3, "#e8503a"), (0.6, "#c0301e"), (1, "#5a120a")])}"/>',
      f'<ellipse cx="400" cy="320" rx="320" ry="30" fill="none" stroke="#f08070" stroke-width="10"/>',
      '<path d="M150 360 Q170 480 260 540" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.4" stroke-linecap="round"/>')
    for k in range(6):
        x = 150 + k * 100
        z(f'<path d="M{x} 340 Q{x + 6} 470 {x + 30 + (k - 2.5) * 6} 560" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.08"/>')
    z.guardar(textura=True)
    return _a(n)


def vapor(n="vapor"):
    """Nube de vapor blanco (700×500) que se puede escalar y desvanecer."""
    z = Lz(n, 700, 500, **SALA)
    r = random.Random(5)
    z('<g filter="url(#blur8)">')
    for cx, cy, rr in ((350, 280, 170), (220, 300, 120), (480, 300, 130), (300, 180, 110), (430, 170, 100)):
        z(f'<path d="{_blob(cx, cy, rr, 9, r, 0.12)}" fill="#ffffff" opacity="0.75"/>')
    z('</g>')
    z.guardar(textura=False)
    return _a(n)


def bg_fogon(L, sem=1301):
    """Cocina de noche vista de cerca: azulejos oscuros, la luz naranja del fuego abajo y una encimera a y≈1420."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#1a1418"), (0.6, "#2a1e1a"), (1, "#3a2216"))))
    for y in range(0, 1420, 120):
        for x in range(-60 * ((y // 120) % 2), w, 120):
            c = mix("#2a2228", "#3a2e30", r.random())
            L.add(f'<rect x="{x + 4}" y="{y + 4}" width="112" height="112" rx="6" fill="{c}"/>',
                  f'<path d="M{x + 10} {y + 14} L{x + 60} {y + 14}" stroke="#ffffff" stroke-width="3" opacity="0.08"/>')
    L.add(f'<rect x="0" y="1420" width="{w}" height="{h - 1420}" fill="{L.lg((0, "#4a3a30"), (0.08, "#2a201a"), (1, "#100c0a"))}"/>',
          f'<rect x="0" y="1412" width="{w}" height="16" fill="#8a7a6a" opacity="0.7"/>')
    L.add(L.luz(540, 1500, 900, 600, "#ff8a3a", 0.55))
    L.add(L.polvo(60, 0, 300, w, 1400, "#ffcf9a", 2.4, 0.5, sem))
    L.add(L.oscuridad(540, 900, 950, 1300, "#07060a", 0.7, 0.0, 0.3))
    return {}


def bg_laboratorio(L, sem=1302):
    """Laboratorio de física oscuro: pared azul noche, una mesa larga a y≈1400 y foco frío arriba."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#0e1426"), (0.7, "#16203a"), (1, "#0a0e1a"))))
    for k in range(6):
        x = 40 + k * 180
        L.add(f'<rect x="{x}" y="300" width="150" height="520" rx="6" fill="#1a2440" opacity="0.8"/>')
        for j in range(4):
            L.add(f'<rect x="{x + 14}" y="{330 + j * 125}" width="{r.uniform(40, 110):.0f}" height="90" rx="4" fill="{r.choice(["#2a3a60", "#3a2a50", "#20405a"])}"/>')
    L.add(f'<rect x="0" y="1400" width="{w}" height="{h - 1400}" fill="{L.lg((0, "#3a4258"), (0.06, "#1e2436"), (1, "#0a0c14"))}"/>',
          f'<rect x="0" y="1392" width="{w}" height="14" fill="#8a94b0" opacity="0.6"/>')
    L.add(L.luz(540, 200, 700, 500, "#9fd8ff", 0.35))
    L.add(L.oscuridad(540, 900, 950, 1300, "#04060c", 0.7, 0.0, 0.3))
    return {}


# =========================================================================== 02 · elefantes
PIEL_E = ("#9a948e", "#6e6862", "#3e3a36")


def _pata(z, x, y_top, y_suelo, ang, ancho, col, delante=True):
    """Pata de elefante: columna casi recta girada `ang` grados desde la cadera, pie redondo con uñas."""
    L = y_suelo - y_top
    g = z.lin((x - ancho / 2, 0), (x + ancho / 2, 0), [(0, col[2]), (0.35, col[0]), (1, col[1] if delante else col[2])])
    a = math.radians(ang)
    fx, fy = x + L * math.sin(a), y_top + L * math.cos(a)
    d = (f"M{F(x - ancho / 2)} {F(y_top)} L{F(x + ancho / 2)} {F(y_top)} L{F(fx + ancho * 0.46)} {F(fy - 20)} "
         f"Q{F(fx + ancho * 0.52)} {F(fy + 6)} {F(fx)} {F(fy + 6)} Q{F(fx - ancho * 0.52)} {F(fy + 6)} {F(fx - ancho * 0.46)} {F(fy - 20)} Z")
    z(f'<path d="{d}" fill="{g}"/>')
    for k in (-1, 0, 1):
        z(f'<ellipse cx="{F(fx + k * ancho * 0.25)}" cy="{F(fy - 4)}" rx="{F(ancho * 0.09)}" ry="8" fill="#e8e0d0" opacity="0.85"/>')
    for k in range(4):
        yy = y_top + L * (0.55 + k * 0.08)
        xx = x + (yy - y_top) * math.tan(a)
        z(f'<path d="M{F(xx - ancho * 0.35)} {F(yy)} q{F(ancho * 0.35)} 8 {F(ancho * 0.7)} 0" stroke="{col[2]}" stroke-width="3" fill="none" opacity="0.5"/>')
    return fx, fy


def elefante(n, fase=0, rayos=False):
    """Elefante africano de perfil mirando a la derecha (1500×1060); patas en dos fases para el paso; pies en y≈1040.
    rayos=True: silueta azulada translúcida con los huesos de las patas en columna (radiografía)."""
    w, h = 1500, 1060
    z = Lz(n, w, h, **SOL)
    col = PIEL_E if not rayos else ("#4a7aa8", "#2a5a88", "#0e2a4a")
    s = 1 if fase == 0 else -1
    suelo = 1040
    if not rayos:
        sombra_suelo(z, 700, suelo - 6, 520)
    # patas de atrás (lejos)
    _pata(z, 440, 600, suelo, -9 * s, 150, col, False)
    _pata(z, 990, 600, suelo, 9 * s, 150, col, False)
    # cuerpo
    cuerpo = "M250 470 Q250 250 470 200 Q700 150 940 215 Q1110 270 1125 430 Q1130 570 1050 645 Q900 735 680 728 Q420 735 315 650 Q250 590 250 470 Z"
    z(f'<path d="{cuerpo}" fill="{z.rad((560, 330), 700, [(0, col[0]), (0.6, col[1]), (1, col[2])])}"/>')
    # cola
    z(f'<path d="M270 420 Q210 520 225 640" stroke="{col[1]}" stroke-width="16" fill="none" stroke-linecap="round"/>',
      f'<path d="M225 630 l-10 40 l14 -6 l6 34 l8 -36 z" fill="#3a3430"/>')
    # cabeza, oreja y trompa
    cab = "M1020 250 Q1120 140 1260 190 Q1380 250 1375 400 Q1372 490 1335 550 Q1300 610 1255 625 Q1170 635 1110 560 Q1040 460 1020 360 Z"
    z(f'<path d="{cab}" fill="{z.rad((1200, 320), 300, [(0, col[0]), (0.7, col[1]), (1, col[2])])}"/>')
    trompa = "M1300 560 Q1360 700 1350 830 Q1345 920 1400 960 L1420 940 Q1385 900 1392 820 Q1400 680 1340 520 Z"
    z(f'<path d="{trompa}" fill="{z.lin((1300, 0), (1420, 0), [(0, col[2]), (0.5, col[0]), (1, col[1])])}"/>')
    for k in range(10):
        yy = 600 + k * 34
        z(f'<path d="M{F(1318 + k * 4)} {yy} q22 6 44 0" stroke="{col[2]}" stroke-width="3" fill="none" opacity="0.55"/>')
    if not rayos:
        z('<path d="M1270 560 Q1330 640 1420 640 Q1440 625 1420 615 Q1340 610 1290 540 Z" fill="#f6efe0"/>',
          '<path d="M1290 566 Q1340 620 1410 628" stroke="#ffffff" stroke-width="5" fill="none" opacity="0.8"/>')
    oreja = "M1090 230 Q910 170 850 320 Q810 500 900 640 Q960 720 1060 660 Q1130 590 1120 430 Q1120 290 1090 230 Z"
    z(f'<path d="{oreja}" fill="{z.rad((960, 380), 300, [(0, mix(col[0], "#c89a8a", 0.25 if not rayos else 0)), (0.7, col[1]), (1, col[2])])}"/>',
      f'<path d="M1060 300 Q960 330 950 460 M1050 400 Q990 450 1000 560" stroke="{col[2]}" stroke-width="5" fill="none" opacity="0.5"/>',
      f'<path d="{oreja}" fill="none" stroke="{col[2]}" stroke-width="6" opacity="0.6"/>')
    if not rayos:
        z('<ellipse cx="1240" cy="370" rx="16" ry="12" fill="#1a1410"/><circle cx="1245" cy="366" r="4" fill="#ffffff"/>',
          '<path d="M1218 352 Q1240 340 1262 352" stroke="#3a3430" stroke-width="5" fill="none"/>')
    # patas de delante (cerca)
    _pata(z, 540, 600, suelo, 9 * s, 170, col, True)
    _pata(z, 1040, 590, suelo, -9 * s, 170, col, True)
    # luz de borde y arrugas
    z(f'<path d="M420 236 Q620 176 880 214" stroke="{z.rim}" stroke-width="10" fill="none" opacity="0.55" stroke-linecap="round"/>')
    for k in range(9):
        x = 420 + k * 70
        z(f'<path d="M{x} 300 q-14 120 6 260" stroke="{col[2]}" stroke-width="3" fill="none" opacity="0.25"/>')
    if rayos:
        def hueso(x0, y0, x1, y1, g=46):
            z(f'<path d="M{x0} {y0} L{x1} {y1}" stroke="#f4f8ff" stroke-width="{g}" stroke-linecap="round" opacity="0.95"/>',
              f'<circle cx="{x0}" cy="{y0}" r="{g * 0.7}" fill="#f4f8ff"/><circle cx="{x1}" cy="{y1}" r="{g * 0.7}" fill="#f4f8ff"/>')
        for x in (540, 1040):
            hueso(x, 640, x + 4, 800)
            hueso(x + 4, 830, x + 8, 985, 40)
        for x in (440, 990):
            hueso(x, 600, x - 2, 790, 40)
            hueso(x - 2, 820, x - 4, 980, 34)
        z('<path d="M380 470 Q700 380 1080 450" stroke="#f4f8ff" stroke-width="28" fill="none" opacity="0.7" stroke-dasharray="40 14"/>')
    z.guardar(textura=True)
    return _a(n)


def hipopotamo(n, fase=0):
    """Hipopótamo de perfil corriendo a la derecha (1100×640) con las cuatro patas en el aire (fase 0) o recogidas (1)."""
    w, h = 1100, 640
    z = Lz(n, w, h, **SOL)
    col = ("#8a6a72", "#6a4c56", "#3a2830")
    def pata(x, y, ang, L=200, g=90):
        a = math.radians(ang)
        fx, fy = x + L * math.sin(a), y + L * math.cos(a)
        z(f'<path d="M{x} {y} L{F(fx)} {F(fy)}" stroke="{z.lin((x - 50, 0), (x + 50, 0), [(0, col[2]), (0.4, col[0]), (1, col[1])])}" stroke-width="{g}" stroke-linecap="round"/>',
          f'<ellipse cx="{F(fx)}" cy="{F(fy + g * 0.35)}" rx="{F(g * 0.55)}" ry="{F(g * 0.22)}" fill="{col[2]}"/>')
    k = 1 if fase == 0 else -1
    pata(300, 380, 30 * k); pata(780, 380, -30 * k)
    cuerpo = "M150 300 Q160 150 400 130 Q700 110 880 200 Q930 300 880 400 Q700 470 400 460 Q180 450 150 300 Z"
    z(f'<path d="{cuerpo}" fill="{z.rad((450, 220), 560, [(0, "#b0909a"), (0.6, col[1]), (1, col[2])])}"/>')
    cab = "M820 170 Q960 120 1050 200 Q1090 260 1070 320 Q1040 380 930 380 Q860 370 830 320 Z"
    z(f'<path d="{cab}" fill="{z.rad((930, 220), 220, [(0, "#b8969e"), (0.7, col[1]), (1, col[2])])}"/>',
      '<ellipse cx="940" cy="170" rx="22" ry="16" fill="#6a4c56"/><ellipse cx="980" cy="210" rx="12" ry="9" fill="#1a1012"/>',
      '<circle cx="983" cy="207" r="3" fill="#fff"/><ellipse cx="1050" cy="236" rx="10" ry="7" fill="#2a1a1e"/>',
      '<path d="M960 330 Q1010 350 1060 320" stroke="#3a2830" stroke-width="5" fill="none"/>',
      f'<path d="M400 136 Q700 116 870 204" stroke="{z.rim}" stroke-width="8" fill="none" opacity="0.5"/>',
      '<path d="M160 280 Q120 300 110 330" stroke="#6a4c56" stroke-width="14" fill="none" stroke-linecap="round"/>')
    pata(380, 400, 25 * k, 180, 100); pata(720, 400, -25 * k, 180, 100)
    z.guardar(textura=True)
    return _a(n)


def pata_corte(n="pata_corte"):
    """Pata de elefante abierta de lado (700×1100): huesos en columna, uno encima de otro, que acaban de puntillas
    sobre un cojín blando (el «tacón») detrás; pie en y≈1060."""
    w, h = 700, 1100
    z = Lz(n, w, h, **SOL)
    pata = "M200 0 L520 0 L540 760 Q560 900 600 980 Q620 1060 520 1064 L170 1064 Q80 1060 120 960 Q170 860 180 760 Z"
    z(f'<path d="{pata}" fill="{z.lin((150, 0), (560, 0), [(0, "#5a544e"), (0.4, "#a49e98"), (1, "#4a4440")])}"/>')
    cl = z.clip(pata)
    z(f'<g clip-path="{cl}"><path d="{pata}" fill="#e8b0a0" opacity="0.55"/>',
      f'<path d="M150 880 Q300 820 470 900 Q560 960 560 1064 L150 1064 Z" fill="{z.rad((380, 980), 250, [(0, "#fff0b8"), (0.7, "#f0d070"), (1, "#c89a3a")])}"/>')
    r = random.Random(2)
    for _ in range(26):
        z(f'<circle cx="{F(r.uniform(200, 540))}" cy="{F(r.uniform(900, 1050))}" r="{F(r.uniform(8, 18))}" fill="#fff8d8" opacity="0.6"/>')
    z('</g>')
    def hueso(x0, y0, x1, y1, g):
        z(f'<path d="M{x0} {y0} L{x1} {y1}" stroke="#f6f0e0" stroke-width="{g}" stroke-linecap="round"/>',
          f'<path d="M{x0 - g * 0.3} {y0} L{x1 - g * 0.3} {y1}" stroke="#ffffff" stroke-width="{g * 0.25}" stroke-linecap="round" opacity="0.7"/>',
          f'<path d="M{x0 + g * 0.35} {y0} L{x1 + g * 0.35} {y1}" stroke="#b8a888" stroke-width="{g * 0.18}" stroke-linecap="round" opacity="0.6"/>')
    hueso(350, -20, 352, 420, 110)
    hueso(352, 470, 356, 760, 90)
    hueso(356, 800, 330, 880, 70)
    for k, (dx, L) in enumerate(((-60, 120), (0, 140), (60, 120))):
        hueso(300 + dx * 0.4, 900, 230 + dx, 900 + L, 34)
    z(f'<path d="{pata}" fill="none" stroke="#2a2622" stroke-width="6" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def resorte(n="resorte"):
    """Muelle metálico (300×700)."""
    z = Lz(n, 300, 700, **SALA)
    d = "M150 20"
    for k in range(10):
        y = 40 + k * 62
        d += f" Q{280} {y + 15} 150 {y + 31} Q20 {y + 46} 150 {y + 62}"
    z(f'<path d="{d}" stroke="{z.lin((0, 0), (300, 0), [(0, "#4a5058"), (0.4, "#e8eef4"), (1, "#3a3e44")])}" stroke-width="26" fill="none" stroke-linecap="round"/>',
      f'<path d="{d}" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.35" transform="translate(-6 -4)"/>')
    z.guardar(textura=False)
    return _a(n)


def pilar(n="pilar"):
    """Columna de piedra (360×1000), pie en y≈990."""
    z = Lz(n, 360, 1000, **SOL)
    z(f'<rect x="60" y="80" width="240" height="840" fill="{z.lin((60, 0), (300, 0), [(0, "#8a8278"), (0.35, "#e8e0d2"), (1, "#6a6258")])}"/>')
    for k in range(5):
        x = 90 + k * 45
        z(f'<path d="M{x} 90 L{x} 910" stroke="#6a6258" stroke-width="5" opacity="0.35"/>')
    for y, hh in ((20, 70), (920, 70)):
        z(f'<rect x="20" y="{y}" width="320" height="{hh}" rx="8" fill="{z.lin((20, 0), (340, 0), [(0, "#7a7268"), (0.35, "#f0e8da"), (1, "#5a5248")])}"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_sabana(L, sem=1303):
    """Sabana africana al atardecer suave: cielo cálido, montes azulados, acacias y hierba seca; suelo a y≈1380."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#7ab4e0"), (0.4, "#f0d8a8"), (0.62, "#f6c27a"), (1, "#c8803a"))))
    L.add(L.brillo(760, 820, 260, 260, "#fff2c8", 0.9))
    L.add(f'<path d="M-20 1120 Q160 1020 330 1080 Q520 980 700 1070 Q880 1000 1100 1080 L1100 1300 L-20 1300 Z" fill="#9a8aa8" opacity="0.55"/>')
    L.add(L.bruma(1180, 220, "#f6d8a8", 0.5))
    L.add(f'<path d="M-20 1260 Q300 1230 540 1250 Q800 1270 1100 1240 L1100 1940 L-20 1940 Z" fill="{L.lg((0, "#d8a850"), (0.2, "#b88a3a"), (1, "#6a4a1e"))}"/>')
    for x, s in ((160, 1.0), (880, 0.7), (620, 0.45)):
        y = 1265 - 10 * s
        L.add(f'<path d="M{x} {y} L{x + 6 * s:.0f} {y - 260 * s:.0f}" stroke="#3a2a1a" stroke-width="{14 * s:.0f}"/>',
              f'<ellipse cx="{x + 6 * s:.0f}" cy="{y - 270 * s:.0f}" rx="{170 * s:.0f}" ry="{40 * s:.0f}" fill="#4a5a2a"/>',
              f'<ellipse cx="{x - 10 * s:.0f}" cy="{y - 290 * s:.0f}" rx="{120 * s:.0f}" ry="{26 * s:.0f}" fill="#5e7034"/>')
    for _ in range(260):
        x, y = r.uniform(-20, w), r.uniform(1260, h)
        hh = 10 + (y - 1260) * 0.05
        L.add(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(-6, 6):.0f} {-hh:.0f}" stroke="{r.choice(["#e8c070", "#a07a30", "#c89a48"])}" stroke-width="3" opacity="0.7"/>')
    L.add(L.oscuridad(540, 900, 950, 1300, "#2a1406", 0.45, 0.0, 0.3))
    return {}


# =========================================================================== 03 · el Mary Celeste
def bergantin(n="bergantin", velas=1.0):
    """Bergantín de dos palos de perfil, proa a la derecha (1400×1300): casco oscuro con franja clara, velas cuadradas
    a medio poner en el trinquete y cangreja en el mayor; línea de flotación a y≈1180. Sin nombre ni bandera."""
    w, h = 1400, 1300
    z = Lz(n, w, h, **MAR)
    # palos y jarcia
    for x, top in ((520, 80), (900, 40)):
        z(f'<path d="M{x} 1060 L{x + 10} {top}" stroke="#4a3220" stroke-width="22"/>')
    z('<path d="M1000 980 L1380 760" stroke="#4a3220" stroke-width="14"/>',
      '<path d="M910 60 L1380 760 M530 100 L1380 760 M910 60 L200 1000 M530 100 L230 980" stroke="#2a1e14" stroke-width="3" opacity="0.7"/>')
    # velas del trinquete (cuadradas, una recogida)
    vela = z.lin((0, 0), (0, 600), [(0, "#f6ecd6"), (1, "#c8b894")])
    for k, (y0, y1, ww) in enumerate(((120, 300, 300), (320, 520, 360), (540, 760, 400))):
        if k == 0 and velas < 1:
            z(f'<rect x="{905 - ww / 2}" y="{y0}" width="{ww}" height="22" rx="10" fill="#d8ccb0"/>')
            continue
        z(f'<path d="M{905 - ww / 2} {y0} L{905 + ww / 2} {y0} Q{905 + ww / 2 + 30} {(y0 + y1) / 2} {905 + ww / 2 + 10} {y1} L{905 - ww / 2 + 10} {y1} Q{905 - ww / 2 + 30} {(y0 + y1) / 2} {905 - ww / 2} {y0} Z" fill="{vela}"/>',
          f'<path d="M{905 - ww / 2 + 30} {y0 + 30} Q{905} {y0 + 50} {905 + ww / 2 - 20} {y0 + 30}" stroke="#a89a7a" stroke-width="4" fill="none" opacity="0.5"/>',
          f'<rect x="{905 - ww / 2 - 10}" y="{y0 - 8}" width="{ww + 20}" height="14" rx="6" fill="#4a3220"/>')
    # vela cangreja del mayor (trapecio) y foques
    z(f'<path d="M530 200 L300 260 L250 960 L520 980 Z" fill="{vela}"/>',
      '<path d="M500 260 Q420 600 470 940" stroke="#a89a7a" stroke-width="4" fill="none" opacity="0.5"/>',
      f'<path d="M1010 200 L1360 760 L1040 760 Z" fill="{vela}" opacity="0.95"/>',
      '<path d="M250 980 L560 980" stroke="#4a3220" stroke-width="16"/>')
    # casco
    casco = "M120 1000 L1240 980 Q1320 990 1360 940 Q1340 1080 1200 1200 Q900 1240 400 1230 Q200 1220 150 1120 Q120 1060 120 1000 Z"
    z(f'<path d="{casco}" fill="{z.lin((0, 980), (0, 1230), [(0, "#3a2a1e"), (0.5, "#1e1612"), (1, "#0e0a08")])}"/>')
    cl = z.clip(casco)
    z(f'<g clip-path="{cl}"><rect x="100" y="1030" width="1300" height="30" fill="#e8dcc0"/>')
    for k in range(14):
        x = 140 + k * 82
        z(f'<path d="M{x} 1000 L{x + 6} 1240" stroke="#000000" stroke-width="3" opacity="0.3"/>')
    z('</g>',
      '<path d="M130 996 L1240 976 Q1320 986 1360 936" stroke="#8a6a4a" stroke-width="10" fill="none"/>',
      f'<path d="M140 990 L1230 972" stroke="{z.rim}" stroke-width="4" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def bote(n="bote"):
    """Bote salvavidas de madera, de lado (900×360), proa a la derecha."""
    z = Lz(n, 900, 360, **MAR)
    casco = "M40 120 L860 110 Q840 260 700 320 Q450 350 200 320 Q70 280 40 120 Z"
    z(f'<path d="{casco}" fill="{z.lin((0, 110), (0, 340), [(0, "#c88a4a"), (0.5, "#8a5a2a"), (1, "#4a2e14")])}"/>')
    for k in range(4):
        y = 150 + k * 45
        z(f'<path d="M{60 + k * 25} {y} Q450 {y + 30} {840 - k * 40} {y - 10}" stroke="#5a3a1a" stroke-width="4" fill="none" opacity="0.6"/>')
    z('<path d="M40 120 L860 110" stroke="#e8c890" stroke-width="12"/>',
      '<path d="M300 120 L300 90 M600 116 L600 86" stroke="#6a4a2a" stroke-width="14"/>',
      f'<path d="M80 130 Q300 150 520 140" stroke="{z.rim}" stroke-width="5" fill="none" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def barril(n="barril"):
    """Barril de roble con aros de hierro, de pie (420×560), apoyo abajo."""
    z = Lz(n, 420, 560, **CALIDA)
    cuerpo = "M70 40 Q30 280 70 520 L350 520 Q390 280 350 40 Z"
    z(f'<path d="{cuerpo}" fill="{z.lin((40, 0), (380, 0), [(0, "#4a2a14"), (0.35, "#b8743a"), (0.6, "#8a5226"), (1, "#3a200e")])}"/>')
    for k in range(7):
        x = 90 + k * 40
        z(f'<path d="M{x} 44 Q{x + (x - 210) * 0.18} 280 {x} 516" stroke="#3a200e" stroke-width="3" fill="none" opacity="0.6"/>')
    for y, sx in ((90, 0.93), (200, 1.0), (360, 1.0), (470, 0.93)):
        z(f'<path d="M{210 - 160 * sx} {y} Q210 {y + 16} {210 + 160 * sx} {y}" stroke="#2a2a2e" stroke-width="16" fill="none"/>',
          f'<path d="M{210 - 150 * sx} {y - 4} Q160 {y + 6} 120 {y + 4}" stroke="#9aa0a8" stroke-width="4" fill="none" opacity="0.7"/>')
    z(f'<ellipse cx="210" cy="40" rx="140" ry="26" fill="{z.lin((0, 14), (0, 66), [(0, "#c8884a"), (1, "#6a3a1a")])}"/>',
      '<ellipse cx="210" cy="40" rx="140" ry="26" fill="none" stroke="#2a2a2e" stroke-width="10"/>')
    z.guardar(textura=True)
    return _a(n)


def bomba(n="bomba", desmontada=False):
    """Bomba de achique de mano, de madera y hierro (400×800). desmontada: el pistón y la palanca sueltos en el suelo."""
    z = Lz(n, 600 if desmontada else 400, 800, **CALIDA)
    tubo = z.lin((120, 0), (280, 0), [(0, "#3a200e"), (0.4, "#a8703a"), (1, "#2a160a")])
    z(f'<rect x="130" y="180" width="140" height="600" rx="12" fill="{tubo}"/>',
      '<rect x="120" y="200" width="160" height="22" fill="#2a2a2e"/><rect x="120" y="700" width="160" height="22" fill="#2a2a2e"/>',
      '<path d="M270 300 L340 300 L340 340" stroke="#4a4e54" stroke-width="30" fill="none"/>')
    if not desmontada:
        z('<path d="M200 180 L200 60" stroke="#4a4e54" stroke-width="20"/>',
          '<path d="M40 110 L360 40" stroke="#5a3a1e" stroke-width="26" stroke-linecap="round"/>',
          '<circle cx="200" cy="80" r="16" fill="#2a2a2e"/>')
    else:
        z('<g transform="rotate(70 460 700)"><path d="M300 700 L620 700" stroke="#5a3a1e" stroke-width="26" stroke-linecap="round"/></g>',
          '<path d="M360 770 L560 740" stroke="#4a4e54" stroke-width="20" stroke-linecap="round"/>',
          '<circle cx="480" cy="760" r="20" fill="#2a2a2e"/>',
          '<ellipse cx="200" cy="180" rx="70" ry="16" fill="#140a04"/>')
    z(f'<path d="M140 190 L140 770" stroke="{z.rim}" stroke-width="5" opacity="0.5"/>')
    z.guardar(textura=True)
    return _a(n)


def baul(n="baul"):
    """Baúl de marinero abierto con ropa doblada (700×560), apoyo abajo."""
    z = Lz(n, 700, 560, **CALIDA)
    z(f'<path d="M70 200 L630 200 L600 30 L100 30 Z" fill="{z.lin((0, 30), (0, 200), [(0, "#8a5a2e"), (1, "#4a2a12")])}"/>',
      '<path d="M100 30 L600 30" stroke="#2a2a2e" stroke-width="16"/><path d="M120 60 L580 60" stroke="#c8a070" stroke-width="4" opacity="0.5"/>')
    z(f'<rect x="60" y="200" width="580" height="320" rx="14" fill="{z.lin((60, 0), (640, 0), [(0, "#3a200e"), (0.3, "#8a5a2e"), (1, "#2a160a")])}"/>')
    for x, c in ((150, "#e8e0cc"), (300, "#4a5a7a"), (450, "#a8463a")):
        z(f'<rect x="{x - 10}" y="150" width="150" height="70" rx="12" fill="{c}"/><path d="M{x} 175 L{x + 130} 175" stroke="#000" stroke-width="3" opacity="0.2"/>')
    z('<rect x="60" y="200" width="580" height="30" fill="#2a2a2e"/>', '<rect x="60" y="460" width="580" height="24" fill="#2a2a2e"/>',
      '<rect x="320" y="240" width="60" height="70" rx="8" fill="#c89a3a"/>',
      f'<path d="M70 250 L70 500" stroke="{z.rim}" stroke-width="5" opacity="0.4"/>')
    z.guardar(textura=True)
    return _a(n)


def muneca(n="muneca"):
    """Muñeca de trapo antigua sentada (400×520), vestido de cuadros y pelo de lana; apoyo abajo."""
    z = Lz(n, 400, 520, **CALIDA)
    sombra_suelo(z, 200, 505, 150)
    z(f'<path d="M110 500 Q90 360 150 280 L250 280 Q310 360 290 500 Z" fill="{z.lin((90, 0), (310, 0), [(0, "#6a2a2a"), (0.4, "#c0504a"), (1, "#5a1e1e")])}"/>')
    for k in range(5):
        z(f'<path d="M{120 + k * 40} 300 L{110 + k * 45} 500" stroke="#f0d8c0" stroke-width="4" opacity="0.5"/>')
    z('<path d="M120 480 Q60 470 40 500" stroke="#f0dcc0" stroke-width="40" stroke-linecap="round"/><path d="M280 480 Q340 470 360 500" stroke="#f0dcc0" stroke-width="40" stroke-linecap="round"/>',
      '<path d="M150 300 Q90 360 110 420" stroke="#e8c8a8" stroke-width="34" stroke-linecap="round" fill="none"/><path d="M250 300 Q310 360 290 420" stroke="#e8c8a8" stroke-width="34" stroke-linecap="round" fill="none"/>',
      f'<circle cx="200" cy="190" r="100" fill="{z.rad((170, 160), 120, [(0, "#fff0dc"), (1, "#d8b898")])}"/>',
      '<path d="M100 170 Q110 70 200 80 Q290 70 300 170 Q300 120 260 110 Q200 100 140 110 Q100 120 100 170 Z" fill="#a8582a"/>',
      '<circle cx="165" cy="190" r="9" fill="#2a1a10"/><circle cx="235" cy="190" r="9" fill="#2a1a10"/>',
      '<path d="M175 235 Q200 250 225 235" stroke="#a8463a" stroke-width="5" fill="none"/>',
      '<circle cx="145" cy="220" r="14" fill="#f0a090" opacity="0.6"/><circle cx="255" cy="220" r="14" fill="#f0a090" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def provisiones(n="provisiones"):
    """Sacos y cajas de madera de comida, apilados (900×620), apoyo abajo."""
    z = Lz(n, 900, 620, **CALIDA)
    for x, y, ww, hh in ((40, 300, 360, 300), (420, 360, 300, 240), (200, 80, 300, 220)):
        z(f'<rect x="{x}" y="{y}" width="{ww}" height="{hh}" fill="{z.lin((x, 0), (x + ww, 0), [(0, "#5a3a1a"), (0.4, "#b8844a"), (1, "#4a2e14")])}"/>')
        for k in range(1, 4):
            z(f'<path d="M{x} {y + hh * k / 4} L{x + ww} {y + hh * k / 4}" stroke="#3a200e" stroke-width="4"/>')
        z(f'<rect x="{x}" y="{y}" width="{ww}" height="{hh}" fill="none" stroke="#2a160a" stroke-width="8"/>')
    for cx in (760, 620):
        z(f'<path d="M{cx - 110} 610 Q{cx - 130} 420 {cx - 60} 340 Q{cx} 300 {cx + 60} 340 Q{cx + 130} 420 {cx + 110} 610 Z" fill="{z.rad((cx - 30, 400), 220, [(0, "#e8d4a8"), (0.7, "#b89a68"), (1, "#7a6040")])}"/>',
          f'<path d="M{cx - 50} 345 Q{cx} 320 {cx + 50} 345" stroke="#6a5030" stroke-width="10" fill="none"/>')
    z.guardar(textura=True)
    return _a(n)


def mapa_atlantico(n="mapa_atlantico"):
    """Carta náutica antigua del Atlántico (1000×1100), sin texto: costa de América a la izquierda, Europa y África a la derecha,
    las Azores en el centro (x≈560, y≈470) y la ruta punteada de Nueva York (x≈120, y≈300) hacia el Mediterráneo (x≈930, y≈560)."""
    z = Lz(n, 1000, 1100, **SALA)
    z(f'<rect x="20" y="20" width="960" height="1060" rx="10" fill="{z.rad((450, 450), 760, [(0, "#f6e8c6"), (0.7, "#e8d2a0"), (1, "#b89058")])}"/>')
    tierra = "#c8a46a"
    z(f'<path d="M20 120 Q120 160 140 260 Q160 330 110 420 Q80 520 150 640 Q200 760 140 900 L20 1000 Z" fill="{tierra}"/>',
      f'<path d="M980 100 Q860 140 850 260 Q880 380 820 450 Q860 520 950 540 Q880 600 840 700 Q800 850 900 1000 L980 1050 Z" fill="{tierra}"/>',
      '<path d="M20 120 Q120 160 140 260 Q160 330 110 420 Q80 520 150 640 Q200 760 140 900" stroke="#8a6a3a" stroke-width="4" fill="none"/>',
      '<path d="M980 100 Q860 140 850 260 Q880 380 820 450 Q860 520 950 540 Q880 600 840 700 Q800 850 900 1000" stroke="#8a6a3a" stroke-width="4" fill="none"/>')
    for x, y, r in ((520, 450, 12), (560, 470, 16), (600, 490, 11), (585, 520, 9)):
        z(f'<ellipse cx="{x}" cy="{y}" rx="{r * 1.6}" ry="{r}" fill="{tierra}" stroke="#8a6a3a" stroke-width="3"/>')
    for k in range(9):
        z(f'<path d="M{20 + k * 120} 20 L{20 + k * 120} 1080 M20 {20 + k * 130} L980 {20 + k * 130}" stroke="#8a6a3a" stroke-width="1.5" opacity="0.3"/>')
    z('<circle cx="760" cy="880" r="80" fill="none" stroke="#8a6a3a" stroke-width="3" opacity="0.6"/>',
      '<path d="M760 790 L775 880 L760 970 L745 880 Z M670 880 L760 865 L850 880 L760 895 Z" fill="#8a6a3a" opacity="0.6"/>')
    z.guardar(textura=True)
    return _a(n)


def bg_cubierta(L, sem=1304):
    """Cubierta del barco vacía al amanecer gris: tablas que se pierden hacia la proa, la borda a los lados, el palo y el mar; suelo a y≈1450."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#5a6a80"), (0.35, "#a8b4c0"), (0.5, "#d8d4c8"), (0.52, "#4a6a88"), (1, "#2a3e54"))))
    L.add(L.brillo(780, 960, 300, 120, "#fff4d8", 0.7))
    for _ in range(40):
        x = r.uniform(-20, w)
        L.add(f'<path d="M{x:.0f} {r.uniform(1000, 1100):.0f} q20 -5 40 0" stroke="#d8e4f0" stroke-width="2" fill="none" opacity="0.5"/>')
    # cubierta en perspectiva
    L.add(f'<path d="M-100 1940 L380 1040 L700 1040 L1180 1940 Z" fill="{L.lg((0, "#8a6a4a"), (1, "#4a3220"))}"/>')
    for k in range(-6, 7):
        L.add(f'<path d="M{540 + k * 26} 1040 L{540 + k * 110} 1940" stroke="#2a1a0e" stroke-width="3" opacity="0.6"/>')
    for k in range(8):
        y = 1040 + (k / 8) ** 1.6 * 900
        L.add(f'<path d="M0 {y:.0f} L{w} {y:.0f}" stroke="#2a1a0e" stroke-width="2" opacity="0.25"/>')
    # bordas
    for s in (-1, 1):
        x0, x1 = (380, -100) if s < 0 else (700, 1180)
        L.add(f'<path d="M{x0} 1040 L{x1} 1940 L{x1} 1500 L{x0} 990 Z" fill="#3a2414"/>',
              f'<path d="M{x0} 990 L{x1} 1500" stroke="#8a6a4a" stroke-width="18"/>')
    L.add(f'<rect x="510" y="200" width="60" height="860" fill="{L.lg((0, "#5a3a20"), (1, "#3a2414"), x2=1, y2=0)}"/>',
          '<path d="M540 200 L-50 1100 M540 200 L1130 1100 M540 400 L-50 1300 M540 400 L1130 1300" stroke="#1e140c" stroke-width="4" opacity="0.6"/>')
    L.add(L.bruma(1000, 160, "#d8dce0", 0.4))
    L.add(L.oscuridad(540, 1000, 950, 1300, "#0a0e14", 0.5, 0.0, 0.3))
    return {}


def bg_bodega(L, sem=1305):
    """Bodega oscura de madera: vigas curvas, un farol que da luz cálida y agua en el suelo (y≈1500)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#140c08"), (0.5, "#2a1a10"), (1, "#0e0806"))))
    for k in range(8):
        x = -60 + k * 170
        L.add(f'<path d="M{x} 1940 Q{x - 40} 900 {x + 60} 200" stroke="#3a2416" stroke-width="40" fill="none"/>',
              f'<path d="M{x + 12} 1940 Q{x - 28} 900 {x + 72} 200" stroke="#6a4a2a" stroke-width="6" fill="none" opacity="0.6"/>')
    for y in range(240, 1500, 90):
        L.add(f'<path d="M0 {y} Q540 {y - 40} {w} {y}" stroke="#1a0e08" stroke-width="5" fill="none" opacity="0.7"/>')
    L.add(f'<rect x="0" y="1480" width="{w}" height="{h - 1480}" fill="{L.lg((0, "#2a3a40"), (1, "#0a1014"))}" opacity="0.92"/>')
    for _ in range(30):
        x = r.uniform(0, w)
        L.add(f'<path d="M{x:.0f} {r.uniform(1490, 1800):.0f} q30 -6 60 0" stroke="#ffcf8a" stroke-width="3" fill="none" opacity="0.4"/>')
    L.add(L.luz(760, 520, 500, 500, "#ffb15e", 0.6))
    L.add(L.polvo(80, 0, 200, w, 1500, "#ffd8a0", 2.4, 0.5, sem))
    L.add(L.oscuridad(540, 960, 900, 1200, "#050302", 0.8, 0.0, 0.25))
    return {}


def bg_mar_abierto(L, sem=1306):
    """Atlántico abierto con mar de fondo y cielo gris; horizonte a y≈1000; olas cada vez más grandes hacia abajo."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#3a4a60"), (0.4, "#8a9aac"), (0.52, "#c8ccd0"), (0.521, "#2a4a68"), (1, "#0a1a2a"))))
    for x, y, s in ((200, 420, 1.0), (760, 300, 1.3), (520, 640, 0.8)):
        L.add(f'<ellipse cx="{x}" cy="{y}" rx="{260 * s:.0f}" ry="{60 * s:.0f}" fill="#d8dce4" opacity="0.5"/>',
              f'<ellipse cx="{x + 60}" cy="{y - 30 * s:.0f}" rx="{160 * s:.0f}" ry="{50 * s:.0f}" fill="#e8ecf0" opacity="0.45"/>')
    L.add(L.brillo(780, 900, 300, 120, "#fff4d8", 0.6))
    y = 1010
    k = 0
    while y < h + 60:
        amp = 4 + (y - 1000) * 0.03
        d = f"M-40 {y:.0f}"
        for x in range(-40, w + 120, 120):
            d += f" q30 {-amp:.0f} 60 0 t60 0"
        L.add(f'<path d="{d}" stroke="#d8e8f4" stroke-width="{1 + (y - 1000) * 0.006:.1f}" fill="none" opacity="{0.25 + 0.3 * (k % 2):.2f}"/>')
        y += 14 + (y - 1000) * 0.08
        k += 1
    L.add(L.bruma(1000, 120, "#dfe4ea", 0.45))
    L.add(L.oscuridad(540, 960, 950, 1300, "#02060c", 0.55, 0.0, 0.3))
    return {}


def bg_camarote(L, sem=1307):
    """Camarote del capitán: pared de tablas, ojo de buey con luz gris, litera y suelo de madera a y≈1450."""
    w, h = L.w, L.h
    L.add(L.rect(L.lg((0, "#3a2616"), (1, "#22160c"))))
    for k in range(14):
        L.add(f'<path d="M0 {120 + k * 95} L{w} {120 + k * 95}" stroke="#1a0e06" stroke-width="5" opacity="0.7"/>',
              f'<path d="M0 {124 + k * 95} L{w} {124 + k * 95}" stroke="#6a4a2a" stroke-width="2" opacity="0.4"/>')
    L.add('<circle cx="760" cy="620" r="150" fill="#2a1a0e"/><circle cx="760" cy="620" r="120" fill="#a8b8c8"/>',
          '<path d="M640 700 Q760 660 880 700 L880 760 L640 760 Z" fill="#4a6a88" opacity="0.8"/>',
          '<circle cx="760" cy="620" r="120" fill="none" stroke="#c89a4a" stroke-width="16"/>')
    L.add(L.luz(760, 620, 360, 360, "#dfe8f0", 0.4))
    L.add(f'<rect x="0" y="1450" width="{w}" height="{h - 1450}" fill="{L.lg((0, "#6a4a2a"), (1, "#2a1a0e"))}"/>',
          f'<rect x="40" y="1060" width="420" height="80" rx="10" fill="#4a2e18"/><rect x="50" y="1010" width="400" height="60" rx="20" fill="#c8b898"/>')
    L.add(L.oscuridad(540, 960, 900, 1200, "#050302", 0.7, 0.0, 0.3))
    return {}


CAPITAN = _pj(nombre="capitan", peinado="peinado60", pelo="#3a2a1e", barba="#3a2a1e", top=mat("#1e2a44", "#3a4a6a", "#0e1424"), prenda="chaqueta",
              pant=mat("#2a2a30"), edad=38, calzado="zapato", bota=mat("#1a1410"))
ESPOSA = _pj(nombre="esposa", fem=True, peinado="mono", pelo="#4a2e1c", top=mat("#5a3a5a", "#8a6a8a", "#2a1a2a"), prenda="jersey",
             pant=mat("#3a2a3a"), edad=30, piel=PIEL4, iris="#3d5a7a")
NINA = _pj(nombre="nina", fem=True, peinado="nino", pelo="#7a4a26", top=mat("#e8dcc0", "#fff6e0", "#b8a888"), prenda="jersey",
           pant=mat("#8a6a8a"), edad=3, piel=PIEL4)
MARINEROS = [_pj(nombre=f"mar{i}", peinado=p, pelo=c, barba=b, top=mat(t), prenda="jersey", pant=mat("#2e3440"), edad=e, piel=pi,
                 calzado="zapato", bota=mat("#2a1d14"))
             for i, (p, c, b, t, e, pi) in enumerate((("corto", "#2a1d14", "#2a1d14", "#2a3a5a", 30, PIEL2),
                                                        ("rizado", "#1a120c", None, "#6a2a22", 24, dict(b="#8d5a3b", s="#5e3a25", l="#b98262")),
                                                        ("peinado60", "#8a6a3a", "#8a6a3a", "#3a4a3a", 42, dict(b="#e3b08c", s="#b07656", l="#f4cfae"))))]


def generar(dirsvg):
    if not os.path.exists(os.path.join(dirsvg, "bg_hd189.svg")):   # el arte anterior (500 piezas) solo la primera vez
        T03.generar(dirsvg)
    ilus.OUT = dirsvg
    # 01
    grano(); grano("grano_rojo", 0.85); grano_corte(); grano_corte("grano_corte_vapor", True); grano_revienta()
    palomita("palomita", 1); palomita("palomita_b", 4); palomita("palomita_pata", 2, pata=True)
    olla(); placa(); manometro(); cuenco(); vapor()
    # 02
    elefante("elefante_a", 0); elefante("elefante_b", 1); elefante("elefante_rayos", 0, rayos=True)
    hipopotamo("hipo_a", 0); hipopotamo("hipo_b", 1); pata_corte(); resorte(); pilar()
    # 03
    bergantin(); bergantin("bergantin_b", 0.5); bote(); barril(); baul(); provisiones(); muneca(); bomba(); bomba("bomba_suelta", True); mapa_atlantico()
    _a(busto("capitan", CAPITAN, "neutra", luz=SALA)); _a(busto("esposa", ESPOSA, "neutra", ang=3, luz=SALA)); 
    for i, pj in enumerate(MARINEROS):
        T25.p_de_pie(f"marinero_{i + 1}", pj, 0, "neutra", 0, luz=MAR)
    fondos = ((bg_fogon, "bg_fogon"), (bg_laboratorio, "bg_laboratorio"), (bg_sabana, "bg_sabana"), (bg_cubierta, "bg_cubierta"),
              (bg_bodega, "bg_bodega"), (bg_mar_abierto, "bg_mar_abierto"), (bg_camarote, "bg_camarote"))
    for i, (f, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9950 + i * 13)
        f(L)
        L.guardar(dirsvg, nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
