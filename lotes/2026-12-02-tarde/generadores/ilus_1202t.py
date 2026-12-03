"""Ilustraciones del lote 2026-12-02-tarde (Agente 20:00 (Jorge)), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1201t.generar`, que trae el del vídeo largo y los lotes 25-11..01-12) y añade solo
las piezas nuevas: 01 el hielo flota · 02 Neptuno cumplió un año · 03 Napoleón no era bajito.
Uso: python3 ilus_1202t.py DIR_SVG"""
import importlib.util, math, os, random, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL4, mix  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1201t", os.path.join(RAIZ, "lotes", "2026-12-01-tarde", "generadores", "ilus_1201t.py"))
T01 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T01)
T25 = T01.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


# =========================================================================== 01 · el hielo flota
def cubito(n="cubito"):
    """Cubito de hielo en perspectiva: caras azuladas translúcidas, aristas brillantes, burbujas dentro."""
    w, h = 420, 420
    z = Lz(n, w, h, **FRIO)
    sombra_suelo(z, 210, 395, 170, 18, op=0.25)
    top = "M70 120 L250 60 L370 130 L190 195 Z"
    izq = "M70 120 L190 195 L190 380 L70 300 Z"
    der = "M190 195 L370 130 L370 310 L190 380 Z"
    z(f'<path d="{izq}" fill="{z.lin((70, 0), (190, 0), [(0, "#9fd6f0", 0.85), (1, "#5fa8d0", 0.85)])}"/>',
      f'<path d="{der}" fill="{z.lin((190, 0), (370, 0), [(0, "#7cc0e4", 0.85), (1, "#3f86b8", 0.9)])}"/>',
      f'<path d="{top}" fill="{z.lin((70, 60), (370, 190), [(0, "#f4fcff", 0.95), (1, "#b8e4f8", 0.9)])}"/>')
    r = random.Random(7)
    for _ in range(14):
        x, y = r.uniform(110, 340), r.uniform(200, 340)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(3, 9))}" fill="#ffffff" opacity="{r.uniform(0.25, 0.6):.2f}"/>')
    z(f'<path d="M95 300 L95 140 M120 150 L240 90" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity="0.7"/>',
      f'<path d="{top}" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.8"/>',
      f'<path d="M190 195 L190 380" stroke="#e8f8ff" stroke-width="4" opacity="0.7"/>',
      f'<path d="M210 220 L330 175 L330 260" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.35" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def vaso(n="vaso", frente=False):
    """Vaso de cristal con agua (detrás) o su capa de delante (agua translúcida y brillos) para meter cosas dentro."""
    w, h = 520, 760
    z = Lz(n, w, h, **SALA)
    agua = 250
    cuerpo = "M70 40 L450 40 L410 720 Q260 745 110 720 Z"
    if not frente:
        sombra_suelo(z, 260, 728, 210, 22, op=0.35)
        z(f'<path d="{cuerpo}" fill="#dff3ff" opacity="0.18"/>',
          f'<path d="M{70 + (agua - 40) * 40 / 680} {agua} L{450 - (agua - 40) * 40 / 680} {agua} L410 720 Q260 745 110 720 Z" '
          f'fill="{z.lin((0, agua), (0, 720), [(0, "#5ab4e6", 0.55), (1, "#1f6fa8", 0.75)])}"/>',
          f'<ellipse cx="260" cy="{agua}" rx="{(380 - (agua - 40) * 80 / 680) / 2}" ry="22" fill="#9ad8f6" opacity="0.8"/>')
    else:
        z(f'<path d="M{70 + (agua - 40) * 40 / 680 + 4} {agua + 4} L{450 - (agua - 40) * 40 / 680 - 4} {agua + 4} L408 716 Q260 740 112 716 Z" '
          f'fill="{z.lin((0, agua), (0, 720), [(0, "#4aa6dc", 0.30), (1, "#1a5f96", 0.40)])}"/>',
          f'<path d="M{70 + (agua - 40) * 40 / 680} {agua} Q260 {agua + 26} {450 - (agua - 40) * 40 / 680} {agua}" stroke="#e8f8ff" stroke-width="5" fill="none" opacity="0.8"/>',
          f'<path d="{cuerpo}" fill="none" stroke="#f4fbff" stroke-width="7" opacity="0.75"/>',
          f'<path d="M110 70 L140 690" stroke="#ffffff" stroke-width="16" opacity="0.35" stroke-linecap="round"/>',
          f'<path d="M400 80 L380 600" stroke="#ffffff" stroke-width="6" opacity="0.25" stroke-linecap="round"/>',
          f'<ellipse cx="260" cy="40" rx="190" ry="20" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.7"/>')
    z.guardar()
    return _a(n)


def crisol(n="crisol", frente=False):
    """Olla de fundición con metal derretido naranja (detrás) o el borde de delante; un bloque sólido se hunde dentro."""
    w, h = 720, 560
    z = Lz(n, w, h, **SALA)
    hierro = mat("#3a3a40", "#7a7a84", "#141418")
    if not frente:
        sombra_suelo(z, 360, 530, 300, 26)
        z(f'<path d="M60 120 L660 120 L610 500 Q360 540 110 500 Z" fill="{z.lin((60, 0), (660, 0), [(0, hierro["l"]), (0.5, hierro["b"]), (1, hierro["s"])])}"/>',
          f'<ellipse cx="360" cy="120" rx="300" ry="62" fill="#1a1a1e"/>',
          f'<ellipse cx="360" cy="135" rx="272" ry="50" fill="{z.rad((360, 135), 280, [(0, "#fff2a0"), (0.45, "#ffa21e"), (1, "#c2400a")])}"/>')
    else:
        z(f'<path d="M60 120 A300 62 0 0 0 660 120 L660 150 A300 66 0 0 1 60 150 Z" fill="{hierro["b"]}"/>',
          f'<path d="M80 150 A290 60 0 0 0 640 150" stroke="#ffb040" stroke-width="6" fill="none" opacity="0.5"/>',
          f'<ellipse cx="360" cy="135" rx="272" ry="50" fill="#ff8a10" opacity="0.35"/>')
    z.guardar()
    return _a(n)


def lingote(n="lingote"):
    """Bloque de metal sólido gris, de canto."""
    w, h = 300, 200
    z = Lz(n, w, h, **SALA)
    z(f'<path d="M30 70 L210 40 L280 80 L100 115 Z" fill="#c8ccd4"/>',
      f'<path d="M30 70 L100 115 L100 180 L30 140 Z" fill="#7a8088"/>',
      f'<path d="M100 115 L280 80 L280 145 L100 180 Z" fill="{z.lin((100, 0), (280, 0), [(0, "#9aa0a8"), (1, "#5a6068")])}"/>',
      f'<path d="M40 72 L205 45" stroke="#ffffff" stroke-width="4" opacity="0.7"/>')
    z.guardar()
    return _a(n)


def molecula_agua(n="mol_agua"):
    """Molécula de agua: oxígeno rojo grande y dos hidrógenos blancos en V (104,5°)."""
    w, h = 300, 260
    z = Lz(n, w, h, **SALA)
    for hx, hy in ((70, 175), (230, 175)):
        z(f'<circle cx="{hx}" cy="{hy}" r="52" fill="{z.rad((hx - 15, hy - 18), 60, [(0, "#ffffff"), (1, "#b8c4d0")])}"/>')
    z(f'<circle cx="150" cy="105" r="88" fill="{z.rad((125, 80), 100, [(0, "#ff8a7a"), (0.6, "#e0302a"), (1, "#8a1410")])}"/>',
      f'<ellipse cx="122" cy="72" rx="26" ry="16" fill="#ffffff" opacity="0.55"/>')
    z.guardar()
    return _a(n)


def _mol(z, x, y, a, s=1.0, op=1.0):
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    for dx in (-1, 1):
        hx, hy = x + s * (dx * 30 * ca - 26 * sa), y + s * (dx * 30 * sa + 26 * ca)
        z(f'<circle cx="{F(hx)}" cy="{F(hy)}" r="{F(13 * s)}" fill="#eef3f8" opacity="{op}"/>')
    z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(22 * s)}" fill="#e0402e" opacity="{op}"/><circle cx="{F(x - 7 * s)}" cy="{F(y - 7 * s)}" r="{F(7 * s)}" fill="#ffb0a0" opacity="{op * 0.8}"/>')


