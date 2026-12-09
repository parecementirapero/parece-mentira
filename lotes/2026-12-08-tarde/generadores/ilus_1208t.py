"""Ilustraciones del lote 2026-12-08-tarde (Agente 20:00 (Jorge)), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1203t.generar`, que trae el del vídeo largo y los lotes 25-11..03-12: Luna, Apolo,
astronautas, sismómetro, Tierra, Sol, planetas…) y añade solo las piezas nuevas:
01 la Luna está encogiendo · 02 los ositos de agua en el espacio · 03 el mecanismo de Anticitera (dibujo propio, sin copiar fotos).
Uso: python3 ilus_1208t.py DIR_SVG            (todo)
     python3 ilus_1208t.py DIR_SVG --nuevas   (solo las piezas de este lote, para revisarlas)"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, F, sombra_suelo, mat, mix, tubo  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1203t", os.path.join(RAIZ, "lotes", "2026-12-03-tarde", "generadores", "ilus_1203t.py"))
T03 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T03)

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
FRIO = dict(luz=(-0.6, -0.8), rim="#cfefff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _encima(src, dst, svg):
    t = open(os.path.join(ilus.OUT, src + ".svg")).read()
    i = t.rfind("</svg>")
    open(os.path.join(ilus.OUT, dst + ".svg"), "w").write(t[:i] + svg + t[i:])
    return _a(dst)


def _pts(p):
    return "M" + " L".join(f"{F(x)} {F(y)}" for x, y in p) + " Z"


def _circ(cx, cy, R):
    return f"M{F(cx - R)} {F(cy)} A{F(R)} {F(R)} 0 1 0 {F(cx + R)} {F(cy)} A{F(R)} {F(R)} 0 1 0 {F(cx - R)} {F(cy)} Z"


def _blob(cx, cy, rx, ry, n, r, jit=0.12, rot=0.0):
    """Contorno irregular (piedra, bulto) cerrado con curvas."""
    p = []
    for k in range(n):
        a = rot + 2 * math.pi * k / n
        f = 1 + r.uniform(-jit, jit)
        p.append((cx + rx * f * math.cos(a), cy + ry * f * math.sin(a)))
    d = f"M{F((p[0][0] + p[-1][0]) / 2)} {F((p[0][1] + p[-1][1]) / 2)}"
    for k in range(n):
        a, b = p[k], p[(k + 1) % n]
        d += f" Q{F(a[0])} {F(a[1])} {F((a[0] + b[0]) / 2)} {F((a[1] + b[1]) / 2)}"
    return d + " Z"


# =========================================================================== 01 · la Luna está encogiendo
def luna_grietas(src="luna_oculta", dst="luna_grietas"):
    """La Luna con escarpes: escalones curvos (sombra + borde iluminado) y grietas finas. Encima de `luna_oculta`."""
    r = random.Random(808)
    s = f'<defs><clipPath id="lg_c"><path d="{_circ(500, 500, 458)}"/></clipPath></defs><g clip-path="url(#lg_c)">'
    for k in range(11):
        a = r.uniform(0, 2 * math.pi)
        rr = r.uniform(60, 380)
        x, y = 500 + rr * math.cos(a), 500 + rr * math.sin(a)
        L = r.uniform(120, 260)
        b = r.uniform(0, math.pi)
        x0, y0 = x - L / 2 * math.cos(b), y - L / 2 * math.sin(b)
        x1, y1 = x + L / 2 * math.cos(b), y + L / 2 * math.sin(b)
        cxq, cyq = x + r.uniform(-50, 50), y + r.uniform(-50, 50)
        d = f"M{F(x0)} {F(y0)} Q{F(cxq)} {F(cyq)} {F(x1)} {F(y1)}"
        s += (f'<path d="{d}" stroke="#1e1a16" stroke-width="16" fill="none" opacity="0.3" stroke-linecap="round" transform="translate(5 6)"/>'
              f'<path d="{d}" stroke="#3a3530" stroke-width="5" fill="none" opacity="0.6" stroke-linecap="round"/>'
              f'<path d="{d}" stroke="#fffaf0" stroke-width="4" fill="none" opacity="0.8" stroke-linecap="round" transform="translate(-5 -5)"/>')
        for _ in range(2):
            t = r.uniform(0.2, 0.8)
            px = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cxq + t * t * x1
            py = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cyq + t * t * y1
            s += f'<path d="M{F(px)} {F(py)} l{F(r.uniform(-50, 50))} {F(r.uniform(-50, 50))} l{F(r.uniform(-30, 30))} {F(r.uniform(-30, 30))}" stroke="#3a3530" stroke-width="2" fill="none" opacity="0.35"/>'
    return _encima(src, dst, s + "</g>")


def luna_corte_fria(src="luna_corte", dst="luna_corte_fria"):
    """La Luna en corte con el interior ya frío: núcleo y manto azulados (se funde encima de `luna_corte`)."""
    cx, cy = 500, 560
    s = ('<defs><radialGradient id="lcf_g" cx="500" cy="560" r="370" gradientUnits="userSpaceOnUse">'
         '<stop offset="0" stop-color="#9adfff"/><stop offset="0.4" stop-color="#3a7ad0" stop-opacity="0.85"/>'
         '<stop offset="1" stop-color="#1a2a5a" stop-opacity="0.55"/></radialGradient></defs>'
         f'<path d="M{cx - 370} {cy} A370 370 0 0 1 {cx + 370} {cy} Z" fill="url(#lcf_g)"/>'
         f'<path d="M{cx - 150} {cy} A150 150 0 0 1 {cx + 150} {cy} Z" fill="#6ac8ff" opacity="0.9"/>'
         f'<path d="M{cx - 100} {cy - 10} A100 100 0 0 1 {cx + 40} {cy - 95}" stroke="#ffffff" stroke-width="10" opacity="0.5" fill="none"/>'
         f'<path d="M{cx - 480} {cy} L{cx + 480} {cy}" stroke="#1a1a1a" stroke-width="6"/>')
    return _encima(src, dst, s)


def uva_sola(n="uva_sola"):
    """Una uva verde, tersa y brillante (mismo lienzo que `pasa` para fundir una en otra)."""
    z = Lz(n, 400, 460, **SOL)
    sombra_suelo(z, 200, 430, 150, 22)
    z(f'<ellipse cx="200" cy="260" rx="150" ry="168" fill="{z.rad((140, 180), 240, [(0, "#f2ffc0"), (0.35, "#b8dc5a"), (0.8, "#5a8a1e"), (1, "#2a4a0e")])}"/>',
      f'<ellipse cx="200" cy="260" rx="150" ry="168" fill="none" stroke="#e8ffb0" stroke-width="5" opacity="0.4"/>',
      '<ellipse cx="140" cy="180" rx="40" ry="24" fill="#ffffff" opacity="0.75" transform="rotate(-35 140 180)"/>',
      '<circle cx="250" cy="320" r="10" fill="#ffffff" opacity="0.35"/>',
      '<path d="M200 96 Q205 60 230 40" stroke="#6a4a2a" stroke-width="12" fill="none" stroke-linecap="round"/>',
      '<ellipse cx="200" cy="96" rx="22" ry="9" fill="#5a3a1a"/>')
    z.guardar()
    return _a(n)


def pasa(n="pasa"):
    """La uva seca: una pasa arrugada, oscura y más pequeña (mismo lienzo que `uva_sola`)."""
    z = Lz(n, 400, 460, **SOL)
    sombra_suelo(z, 200, 430, 120, 18)
    r = random.Random(12)
    d = _blob(200, 340, 118, 88, 16, r, 0.09)
    z(f'<path d="{d}" fill="{z.rad((150, 290), 190, [(0, "#a8684a"), (0.45, "#6a2e22"), (1, "#1e0a08")])}"/>')
    for k in range(16):
        y = 270 + k * 9 + r.uniform(-4, 4)
        x0 = r.uniform(100, 170)
        x1 = r.uniform(230, 300)
        q = r.uniform(-30, 30)
        z(f'<path d="M{F(x0)} {F(y)} Q{F((x0 + x1) / 2)} {F(y + q)} {F(x1)} {F(y + r.uniform(-12, 12))}" stroke="#14060a" stroke-width="{F(r.uniform(3, 6))}" fill="none" opacity="0.6" stroke-linecap="round"/>',
          f'<path d="M{F(x0 + 6)} {F(y - 5)} Q{F((x0 + x1) / 2)} {F(y + q - 5)} {F(x1 - 6)} {F(y - 5)}" stroke="#d89a7a" stroke-width="2.5" fill="none" opacity="0.45" stroke-linecap="round"/>')
    z('<path d="M200 262 Q206 240 222 228" stroke="#5a3a1a" stroke-width="9" fill="none" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def _plato(z, gid):
    return (f'<ellipse cx="350" cy="214" rx="322" ry="132" fill="#3a3a44" opacity="0.35"/>'
            f'<ellipse cx="350" cy="200" rx="322" ry="132" fill="{z.lin((0, 70), (0, 330), [(0, "#ffffff"), (0.6, "#e8eef4"), (1, "#9aa8b8")])}"/>'
            f'<ellipse cx="350" cy="200" rx="300" ry="120" fill="none" stroke="#2a6ad0" stroke-width="8" opacity="0.8"/>'
            f'<ellipse cx="350" cy="208" rx="200" ry="76" fill="{z.lin((0, 130), (0, 290), [(0, "#c8d2de"), (0.5, "#f4f8fc"), (1, "#ffffff")])}"/>'
            f'<path d="M110 160 Q200 100 330 92" stroke="#ffffff" stroke-width="14" fill="none" opacity="0.8" stroke-linecap="round"/>')


def plato(n="plato"):
    """Plato de cerámica blanco con filete azul, en perspectiva."""
    z = Lz(n, 700, 400, **SALA)
    z(_plato(z, "pl"))
    z.guardar(textura=False)
    return _a(n)


def plato_roto(n="plato_roto"):
    """El mismo plato partido en dos por una grieta en zigzag (se rompe en vez de doblarse)."""
    z = Lz(n, 700, 400, **SALA)
    zig = [(330, 40), (370, 110), (320, 170), (390, 230), (340, 300), (380, 380)]
    izq = "M0 0 L" + " L".join(f"{x} {y}" for x, y in zig) + " L0 400 Z"
    der = "M700 0 L" + " L".join(f"{x} {y}" for x, y in zig) + " L700 400 Z"
    ci, cd = z.clip(izq), z.clip(der)
    cuerpo = _plato(z, "pr")
    z(f'<g transform="translate(-20 8) rotate(-4 200 200)"><g clip-path="{ci}">{cuerpo}</g></g>',
      f'<g transform="translate(22 -2) rotate(3 500 200)"><g clip-path="{cd}">{cuerpo}</g></g>')
    r = random.Random(4)
    for _ in range(6):
        x, y = r.uniform(320, 400), r.uniform(60, 340)
        s = r.uniform(8, 16)
        z(f'<path d="M{F(x)} {F(y)} l{F(s)} {F(s * 0.4)} l{F(-s * 0.5)} {F(s)} Z" fill="#ffffff" stroke="#9aa8b8" stroke-width="1.5"/>')
    z.guardar(textura=False)
    return _a(n)


def _corteza(z, d, r, x0, x1):
    """Relleno de suelo lunar en sección: polvo gris claro arriba y capas de roca debajo."""
    cl = z.clip(d)
    s = f'<g clip-path="{cl}"><rect x="{x0}" y="0" width="{x1 - x0}" height="460" fill="{z.lin((0, 140), (0, 460), [(0, "#8a867e"), (0.5, "#5a564e"), (1, "#2e2c28")])}"/>'
    for k in range(6):
        y = 200 + k * 46 + r.uniform(-8, 8)
        s += f'<path d="M{x0} {F(y)} Q{(x0 + x1) / 2} {F(y + r.uniform(-14, 14))} {x1} {F(y + r.uniform(-6, 6))}" stroke="#2a2824" stroke-width="{F(r.uniform(2, 5))}" fill="none" opacity="0.5"/>'
    for _ in range(40):
        x, y = r.uniform(x0, x1), r.uniform(190, 450)
        s += f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(5, 18))}" ry="{F(r.uniform(4, 10))}" fill="{mix("#3a3832", "#b0aca2", r.uniform(0, 1))}" opacity="0.7"/>'
    s += f'<rect x="{x0}" y="130" width="{x1 - x0}" height="50" fill="{z.lin((0, 130), (0, 180), [(0, "#e8e4da"), (1, "#a8a49a")])}"/>'
    s += f'<rect x="{x0}" y="130" width="{x1 - x0}" height="8" fill="#ffffff" opacity="0.6"/></g>'
    return s


def falla(n, lado):
    """Bloque de suelo lunar en sección (1000×460, mismas coordenadas los dos). lado 'a' = izquierdo, 'b' = derecho.
    El corte es inclinado: si `falla_b` se desplaza hacia arriba-izquierda (dx≈-0,4·dy) se monta encima de `falla_a`."""
    z = Lz(n, 1000, 460, **SOL)
    r = random.Random(30 if lado == "a" else 31)
    if lado == "a":
        d = "M0 130 L470 130 L590 460 L0 460 Z"
        z(_corteza(z, d, r, 0, 600))
        z('<path d="M470 130 L590 460" stroke="#1a1814" stroke-width="6"/>')
    else:
        d = "M470 130 L1000 130 L1000 460 L590 460 Z"
        z(_corteza(z, d, r, 460, 1000))
        z('<path d="M470 130 L590 460" stroke="#f4f0e6" stroke-width="5" opacity="0.7"/>')
    z(f'<path d="{d}" fill="none" stroke="#14120e" stroke-width="3" opacity="0.6"/>')
    z.guardar(textura=False)
    return _a(n)


def sonda_lro(n="sonda_lro"):
    """Sonda en órbita de la Luna (tipo LRO): caja dorada, panel solar grande, cámaras que miran abajo y antena."""
    z = Lz(n, 1000, 620, **SOL)
    pan = z.lin((0, 0), (1, 0), [(0, "#1a3a8a"), (0.5, "#3a6ad8"), (1, "#14286a")])
    z('<path d="M330 300 L250 250" stroke="#9aa4b8" stroke-width="14"/>',
      f'<path d="M20 120 L260 160 L240 420 L0 380 Z" fill="{pan}" stroke="#c8d0e0" stroke-width="6"/>')
    for k in range(1, 5):
        z(f'<path d="M{F(20 - 5 * k)} {F(120 + 52 * k)} L{F(260 - 4 * k)} {F(160 + 52 * k)}" stroke="#0a1a4a" stroke-width="4"/>')
    z('<path d="M140 140 L120 400" stroke="#0a1a4a" stroke-width="4"/>',
      '<path d="M30 132 L130 148 L24 260 Z" fill="#ffffff" opacity="0.18"/>')
    oro = z.lin((330, 0), (640, 0), [(0, "#8a5a10"), (0.3, "#ffe08a"), (0.6, "#d8a030"), (1, "#7a4a0c")])
    z(f'<rect x="330" y="180" width="300" height="250" rx="10" fill="{oro}"/>')
    r = random.Random(5)
    for _ in range(16):
        x, y = r.uniform(340, 600), r.uniform(190, 410)
        z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(20, 40))} {F(r.uniform(-10, 10))}" stroke="#fff2b0" stroke-width="3" opacity="0.5"/>')
    plata = z.lin((0, 0), (1, 0), [(0, "#6a7488"), (0.35, "#f2f6fc"), (1, "#5a6478")])
    for x, hh in ((380, 70), (450, 70), (540, 46)):
        z(f'<rect x="{x}" y="425" width="58" height="{hh}" rx="8" fill="{plata}"/>', f'<ellipse cx="{x + 29}" cy="{425 + hh}" rx="29" ry="10" fill="#141a2a"/>',
          f'<ellipse cx="{x + 29}" cy="{425 + hh}" rx="12" ry="4" fill="#2ff3ff" opacity="0.6"/>')
    z('<path d="M630 260 L760 200" stroke="#9aa4b8" stroke-width="12"/>',
      f'<ellipse cx="820" cy="170" rx="110" ry="40" fill="{z.lin((0, 130), (0, 210), [(0, "#ffffff"), (1, "#8a94a8")])}" transform="rotate(-30 820 170)"/>',
      '<circle cx="820" cy="170" r="10" fill="#5a6478"/>',
      '<path d="M350 200 L350 410" stroke="#ffffff" stroke-width="10" opacity="0.4" stroke-linecap="round"/>')
    z.guardar(textura=False)
    return _a(n)


def foto_escarpe(n="foto_escarpe", sem=1):
    """Foto de sonda (marco blanco): suelo lunar visto desde arriba con un escarpe sinuoso y cráteres."""
    z = Lz(n, 460, 520, **SALA)
    r = random.Random(sem)
    z('<rect x="10" y="14" width="440" height="500" rx="6" fill="#000" opacity="0.3"/>',
      '<rect x="0" y="0" width="440" height="500" rx="6" fill="#f6f4ee"/>',
      f'<rect x="24" y="24" width="392" height="392" fill="{z.lin((0, 24), (0, 416), [(0, "#b4b0a6"), (1, "#7a766e")])}"/>')
    for _ in range(14):
        x, y, rr = r.uniform(40, 400), r.uniform(40, 400), r.uniform(6, 26)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(rr)}" fill="#5a564e" opacity="0.6"/><path d="M{F(x - rr)} {F(y)} A{F(rr)} {F(rr)} 0 0 1 {F(x + rr)} {F(y)}" stroke="#e8e4da" stroke-width="3" fill="none" opacity="0.7"/>')
    y0 = r.uniform(120, 300)
    d = f"M24 {F(y0)} C140 {F(y0 - 80)} 260 {F(y0 + 90)} 416 {F(y0 - 20)}"
    z(f'<path d="{d}" stroke="#1e1c18" stroke-width="16" fill="none" opacity="0.7" transform="translate(4 8)"/>',
      f'<path d="{d}" stroke="#f4f0e6" stroke-width="6" fill="none"/>')
    z.guardar(textura=False)
    return _a(n)


def rover_lunar(n="rover_lunar"):
    """Vehículo lunar del Apolo visto de lado, con un astronauta sentado al volante y la antena de paraguas."""
    z = Lz(n, 1000, 640, **SOL)
    sombra_suelo(z, 500, 610, 440, 26)
    # ruedas de malla
    for x in (220, 780):
        z(f'<circle cx="{x}" cy="520" r="92" fill="{z.rad((x - 30, 490), 110, [(0, "#c8ccd4"), (0.7, "#7a808c"), (1, "#3a3e48")])}"/>',
          f'<circle cx="{x}" cy="520" r="92" fill="none" stroke="#2a2e38" stroke-width="10"/>')
        for k in range(14):
            a = math.radians(k * 360 / 14)
            z(f'<path d="M{F(x + 70 * math.cos(a))} {F(520 + 70 * math.sin(a))} L{F(x + 90 * math.cos(a + 0.12))} {F(520 + 90 * math.sin(a + 0.12))}" stroke="#ffd060" stroke-width="7"/>')
        z(f'<circle cx="{x}" cy="520" r="34" fill="#4a4e58"/><circle cx="{x}" cy="520" r="14" fill="#c8ccd4"/>',
          f'<path d="M{x - 120} 440 Q{x} 360 {x + 120} 440 L{x + 120} 452 L{x - 120} 452 Z" fill="#3a5a9a"/>')
    # chasis
    plata = z.lin((0, 380), (0, 470), [(0, "#f2f6fc"), (0.5, "#a8b0c0"), (1, "#5a6478")])
    z(f'<rect x="90" y="430" width="820" height="40" rx="10" fill="{plata}"/>',
      '<rect x="380" y="380" width="300" height="54" rx="6" fill="#6a7080"/>',
      '<path d="M440 380 L430 300 L500 300 L510 380 Z" fill="#4a5060"/>',
      '<path d="M600 380 L590 290 L670 290 L680 380 Z" fill="#4a5060"/>')
    # astronauta sentado
    traje = z.lin((0, 0), (1, 0), [(0, "#ffffff"), (0.6, "#e0e4ea"), (1, "#a8b0bc")])
    z(f'<rect x="600" y="170" width="70" height="140" rx="14" fill="#d8dce4"/>',
      f'<rect x="510" y="180" width="110" height="150" rx="40" fill="{traje}"/>',
      f'<path d="M560 320 L470 330 L460 420" stroke="#eef0f4" stroke-width="58" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<path d="M560 320 L470 330 L460 420" stroke="#b8c0cc" stroke-width="58" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="0.25"/>',
      f'<rect x="420" y="410" width="70" height="34" rx="12" fill="#c8ccd4"/>',
      f'<path d="M540 230 L470 270 L430 290" stroke="#eef0f4" stroke-width="40" fill="none" stroke-linecap="round"/>',
      '<path d="M380 290 L430 230" stroke="#3a3e48" stroke-width="10" stroke-linecap="round"/>',
      f'<circle cx="565" cy="135" r="68" fill="{z.rad((540, 110), 90, [(0, "#ffffff"), (1, "#b8c0cc")])}"/>',
      f'<ellipse cx="545" cy="140" rx="44" ry="40" fill="{z.lin((510, 100), (580, 180), [(0, "#ffe08a"), (0.5, "#d89a2a"), (1, "#6a4410")])}"/>',
      '<ellipse cx="530" cy="122" rx="16" ry="9" fill="#ffffff" opacity="0.7" transform="rotate(-30 530 122)"/>')
    # antena de paraguas y cámara delante
    z('<path d="M200 430 L200 200" stroke="#8a94a8" stroke-width="10"/>',
      f'<path d="M110 210 Q200 110 290 210 Z" fill="{z.lin((0, 130), (0, 210), [(0, "#ffffff"), (1, "#a8b0c0")])}"/>',
      '<path d="M200 140 L200 120" stroke="#8a94a8" stroke-width="6"/>',
      '<rect x="270" y="330" width="70" height="44" rx="6" fill="#d8a030"/><path d="M300 374 L300 430" stroke="#8a94a8" stroke-width="8"/>',
      '<path d="M100 440 L900 440" stroke="#ffffff" stroke-width="6" opacity="0.5"/>')
    z.guardar(textura=False)
    return _a(n)


def bg_escarpe(L, sem=1801):
    """Llanura lunar con un escarpe largo que la cruza en diagonal (el escalón que subió el Apolo 17); cielo negro y la Tierra."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#000000"), (0.4, "#04050c"), (1, "#0a0c18"))))
    for _ in range(160):
        L.add(f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, 860):.0f}" r="{r.uniform(0.6, 2.4):.1f}" fill="#ffffff" opacity="{r.uniform(0.3, 0.95):.2f}"/>')
    L.add(L.brillo(820, 330, 120, 120, "#7ac8ff", 0.35),
          f'<circle cx="820" cy="330" r="62" fill="{L.lg((0, "#7ad0ff"), (0.6, "#2a7ad0"), (1, "#0a2a6a"), x1=0, y1=0, x2=1, y2=1)}"/>',
          '<path d="M780 300 Q810 290 830 320 Q820 350 790 340 Z" fill="#4a9a4a" opacity="0.9"/>',
          '<path d="M770 330 A62 62 0 0 0 880 360 A70 70 0 0 1 770 330 Z" fill="#000" opacity="0.0"/>')
    # meseta de arriba (lejos)
    L.add(f'<path d="M0 880 Q300 860 600 876 T{w} 868 L{w} 1000 L0 960 Z" fill="{L.lg((0, "#6a665e"), (1, "#b4b0a6"))}"/>')
    L.add(L.bruma(880, 60, "#c8c4ba", 0.35))
    # cara del escarpe (inclinada, iluminada por el Sol bajo) con estrías
    cara = f"M0 960 L{w} 1000 L{w} 1400 L0 1330 Z"
    L.add(f'<path d="{cara}" fill="{L.lg((0, "#f4f0e6"), (0.5, "#c8c4ba"), (1, "#8a867c"))}"/>')
    for k in range(22):
        x = r.uniform(0, w)
        L.add(f'<path d="M{x:.0f} {960 + x / w * 40:.0f} l{r.uniform(-40, 40):.0f} {r.uniform(200, 340):.0f}" stroke="#6a665e" stroke-width="{r.uniform(3, 9):.1f}" opacity="0.4"/>')
    L.add(f'<path d="M0 960 L{w} 1000" stroke="#fffaf0" stroke-width="8" opacity="0.8"/>')
    # llanura de abajo (cerca), con la sombra al pie del escarpe
    L.add(f'<path d="M0 1330 L{w} 1400 L{w} {h} L0 {h} Z" fill="{L.lg((0, "#4a463e"), (0.25, "#8a867c"), (1, "#3a3832"))}"/>')
    L.add(f'<path d="M0 1330 L{w} 1400 L{w} 1470 L0 1390 Z" fill="#000" opacity="0.4"/>')
    for _ in range(24):
        x, y = r.uniform(0, w), r.uniform(1450, 1880)
        rx = r.uniform(18, 70) * (0.5 + (y - 1400) / 600)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.0f}" ry="{rx * 0.3:.0f}" fill="#2a2824" opacity="0.55"/>'
              f'<path d="M{x - rx:.0f} {y:.0f} A{rx:.0f} {rx * 0.3:.0f} 0 0 0 {x + rx:.0f} {y:.0f}" stroke="#d8d4ca" stroke-width="3" fill="none" opacity="0.6"/>')
    L.add(L.relieve(1808, paths=[f"M0 1330 L{w} 1400 L{w} {h} L0 {h} Z"], freq="0.02 0.05", escala=4, az=250, op=0.18))
    # huellas del vehículo: llegan por la llanura y suben el escarpe en zigzag
    zz = [(140, 1800), (540, 1560), (180, 1320), (860, 1250), (260, 1160), (820, 1080), (420, 990)]
    d = "M" + " L".join(f"{x} {y}" for x, y in zz)
    L.add(f'<path d="{d}" stroke="#3a3630" stroke-width="26" fill="none" opacity="0.35" stroke-linejoin="round"/>',
          f'<path d="{d}" stroke="#4a463e" stroke-width="8" fill="none" opacity="0.6" stroke-dasharray="16 10" stroke-linejoin="round" transform="translate(-8 0)"/>',
          f'<path d="{d}" stroke="#4a463e" stroke-width="8" fill="none" opacity="0.6" stroke-dasharray="16 10" stroke-linejoin="round" transform="translate(8 0)"/>')
    return {}


