"""Ilustraciones del lote 2026-12-01-tarde (Agente 20:00 (Jorge)), con el ESTILO DEL VÍDEO LARGO (DECISIONS 2026-11-26).
Reutiliza todo el arte anterior (`ilus_1129t.generar`, que trae el del vídeo largo y los lotes 25..29-tarde) y añade solo
las piezas nuevas: 01 la Luna sonó como una campana · 02 el hipo · 03 las cataratas del Iguazú.
Uso: python3 ilus_1201t.py DIR_SVG"""
import importlib.util, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import Lz, busto, _pj, mat, F, sombra_suelo, PIEL2, PIEL3, PIEL4, mix  # noqa: E402

_spec = importlib.util.spec_from_file_location("ilus_1129t", os.path.join(RAIZ, "lotes", "2026-11-29-tarde", "generadores", "ilus_1129t.py"))
T29 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T29)
T25 = T29.T25

SALA = dict(luz=(-0.6, -0.8), rim="#fff1d8")
SOL = dict(luz=(-0.7, -0.7), rim="#ffffff")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


# =========================================================================== 01 · la Luna campana
def modulo_ascenso(n="modulo_ascenso"):
    """Etapa de ascenso del módulo lunar (sin patas): cuerpo facetado plateado y dorado, ventanas triangulares, tobera abajo."""
    w, h = 640, 600
    z = Lz(n, w, h, **SOL)
    plata = mat("#9aa2ac", "#e6ebf0", "#4a525c")
    oro = mat("#b8862a", "#ffd878", "#5a3a0a")
    # tobera
    z(f'<path d="M270 470 L370 470 L400 585 L240 585 Z" fill="{z.lin((240, 0), (400, 0), [(0, "#2a2a30"), (0.45, "#7a7a84"), (1, "#18181c")])}"/>')
    # cuerpo inferior (hombros) facetado
    d = "M90 300 L170 210 L470 210 L560 300 L540 470 L100 470 Z"
    z(f'<path d="{d}" fill="{z.lin((90, 0), (560, 0), [(0, plata["l"]), (0.5, plata["b"]), (1, plata["s"])])}"/>')
    for x0, x1 in ((170, 230), (300, 340), (430, 470)):
        z(f'<path d="M{x0} 210 L{x1} 210 L{x1 + 20} 470 L{x0 + 10} 470 Z" fill="#ffffff" opacity="0.10"/>')
    # paneles dorados (aislante)
    z(f'<path d="M110 320 L200 320 L195 455 L118 455 Z" fill="{z.lin((110, 0), (200, 0), [(0, oro["l"]), (1, oro["s"])])}"/>',
      f'<path d="M440 320 L530 320 L522 455 L445 455 Z" fill="{z.lin((440, 0), (530, 0), [(0, oro["b"]), (1, oro["s"])])}"/>')
    for k in range(6):
        z(f'<path d="M{118 + k * 13} 330 L{114 + k * 13} 450" stroke="#7a5212" stroke-width="2" opacity="0.5"/>')
    # cabina (frente)
    z(f'<path d="M200 210 L250 110 L390 110 L440 210 Z" fill="{z.lin((0, 110), (0, 210), [(0, plata["l"]), (1, plata["s"])])}"/>',
      f'<path d="M250 230 L310 230 L290 300 L240 300 Z" fill="#141820"/><path d="M330 230 L390 230 L400 300 L350 300 Z" fill="#141820"/>',
      f'<path d="M256 240 L300 240 L292 262 Z" fill="#ffffff" opacity="0.35"/>')
    # escotilla y antenas
    z(f'<rect x="275" y="330" width="90" height="110" rx="8" fill="{z.lin((275, 0), (365, 0), [(0, "#c8ced6"), (1, "#5a626c")])}"/>',
      f'<rect x="285" y="340" width="70" height="90" rx="6" fill="none" stroke="#3a4048" stroke-width="4"/>')
    z(f'<path d="M420 110 L470 30" stroke="#c8ced6" stroke-width="7"/><circle cx="474" cy="26" r="26" fill="none" stroke="#e6ebf0" stroke-width="6"/>',
      f'<path d="M210 120 L170 60" stroke="#c8ced6" stroke-width="5"/><path d="M150 50 L190 70 L170 40 Z" fill="#e6ebf0"/>')
    # propulsores de maniobra (cuatro grupos)
    for x in (90, 560):
        z(f'<rect x="{x - 18}" y="240" width="36" height="36" rx="5" fill="#5a626c"/><path d="M{x - 8} 240 L{x + 8} 240 L{x + 14} 214 L{x - 14} 214 Z" fill="#2a2e34"/>')
    z(f'<path d="M95 300 L170 210" stroke="#ffffff" stroke-width="5" opacity="0.5"/>')
    z.guardar()
    return _a(n)


def sismometro(n="sismometro"):
    """Sismómetro del Apolo: cilindro con cúpula plateada sobre una falda de lámina térmica extendida en el suelo."""
    w, h = 620, 380
    z = Lz(n, w, h, **SOL)
    sombra_suelo(z, 310, 340, 290, 34)
    # falda de lámina aislante (arrugada, plateada y dorada)
    r = random.Random(4)
    pts = []
    for k in range(18):
        a = k / 18 * 2 * math.pi
        rr = 1 + r.uniform(-0.08, 0.08)
        pts.append((310 + 280 * rr * math.cos(a), 300 + 62 * rr * math.sin(a)))
    d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts) + " Z"
    z(f'<path d="{d}" fill="{z.lin((30, 0), (590, 0), [(0, "#e8d8a8"), (0.4, "#c0a050"), (0.7, "#f6eccc"), (1, "#8a7030")])}"/>')
    for k in range(12):
        x = r.uniform(60, 560)
        z(f'<path d="M{F(x)} {F(r.uniform(260, 290))} L{F(x + r.uniform(-40, 40))} {F(r.uniform(310, 345))}" stroke="#7a6020" stroke-width="2" opacity="0.4"/>')
    # cilindro y cúpula
    met = mat("#8a929c", "#eef2f6", "#3a424c")
    z(f'<rect x="230" y="150" width="160" height="150" fill="{z.lin((230, 0), (390, 0), [(0, met["l"]), (0.55, met["b"]), (1, met["s"])])}"/>',
      f'<ellipse cx="310" cy="300" rx="80" ry="18" fill="{met["s"]}"/>',
      f'<path d="M230 150 A80 60 0 0 1 390 150 Z" fill="{z.lin((230, 0), (390, 0), [(0, "#ffffff"), (0.5, met["l"]), (1, met["s"])])}"/>',
      f'<ellipse cx="290" cy="120" rx="22" ry="9" fill="#ffffff" opacity="0.6"/>')
    # cable
    z(f'<path d="M390 260 Q470 250 520 290 T600 300" stroke="#2a2a2e" stroke-width="6" fill="none"/>')
    z.guardar()
    return _a(n)