def red_hielo(n="red_hielo"):
    """Red hexagonal del hielo: moléculas en los vértices de hexágonos, puentes de hidrógeno discontinuos y huecos grandes."""
    w, h = 1000, 1000
    z = Lz(n, w, h, **FRIO)
    R = 120
    pts = set()
    for fila in range(-1, 6):
        for col in range(-1, 6):
            cx = 110 + col * R * 1.732 + (fila % 2) * R * 0.866
            cy = 110 + fila * R * 1.5
            for k in range(6):
                a = math.radians(60 * k + 30)
                pts.add((round(cx + R * math.cos(a)), round(cy + R * math.sin(a))))
            hexd = "M" + " L".join(f"{F(cx + R * math.cos(math.radians(60 * k + 30)))} {F(cy + R * math.sin(math.radians(60 * k + 30)))}" for k in range(6)) + " Z"
            z(f'<path d="{hexd}" fill="#0a2a44" opacity="0.25" stroke="#7df9ff" stroke-width="4" stroke-dasharray="14 12"/>')
    r = random.Random(3)
    for x, y in pts:
        if -40 < x < w + 40 and -40 < y < h + 40:
            _mol(z, x, y, r.uniform(0, 360), 1.0)
    z.guardar(textura=False)
    return _a(n)


def agua_liquida(n="agua_liquida"):
    """Moléculas de agua líquida: apretadas y desordenadas, sin huecos."""
    w, h = 1000, 1000
    z = Lz(n, w, h, **SALA)
    r = random.Random(11)
    pts = []
    while len(pts) < 150:
        x, y = r.uniform(20, 980), r.uniform(20, 980)
        if all((x - a) ** 2 + (y - b) ** 2 > 68 ** 2 for a, b in pts):
            pts.append((x, y))
    for x, y in pts:
        _mol(z, x, y, r.uniform(0, 360), 1.0)
    z.guardar(textura=False)
    return _a(n)