# =========================================================================== 02 · ositos de agua en el espacio
TARDI = mat("#e2b496", "#fbe2c8", "#9a6450")


def _pata(z, x, y, ang, largo=120, ancho=62, lejos=False):
    """Pata regordeta con cuatro uñas: sale de (x, y) con ángulo `ang` (0 = abajo, + hacia delante = izquierda)."""
    m = TARDI if not lejos else mat("#b88a72", "#d8aa90", "#6a4436")
    a = math.radians(ang)
    bx, by = x - largo * math.sin(a), y + largo * math.cos(a)
    tubo(z, (x, y), (bx, by), ancho / 2, ancho / 2.6, m, bul=0.06)
    for k in range(4):
        aa = a + math.radians(-35 + k * 22)
        ux, uy = -math.sin(aa), math.cos(aa)
        px, py = bx + ux * ancho * 0.28, by + uy * ancho * 0.28
        z(f'<path d="M{F(px)} {F(py)} q{F(ux * 20 - uy * 6)} {F(uy * 20 + ux * 6)} {F(ux * 14 - uy * 18)} {F(uy * 14 + ux * 18)}" '
          f'stroke="#3a2418" stroke-width="5" fill="none" stroke-linecap="round"/>')


def tardigrado(n, fr="a"):
    """Osito de agua de dibujo (de lado, cabeza a la izquierda): cuerpo gordito por segmentos, translúcido, ojitos,
    boca en trompa y ocho patas con uñas. fr: 'a' / 'b' = pasos (patas alternas)."""
    z = Lz(n, 1000, 760, **FRIO)
    sombra_suelo(z, 520, 700, 380, 30, op=0.25)
    xs = [300, 450, 610, 770]
    alt = {"a": [14, -14, 14, -18], "b": [-14, 14, -14, 10], "c": [14, -14, 14, -18]}[fr]
    for k, x in enumerate(xs):   # patas del lado lejano (detrás)
        _pata(z, x + 34, 470, -alt[k] + (30 if k == 3 else 0), 110, 54, lejos=True)
    m = TARDI
    cuerpo = "M150 380 Q140 220 300 190 Q520 140 760 190 Q900 230 900 360 Q900 500 760 530 Q520 570 300 530 Q150 520 150 380 Z"
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 170), (0, 560), [(0, m["l"]), (0.45, m["b"]), (0.85, m["s"]), (1, z.rimc(m))])}"/>')
    z(f'<ellipse cx="560" cy="390" rx="250" ry="90" fill="#8ab45a" opacity="0.22"/>',
      f'<ellipse cx="420" cy="380" rx="60" ry="42" fill="#c86a5a" opacity="0.18"/>')
    for x in (330, 470, 620, 760):   # pliegues de los segmentos
        z(f'<path d="M{x} 185 Q{x + 28} 360 {x} 545" stroke="{m["s"]}" stroke-width="7" fill="none" opacity="0.45"/>',
          f'<path d="M{x + 10} 190 Q{x + 36} 360 {x + 10} 540" stroke="{m["l"]}" stroke-width="4" fill="none" opacity="0.5"/>')
    r = random.Random(7)
    for _ in range(26):
        x, y = r.uniform(260, 860), r.uniform(210, 330)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(4, 9))}" fill="#fff4e8" opacity="0.55"/>')
    z('<path d="M240 240 Q480 160 780 210" stroke="#ffffff" stroke-width="16" fill="none" opacity="0.45" stroke-linecap="round"/>')
    # cabeza: trompa, boca y ojos
    z(f'<ellipse cx="135" cy="410" rx="62" ry="56" fill="{z.rad((115, 380), 80, [(0, m["l"]), (0.7, m["b"]), (1, m["s"])])}"/>',
      '<ellipse cx="88" cy="420" rx="22" ry="24" fill="#6a3a2e"/><ellipse cx="86" cy="420" rx="12" ry="14" fill="#2a120c"/>',
      '<circle cx="215" cy="330" r="17" fill="#1a0e0a"/><circle cx="209" cy="324" r="6" fill="#ffffff"/>',
      '<path d="M195 300 Q215 290 236 300" stroke="#9a6450" stroke-width="5" fill="none" stroke-linecap="round"/>',
      '<ellipse cx="185" cy="385" rx="22" ry="12" fill="#ff8a8a" opacity="0.35"/>')
    for k, x in enumerate(xs):   # patas del lado cercano
        if fr == "c" and k == 0:
            _pata(z, x + 10, 420, 150, 150, 64)
        else:
            _pata(z, x, 490, alt[k] + (30 if k == 3 else 0), 120, 64)
    z.guardar()
    return _a(n)