def sismograma(n="sismograma", corto=False):
    """Tira de papel con la señal sísmica: crece y tarda muchísimo en apagarse (o se apaga enseguida si `corto`)."""
    w, h = 1700, 420
    z = Lz(n, w, h, **SALA)
    z(f'<rect x="0" y="20" width="{w}" height="{h - 40}" rx="14" fill="{z.lin((0, 20), (0, h - 20), [(0, "#f6f0e0"), (1, "#d8ccb0")])}"/>')
    for k in range(0, w, 50):
        z(f'<path d="M{k} 30 L{k} {h - 30}" stroke="#c8a890" stroke-width="1.4" opacity="0.6"/>')
    for k in range(40, h - 30, 40):
        z(f'<path d="M0 {k} L{w} {k}" stroke="#c8a890" stroke-width="1.4" opacity="0.6"/>')
    r = random.Random(12 if not corto else 13)
    pts = []
    for i in range(0, w, 4):
        t = i / w
        if corto:
            env = 0 if t < 0.08 else (math.exp(-(t - 0.08) * 18) * 150)
        else:
            env = 0 if t < 0.05 else (min(1, (t - 0.05) / 0.12) * 150 * math.exp(-max(0, t - 0.17) * 1.4))
        y = h / 2 + env * math.sin(i * 0.33 + r.uniform(-0.6, 0.6)) * r.uniform(0.5, 1.0) + r.uniform(-2, 2)
        pts.append((i, y))
    d = "M" + " L".join(f"{F(x)} {F(y)}" for x, y in pts)
    z(f'<path d="{d}" stroke="#1a1a2a" stroke-width="3.2" fill="none" stroke-linejoin="round"/>')
    z.guardar(textura=False)
    return _a(n)


def campana(n="campana"):
    """Campana de iglesia de bronce colgada de su yugo de madera, con el badajo dentro."""
    w, h = 700, 820
    z = Lz(n, w, h, **SALA)
    mad = mat("#6a4224", "#a46a3c", "#2e1a0c")
    z(f'<rect x="80" y="30" width="540" height="80" rx="14" fill="{z.lin((0, 30), (0, 110), [(0, mad["l"]), (1, mad["s"])])}"/>',
      f'<rect x="300" y="100" width="100" height="70" fill="{mad["s"]}"/>')
    br = mat("#9a6a24", "#f0c46a", "#4a2a08")
    d = "M350 150 C250 150 230 200 225 300 C220 420 200 560 110 660 L590 660 C500 560 480 420 475 300 C470 200 450 150 350 150 Z"
    z(f'<path d="{d}" fill="{z.lin((110, 0), (590, 0), [(0, br["s"]), (0.28, br["l"]), (0.45, br["b"]), (1, br["s"])])}"/>')
    z(f'<path d="M110 660 C200 700 500 700 590 660 C560 640 140 640 110 660 Z" fill="{br["s"]}"/>',
      f'<ellipse cx="350" cy="664" rx="240" ry="34" fill="#2a1604"/>')
    # badajo
    z(f'<path d="M350 300 L350 640" stroke="#3a2a14" stroke-width="16"/><circle cx="350" cy="650" r="34" fill="{z.rad((340, 640), 40, [(0, "#8a7040"), (1, "#2a1a08")])}"/>')
    # anillos decorativos y brillo
    z(f'<path d="M232 260 C300 250 400 250 468 260" stroke="#5a3a10" stroke-width="8" fill="none" opacity="0.6"/>',
      f'<path d="M140 620 C260 606 440 606 560 620" stroke="#5a3a10" stroke-width="10" fill="none" opacity="0.6"/>',
      f'<path d="M270 190 C250 300 240 480 170 620" stroke="#fff4c8" stroke-width="18" fill="none" opacity="0.35"/>')
    z.guardar()
    return _a(n)


def luna_corte(n="luna_corte"):
    """Media Luna en corte: corteza rota en bloques (megarregolito), manto gris y núcleo pequeño; superficie con cráteres."""
    w, h = 1000, 620
    z = Lz(n, w, h, **SOL)
    cx, cy, R = 500, 560, 480
    z(f'<path d="M{cx - R} {cy} A{R} {R} 0 0 1 {cx + R} {cy} Z" fill="{z.rad((cx - 120, cy - 300), R * 1.2, [(0, "#d8d6d0"), (0.6, "#9a9894"), (1, "#4a4a4c")])}"/>')
    # cara del corte (plano)
    z(f'<path d="M{cx - R + 40} {cy} A{R - 40} {R - 40} 0 0 1 {cx + R - 40} {cy} Z" fill="#6a6660"/>',
      f'<path d="M{cx - R + 110} {cy} A{R - 110} {R - 110} 0 0 1 {cx + R - 110} {cy} Z" fill="{z.rad((cx, cy), R - 110, [(0, "#a8784a"), (0.4, "#7a6a58"), (1, "#5a5650")])}"/>',
      f'<path d="M{cx - 150} {cy} A150 150 0 0 1 {cx + 150} {cy} Z" fill="{z.rad((cx, cy), 150, [(0, "#ffb060"), (0.6, "#c86a2a"), (1, "#7a3a14")])}"/>')
    # corteza en bloques rotos (anillo exterior)
    r = random.Random(21)
    for k in range(60):
        a0 = math.pi + k / 60 * math.pi
        a1 = a0 + math.pi / 60
        r0, r1 = R - 40 - r.uniform(0, 10), R - 112 + r.uniform(0, 12)
        p = [(cx + r0 * math.cos(a0), cy + r0 * math.sin(a0)), (cx + r0 * math.cos(a1), cy + r0 * math.sin(a1)),
             (cx + r1 * math.cos(a1), cy + r1 * math.sin(a1)), (cx + r1 * math.cos(a0), cy + r1 * math.sin(a0))]
        tono = mix("#7a7670", "#b0aca4", r.uniform(0, 1))
        z(f'<path d="M{F(p[0][0])} {F(p[0][1])} L{F(p[1][0])} {F(p[1][1])} L{F(p[2][0])} {F(p[2][1])} L{F(p[3][0])} {F(p[3][1])} Z" fill="{tono}" stroke="#2a2826" stroke-width="3"/>')
        if r.random() < 0.6:
            rm = (r0 + r1) / 2
            am = (a0 + a1) / 2
            z(f'<path d="M{F(cx + r0 * math.cos(am))} {F(cy + r0 * math.sin(am))} L{F(cx + rm * math.cos(am + 0.01))} {F(cy + rm * math.sin(am + 0.01))}" stroke="#2a2826" stroke-width="2"/>')
    # cráteres en el borde
    for k in range(9):
        a = math.pi + r.uniform(0.15, 0.85) * math.pi
        z(f'<ellipse cx="{F(cx + (R - 8) * math.cos(a))}" cy="{F(cy + (R - 8) * math.sin(a))}" rx="{F(r.uniform(14, 30))}" ry="10" fill="#3a3a3a" opacity="0.5"/>')
    z(f'<path d="M{cx - R} {cy} L{cx + R} {cy}" stroke="#1a1a1a" stroke-width="6"/>')
    z.guardar()
    return _a(n)