def bg_mar_iceberg(L, sem=1202):
    """Mar polar en sección: cielo frío arriba, línea del agua a y=720, punta pequeña del iceberg fuera y masa enorme bajo el agua."""
    w, h = L.w, L.h
    yw = 720
    L.add(L.rect(L.lg((0, "#7aa8d0"), (1, "#d8ecf6")), h=yw + 10))
    L.add(L.luz(300, 300, 300, 220, "#ffffff", 0.35))
    L.add(L.rect(L.lg((0, "#2a7ab0"), (0.4, "#0f4a7a"), (1, "#031a30")), y=yw, h=h - yw))
    # rayos de luz bajo el agua
    for k in range(6):
        x = 80 + k * 190
        L.add(f'<path d="M{x} {yw} L{x + 60} {yw} L{x + 220} {h} L{x + 100} {h} Z" fill="#9ad8ff" opacity="0.07"/>')
    # masa sumergida (≈9/10)
    sub = "M330 720 L250 900 L180 1150 L240 1420 L380 1640 L560 1700 L740 1600 L860 1380 L900 1120 L820 880 L730 720 Z"
    L.add(f'<path d="{sub}" fill="{L.lg((0, "#bfe8fa"), (0.5, "#7ac0e4"), (1, "#3a86b4"), x2=1, y2=1)}" opacity="0.85"/>')
    L.add(f'<path d="M330 720 L250 900 L180 1150 L240 1420" stroke="#e8f8ff" stroke-width="6" fill="none" opacity="0.5"/>')
    # punta (≈1/10) fuera
    top = "M330 722 L400 620 L470 560 L560 590 L640 540 L700 640 L730 722 Z"
    L.add(f'<path d="{top}" fill="{L.lg((0, "#ffffff"), (1, "#cdeefc"), x2=1, y2=1)}"/>',
          f'<path d="M400 620 L470 560 L560 590 L640 540" stroke="#ffffff" stroke-width="6" fill="none"/>',
          f'<path d="M560 590 L600 722" stroke="#a8d8f0" stroke-width="5" opacity="0.7"/>')
    # línea del agua
    L.add(f'<path d="M0 {yw} Q270 {yw - 10} 540 {yw} T1080 {yw}" stroke="#e8f8ff" stroke-width="5" fill="none" opacity="0.8"/>')
    return {}


def bg_lago_invierno(L, sem=1203):
    """Lago helado en sección: bosque nevado arriba, capa de hielo, agua por capas (más fría arriba) y fondo con piedras."""
    w, h = L.w, L.h
    yi = 640
    L.add(L.rect(L.lg((0, "#4a6a90"), (1, "#c8d8e8")), h=yi))
    r = random.Random(sem)
    for k in range(14):
        x = r.uniform(-40, w + 40)
        hh = r.uniform(160, 300)
        L.add(f'<path d="M{x:.0f} {yi - 40 - hh:.0f} L{x - hh * 0.32:.0f} {yi - 30} L{x + hh * 0.32:.0f} {yi - 30} Z" fill="#1e3a3a" opacity="0.85"/>',
              f'<path d="M{x:.0f} {yi - 40 - hh:.0f} L{x - hh * 0.12:.0f} {yi - 40 - hh * 0.6:.0f} L{x + hh * 0.1:.0f} {yi - 40 - hh * 0.62:.0f} Z" fill="#f4f8fc"/>')
    L.add(f'<path d="M-20 {yi - 40} Q540 {yi - 70} {w + 20} {yi - 40} L{w + 20} {yi} L-20 {yi} Z" fill="#f0f6fa"/>')
    # hielo
    L.add(f'<rect x="-20" y="{yi}" width="{w + 40}" height="70" fill="{L.lg((0, "#ffffff"), (1, "#a8dcf4"))}"/>',
          f'<path d="M-20 {yi + 70} L{w + 20} {yi + 70}" stroke="#e8f8ff" stroke-width="4"/>')
    for k in range(7):
        x = r.uniform(40, w - 40)
        L.add(f'<path d="M{x:.0f} {yi + 5} L{x + 30:.0f} {yi + 35} L{x + 10:.0f} {yi + 65}" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.7"/>')
    # agua por capas
    L.add(f'<rect x="-20" y="{yi + 70}" width="{w + 40}" height="{h - yi - 70}" fill="{L.lg((0, "#3a8ab8"), (0.5, "#1e5a8a"), (1, "#0e2e4e"))}"/>')
    # fondo
    L.add(f'<path d="M-20 1700 Q300 1650 600 1690 T{w + 20} 1680 L{w + 20} {h} L-20 {h} Z" fill="#2a2a22"/>')
    for k in range(18):
        x = r.uniform(0, w)
        L.add(f'<ellipse cx="{x:.0f}" cy="{r.uniform(1700, 1880):.0f}" rx="{r.uniform(20, 60):.0f}" ry="{r.uniform(12, 30):.0f}" fill="#4a4a3a" opacity="0.8"/>')
    for k in range(5):
        x = r.uniform(60, w - 60)
        L.add(f'<path d="M{x:.0f} 1700 Q{x - 30:.0f} 1600 {x + 10:.0f} 1500 Q{x + 40:.0f} 1450 {x + 20:.0f} 1380" stroke="#2a5a3a" stroke-width="10" fill="none" opacity="0.8"/>')
    return {}