def tardigrado_tun(n="tardigrado_tun"):
    """El osito de agua seco: «tonel», una bolita arrugada sin patas (mismo lienzo que `tardigrado_a`)."""
    z = Lz(n, 1000, 760, **FRIO)
    sombra_suelo(z, 520, 640, 260, 26, op=0.3)
    r = random.Random(9)
    d = _blob(520, 470, 250, 165, 18, r, 0.07)
    z(f'<path d="{d}" fill="{z.rad((440, 390), 300, [(0, "#e8c094"), (0.5, "#b07a4e"), (1, "#5a3420")])}"/>')
    for k in range(9):
        x = 330 + k * 46 + r.uniform(-6, 6)
        z(f'<path d="M{F(x)} {F(330 + r.uniform(-10, 10))} Q{F(x + r.uniform(10, 30))} 470 {F(x)} {F(610 + r.uniform(-10, 10))}" stroke="#4a2a18" stroke-width="{F(r.uniform(4, 7))}" fill="none" opacity="0.5"/>',
          f'<path d="M{F(x + 9)} {F(335)} Q{F(x + 30)} 470 {F(x + 9)} 600" stroke="#f4d8b0" stroke-width="3" fill="none" opacity="0.4"/>')
    for _ in range(10):
        y = r.uniform(360, 580)
        z(f'<path d="M{F(r.uniform(320, 420))} {F(y)} Q520 {F(y + r.uniform(-20, 20))} {F(r.uniform(620, 720))} {F(y)}" stroke="#4a2a18" stroke-width="3" fill="none" opacity="0.35"/>')
    z('<path d="M360 380 Q480 320 640 350" stroke="#fff0d8" stroke-width="14" fill="none" opacity="0.4" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def huevo_tardi(n="huevo_tardi", abierto=False):
    """Huevo de osito de agua: esfera clara cubierta de pinchitos (adornada). abierto=True: con la cáscara rota arriba."""
    z = Lz(n, 400, 400, **FRIO)
    sombra_suelo(z, 200, 372, 130, 18, op=0.3)
    for k in range(26):
        a = math.radians(k * 360 / 26)
        x0, y0 = 200 + 118 * math.cos(a), 200 + 118 * math.sin(a)
        x1, y1 = 200 + 150 * math.cos(a), 200 + 150 * math.sin(a)
        z(f'<path d="M{F(x0 - 10 * math.sin(a))} {F(y0 + 10 * math.cos(a))} L{F(x1)} {F(y1)} L{F(x0 + 10 * math.sin(a))} {F(y0 - 10 * math.cos(a))} Z" fill="#e8dcc0"/>',
          f'<circle cx="{F(x1)}" cy="{F(y1)}" r="6" fill="#fff8e8"/>')
    z(f'<circle cx="200" cy="200" r="122" fill="{z.rad((160, 160), 170, [(0, "#fffaf0"), (0.6, "#e8d8b8"), (1, "#a89068")])}"/>')
    r = random.Random(3)
    for _ in range(30):
        a, rr = r.uniform(0, 6.28), r.uniform(0, 100)
        z(f'<circle cx="{F(200 + rr * math.cos(a))}" cy="{F(200 + rr * math.sin(a))}" r="{F(r.uniform(4, 9))}" fill="#c8b48a" opacity="0.6"/>')
    if abierto:
        z('<path d="M110 150 L140 110 L165 140 L190 95 L215 135 L245 100 L270 140 L292 150 Q200 40 110 150 Z" fill="#14100c" opacity="0.0"/>',
          '<path d="M100 170 L135 120 L160 150 L190 100 L215 145 L248 108 L272 150 L300 170 Q300 80 200 80 Q100 80 100 170 Z" fill="#2a1e14"/>',
          '<path d="M100 170 L135 120 L160 150 L190 100 L215 145 L248 108 L272 150 L300 170" stroke="#fffaf0" stroke-width="7" fill="none" stroke-linejoin="round"/>')
    z('<ellipse cx="150" cy="150" rx="34" ry="20" fill="#ffffff" opacity="0.6" transform="rotate(-35 150 150)"/>')
    z.guardar()
    return _a(n)


def alfiler(n="alfiler"):
    """Alfiler de cabeza roja (para comparar tamaños)."""
    z = Lz(n, 300, 1000, **SOL)
    z(f'<path d="M138 200 L162 200 L152 980 L148 980 Z" fill="{z.lin((138, 0), (162, 0), [(0, "#8a94a8"), (0.4, "#ffffff"), (1, "#5a6478")])}"/>',
      f'<circle cx="150" cy="130" r="110" fill="{z.rad((110, 90), 150, [(0, "#ff9a8a"), (0.5, "#e02a2a"), (1, "#6a0a0a")])}"/>',
      '<ellipse cx="110" cy="85" rx="34" ry="22" fill="#ffffff" opacity="0.75" transform="rotate(-35 110 85)"/>')
    z.guardar(textura=False)
    return _a(n)


def foton(n="foton"):
    """Satélite de experimentos (tipo FOTON): cápsula esférica oscura sobre un módulo cilíndrico, con un bote de
    experimentos (cerrado) por fuera."""
    z = Lz(n, 1000, 700, **SOL)
    plata = z.lin((0, 220), (0, 520), [(0, "#f2f6fc"), (0.4, "#b8c0cc"), (1, "#4a5262")])
    z(f'<rect x="520" y="230" width="380" height="280" rx="24" fill="{plata}"/>',
      '<path d="M600 230 L600 510 M700 230 L700 510 M800 230 L800 510" stroke="#5a6478" stroke-width="5"/>',
      f'<rect x="880" y="290" width="70" height="160" rx="12" fill="#6a7488"/>',
      '<path d="M940 300 L990 250 M940 440 L990 490" stroke="#8a94a8" stroke-width="7"/>',
      f'<circle cx="370" cy="370" r="230" fill="{z.rad((290, 280), 300, [(0, "#a8907a"), (0.5, "#5a4636"), (1, "#1e1610")])}"/>')
    r = random.Random(8)
    for _ in range(40):
        a, rr = r.uniform(0, 6.28), r.uniform(0, 210)
        z(f'<circle cx="{F(370 + rr * math.cos(a))}" cy="{F(370 + rr * math.sin(a))}" r="{F(r.uniform(4, 12))}" fill="#2a1e16" opacity="0.4"/>')
    z('<path d="M200 230 Q300 160 420 165" stroke="#ffffff" stroke-width="16" fill="none" opacity="0.35" stroke-linecap="round"/>',
      '<path d="M370 140 L370 60" stroke="#8a94a8" stroke-width="7"/><circle cx="370" cy="56" r="10" fill="#c8ccd4"/>',
      f'<rect x="640" y="190" width="140" height="44" rx="12" fill="{z.lin((0, 190), (0, 234), [(0, "#ffe08a"), (1, "#8a5a10")])}"/>',
      '<ellipse cx="710" cy="190" rx="70" ry="16" fill="#ffe8a8"/>')
    z.guardar(textura=False)
    return _a(n)


def foton_abierto(src="foton", dst="foton_abierto"):
    """El mismo satélite con el bote de experimentos abierto en dos tapas: la bandeja con los ositos secos al aire."""
    s = ('<defs><linearGradient id="fa_t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset="1" stop-color="#8a5a10"/></linearGradient></defs>'
         '<path d="M640 190 Q620 120 560 100 L600 80 Q660 110 690 190 Z" fill="url(#fa_t)"/>'
         '<path d="M780 190 Q800 120 860 100 L820 80 Q760 110 730 190 Z" fill="url(#fa_t)"/>'
         '<ellipse cx="710" cy="190" rx="70" ry="18" fill="#3a2a14"/>')
    r = random.Random(2)
    for _ in range(14):
        s += f'<circle cx="{F(r.uniform(655, 765))}" cy="{F(r.uniform(180, 200))}" r="{F(r.uniform(4, 7))}" fill="#e8b47a"/>'
    return _encima(src, dst, s)


# =========================================================================== 03 · el mecanismo de Anticitera (dibujo propio)
BRONCE_V = [(0, "#b8e0c0"), (0.35, "#5a9a7a"), (0.75, "#2a5a46"), (1, "#122a20")]


def _costra(z, d, r, x0, y0, x1, y1, n=70):
    cl = z.clip(d)
    s = f'<g clip-path="{cl}">'
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        c = r.choice(["#1e3a2e", "#3a6a54", "#8ac0a0", "#6a5a3a", "#a8d8b8", "#2a4a3a"])
        s += f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(6, 30))}" ry="{F(r.uniform(4, 18))}" fill="{c}" opacity="{r.uniform(0.25, 0.6):.2f}" transform="rotate({r.uniform(0, 180):.0f} {F(x)} {F(y)})"/>'
    return s + "</g>"


