"""Vídeo 03 del lote 2026-11-20-manana («El primer coche en pasar de 100 km/h era eléctrico») redibujado con el ESTILO DEL VÍDEO LARGO.
Mismos nombres, mismos lienzos y la misma composición que las piezas de `ilus_1120m.py` (para que `gen_03.py` siga encajando),
pero con luz principal, volumen, luz de borde, sombra de contacto, grano, fondos por capas y conductores de verdad
(personajes del vídeo largo: `figura` / `cabeza` de `ilus_personajes`). Sin marcas, logotipos ni letras.
Uso: python3 ilus_1120m_v03.py DIR_SVG"""
import math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
LARGO = os.path.join(RAIZ, "lotes", "largo-cueva-500-dias", "generadores")
sys.path.insert(0, RAIZ)
sys.path.insert(0, LARGO)
from motor.biblioteca import ilus  # noqa: E402
import ilus_escenarios as IE  # noqa: E402
from ilus_personajes import (Lz, _pj, mat, F, P, D, ad, mix, oscuro, sombra_suelo, figura, dib_brazo, ik, forma, tubo, pliegue,  # noqa: E402
                             HOMBRO, L_BRAZO, L_ANTEB, suave)

SOL = dict(luz=(-0.6, -0.8), rim="#fff1d8")
NOMBRES = []


def _a(n):
    NOMBRES.append(n)
    return n


def _lz(n, w, h, luz=SOL):
    return Lz(n, w, h, luz=luz["luz"], rim=luz["rim"])


# =========================================================================== personas de época (1899–1912)
PILOTO = _pj(nombre="pil", pelo="#6e3418", barba="#8a3f1f", peinado="corto", iris="#4a5a6a", edad=32,
             top=mat("#4a3122", "#7c5a40", "#221510"), prenda="chaqueta", piel=dict(b="#e6b28e", s="#b27a58", l="#f6d0b0"))
COCHERO = _pj(nombre="coch", pelo="#2a1d14", peinado="corto", iris="#3e2c1e", edad=44,
              top=mat("#2c2e36", "#4f5260", "#14151a"), prenda="abrigo", piel=dict(b="#dcaa86", s="#a8724f", l="#f0c9a6"))
CONDUCTOR = _pj(nombre="cond", pelo="#4a3020", peinado="corto", iris="#4b3221", edad=38,
                top=mat("#b49a72", "#dcc59c", "#6e5a3c"), prenda="abrigo", piel=dict(b="#e3b08c", s="#b07656", l="#f4cfae"))


def _gorra(z, tela=("#5a4a3c", "#8a7660", "#2e241c"), gafas=True):
    """Gorra de conductor con visera (coordenadas locales de la cabeza: 100 de alto, centro 0,0, mira a la derecha en 3/4)."""
    c = dict(b=tela[0], l=tela[1], s=tela[2])
    corona = "M-45 -16 C-50 -40 -38 -63 -8 -67 C22 -69 41 -56 41 -36 L41 -23 C18 -27 -18 -25 -45 -16 Z"
    g = z.lin((-30, -70), (30, -14), [(0, c["l"]), (0.45, c["b"]), (0.85, c["s"]), (1, mix(c["s"], "#ffe0b0", 0.25))])
    out = [f'<path d="{corona}" fill="{g}" stroke="{mix(c["s"], "#000", 0.4)}" stroke-width="0.8"/>',
           f'<path d="M-36 -48 C-20 -60 6 -62 24 -56" fill="none" stroke="{c["s"]}" stroke-width="1.4" opacity="0.6"/>',
           f'<path d="M-30 -36 C-12 -44 14 -46 34 -40" fill="none" stroke="{c["l"]}" stroke-width="1.2" opacity="0.4"/>',
           f'<path d="M-45 -16 C-18 -25 18 -27 41 -23 L41 -29 C18 -33 -18 -31 -46 -22 Z" fill="{mix(c["s"], "#000", 0.25)}"/>',
           f'<ellipse cx="-4" cy="-66" rx="5" ry="2.4" fill="{c["l"]}"/>']
    gv = z.lin((30, -30), (62, -16), [(0, "#3a2a20"), (0.5, "#1a120c"), (1, "#4a3a30")])
    out.append(f'<path d="M30 -27 C44 -29 57 -25 62 -18 C52 -15 40 -16 28 -20 Z" fill="{gv}"/>'
               f'<path d="M34 -26 C46 -27 54 -24 58 -20" fill="none" stroke="#fff3dc" stroke-width="1.3" opacity="0.55"/>')
    if gafas:   # gafas de conducir subidas sobre la gorra
        out.append('<path d="M-46 -30 C-24 -40 14 -43 41 -37" fill="none" stroke="#3a2416" stroke-width="6"/>'
                   '<path d="M-46 -31 C-24 -41 14 -44 41 -38" fill="none" stroke="#7a5236" stroke-width="1.5" opacity="0.7"/>')
        for cx, rx in ((9, 11.5), (31, 8.5)):
            gg = z.rad((cx - 3, -46), 13, [(0, "#d8eef8"), (0.45, "#6f97ad"), (1, "#1c2a36")])
            out.append(f'<ellipse cx="{cx}" cy="-41" rx="{rx + 3}" ry="13.5" fill="#3a2416"/>'
                       f'<ellipse cx="{cx}" cy="-41" rx="{rx + 1.2}" ry="11.6" fill="none" stroke="#d6b05a" stroke-width="2.6"/>'
                       f'<ellipse cx="{cx}" cy="-41" rx="{rx}" ry="10.4" fill="{gg}"/>'
                       f'<path d="M{cx - rx * 0.6:.1f} -45 Q{cx - rx * 0.2:.1f} -49 {cx + rx * 0.3:.1f} -48" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.85" stroke-linecap="round"/>')
        out.append('<path d="M20.5 -42 L22.5 -42" stroke="#3a2416" stroke-width="4"/>')
    return "".join(out)


def _bombin(z, color=("#22232a", "#4c4f5c", "#0c0c10")):
    """Bombín (coordenadas locales de la cabeza)."""
    c = dict(b=color[0], l=color[1], s=color[2])
    g = z.lin((-30, -84), (34, -30), [(0, c["l"]), (0.4, c["b"]), (0.9, c["s"]), (1, mix(c["s"], "#ffe0b0", 0.3))])
    out = [f'<path d="M-37 -30 C-41 -62 -24 -86 2 -86 C28 -86 41 -62 37 -30 Z" fill="{g}"/>',
           f'<path d="M-24 -66 C-16 -79 -2 -82 8 -81" fill="none" stroke="#ffffff" stroke-width="3" opacity="0.28" stroke-linecap="round"/>',
           f'<path d="M-37.5 -38 C-14 -42 14 -42 37.5 -38 L37 -30 C14 -33 -14 -33 -37 -30 Z" fill="{mix(c["s"], "#3a2a2a", 0.3)}"/>',
           f'<path d="M-37.5 -38 C-14 -42 14 -42 37.5 -38" fill="none" stroke="{c["l"]}" stroke-width="0.9" opacity="0.6"/>']
    gb = z.lin((-54, -30), (54, -22), [(0, c["l"]), (0.5, c["b"]), (1, c["s"])])
    out.append(f'<path d="M-54 -36 C-50 -26 -24 -23 0 -23 C24 -23 50 -26 55 -36 C50 -29 26 -28.5 0 -28.5 C-26 -28.5 -48 -29 -54 -36 Z" fill="{gb}"/>'
               f'<path d="M-52 -34 C-44 -27 -20 -26 0 -26" fill="none" stroke="#ffffff" stroke-width="1" opacity="0.35"/>')
    return '<g transform="translate(0 9)">' + "".join(out) + "</g>"


def _bigote(z, color):
    """Bigote poblado de época (vista 3/4 derecha, coordenadas locales)."""
    g = z.lin((0, 20), (0, 30), [(0, mix(color, "#ffe0b0", 0.25)), (1, mix(color, "#000", 0.3))])
    return (f'<path d="M0 28 C3 22 10 20.5 15.5 23.5 C20 20.5 28 21 33 25.5 C35 27 36 29.5 34 30 C31 27.5 26 26.6 21 28.2 '
            f'C18.5 28.8 16.5 28.6 15 27.6 C12 29 7 29.4 3 31 C0.5 31.5 -1.5 30 0 28 Z" fill="{g}"/>'
            f'<path d="M4 26.5 C8 24 12 23.5 15 25 M18 25 C22 23.6 27 24 31 26.5" fill="none" stroke="{mix(color, "#000", 0.45)}" stroke-width="0.7" opacity="0.7"/>')


def persona_sentada(z, C, u, pj, cabeza_extra="", brazos=(), ex="neutra", ang=0, tronco=180):
    """Torso sentado en 3/4 hacia la derecha con la cabeza centrada en C (el coche tapa las piernas). Devuelve las articulaciones."""
    Pv = (C[0] - 0.186 * u, C[1] + 3.193 * u)
    return figura(z, Pv, u, pj, "tq", tronco=tronco, cab=dict(ex=ex, ang=ang, extra_del=cabeza_extra), brazos=list(brazos))


def brazo_a(z, pj, J, u, lado, obj, flex=1, ah=None, mano=None, lejos=None):
    """Dibuja un brazo aparte (por encima de la carrocería) hacia la muñeca `obj`."""
    h0, s0 = HOMBRO["tq"][lado]
    S = J["T"](h0, s0)
    a1, a2 = ik(S, obj, L_BRAZO * u, L_ANTEB * u, flex)
    E = ad(S, D(a1), L_BRAZO * u)
    W = ad(E, D(a2), L_ANTEB * u)
    dib_brazo(z, pj, u, S, E, W, a2 if ah is None else ah, dict(lado=lado, mano=mano or dict(t="lado", c=0.75, pal=1)),
              lado == "far" if lejos is None else lejos)
    return W


# =========================================================================== ruedas
def rueda(z, cx, cy, r, radios=16, llanta=("#c8a870", "#f2dcae", "#6a5230"), cubierta="#232326", oscura=0.0, madera=False):
    """Rueda de época vista de lado: neumático con volumen, llanta, radios finos (se ve a través) y buje metálico. Siempre circular."""
    out = []
    L = dict(b=llanta[0], l=llanta[1], s=llanta[2])
    if oscura:
        L = oscuro(L, oscura)
        cubierta = mix(cubierta, "#000", oscura)
    # neumático: anillo con degradado (luz arriba-izquierda, borde de luz abajo-derecha)
    gt = z.lin((cx - r, cy - r), (cx + r, cy + r), [(0, mix(cubierta, "#ffffff", 0.32)), (0.35, cubierta), (0.85, mix(cubierta, "#000", 0.5)), (1, mix(cubierta, "#ffe0b0", 0.25))])
    out.append(f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(r * 0.915)}" fill="none" stroke="{gt}" stroke-width="{F(r * 0.17)}"/>')
    out.append(f'<path d="M{F(cx - r * 0.97 * 0.82)} {F(cy - r * 0.97 * 0.57)} A{F(r * 0.97)} {F(r * 0.97)} 0 0 1 {F(cx + r * 0.97 * 0.1)} {F(cy - r * 0.97)}" '
               f'fill="none" stroke="#ffffff" stroke-width="{F(r * 0.025)}" opacity="{0.35 * (1 - oscura):.2f}" stroke-linecap="round"/>')
    # llanta
    gl = z.lin((cx - r, cy - r), (cx + r, cy + r), [(0, L["l"]), (0.45, L["b"]), (1, L["s"])])
    out.append(f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(r * 0.8)}" fill="none" stroke="{gl}" stroke-width="{F(r * (0.07 if madera else 0.045))}"/>')
    out.append(f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(r * 0.77)}" fill="none" stroke="{L["s"]}" stroke-width="{F(r * 0.012)}" opacity="0.7"/>')
    # radios
    for k in range(radios):
        a = k * 2 * math.pi / radios + 0.1
        lum = 0.5 + 0.5 * math.cos(a - math.radians(225))   # más claros hacia arriba-izquierda
        col = mix(L["s"], L["l"], lum)
        x0, y0 = cx + r * 0.13 * math.cos(a), cy + r * 0.13 * math.sin(a)
        x1, y1 = cx + r * 0.79 * math.cos(a), cy + r * 0.79 * math.sin(a)
        wv = r * (0.05 if madera else 0.022)
        if madera:
            out.append(f'<path d="M{F(x0)} {F(y0)} L{F(x1)} {F(y1)}" stroke="{col}" stroke-width="{F(wv)}" stroke-linecap="round"/>')
        else:
            out.append(f'<path d="M{F(x0)} {F(y0)} L{F(x1)} {F(y1)}" stroke="{mix(L["s"], "#000", 0.3)}" stroke-width="{F(wv * 1.6)}" opacity="0.35"/>'
                       f'<path d="M{F(x0)} {F(y0)} L{F(x1)} {F(y1)}" stroke="{col}" stroke-width="{F(wv)}"/>')
    # buje
    gb = z.rad((cx - r * 0.05, cy - r * 0.05), r * 0.17, [(0, "#ffffff"), (0.35, mix(L["l"], "#cfd4da", 0.5)), (0.8, mix(L["s"], "#3a3a40", 0.4)), (1, "#2a2a2e")])
    out.append(f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(r * 0.16)}" fill="{gb}"/>'
               f'<circle cx="{F(cx)}" cy="{F(cy)}" r="{F(r * 0.075)}" fill="{mix(L["s"], "#1a1a1a", 0.5)}"/>'
               f'<circle cx="{F(cx - r * 0.025)}" cy="{F(cy - r * 0.025)}" r="{F(r * 0.03)}" fill="#ffffff" opacity="0.8"/>')
    for k in range(6):
        a = k * math.pi / 3
        out.append(f'<circle cx="{F(cx + r * 0.115 * math.cos(a))}" cy="{F(cy + r * 0.115 * math.sin(a))}" r="{F(r * 0.014)}" fill="#2a2a2e"/>')
    z("".join(out))