def pez(n, color=("#c8a040", "#f0d080", "#7a5a10"), fr=0):
    """Pez de lago de perfil (mirando a la derecha); fr alterna la cola."""
    w, h = 420, 220
    z = Lz(n, w, h, **SALA)
    b, l, s = color
    cola = "M95 110 L20 55 L35 110 L20 165 Z" if fr == 0 else "M95 110 L25 70 L30 110 L15 150 Z"
    z(f'<path d="{cola}" fill="{s}"/>',
      f'<path d="M80 110 Q150 30 300 60 Q390 85 400 110 Q390 140 300 160 Q150 190 80 110 Z" fill="{z.lin((0, 40), (0, 180), [(0, l), (0.5, b), (1, s)])}"/>',
      f'<path d="M180 62 Q220 20 260 58" fill="{s}"/><path d="M200 160 Q230 195 250 158" fill="{s}"/>',
      f'<circle cx="345" cy="98" r="13" fill="#141414"/><circle cx="349" cy="94" r="4" fill="#ffffff"/>',
      f'<path d="M300 70 Q285 110 300 150" stroke="{s}" stroke-width="5" fill="none"/>')
    for k in range(5):
        z(f'<path d="M{150 + k * 28} 95 q10 10 0 20" stroke="{l}" stroke-width="3" fill="none" opacity="0.6"/>')
    z.guardar()
    return _a(n)


def termometro(n="termometro"):
    """Termómetro con escala y bulbo; la columna marca unos 4 °C."""
    w, h = 220, 760
    z = Lz(n, w, h, **SALA)
    z(f'<rect x="70" y="30" width="80" height="600" rx="40" fill="#f4f8fc" stroke="#9aa4b0" stroke-width="5"/>',
      f'<circle cx="110" cy="660" r="70" fill="{z.rad((90, 640), 80, [(0, "#ff8a7a"), (1, "#b01810")])}"/>',
      f'<rect x="96" y="420" width="28" height="250" rx="14" fill="#d8241a"/>')
    for k in range(9):
        y = 90 + k * 60
        z(f'<path d="M150 {y} L{185 if k % 2 == 0 else 172} {y}" stroke="#4a525c" stroke-width="5"/>')
    z(f'<rect x="80" y="50" width="16" height="560" rx="8" fill="#ffffff" opacity="0.6"/>')
    z.guardar()
    return _a(n)


def botella(n, rota=False):
    """Botella de cristal con agua helada: entera o reventada (grietas, trozos y el hielo asomando)."""
    w, h = 340, 820
    z = Lz(n, w, h, **FRIO)
    sombra_suelo(z, 170, 795, 130, 16)
    cuerpo = "M130 40 L210 40 L210 190 Q290 240 290 330 L290 760 Q170 800 50 760 L50 330 Q50 240 130 190 Z"
    z(f'<path d="{cuerpo}" fill="{z.lin((50, 0), (290, 0), [(0, "#4a9a6a", 0.55), (0.5, "#8ad0a0", 0.45), (1, "#2a6a48", 0.6)])}"/>',
      f'<path d="M58 360 L282 360 L282 755 Q170 790 58 755 Z" fill="{z.lin((0, 360), (0, 780), [(0, "#e8f8ff", 0.9), (1, "#a8dcf4", 0.9)])}"/>',
      f'<rect x="120" y="20" width="100" height="40" rx="8" fill="#c8a040"/>',
      f'<path d="M80 300 L80 740" stroke="#ffffff" stroke-width="12" opacity="0.45" stroke-linecap="round"/>')
    if rota:
        for d in ("M90 380 L140 470 L110 560 L160 650", "M250 420 L200 500 L240 590 L190 700", "M170 360 L175 450 L150 520",
                  "M60 600 L120 610 L100 680"):
            z(f'<path d="{d}" stroke="#ffffff" stroke-width="6" fill="none"/><path d="{d}" stroke="#1a3a2a" stroke-width="2" fill="none"/>')
        z(f'<path d="M282 520 L330 500 L320 560 Z" fill="#e8f8ff"/><path d="M290 520 L310 600 L285 610 Z" fill="#7ac8a0" opacity="0.8"/>',
          f'<path d="M30 500 L58 470 L58 540 Z" fill="#7ac8a0" opacity="0.8"/>')
    z.guardar()
    return _a(n)