def cohete_s4b(n="cohete_s4b"):
    """Tercera etapa del Saturno V (S-IVB): cilindro blanco con banda negra y tobera, en vertical (punta arriba)."""
    w, h = 340, 960
    z = Lz(n, w, h, **SOL)
    bl = mat("#c8ccd2", "#ffffff", "#6a7078")
    z(f'<path d="M70 120 L270 120 L270 800 L70 800 Z" fill="{z.lin((70, 0), (270, 0), [(0, bl["l"]), (0.5, bl["b"]), (1, bl["s"])])}"/>',
      f'<path d="M110 40 L230 40 L270 120 L70 120 Z" fill="{z.lin((70, 0), (270, 0), [(0, "#e8eaee"), (1, "#7a8088")])}"/>',
      f'<rect x="70" y="600" width="200" height="90" fill="{z.lin((70, 0), (270, 0), [(0, "#3a3a40"), (0.5, "#1a1a1e"), (1, "#050506")])}"/>',
      f'<rect x="70" y="260" width="200" height="22" fill="#2a2a30"/>')
    for x in (100, 140, 200, 240):
        z(f'<rect x="{x}" y="610" width="14" height="70" fill="#ffffff" opacity="0.15"/>')
    z(f'<path d="M120 800 L220 800 L260 930 L80 930 Z" fill="{z.lin((80, 0), (260, 0), [(0, "#3a3a40"), (0.5, "#9a9aa4"), (1, "#18181c")])}"/>',
      f'<path d="M90 130 L90 790" stroke="#ffffff" stroke-width="10" opacity="0.6"/>')
    z.guardar()
    return _a(n)


# =========================================================================== 02 · el hipo
OSB = _pj(nombre="osb", peinado="corto", pelo="#6a4424", top=mat("#3a5a7a", "#6a8aac", "#1a2a3c"), prenda="camisa",
          pant=mat("#4a5a6e", "#6e8096", "#263040"), calzado="zapato", bota=mat("#4a2e1a"), edad=29, piel=dict(b="#e6b593", s="#b47c5a", l="#f6d0b0"),
          casco=dict(b="#6a5a44", l="#9a8668", s="#3a2e20"))
OSB_V = _pj(nombre="osbv", peinado="calvo", pelo="#d8d4cc", top=mat("#3a5a7a", "#6a8aac", "#1a2a3c"), prenda="camisa",
            pant=mat("#4a5a6e"), calzado="zapato", bota=mat("#4a2e1a"), edad=82, piel=dict(b="#e6b593", s="#b47c5a", l="#f6d0b0"))
HIP = _pj(nombre="hip", fem=True, peinado="melena", pelo="#3a2414", top=mat("#2a9a7e", "#5ac8aa", "#14503f"), prenda="camiseta", edad=26, piel=PIEL2)


def cerdo(n="cerdo"):
    """Cerdo de granja de perfil, rosado, con volumen, orejas caídas y rabo rizado; mira a la derecha."""
    w, h = 820, 560
    z = Lz(n, w, h, **SOL)
    sombra_suelo(z, 400, 520, 300, 28)
    p = mat("#e8a49a", "#ffd0c8", "#a8645a")
    for x in (220, 300, 520, 600):
        z(f'<path d="M{x - 26} 380 L{x + 26} 380 L{x + 22} 505 L{x - 22} 505 Z" fill="{z.lin((x - 26, 0), (x + 26, 0), [(0, p["l"]), (1, p["s"])])}"/>',
          f'<rect x="{x - 24}" y="492" width="48" height="20" rx="6" fill="#4a2a22"/>')
    z(f'<ellipse cx="400" cy="300" rx="300" ry="170" fill="{z.rad((320, 220), 360, [(0, p["l"]), (0.6, p["b"]), (1, p["s"])])}"/>')
    # cabeza y hocico
    z(f'<ellipse cx="660" cy="270" rx="120" ry="110" fill="{z.rad((630, 230), 140, [(0, p["l"]), (1, p["b"])])}"/>',
      f'<ellipse cx="770" cy="300" rx="44" ry="56" fill="{z.lin((730, 0), (814, 0), [(0, p["b"]), (1, p["s"])])}"/>',
      f'<ellipse cx="780" cy="284" rx="7" ry="11" fill="#6a2a22"/><ellipse cx="782" cy="318" rx="7" ry="11" fill="#6a2a22"/>',
      f'<circle cx="690" cy="235" r="11" fill="#1a1010"/><circle cx="694" cy="231" r="4" fill="#ffffff"/>',
      f'<path d="M600 170 L650 100 L690 180 Z" fill="{p["s"]}"/><path d="M612 172 L650 118 L676 178 Z" fill="#f0b4aa"/>',
      f'<path d="M700 360 Q730 378 760 360" stroke="#8a4a40" stroke-width="5" fill="none"/>')
    z(f'<path d="M104 260 C60 230 80 190 110 210 C130 225 100 250 80 240" stroke="{p["s"]}" stroke-width="10" fill="none"/>',
      f'<path d="M200 170 C320 140 480 140 600 180" stroke="#ffffff" stroke-width="14" opacity="0.35" fill="none"/>')
    z.guardar()
    return _a(n)


def bascula(n="bascula"):
    """Báscula de granja antigua: plataforma de madera, columna de hierro y esfera con aguja."""
    w, h = 560, 760
    z = Lz(n, w, h, **SOL)
    sombra_suelo(z, 280, 730, 260, 26)
    mad = mat("#8a5a34", "#c8925a", "#4a2a14")
    z(f'<path d="M30 640 L530 640 L500 720 L60 720 Z" fill="{z.lin((0, 640), (0, 720), [(0, mad["l"]), (1, mad["s"])])}"/>')
    for k in range(5):
        z(f'<path d="M{60 + k * 100} 646 L{60 + k * 100} 716" stroke="#3a2010" stroke-width="3" opacity="0.5"/>')
    hi = mat("#3a3e44", "#7a828c", "#14161a")
    z(f'<rect x="250" y="250" width="60" height="400" fill="{z.lin((250, 0), (310, 0), [(0, hi["l"]), (1, hi["s"])])}"/>',
      f'<circle cx="280" cy="190" r="150" fill="{z.lin((130, 0), (430, 0), [(0, hi["l"]), (1, hi["s"])])}"/>',
      f'<circle cx="280" cy="190" r="125" fill="{z.rad((250, 160), 140, [(0, "#fffbf0"), (1, "#d8ccb0")])}"/>')
    for k in range(12):
        a = -math.pi * 0.85 + k / 11 * math.pi * 0.7 * 2.43
        z(f'<path d="M{F(280 + 105 * math.cos(a))} {F(190 + 105 * math.sin(a))} L{F(280 + 120 * math.cos(a))} {F(190 + 120 * math.sin(a))}" stroke="#2a2a2a" stroke-width="5"/>')
    z(f'<path d="M280 190 L370 110" stroke="#c0392b" stroke-width="9" stroke-linecap="round"/><circle cx="280" cy="190" r="14" fill="#2a2a2a"/>',
      f'<path d="M180 90 A130 130 0 0 1 300 62" stroke="#ffffff" stroke-width="10" opacity="0.5" fill="none"/>')
    z.guardar()
    return _a(n)