# =========================================================================== 1 · el bólido de 1899
def _plata(z, y0, y1):
    """Metal pulido que refleja el cielo arriba, una línea de horizonte y la tierra cálida abajo."""
    return z.lin((0, y0), (0, y1), [(0, "#f6f9fb"), (0.2, "#e2e9ef"), (0.42, "#a6b2bd"), (0.5, "#56606b"), (0.53, "#8f8476"),
                                    (0.72, "#6a6058"), (0.9, "#3e3934"), (1, "#a89a86")])


def bolido_1899(n="bolido_1899"):
    """Coche eléctrico de récord de 1899: carrocería de torpedo plateada y remachada, ruedas de radios finos y neumáticos,
    y el piloto (gorra con gafas subidas, barba cobriza, chaqueta de cuero) asomando de cintura para arriba. Mira a la derecha.
    Lienzo 1200×560; ruedas en (300,420) y (900,420), r=110 → apoyo en y≈530."""
    w, h = 1200, 560
    z = _lz(n, w, h)
    sombra_suelo(z, 600, 532, 540, 22, op=0.38)
    sombra_suelo(z, 300, 530, 130, 14, op=0.5)
    sombra_suelo(z, 900, 530, 130, 14, op=0.5)
    # ruedas del otro lado (más oscuras, asomando)
    rueda(z, 322, 410, 106, oscura=0.45)
    rueda(z, 922, 410, 106, oscura=0.45)
    # bastidor, ballestas y eje
    gch = z.lin((0, 368), (0, 398), [(0, "#4a4a50"), (0.5, "#1e1e22"), (1, "#0e0e10")])
    z(f'<path d="M190 372 L1010 372 L1010 396 L190 396 Z" fill="{gch}"/>')
    for x in (300, 900):
        z(f'<path d="M{x - 90} 372 Q{x} 404 {x + 90} 372" fill="none" stroke="#2a2a30" stroke-width="9"/>'
          f'<path d="M{x - 80} 376 Q{x} 400 {x + 80} 376" fill="none" stroke="#6a6a74" stroke-width="2" opacity="0.7"/>'
          f'<rect x="{x - 10}" y="384" width="20" height="40" rx="5" fill="#1a1a1e"/>')
    # piloto (detrás de la carrocería)
    C = (612, 64)
    u = 62
    gorra = _gorra(z)
    J = persona_sentada(z, C, u, PILOTO, cabeza_extra=gorra, ex="neutra", ang=-2,
                        brazos=[dict(lado="far", obj=(688, 176), flex=-1, ah=120, mano=dict(t="lado", c=0.8, pal=1))])
    # carrocería de torpedo
    cuerpo = ("M1146 300 C1100 246 980 204 820 190 C760 186 716 186 704 190 C690 200 676 206 640 207 L560 207 C530 206 516 198 504 190 "
              "C470 186 420 186 360 190 C230 200 150 246 112 296 C150 352 260 384 420 392 L800 392 C960 386 1090 350 1146 300 Z")
    z(f'<path d="{cuerpo}" fill="{_plata(z, 186, 392)}"/>')
    cid = z.clip(cuerpo)
    z(f'<g clip-path="{cid}">')
    # sombreado de los extremos (volumen de bala) y luz de borde abajo a la derecha
    z(f'<rect x="100" y="180" width="1060" height="220" fill="{z.lin((100, 0), (1160, 0), [(0, "#1a1c22", 0.55), (0.2, "#1a1c22", 0), (0.78, "#1a1c22", 0), (1, "#1a1c22", 0.6)])}"/>')
    z(f'<path d="M150 360 C300 400 900 404 1100 330" fill="none" stroke="#ffe8c4" stroke-width="7" opacity="0.45"/>')
    # juntas de paneles con remaches
    for x in (300, 420, 760, 900, 1020):
        z(f'<path d="M{x} 180 C{x + 12} 260 {x + 12} 330 {x} 400" fill="none" stroke="#3c434c" stroke-width="2.2" opacity="0.7"/>'
          f'<path d="M{x + 3} 180 C{x + 15} 260 {x + 15} 330 {x + 3} 400" fill="none" stroke="#ffffff" stroke-width="1.2" opacity="0.45"/>')
        for k in range(9):
            t = k / 8
            yy = 196 + t * 190
            xx = x + 12 * 4 * t * (1 - t) * 0.9 - 7
            z(f'<circle cx="{F(xx)}" cy="{F(yy)}" r="2.6" fill="#4a525c"/><circle cx="{F(xx - 0.8)}" cy="{F(yy - 0.8)}" r="1.1" fill="#ffffff" opacity="0.8"/>')
    z(f'<path d="M120 298 C400 312 820 312 1140 298" fill="none" stroke="#3c434c" stroke-width="2" opacity="0.6"/>')
    # brillo especular largo
    z('<path d="M190 250 C330 214 470 204 520 204 M720 202 C850 206 980 226 1080 262" fill="none" stroke="#ffffff" stroke-width="9" opacity="0.85" stroke-linecap="round"/>'
      '<path d="M220 266 C380 232 480 226 520 226" fill="none" stroke="#ffffff" stroke-width="3" opacity="0.5" stroke-linecap="round"/>')
    z("</g>")
    z(f'<path d="{cuerpo}" fill="none" stroke="#2a3038" stroke-width="1.4" opacity="0.6"/>')
    # brocal de cuero del puesto del piloto
    gcu = z.lin((0, 186), (0, 214), [(0, "#7a4a2c"), (0.5, "#4a2a18"), (1, "#24140c")])
    z(f'<path d="M498 188 C512 200 530 210 560 212 L640 212 C676 211 694 202 710 188 C700 196 680 200 640 201 L560 201 C530 200 512 196 498 188 Z" fill="{gcu}"/>'
      f'<path d="M500 190 C516 202 534 207 560 208 L640 208" fill="none" stroke="#c08a5e" stroke-width="1.6" opacity="0.7"/>')
    # columna y volante
    z('<path d="M772 198 L716 168" stroke="#1e1e22" stroke-width="9" stroke-linecap="round"/>'
      '<path d="M770 196 L716 168" stroke="#7a7a86" stroke-width="2.5" opacity="0.7"/>')
    z('<ellipse cx="712" cy="166" rx="8" ry="30" fill="none" stroke="#1a120c" stroke-width="8" transform="rotate(-25 712 166)"/>'
      '<ellipse cx="712" cy="166" rx="8" ry="30" fill="none" stroke="#8a5a34" stroke-width="2.5" opacity="0.8" transform="rotate(-25 712 166)"/>')
    # brazo cercano encima
    brazo_a(z, PILOTO, J, u, "near", (676, 150), flex=-1, ah=80, mano=dict(t="lado", c=0.8, pal=1), lejos=False)
    # ruedas cercanas
    rueda(z, 300, 420, 110)
    rueda(z, 900, 420, 110)
    z.guardar()
    return _a(n)


# =========================================================================== 2 · el taxi eléctrico de 1900
def _pintura(z, col, y0, y1, x0=None, x1=None):
    """Laca de carruaje: brillo arriba, color pleno y sombra abajo (con rebote cálido del suelo)."""
    m = mat(col)
    return z.lin((0, y0), (0, y1), [(0, mix(m["l"], "#ffffff", 0.25)), (0.12, m["l"]), (0.4, m["b"]), (0.85, m["s"]), (1, mix(m["s"], "#a07a50", 0.25))])


def taxi_1900(n="taxi_1900", col="#2a4a7a"):
    """Taxi eléctrico de 1900: carruaje sin caballos con la cabina cerrada del pasajero delante y el cochero (bombín, abrigo,
    bigote) sentado arriba detrás, con el volante. Mira a la derecha. Lienzo 1000×760; apoyo de las ruedas en y≈716."""
    w, h = 1000, 760
    z = _lz(n, w, h)
    m = mat(col)
    negro = mat("#1c1d22", "#4a4c56", "#08080a")
    oro = "#d8b060"
    sombra_suelo(z, 520, 718, 430, 20, op=0.4)
    sombra_suelo(z, 280, 716, 120, 14, op=0.5)
    sombra_suelo(z, 740, 716, 96, 12, op=0.5)
    # ruedas del otro lado
    rueda(z, 298, 590, 114, radios=14, oscura=0.45, madera=True, llanta=("#3a2418", "#6a4a32", "#1a0e08"))
    rueda(z, 756, 618, 87, radios=12, oscura=0.45, madera=True, llanta=("#3a2418", "#6a4a32", "#1a0e08"))
    # bastidor y caja de baterías
    gb = z.lin((0, 540), (0, 616), [(0, "#3a3a42"), (0.5, "#1a1a1e"), (1, "#0a0a0c")])
    z(f'<path d="M210 560 L830 560 L830 612 L210 612 Z" fill="{gb}"/>',
      f'<path d="M214 563 L826 563" stroke="#6a6a78" stroke-width="2" opacity="0.6"/>')
    for x, rr in ((280, 118), (740, 90)):
        z(f'<path d="M{x - 100} 566 Q{x} 596 {x + 100} 566" fill="none" stroke="#24242a" stroke-width="10"/>'
          f'<path d="M{x - 90} 570 Q{x} 592 {x + 90} 570" fill="none" stroke="#7a7a86" stroke-width="2" opacity="0.6"/>')
    # cuerpo trasero bajo el pescante
    trasero = "M180 520 C172 440 196 392 250 380 L420 380 L424 560 L200 560 C188 552 182 540 180 520 Z"
    forma(z, trasero, m, (180, 380), (424, 560))
    z(f'<path d="M206 520 C200 452 220 414 256 404 L400 404 L402 540 L214 540 Z" fill="none" stroke="{oro}" stroke-width="2" opacity="0.7"/>')
    # cochero sentado en el pescante
    C = (300, 168)
    u = 60
    bom = _bombin(z) + _bigote(z, "#2a1d14")
    Pv = (C[0] - 0.186 * u, C[1] + 3.193 * u)
    # asiento y respaldo
    gs = z.lin((0, 250), (0, 380), [(0, "#4a2a1e"), (1, "#1a0e0a")])
    z(f'<path d="M216 256 Q212 246 224 244 L254 244 Q264 246 262 258 L258 376 L218 376 Z" fill="{gs}"/>'
      f'<path d="M224 252 L254 252" stroke="#8a5a40" stroke-width="2" opacity="0.7"/>')
    J = figura(z, Pv, u, COCHERO, "tq", tronco=182, cab=dict(ex="neutra", ang=-2, extra_del=bom),
               brazos=[dict(lado="far", obj=(386, 296), flex=-1, ah=60, mano=dict(t="lado", c=0.8, pal=1))],
               piernas=[dict(lado="far", a1=86, a2=8, pie=dict(dir=1)), dict(lado="near", a1=92, a2=4, pie=dict(dir=1))])
    # cojín del asiento por delante de la cadera
    z(f'<path d="M210 372 Q300 360 392 372 L392 392 Q300 384 210 392 Z" fill="{z.lin((0, 360), (0, 392), [(0, "#7a4a32"), (1, "#2a160e")])}"/>')
    # cabina del pasajero
    cab = "M424 600 L416 300 Q416 262 452 256 L776 256 Q806 258 808 292 L816 470 C822 540 800 584 760 600 Z"
    forma(z, cab, m, (416, 256), (816, 600))
    cid = z.clip(cab)
    z(f'<g clip-path="{cid}">'
      f'<rect x="400" y="240" width="430" height="380" fill="{z.lin((0, 250), (0, 610), [(0, "#ffffff", 0.18), (0.3, "#ffffff", 0), (0.75, "#000000", 0), (1, "#000000", 0.35)])}"/>'
      f'<path d="M416 460 L830 460 L830 620 L416 620 Z" fill="{negro["b"]}" opacity="0.85"/>'
      f'<path d="M416 462 L830 462" stroke="{oro}" stroke-width="3"/>'
      '</g>')
    # puerta, ventanas y molduras
    z(f'<path d="M560 280 L700 280 Q712 280 712 292 L716 560 Q716 572 704 572 L566 572 Q554 572 554 560 L552 292 Q552 280 560 280 Z" fill="none" stroke="{mix(col, "#000", 0.5)}" stroke-width="3"/>'
      f'<path d="M562 284 L700 284" stroke="{mix(col, "#ffffff", 0.4)}" stroke-width="1.5" opacity="0.6"/>')
    for (x0, x1) in ((440, 540), (572, 694), (728, 790)):
        gv = z.lin((x0, 292), (x1, 420), [(0, "#e6f2f8"), (0.35, "#9ab8cc"), (0.6, "#3a4a5a"), (1, "#7a8a96")])
        z(f'<path d="M{x0 + 10} 294 L{x1 - 10} 294 Q{x1} 294 {x1} 304 L{x1} 410 Q{x1} 420 {x1 - 10} 420 L{x0 + 10} 420 Q{x0} 420 {x0} 410 L{x0} 304 Q{x0} 294 {x0 + 10} 294 Z" '
          f'fill="{gv}" stroke="{negro["b"]}" stroke-width="5"/>'
          f'<path d="M{x0 + 14} 410 L{x0 + 44} 300 M{x0 + 34} 410 L{x0 + 56} 320" stroke="#ffffff" stroke-width="5" opacity="0.35"/>')
    # cortinilla dentro de la ventana de la puerta
    z(f'<path d="M574 296 L692 296 L692 330 Q633 344 574 330 Z" fill="#8a2a2a" opacity="0.75"/>')
    z(f'<rect x="690" y="470" width="26" height="8" rx="4" fill="{oro}"/><circle cx="694" cy="474" r="5" fill="#fff0c0"/>')
    # techo con baca y friso
    gt = z.lin((0, 236), (0, 262), [(0, "#4a4c56"), (1, "#0a0a0e")])
    z(f'<path d="M440 262 L800 262 Q820 260 824 248 L826 242 L418 242 Q418 258 440 262 Z" fill="{gt}"/>'
      f'<path d="M426 236 L818 236" stroke="#1a1a1e" stroke-width="5"/>'
      + "".join(f'<path d="M{x} 236 L{x} 244" stroke="#1a1a1e" stroke-width="3"/>' for x in range(440, 820, 42))
      + f'<path d="M426 235 L818 235" stroke="#9a9aa8" stroke-width="1.5" opacity="0.6"/>')
    z(f'<path d="M420 264 L812 264" stroke="{oro}" stroke-width="2.5" opacity="0.8"/>')
    # luz de borde de la cabina (derecha)
    z(f'<path d="M808 296 L816 470 C820 540 800 584 760 600" fill="none" stroke="#fff1d8" stroke-width="3" opacity="0.5"/>')
    # farol de carruaje y faro
    z(f'<path d="M812 330 L846 330 L842 296 L816 296 Z" fill="#1c1c22"/>'
      f'<rect x="814" y="300" width="30" height="40" rx="4" fill="{z.rad((826, 316), 26, [(0, "#fffbe8"), (0.6, "#ffd880"), (1, "#c88a2a")])}"/>'
      f'<path d="M810 292 L848 292 L838 278 L820 278 Z" fill="#1c1c22"/><path d="M826 346 L830 380" stroke="#1c1c22" stroke-width="5"/>')
    z(f'<circle cx="852" cy="474" r="40" fill="{z.rad((852, 474), 40, [(0, "#ffe8a0", 0.55), (1, "#ffe8a0", 0)])}"/>'
      f'<path d="M820 452 L846 452 Q868 474 846 496 L820 496 Z" fill="#2a2a30"/>'
      f'<ellipse cx="850" cy="474" rx="10" ry="20" fill="{z.rad((848, 468), 20, [(0, "#ffffff"), (0.5, "#ffe8a0"), (1, "#c89a40")])}"/>')
    # volante del cochero sobre su columna
    z('<path d="M420 430 L392 300" stroke="#1a1a1e" stroke-width="9" stroke-linecap="round"/>'
      '<path d="M418 428 L392 302" stroke="#7a7a86" stroke-width="2.5" opacity="0.7"/>'
      '<ellipse cx="390" cy="296" rx="8" ry="28" fill="none" stroke="#1a120c" stroke-width="7" transform="rotate(-20 390 296)"/>'
      '<ellipse cx="390" cy="296" rx="8" ry="28" fill="none" stroke="#8a5a34" stroke-width="2" opacity="0.8" transform="rotate(-20 390 296)"/>')
    brazo_a(z, COCHERO, J, u, "near", (370, 284), flex=-1, ah=50, mano=dict(t="lado", c=0.8, pal=1), lejos=False)
    # estribo y guardabarros delanteros
    z(f'<path d="M640 616 Q740 520 840 600" fill="none" stroke="#141418" stroke-width="12" stroke-linecap="round"/>'
      f'<path d="M650 606 Q740 526 830 592" fill="none" stroke="#6a6a78" stroke-width="2" opacity="0.6"/>')
    rueda(z, 280, 598, 118, radios=14, madera=True, llanta=("#4a2c1c", "#8a6040", "#22140c"))
    rueda(z, 740, 626, 90, radios=12, madera=True, llanta=("#4a2c1c", "#8a6040", "#22140c"))
    z.guardar()
    return _a(n)