# =========================================================================== 02 · Neptuno
def planeta(n, c1, c2, c3, bandas=True, mancha=False, anillo=False):
    """Planeta con bandas suaves, terminador y halo de atmósfera."""
    w = h = 800
    z = Lz(n, w, h, **SOL)
    c = (400, 400)
    R = 330
    cl = z.clip(f"M{400 - R} 400 A{R} {R} 0 1 0 {400 + R} 400 A{R} {R} 0 1 0 {400 - R} 400 Z")
    z(f'<circle cx="400" cy="400" r="{R + 40}" fill="{z.rad(c, R + 40, [(0.8, c2, 0.5), (1, c2, 0)])}"/>',
      f'<circle cx="400" cy="400" r="{R}" fill="{z.rad((300, 300), R * 1.4, [(0, c1), (0.55, c2), (1, c3)])}"/>')
    if bandas:
        r = random.Random(len(n))
        z(f'<g clip-path="{cl}">')
        for k in range(9):
            y = 140 + k * 62 + r.uniform(-12, 12)
            z(f'<path d="M0 {F(y)} Q400 {F(y + r.uniform(-20, 20))} 800 {F(y)}" stroke="{mix(c1, "#ffffff", 0.3) if k % 2 else c3}" '
              f'stroke-width="{F(r.uniform(10, 30))}" fill="none" opacity="{r.uniform(0.12, 0.3):.2f}"/>')
        if mancha:
            z(f'<ellipse cx="470" cy="470" rx="70" ry="38" fill="#0e1e5a" opacity="0.8"/><ellipse cx="480" cy="440" rx="40" ry="10" fill="#ffffff" opacity="0.7"/>',
              f'<path d="M300 300 Q340 290 380 305" stroke="#ffffff" stroke-width="8" fill="none" opacity="0.6"/>')
        z(f'<circle cx="400" cy="400" r="{R}" fill="{z.lin((200, 200), (700, 700), [(0, "#000000", 0), (0.55, "#000000", 0.05), (1, "#000010", 0.75)])}"/></g>')
    if anillo:
        z(f'<ellipse cx="400" cy="400" rx="120" ry="380" fill="none" stroke="#cfefff" stroke-width="6" opacity="0.35" transform="rotate(-8 400 400)"/>')
    z.guardar(textura=False)
    return _a(n)


def telescopio(n="telescopio"):
    """Telescopio refractor de latón del siglo XIX sobre su montura de madera, apuntando arriba a la derecha."""
    w, h = 760, 860
    z = Lz(n, w, h, **SALA)
    sombra_suelo(z, 300, 830, 230, 24)
    mad = mat("#6a4424", "#a8783e", "#2e1a0a")
    for x0, x1 in ((300, 120), (300, 470), (300, 300)):
        z(f'<path d="M{x0} 520 L{x1} 820" stroke="{mad["b"]}" stroke-width="26" stroke-linecap="round"/>')
    z(f'<rect x="260" y="470" width="80" height="80" rx="10" fill="#3a2a1a"/>')
    lat = mat("#b8862a", "#ffe08a", "#5a3a0a")
    z(f'<g transform="rotate(-38 300 470)">',
      f'<rect x="120" y="420" width="600" height="80" rx="16" fill="{z.lin((0, 420), (0, 500), [(0, lat["l"]), (0.45, lat["b"]), (1, lat["s"])])}"/>',
      f'<rect x="680" y="405" width="70" height="110" rx="12" fill="{z.lin((0, 405), (0, 515), [(0, lat["l"]), (1, lat["s"])])}"/>',
      f'<rect x="60" y="440" width="70" height="40" rx="8" fill="#2a2a2a"/>',
      f'<rect x="280" y="410" width="18" height="100" fill="{lat["s"]}"/><rect x="480" y="410" width="18" height="100" fill="{lat["s"]}"/>',
      f'<path d="M140 432 L700 432" stroke="#ffffff" stroke-width="6" opacity="0.45"/>',
      '</g>')
    z.guardar()
    return _a(n)


def mapa_cielo(n="mapa_cielo"):
    """Hoja de cálculos: papel viejo con órbitas dibujadas, cifras y una cruz donde debía estar el planeta."""
    w, h = 800, 600
    z = Lz(n, w, h, **SALA)
    z(f'<rect x="20" y="20" width="760" height="560" rx="10" fill="{z.lin((0, 0), (800, 600), [(0, "#f4e8c8"), (1, "#d8c498")])}"/>')
    for rr in (90, 160, 240, 330):
        z(f'<ellipse cx="300" cy="320" rx="{rr}" ry="{rr * 0.55}" fill="none" stroke="#5a4428" stroke-width="3" opacity="0.7"/>')
    z(f'<circle cx="300" cy="320" r="18" fill="#c8862a"/>')
    r = random.Random(5)
    for k in range(9):
        y = 60 + k * 26
        z(f'<path d="M520 {y} q{r.uniform(20, 60):.0f} -8 {r.uniform(120, 220):.0f} 0" stroke="#3a2a18" stroke-width="3" fill="none" opacity="0.6"/>')
    z(f'<path d="M600 430 l40 40 m0 -40 l-40 40" stroke="#b01810" stroke-width="9"/><circle cx="620" cy="450" r="40" fill="none" stroke="#b01810" stroke-width="5"/>')
    z.guardar()
    return _a(n)


# =========================================================================== 03 · Napoleón
NAP = _pj(nombre="nap", peinado="corto", pelo="#3a2a1c", top=mat("#1e2e5a", "#3a508a", "#0e1630"), prenda="abrigo",
          pant=mat("#e8e2d4", "#ffffff", "#a8a294"), calzado="bota", bota=mat("#1a1612"), edad=45, piel=PIEL4)
GRAN = _pj(nombre="gran", peinado="corto", pelo="#2a1a10", barba="#2a1a10", top=mat("#1e2e5a", "#3a508a", "#0e1630"), prenda="abrigo",
           pant=mat("#e8e2d4", "#ffffff", "#a8a294"), calzado="bota", bota=mat("#1a1612"), edad=30)