def bloque_bronce(n="bloque_bronce"):
    """El bulto que salió del mar: bronce verde corroído, agrietado, con un hueco redondo donde asoma un engranaje."""
    z = Lz(n, 800, 640, **SOL)
    r = random.Random(1901)
    d = _blob(400, 330, 340, 270, 14, r, 0.08, rot=0.2)
    z(f'<path d="{d}" fill="{z.rad((280, 200), 520, BRONCE_V)}"/>')
    z(_costra(z, d, r, 60, 60, 740, 600, 90))
    z(f'<circle cx="410" cy="320" r="150" fill="{z.rad((450, 360), 170, [(0, "#3a2a10"), (0.7, "#1a2a1e"), (1, "#08100c")])}"/>',
      f'<circle cx="410" cy="320" r="150" fill="none" stroke="#2a4a3a" stroke-width="14"/>',
      f'<path d="M270 300 A150 150 0 0 1 510 200" stroke="#c8f0d4" stroke-width="6" fill="none" opacity="0.5"/>')
    for _ in range(7):
        x, y = r.uniform(120, 680), r.uniform(120, 560)
        z(f'<path d="M{F(x)} {F(y)} l{F(r.uniform(-60, 60))} {F(r.uniform(20, 60))} l{F(r.uniform(-40, 40))} {F(r.uniform(10, 40))}" stroke="#0e1a14" stroke-width="5" fill="none" opacity="0.7"/>')
    z(f'<path d="{d}" fill="{z.lin((100, 80), (700, 600), [(0, "#000", 0), (0.6, "#000", 0.05), (1, "#000", 0.5)])}"/>',
      '<path d="M120 250 Q200 120 380 90" stroke="#e0fff0" stroke-width="14" fill="none" opacity="0.35" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def engranaje(n, R=270, dientes=40, estilo="oro"):
    """Rueda dentada de dientes triangulares (como las del mecanismo) con cuatro radios. estilo: oro | verde | rx."""
    w = h = int(2 * R + 40)
    c = w / 2
    z = Lz(n, w, h, **SOL)
    p = []
    for k in range(dientes * 2):
        a = math.pi * k / dientes
        rr = R if k % 2 == 0 else R - 28
        p.append((c + rr * math.cos(a), c + rr * math.sin(a)))
    d = _pts(p)
    hueco = ""
    for k in range(4):
        a0 = math.radians(k * 90 + 14)
        a1 = math.radians(k * 90 + 76)
        r1, r2 = R * 0.3, R - 60
        hueco += (f" M{F(c + r1 * math.cos(a0))} {F(c + r1 * math.sin(a0))} L{F(c + r2 * math.cos(a0))} {F(c + r2 * math.sin(a0))} "
                  f"A{F(r2)} {F(r2)} 0 0 1 {F(c + r2 * math.cos(a1))} {F(c + r2 * math.sin(a1))} L{F(c + r1 * math.cos(a1))} {F(c + r1 * math.sin(a1))} "
                  f"A{F(r1)} {F(r1)} 0 0 0 {F(c + r1 * math.cos(a0))} {F(c + r1 * math.sin(a0))} Z")
    if estilo == "rx":
        z(f'<path d="{d}{hueco}" fill="#bff8ff" fill-opacity="0.18" fill-rule="evenodd" stroke="#e8feff" stroke-width="5"/>',
          f'<circle cx="{c}" cy="{c}" r="{F(R * 0.12)}" fill="none" stroke="#e8feff" stroke-width="5"/>')
        z.guardar(textura=False)
        return _a(n)
    cols = ([(0, "#fff2b0"), (0.4, "#f0c050"), (0.8, "#a8701a"), (1, "#5a3a0a")] if estilo == "oro" else BRONCE_V)
    z(f'<path d="{d}{hueco}" fill="{z.rad((c - R * 0.4, c - R * 0.4), R * 1.6, cols)}" fill-rule="evenodd" stroke="{"#5a3a0a" if estilo == "oro" else "#122a20"}" stroke-width="4"/>',
      f'<circle cx="{c}" cy="{c}" r="{F(R - 52)}" fill="none" stroke="{"#ffe8a0" if estilo == "oro" else "#8ac0a0"}" stroke-width="4" opacity="0.6"/>',
      f'<circle cx="{c}" cy="{c}" r="{F(R * 0.14)}" fill="{"#7a4a0c" if estilo == "oro" else "#1e3a2e"}"/>',
      f'<circle cx="{c}" cy="{c}" r="{F(R * 0.06)}" fill="#1a1006"/>')
    if estilo == "verde":
        r = random.Random(len(n))
        z(_costra(z, d, r, 0, 0, w, h, 40))
    z.guardar(textura=(estilo != "oro"))
    return _a(n)


def manos_pov(n="manos_pov"):
    """Tus manos (vista en primera persona) sujetando algo por los lados: antebrazos que suben desde las esquinas de abajo,
    dorso de la mano a cada lado y los dedos que se agarran a la cara de delante. Va ENCIMA del objeto (z mayor),
    con el objeto centrado entre las dos manos (x 250 y 750 del lienzo). Mojadas."""
    z = Lz(n, 1000, 900, **SOL)
    piel = mat("#e8b48f", "#f6cfae", "#b97d5c")
    manga = mat("#2a6a8a", "#4a9aba", "#143a4e")
    for lado in (-1, 1):
        hx = 500 + lado * 270          # centro del dorso de la mano
        tubo(z, (500 + lado * 470, 960), (500 + lado * 380, 700), 110, 96, manga, bul=0.04)
        tubo(z, (500 + lado * 390, 730), (hx + lado * 20, 470), 80, 66, piel, bul=0.05)
        # dorso
        z(f'<path d="M{hx + lado * 60} 520 Q{hx + lado * 70} 380 {hx + lado * 20} 330 L{hx - lado * 40} 330 Q{hx - lado * 60} 430 {hx - lado * 40} 540 Z" '
          f'fill="{z.lin((hx + lado * 70, 0), (hx - lado * 60, 0), [(0, piel["s"]), (0.5, piel["b"]), (1, piel["l"])])}"/>')
        # cuatro dedos que se agarran a la cara de delante (hacia el centro)
        for k, (y, L) in enumerate(((360, 120), (410, 132), (460, 126), (508, 108))):
            x0, x1 = hx - lado * 30, hx - lado * (30 + L)
            z(f'<path d="M{x0} {y} L{x1} {y + 6}" stroke="{piel["s"]}" stroke-width="44" stroke-linecap="round"/>',
              f'<path d="M{x0} {y - 2} L{x1} {y + 4}" stroke="{piel["b"]}" stroke-width="36" stroke-linecap="round"/>',
              f'<path d="M{x0} {y - 10} L{x1 + lado * 6} {y - 5}" stroke="{piel["l"]}" stroke-width="8" stroke-linecap="round" opacity="0.7"/>',
              f'<ellipse cx="{x1 + lado * 4}" cy="{y + 3}" rx="10" ry="12" fill="#f8dccb" opacity="0.9"/>',
              f'<path d="M{(x0 + x1) / 2} {y - 16} L{(x0 + x1) / 2} {y + 18}" stroke="{piel["s"]}" stroke-width="3" opacity="0.5"/>')
        # pulgar por arriba
        z(f'<path d="M{hx - lado * 10} 360 Q{hx - lado * 30} 250 {hx - lado * 110} 230" stroke="{piel["s"]}" stroke-width="48" fill="none" stroke-linecap="round"/>',
          f'<path d="M{hx - lado * 10} 360 Q{hx - lado * 30} 250 {hx - lado * 110} 230" stroke="{piel["b"]}" stroke-width="40" fill="none" stroke-linecap="round"/>',
          f'<path d="M{hx} 340 Q{hx - lado * 20} 250 {hx - lado * 100} 222" stroke="{piel["l"]}" stroke-width="9" fill="none" stroke-linecap="round" opacity="0.7"/>')
    r = random.Random(6)
    for _ in range(22):
        x, y = r.choice([r.uniform(150, 330), r.uniform(670, 850)]), r.uniform(260, 860)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(4, 8))}" ry="{F(r.uniform(6, 11))}" fill="#e8faff" opacity="0.7"/>')
    z.guardar()
    return _a(n)