# =========================================================================== 3 · el coche de gasolina de 1912
def coche_1912(n="coche_1912"):
    """Turismo de gasolina negro de hacia 1912 (genérico, sin marcas): capota de lona, parabrisas, radiador de latón,
    manivela delante y tubo de escape detrás; el conductor (guardapolvo, gorra con gafas, bigote) al volante.
    Mira a la derecha. Lienzo 1100×640; ruedas en (320,500) y (840,500), r=100 → apoyo en y≈600."""
    w, h = 1100, 640
    z = _lz(n, w, h)
    sombra_suelo(z, 570, 602, 470, 20, op=0.42)
    sombra_suelo(z, 320, 600, 110, 12, op=0.5)
    sombra_suelo(z, 840, 600, 110, 12, op=0.5)
    madera = ("#5a3a22", "#9a6a42", "#2a180c")
    rueda(z, 338, 490, 96, radios=12, oscura=0.45, madera=True, llanta=madera)
    rueda(z, 858, 490, 96, radios=12, oscura=0.45, madera=True, llanta=madera)
    negro = mat("#16171c", "#4e525e", "#050507")
    # tubo de escape
    z('<path d="M250 478 L132 488" stroke="#2a2a2e" stroke-width="13" stroke-linecap="round"/>'
      '<path d="M250 474 L134 484" stroke="#8a8a94" stroke-width="3" opacity="0.6"/>'
      '<ellipse cx="128" cy="488" rx="4" ry="7" fill="#0a0a0a"/>')
    # capota de lona (detrás del conductor)
    gl = z.lin((0, 180), (0, 230), [(0, "#4a4a44"), (1, "#141412")])
    z(f'<path d="M262 232 C270 202 300 190 360 188 L760 196 L764 212 L372 210 C318 212 292 222 282 240 Z" fill="{gl}"/>'
      f'<path d="M300 200 C340 192 600 194 756 200" fill="none" stroke="#8a8a80" stroke-width="2" opacity="0.6"/>')
    for x in (300, 520):
        z(f'<path d="M{x} 210 L{x + 10} 340" stroke="#1a1a1a" stroke-width="6"/>')
    # conductor
    C = (640, 270)
    u = 54
    J = persona_sentada(z, C, u, CONDUCTOR, cabeza_extra=_gorra(z, ("#7a7266", "#a89e8c", "#3a352e")) + _bigote(z, "#3a2618"), ang=-2,
                        brazos=[dict(lado="far", obj=(698, 300), flex=-1, ah=60, mano=dict(t="lado", c=0.8, pal=1))])
    # respaldos de los asientos (delantero y trasero)
    gs = z.lin((0, 290), (0, 350), [(0, "#3a2418"), (1, "#120a06")])
    z(f'<path d="M262 350 Q256 290 300 286 L380 286 Q400 290 398 350 Z" fill="{gs}"/>'
      f'<path d="M270 300 Q300 292 380 294" stroke="#7a5a40" stroke-width="2" fill="none" opacity="0.6"/>')
    # carrocería
    cuerpo = ("M200 470 L206 360 Q208 338 232 336 L560 336 Q582 338 590 350 L760 350 L770 336 L944 330 Q962 330 964 344 "
              "L966 456 Q966 472 950 474 L220 474 Q200 474 200 470 Z")
    z(f'<path d="{cuerpo}" fill="{_pintura(z, "#1c1d24", 330, 476)}"/>')
    cid = z.clip(cuerpo)
    z(f'<g clip-path="{cid}">'
      f'<path d="M210 356 L960 352" stroke="#ffffff" stroke-width="5" opacity="0.4"/>'
      f'<path d="M210 372 L960 368" stroke="#9aa4b4" stroke-width="2" opacity="0.4"/>'
      f'<rect x="190" y="440" width="790" height="40" fill="#000" opacity="0.35"/>'
      '</g>')
    # capó con rejillas y puerta
    for k in range(7):
        x = 800 + k * 18
        z(f'<path d="M{x} 382 L{x} 436" stroke="#050506" stroke-width="5" stroke-linecap="round"/><path d="M{x + 2} 382 L{x + 2} 436" stroke="#6a6e7a" stroke-width="1.2" opacity="0.6"/>')
    z(f'<path d="M772 340 L772 470" stroke="#050506" stroke-width="3"/><path d="M775 340 L775 470" stroke="#6a6e7a" stroke-width="1" opacity="0.5"/>'
      f'<path d="M430 340 L430 468 M600 352 L600 468" stroke="#050506" stroke-width="3"/>'
      f'<rect x="572" y="390" width="20" height="6" rx="3" fill="#c8a050"/>')
    # radiador de latón
    gr = z.lin((940, 0), (1000, 0), [(0, "#7a5a20"), (0.3, "#f6d88a"), (0.6, "#c8962e"), (1, "#5a3e10")])
    z(f'<path d="M944 318 Q944 308 956 308 L986 308 Q998 308 998 318 L1000 474 L942 474 Z" fill="{gr}"/>'
      f'<rect x="952" y="324" width="38" height="140" rx="4" fill="#2a2010"/>'
      + "".join(f'<path d="M954 {330 + i * 9} L988 {330 + i * 9}" stroke="#8a6a2a" stroke-width="3"/>' for i in range(15))
      + '<rect x="962" y="300" width="18" height="10" rx="3" fill="#d8b060"/>')
    # faros de latón
    for (x, y, r_) in ((1010, 300, 24), (972, 384, 12)):
        z(f'<circle cx="{x}" cy="{y}" r="{r_ * 2.2:.0f}" fill="{z.rad((x, y), r_ * 2.2, [(0, "#ffe8a0", 0.35), (1, "#ffe8a0", 0)])}"/>'
          f'<circle cx="{x}" cy="{y}" r="{r_}" fill="{z.lin((x - r_, y - r_), (x + r_, y + r_), [(0, "#f6d88a"), (0.6, "#a8781e"), (1, "#5a3e10")])}"/>'
          f'<circle cx="{x + 3}" cy="{y}" r="{r_ * 0.72:.1f}" fill="{z.rad((x, y - 3), r_ * 0.8, [(0, "#ffffff"), (0.5, "#fff0c0"), (1, "#c8a050")])}"/>')
    z('<path d="M992 330 L1004 318" stroke="#2a2010" stroke-width="5"/>')
    # manivela delante
    z('<path d="M998 448 L1034 448 L1034 482" stroke="#3a3a42" stroke-width="9" fill="none" stroke-linejoin="round"/>'
      '<path d="M998 445 L1032 445" stroke="#9a9aa6" stroke-width="2" opacity="0.7"/>'
      '<rect x="1026" y="478" width="16" height="26" rx="6" fill="#6a4426"/>')
    # parabrisas
    z(f'<path d="M760 352 L762 212" stroke="#1a1a1e" stroke-width="7"/>'
      f'<path d="M764 216 L772 344" stroke="#1a1a1e" stroke-width="4"/>'
      f'<path d="M762 216 L770 342 L764 342 L758 216 Z" fill="#cfe4f0" opacity="0.5"/>'
      f'<path d="M754 214 L770 214" stroke="#c8a050" stroke-width="4"/>')
    # volante y brazo cercano
    z('<path d="M760 380 L712 318" stroke="#1a1a1e" stroke-width="7" stroke-linecap="round"/>'
      '<ellipse cx="708" cy="314" rx="7" ry="27" fill="none" stroke="#120c08" stroke-width="7" transform="rotate(-28 708 314)"/>'
      '<ellipse cx="708" cy="314" rx="7" ry="27" fill="none" stroke="#7a4a2a" stroke-width="2" opacity="0.8" transform="rotate(-28 708 314)"/>')
    brazo_a(z, CONDUCTOR, J, u, "near", (682, 326), flex=-1, ah=75, mano=dict(t="lado", c=0.8, pal=1), lejos=False)
    # guardabarros y estribo
    gg = z.lin((0, 380), (0, 480), [(0, "#5a5e6a"), (0.3, "#1a1b20"), (1, "#050506")])
    z(f'<path d="M196 470 C200 406 250 380 320 380 C392 380 436 420 446 470 L430 476 C420 430 380 398 320 398 C262 398 222 424 214 476 Z" fill="{gg}"/>'
      f'<path d="M700 476 C712 410 772 382 840 382 C914 382 960 420 986 470 L1000 478 L976 482 C954 432 910 400 840 400 C780 400 730 430 718 480 Z" fill="{gg}"/>'
      f'<path d="M440 476 L706 476 L700 492 L446 492 Z" fill="#0e0e12"/><path d="M444 478 L702 478" stroke="#8a8e9a" stroke-width="2" opacity="0.6"/>'
      f'<path d="M232 392 C260 382 300 380 330 384 M736 404 C770 386 820 382 860 386" fill="none" stroke="#ffffff" stroke-width="3" opacity="0.4" stroke-linecap="round"/>')
    rueda(z, 320, 500, 100, radios=12, madera=True, llanta=madera)
    rueda(z, 840, 500, 100, radios=12, madera=True, llanta=madera)
    z.guardar()
    return _a(n)