FRANC = [_pj(nombre="fr1", peinado="corto", pelo="#4a3020", top=mat("#6a4a2a", "#9a7448", "#3a2614"), prenda="abrigo", pant=mat("#5a5048"), edad=35, piel=PIEL2),
         _pj(nombre="fr2", peinado="peinado60", pelo="#2a1a10", top=mat("#3a4a3a", "#5a6c5a", "#1a241a"), prenda="chaqueta", pant=mat("#4a4038"), edad=28),
         _pj(nombre="fr3", fem=True, peinado="mono", pelo="#5a3a22", top=mat("#8a2a2a", "#b85050", "#4a1010"), prenda="chaqueta", pant=mat("#3a3040"), edad=32, piel=PIEL4)]
LEV = _pj(nombre="lev", peinado="peinado60", pelo="#2a2018", top=mat("#1e1e24", "#3a3a44", "#0a0a0e"), prenda="abrigo", edad=35)
GAL = _pj(nombre="gal", peinado="corto", pelo="#6a5a48", barba="#6a5a48", top=mat("#2a2a30", "#4a4a54", "#121216"), prenda="abrigo", edad=34)
GLL = _pj(nombre="gll", peinado="calvo", pelo="#cfc8bc", barba="#d8d2c6", top=mat("#3a2a1e", "#5a4434", "#1a120a"), prenda="abrigo", edad=48)


def _encima(src, dst, svg):
    """Copia la pieza `src` a `dst` añadiendo `svg` encima (sombrero, chaleco, charreteras)."""
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


def _bicornio(cx, cy, ancho, grad_id="bic"):
    """Bicornio negro de lado («en bataille»), con escarapela tricolor; (cx, cy) = centro del ala inferior."""
    a = ancho / 2
    s = ancho / 460
    return (f'<defs><linearGradient id="{grad_id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3a42"/><stop offset="1" stop-color="#0a0a0e"/></linearGradient></defs>'
            f'<path d="M{F(cx - a)} {F(cy - 10 * s)} Q{F(cx - a * 0.55)} {F(cy - 170 * s)} {F(cx)} {F(cy - 190 * s)} Q{F(cx + a * 0.55)} {F(cy - 170 * s)} {F(cx + a)} {F(cy - 10 * s)} '
            f'Q{F(cx)} {F(cy + 30 * s)} {F(cx - a)} {F(cy - 10 * s)} Z" fill="url(#{grad_id})"/>'
            f'<path d="M{F(cx - a * 0.92)} {F(cy - 16 * s)} Q{F(cx)} {F(cy + 14 * s)} {F(cx + a * 0.92)} {F(cy - 16 * s)}" stroke="#6a6a74" stroke-width="{F(6 * s)}" fill="none"/>'
            f'<path d="M{F(cx - a * 0.5)} {F(cy - 140 * s)} Q{F(cx)} {F(cy - 175 * s)} {F(cx + a * 0.4)} {F(cy - 140 * s)}" stroke="#ffffff" stroke-width="{F(5 * s)}" fill="none" opacity="0.25"/>'
            f'<circle cx="{F(cx + a * 0.38)}" cy="{F(cy - 70 * s)}" r="{F(30 * s)}" fill="#c8202a"/><circle cx="{F(cx + a * 0.38)}" cy="{F(cy - 70 * s)}" r="{F(20 * s)}" fill="#ffffff"/>'
            f'<circle cx="{F(cx + a * 0.38)}" cy="{F(cy - 70 * s)}" r="{F(10 * s)}" fill="#1e3a8a"/>')


def _colbac(cx, cy, ancho, grad_id="col"):
    """Gorro alto de piel de oso de los granaderos de la Guardia; (cx, cy) = centro de la base."""
    a = ancho / 2
    hh = ancho * 1.35
    r = random.Random(int(cx))
    pelos = "".join(f'<path d="M{F(cx + r.uniform(-a, a) * 0.9)} {F(cy - r.uniform(0.1, 0.95) * hh)} l{F(r.uniform(-6, 6))} {F(r.uniform(10, 22))}" stroke="#4a4a52" stroke-width="2" opacity="0.6"/>' for _ in range(40))
    return (f'<defs><linearGradient id="{grad_id}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a2a30"/><stop offset="0.4" stop-color="#16161a"/><stop offset="1" stop-color="#050507"/></linearGradient></defs>'
            f'<path d="M{F(cx - a)} {F(cy)} Q{F(cx - a * 1.15)} {F(cy - hh * 0.7)} {F(cx - a * 0.6)} {F(cy - hh)} Q{F(cx)} {F(cy - hh * 1.1)} {F(cx + a * 0.6)} {F(cy - hh)} '
            f'Q{F(cx + a * 1.15)} {F(cy - hh * 0.7)} {F(cx + a)} {F(cy)} Z" fill="url(#{grad_id})"/>{pelos}'
            f'<path d="M{F(cx - a * 0.2)} {F(cy - hh * 0.2)} Q{F(cx + a * 0.4)} {F(cy - hh * 0.55)} {F(cx + a * 0.5)} {F(cy - hh * 0.95)}" stroke="#c8202a" stroke-width="{F(ancho * 0.05)}" fill="none"/>'
            f'<path d="M{F(cx + a * 0.55)} {F(cy - hh * 0.95)} l{F(ancho * 0.04)} {F(-ancho * 0.35)}" stroke="#c8202a" stroke-width="{F(ancho * 0.1)}" stroke-linecap="round"/>')