def torso(n, contraido):
    """Corte del pecho: pulmones y diafragma. `contraido`: el diafragma baja y se aplana de golpe (el hipo)."""
    w, h = 760, 980
    z = Lz(n, w, h, **SALA)
    piel = PIEL2
    # silueta (hombros a cintura)
    d = "M120 120 C200 60 560 60 640 120 L700 300 C710 520 680 760 620 960 L140 960 C80 760 50 520 60 300 Z"
    z(f'<path d="{d}" fill="{z.lin((60, 0), (700, 0), [(0, piel["l"]), (0.5, piel["b"]), (1, piel["s"])])}" opacity="0.55"/>',
      f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.5"/>')
    # costillas
    for k in range(6):
        y = 280 + k * 70
        z(f'<path d="M110 {y + 30} Q240 {y - 20} 380 {y + 10} Q520 {y - 20} 650 {y + 30}" stroke="#f6ecd8" stroke-width="12" fill="none" opacity="0.55"/>')
    # tráquea
    z(f'<rect x="355" y="40" width="50" height="260" rx="20" fill="{z.lin((355, 0), (405, 0), [(0, "#e8a0a0"), (1, "#a85a5a")])}"/>')
    for k in range(7):
        z(f'<path d="M357 {70 + k * 30} L403 {70 + k * 30}" stroke="#f8d0d0" stroke-width="6"/>')
    yd = 690 if contraido else 600       # cima del diafragma
    # pulmones
    exp = 30 if contraido else 0
    pl = mat("#e07a8a", "#ffb0bc", "#8a3a4a")
    for lado in (-1, 1):
        x0 = 380 + lado * 30
        x1 = 380 + lado * (250 + exp)
        dl = (f"M{x0} 260 C{x0 + lado * 60} 200 {x1 - lado * 40} 220 {x1} {350 - exp} C{x1 + lado * 20} 500 {x1} {yd - 20} "
              f"{x1 - lado * 60} {yd + (40 if contraido else 60)} C{x0 + lado * 100} {yd} {x0 + lado * 30} {yd - 30} {x0} {yd - 60} Z")
        z(f'<path d="{dl}" fill="{z.rad((x1 - lado * 80, 380), 320, [(0, pl["l"]), (0.6, pl["b"]), (1, pl["s"])])}"/>')
    # diafragma (cúpula)
    curva = 70 if contraido else 170
    z(f'<path d="M110 {yd + 110} Q380 {yd + 110 - curva * 2} 650 {yd + 110} L650 {yd + 150} Q380 {yd + 150 - curva * 2} 110 {yd + 150} Z" '
      f'fill="{z.lin((0, yd - 100), (0, yd + 150), [(0, "#ff6a5a"), (1, "#a8281e")])}"/>')
    z.guardar()
    return _a(n)


def glotis(n, cerrada):
    """Cabeza de perfil en corte con la garganta: la glotis abierta (pasa aire) o cerrada de golpe («hic»)."""
    w, h = 760, 900
    z = Lz(n, w, h, **SALA)
    piel = PIEL2
    d = ("M300 60 C470 40 610 150 610 320 C610 380 640 420 660 470 C672 500 640 510 620 512 C626 540 612 560 600 580 "
         "C590 620 560 640 520 640 L500 900 L240 900 L250 640 C160 600 120 480 130 360 C140 180 200 70 300 60 Z")
    z(f'<path d="{d}" fill="{z.lin((120, 0), (660, 0), [(0, piel["s"]), (0.6, piel["b"]), (1, piel["l"])])}"/>')
    # vía respiratoria (de la boca y la nariz a la tráquea)
    z(f'<path d="M590 470 C520 470 440 470 400 520 L390 900 L330 900 L340 520 C360 430 480 420 590 420 Z" fill="#6a1a22"/>',
      f'<path d="M585 370 C520 360 450 370 425 420" stroke="#6a1a22" stroke-width="36" fill="none" stroke-linecap="round"/>')
    # cuerdas vocales (glotis): dos pliegues
    yg = 640
    ab = 0 if cerrada else 24
    z(f'<path d="M322 {yg - 40} L{362 - ab} {yg} L322 {yg + 40} Z" fill="#ffd0c0" stroke="#ffffff" stroke-width="4"/>',
      f'<path d="M402 {yg - 40} L{362 + ab} {yg} L402 {yg + 40} Z" fill="#ffd0c0" stroke="#ffffff" stroke-width="4"/>')
    z(f'<ellipse cx="300" cy="230" rx="12" ry="12" fill="#1a1010"/>' if False else "")
    # ojo y oreja (perfil simple)
    z(f'<path d="M520 250 Q545 238 570 250 Q545 262 520 250 Z" fill="#1a1010"/>',
      f'<path d="M260 300 C230 300 220 360 250 380 C270 390 280 340 260 300 Z" fill="{piel["s"]}"/>',
      f'<path d="M300 60 C440 50 560 120 600 230 C560 160 460 100 300 110 C230 115 170 170 150 250 C160 140 220 70 300 60 Z" fill="#3a2414"/>')
    z.guardar()
    return _a(n)


def feto(n="feto"):
    """Feto de unas semanas dentro de la bolsa: círculo cálido translúcido, figura sencilla y tierna, sin detalles médicos."""
    w, h = 760, 760
    z = Lz(n, w, h, **SALA)
    z(f'<circle cx="380" cy="380" r="360" fill="{z.rad((340, 330), 380, [(0, "#ffd8c8", 0.95), (0.7, "#f4a090", 0.9), (1, "#c86a5a", 0.9)])}"/>',
      f'<circle cx="380" cy="380" r="340" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.4"/>')
    pi = mat("#f0a890", "#ffd0bc", "#c07060")
    # cuerpo enroscado
    z(f'<path d="M300 300 C230 380 250 520 360 560 C470 600 560 520 540 420 C520 340 440 330 400 380" fill="none" stroke="{pi["b"]}" stroke-width="150" stroke-linecap="round"/>',
      f'<path d="M300 300 C230 380 250 520 360 560" fill="none" stroke="{pi["l"]}" stroke-width="50" stroke-linecap="round" opacity="0.6"/>')
    # cabeza grande
    z(f'<circle cx="330" cy="250" r="130" fill="{z.rad((300, 210), 150, [(0, pi["l"]), (0.7, pi["b"]), (1, pi["s"])])}"/>',
      f'<path d="M290 260 Q310 250 330 262" stroke="#8a4a40" stroke-width="5" fill="none"/>',
      f'<path d="M380 300 Q392 310 404 300" stroke="#8a4a40" stroke-width="4" fill="none"/>')
    # manita
    z(f'<ellipse cx="420" cy="350" rx="40" ry="30" fill="{pi["l"]}"/>')
    # cordón
    z(f'<path d="M470 480 C560 470 620 560 700 520" stroke="#e8b0c0" stroke-width="22" fill="none"/>')
    z.guardar()
    return _a(n)


def renacuajo(n="renacuajo"):
    """Renacuajo con branquias externas (penachos rojos a los lados de la cabeza) y cola; mira a la derecha."""
    w, h = 800, 420
    z = Lz(n, w, h, **SOL)
    c = mat("#4a5a3a", "#8a9a6a", "#1e2614")
    z(f'<path d="M420 210 C340 150 180 160 30 200 C180 230 340 270 420 210 Z" fill="{z.lin((30, 0), (420, 0), [(0, "#8a9a6a", 0.3), (1, c["b"])])}"/>')
    z(f'<ellipse cx="560" cy="210" rx="190" ry="130" fill="{z.rad((520, 160), 220, [(0, c["l"]), (0.6, c["b"]), (1, c["s"])])}"/>')
    for k, (dx, dy) in enumerate(((0, -1), (0, 1))):
        for j in range(3):
            y0 = 210 + dy * (90 + j * 18)
            z(f'<path d="M{600 - j * 30} {F(y0)} C{620 - j * 30} {F(y0 + dy * 70)} {560 - j * 30} {F(y0 + dy * 100)} {540 - j * 30} {F(y0 + dy * 60)}" '
              f'stroke="#e85a5a" stroke-width="16" fill="none" stroke-linecap="round"/>')
    z(f'<circle cx="680" cy="170" r="22" fill="#141410"/><circle cx="686" cy="164" r="7" fill="#ffffff"/>',
      f'<path d="M720 250 Q735 262 750 250" stroke="#141410" stroke-width="5" fill="none"/>',
      f'<path d="M430 130 C520 90 640 100 700 140" stroke="#ffffff" stroke-width="10" opacity="0.3" fill="none"/>')
    z.guardar()
    return _a(n)


def biberon(n="biberon"):
    """Biberón con leche y tetina."""
    w, h = 260, 620
    z = Lz(n, w, h, **SALA)
    z(f'<rect x="40" y="170" width="180" height="420" rx="40" fill="{z.lin((40, 0), (220, 0), [(0, "#e8f0f6", 0.9), (0.5, "#ffffff", 0.7), (1, "#b8c8d6", 0.9)])}"/>',
      f'<rect x="50" y="300" width="160" height="280" rx="34" fill="{z.lin((50, 0), (210, 0), [(0, "#fffbf0"), (1, "#e8e0cc")])}"/>',
      f'<rect x="30" y="130" width="200" height="60" rx="12" fill="#5ab0e0"/>',
      f'<path d="M80 130 C80 60 110 20 130 20 C150 20 180 60 180 130 Z" fill="{z.lin((80, 0), (180, 0), [(0, "#f0c890"), (1, "#b88a50")])}"/>')
    for k in range(4):
        z(f'<path d="M190 {260 + k * 80} L215 {260 + k * 80}" stroke="#5ab0e0" stroke-width="5"/>')
    z.guardar()
    return _a(n)


def anillos(n="anillos"):
    """Dos alianzas de oro entrelazadas."""
    w, h = 720, 520
    z = Lz(n, w, h, **SALA)
    oro = mat("#c8962a", "#ffe08a", "#6a4a0a")
    for cx in (270, 450):
        z(f'<ellipse cx="{cx}" cy="260" rx="150" ry="150" fill="none" stroke="{z.lin((cx - 150, 0), (cx + 150, 0), [(0, oro["l"]), (0.5, oro["b"]), (1, oro["s"])])}" stroke-width="40"/>',
          f'<path d="M{cx - 110} 160 A150 150 0 0 1 {cx + 40} 114" stroke="#ffffff" stroke-width="10" opacity="0.6" fill="none"/>')
    z.guardar(textura=False)
    return _a(n)


def bg_granja(L, sem=1201):
    """Granja de Nebraska hacia 1920: cielo de tarde, campos, granero rojo, valla de madera y suelo de tierra."""
    w, h = L.w, L.h
    yh = 1180
    L.add(L.rect(L.lg((0, "#5a8ac0"), (0.55, "#a8c8e0"), (1, "#f0dcb0")), h=yh + 20))
    L.add(L.luz(820, 420, 380, 300, "#fff0c8", 0.45))
    r = random.Random(sem)
    for k in range(4):
        x, y = r.uniform(60, 1000), r.uniform(180, 520)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(110, 190):.0f}" ry="{r.uniform(26, 40):.0f}" fill="#ffffff" opacity="0.55"/>')
    # colinas y campos
    L.add(f'<path d="M-20 {yh - 120} Q300 {yh - 200} 600 {yh - 140} T{w + 20} {yh - 150} L{w + 20} {yh} L-20 {yh} Z" fill="#9aa86a" opacity="0.8"/>')
    L.add(f'<path d="M-20 {yh - 60} Q400 {yh - 110} {w + 20} {yh - 70} L{w + 20} {yh + 10} L-20 {yh + 10} Z" fill="#c8b060"/>')
    for k in range(10):
        L.add(f'<path d="M{-20 + k * 120} {yh - 50} L{-200 + k * 170} {yh + 10}" stroke="#a89040" stroke-width="5" opacity="0.6"/>')
    # granero
    gx, gy = 700, yh - 40
    L.add(f'<path d="M{gx - 220} {gy} L{gx - 220} {gy - 300} L{gx} {gy - 440} L{gx + 220} {gy - 300} L{gx + 220} {gy} Z" fill="{L.lg((0, "#c0402e"), (1, "#7a2018"), x2=1, y2=0)}"/>',
          f'<path d="M{gx - 240} {gy - 290} L{gx} {gy - 460} L{gx + 240} {gy - 290}" stroke="#ece4d4" stroke-width="22" fill="none"/>',
          f'<rect x="{gx - 80}" y="{gy - 200}" width="160" height="200" fill="#4a160e"/>',
          f'<path d="M{gx - 80} {gy - 200} L{gx + 80} {gy} M{gx + 80} {gy - 200} L{gx - 80} {gy}" stroke="#ece4d4" stroke-width="12"/>',
          f'<rect x="{gx - 40}" y="{gy - 360}" width="80" height="70" fill="#2a0e08"/>')
    for k in range(9):
        L.add(f'<path d="M{gx - 200 + k * 50} {gy - 290 + (abs(k - 4) * 0)} L{gx - 200 + k * 50} {gy - 5}" stroke="#8a2a1e" stroke-width="3" opacity="0.6"/>')
    # suelo de tierra
    L.add(f'<path d="M-20 {yh} L{w + 20} {yh} L{w + 20} {h} L-20 {h} Z" fill="{L.lg((0, "#a8804a"), (0.5, "#7a5a32"), (1, "#3a2614"))}"/>')
    L.add(L.bruma(yh, 70, "#f0dcb0", 0.5))
    # valla
    for k in range(8):
        x = 40 + k * 150
        L.add(f'<rect x="{x}" y="{yh - 150}" width="22" height="200" fill="#6a4a2a"/>')
    L.add(f'<rect x="0" y="{yh - 120}" width="{w}" height="16" fill="#8a6a40"/><rect x="0" y="{yh - 60}" width="{w}" height="16" fill="#8a6a40"/>')
    for _ in range(70):
        y = r.uniform(yh + 40, h)
        x = r.uniform(-20, w + 20)
        rr = r.uniform(4, 14) * (0.4 + (y - yh) / (h - yh))
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr * 1.6:.0f}" ry="{rr * 0.6:.0f}" fill="#3a2410" opacity="0.4"/>')
    L.add(L.oscuridad(w / 2, yh - 200, w, h, color="#1a0e04", op=0.5, medio=0.1))
    return {}