# =========================================================================== 4 · el eléctrico de hoy
def electrico_moderno(n="electrico_moderno"):
    """Coche eléctrico actual genérico (sin marcas), plateado, con el cable de carga enchufado detrás. Mira a la derecha.
    Lienzo 1200×520; ruedas en (300,432) y (900,432), r=80 → apoyo en y≈512."""
    w, h = 1200, 520
    z = _lz(n, w, h)
    sombra_suelo(z, 600, 512, 560, 20, op=0.45)
    # cable de carga (detrás de la rueda trasera, sale por abajo a la izquierda)
    z('<path d="M196 318 C150 330 120 400 96 450 C80 484 60 506 40 520" fill="none" stroke="#141418" stroke-width="15" stroke-linecap="round"/>'
      '<path d="M192 314 C148 328 118 396 94 446" fill="none" stroke="#5a5e6a" stroke-width="3" opacity="0.7"/>')
    cuerpo = ("M64 392 C60 340 84 304 164 290 C236 244 330 188 470 172 C610 158 728 170 808 216 L906 280 C1044 292 1132 320 1146 372 "
              "L1146 420 C1144 438 1126 444 1104 444 L92 444 C70 444 62 424 64 392 Z")
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 168), (0, 446), [(0, "#ffffff"), (0.25, "#dfe5eb"), (0.5, "#aeb7c1"), (0.62, "#8a949f"), (0.85, "#5e6670"), (1, "#a8a296")])}"/>')
    cid = z.clip(cuerpo)
    z(f'<g clip-path="{cid}">'
      f'<rect x="40" y="150" width="1120" height="300" fill="{z.lin((40, 0), (1160, 0), [(0, "#1a1c22", 0.4), (0.15, "#1a1c22", 0), (0.85, "#1a1c22", 0), (1, "#1a1c22", 0.4)])}"/>'
      f'<path d="M90 330 C300 322 900 318 1130 340" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.7"/>'
      f'<path d="M80 352 C300 346 900 342 1140 360" fill="none" stroke="#4a525c" stroke-width="2" opacity="0.5"/>'
      f'<path d="M80 420 C300 428 900 428 1140 414" fill="none" stroke="#ffe8c4" stroke-width="5" opacity="0.4"/>'
      '</g>')
    # ventanas (cristal oscuro con reflejo)
    vent = "M214 290 C280 246 360 206 470 194 C580 184 690 192 770 230 L846 282 Z"
    gv = z.lin((0, 190), (0, 290), [(0, "#4a6a86"), (0.5, "#1a2a3a"), (1, "#0a1018")])
    z(f'<path d="{vent}" fill="{gv}" stroke="#0a0c10" stroke-width="3"/>')
    vc = z.clip(vent)
    z(f'<g clip-path="{vc}"><path d="M330 300 L450 180 L500 180 L380 300 Z M530 300 L640 180 L666 180 L556 300 Z" fill="#ffffff" opacity="0.22"/>'
      f'<path d="M560 180 L556 300" stroke="#0a0c10" stroke-width="10"/></g>')
    # puertas, tiradores enrasados, retrovisor
    z('<path d="M556 296 L552 436 M330 300 C326 360 330 410 340 436" fill="none" stroke="#3a424c" stroke-width="2.2" opacity="0.8"/>'
      '<path d="M558 296 L554 436" fill="none" stroke="#ffffff" stroke-width="1" opacity="0.5"/>'
      '<rect x="470" y="318" width="48" height="6" rx="3" fill="#3a424c"/><rect x="690" y="318" width="48" height="6" rx="3" fill="#3a424c"/>'
      '<path d="M800 262 L836 252 L846 270 L812 278 Z" fill="#2a3038"/>')
    # luces: faro fino delante (derecha) y piloto rojo detrás
    z(f'<path d="M1060 300 L1138 330 L1134 342 L1052 316 Z" fill="{z.lin((1050, 0), (1140, 0), [(0, "#cfeeff"), (1, "#ffffff")])}"/>'
      f'<ellipse cx="1120" cy="330" rx="70" ry="22" fill="{z.rad((1120, 330), 70, [(0, "#e8fbff", 0.5), (1, "#e8fbff", 0)])}"/>'
      f'<path d="M66 324 L136 304 L140 316 L70 338 Z" fill="#d8202a"/><path d="M70 326 L134 308" stroke="#ff8a8a" stroke-width="2"/>')
    # toma de carga con luz cian
    z(f'<circle cx="200" cy="316" r="30" fill="{z.rad((200, 316), 30, [(0, "#2ff3ff", 0.6), (1, "#2ff3ff", 0)])}"/>'
      '<rect x="186" y="304" width="30" height="24" rx="6" fill="#1a1c22"/><rect x="190" y="308" width="22" height="16" rx="4" fill="#2ff3ff" opacity="0.85"/>')
    # pasos de rueda y ruedas de aleación
    for cx in (300, 900):
        z(f'<path d="M{cx - 104} 444 C{cx - 100} 360 {cx - 50} 330 {cx} 330 C{cx + 50} 330 {cx + 100} 360 {cx + 104} 444 Z" fill="#0c0d10"/>')
        gt = z.lin((cx - 80, 352), (cx + 80, 512), [(0, "#4a4a50"), (0.4, "#1a1a1e"), (1, "#050506")])
        z(f'<circle cx="{cx}" cy="432" r="80" fill="{gt}"/>'
          f'<circle cx="{cx}" cy="432" r="54" fill="{z.lin((cx - 54, 378), (cx + 54, 486), [(0, "#f4f6f8"), (0.5, "#9aa2ac"), (1, "#3a4048")])}"/>'
          f'<circle cx="{cx}" cy="432" r="46" fill="#1a1c20"/>')
        for k in range(5):
            a = k * 2 * math.pi / 5 - math.pi / 2
            p1 = (cx + 12 * math.cos(a - 0.35), 432 + 12 * math.sin(a - 0.35))
            p2 = (cx + 46 * math.cos(a - 0.2), 432 + 46 * math.sin(a - 0.2))
            p3 = (cx + 46 * math.cos(a + 0.2), 432 + 46 * math.sin(a + 0.2))
            p4 = (cx + 12 * math.cos(a + 0.35), 432 + 12 * math.sin(a + 0.35))
            z(f'<path d="M{P(p1)} L{P(p2)} L{P(p3)} L{P(p4)} Z" fill="{mix("#c8ced6", "#5a626c", 0.5 + 0.5 * math.sin(a))}"/>')
        z(f'<circle cx="{cx}" cy="432" r="14" fill="#c8ced6"/><circle cx="{cx}" cy="432" r="6" fill="#3a4048"/>'
          f'<path d="M{cx - 58} {432 - 56} A80 80 0 0 1 {cx + 20} {432 - 77}" fill="none" stroke="#ffffff" stroke-width="2.5" opacity="0.3"/>')
    z.guardar()
    return _a(n)


# =========================================================================== 5 · objetos
def motor_electrico(n="motor_electrico"):
    """Motor eléctrico antiguo: carcasa de hierro abierta con las bobinas de cobre a la vista, colector con escobillas a la izquierda,
    eje a la derecha y un rayo eléctrico encima. Lienzo 700×520; apoyo de las patas en y≈440."""
    w, h = 700, 520
    z = _lz(n, w, h)
    sombra_suelo(z, 350, 442, 300, 20, op=0.45)
    hierro = mat("#3e4148", "#7a808c", "#16181c")
    # patas / bancada
    forma(z, "M130 400 L570 400 L590 440 L110 440 Z", oscuro(hierro, 0.1), (110, 400), (590, 440))
    z('<path d="M132 402 L568 402" stroke="#9aa0ac" stroke-width="2" opacity="0.6"/>')
    for x in (150, 550):
        z(f'<circle cx="{x}" cy="424" r="8" fill="#1a1a1e"/><circle cx="{x - 2}" cy="422" r="3" fill="#c0c4cc"/>')
    # eje (derecha)
    z(f'<rect x="560" y="236" width="132" height="48" rx="8" fill="{z.lin((0, 236), (0, 284), [(0, "#f4f6f8"), (0.4, "#a8b0ba"), (1, "#3a4048")])}"/>'
      f'<rect x="640" y="250" width="40" height="8" rx="2" fill="#2a2e34"/>')
    # carcasa cilíndrica
    cuerpo = "M150 120 L540 120 Q580 120 580 160 L580 360 Q580 400 540 400 L150 400 Q110 400 110 360 L110 160 Q110 120 150 120 Z"
    forma(z, cuerpo, hierro, (110, 120), (580, 400))
    z(f'<path d="{cuerpo}" fill="{z.lin((0, 120), (0, 400), [(0, "#ffffff", 0.25), (0.3, "#ffffff", 0), (0.7, "#000000", 0), (1, "#000000", 0.35)])}"/>')
    # ventana abierta con las bobinas
    z(f'<rect x="170" y="164" width="360" height="192" rx="22" fill="#0c0c10"/>')
    cl = z.clip("M170 186 Q170 164 192 164 L508 164 Q530 164 530 186 L530 334 Q530 356 508 356 L192 356 Q170 356 170 334 Z")
    z(f'<g clip-path="{cl}">')
    cobre = z.lin((0, 170), (0, 350), [(0, "#ffd0a0"), (0.25, "#e08a4a"), (0.6, "#a8501a"), (1, "#4a1e08")])
    for i in range(8):
        x = 184 + i * 43
        z(f'<rect x="{x}" y="172" width="36" height="176" rx="14" fill="{cobre}"/>')
        for k in range(22):
            yy = 178 + k * 7.6
            z(f'<path d="M{x + 2} {yy:.1f} Q{x + 18} {yy + 3:.1f} {x + 34} {yy:.1f}" fill="none" stroke="#5a2408" stroke-width="1.2" opacity="0.55"/>')
        z(f'<path d="M{x + 8} 182 L{x + 8} 338" stroke="#fff0d8" stroke-width="4" opacity="0.55" stroke-linecap="round"/>')
    z(f'<rect x="170" y="164" width="360" height="40" fill="{z.lin((0, 164), (0, 204), [(0, "#000", 0.6), (1, "#000", 0)])}"/></g>')
    z('<rect x="170" y="164" width="360" height="192" rx="22" fill="none" stroke="#9aa0ac" stroke-width="3" opacity="0.6"/>')
    # aros de refuerzo y pernos
    for x in (140, 550):
        z(f'<rect x="{x - 14}" y="116" width="28" height="288" rx="10" fill="{z.lin((x - 14, 0), (x + 14, 0), [(0, "#8a909c"), (0.5, "#3a3e46"), (1, "#16181c")])}"/>')
        for y in (150, 260, 370):
            z(f'<circle cx="{x}" cy="{y}" r="7" fill="#1a1a1e"/><circle cx="{x - 2}" cy="{y - 2}" r="3" fill="#d0d4dc"/>')
    # colector y escobillas (izquierda)
    z(f'<rect x="60" y="216" width="56" height="88" rx="8" fill="{z.lin((0, 216), (0, 304), [(0, "#ffd8a0"), (0.5, "#c8782e"), (1, "#5a2a0a")])}"/>')
    for k in range(7):
        z(f'<path d="M{64 + k * 8} 220 L{64 + k * 8} 300" stroke="#3a1a08" stroke-width="2"/>')
    z('<rect x="72" y="190" width="30" height="30" rx="4" fill="#2a2a30"/><rect x="72" y="300" width="30" height="30" rx="4" fill="#2a2a30"/>'
      '<path d="M88 190 C60 150 80 120 120 130" fill="none" stroke="#c0392b" stroke-width="6"/>'
      '<path d="M88 330 C60 370 80 400 120 392" fill="none" stroke="#1a1a1a" stroke-width="6"/>')
    # rayo (chispa) encima
    rayo = "M372 8 L312 104 L356 104 L318 196 L432 76 L384 76 L428 8 Z"
    z(f'<path d="{rayo}" fill="#ffe93d" opacity="0.5" filter="url(#blur8)" transform="translate(0 0) scale(1)"/>'
      f'<path d="{rayo}" fill="{z.lin((320, 8), (430, 196), [(0, "#fffbe0"), (0.5, "#ffe93d"), (1, "#f0a020")])}" stroke="#fffbe8" stroke-width="4" stroke-linejoin="round"/>')
    z.guardar()
    return _a(n)