def _uniforme(cx, y0, ancho, alto):
    """Chaleco blanco en V, botones dorados y charreteras sobre el abrigo azul."""
    a = ancho / 2
    return (f'<path d="M{F(cx - a * 0.32)} {F(y0)} L{F(cx)} {F(y0 + alto)} L{F(cx + a * 0.32)} {F(y0)} Z" fill="#f2eee4" opacity="0.95"/>'
            + "".join(f'<circle cx="{F(cx + sx * a * 0.18)}" cy="{F(y0 + alto * (0.25 + 0.22 * k))}" r="{F(ancho * 0.022)}" fill="#ffd24a"/>' for k in range(3) for sx in (-1, 1))
            + "".join(f'<ellipse cx="{F(cx + sx * a * 0.86)}" cy="{F(y0 + alto * 0.02)}" rx="{F(ancho * 0.13)}" ry="{F(ancho * 0.05)}" fill="#ffc83a"/>'
                      f'<path d="M{F(cx + sx * a * 0.74)} {F(y0 + alto * 0.04)} l0 {F(ancho * 0.07)} M{F(cx + sx * a * 0.86)} {F(y0 + alto * 0.05)} l0 {F(ancho * 0.08)} M{F(cx + sx * a * 0.98)} {F(y0 + alto * 0.04)} l0 {F(ancho * 0.07)}" stroke="#e0a820" stroke-width="{F(ancho * 0.012)}"/>'
                      for sx in (-1, 1)))


def caricatura(n="caricatura"):
    """Grabado satírico inventado (no copia ninguno): papel viejo, un Napoleón diminuto con un bicornio enorme pataleando sobre un tambor."""
    w, h = 760, 900
    z = Lz(n, w, h, **SALA)
    z(f'<rect x="20" y="20" width="720" height="860" rx="8" fill="{z.lin((0, 0), (760, 900), [(0, "#f2e2bc"), (1, "#d2b884")])}"/>',
      f'<rect x="50" y="50" width="660" height="700" fill="none" stroke="#5a4020" stroke-width="5"/>')
    ink, col = "#3a2410", "#c8202a"
    # tambor
    z(f'<ellipse cx="380" cy="640" rx="140" ry="40" fill="#e8d4a8" stroke="{ink}" stroke-width="5"/>',
      f'<path d="M240 640 L240 720 Q380 770 520 720 L520 640" fill="{col}" opacity="0.6" stroke="{ink}" stroke-width="5"/>')
    # figura diminuta: piernas en patada, brazos al aire, cara enfadada
    z(f'<path d="M360 600 L320 560 M400 600 L460 580" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>',
      f'<path d="M340 470 Q380 440 420 470 L430 600 L330 600 Z" fill="#3a508a" stroke="{ink}" stroke-width="5"/>',
      f'<path d="M340 490 L280 430 M420 490 L490 420" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>',
      f'<circle cx="380" cy="430" r="34" fill="#f4d8b8" stroke="{ink}" stroke-width="5"/>',
      f'<path d="M365 425 l10 6 M395 425 l-10 6 M370 448 q10 -8 20 0" stroke="{ink}" stroke-width="4" fill="none"/>',
      _bicornio(380, 410, 230, "bicar"))
    for k, (x, y) in enumerate(((260, 380), (510, 380), (300, 330), (470, 320))):
        z(f'<path d="M{x} {y} l{-14 if x < 380 else 14} -22" stroke="{ink}" stroke-width="5" stroke-linecap="round"/>')
    for k in range(5):
        z(f'<path d="M110 {800 + k * 14} L{650 - k * 60} {800 + k * 14}" stroke="{ink}" stroke-width="4" opacity="0.5"/>')
    z.guardar()
    return _a(n)


def regla(n, pulgada, color):
    """Regla de un pie con 12 pulgadas; `pulgada` en px (la francesa es más larga)."""
    w, h = 60 + 12 * pulgada + 20, 200
    z = Lz(n, w, h, **SALA)
    z(f'<rect x="20" y="40" width="{F(12 * pulgada + 40)}" height="120" rx="10" fill="{z.lin((0, 40), (0, 160), [(0, mix(color, "#ffffff", 0.35)), (1, color)])}"/>')
    for k in range(13):
        x = 40 + k * pulgada
        z(f'<path d="M{F(x)} 40 L{F(x)} {100 if k % 6 == 0 else 80}" stroke="#2a1a0a" stroke-width="5"/>')
        for m in (0.25, 0.5, 0.75):
            if k < 12:
                z(f'<path d="M{F(x + m * pulgada)} 40 L{F(x + m * pulgada)} {66 if m == 0.5 else 56}" stroke="#2a1a0a" stroke-width="3"/>')
    z(f'<path d="M30 48 L{F(12 * pulgada + 50)} 48" stroke="#ffffff" stroke-width="5" opacity="0.5"/>')
    z.guardar()
    return _a(n)