# =========================================================================== 03 · Iguazú
def _salto(L, x, ytop, ybot, ancho, r, caudal="normal", op=1.0):
    """Una cortina de agua: cuerpo blanco azulado, estrías verticales y nube de espuma abajo."""
    if caudal == "sequia":
        ancho = max(6, ancho * 0.12)
    elif caudal == "crecida":
        ancho = ancho * 1.7
    x0, x1 = x - ancho / 2, x + ancho / 2
    sal = ancho * 0.06 + 6
    col = ("#f4f8fa", "#c8dce6", "#e8eef0") if caudal != "crecida" else ("#f0e0c4", "#c8a87a", "#e8d4b0")
    s = [f'<path d="M{x0:.0f} {ytop:.0f} Q{x0 - sal:.0f} {ytop + 30:.0f} {x0 - sal * 0.6:.0f} {ybot:.0f} L{x1 + sal * 0.6:.0f} {ybot:.0f} Q{x1 + sal:.0f} {ytop + 30:.0f} {x1:.0f} {ytop:.0f} Z" '
         f'fill="{L.lg((0, col[0]), (0.5, col[1]), (1, col[2]))}" opacity="{op}"/>']
    for _ in range(int(max(2, ancho / 7))):
        xx = r.uniform(x0, x1)
        s.append(f'<path d="M{xx:.0f} {ytop + r.uniform(0, 20):.0f} L{xx + r.uniform(-6, 6):.0f} {ybot - r.uniform(0, 30):.0f}" stroke="{"#ffffff" if r.random() < 0.6 else "#9ab8c8"}" '
                 f'stroke-width="{r.uniform(1.5, 4):.1f}" opacity="{r.uniform(0.3, 0.8):.2f}"/>')
    if caudal != "sequia":
        s.append(L.brillo(x, ybot, ancho * 0.9 + 40, 50 + ancho * 0.12, "#ffffff", 0.85))
    return "".join(s)