def bandera_cuadros(n="bandera_cuadros"):
    """Bandera a cuadros ondeando en un mástil de madera (a la izquierda). Lienzo 520×420."""
    w, h = 520, 420
    z = _lz(n, w, h)
    x0, y0, L, H, nx, ny = 50, 34, 440, 280, 6, 4

    def pt(x, y):   # x,y en 0..1 de la tela → lienzo, con onda que crece hacia la punta
        t = x
        dy = 22 * math.sin(t * 2 * math.pi * 1.25 - 0.4) * t
        dx = -10 * t * t
        return (x0 + L * x + dx, y0 + H * y + dy + 14 * t * y)

    def pendiente(x):
        return math.cos(x * 2 * math.pi * 1.25 - 0.4)
    borde = [pt(i / 40, 0) for i in range(41)] + [pt(1, j / 10) for j in range(11)] + [pt(1 - i / 40, 1) for i in range(41)]
    d = "M" + " L".join(P(p) for p in borde) + " Z"
    cid = z.clip(d)
    z(f'<path d="{d}" fill="#000" opacity="0.25" transform="translate(10 14)" filter="url(#blur8)"/>')
    z(f'<g clip-path="{cid}">')
    sub = 6
    for i in range(nx):
        for j in range(ny):
            pts = [pt((i + k / sub) / nx, j / ny) for k in range(sub + 1)] + [pt((i + 1) / nx, (j + 1) / ny)] + \
                  [pt((i + 1 - k / sub) / nx, (j + 1) / ny) for k in range(sub + 1)]
            col = "#f2efe8" if (i + j) % 2 else "#16161a"
            z(f'<path d="M{" L".join(P(p) for p in pts)} Z" fill="{col}" stroke="{col}" stroke-width="0.8"/>')
    # luz y sombra de los pliegues: un solo degradado horizontal que sigue la pendiente de la onda
    stops = []
    for k in range(41):
        x = k / 40
        s_ = pendiente(x)
        px = (pt(x, 0.5)[0] - x0 + 12) / (L + 20)
        stops.append((round(min(1, max(0, px)), 3), "#ffffff" if s_ < 0 else "#000000", round(0.34 * -s_ if s_ < 0 else 0.45 * s_, 3)))
    z(f'<rect x="{x0 - 12}" y="0" width="{L + 20}" height="{h}" fill="{z.lin((x0 - 12, 0), (x0 + L + 8, 0), stops)}"/>')
    z("</g>")
    z(f'<path d="{d}" fill="none" stroke="#2a2a2e" stroke-width="1.2" opacity="0.5"/>')
    # mástil
    forma(z, "M34 26 L46 26 L46 412 L34 412 Z", mat("#7a5232", "#c08a5a", "#3a2412"), (34, 0), (46, 0))
    z(f'<circle cx="40" cy="20" r="11" fill="{z.rad((36, 16), 12, [(0, "#fff4c0"), (0.5, "#d8a840"), (1, "#6a4a10")])}"/>')
    z('<path d="M46 40 L54 40 M46 300 L54 300" stroke="#c8c0b0" stroke-width="4"/>')
    z.guardar()
    return _a(n)