def cinta_altura(n="cinta_altura"):
    """Tallímetro de pared: tabla vertical con marcas cada 10 cm de 1,40 a 1,90 m."""
    w, h = 220, 1400
    z = Lz(n, w, h, **SALA)
    z(f'<rect x="40" y="20" width="140" height="1360" rx="8" fill="{z.lin((40, 0), (180, 0), [(0, "#f4e8c8"), (1, "#c8b07a")])}"/>')
    for k in range(51):
        y = 1360 - k * 26.4
        z(f'<path d="M40 {F(y)} L{110 if k % 10 == 0 else (85 if k % 5 == 0 else 65)} {F(y)}" stroke="#3a2410" stroke-width="{5 if k % 10 == 0 else 3}"/>')
    z.guardar()
    return _a(n)


def bg_santa_elena(L, sem=1204):
    """Isla de Santa Elena al atardecer: acantilados oscuros, mar abierto, casa de Longwood pequeña arriba."""
    w, h = L.w, L.h
    yh = 1000
    L.add(L.rect(L.lg((0, "#2a3050"), (0.55, "#c8705a"), (1, "#f0b878")), h=yh + 10))
    L.add(L.luz(780, 880, 300, 160, "#ffd8a0", 0.6))
    L.add(f'<circle cx="780" cy="920" r="70" fill="#ffe0a8" opacity="0.9"/>')
    L.add(L.rect(L.lg((0, "#3a4a6a"), (1, "#0a1424")), y=yh, h=h - yh))
    for k in range(12):
        y = yh + 20 + k * 70
        L.add(f'<path d="M{600 + k * 10} {y} L{960 - k * 6} {y}" stroke="#ffd8a0" stroke-width="4" opacity="{0.35 - k * 0.025:.2f}"/>')
    L.add(f'<path d="M-20 {yh + 40} L80 700 L220 560 L360 620 L460 520 L560 640 L620 {yh + 40} Z" fill="#1e1a1e"/>',
          f'<path d="M80 700 L220 560 L360 620 L460 520" stroke="#6a4a4a" stroke-width="6" fill="none" opacity="0.6"/>',
          f'<rect x="300" y="520" width="110" height="60" fill="#d8c8a8"/><path d="M290 525 L355 480 L420 525 Z" fill="#5a3a2a"/>',
          f'<rect x="325" y="545" width="18" height="22" fill="#ffd070"/><rect x="365" y="545" width="18" height="22" fill="#ffd070"/>')
    L.add(L.bruma(yh, 60, "#f0b878", 0.4))
    return {}


def generar(dirsvg):
    T01.generar(dirsvg)
    ilus.OUT = dirsvg
    # 01
    cubito(); vaso("vaso"); vaso("vaso_frente", True); crisol("crisol"); crisol("crisol_frente", True); lingote()
    molecula_agua(); red_hielo(); agua_liquida(); termometro(); botella("botella"); botella("botella_rota", True)
    pez("pez_a"); pez("pez_b", fr=1); pez("pez_c", ("#7a8a6a", "#a8b890", "#3a4a2a"))
    # 02
    planeta("neptuno", "#7ab8ff", "#2a5ad0", "#0a1a5a", mancha=True); planeta("urano", "#d8fafa", "#8ad8e0", "#2a6a7a", bandas=True, anillo=True)
    telescopio(); mapa_cielo()
    _a(busto("lev_cara", LEV, "pensativo", luz=SALA)); _a(busto("galle_cara", GAL, "sorpresa", ang=-4, luz=SALA))
    _a(busto("galileo_cara", GLL, "neutra", luz=SALA))
    T25.p_de_pie("galle_pie", GAL, 1, "neutra", 0, luz=SALA)
    # 03
    _a(busto("nap_cara0", NAP, "neutra", luz=SALA)); _a(busto("nap_cara_seria0", NAP, "concentrada", luz=SALA))
    T25.p_de_pie("nap_pie0", NAP, 0, "neutra", 0, luz=SALA)
    T25.p_de_pie("gran_pie0", GRAN, 0, "neutra", 0, luz=SALA)
    T25.p_de_pie("sold_pie0", GRAN, 3, "rie", 0, luz=SALA)
    for i, pj in enumerate(FRANC):
        T25.p_de_pie(f"francés_{i}".replace("é", "e"), pj, i % 3, "neutra", 0, luz=SALA)
    _encima("nap_cara0", "nap_cara", _uniforme(450, 640, 560, 260) + _bicornio(450, 250, 520, "bic1"))
    _encima("nap_cara_seria0", "nap_cara_seria", _uniforme(450, 640, 560, 260) + _bicornio(450, 250, 520, "bic2"))
    _encima("nap_pie0", "nap_pie", _uniforme(260, 250, 230, 150) + _bicornio(260, 160, 190, "bic3"))
    _encima("gran_pie0", "granadero", _uniforme(260, 250, 230, 150) + _colbac(260, 150, 120, "col1"))
    _encima("sold_pie0", "soldado_vitorea", _uniforme(260, 250, 230, 150) + _bicornio(260, 160, 150, "bic4"))
    caricatura(); regla("regla_fr", 54.2, "#d8b070"); regla("regla_en", 50.8, "#b8c8d8"); cinta_altura()
    fondos = ((bg_mar_iceberg, {}, "bg_mar_iceberg"), (bg_lago_invierno, {}, "bg_lago_invierno"), (bg_santa_elena, {}, "bg_santa_elena"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 8200 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
        NOMBRES.append(nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