def _selva(L, y, x0, x1, r, alto=70, oscuro="#1e3a1a", claro="#4a7a2a"):
    s = [f'<path d="M{x0} {y + 30} L{x0} {y} ' + " ".join(f"Q{xx + 30:.0f} {y - r.uniform(alto * 0.5, alto):.0f} {xx + 60:.0f} {y - r.uniform(0, alto * 0.3):.0f}" for xx in range(int(x0), int(x1), 60)) +
         f' L{x1} {y + 30} Z" fill="{L.lg((0, claro), (1, oscuro))}"/>']
    for _ in range(int((x1 - x0) / 30)):
        xx = r.uniform(x0, x1)
        s.append(f'<circle cx="{xx:.0f}" cy="{y - r.uniform(10, alto * 0.7):.0f}" r="{r.uniform(12, 30):.0f}" fill="{mix(oscuro, claro, r.uniform(0.3, 1))}" opacity="0.85"/>')
    return "".join(s)


def bg_iguazu(L, sem=1301, caudal="normal"):
    """Panorámica de las cataratas: dos escalones de roca con decenas de saltos, selva encima, bruma, arcoíris y el río abajo.
    `caudal`: normal | crecida (2014: agua marrón que lo cubre todo) | sequia (2020: hilos de agua y roca a la vista)."""
    w, h = L.w, L.h
    r = random.Random(sem)
    cielo = (("#4a8ac8", "#a8d0ec", "#e8f2f8") if caudal != "crecida" else ("#6a7a8a", "#a8b4c0", "#d8dcdc"))
    L.add(L.rect(L.lg((0, cielo[0]), (0.6, cielo[1]), (1, cielo[2])), h=700))
    for k in range(5):
        x, y = r.uniform(0, w), r.uniform(90, 330)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(120, 220):.0f}" ry="{r.uniform(24, 44):.0f}" fill="#ffffff" opacity="0.6"/>')
    # selva lejana
    L.add(_selva(L, 470, -20, w + 20, r, 60, "#3a6a4a", "#7aa880"))
    L.add(L.bruma(470, 90, "#e0eef0", 0.6))
    # escalón superior: roca + saltos
    y1, y1b = 560, 900
    L.add(f'<path d="M-20 {y1 - 20} L{w + 20} {y1 - 30} L{w + 20} {y1b + 40} L-20 {y1b + 40} Z" fill="{L.lg((0, "#5a4a36"), (1, "#1e1810"))}"/>')
    L.add(L.textura([f"M-20 {y1 - 20} L{w + 20} {y1 - 30} L{w + 20} {y1b + 40} L-20 {y1b + 40} Z"], sem, "#05040a", freq=0.03, fuerza=0.8))
    L.add(_selva(L, y1 - 20, -20, w + 20, r, 80))
    x = 10
    while x < w:
        an = r.choice((18, 26, 40, 60, 90, 130))
        L.add(_salto(L, x + an / 2, y1 + r.uniform(-8, 8), y1b + r.uniform(-40, 10), an, r, caudal))
        x += an + r.uniform(10, 50)
    L.add(L.bruma(y1b + 10, 120, "#ffffff", 0.75 if caudal != "sequia" else 0.3))
    # isletas con selva entre escalones
    for k in range(4):
        xx = 80 + k * 300 + r.uniform(-40, 40)
        L.add(_selva(L, y1b + 50, xx - 110, xx + 110, r, 60, "#1a3216", "#3e6a24"))
    # escalón inferior (más cerca): saltos más anchos
    y2, y2b = 990, 1400
    L.add(f'<path d="M-20 {y2 - 10} L{w + 20} {y2 - 20} L{w + 20} {y2b + 40} L-20 {y2b + 40} Z" fill="{L.lg((0, "#4a3c2a"), (1, "#16120c"))}"/>')
    L.add(L.textura([f"M-20 {y2 - 10} L{w + 20} {y2 - 20} L{w + 20} {y2b + 40} L-20 {y2b + 40} Z"], sem + 3, "#05040a", freq=0.025, fuerza=0.9))
    L.add(_selva(L, y2 - 10, -20, w + 20, r, 90, "#16300f", "#3a6a20"))
    x = 0
    while x < w:
        an = r.choice((40, 70, 110, 170, 240))
        L.add(_salto(L, x + an / 2, y2 + r.uniform(-6, 6), y2b + r.uniform(-30, 10), an, r, caudal))
        x += an + r.uniform(20, 70)
    if caudal == "crecida":   # el agua lo cubre casi todo
        for yy, yb in ((y1, y1b), (y2, y2b)):
            L.add(f'<rect x="-20" y="{yy}" width="{w + 40}" height="{yb - yy}" fill="{L.lg((0, "#e8d0a8"), (0.5, "#b08a5a"), (1, "#d8c098"))}" opacity="0.75"/>')
            for _ in range(80):
                xx = r.uniform(0, w)
                L.add(f'<path d="M{xx:.0f} {yy + r.uniform(0, 30):.0f} L{xx + r.uniform(-8, 8):.0f} {yb - r.uniform(0, 40):.0f}" stroke="#fff4e0" stroke-width="{r.uniform(2, 5):.1f}" opacity="{r.uniform(0.3, 0.7):.2f}"/>')
    # río
    rio = {"normal": ("#5a7a6a", "#2a4034"), "crecida": ("#a8804a", "#5a3a1a"), "sequia": ("#3a4a3a", "#141c14")}[caudal]
    L.add(f'<path d="M-20 {y2b} L{w + 20} {y2b} L{w + 20} {h} L-20 {h} Z" fill="{L.lg((0, rio[0]), (1, rio[1]))}"/>')
    if caudal == "sequia":
        for _ in range(26):
            x, y = r.uniform(-20, w + 20), r.uniform(y2b + 20, h - 200)
            rr = r.uniform(20, 70)
            L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr * 1.5:.0f}" ry="{rr * 0.6:.0f}" fill="#2a241c"/>'
                  f'<ellipse cx="{x - rr * 0.3:.0f}" cy="{y - rr * 0.2:.0f}" rx="{rr * 0.9:.0f}" ry="{rr * 0.3:.0f}" fill="#5a5040" opacity="0.7"/>')
    else:
        for _ in range(40):
            x, y = r.uniform(-20, w + 20), r.uniform(y2b + 10, h)
            L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(30, 120):.0f}" ry="{r.uniform(3, 8):.0f}" fill="#ffffff" opacity="{r.uniform(0.1, 0.35):.2f}"/>')
        L.add(L.bruma(y2b, 260, "#ffffff", 0.85 if caudal == "normal" else 0.9))
    # arcoíris en la bruma
    if caudal == "normal":
        for k, c in enumerate(("#ff4a4a", "#ffa03a", "#ffe04a", "#5ae05a", "#4aa0ff", "#8a5aff")):
            rr = 520 - k * 14
            L.add(f'<path d="M{540 - rr} 1480 A{rr} {rr * 0.75} 0 0 1 {540 + rr} 1480" stroke="{c}" stroke-width="14" fill="none" opacity="0.22"/>')
    L.add(L.oscuridad(w / 2, 1000, w, h * 0.85, color="#04080a", op=0.55, medio=0.05))
    return {}