def manivela(n="manivela"):
    """Manivela de arranque de hierro con mango de madera; gira alrededor del centro del lienzo (300,300). Lienzo 600×600."""
    w, h = 600, 600
    z = _lz(n, w, h)
    hierro = mat("#4a4e56", "#a0a8b4", "#16181c")
    tubo(z, (300, 300), (300, 112), 20, 17, hierro)
    tubo(z, (296, 112), (392, 112), 15, 15, hierro)
    z(f'<circle cx="300" cy="112" r="22" fill="{z.rad((292, 104), 24, [(0, "#c8ced8"), (0.6, "#4a4e56"), (1, "#16181c")])}"/>')
    # mango de madera
    forma(z, "M386 86 Q386 78 396 78 L508 78 Q530 78 530 112 Q530 146 508 146 L396 146 Q386 146 386 138 Z",
          mat("#8a5a2a", "#d8a060", "#3a2210"), (400, 78), (400, 146))
    for k in range(5):
        z(f'<path d="M{410 + k * 22} 84 Q{416 + k * 22} 112 {410 + k * 22} 140" fill="none" stroke="#4a2a10" stroke-width="1.4" opacity="0.45"/>')
    z('<path d="M400 90 L506 90" stroke="#fff0d0" stroke-width="5" opacity="0.5" stroke-linecap="round"/>'
      '<rect x="380" y="92" width="10" height="40" rx="3" fill="#2a2a2e"/>')
    # buje con encaje
    z(f'<circle cx="300" cy="300" r="46" fill="{z.rad((286, 286), 52, [(0, "#d8dee6"), (0.5, "#5a5e66"), (1, "#16181c")])}"/>'
      f'<circle cx="300" cy="300" r="46" fill="none" stroke="#fff1d8" stroke-width="2" opacity="0.4"/>'
      f'<rect x="284" y="284" width="32" height="32" rx="4" fill="#0e0e12" transform="rotate(45 300 300)"/>'
      f'<path d="M270 274 Q284 262 300 262" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.6" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def humo(n="humo"):
    """Nube de humo gris de tubo de escape, suave, con bocanadas de distinto tamaño. Lienzo 700×500."""
    w, h = 700, 500
    z = _lz(n, w, h)
    r = random.Random(1120)
    bocanadas = [(200, 300, 120), (330, 240, 140), (470, 290, 120), (560, 220, 90), (300, 360, 100), (610, 300, 60), (130, 340, 70)]
    capas = []
    for x, y, rr in bocanadas:
        g = z.rad((x - rr * 0.35, y - rr * 0.4), rr * 1.3, [(0, "#a8a6a2", 0.8), (0.55, "#7e7c78", 0.7), (1, "#4a4846", 0)])
        capas.append(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{g}"/>')
        for _ in range(3):
            a = r.uniform(0, 2 * math.pi)
            xx, yy, r2 = x + math.cos(a) * rr * 0.6, y + math.sin(a) * rr * 0.5, rr * r.uniform(0.35, 0.55)
            g2 = z.rad((xx - r2 * 0.3, yy - r2 * 0.4), r2 * 1.2, [(0, "#8e8c88", 0.45), (0.6, "#7a7874", 0.3), (1, "#4a4846", 0)])
            capas.append(f'<circle cx="{F(xx)}" cy="{F(yy)}" r="{F(r2)}" fill="{g2}"/>')
    z(f'<g filter="url(#blur20)">{"".join(capas)}</g>')
    z.guardar(textura=False)
    return _a(n)


def etiqueta(n, col):
    """Etiqueta de precio colgante (sin texto: la cifra la pone el motor encima), de cartulina con ojal y cordel. Lienzo 520×340."""
    w, h = 520, 340
    z = _lz(n, w, h)
    m = mat(col)
    forma_ = "M128 44 L470 44 Q484 44 484 58 L484 286 Q484 300 470 300 L128 300 L24 172 Z"
    z(f'<path d="{forma_}" fill="#000" opacity="0.3" transform="translate(10 14)" filter="url(#blur8)"/>')
    forma(z, forma_, m, (40, 44), (484, 300))
    cid = z.clip(forma_)
    z(f'<g clip-path="{cid}"><rect width="{w}" height="{h}" fill="#888" filter="url(#papel)" opacity="0.35"/>'
      f'<path d="M140 60 L470 60" stroke="#ffffff" stroke-width="6" opacity="0.35"/>'
      f'<path d="M126 284 L470 284" stroke="#000" stroke-width="6" opacity="0.2"/></g>')
    z(f'<path d="M128 58 L466 58 Q470 58 470 62 L470 282 Q470 286 466 286 L128 286 L42 172 Z" fill="none" stroke="{m["l"]}" stroke-width="3" stroke-dasharray="10 8" opacity="0.6"/>')
    z(f'<path d="{forma_}" fill="none" stroke="#fff6e4" stroke-width="7"/>')
    # ojal metálico y cordel
    z(f'<circle cx="92" cy="172" r="24" fill="{z.rad((86, 166), 26, [(0, "#ffffff"), (0.5, "#c8ccd2"), (1, "#6a7078")])}"/>'
      f'<circle cx="92" cy="172" r="12" fill="#1a1a1e" opacity="0.85"/>'
      '<path d="M92 172 C70 140 30 110 4 60" fill="none" stroke="#e8dcc0" stroke-width="5" stroke-linecap="round"/>'
      '<path d="M92 172 C70 140 30 110 4 60" fill="none" stroke="#8a7a5a" stroke-width="5" stroke-dasharray="3 5" opacity="0.6"/>')
    z.guardar()
    return _a(n)


def surtidor(n="surtidor"):
    """Surtidor de gasolina antiguo (genérico, sin marcas): globo de cristal lechoso arriba, columna roja esmaltada con
    esfera de medida, manguera y boquerel colgado, peana de hierro. Lienzo 400×1000; apoyo en y≈960."""
    w, h = 400, 1000
    z = _lz(n, w, h)
    sombra_suelo(z, 200, 962, 160, 18, op=0.45)
    rojo = mat("#c0281c", "#ff6a4a", "#5a0c08")
    # peana
    forma(z, "M90 900 L310 900 L326 962 L74 962 Z", mat("#3a3a40", "#6a6e78", "#141416"), (74, 900), (326, 962))
    z('<path d="M92 902 L308 902" stroke="#a0a6b0" stroke-width="2" opacity="0.6"/>')
    # columna
    col = "M118 330 Q118 312 136 310 L264 310 Q282 312 282 330 L290 900 L110 900 Z"
    z(f'<path d="{col}" fill="{z.lin((110, 0), (290, 0), [(0, rojo["s"]), (0.18, rojo["l"]), (0.32, "#ffb09a"), (0.45, rojo["b"]), (0.85, rojo["s"]), (1, mix(rojo["s"], "#ffe0b0", 0.4))])}"/>')
    cid = z.clip(col)
    z(f'<g clip-path="{cid}">')
    for x in (150, 200, 250):
        z(f'<path d="M{x} 560 L{x} 880" stroke="#3a0604" stroke-width="5" opacity="0.4"/><path d="M{x + 4} 560 L{x + 4} 880" stroke="#ff9a80" stroke-width="2" opacity="0.4"/>')
    z(f'<rect x="100" y="540" width="200" height="14" fill="#3a0604" opacity="0.5"/><rect x="100" y="860" width="200" height="40" fill="#000" opacity="0.3"/></g>')
    # esfera de medida
    z(f'<circle cx="200" cy="440" r="70" fill="{z.lin((130, 370), (270, 510), [(0, "#f4f4f4"), (0.5, "#b0b4ba"), (1, "#4a4e56")])}"/>'
      f'<circle cx="200" cy="440" r="58" fill="{z.rad((186, 422), 64, [(0, "#fffef6"), (0.8, "#ece4cc"), (1, "#c8bc9a")])}"/>')
    for k in range(13):
        a = math.radians(-220 + k * 260 / 12)
        r1 = 44 if k % 3 else 38
        z(f'<path d="M{F(200 + r1 * math.cos(a))} {F(440 + r1 * math.sin(a))} L{F(200 + 52 * math.cos(a))} {F(440 + 52 * math.sin(a))}" stroke="#2a2a2a" stroke-width="{3 if k % 3 == 0 else 1.6}"/>')
    z('<path d="M200 440 L236 410" stroke="#c0281c" stroke-width="4" stroke-linecap="round"/><circle cx="200" cy="440" r="7" fill="#2a2a2a"/>'
      '<path d="M156 404 Q180 384 210 386" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.7" stroke-linecap="round"/>')
    # cuello y globo
    z(f'<rect x="168" y="290" width="64" height="30" rx="6" fill="{z.lin((168, 0), (232, 0), [(0, "#f0f2f4"), (0.5, "#8a9098"), (1, "#3a3e46")])}"/>')
    z(f'<circle cx="200" cy="300" r="70" fill="{z.rad((200, 260), 120, [(0, "#ffe8a0", 0.35), (1, "#ffe8a0", 0)])}"/>')
    z(f'<circle cx="200" cy="196" r="106" fill="{z.rad((170, 160), 130, [(0, "#ffffff"), (0.4, "#fff6dc"), (0.8, "#f0d8a8"), (1, "#b89a6a")])}"/>'
      f'<path d="M200 90 A106 106 0 0 1 306 196" fill="none" stroke="#fff1d8" stroke-width="4" opacity="0.6"/>'
      f'<path d="M140 284 Q200 304 260 284 L262 296 Q200 316 138 296 Z" fill="#8a9098"/>'
      f'<path d="M132 130 Q160 100 200 98" fill="none" stroke="#ffffff" stroke-width="12" opacity="0.8" stroke-linecap="round"/>'
      f'<rect x="188" y="78" width="24" height="16" rx="4" fill="#8a9098"/>')
    # manguera y boquerel
    z('<path d="M282 560 C380 580 384 680 336 710" fill="none" stroke="#141416" stroke-width="18" stroke-linecap="round"/>'
      '<path d="M284 554 C370 572 372 660 340 694" fill="none" stroke="#5a5e66" stroke-width="3" opacity="0.6"/>'
      '<path d="M286 640 L320 640 L320 652" fill="none" stroke="#8a9098" stroke-width="6"/>')
    forma(z, "M314 700 L352 700 L356 760 L346 790 L326 790 L316 760 Z", mat("#8a9098", "#e0e4ea", "#3a3e46"), (314, 700), (356, 790))
    z('<path d="M336 790 L340 820" stroke="#5a5e66" stroke-width="8" stroke-linecap="round"/>')
    z.guardar()
    return _a(n)


def velocimetro(n="velocimetro"):
    """Esfera semicircular antigua sin números: aro de latón, fondo crema, marcas y zona roja. El eje de la aguja está en (400,460).
    Lienzo 800×520."""
    w, h = 800, 520
    z = _lz(n, w, h)
    cx, cy = 400, 460
    z(f'<path d="M44 {cy + 14} A356 356 0 0 1 756 {cy + 14} Z" fill="#000" opacity="0.35" transform="translate(8 12)" filter="url(#blur8)"/>')
    # aro de latón
    z(f'<path d="M40 {cy + 30} L40 {cy} A360 360 0 0 1 760 {cy} L760 {cy + 30} Z" fill="{z.lin((40, 100), (760, 490), [(0, "#fff0b0"), (0.3, "#d8a840"), (0.6, "#8a5a10"), (0.85, "#c8922e"), (1, "#5a3a08")])}"/>')
    z(f'<path d="M62 {cy} A338 338 0 0 1 738 {cy} Z" fill="{z.lin((62, 120), (738, 460), [(0, "#5a3a08"), (1, "#f0c870")])}"/>')
    # esfera
    z(f'<path d="M74 {cy} A326 326 0 0 1 726 {cy} Z" fill="{z.rad((330, 300), 420, [(0, "#fffdf2"), (0.6, "#f0e6c8"), (1, "#c8b890")])}"/>')
    z(f'<path d="M{cx + 300 * math.cos(math.radians(-32)):.1f} {cy + 300 * math.sin(math.radians(-32)):.1f} A300 300 0 0 1 700 {cy}" fill="none" stroke="#c0281c" stroke-width="22"/>')
    for k in range(61):
        a = math.radians(180 + k * 3)
        mayor = k % 5 == 0
        r0 = 266 if mayor else 286
        z(f'<path d="M{F(cx + r0 * math.cos(a))} {F(cy + r0 * math.sin(a))} L{F(cx + 312 * math.cos(a))} {F(cy + 312 * math.sin(a))}" '
          f'stroke="#1a1a1e" stroke-width="{6 if mayor else 2.2}" stroke-linecap="round"/>')
    z(f'<path d="M150 {cy} A250 250 0 0 1 650 {cy}" fill="none" stroke="#8a7a5a" stroke-width="2" opacity="0.6"/>'
      f'<path d="M210 {cy} A190 190 0 0 1 590 {cy}" fill="none" stroke="#8a7a5a" stroke-width="1.5" opacity="0.4"/>')
    # cristal con reflejo y base
    z(f'<path d="M120 {cy - 60} C150 260 260 160 400 150 C300 190 200 280 170 {cy - 40} Z" fill="#ffffff" opacity="0.35"/>')
    z(f'<circle cx="{cx}" cy="{cy}" r="34" fill="{z.rad((cx - 8, cy - 8), 36, [(0, "#4a4a50"), (1, "#0a0a0c")])}"/>')
    z(f'<rect x="40" y="{cy + 26}" width="720" height="16" rx="6" fill="{z.lin((0, cy + 26), (0, cy + 42), [(0, "#d8a840"), (1, "#4a2e08")])}"/>')
    z.guardar()
    return _a(n)


def aguja_vel(n="aguja_vel"):
    """Aguja roja con contrapeso; el eje está en (300,30) y la punta apunta a la derecha. Lienzo 600×60."""
    w, h = 600, 60
    z = _lz(n, w, h)
    z('<path d="M300 22 L592 30 L300 38 Z" fill="#000" opacity="0.3" transform="translate(4 5)"/>')
    z(f'<path d="M230 24 L300 20 L592 30 L300 40 L230 36 Q222 30 230 24 Z" fill="{z.lin((0, 20), (0, 40), [(0, "#ff8a7a"), (0.45, "#e0201a"), (1, "#7a0a06")])}"/>'
      '<path d="M300 24 L586 30" stroke="#ffd0c8" stroke-width="2" opacity="0.8"/>')
    z(f'<circle cx="300" cy="30" r="22" fill="{z.rad((294, 24), 24, [(0, "#fff0b0"), (0.5, "#c8922e"), (1, "#4a2e08")])}"/>'
      '<circle cx="300" cy="30" r="7" fill="#2a1a08"/><circle cx="296" cy="25" r="4" fill="#ffffff" opacity="0.7"/>')
    z.guardar(textura=False)
    return _a(n)


# =========================================================================== 6 · fondos (1080×1920)
def _chopo(x, yb, s, r, c_osc="#3e4a28", c_med="#6a7a3e", c_luz="#c8c070", tronco="#4a3a28"):
    """Chopo (álamo) columnar: tronco fino y copa alta de manchas, iluminada por la izquierda."""
    out = [f'<path d="M{x - 4 * s:.1f} {yb:.1f} L{x - 2 * s:.1f} {yb - 120 * s:.1f} L{x + 2 * s:.1f} {yb - 120 * s:.1f} L{x + 5 * s:.1f} {yb:.1f} Z" fill="{tronco}"/>']
    H, R = 330 * s, 46 * s
    out.append(f'<ellipse cx="{x:.1f}" cy="{yb - 60 * s - H / 2:.1f}" rx="{R:.1f}" ry="{H / 2:.1f}" fill="{c_osc}"/>')
    for k in range(int(14 + 4 * min(s, 3))):
        t = r.uniform(0.05, 0.95)
        yy = yb - 60 * s - H * t
        ancho = R * math.sin(math.pi * (0.15 + 0.85 * t)) ** 0.7
        xx = x + r.uniform(-0.7, 0.4) * ancho
        rr = r.uniform(0.35, 0.6) * ancho + 4 * s
        out.append(f'<ellipse cx="{xx:.1f}" cy="{yy:.1f}" rx="{rr:.1f}" ry="{rr * 1.5:.1f}" fill="{c_med}" opacity="0.9"/>')
    for k in range(int(8 + 3 * min(s, 3))):
        t = r.uniform(0.1, 0.9)
        yy = yb - 60 * s - H * t
        ancho = R * math.sin(math.pi * (0.15 + 0.85 * t)) ** 0.7
        xx = x - r.uniform(0.3, 0.75) * ancho
        rr = r.uniform(0.18, 0.32) * ancho + 2 * s
        out.append(f'<ellipse cx="{xx:.1f}" cy="{yy:.1f}" rx="{rr:.1f}" ry="{rr * 1.4:.1f}" fill="{c_luz}" opacity="0.75"/>')
    return "".join(out)


def bg_campo_1899(L):
    """Carretera recta de tierra entre chopos, campo de trigo y prados, luz cálida de tarde de 1899 (tono algo sepia).
    Horizonte en y≈1150; la carretera ocupa todo el ancho abajo (los coches se posan entre y≈1450 y 1700)."""
    w, h = L.w, L.h
    r = random.Random(1899)
    yh, vx = 1150, 540
    L.add(L.rect(L.lg((0, "#8fa8b8"), (0.35, "#c8c8b4"), (0.55, "#ecd8ae"), (0.6, "#f4dcaa"), (1, "#f4dcaa")), h=yh + 40))
    L.add(L.luz(260, 820, 700, 520, "#fff0c8", 0.75))
    L.add(f'<circle cx="260" cy="820" r="60" fill="#fff8e4" opacity="0.9"/>')
    for k, (x, y, s) in enumerate(((760, 520, 1.6), (240, 420, 1.1), (880, 760, 1.0), (420, 650, 0.8))):
        L.add(IE._nube(L, x, y, s, r, c_luz="#fff6e4", c_sombra="#c8b8a0", op=0.8))
    # lomas lejanas (azuladas) y media distancia
    L.add(f'<path d="M-20 {yh - 70} C120 {yh - 130} 260 {yh - 110} 380 {yh - 90} C520 {yh - 140} 700 {yh - 150} 860 {yh - 100} C960 {yh - 120} 1040 {yh - 110} 1100 {yh - 90} L1100 {yh + 10} L-20 {yh + 10} Z" fill="#a8acaa" opacity="0.8"/>')
    L.add(L.bruma(yh - 70, 90, "#f4dcaa", 0.6))
    L.add(f'<path d="M-20 {yh - 30} C160 {yh - 70} 330 {yh - 50} 470 {yh - 36} C640 {yh - 66} 820 {yh - 60} 1100 {yh - 34} L1100 {yh + 10} L-20 {yh + 10} Z" fill="#8a8e6a"/>')
    fila = "".join(f'<ellipse cx="{x:.0f}" cy="{yh - 22 - r.uniform(0, 10):.0f}" rx="{r.uniform(8, 16):.0f}" ry="{r.uniform(10, 22):.0f}" fill="#5a6440" opacity="0.85"/>'
                   for x in range(-10, 1100, 18) if abs(x - vx) > 40)
    L.add(fila, L.bruma(yh - 10, 50, "#f0d8a8", 0.5))
    # campos: trigo a la izquierda, prado a la derecha, surcos hacia el punto de fuga
    L.add(f'<path d="M-20 {yh} L{vx - 30} {yh} L-20 {h} Z" fill="{L.lg((0, "#c8a860"), (1, "#a8803a"))}"/>')
    L.add(f'<path d="M{vx + 30} {yh} L1100 {yh} L1100 {h} Z" fill="{L.lg((0, "#9aa060"), (1, "#5a6a2e"))}"/>')
    surcos = []
    for k in range(-30, 31):
        xb = vx + k * 90
        if abs(k) < 6:
            continue
        surcos.append(f'<path d="M{vx + k * 2} {yh} L{xb} {h}" stroke="{"#7a5a20" if k < 0 else "#3a4a1e"}" stroke-width="{1 + abs(k) * 0.08:.1f}" opacity="0.35"/>')
    L.add(f'<g clip-path="{L.clip(f"M-20 {yh} L1100 {yh} L1100 {h} L-20 {h} Z")}">' + "".join(surcos) + "</g>")
    for k in range(14):   # bandas de luz y sombra sobre los campos (nubes)
        y = yh + (h - yh) * (k / 14) ** 1.6
        L.add(f'<rect x="0" y="{y:.0f}" width="{w}" height="{6 + k * 6}" fill="{"#fff0c0" if k % 2 else "#4a3a10"}" opacity="0.06"/>')
    # carretera
    camino = f"M{vx - 24} {yh} L{vx + 24} {yh} L1240 {h} L-160 {h} Z"
    L.add(f'<path d="{camino}" fill="{L.lg((0, "#e8d4a8"), (0.4, "#d8bc8a"), (1, "#b8946a"))}"/>')
    cam = L.clip(camino)
    L.add(f'<g clip-path="{cam}">')
    for dx in (-0.42, -0.22, 0.22, 0.42):   # rodadas
        L.add(f'<path d="M{vx + dx * 40} {yh} L{vx + dx * 1400} {h}" stroke="#8a6a44" stroke-width="{18}" opacity="0.28"/>'
              f'<path d="M{vx + dx * 40 + 2} {yh} L{vx + dx * 1400 + 16} {h}" stroke="#fff0d0" stroke-width="5" opacity="0.25"/>')
    L.add(f'<path d="M{vx} {yh} L{vx} {h}" stroke="#a8885a" stroke-width="30" opacity="0.12"/>')
    for _ in range(260):
        t = r.uniform(0, 1) ** 0.6
        y = yh + (h - yh) * t
        x = vx + r.uniform(-1, 1) * (24 + 676 * t)
        rr = 1 + 6 * t * r.uniform(0.4, 1)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr:.1f}" ry="{rr * 0.6:.1f}" fill="{r.choice(["#8a6a44", "#f4e2bc", "#a8885a"])}" opacity="0.55"/>')
    L.add(f'<rect x="0" y="{yh}" width="{w}" height="{h - yh}" filter="{L.ruido("#6a4a24", 1899, freq=0.02, contraste=2.0, corte=0.85)}" opacity="0.35"/>')
    L.add("</g>")
    # cunetas de hierba a los lados de la carretera
    for sg in (-1, 1):
        L.add(f'<path d="M{vx + sg * 24} {yh} L{vx + sg * 30} {yh} L{540 + sg * 760} {h} L{540 + sg * 700} {h} Z" fill="{"#7a7a3a" if sg < 0 else "#5a6a30"}" opacity="0.9"/>')
    L.add(L.bruma(yh + 10, 60, "#f6e0b0", 0.45))
    # chopos en perspectiva y postes de telégrafo
    for i in range(11, -1, -1):
        u = (i / 11)
        t = (1 - u) ** 1.9
        yb = yh + 8 + (h + 200 - yh) * t
        s = 0.12 + 3.4 * t
        for sg in (-1, 1):
            x = vx + sg * (40 + 980 * t)
            L.add(f'<ellipse cx="{x + 30 * s:.0f}" cy="{yb:.0f}" rx="{60 * s:.0f}" ry="{8 * s:.0f}" fill="#3a2a10" opacity="0.3"/>')
            L.add(_chopo(x, yb, s, r))
        if i % 2 == 0:
            xp = vx + 70 + 900 * t
            L.add(f'<path d="M{xp:.0f} {yb:.0f} L{xp:.0f} {yb - 420 * s:.0f}" stroke="#4a3a28" stroke-width="{max(1, 6 * s):.1f}"/>'
                  f'<path d="M{xp - 30 * s:.0f} {yb - 400 * s:.0f} L{xp + 30 * s:.0f} {yb - 400 * s:.0f}" stroke="#4a3a28" stroke-width="{max(1, 4 * s):.1f}"/>')
    L.add(f'<path d="M{vx + 70} {yh - 50} Q{vx + 500} {yh + 60} 1100 {yh + 150}" stroke="#3a2a1a" stroke-width="1.5" fill="none" opacity="0.5"/>')
    # hierbas y flores en primer plano (esquinas)
    for _ in range(140):
        sg = r.choice((-1, 1))
        x = 540 + sg * r.uniform(400, 560)
        y = r.uniform(1700, 1930)
        hh = r.uniform(30, 90)
        L.add(f'<path d="M{x:.0f} {y:.0f} q{r.uniform(-14, 14):.0f} {-hh * 0.6:.0f} {r.uniform(-20, 20):.0f} {-hh:.0f}" stroke="{r.choice(["#6a7030", "#a8a050", "#4a5420", "#d8c070"])}" stroke-width="3" fill="none" opacity="0.85"/>')
    for _ in range(40):
        x = r.choice((r.uniform(-20, 220), r.uniform(860, 1100)))
        y = r.uniform(1650, 1900)
        L.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(3, 7):.1f}" fill="{r.choice(["#d84a3a", "#f4e8c0", "#e8c040"])}" opacity="0.85"/>')
    # polvo en el aire, viñeta cálida y tono de época
    L.add(L.polvo(80, 0, 900, w, 1700, "#fff4d8", 2.4, 0.5, sem=7))
    L.add(L.oscuridad(w / 2, 1100, w * 1.0, h * 0.75, color="#3a2410", op=0.55, medio=0.12))
    L.add(L.rect("#c8a070", 0.10))
    return {}