def caja_zapatos(n="caja_zapatos"):
    """Caja de zapatos de cartón, con la tapa puesta (sin marcas)."""
    z = Lz(n, 800, 520, **SALA)
    sombra_suelo(z, 400, 490, 360, 30)
    z(f'<path d="M80 200 L600 200 L600 470 L80 470 Z" fill="{z.lin((0, 200), (0, 470), [(0, "#c8955a"), (1, "#8a5a2e")])}"/>',
      f'<path d="M600 200 L740 130 L740 400 L600 470 Z" fill="{z.lin((600, 0), (740, 0), [(0, "#8a5a2e"), (1, "#5a3a1a")])}"/>',
      f'<path d="M60 170 L620 170 L760 100 L200 100 Z" fill="{z.lin((0, 100), (0, 170), [(0, "#f0c080"), (1, "#d8a060")])}"/>',
      f'<path d="M60 170 L620 170 L620 230 L60 230 Z" fill="{z.lin((0, 170), (0, 230), [(0, "#e0a868"), (1, "#b07a3e")])}"/>',
      f'<path d="M620 170 L760 100 L760 160 L620 230 Z" fill="#7a4e26"/>',
      '<path d="M90 300 L590 300" stroke="#7a4e26" stroke-width="3" opacity="0.35"/>',
      '<path d="M80 185 L600 185" stroke="#fff0d0" stroke-width="5" opacity="0.5"/>')
    z.guardar()
    return _a(n)


def barca(n="barca"):
    """Barca de los buscadores de esponjas: casco de madera pintado, vela latina y una cuerda que baja al agua."""
    z = Lz(n, 1000, 760, **SOL)
    z('<path d="M470 560 L470 90" stroke="#5a3a1e" stroke-width="16"/>',
      f'<path d="M478 100 Q720 260 800 520 L478 520 Z" fill="{z.lin((480, 0), (800, 0), [(0, "#fff8e8"), (0.7, "#e8dcc0"), (1, "#b8a888")])}"/>',
      '<path d="M478 100 Q720 260 800 520" stroke="#a89878" stroke-width="5" fill="none"/>',
      '<path d="M478 240 L700 300 M478 380 L760 420" stroke="#c8b898" stroke-width="3"/>')
    casco = "M60 520 Q90 640 260 670 L760 670 Q920 640 960 500 L960 470 Q700 540 470 540 Q240 540 60 470 Z"
    z(f'<path d="{casco}" fill="{z.lin((0, 470), (0, 680), [(0, "#3a8ac8"), (0.4, "#2a6aa0"), (1, "#14304a")])}"/>',
      '<path d="M60 470 Q240 540 470 540 Q700 540 960 470 L960 500 Q700 572 470 572 Q240 572 60 500 Z" fill="#f0e8d8"/>',
      '<path d="M90 600 Q480 640 930 590" stroke="#c8402a" stroke-width="12" fill="none"/>',
      '<path d="M120 640 Q480 676 880 640" stroke="#0e2234" stroke-width="5" fill="none" opacity="0.5"/>')
    z('<path d="M900 490 Q930 600 940 760" stroke="#c8b080" stroke-width="7" fill="none"/>')
    z.guardar()
    return _a(n)