def bg_garganta(L, sem=1311):
    """La Garganta del Diablo vista desde el borde: herradura de agua que cae a un abismo de bruma."""
    w, h = L.w, L.h
    r = random.Random(sem)
    L.add(L.rect(L.lg((0, "#7ab0d8"), (0.5, "#d0e4ee"), (1, "#ffffff"))))
    cx, cy = 540, 1020
    # borde de la herradura (agua que cae hacia el centro)
    for k in range(70):
        a = math.pi * (0.95 + k / 69 * 1.1)
        rx, ry = 560, 330
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a) - 120
        xb, yb = cx + (rx * 0.55) * math.cos(a), cy + (ry * 0.4) * math.sin(a) + 260
        L.add(f'<path d="M{x:.0f} {y:.0f} L{xb:.0f} {yb:.0f}" stroke="{"#ffffff" if r.random() < 0.5 else "#d8e8f0"}" stroke-width="{r.uniform(18, 34):.0f}" opacity="0.9" stroke-linecap="round"/>')
    L.add(f'<path d="M-20 {cy - 470} Q{cx} {cy - 520} {w + 20} {cy - 470} L{w + 20} {cy - 380} Q{cx} {cy - 440} -20 {cy - 380} Z" fill="#6a8a9a" opacity="0.8"/>')
    L.add(_selva(L, cy - 460, -20, w + 20, r, 90, "#1e3a1a", "#4a7a2a"))
    L.add(L.brillo(cx, cy + 260, 520, 360, "#ffffff", 1.0))
    L.add(L.brillo(cx, cy + 520, 700, 300, "#ffffff", 0.9))
    for k, c in enumerate(("#ff4a4a", "#ffa03a", "#ffe04a", "#5ae05a", "#4aa0ff", "#8a5aff")):
        rr = 380 - k * 12
        L.add(f'<path d="M{cx - rr} {cy + 420} A{rr} {rr * 0.8} 0 0 1 {cx + rr} {cy + 420}" stroke="{c}" stroke-width="12" fill="none" opacity="0.28"/>')
    # primer plano: barandilla de la pasarela
    L.add(f'<rect x="-20" y="1560" width="{w + 40}" height="24" fill="#3a3e44"/><rect x="-20" y="1700" width="{w + 40}" height="20" fill="#3a3e44"/>')
    for k in range(9):
        L.add(f'<rect x="{k * 135}" y="1560" width="16" height="400" fill="#2a2e34"/>')
    L.add(f'<rect x="-20" y="1760" width="{w + 40}" height="200" fill="{L.lg((0, "#4a4e54"), (1, "#14161a"))}"/>')
    return {}


def salto(n, alto, ancho=380, fr=0, caudal="normal"):
    """Una catarata suelta con su acantilado, para comparar alturas y contar (fotogramas `fr` para que el agua se mueva)."""
    w, h = int(ancho + 160), int(alto + 160)
    z = Lz(n, w, h, **SOL)
    r = random.Random(77 + fr)
    roca = mat("#3a3226", "#6a5a44", "#14100c")
    z(f'<path d="M0 60 L{w} 60 L{w} {h - 60} L0 {h - 60} Z" fill="{z.lin((0, 0), (w, 0), [(0, roca["l"]), (0.5, roca["b"]), (1, roca["s"])])}"/>')
    for k in range(int(w / 40)):
        z(f'<circle cx="{F(r.uniform(0, w))}" cy="{F(r.uniform(30, 70))}" r="{F(r.uniform(16, 34))}" fill="{mix("#1e3a1a", "#4a7a2a", r.uniform(0, 1))}"/>')
    x0, x1 = 80, 80 + ancho
    z(f'<path d="M{x0} 70 L{x1} 70 L{x1 + 10} {h - 70} L{x0 - 10} {h - 70} Z" fill="{z.lin((0, 70), (0, h - 70), [(0, "#f4f8fa"), (0.5, "#c8dce6"), (1, "#f0f4f6")])}"/>')
    for k in range(int(ancho / 8)):
        xx = r.uniform(x0, x1)
        y0 = r.uniform(70, h * 0.5)
        z(f'<path d="M{F(xx)} {F(y0)} L{F(xx + r.uniform(-4, 4))} {F(y0 + r.uniform(60, h * 0.5))}" stroke="{"#ffffff" if r.random() < 0.6 else "#8aaabc"}" stroke-width="{F(r.uniform(2, 5))}" opacity="{r.uniform(0.4, 0.9):.2f}"/>')
    z(f'<ellipse cx="{F((x0 + x1) / 2)}" cy="{h - 60}" rx="{F(ancho * 0.75)}" ry="60" fill="{z.rad(((x0 + x1) / 2, h - 60), ancho * 0.75, [(0, "#ffffff", 0.95), (1, "#ffffff", 0)])}"/>')
    z.guardar()
    return _a(n)