def _torre_hierro(L, cx, yb, alto, base, col, rim):
    """Torre de celosía de hierro (silueta con celosía transparente), luz de borde a la izquierda."""
    yt = yb - alto
    y1, y2, y3 = yb - alto * 0.19, yb - alto * 0.385, yb - alto * 0.9

    def mw(y):  # semiancho exterior
        t = (y - yt) / alto
        return 5 + base * t ** 2.1
    lado = [(cx - mw(yt + alto * k / 40), yt + alto * k / 40) for k in range(41)]
    sil = ("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in lado) + " " +
           " L".join(f"{2 * cx - x:.1f} {y:.1f}" for x, y in reversed(lado)) + " Z")
    # hueco del arco entre las patas
    wi = mw(y1) * 0.62
    arco = f"M{cx - mw(yb) * 0.55:.1f} {yb + 2} Q{cx - wi:.1f} {y1 + 20:.1f} {cx:.1f} {y1 + 26:.1f} Q{cx + wi:.1f} {y1 + 20:.1f} {cx + mw(yb) * 0.55:.1f} {yb + 2} Z"
    pid = L.id("pat")
    L.defs.append(f'<pattern id="{pid}" width="14" height="14" patternUnits="userSpaceOnUse">'
                  f'<path d="M0 0 L14 14 M14 0 L0 14" stroke="{col}" stroke-width="2.2"/><path d="M0 7 L14 7" stroke="{col}" stroke-width="1.2"/></pattern>')
    cl = L.clip(sil)
    out = [f'<g clip-path="{cl}"><path d="{sil}" fill="{col}" opacity="0.35"/><path d="{sil}" fill="url(#{pid})"/>']
    out.append(f'<path d="{arco}" fill="{L.lg((0, "#f0b080"), (1, "#f6c890"))}"/>')
    out.append("</g>")
    # aristas de las patas (sólidas) y plataformas
    for sg in (-1, 1):
        ext = " L".join(f"{cx + sg * mw(y):.1f} {y:.1f}" for y in [yt + alto * k / 30 for k in range(31)])
        intn = " L".join(f"{cx + sg * mw(y) * (0.55 if y > y2 else 0.35):.1f} {y:.1f}" for y in [y2 + (yb - y2) * k / 12 for k in range(13)])
        out.append(f'<path d="M{ext}" fill="none" stroke="{col}" stroke-width="7"/><path d="M{intn}" fill="none" stroke="{col}" stroke-width="5"/>')
    out.append(f'<path d="M{" L".join(f"{cx - mw(y) - 1:.1f} {y:.1f}" for y in [yt + alto * k / 30 for k in range(31)])}" fill="none" stroke="{rim}" stroke-width="2.5" opacity="0.75"/>')
    for y, k in ((y1, 1.12), (y2, 1.1), (y3, 1.4)):
        ww = mw(y) * k
        out.append(f'<rect x="{cx - ww:.1f}" y="{y - 10:.1f}" width="{2 * ww:.1f}" height="16" fill="{col}"/>'
                   f'<rect x="{cx - ww:.1f}" y="{y - 10:.1f}" width="{2 * ww:.1f}" height="3" fill="{rim}" opacity="0.6"/>')
    out.append(f'<path d="M{cx} {yt} L{cx} {yt - 60}" stroke="{col}" stroke-width="5"/>')
    return "".join(out)


def bg_paris_1899(L):
    """París al atardecer de 1899: cielo malva y naranja, sol bajo a la izquierda, la torre de hierro, tejados de pizarra con
    buhardillas encendidas y chimeneas, una arboleda y la avenida de tierra en primer plano (donde corre el bólido, y≈1560–1720)."""
    w, h = L.w, L.h
    r = random.Random(1900)
    yt = 1250
    L.add(L.rect(L.lg((0, "#2e2a54"), (0.3, "#6a4a7a"), (0.52, "#c8687a"), (0.64, "#f0985e"), (0.7, "#f8c486"), (1, "#f8c486")), h=yt + 60))
    L.add(L.luz(300, 1060, 620, 460, "#ffd8a0", 0.85))
    L.add('<circle cx="300" cy="1070" r="96" fill="#fff4d0" opacity="0.95"/>')
    for k in range(9):   # nubes alargadas iluminadas por abajo
        y = 420 + k * 70 + r.uniform(-20, 20)
        x = r.uniform(-200, 700)
        ww = r.uniform(400, 900)
        L.add(f'<path d="M{x:.0f} {y:.0f} Q{x + ww * 0.5:.0f} {y - 30:.0f} {x + ww:.0f} {y + 6:.0f} Q{x + ww * 0.5:.0f} {y + 26:.0f} {x:.0f} {y:.0f} Z" fill="#5a3a6a" opacity="0.45"/>'
              f'<path d="M{x + 30:.0f} {y + 6:.0f} Q{x + ww * 0.5:.0f} {y + 22:.0f} {x + ww - 30:.0f} {y + 8:.0f}" stroke="#ffb080" stroke-width="5" fill="none" opacity="0.6"/>')
    L.add(L.polvo(40, 0, 0, w, 400, "#ffffff", 1.6, 0.5, sem=3))
    # ciudad lejana (malva, brumosa)
    far = []
    x = -20
    while x < w + 20:
        bw = r.uniform(30, 70)
        bh = r.uniform(40, 110)
        far.append(f'<rect x="{x:.0f}" y="{yt - bh:.0f}" width="{bw + 1:.0f}" height="{bh + 40:.0f}" fill="#8a6a8a"/>')
        if r.random() < 0.15:
            far.append(f'<path d="M{x + bw / 2 - 18:.0f} {yt - bh:.0f} Q{x + bw / 2:.0f} {yt - bh - 50:.0f} {x + bw / 2 + 18:.0f} {yt - bh:.0f} Z" fill="#8a6a8a"/>')
        x += bw
    L.add("".join(far), L.bruma(yt - 40, 120, "#f0a080", 0.5))
    # la torre
    L.add(_torre_hierro(L, 708, yt + 10, 880, 100, "#3a2438", "#ffc080"))
    L.add(L.bruma(yt - 10, 80, "#f0a080", 0.35))
    # tejados de pizarra con buhardillas, en dos filas
    for fila, (yb, esc, col, techo) in enumerate(((yt + 40, 1.0, "#4a3248", "#5a4a6a"), (yt + 120, 1.5, "#2a1c2c", "#3a3048"))):
        x = -30
        while x < w + 30:
            bw = r.uniform(110, 190) * esc
            bh = r.uniform(70, 140) * esc
            mt = 46 * esc
            y0 = yb - bh
            L.add(f'<rect x="{x:.0f}" y="{y0:.0f}" width="{bw + 1:.0f}" height="{bh + 200:.0f}" fill="{col}"/>'
                  f'<path d="M{x:.0f} {y0:.0f} L{x + 14 * esc:.0f} {y0 - mt:.0f} L{x + bw - 14 * esc:.0f} {y0 - mt:.0f} L{x + bw:.0f} {y0:.0f} Z" fill="{techo}"/>'
                  f'<path d="M{x + 14 * esc:.0f} {y0 - mt:.0f} L{x + bw - 14 * esc:.0f} {y0 - mt:.0f}" stroke="#ffb080" stroke-width="{2 * esc:.1f}" opacity="0.6"/>'
                  f'<path d="M{x:.0f} {y0:.0f} L{x + 14 * esc:.0f} {y0 - mt:.0f}" stroke="#ffb080" stroke-width="{2 * esc:.1f}" opacity="0.5"/>')
            for k in range(int(bw / (40 * esc))):   # buhardillas
                dx = x + 24 * esc + k * 40 * esc
                enc = r.random() < 0.45
                L.add(f'<path d="M{dx:.0f} {y0 - 6 * esc:.0f} L{dx:.0f} {y0 - 30 * esc:.0f} L{dx + 9 * esc:.0f} {y0 - 40 * esc:.0f} L{dx + 18 * esc:.0f} {y0 - 30 * esc:.0f} L{dx + 18 * esc:.0f} {y0 - 6 * esc:.0f} Z" fill="{techo}"/>'
                      f'<rect x="{dx + 4 * esc:.0f}" y="{y0 - 26 * esc:.0f}" width="{10 * esc:.0f}" height="{16 * esc:.0f}" fill="{"#ffc870" if enc else "#2a2030"}"/>')
            for k in range(r.randint(1, 3)):   # chimeneas
                cx_ = x + r.uniform(20, bw - 30)
                L.add(f'<rect x="{cx_:.0f}" y="{y0 - mt - 34 * esc:.0f}" width="{18 * esc:.0f}" height="{40 * esc:.0f}" fill="{col}"/>'
                      + "".join(f'<rect x="{cx_ + 2 * esc + j * 6 * esc:.0f}" y="{y0 - mt - 44 * esc:.0f}" width="{4 * esc:.0f}" height="{12 * esc:.0f}" fill="#8a4a3a"/>' for j in range(3)))
            for fy in range(int(y0 + 30 * esc), int(yb + 80), int(48 * esc)):   # ventanas de fachada
                for k in range(int(bw / (34 * esc))):
                    if r.random() < 0.3:
                        L.add(f'<rect x="{x + 12 * esc + k * 34 * esc:.0f}" y="{fy}" width="{12 * esc:.0f}" height="{20 * esc:.0f}" fill="#ffc870" opacity="{r.uniform(0.6, 1):.2f}"/>')
            x += bw + r.uniform(0, 6)
        L.add(L.bruma(yb + 30, 80, "#c87a7a", 0.3 if fila == 0 else 0.15))
    # arboleda oscura con borde de luz
    yA = 1500
    copas = []
    for k in range(44):
        x = r.uniform(-60, w + 60)
        y = yA - r.uniform(50, 170)
        rr = r.uniform(30, 95)
        copas.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.0f}" fill="#1e1424"/><path d="M{x - rr * 0.95:.0f} {y:.0f} A{rr:.0f} {rr:.0f} 0 0 1 {x - rr * 0.2:.0f} {y - rr * 0.98:.0f}" stroke="#ff9a60" stroke-width="4" fill="none" opacity="0.55"/>')
    L.add("".join(copas), f'<rect x="0" y="{yA - 70}" width="{w}" height="{80}" fill="#1e1424"/>')
    for x in range(30, w, 120):
        L.add(f'<path d="M{x} {yA} L{x + 3} {yA - 120}" stroke="#140c18" stroke-width="12"/>')
    # bordillo de piedra y avenida
    L.add(f'<rect x="0" y="{yA}" width="{w}" height="24" fill="{L.lg((0, "#d8a080"), (1, "#5a3a40"))}"/>')
    L.add(f'<rect x="0" y="{yA + 24}" width="{w}" height="{h - yA}" fill="{L.lg((0, "#c88a6a"), (0.3, "#a8705a"), (1, "#3a2430"))}"/>')
    L.add(L.luz(300, yA + 160, 700, 140, "#ffc890", 0.45))
    for k in range(10):
        y = yA + 40 + (h - yA) * (k / 10) ** 1.5
        L.add(f'<path d="M0 {y:.0f} Q540 {y - 8:.0f} {w} {y:.0f}" stroke="#4a2c34" stroke-width="{2 + k * 0.6:.1f}" fill="none" opacity="0.25"/>')
    for _ in range(180):
        x, y = r.uniform(0, w), r.uniform(yA + 40, h)
        L.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(1, 5):.1f}" ry="{r.uniform(0.6, 2.5):.1f}" fill="{r.choice(["#ffd0a0", "#3a2028"])}" opacity="0.5"/>')
    # farolas de gas a los lados
    for x in (90, 990):
        L.add(f'<rect x="{x - 9}" y="1240" width="18" height="{yA + 30 - 1240}" fill="#140c14"/><rect x="{x - 18}" y="{yA}" width="36" height="34" fill="#140c14"/>'
              f'<path d="M{x - 26} 1240 L{x + 26} 1240 L{x + 18} 1188 L{x - 18} 1188 Z" fill="#ffd890"/><path d="M{x - 30} 1188 L{x + 30} 1188 L{x} 1160 Z" fill="#140c14"/>',
              L.luz(x, 1214, 130, 130, "#ffc070", 0.7))
    L.add(L.oscuridad(w / 2, 1150, w * 1.05, h * 0.75, color="#140a1c", op=0.6, medio=0.12))
    return {}