def buzo(n="buzo"):
    """Buzo de 1900 con escafandra de cobre (tres ventanitas), traje de lona, botas de plomo y el tubo de aire."""
    z = Lz(n, 520, 1000, **SOL)
    lona = mat("#a89a80", "#d8ccb0", "#5a5040")
    tubo(z, (210, 600), (190, 930), 52, 46, lona, bul=0.05)
    tubo(z, (310, 600), (330, 930), 52, 46, lona, bul=0.05)
    tubo(z, (150, 360), (90, 600), 44, 40, lona, bul=0.06)
    tubo(z, (370, 360), (440, 590), 44, 40, lona, bul=0.06)
    z(f'<path d="M150 300 Q260 270 370 300 L380 640 Q260 670 140 640 Z" fill="{z.lin((140, 0), (380, 0), [(0, lona["l"]), (0.5, lona["b"]), (1, lona["s"])])}"/>',
      '<path d="M150 620 L370 620" stroke="#3a3428" stroke-width="22"/>')
    for x in (90, 440):
        z(f'<ellipse cx="{x}" cy="615" rx="36" ry="30" fill="#5a4636"/>')
    for x in (190, 330):
        z(f'<rect x="{x - 62}" y="910" width="124" height="70" rx="16" fill="{z.lin((0, 910), (0, 980), [(0, "#7a7a80"), (1, "#2a2a30")])}"/>')
    cobre = [(0, "#ffd0a0"), (0.4, "#d8803a"), (0.8, "#8a4418"), (1, "#3a1a08")]
    z(f'<path d="M140 300 Q260 250 380 300 L360 340 Q260 310 160 340 Z" fill="#b8692a"/>',
      f'<circle cx="260" cy="190" r="130" fill="{z.rad((210, 140), 190, cobre)}"/>')
    for x, y, rr in ((260, 190, 52), (150, 200, 26), (370, 200, 26)):
        z(f'<circle cx="{x}" cy="{y}" r="{rr + 12}" fill="#e8a060"/>',
          f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{z.rad((x - rr * 0.4, y - rr * 0.4), rr * 1.5, [(0, "#8ad0e8"), (1, "#0e2a3a")])}"/>')
    z('<path d="M220 160 L240 140" stroke="#ffffff" stroke-width="8" opacity="0.7" stroke-linecap="round"/>',
      '<path d="M330 80 Q380 20 470 0" stroke="#3a3428" stroke-width="22" fill="none"/>',
      '<path d="M190 100 Q230 70 290 70" stroke="#fff0d8" stroke-width="12" fill="none" opacity="0.55" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def mapa_grecia(n="mapa_grecia"):
    """Mapa de dibujo del sur de Grecia: mar Egeo, Peloponeso, Creta, Citera y la islita de Anticitera (sin rótulos)."""
    z = Lz(n, 1000, 1100, **SALA)
    z(f'<rect x="0" y="0" width="1000" height="1100" rx="20" fill="{z.rad((500, 500), 800, [(0, "#4a9ad0"), (1, "#1a4a7a")])}"/>')
    tierra = z.lin((0, 0), (0, 1100), [(0, "#e8d8a8"), (1, "#c8b07a")])
    r = random.Random(11)
    formas = [
        "M0 0 L1000 0 L1000 120 Q900 160 820 120 Q760 180 690 150 Q640 230 560 210 Q500 260 430 250 Q360 220 300 250 Q220 210 140 260 Q60 240 0 280 Z",
        "M200 300 Q300 270 400 300 Q450 340 430 400 Q470 460 440 520 Q470 600 420 640 Q400 580 370 570 Q350 640 320 660 Q300 600 270 580 Q250 640 220 650 Q210 560 180 520 Q150 440 170 380 Q160 330 200 300 Z",
        "M380 870 Q500 840 640 850 Q760 840 860 870 Q850 900 760 905 Q640 920 520 910 Q430 915 380 900 Z",
        "M340 700 Q370 690 380 720 Q365 745 340 735 Z",
        "M640 320 Q680 300 700 340 Q680 380 650 360 Z", "M720 420 Q750 410 760 440 Q735 460 715 445 Z",
        "M820 300 Q860 290 870 330 Q840 350 820 330 Z", "M760 560 Q790 550 800 580 Q770 600 755 585 Z",
        "M560 470 Q590 460 600 490 Q575 510 555 495 Z",
    ]
    for f in formas:
        z(f'<path d="{f}" fill="#0e2a4a" opacity="0.35" transform="translate(8 10)"/>', f'<path d="{f}" fill="{tierra}" stroke="#8a6a3a" stroke-width="4"/>')
    z('<circle cx="345" cy="790" r="13" fill="#e8d8a8" stroke="#8a6a3a" stroke-width="4"/>')
    for _ in range(40):
        x, y = r.uniform(0, 1000), r.uniform(300, 1100)
        z(f'<path d="M{F(x)} {F(y)} q12 -8 24 0 q12 8 24 0" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.25"/>')
    z('<rect x="0" y="0" width="1000" height="1100" rx="20" fill="none" stroke="#5a3a1a" stroke-width="14"/>')
    z.guardar()
    return _a(n)


def barco_griego(n="barco_griego"):
    """Barco mercante griego antiguo: casco redondo de tablas, popa curvada, vela cuadrada, remo de timón y ánforas."""
    z = Lz(n, 1000, 760, **SOL)
    z('<path d="M500 560 L500 80" stroke="#4a2e16" stroke-width="18"/>', '<path d="M300 110 L700 110" stroke="#4a2e16" stroke-width="14"/>')
    z(f'<path d="M310 112 Q500 140 690 112 Q710 300 680 470 Q500 500 320 470 Q290 300 310 112 Z" fill="{z.lin((300, 0), (700, 0), [(0, "#fff4dc"), (0.6, "#e8d4a8"), (1, "#b89a6a")])}"/>')
    for k in range(5):
        x = 360 + k * 70
        z(f'<path d="M{x} 125 Q{x - 8} 300 {x} 480" stroke="#a8865a" stroke-width="4" fill="none" opacity="0.6"/>')
    for k in range(7):
        x = 330 + k * 56
        z(f'<path d="M{x} 520 q12 -60 0 -80 q-12 20 0 80 Z" fill="#b8692a"/><ellipse cx="{x}" cy="440" rx="9" ry="5" fill="#7a3a14"/>')
    casco = "M60 470 Q120 650 320 680 L700 680 Q880 650 920 520 Q940 420 900 330 Q880 450 840 500 Q600 540 400 530 Q200 520 60 470 Z"
    z(f'<path d="{casco}" fill="{z.lin((0, 470), (0, 690), [(0, "#a8723e"), (0.5, "#7a4a22"), (1, "#3a200c")])}"/>')
    for k in range(4):
        y = 540 + k * 34
        z(f'<path d="M{80 + k * 30} {y} Q480 {y + 50} {900 - k * 30} {y - 30}" stroke="#3a200c" stroke-width="4" fill="none" opacity="0.6"/>')
    z('<path d="M900 330 Q960 250 920 210" stroke="#7a4a22" stroke-width="26" fill="none" stroke-linecap="round"/>',
      '<path d="M120 500 L60 700" stroke="#5a3418" stroke-width="16" stroke-linecap="round"/><ellipse cx="62" cy="700" rx="18" ry="40" fill="#5a3418"/>',
      '<path d="M200 520 Q500 560 850 500" stroke="#e8b880" stroke-width="5" fill="none" opacity="0.5"/>')
    z.guardar()
    return _a(n)


def bg_fondo_mar(L, sem=1811):
    """Fondo del mar Egeo: azul que se oscurece, rayos de luz desde arriba, arena con rocas, posidonia y restos del naufragio."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#3ab0d8"), (0.35, "#1a6a9a"), (0.75, "#0a3a5a"), (1, "#04182a"))))
    for k in range(6):
        x = 150 + k * 170 + r.uniform(-40, 40)
        L.add(f'<path d="M{x - 40:.0f} 0 L{x + 40:.0f} 0 L{x + 240:.0f} 1500 L{x + 60:.0f} 1500 Z" fill="#bff0ff" opacity="{r.uniform(0.05, 0.12):.2f}"/>')
    L.add(L.luz(540, 0, 700, 380, "#d8faff", 0.5))
    L.add(L.bruma(1300, 300, "#0a3a5a", 0.6))
    # rocas lejanas
    L.add(f'<path d="M0 1350 Q150 1250 300 1320 Q420 1230 560 1310 Q700 1260 820 1320 Q950 1270 {w} 1330 L{w} 1500 L0 1500 Z" fill="#0e3048" opacity="0.8"/>')
    # arena
    L.add(f'<path d="M0 1420 Q300 1390 600 1420 T{w} 1410 L{w} {h} L0 {h} Z" fill="{L.lg((0, "#8ab0a0"), (0.4, "#5a7a6a"), (1, "#1e3a3a"))}"/>')
    for _ in range(40):
        x, y = r.uniform(0, w), r.uniform(1440, 1900)
        L.add(f'<path d="M{x:.0f} {y:.0f} q20 -8 40 0" stroke="#bfe0d0" stroke-width="3" fill="none" opacity="0.3"/>')
    # restos de madera del barco
    for x0, a in ((60, -14), (760, 10), (860, -6)):
        L.add(f'<rect x="{x0}" y="1460" width="260" height="26" rx="8" fill="#3a2a1a" opacity="0.85" transform="rotate({a} {x0 + 130} 1473)"/>')
    # ánforas tumbadas
    for x, y, a in ((180, 1560, -70), (880, 1600, 60), (640, 1720, -100)):
        L.add(f'<g transform="rotate({a} {x} {y})"><path d="M{x - 30} {y - 90} Q{x - 60} {y} {x - 10} {y + 90} L{x + 10} {y + 90} Q{x + 60} {y} {x + 30} {y - 90} Z" fill="#8a5a3a"/>'
              f'<rect x="{x - 14}" y="{y - 120}" width="28" height="34" fill="#6a3a22"/></g>')
    # posidonia
    for _ in range(18):
        x = r.uniform(0, w)
        y = r.uniform(1430, 1560)
        for k in range(3):
            L.add(f'<path d="M{x:.0f} {y:.0f} q{r.uniform(-30, 30):.0f} -{r.uniform(60, 120):.0f} {r.uniform(-20, 40):.0f} -{r.uniform(120, 220):.0f}" stroke="#2a6a4a" stroke-width="7" fill="none" opacity="0.75" stroke-linecap="round"/>')
    L.add(L.polvo(120, 0, 200, w, 1700, "#d8faff", 3, 0.5, sem=4))
    L.add(L.oscuridad(540, 900, 900, 1300, "#020c16", 0.7, 0.0, 0.25))
    return {}


def bg_egeo(L, sem=1812):
    """Mar Egeo de día: cielo, una isla rocosa en el horizonte y el mar con brillos (aquí flota la barca)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#4a9ae0"), (0.45, "#9ad0f0"), (0.5, "#d8eef8"), (1, "#d8eef8"))))
    L.add(L.luz(820, 380, 300, 300, "#fff6d8", 0.7))
    L.add('<circle cx="820" cy="380" r="70" fill="#fffbe8"/>')
    for _ in range(4):
        x, y = r.uniform(0, w), r.uniform(200, 700)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(80, 160):.0f}" ry="{r.uniform(18, 34):.0f}" fill="#ffffff" opacity="0.7"/>')
    L.add(f'<path d="M80 960 Q180 820 300 860 Q380 780 480 870 Q560 900 620 960 Z" fill="{L.lg((0, "#8a7a6a"), (1, "#5a5048"))}"/>',
          '<path d="M300 860 Q380 780 480 870" stroke="#c8b8a0" stroke-width="5" fill="none" opacity="0.6"/>')
    L.add(f'<path d="M0 955 L{w} 955 L{w} {h} L0 {h} Z" fill="{L.lg((0, "#3a8ac8"), (0.3, "#1f6aa8"), (1, "#0a2a50"))}"/>')
    for _ in range(90):
        y = r.uniform(970, 1900)
        x = r.uniform(-50, w)
        lw = r.uniform(30, 120) * (0.4 + (y - 960) / 900)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{lw / 2:.0f} -{lw * 0.12:.0f} {lw:.0f} 0" stroke="#bfe8ff" stroke-width="{r.uniform(2, 5):.1f}" fill="none" opacity="{r.uniform(0.2, 0.55):.2f}"/>')
    for _ in range(30):
        x, y = r.uniform(650, 1000), r.uniform(960, 1200)
        L.add(f'<path d="M{x:.0f} {y:.0f} l{r.uniform(10, 30):.0f} 0" stroke="#ffffff" stroke-width="3" opacity="0.7"/>')
    return {}


def vitrina(n="vitrina"):
    """Vitrina de museo: peana de madera oscura y urna de cristal casi transparente con reflejos."""
    z = Lz(n, 620, 1000, **SALA)
    sombra_suelo(z, 310, 975, 260, 26)
    z(f'<rect x="90" y="560" width="440" height="410" fill="{z.lin((90, 0), (530, 0), [(0, "#6a4026"), (0.4, "#8a5a36"), (1, "#3a2010")])}"/>',
      '<rect x="70" y="540" width="480" height="40" rx="6" fill="#4a2a14"/>',
      '<rect x="70" y="545" width="480" height="8" fill="#c8905a" opacity="0.6"/>',
      f'<rect x="80" y="80" width="460" height="460" fill="#cfefff" opacity="0.10"/>',
      '<rect x="80" y="80" width="460" height="460" fill="none" stroke="#e8f8ff" stroke-width="6" opacity="0.7"/>',
      '<path d="M80 80 L130 40 L590 40 L540 80 M540 80 L590 40 L590 500 L540 540" stroke="#e8f8ff" stroke-width="5" fill="#cfefff" fill-opacity="0.08" opacity="0.7"/>',
      '<path d="M130 120 L210 120 L120 300 Z" fill="#ffffff" opacity="0.18"/>',
      '<path d="M470 400 L520 300 L520 420 Z" fill="#ffffff" opacity="0.12"/>')
    z.guardar(textura=False)
    return _a(n)


def fragmento(n, sem):
    """Trozo suelto del mecanismo: bronce verde roto, a veces con el borde de una rueda dentada."""
    z = Lz(n, 400, 360, **SOL)
    r = random.Random(sem)
    d = _blob(200, 180, 150 + r.uniform(-20, 20), 120 + r.uniform(-20, 20), 9, r, 0.25, rot=r.uniform(0, 3))
    z(f'<path d="{d}" fill="#0e1a14" opacity="0.4" transform="translate(8 10)"/>', f'<path d="{d}" fill="{z.rad((140, 120), 260, BRONCE_V)}"/>')
    z(_costra(z, d, r, 40, 40, 360, 320, 30))
    if sem % 2:
        cx, cy, R = 200 + r.uniform(-30, 30), 190 + r.uniform(-20, 20), 90
        s = ""
        for k in range(16):
            a = math.pi * 2 * k / 16
            s += f'<path d="M{F(cx + R * math.cos(a))} {F(cy + R * math.sin(a))} L{F(cx + (R + 16) * math.cos(a + 0.1))} {F(cy + (R + 16) * math.sin(a + 0.1))}" stroke="#c8f0d4" stroke-width="5" opacity="0.6"/>'
        z(f'<g clip-path="{z.clip(d)}"><circle cx="{F(cx)}" cy="{F(cy)}" r="{R}" fill="none" stroke="#c8f0d4" stroke-width="6" opacity="0.5"/>{s}</g>')
    z(f'<path d="{d}" fill="none" stroke="#0e1a14" stroke-width="4" opacity="0.6"/>')
    z.guardar()
    return _a(n)


def bloque_rx(n="bloque_rx"):
    """El bulto visto con rayos X: silueta translúcida y, dentro, las ruedas dentadas superpuestas."""
    z = Lz(n, 800, 640, **FRIO)
    r = random.Random(1901)
    d = _blob(400, 330, 340, 270, 14, r, 0.08, rot=0.2)
    z(f'<path d="{d}" fill="#bff8ff" opacity="0.12" stroke="#bff8ff" stroke-width="5" stroke-opacity="0.6"/>')
    r2 = random.Random(4)
    for cx, cy, R, nd in ((360, 300, 190, 48), (560, 220, 90, 22), (560, 430, 110, 28), (230, 460, 80, 20), (470, 320, 60, 16)):
        p = []
        for k in range(nd * 2):
            a = math.pi * k / nd + r2.uniform(0, 0.01)
            rr = R if k % 2 == 0 else R - 14
            p.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        z(f'<path d="{_pts(p)}" fill="none" stroke="#f0ffff" stroke-width="4" opacity="0.85"/>',
          f'<circle cx="{cx}" cy="{cy}" r="{F(R * 0.15)}" fill="none" stroke="#f0ffff" stroke-width="4" opacity="0.85"/>')
        for k in range(4):
            a = math.radians(k * 90 + 45)
            z(f'<path d="M{F(cx + R * 0.15 * math.cos(a))} {F(cy + R * 0.15 * math.sin(a))} L{F(cx + (R - 18) * math.cos(a))} {F(cy + (R - 18) * math.sin(a))}" stroke="#f0ffff" stroke-width="4" opacity="0.7"/>')
    z.guardar(textura=False)
    return _a(n)


def mecanismo(n="mecanismo"):
    """Reconstrucción de dibujo del mecanismo: caja de madera con la placa de bronce delante y el gran dial
    (anillo de los días, anillo del zodiaco con marcas, sin letras). Las agujas van aparte (`puntero_sol`, `puntero_luna`)."""
    z = Lz(n, 800, 1000, **SALA)
    sombra_suelo(z, 400, 975, 380, 28)
    z(f'<rect x="40" y="40" width="720" height="920" rx="20" fill="{z.lin((40, 0), (760, 0), [(0, "#8a5a32"), (0.4, "#b07a46"), (1, "#4a2a12")])}"/>')
    for k in range(9):
        z(f'<path d="M{60 + k * 80} 50 Q{70 + k * 80} 500 {60 + k * 80} 950" stroke="#5a3418" stroke-width="3" opacity="0.35" fill="none"/>')
    z(f'<rect x="90" y="90" width="620" height="820" rx="12" fill="{z.lin((90, 90), (710, 910), [(0, "#f0c878"), (0.45, "#c8903a"), (1, "#6a4414")])}"/>')
    cx, cy = 400, 440
    z(f'<circle cx="{cx}" cy="{cy}" r="290" fill="#3a2408" opacity="0.4" transform="translate(6 8)"/>',
      f'<circle cx="{cx}" cy="{cy}" r="290" fill="{z.rad((cx - 90, cy - 110), 380, [(0, "#fff0b8"), (0.5, "#d8a040"), (1, "#7a4e14")])}"/>',
      f'<circle cx="{cx}" cy="{cy}" r="250" fill="none" stroke="#5a3a0a" stroke-width="5"/>',
      f'<circle cx="{cx}" cy="{cy}" r="190" fill="none" stroke="#5a3a0a" stroke-width="5"/>',
      f'<circle cx="{cx}" cy="{cy}" r="185" fill="{z.rad((cx - 60, cy - 60), 240, [(0, "#1e3a6a"), (1, "#0a1430")])}"/>')
    for k in range(72):
        a = math.radians(k * 5)
        r1 = 270 if k % 6 else 255
        z(f'<path d="M{F(cx + r1 * math.cos(a))} {F(cy + r1 * math.sin(a))} L{F(cx + 288 * math.cos(a))} {F(cy + 288 * math.sin(a))}" stroke="#4a2e08" stroke-width="{3 if k % 6 else 6}"/>')
    for k in range(12):
        a = math.radians(k * 30 + 15)
        z(f'<path d="M{F(cx + 190 * math.cos(a - 0.26))} {F(cy + 190 * math.sin(a - 0.26))} L{F(cx + 250 * math.cos(a - 0.26))} {F(cy + 250 * math.sin(a - 0.26))}" stroke="#5a3a0a" stroke-width="4"/>',
          f'<circle cx="{F(cx + 220 * math.cos(a))}" cy="{F(cy + 220 * math.sin(a))}" r="9" fill="#5a3a0a"/>')
    r = random.Random(5)
    for _ in range(40):
        a, rr = r.uniform(0, 6.28), r.uniform(0, 170)
        z(f'<circle cx="{F(cx + rr * math.cos(a))}" cy="{F(cy + rr * math.sin(a))}" r="{F(r.uniform(1.5, 3.5))}" fill="#ffffff" opacity="{r.uniform(0.3, 0.9):.2f}"/>')
    # dos diales pequeños abajo
    for x in (250, 550):
        z(f'<circle cx="{x}" cy="810" r="70" fill="{z.rad((x - 20, 790), 90, [(0, "#fff0b8"), (1, "#8a5a1a")])}" stroke="#5a3a0a" stroke-width="5"/>',
          f'<path d="M{x} 810 L{x + 40} 770" stroke="#3a2408" stroke-width="7" stroke-linecap="round"/>')
    z(f'<path d="M110 110 Q300 90 500 120" stroke="#fff8d8" stroke-width="10" fill="none" opacity="0.4" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def puntero(n, bola, largo=300, r_bola=34):
    """Aguja del dial que gira sobre el centro del lienzo: varilla dorada hacia arriba con una bola (Sol o Luna)."""
    w, h = 120, 2 * largo + 60
    c = (60, h / 2)
    z = Lz(n, w, h, **SOL)
    z(f'<path d="M{c[0] - 6} {c[1]} L{c[0] - 3} {c[1] - largo} L{c[0] + 3} {c[1] - largo} L{c[0] + 6} {c[1]} Z" fill="{z.lin((50, 0), (70, 0), [(0, "#a8701a"), (0.5, "#fff2b0"), (1, "#7a4a0c")])}"/>',
      f'<circle cx="{c[0]}" cy="{c[1]}" r="18" fill="#7a4a0c"/><circle cx="{c[0]}" cy="{c[1]}" r="8" fill="#fff2b0"/>')
    y = c[1] - largo + r_bola + 10
    if bola == "sol":
        z(f'<circle cx="60" cy="{F(y)}" r="{r_bola + 10}" fill="#ffd060" opacity="0.35"/>',
          f'<circle cx="60" cy="{F(y)}" r="{r_bola}" fill="{z.rad((48, y - 12), r_bola * 1.4, [(0, "#fffbe0"), (0.5, "#ffc830"), (1, "#c86a0a")])}"/>')
    else:
        z(f'<circle cx="60" cy="{F(y)}" r="{r_bola}" fill="#1a1a22"/>',
          f'<path d="M60 {F(y - r_bola)} A{r_bola} {r_bola} 0 0 1 60 {F(y + r_bola)} Z" fill="{z.lin((60, 0), (100, 0), [(0, "#f4f4f4"), (1, "#a8a8b0")])}"/>',
          f'<circle cx="60" cy="{F(y)}" r="{r_bola}" fill="none" stroke="#fff2b0" stroke-width="3"/>')
    z.guardar(textura=False)
    return _a(n)


def manivela(n="manivela"):
    """Manivela de madera y bronce que gira sobre el centro del lienzo."""
    z = Lz(n, 420, 420, **SALA)
    z(f'<circle cx="210" cy="210" r="56" fill="{z.rad((190, 190), 70, [(0, "#fff0b8"), (1, "#8a5a1a")])}"/>',
      f'<path d="M196 210 L196 60 L224 60 L224 210 Z" fill="{z.lin((196, 0), (224, 0), [(0, "#a8701a"), (0.5, "#fff2b0"), (1, "#7a4a0c")])}"/>',
      f'<ellipse cx="210" cy="50" rx="40" ry="44" fill="{z.rad((196, 34), 60, [(0, "#d8a070"), (0.6, "#8a5a32"), (1, "#3a2010")])}"/>',
      '<circle cx="210" cy="210" r="16" fill="#5a3a0a"/>')
    z.guardar(textura=False)
    return _a(n)


def dial_juegos(n="dial_juegos"):
    """Dial pequeño de los juegos: rueda de bronce partida en cuatro sectores con una corona de laurel en el centro."""
    z = Lz(n, 560, 560, **SALA)
    c = 280
    z(f'<circle cx="{c}" cy="{c}" r="250" fill="{z.rad((220, 220), 330, [(0, "#fff0b8"), (0.5, "#d8a040"), (1, "#7a4e14")])}" stroke="#5a3a0a" stroke-width="8"/>',
      f'<circle cx="{c}" cy="{c}" r="200" fill="none" stroke="#5a3a0a" stroke-width="5"/>')
    for k in range(4):
        a = math.radians(k * 90 + 45)
        z(f'<path d="M{F(c + 120 * math.cos(a))} {F(c + 120 * math.sin(a))} L{F(c + 250 * math.cos(a))} {F(c + 250 * math.sin(a))}" stroke="#5a3a0a" stroke-width="6"/>')
        b = math.radians(k * 90)
        z(f'<circle cx="{F(c + 225 * math.cos(b))}" cy="{F(c + 225 * math.sin(b))}" r="12" fill="#5a3a0a"/>')
    for lado in (-1, 1):   # corona de laurel: dos ramas que suben y casi se cierran arriba
        z(f'<path d="M{c} {c + 110} A110 110 0 0 {1 if lado > 0 else 0} {F(c + lado * 40)} {F(c - 102)}" stroke="#2a5a1a" stroke-width="6" fill="none"/>')
        for k in range(9):
            a = math.radians(90 - lado * (20 + k * 19))
            x, y = c + 110 * math.cos(a), c + 110 * math.sin(a)
            rot = math.degrees(a) + 90 + lado * 35
            for off in (-1, 1):
                z(f'<ellipse cx="{F(x + off * 16 * math.cos(a))}" cy="{F(y + off * 16 * math.sin(a))}" rx="26" ry="10" fill="{"#5a9a3a" if off > 0 else "#3a7a2a"}" '
                  f'stroke="#1e4a10" stroke-width="2" transform="rotate({rot + off * 25:.0f} {F(x + off * 16 * math.cos(a))} {F(y + off * 16 * math.sin(a))})"/>')
    z.guardar(textura=False)
    return _a(n)


def reloj_astro(n="reloj_astro"):
    """Torre de piedra medieval con un reloj astronómico: esfera azul y dorada con anillo del zodiaco y una aguja con sol."""
    z = Lz(n, 720, 1400, **SALA)
    piedra = z.lin((60, 0), (660, 0), [(0, "#e8d8b8"), (0.5, "#c8b08a"), (1, "#7a6648")])
    z(f'<rect x="80" y="300" width="560" height="1100" fill="{piedra}"/>',
      f'<path d="M60 310 L360 40 L660 310 Z" fill="{z.lin((0, 40), (0, 310), [(0, "#3a4a5a"), (1, "#1a2430")])}"/>',
      '<path d="M360 40 L360 0" stroke="#c8a040" stroke-width="10"/><circle cx="360" cy="0" r="14" fill="#ffd060"/>')
    for k in range(14):
        y = 330 + k * 78
        z(f'<path d="M80 {y} L640 {y}" stroke="#8a7658" stroke-width="3" opacity="0.5"/>')
        for j in range(4):
            x = 80 + (j + (k % 2) * 0.5) * 150
            z(f'<path d="M{F(x)} {y} L{F(x)} {y + 78}" stroke="#8a7658" stroke-width="3" opacity="0.4"/>')
    cx, cy = 360, 640
    z(f'<circle cx="{cx}" cy="{cy}" r="240" fill="#5a4a30" opacity="0.4" transform="translate(6 8)"/>',
      f'<circle cx="{cx}" cy="{cy}" r="240" fill="{z.rad((cx - 60, cy - 60), 300, [(0, "#fff0b8"), (0.6, "#d8a040"), (1, "#7a4e14")])}"/>',
      f'<circle cx="{cx}" cy="{cy}" r="200" fill="{z.lin((0, cy - 200), (0, cy + 200), [(0, "#2a6ad0"), (0.55, "#1a3a8a"), (0.56, "#6a3a1a"), (1, "#1a0a04")])}"/>',
      f'<circle cx="{cx + 40}" cy="{cy - 50}" r="120" fill="none" stroke="#ffd060" stroke-width="10"/>')
    for k in range(24):
        a = math.radians(k * 15)
        z(f'<path d="M{F(cx + 205 * math.cos(a))} {F(cy + 205 * math.sin(a))} L{F(cx + 235 * math.cos(a))} {F(cy + 235 * math.sin(a))}" stroke="#4a2e08" stroke-width="5"/>')
    for k in range(12):
        a = math.radians(k * 30)
        z(f'<circle cx="{F(cx + 40 + 120 * math.cos(a))}" cy="{F(cy - 50 + 120 * math.sin(a))}" r="9" fill="#ffd060"/>')
    z(f'<path d="M{cx} {cy} L{cx + 150} {cy - 120}" stroke="#ffd060" stroke-width="10" stroke-linecap="round"/>',
      f'<circle cx="{cx + 120}" cy="{cy - 96}" r="22" fill="#ffe890" stroke="#c88a1a" stroke-width="4"/>',
      f'<circle cx="{cx}" cy="{cy}" r="16" fill="#ffd060"/>')
    for x in (200, 520):
        z(f'<path d="M{x - 50} 1100 L{x - 50} 980 Q{x} 900 {x + 50} 980 L{x + 50} 1100 Z" fill="#2a1e14"/>')
    z('<path d="M180 1400 L180 1250 Q360 1120 540 1250 L540 1400 Z" fill="#3a2a1a"/>')
    z.guardar()
    return _a(n)


# =========================================================================== GENERAR
def nuevas(dirsvg):
    """Solo las piezas de este lote (necesita que `dirsvg` tenga ya `luna_oculta` y `luna_corte`)."""
    ilus.OUT = dirsvg
    # 01
    luna_grietas(); luna_corte_fria(); uva_sola(); pasa(); plato(); plato_roto(); falla("falla_a", "a"); falla("falla_b", "b")
    sonda_lro(); foto_escarpe("foto_escarpe", 1); foto_escarpe("foto_escarpe_2", 2); foto_escarpe("foto_escarpe_3", 3); rover_lunar()
    # 02
    tardigrado("tardigrado_a", "a"); tardigrado("tardigrado_b", "b"); tardigrado_tun()
    huevo_tardi(); huevo_tardi("huevo_tardi_abierto", True); alfiler(); foton(); foton_abierto()
    # 03
    bloque_bronce(); engranaje("engranaje_oro"); engranaje("engranaje_oro_peq", 150, 24); engranaje("engranaje_verde", 200, 30, "verde")
    engranaje("engranaje_rx", 200, 30, "rx"); manos_pov(); caja_zapatos(); barca(); buzo(); mapa_grecia(); barco_griego(); vitrina()
    fragmento("fragmento_a", 1); fragmento("fragmento_b", 2); fragmento("fragmento_c", 3); fragmento("fragmento_d", 5); bloque_rx()
    mecanismo(); puntero("puntero_sol", "sol"); puntero("puntero_luna", "luna", 220, 30); manivela(); dial_juegos(); reloj_astro()
    fondos = ((bg_escarpe, "bg_escarpe"), (bg_fondo_mar, "bg_fondo_mar"), (bg_egeo, "bg_egeo"))
    for i, (f, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 9800 + i * 13)
        f(L)
        L.guardar(dirsvg, nombre)
        _a(nombre)
    return dirsvg


def generar(dirsvg):
    T03.generar(dirsvg)
    nuevas(dirsvg)
    return dirsvg


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "svg"
    if "--nuevas" in sys.argv:   # DIR_SVG tiene que traer ya luna_oculta.svg y luna_corte.svg
        print(nuevas(d), len(NOMBRES))
    else:
        print(generar(d))