def mapa_iguazu(n="mapa_iguazu"):
    """Mapa sencillo sin banderas: el río Iguazú hace de frontera entre dos tierras (Argentina abajo, Brasil arriba)."""
    w, h = 1000, 1000
    z = Lz(n, w, h, **SALA)
    z(f'<rect x="0" y="0" width="{w}" height="{h}" rx="40" fill="#d8c8a0"/>')
    z(f'<path d="M0 0 L{w} 0 L{w} 430 C760 470 560 380 400 470 C260 550 120 470 0 520 Z" fill="{z.lin((0, 0), (0, 500), [(0, "#6aa860"), (1, "#4a8a44")])}"/>',
      f'<path d="M0 560 C120 510 260 590 400 510 C560 420 760 510 {w} 470 L{w} {h} L0 {h} Z" fill="{z.lin((0, 500), (0, h), [(0, "#9ac070"), (1, "#7aa050")])}"/>')
    z(f'<path d="M0 540 C120 490 260 570 400 490 C560 400 760 490 {w} 450" stroke="#3a8ac8" stroke-width="40" fill="none"/>',
      f'<path d="M640 0 C620 200 680 320 660 460" stroke="#3a8ac8" stroke-width="30" fill="none"/>')
    z(f'<circle cx="560" cy="470" r="34" fill="#ffffff"/><circle cx="560" cy="470" r="20" fill="#2ff3ff"/>')
    r = random.Random(5)
    for _ in range(60):
        x, y = r.uniform(20, 980), r.uniform(20, 980)
        z(f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r.uniform(6, 16))}" fill="#2e6a2a" opacity="0.4"/>')
    z.guardar(textura=False)
    return _a(n)


def vencejo(n, fr):
    """Vencejo de cascada (pardo oscuro, alas largas en hoz); dos fotogramas de aleteo."""
    w, h = 520, 300
    z = Lz(n, w, h, **SOL)
    c = mat("#3a3026", "#6a5a48", "#14100c")
    ala = -60 if fr == 0 else 40
    for lado in (-1, 1):
        z(f'<path d="M260 150 C{260 + lado * 80} {150 + ala * 0.6} {260 + lado * 180} {150 + ala} {260 + lado * 250} {150 + ala * 1.2} '
          f'C{260 + lado * 170} {170 + ala * 0.6} {260 + lado * 80} 175 260 165 Z" fill="{z.lin((260, 0), (260 + lado * 250, 0), [(0, c["b"]), (1, c["s"])])}"/>')
    z(f'<ellipse cx="260" cy="160" rx="34" ry="66" fill="{z.rad((250, 140), 70, [(0, c["l"]), (1, c["s"])])}"/>',
      f'<circle cx="260" cy="104" r="26" fill="{c["b"]}"/><circle cx="252" cy="98" r="5" fill="#000000"/>',
      f'<path d="M244 222 L260 250 L276 222 Z" fill="{c["s"]}"/>')
    z.guardar()
    return _a(n)


def roca_nido(n="roca_nido"):
    """Pared de roca mojada detrás de la cortina, con musgo, gotas y un nido de barro con dos pichones."""
    w, h = 900, 900
    z = Lz(n, w, h, **SOL)
    z(f'<rect x="0" y="0" width="{w}" height="{h}" fill="{z.lin((0, 0), (w, h), [(0, "#4a443a"), (0.6, "#2a2620"), (1, "#121010")])}"/>')
    r = random.Random(33)
    for _ in range(40):
        x, y = r.uniform(0, w), r.uniform(0, h)
        z(f'<ellipse cx="{F(x)}" cy="{F(y)}" rx="{F(r.uniform(20, 70))}" ry="{F(r.uniform(10, 30))}" fill="{mix("#2a4a1e", "#6a9a3a", r.uniform(0, 1))}" opacity="0.6"/>')
    for _ in range(50):
        x, y = r.uniform(0, w), r.uniform(0, h)
        z(f'<path d="M{F(x)} {F(y)} L{F(x)} {F(y + r.uniform(20, 70))}" stroke="#ffffff" stroke-width="3" opacity="{r.uniform(0.2, 0.6):.2f}"/>')
    z(f'<path d="M300 520 Q450 640 600 520 L590 480 L310 480 Z" fill="{z.lin((0, 480), (0, 600), [(0, "#7a5a3a"), (1, "#3a2414")])}"/>')
    for x in (400, 500):
        z(f'<circle cx="{x}" cy="470" r="42" fill="#5a4a3a"/><circle cx="{x + 12}" cy="458" r="7" fill="#000"/>',
          f'<path d="M{x + 34} 470 L{x + 60} 462 L{x + 34} 480 Z" fill="#2a2018"/>')
    z.guardar()
    return _a(n)


def generar(dirsvg):
    T29.generar(dirsvg)
    ilus.OUT = dirsvg
    modulo_ascenso(); sismometro(); sismograma(); sismograma("sismograma_corto", corto=True); campana(); luna_corte(); cohete_s4b()
    cerdo(); bascula(); torso("torso_a", False); torso("torso_b", True); glotis("glotis_a", False); glotis("glotis_b", True)
    feto(); renacuajo(); biberon(); anillos()
    _a(busto("osb_cara", OSB, "neutra", luz=SOL)); _a(busto("osb_hic", OSB, "sorpresa", ang=-6, luz=SOL))
    _a(busto("osb_viejo", OSB_V, "cansado", luz=SALA))
    T25.p_de_pie("osb_pie", OSB, 0, "neutra", 0, luz=SOL)
    _a(busto("hip_cara", HIP, "neutra", luz=SALA)); _a(busto("hip_hic", HIP, "sorpresa", ang=-6, luz=SALA))
    _a(busto("hip_bebe", HIP, "beber", ang=4, luz=SALA))
    for fr in (0, 1):
        salto(f"salto_{'ab'[fr]}", 520, 380, fr)
        vencejo(f"vencejo_{'ab'[fr]}", fr)
    salto("salto_alto", 820, 300, 0); salto("salto_bajo", 570, 300, 1)
    mapa_iguazu(); roca_nido()
    fondos = ((bg_granja, {}, "bg_granja"), (bg_iguazu, {}, "bg_iguazu"), (bg_iguazu, {"caudal": "crecida"}, "bg_iguazu_crecida"),
              (bg_iguazu, {"caudal": "sequia"}, "bg_iguazu_sequia"), (bg_garganta, {}, "bg_garganta"))
    for i, (f, k, nombre) in enumerate(fondos):
        L = IE.Lienzo(nombre, 1080, 1920, 8100 + i * 13)
        f(L, **k)
        L.guardar(dirsvg, nombre)
        NOMBRES.append(nombre)
    return dirsvg


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