def bg_ciudad_1900(L):
    """Calle de una gran ciudad hacia 1900: fachadas de ladrillo con cornisas, ventanas de guillotina, escaleras de incendios,
    toldos de tiendas (sin rótulos), farolas de gas, acera de piedra, adoquines y raíles del tranvía. Acera en y≈1300–1350."""
    w, h = L.w, L.h
    r = random.Random(1901)
    ya = 1300
    L.add(L.rect(L.lg((0, "#a8b8c8"), (0.6, "#d8d4c8"), (1, "#ece0c8")), h=ya))
    L.add(L.luz(200, 300, 700, 600, "#fff4dc", 0.6))
    # edificios lejanos (azulados, bruma)
    x = -20
    while x < w + 20:
        bw, bh = r.uniform(80, 160), r.uniform(800, 1080)
        L.add(f'<rect x="{x:.0f}" y="{ya - bh:.0f}" width="{bw + 1:.0f}" height="{bh:.0f}" fill="#8a96a6"/>')
        for fy in range(int(ya - bh + 30), ya, 40):
            L.add(f'<path d="M{x + 8:.0f} {fy} L{x + bw - 8:.0f} {fy}" stroke="#6a7686" stroke-width="10" stroke-dasharray="8 10" opacity="0.6"/>')
        x += bw + r.uniform(4, 30)
    L.add(L.bruma(ya - 700, 900, "#d8d4c8", 0.75))
    # fachadas de ladrillo en primer término
    lad = L.id("lad")
    L.defs.append(f'<pattern id="{lad}" width="36" height="16" patternUnits="userSpaceOnUse">'
                  f'<path d="M0 0.5 L36 0.5 M0 8.5 L36 8.5 M0 0 L0 8 M18 8 L18 16" stroke="#2a1410" stroke-width="1.4" opacity="0.35"/></pattern>')
    x = -30
    cols = ["#8a3e2e", "#9a5a42", "#7a3424", "#a8826a", "#6e3a2c", "#8e4a36"]
    while x < w + 30:
        bw = r.uniform(190, 280)
        bh = r.uniform(620, 980)
        y0 = ya - bh
        c = r.choice(cols)
        g = L.lg((0, mix(c, "#ffe8c8", 0.18)), (0.6, c), (1, mix(c, "#1a1020", 0.45)), x1=0, y1=0, x2=1, y2=0)
        L.add(f'<rect x="{x:.0f}" y="{y0:.0f}" width="{bw + 1:.0f}" height="{bh:.0f}" fill="{g}"/>'
              f'<rect x="{x:.0f}" y="{y0:.0f}" width="{bw + 1:.0f}" height="{bh:.0f}" fill="url(#{lad})"/>')
        # cornisa con dentículos
        L.add(f'<rect x="{x - 8:.0f}" y="{y0 - 26:.0f}" width="{bw + 16:.0f}" height="30" fill="#d8ccb4"/><rect x="{x - 8:.0f}" y="{y0 - 2:.0f}" width="{bw + 16:.0f}" height="8" fill="#3a2a24" opacity="0.5"/>'
              + "".join(f'<rect x="{x + k * 14:.0f}" y="{y0 + 6:.0f}" width="8" height="10" fill="#c8bca4"/>' for k in range(int(bw / 14)))
              + f'<rect x="{x - 8:.0f}" y="{y0 - 26:.0f}" width="{bw + 16:.0f}" height="4" fill="#ffffff" opacity="0.5"/>')
        # ventanas de guillotina con dintel y alféizar
        nv = max(2, int(bw / 70))
        sep = bw / nv
        for fy in range(int(y0 + 50), ya - 230, 112):
            for k in range(nv):
                vx_ = x + sep * k + sep / 2 - 20
                enc = r.random() < 0.22
                vid = "#ffd890" if enc else L.lg((0, "#5a6a7a"), (0.5, "#2a3240"), (1, "#3a4452"))
                L.add(f'<rect x="{vx_ - 6:.0f}" y="{fy - 10}" width="52" height="12" fill="#d8ccb4"/>'
                      f'<rect x="{vx_:.0f}" y="{fy}" width="40" height="70" fill="{vid}"/>'
                      f'<path d="M{vx_:.0f} {fy + 35} L{vx_ + 40:.0f} {fy + 35} M{vx_ + 20:.0f} {fy} L{vx_ + 20:.0f} {fy + 70}" stroke="#e8e0d0" stroke-width="3"/>'
                      f'<rect x="{vx_ - 4:.0f}" y="{fy + 70}" width="48" height="7" fill="#d8ccb4"/><rect x="{vx_ - 4:.0f}" y="{fy + 77}" width="48" height="5" fill="#000" opacity="0.25"/>'
                      + (f'<path d="M{vx_ + 4:.0f} {fy + 4} L{vx_ + 16:.0f} {fy + 4} L{vx_ + 4:.0f} {fy + 30} Z" fill="#ffffff" opacity="0.25"/>' if not enc else ""))
        # escalera de incendios en algunos
        if r.random() < 0.45:
            ex = x + bw * 0.5
            for fy in range(int(y0 + 130), ya - 260, 112):
                L.add(f'<rect x="{ex - 70:.0f}" y="{fy}" width="140" height="6" fill="#141416"/>'
                      f'<path d="M{ex - 70:.0f} {fy - 34} L{ex + 70:.0f} {fy - 34} M{ex - 70:.0f} {fy - 34} L{ex - 70:.0f} {fy} M{ex + 70:.0f} {fy - 34} L{ex + 70:.0f} {fy}" stroke="#141416" stroke-width="3"/>'
                      + "".join(f'<path d="M{ex - 70 + j * 10:.0f} {fy - 34} L{ex - 70 + j * 10:.0f} {fy}" stroke="#141416" stroke-width="1.2"/>' for j in range(15))
                      + f'<path d="M{ex - 50:.0f} {fy + 6} L{ex + 40:.0f} {fy + 106}" stroke="#141416" stroke-width="4"/>')
        # planta baja: escaparate con toldo a rayas
        sy = ya - 200
        L.add(f'<rect x="{x:.0f}" y="{sy}" width="{bw + 1:.0f}" height="200" fill="#3a2a22"/>'
              f'<rect x="{x + 16:.0f}" y="{sy + 50}" width="{bw * 0.6:.0f}" height="140" fill="{L.lg((0, "#ffe0a0"), (1, "#a8784a"))}" opacity="0.85"/>'
              f'<rect x="{x + bw * 0.7:.0f}" y="{sy + 40}" width="{bw * 0.22:.0f}" height="160" fill="#1a1210"/>')
        tc = r.choice(["#2a6a4a", "#a83a2a", "#2a4a7a", "#c8a040"])
        tl = f"M{x + 6:.0f} {sy + 10} L{x + bw - 6:.0f} {sy + 10} L{x + bw + 10:.0f} {sy + 70} L{x - 10:.0f} {sy + 70} Z"
        L.add(f'<path d="{tl}" fill="#f0e8d8"/><g clip-path="{L.clip(tl)}">'
              + "".join(f'<rect x="{x - 10 + k * 28:.0f}" y="{sy}" width="14" height="80" fill="{tc}"/>' for k in range(int(bw / 28) + 2))
              + f'<rect x="{x - 20:.0f}" y="{sy + 40}" width="{bw + 40:.0f}" height="30" fill="#000" opacity="0.2"/></g>'
              + f'<path d="M{x - 10:.0f} {sy + 70} L{x + bw + 10:.0f} {sy + 70}" stroke="{tc}" stroke-width="8"/>')
        L.add(f'<rect x="{x:.0f}" y="{y0:.0f}" width="4" height="{bh:.0f}" fill="#1a1010" opacity="0.4"/>')
        x += bw
    # acera y bordillo
    L.add(f'<rect x="0" y="{ya}" width="{w}" height="56" fill="{L.lg((0, "#b8ae9e"), (1, "#8a8070"))}"/>')
    for k in range(0, w, 90):
        L.add(f'<path d="M{k} {ya} L{k - 10} {ya + 56}" stroke="#6a6052" stroke-width="2" opacity="0.6"/>')
    L.add(f'<rect x="0" y="{ya + 56}" width="{w}" height="14" fill="#d8d0c0"/><rect x="0" y="{ya + 68}" width="{w}" height="6" fill="#2a2420" opacity="0.6"/>')
    # adoquines en perspectiva (filas que crecen hacia abajo)
    yc = ya + 74
    L.add(f'<rect x="0" y="{yc}" width="{w}" height="{h - yc}" fill="{L.lg((0, "#5a5048"), (1, "#2a241e"))}"/>')
    y = yc
    fila = 0
    while y < h:
        hh = 14 + (y - yc) * 0.055
        ww = hh * 1.9
        x = -(fila % 2) * ww / 2
        piedras = []
        while x < w:
            c = mix("#7a6e60", "#3a3028", r.uniform(0, 0.7))
            piedras.append(f'<rect x="{x + 2:.0f}" y="{y + 2:.0f}" width="{ww - 4:.0f}" height="{hh - 4:.0f}" rx="{hh * 0.3:.0f}" fill="{c}"/>'
                           f'<rect x="{x + 4:.0f}" y="{y + 3:.0f}" width="{ww * 0.6:.0f}" height="{max(1.5, hh * 0.15):.1f}" rx="1" fill="#e8dcc8" opacity="0.3"/>')
            x += ww
        L.add("".join(piedras))
        y += hh
        fila += 1
    # raíles del tranvía
    for yr in (1500, 1560, 1760, 1840):
        L.add(f'<rect x="0" y="{yr}" width="{w}" height="10" fill="#2a2a2e"/><rect x="0" y="{yr}" width="{w}" height="3" fill="#e8e8f0" opacity="0.8"/>')
    L.add(L.luz(300, 1600, 600, 200, "#fff0d0", 0.25))
    # farolas de gas
    for x in (120, 960):
        L.add(f'<rect x="{x - 18}" y="{ya + 20}" width="36" height="40" fill="#141416"/><rect x="{x - 8}" y="900" width="16" height="{ya + 40 - 900}" fill="#1a1a1e"/>'
              f'<rect x="{x - 6}" y="900" width="4" height="{ya + 40 - 900}" fill="#6a6a78" opacity="0.6"/>'
              f'<path d="M{x - 30} 900 L{x + 30} 900 L{x + 20} 836 L{x - 20} 836 Z" fill="#ffe8a0"/><path d="M{x - 34} 836 L{x + 34} 836 L{x} 806 Z" fill="#141416"/>'
              f'<path d="M{x - 30} 900 L{x + 30} 900" stroke="#141416" stroke-width="6"/>',
              L.luz(x, 870, 150, 150, "#ffd890", 0.6))
    L.add(L.bruma(ya - 40, 120, "#e8dcc8", 0.3))
    L.add(L.oscuridad(w / 2, 1150, w * 1.05, h * 0.75, color="#1a1410", op=0.55, medio=0.1))
    L.add(L.rect("#b08a5a", 0.07))
    return {}


def _fondo(fn, nombre, sem, dirsvg):
    L = IE.Lienzo(nombre, 1080, 1920, sem)
    fn(L)
    L.guardar(dirsvg, nombre)
    return _a(nombre)


# =========================================================================== generar
def generar(dirsvg):
    ilus.OUT = dirsvg
    NOMBRES.clear()
    bolido_1899()
    taxi_1900()
    taxi_1900("taxi_1900_b", "#6a2a3a")
    coche_1912()
    electrico_moderno()
    motor_electrico(); bandera_cuadros(); manivela(); humo()
    etiqueta("etiqueta_verde", "#2a9a4a"); etiqueta("etiqueta_roja", "#c0392b")
    surtidor(); velocimetro(); aguja_vel()
    _fondo(bg_campo_1899, "bg_campo_1899", 9031, dirsvg)
    _fondo(bg_paris_1899, "bg_paris_1899", 9032, dirsvg)
    _fondo(bg_ciudad_1900, "bg_ciudad_1900", 9033, dirsvg)
    ilus.OUT = dirsvg
    return list(NOMBRES)


if __name__ == "__main__":
    print(generar(sys.argv[1] if len(sys.argv) > 1 else "svg"))
